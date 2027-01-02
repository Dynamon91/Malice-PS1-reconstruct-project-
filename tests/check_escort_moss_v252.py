from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,bright,dark,diag=map(Path,sys.argv[1:]);src=lambda r:{p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {x for x in a if a[x]!=z[x]}=={'escort_root_texture.h'}
def decode(r):
 p=[int(v,16)for v in re.findall(r'0x[0-9a-fA-F]{4}',(r/'src/escort_root_texture.h').read_text())];o=[];i=0
 while i<len(p):
  n=p[i];i+=1
  if n&0x8000:o += [p[i]]*(n&0x7fff);i+=1
  else:o+=p[i:i+n];i+=n
 assert len(o)==6144 and all(0<x<0x8000 for x in o);return o
old,new=decode(b),decode(c);ix=[i for i in range(len(old))if old[i]!=new[i]];assert len(ix)==2541 and all(i%96>=32 for i in ix)
for r,val in [(bright,0x7c1f),(dark,0x0421)]:
 d=decode(r);assert all(d[i]==(val if i in ix else new[i])for i in range(len(new)))
h=2166136261
for w in new:h=((h^(w&255))*16777619)&0xffffffff;h=((h^(w>>8))*16777619)&0xffffffff
print('PASS 2541 of 6144 root RGB555 words changed; 2048 bark tile words exact; actual expected VRAM hash',f'{h:08x}')
lines=lambda d,k:[s for s in(d/'trace.log').read_text().splitlines()if s.startswith(k)]
for f in ('exe','cue'):
 for oldmode,newmode,n in [('root-v251','root-v252',34),('full-v251','full-v252',320)]:
  x=b/'build'/f'{oldmode}-{f}';y=c/'build'/f'{newmode}-{f}';names=sorted((x/'build').glob('*.ppm'));assert len(names)==n;changed=[];pixels=0
  for p in names:
   q=y/'build'/p.name;d=np.asarray(Image.open(p));e=np.asarray(Image.open(q))
   u=np.asarray(Image.open(bright/'build'/f'{newmode}-exe/build'/p.name));v=np.asarray(Image.open(dark/'build'/f'{newmode}-exe/build'/p.name))
   diff=np.any(d!=e,axis=2);support=np.any(d!=u,axis=2)|np.any(d!=v,axis=2)
   assert not (diff&~support).any(),p.name
   if diff.any():changed.append(p.name);pixels+=int(diff.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  if newmode=='full-v252':
   k=('PASS ','FLY ','FRONTPHASE','BIRD ');assert len(lines(x,k))==250 and lines(x,k)==lines(y,k)
   assert all(v.startswith('escort-') for v in changed)
  else:
   k=('ESCORTACTOR ','PASS ESCORTACTOR');assert len(lines(x,k))==25 and lines(x,k)==lines(y,k)
  print(f,'PASS',newmode,n,'views,',len(changed),'changed',pixels,'pixels entirely inside two actual independent marker footprints')
 x=b/'build'/f'endurance-v251-{f}';y=c/'build'/f'endurance-v252-{f}';k=('STRESS ','PASS STRESS ');assert len(lines(x,k))==30 and lines(x,k)==lines(y,k);print(f,'PASS identical endurance trace',lines(y,k)[-1])
 v=lines(diag/'build'/f'vr-v252-{f}','ESCORTWALLVRAM ');assert v==[f'ESCORTWALLVRAM count 1 hash {h:08x} bad 0 adjacent 0'];print(f,'PASS actual GPU 6144 root words, 14336 adjacent words exact',v[0])

 for m in ("ROOT ",):
  a=lines(b/"build"/f"probe-v251-{f}",m);z=lines(c/"build"/f"probe-v252-{f}",m);assert len(a)==len(z)==675 and a==z
 print(f,"PASS 675 retail root collision states byte-identical")
