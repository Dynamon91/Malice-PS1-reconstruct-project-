from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,mo,mn,vr,diagnostic=map(Path,sys.argv[1:]);src=lambda r:{p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {n for n in a if a[n]!=z[n]}=={'day_textures.h'}
a,z=a['day_textures.h'].decode(),z['day_textures.h'].decode();pat=r'(static const uint16_t day_bird_body_tex_palette\[\d+\][^=]*=\{)(.*?)(\};\s*static const uint8_t day_bird_body_tex_indices\[4096\][^=]*=\{)(.*?)(\};)'
m,n=[re.search(pat,s,re.S)for s in (a,z)];assert a[:m.start()]==z[:n.start()] and a[m.end():]==z[n.end():]
def words(m):
 p=[int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',m.group(2))];i=[int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',m.group(4))];return len(p),[p[x] for x in i]
p,aa=words(m);q,zz=words(n);assert p==90 and q==87 and len(aa)==len(zz)==4096 and sum(x!=y for x,y in zip(aa,zz))==4094 and all(zz)
print('PASS body palette90->87, 4094/4096 expanded RGB555 words changed; every non-body header byte and all geometry/collision code exact')
lines=lambda d,k:[s for s in (d/'trace.log').read_text().splitlines() if s.startswith(k)]
mask=lambda x:(x[:,:,0]>=235)&(x[:,:,1]<10)&(x[:,:,2]>=235)
for f in ('exe','cue'):
 for mode,num in [('full',322),('birdhead',96)]:
  x=b/'build'/f'{mode}-v262-{f}';y=c/'build'/f'{mode}-v263-{f}';u=mo/'build'/f'{mode}-v263-exe';v=mn/'build'/f'{mode}-v263-exe'
  names=sorted((x/'build').glob('*.ppm' if mode=='full' else 'birdhead-*.ppm'));assert len(names)==num
  changes=[];pixels=0
  for p in names:
   q=y/'build'/p.name;aa,zz,uu,vv=[np.array(Image.open(j)) for j in (p,q,u/'build'/p.name,v/'build'/p.name)]
   di=np.any(aa!=zz,axis=2);ms=(mask(uu)&~mask(aa))|(mask(vv)&~mask(zz));assert not(di&~ms).any(),p.name
   if di.any():changes.append(p.name);pixels+=int(di.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  if mode=='full':
   k=('PASS ','BIRD ','FLY ','FRONTPHASE','bird approach','bird ','head ','exit ');assert len(lines(x,k))==263 and lines(x,k)==lines(y,k)
   assert len(changes)==10 and pixels==26756
  else:
   k=('BIRDHEAD ','BIRDHEADPEAK','PASS ');assert len(lines(x,k))==1130 and lines(x,k)==lines(y,k) and len(changes)==92 and pixels==224742
   assert max(int(s.split()[-2])for s in lines(y,'BIRDHEADPEAK '))==106672 and all(int(s.split()[-1])==0 for s in lines(y,'BIRDHEAD '))
  print(f,'PASS',mode,num,'views',len(changes),'body material-only changes',pixels,'pixels; exact relevant route/packet states')
 x=b/'build'/f'endurance-v262-{f}';y=c/'build'/f'endurance-v263-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
 x=b/'build'/f'contactstress-v262-{f}';y=c/'build'/f'contactstress-v263-{f}';k=('PASS ','HEADCEILING','bird ','head ','exit ');assert len(lines(x,k))==112 and lines(x,k)==lines(y,k)
 print(f,'PASS 112 exact retail contact stress records')
 y=vr/'build'/f'vr-v263-{f}';assert lines(y,'BIRDHEADVRAM ')==['BIRDHEADVRAM load 1 uploads 1 words 4096 hash c9f37620 mismatch 0 post 1 words 12288 hash 33fc011c mismatch 0','BIRDHEADVRAM load 2 uploads 2 words 8192 hash a46afa4d mismatch 0 post 2 words 24576 hash 50425d91 mismatch 0']
 print(f,'PASS actual GPU 4096 head +12288 adjacent including new body, repeated load exact')
 d=diagnostic/'build'/f'bodyvolume-v263-{f}';s=[i.split()for i in lines(d,'HEADBODY ')];h=[sum(map(int,i[i.index('hit')+1:i.index('hit')+4]))for i in s];vv=[sum(map(int,i[i.index('body')+1:i.index('body')+4]))for i in s];assert len(s)==692 and not any(h) and not any(vv)
 assert len(lines(d,'HEADCEILING '))==3 and lines(d,'HEADCEILING ')==lines(c/'build'/f'contactstress-v263-{f}','HEADCEILING ')
 print(f,'PASS all 692 actual emitted player poses zero head and body volume hits, three ceiling attempts unchanged')
print('PASS native body material and unchanged collision regression suite')
