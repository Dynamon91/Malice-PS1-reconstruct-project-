from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,g,mo,mn,do,dn=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes() for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {k for k in a if a[k]!=z[k]}=={'day_birds.h','day_scene.h'};assert src(g)['day_birds.h']==z['day_birds.h'] and src(g)['day_scene.h']==a['day_scene.h']
print('PASS final geometry byte-identical to geometry-only trial; collision changes confined to day_scene, texture bytes exact')
lines=lambda d,k:[s for s in (d/'trace.log').read_text().splitlines() if s.startswith(k)]
norm=lambda s:re.sub(r' bytes \d+','',s);geo_count=0;geo_pixels=0
for f in ('exe','cue'):
 x=b/'build'/f'birdhead-v259-{f}';y=g/'build'/f'birdhead-v260-{f}'
 assert len(lines(x,'BIRDHEAD '))==1024 and list(map(norm,lines(x,'BIRDHEAD ')))==list(map(norm,lines(y,'BIRDHEAD ')))
 m=mo/'build'/'birdhead-v260-exe';n=mn/'build'/'birdhead-v260-exe';ps=sorted((x/'build').glob('birdhead-*.ppm'));assert len(ps)==96
 count=pixels=0;mag=lambda z:(z[:,:,0]>=110)&(z[:,:,1]<=8)&(z[:,:,2]>=110)&(abs(z[:,:,0].astype(int)-z[:,:,2].astype(int))<=8)
 for p in ps:
  a,z,u,v=[np.array(Image.open(j)) for j in (p,y/'build'/p.name,m/'build'/p.name,n/'build'/p.name)]
  di=np.any(a!=z,axis=2);ms=(mag(u)&~mag(a))|(mag(v)&~mag(z));assert not(di&~ms).any(),p.name
  if di.any():count+=1;pixels+=int(di.sum())
  if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and (y/'build'/p.name).read_bytes()==Path(str(y/'build'/p.name).replace('-cue','-exe')).read_bytes()
 assert (count,pixels)==(94,142625)
 print(f,'PASS isolated geometry-only old-route comparison 96 views, 94 local changes/142625 pixels, 1024 exact orbit states')
 # Final route uses different deliberate input after the key collection.
 x=b/'build'/f'phasealign-v260-{f}';y=c/'build'/f'phasealign-v260-{f}';common=sorted((x/'build').glob('*.ppm'));assert len(common)==320
 assert lines(x,'PHASEALIGN ')==lines(y,'PHASEALIGN ')==['PHASEALIGN actual frame 16000 root 0 0 -170 hp 5 page 1']
 diff=[p.name for p in common if p.read_bytes()!=(y/'build'/p.name).read_bytes()]
 assert len(diff)==14 and all(i.startswith(('day-bird-','day-cliff-','day-exit-')) for i in diff)
 a=lines(x,'PASS ');z=lines(y,'PASS ');old=[s for s in a if not s.startswith('PASS C unique local nest key')]
 new=[s for s in z if not s.startswith(('PASS C unique local nest key','PASS C all three heads lower','PASS C lowered head has solid'))]
 assert len(a)==240 and len(z)==242 and old==new
 print(f,'PASS 306/320 phase-aligned route images exact, 14 local area changes; 237 unchanged original controller assertions and five revised/new local checks')
 y=c/'build'/f'full-v260-{f}';assert len(lines(y,'PASS '))==242
 assert lines(y,'bird approach move:')==['bird approach move: 239 VBlanks, 45 simulation updates, x1485 z5583 y-310']
 assert lines(y,'bird head ')==['bird head x2288 z5583 y-400 lands1'] and lines(y,'head middle ')==['head middle x1947 z5583 y-464 lands2'] and lines(y,'head high ')==['head high x1628 z5583 y-528 lands3']
 assert lines(y,'head side blocked')==['head side blocked root 2464 -310 5583 col 267->277']
 print(f,'PASS actual keys/side contact, all three support elevations and seventh key route')
 q=c/'build'/f'birdhead-v260-{f}';assert len(lines(q,'BIRDHEAD '))==1024 and all(int(s.split()[-1])==0 for s in lines(q,'BIRDHEAD '));peak=max(int(s.split()[-2])for s in lines(q,'BIRDHEADPEAK '));assert peak==106672
 if f=='cue':assert lines(q,'BIRDHEAD ')==lines(c/'build'/'birdhead-v260-exe','BIRDHEAD ')
 print(f,'PASS final 1024 camera states, packet peak106672 of114688, zero drops')
 x=b/'build'/f'endurance-v259-{f}';y=c/'build'/f'endurance-v260-{f}';k=('STRESS ','PASS STRESS ')
 # One elapsed VBlank changed; physical state and packet peaks remain exact.
 fix=lambda s:re.sub(r' (61179|61180) requested VBlanks',' <elapsed> requested VBlanks',s)
 assert list(map(fix,lines(x,k)))==list(map(fix,lines(y,k)))
 print(f,'PASS endurance physical trace exact, 61179->61180 VBlanks, no errors')
 d=do/'build'/f'headbody2-v260-{f}';s=lines(d,'HEADBODY ');h=[sum(map(int,i.split()[i.split().index('hit')+1:i.split().index('hit')+4]))for i in s];assert len(s)==443 and sum(v>0 for v in h)==199 and sum(h)==58584
 print(f,'PASS baseline 199/443 sampled poses and 58584 vertex samples inside conservative head volume')
 for mode,num in [('contactbody',584),('contactstress',692)]:
  d=dn/'build'/f'{mode}-v260-{f}';s=lines(d,'HEADBODY ');h=[sum(map(int,i.split()[i.split().index('hit')+1:i.split().index('hit')+4]))for i in s]
  assert len(s)==num and not any(h)
  assert max(int(i.split()[i.split().index('bounds')+1])for i in s)==298 and max(int(i.split()[i.split().index('bounds')+2])for i in s)==10874
  print(f,'PASS',mode,num,'sampled poses, zero envelope vertex hits; observed height298, radial squared10874')
  if mode=='contactstress':
   rt=c/'build'/f'{mode}-v260-{f}';assert len(lines(d,'HEADCEILING '))==3 and lines(d,'HEADCEILING ')==lines(rt,'HEADCEILING ')
   print(f,'PASS three actual attempted vertical jumps under paused heads safely blocked; same retail/diagnostic root state')
print('PASS native bird profile and contact regression suite')
