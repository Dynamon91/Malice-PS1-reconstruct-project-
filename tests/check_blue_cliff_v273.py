from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,mo,mn,vr=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes() for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {n for n in a if a[n]!=z[n]}=={'day_textures.h'}
pat=r'(static const uint16_t day_cliff_tex_palette\[\d+\][^=]*=\{)(.*?)(\};\s*static const uint8_t day_cliff_tex_indices\[4096\][^=]*=\{)(.*?)(\};)'
a,z=a['day_textures.h'].decode(),z['day_textures.h'].decode();m,n=[re.search(pat,s,re.S)for s in (a,z)];assert a[:m.start()]==z[:n.start()] and a[m.end():]==z[n.end():]
def words(m):
 p=[int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',m.group(2))];i=[int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',m.group(4))];return len(p),[p[x] for x in i]
p,aa=words(m);q,zz=words(n);assert p==17 and q==15 and len(aa)==len(zz)==4096 and all(zz)
print('PASS only local blue cliff dictionary',p,'->',q,'entries,',sum(x!=y for x,y in zip(aa,zz)),'changed words')
lines=lambda d,k:[s for s in (d/'trace.log').read_text(errors='replace').splitlines() if s.startswith(k)]
def mask(a):
 r,g,b=a.transpose(2,0,1).astype(int);return (r>g+4)&(b>g+8)&(r>=8)&(b>20)
for f in ('exe','cue'):
 for mode,num in [('full',322),('camera',120)]:
  x=b/'build'/('full-v272-'+f) if mode=='full' else c/'build'/f'baseline-v273-{f}';y=c/'build'/f'{mode}-v273-{f}';u=mo/'build'/f'{mode}-v273-exe';v=mn/'build'/f'{mode}-v273-exe'
  names=sorted((x/'build').glob('*.ppm' if mode=='full' else 'birdhead-*.ppm'));assert len(names)==num,(mode,len(names))
  changes=[];pixels=0
  for p in names:
   q=y/'build'/p.name;aa,zz,uu,vv=[np.array(Image.open(j)) for j in (p,q,u/'build'/p.name,v/'build'/p.name)]
   di=np.any(aa!=zz,axis=2);ms=(mask(uu)&~mask(aa))|(mask(vv)&~mask(zz));assert not(di&~ms).any(),(p.name,int((di&~ms).sum()))
   if di.any():changes.append(p.name);pixels+=int(di.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  k=('PASS ','BIRD ','FLY ','FRONTPHASE','LEG ','bird ','head ','exit ','BIRDHEAD ','BIRDHEADPEAK ','NESTCAM ');assert lines(x,k)==lines(y,k)
  print(f,'PASS',mode,num,'views',len(changes),'changes',pixels,'pixels isolated to actual cliff markers; route and camera exact')
 x=b/'build'/f'endurance-v272-{f}';y=c/'build'/f'endurance-v273-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
 y=vr/'build'/f'vr-v273-{f}';ll=lines(y,'CLIFFVRAM ');assert len(ll)==2 and all('mismatch 0' in s and s.endswith('mismatch 0') for s in ll),ll
 print(f,'PASS GPU',*ll,sep='\n')
print('PASS native cliff material and local render regression')
