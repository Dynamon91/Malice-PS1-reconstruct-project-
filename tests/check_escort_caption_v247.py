from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,d=map(Path,sys.argv[1:]);src=lambda r:{p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {x for x in a if a[x]!=z[x]}=={'escort_scene.h','escort_textures.h'}
s=z['escort_scene.h'].decode();old=a['escort_scene.h'].decode();assert s==old.replace('setXY4(p,25,156,25+w,156,25,204,25+w,204);','setXY4(p,22,168,22+w*282/256,168,22,222,22+w*282/256,222);').replace('setXY0(b,0,150);setWH(b,320,75);','setXY0(b,0,165);setWH(b,320,64);')
def decode(r,name):
 s=(r/'src/escort_textures.h').read_text();p=s.split(name+'[')[1].split('};')[0];q=[int(v,16)for v in re.findall(r'0x[0-9a-fA-F]{4}',p)];o=[];i=0
 while i<len(q):
  n=q[i];i+=1
  if n&0x8000:o += [q[i]]*(n&0x7fff);i+=1
  else:o+=q[i:i+n];i+=n
 return o
a,z=decode(b,'escort_atlas_rle'),decode(c,'escort_atlas_rle');assert len(a)==8192 and a==z
a,z=decode(b,'escort_dialog_rle'),decode(c,'escort_dialog_rle');assert len(a)==len(z)==12288 and sum(i!=j for i,j in zip(a,z))==6663
h=2166136261
for w in z:h=((h^(w&255))*16777619)&0xffffffff;h=((h^(w>>8))*16777619)&0xffffffff
print('PASS 8192 base atlas words identical; 6663 caption words changed; caption hash',f'{h:08x}')
lines=lambda d,k:[s for s in(d/'trace.log').read_text().splitlines()if s.startswith(k)]
for f in ('exe','cue'):
 for oldmode,newmode,n in [('fan-v246','caption-v247',34),('full-v246','full-v247',320)]:
  x=b/'build'/f'{oldmode}-{f}';y=c/'build'/f'{newmode}-{f}';names=sorted((x/'build').glob('*.ppm'));assert len(names)==n;changed=[];pixels=0
  for p in names:
   q=y/'build'/p.name;a=np.asarray(Image.open(p));z=np.asarray(Image.open(q))
   diff=np.any(a!=z,axis=2);assert not diff[:150].any() and not diff[229:].any(),p.name
   if diff.any():changed.append(p.name);pixels+=int(diff.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  if newmode=='caption-v247':
   k=('ESCORTACTOR ','PASS ESCORTACTOR');assert len(lines(x,k))==25 and lines(x,k)==lines(y,k)
   assert all('request' in v or v=='escort-dialog.ppm' for v in changed),changed
  else:
   k=('PASS ','FLY ','FRONTPHASE','BIRD ');assert len(lines(x,k))==250 and lines(x,k)==lines(y,k);assert changed==['escort-dialog.ppm']
  print(f,'PASS',newmode,n,'views,',len(changed),'changed',pixels,'pixels only within old/new caption band',changed)
 x=b/'build'/f'endurance-v246-{f}';y=c/'build'/f'endurance-v247-{f}';k=('STRESS ','PASS STRESS ');assert len(lines(x,k))==30 and lines(x,k)==lines(y,k);print(f,'PASS identical endurance trace',lines(y,k)[-1])
 v=lines(d/'build'/f'vr-v247-{f}','ESCORTWALLVRAM ');assert v==[f'ESCORTWALLVRAM count 1 hash {h:08x} bad 0 adjacent 0'];print(f,'PASS actual GPU 12288 caption words and 12288 adjacent words exact',v[0])
