from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,ba,m,vr=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes() for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {n for n in a if a[n]!=z[n]}=={'day_alice_textures.h'}
pat=r'(static const uint16_t day_bat_metal\[4096\][^=]*=\{)(.*?)(\};)'
a,z=a['day_alice_textures.h'].decode(),z['day_alice_textures.h'].decode();p,q=[re.search(pat,s,re.S)for s in (a,z)];assert a[:p.start()]==z[:q.start()] and a[p.end():]==z[q.end():]
x,y=[[int(v,16) for v in re.findall(r'0x[0-9a-fA-F]+',u.group(2))]for u in (p,q)];assert len(x)==len(y)==4096 and 0 not in x and 0 not in y
normalize=lambda s:re.sub(pat,lambda u:u.group(1)+re.sub(r'0x[0-9a-fA-F]+','0x7c1f',u.group(2))+u.group(3),s,flags=re.S)
neutral=(m/'src/day_alice_textures.h').read_text();nm=re.search(pat,neutral,re.S);assert neutral[:nm.start()]==a[:p.start()] and neutral[nm.end():]==a[p.end():] and [int(v,16) for v in re.findall(r'0x[0-9a-fA-F]+',nm.group(2))]==[0x7c1f]*4096
print('PASS only',sum(i!=j for i,j in zip(x,y)),'of 4096 opaque RGB555 Bat collar words change; common neutral source exact, other textures and geometry unchanged')
def mask(a):
 r,g,b=a.transpose(2,0,1).astype(int);return (r>g+8)&(b>g+8)&(r>20)&(b>20)
lines=lambda r,k:[s for s in (r/'trace.log').read_text().splitlines()if s.startswith(k)]
for f in ('exe','cue'):
 for mode,num,nchanges,npixels in [('full',322,164,25452),('humanexact',8,7,2485),('humanwalk',31,31,14453),('combat',24,24,2426)]:
  x=b/'build'/f'full-v271-{f}' if mode=='full' else ba/'build'/f'baseline-{mode}-v272-{f}'
  y=c/'build'/f'{mode}-v272-{f}';v=m/'build'/f'{mode}-v272-exe'
  names=sorted((x/'build').glob('*.ppm'))
  if mode in ('humanexact','humanwalk'):names=[p for p in names if p.name.startswith(mode+'-')]
  assert len(names)==num
  changes=[];pixels=0
  for p in names:
   q=y/'build'/p.name;aa,zz,vv=[np.array(Image.open(j)) for j in (p,q,v/'build'/p.name)]
   di=np.any(aa!=zz,axis=2);ms=mask(vv)&(~mask(aa)|~mask(zz));assert not(di&~ms).any(),p.name
   if di.any():changes.append(p.name);pixels+=int(di.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  assert len(changes)==nchanges and pixels==npixels
  k=('PASS ','BIRD ','FLY ','FRONTPHASE','LEG ','bird ','head ','exit ','HUMANEXACT ','HUMANWALK ','NPCWALL ')
  assert lines(x,k)==lines(y,k)
  print(f,'PASS',mode,num,'views',len(changes),'changes',pixels,'pixels isolated to actual collar marker; native records exact')
 x=b/'build'/f'endurance-v271-{f}';y=c/'build'/f'endurance-v272-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
 y=vr/'build'/f'vr-v272-{f}';assert lines(y,'BATMETALVRAM ')==['BATMETALVRAM load 1 uploads 1 words 4096 hash 5891a83b mismatch 0 post 1 words 16384 hash 722694bc mismatch 0','BATMETALVRAM load 2 uploads 2 words 8192 hash c4ace891 mismatch 0 post 2 words 32768 hash 691c20f9 mismatch 0']
 print(f,'PASS GPU collar4096 and adjacent16384 words exact on both loads')
print('PASS native Bat boss material and combat regression')
