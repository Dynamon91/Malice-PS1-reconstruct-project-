from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,mo,mn,vr=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes() for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {n for n in a if a[n]!=z[n]}=={'day_textures.h','day_exit.h'}
pat=r'(static const uint16_t day_exit_metal_tex_palette\[\d+\][^=]*=\{)(.*?)(\};\s*static const uint8_t day_exit_metal_tex_indices\[4096\][^=]*=\{)(.*?)(\};)'
a,z=a['day_textures.h'].decode(),z['day_textures.h'].decode();m,n=[re.search(pat,s,re.S)for s in (a,z)];assert a[:m.start()]==z[:n.start()] and a[m.end():]==z[n.end():]
def words(m):
 p=[int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',m.group(2))];i=[int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',m.group(4))];return len(p),[p[x] for x in i]
p,aa=words(m);q,zz=words(n);assert p==47 and q==160 and len(aa)==len(zz)==4096 and all(zz)
print('PASS only local exit copper dictionary',p,'->',q,'entries,',sum(x!=y for x,y in zip(aa,zz)),'changed words plus lower rim light')
lines=lambda d,k:[s for s in (d/'trace.log').read_text().splitlines() if s.startswith(k)]
mask=lambda x:(x[:,:,0]>=235)&(x[:,:,1]<10)&(x[:,:,2]>=235)
for f in ('exe','cue'):
 for mode,num in [('full',322),('camera',120)]:
  x=b/'build'/('full-v270-'+f if mode=='full' else 'candidate-v270-'+f);y=c/'build'/f'{mode}-v271-{f}';u=mo/'build'/f'{mode}-v271-exe';v=mn/'build'/f'{mode}-v271-exe'
  names=sorted((x/'build').glob('*.ppm' if mode=='full' else 'birdhead-*.ppm'));assert len(names)==num
  changes=[];pixels=0
  for p in names:
   q=y/'build'/p.name;aa,zz,uu,vv=[np.array(Image.open(j)) for j in (p,q,u/'build'/p.name,v/'build'/p.name)]
   di=np.any(aa!=zz,axis=2);ms=(mask(uu)&~mask(aa))|(mask(vv)&~mask(zz));assert not(di&~ms).any(),p.name
   if di.any():changes.append(p.name);pixels+=int(di.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  k=('PASS ','BIRD ','FLY ','FRONTPHASE','LEG ','bird ','head ','exit ','BIRDHEAD ','BIRDHEADPEAK ','NESTCAM ');assert lines(x,k)==lines(y,k)
  print(f,'PASS',mode,num,'views',len(changes),'changes',pixels,'pixels isolated to actual copper material markers; route and camera exact')
 x=b/'build'/f'endurance-v270-{f}';y=c/'build'/f'endurance-v271-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
 y=vr/'build'/f'vr-v271-{f}';assert lines(y,'EXITMETALVRAM ')==['EXITMETALVRAM load 1 uploads 1 words 4096 hash aae49258 mismatch 0 post 1 words 16384 hash c661ae39 mismatch 0','EXITMETALVRAM load 2 uploads 2 words 8192 hash 1258d4bd mismatch 0 post 2 words 32768 hash 95fc7ffd mismatch 0']
 print(f,'PASS GPU 4096 copper words +16384 adjacent exact on both loads')
print('PASS native copper material and local render regression')
