from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,m,v,old,new=map(Path,sys.argv[1:])
def src(r):return {p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert z.keys()-a.keys()=={'escort_left_stone_texture.h','escort_left_stone_clearance.h'} and not(a.keys()-z.keys()) and {x for x in a if a[x]!=z[x]}=={'escort_scene.h'}
lines=lambda d,k:[s for s in(d/'trace.log').read_text().splitlines()if s.startswith(k)]
norm=lambda s:re.sub(r' (?:polys|max polygons) ?\d+','',s)
timed={'day-riddle-pan.ppm','day-riddle-second.ppm','day-riddle-shore.ppm'}
for f in ('exe','cue'):
 for oldmode,newmode,n in [('root-v252','root-v253',34),('full-v252','full-v253',320)]:
  x=b/'build'/f'{oldmode}-{f}';y=c/'build'/f'{newmode}-{f}';mark=m/'build'/f'{newmode}-exe';names=sorted((x/'build').glob('*.ppm'));assert len(names)==n
  changes=[];pixels=0;phase=[]
  for p in names:
   q=y/'build'/p.name;d,e,s=[np.array(Image.open(j))for j in (p,q,mark/'build'/p.name)]
   diff=np.any(d!=e,axis=2)
   if p.name in timed:
    assert diff.any();phase.append(p.name)
   else:
    mag=(s[:,:,0]>=245)&(s[:,:,1]<=8)&(s[:,:,2]>=245)&~((d[:,:,0]>=245)&(d[:,:,1]<=8)&(d[:,:,2]>=245))
    assert not (diff&~mag).any(),p.name
    if diff.any():changes.append(p.name);pixels+=int(diff.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  if newmode=='full-v253':
   k=('PASS ','FLY ','FRONTPHASE','BIRD ');assert len(lines(x,k))==250 and lines(x,k)==lines(y,k)
   assert set(phase)==timed and len(changes)==2 and pixels==4154
  else:
   k=('ESCORTACTOR ','PASS ESCORTACTOR');assert len(lines(x,k))==25 and list(map(norm,lines(x,k)))==list(map(norm,lines(y,k))) and len(changes)==4 and pixels==4382
  print(f,'PASS',newmode,n,'views',len(changes),'stone-only changes',pixels,'pixels; timing samples',len(phase))
 x=old/'build'/f'stone3-v253-{f}';y=new/'build'/f'stone3-v253-{f}';r=c/'build'/f'stone3-v253-{f}'
 a,z=lines(x,'ROOTBODY '),lines(y,'ROOTBODY ');assert len(a)==len(z)==1310
 assert sum(int(x.split()[-1])>0 for x in a)==241 and all(int(x.split()[-1])==int(x.split()[-3])==0 for x in z)
 assert lines(y,'ROOT ')==lines(r,'ROOT ');land=lines(y,'ROOTBODY landstone 27 ')
 assert len(land)==5 and all(int(q.split()[7])<0 for q in land[:3])
 print(f,'PASS actual stone body',241,'-> 0 of 1310 poses, root zero, retail/diagnostic states exact, three observed landings')
 x=b/'build'/f'endurance-v252-{f}';y=c/'build'/f'endurance-v253-{f}';k=('STRESS ','PASS STRESS ');aa,zz=lines(x,k),lines(y,k)
 assert len(aa)==len(zz)==30
 for l,r in zip(aa,zz):
  if l.startswith(('STRESS exit 5 area 13 ','STRESS exit 8 area 13 ')):assert r.startswith(l.split(' root ')[0]+' root ') and 'hp 5' in r and r.endswith('overflow 0 drops 0')
  elif l.startswith('PASS STRESS '):assert r==l.replace('61118 requested VBlanks','61127 requested VBlanks')
  else:assert l==r
 print(f,'PASS endurance outside local area 13 exact, nine extra VBlanks, no errors',zz[-1])
 assert lines(v/'build'/f'vr-v253-{f}','ESCORTWALLVRAM ')==['ESCORTWALLVRAM count 1 hash b33f68de bad 0 adjacent 0']
 print(f,'PASS actual 2048 stone and 24576 adjacent RGB555 words exact')
# Full route screenshot differences are one elapsed VBlank, not art edits.
a=b/'build/riddlesample-v253-exe';z=c/'build/riddlesample-v253-exe'
def ticks(p):return {x.split()[1]:int(x.split()[3])for x in lines(p,'RIDDLESAMPLE ')}
assert ticks(a)==dict(first=250,second=506,pan=760,shore=950) and ticks(z)==dict(first=250,second=505,pan=761,shore=951)
x=b/'build/riddle-v253-exe';y=c/'build/riddle-v253-exe'
assert lines(x,'RIDDLE')==lines(y,'RIDDLE') and 'PASS RIDDLEPOSE' in (y/'trace.log').read_text()
names=sorted((x/'build').glob('*.ppm'));assert len(names)==409 and {p.name for p in names}=={p.name for p in (y/'build').glob('*.ppm')}
assert all(p.read_bytes()==(y/'build'/p.name).read_bytes()for p in names)
print('PASS independent timed riddle: 409 native tick-matched images and 455 updates exact; three full route sample differences are one elapsed VBlank')
