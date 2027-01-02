from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,mo,mn,vr=map(Path,sys.argv[1:]);src=lambda r:{p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {n for n in a if a[n]!=z[n]}=={'day_textures.h','day_birds.h'}
a,z=a['day_textures.h'].decode(),z['day_textures.h'].decode();pat=r'(static const uint16_t day_bird_head_tex\[4096\][^=]*=\{)(.*?)(\};)'
m,n=[re.search(pat,s,re.S)for s in (a,z)];assert a[:m.start(2)]==z[:n.start(2)] and a[m.end(2):]==z[n.end(2):]
w=lambda m:[int(x,16)for x in re.findall(r'0x[0-9a-fA-F]+',m.group(2))]
aa,zz=w(m),w(n);assert len(aa)==len(zz)==4096 and all(x!=y for x,y in zip(aa,zz))
print('PASS 4096 old/new RGB555 head words changed; every non-head word byte-identical')
# Confirm geometry sources unchanged: the only native raster changes are UV and material.
a=(b/'src/day_birds.h').read_text();z=(c/'src/day_birds.h').read_text()
a=a.replace('31+mul(j?30:19,icos(a));uv[j][i][1]=159+mul(j?30:19,isin(a));','15+mul(j?14:9,icos(a));uv[j][i][1]=143+mul(j?14:9,isin(a));').replace('31,159,uv[0][i][0]','15,143,uv[0][i][0]').replace('quad(h[1][i],h[1][j],h[2][i],h[2][j],i&1?0x76438e:0x4c376d);','f_texquad(h[1][i],h[1][j],h[2][i],h[2][j],i*63/12,160,j?j*63/12:63,191);').replace('h[2][j],h[2][i],0x734322);','h[2][j],h[2][i],i&1?0x48371c:0x30391d);')
assert a==z;print('PASS geometry, support and collision sources exact; changes only UV and material')
lines=lambda d,k:[s for s in (d/'trace.log').read_text().splitlines() if s.startswith(k)]
norm=lambda s:re.sub(r' bytes \d+','',s)
mask=lambda x:(x[:,:,0]>=235)&(x[:,:,1]<10)&(x[:,:,2]>=235)
for f in ('exe','cue'):
 for mode,num in [('full',320),('birdhead',96)]:
  x=b/'build'/(f'full-v258-{f}' if mode=='full' else f'birdhead-v259-{f}');y=c/'build'/f'{mode}-v259-{f}';u=mo/'build'/f'{mode}-v259-exe';v=mn/'build'/f'{mode}-v259-exe'
  names=sorted((x/'build').glob('*.ppm' if mode=='full' else 'birdhead-*.ppm'));assert len(names)==num
  changes=[];pixels=0
  for p in names:
   q=y/'build'/p.name;aa,zz,uu,vv=[np.array(Image.open(j)) for j in (p,q,u/'build'/p.name,v/'build'/p.name)]
   di=np.any(aa!=zz,axis=2);ms=(mask(uu)&~mask(aa))|(mask(vv)&~mask(zz))
   assert not(di&~ms).any(),p.name
   if di.any():changes.append(p.name);pixels+=int(di.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  if mode=='full':
   k=('PASS ','FLY ','FRONTPHASE','BIRD ');assert len(lines(x,k))==250 and lines(x,k)==lines(y,k)
   assert len(changes)==10 and pixels==22280
   assert lines(y,'bird approach move:')==['bird approach move: 240 VBlanks, 45 simulation updates, x1485 z5583 y-310']
  else:
   k='BIRDHEAD ';assert len(lines(x,k))==1024 and list(map(norm,lines(x,k)))==list(map(norm,lines(y,k))) and len(changes)==94 and pixels==331523
   old=max(int(i.split()[-2]) for i in lines(x,'BIRDHEADPEAK '));new=max(int(i.split()[-2]) for i in lines(y,'BIRDHEADPEAK '));assert old==104456 and new==105320
   assert all(int(s.split()[-1])==0 for s in lines(y,k));print(f,'orbit packet peak',old,'->',new,'of',112*1024,'bytes; zero drops')
  print(f,'PASS',mode,num,'views',len(changes),'head-only changes',pixels,'pixels')
 x=b/'build'/f'endurance-v258-{f}';y=c/'build'/f'endurance-v259-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
 y=vr/'build'/f'vr-v259-{f}';assert lines(y,'BIRDHEADVRAM ')==['BIRDHEADVRAM load 1 uploads 1 words 4096 hash c9f37620 mismatch 0 post 1 words 12288 hash 75eaaf4a mismatch 0','BIRDHEADVRAM load 2 uploads 2 words 8192 hash a46afa4d mismatch 0 post 2 words 24576 hash 55b1e9c1 mismatch 0']
 print(f,'PASS actual GPU 4096 head + 12288 adjacent words, exact across two loads')
print('PASS native bird head material regression suite')
