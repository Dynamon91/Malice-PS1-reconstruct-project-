from pathlib import Path
from PIL import Image
import re,sys,numpy as np
b,c,qa=map(Path,sys.argv[1:]);src=lambda r:{p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()};a,z=src(b),src(c);assert a.keys()==z.keys() and {x for x in a if a[x]!=z[x]}=={'calibration.c'};assert b'if(!closeup&&!moon_phase&&moon_zone<=4)' in z['calibration.c'];assert b'?145:174' in z['calibration.c'] and b'cp=moon_zone?3584:3741;sp=moon_zone?1980:1667;' in z['calibration.c']
# The explicit original wall rays from v0.166, independent floating point slab intersection.
walls=[(240,-600,240,960,0),(-240,-600,-240,480,0),(-240,-600,240,-600,0),(-1120,960,240,960,0),(-1120,480,-240,480,0),(-1480,360,-1120,360,0),(-1480,1080,-1450,1080,0),(-1110,1080,-1120,1080,0),(-1480,360,-1480,1080,0),(-1450,1080,-1450,2070,0),(-1450,2070,-1450,2420,1),(-1450,2420,-1110,2420,1),(-1110,1080,-1110,2070,0),(-1120,360,-1120,480,0),(-1120,960,-1120,1080,0),(430,2110,1020,2110,2),(430,2410,1020,2410,2),(1020,2110,1020,2150,2),(1020,2290,1020,2410,2),(1020,2150,1100,2150,3),(1020,2290,1100,2290,3),(1100,1910,1760,1910,3),(1100,2600,1760,2600,3),(1760,1910,1760,2600,3),(1100,1910,1100,2150,4),(1100,2290,1100,2600,4)]
arr=z['calibration.c'].decode().split('static const MoonCamWall moon_cam_walls[]={')[1].split('};')[0];assert [tuple(map(int,m))for m in re.findall(r'\{(-?\d+),(-?\d+),(-?\d+),(-?\d+),(\d+)\}',arr)]==walls
print('PASS only the reconstructed lunar camera framing changes; existing wall ray geometry and collision source exact')
def intersects(s,margin):
 m=re.fullmatch(r'MOONCAM (\S+) (\d+) (\d+) frame (\d+) root (-?\d+) (-?\d+) (-?\d+) yaw (\d+) eye (-?\d+) (-?\d+) (-?\d+) blocked (\d+) zone (\d+)',s);assert m;x,y,z,ex,ey,ez,zone=map(int,[m[5],m[6],m[7],m[9],m[10],m[11],m[13]])
 for x0,z0,x1,z1,g in walls:
  if (g==1 and zone==4)or(g==2 and (zone==5 or z<1470))or(g==3 and x<400)or(g==4 and(x<400 or zone==5)):continue
  lx,hx=min(x0,x1)-margin,max(x0,x1)+margin;lz,hz=min(z0,z1)-margin,max(z0,z1)+margin;lo,hi=0.,1.
  for root,d,l,h in ((x,ex-x,lx,hx),(z,ez-z,lz,hz)):
   if d==0:
    if root<l or root>h:lo=2;break
   else:t0,t1=sorted(((l-root)/d,(h-root)/d));lo=max(lo,t0);hi=min(hi,t1)
   if lo>hi:break
  if lo<=hi:return True
 return False
lines=lambda p,k:[x for x in(p/'trace.log').read_text().splitlines()if x.startswith(k)];norm=lambda l:re.sub(r' (?:polys|bytes|max polygons|peak) \d+','',l)
for fmt in ('exe','cue'):
 x=b/'build'/f'mooncam-proof-v238-{fmt}';y=c/'build'/f'mooncam-proof-v238-{fmt}';old,new=lines(x,'MOONCAM '),lines(y,'MOONCAM ');assert len(old)==768 and old==new
 assert not any(intersects(l,31)for l in new);assert not any(intersects(l,0)for l in new)
 for k in ('MOONCORRIDOR ','MOONPACKET ','MOONBENCH '):assert list(map(norm,lines(x,k)))==list(map(norm,lines(y,k))),k
 p,q=lines(x,'MOONPACKET '),lines(y,'MOONPACKET ');assert len(p)==len(q)==768 and all(l.endswith('drop 0')for l in q)
 peak=lambda a:max(int(re.search(r' bytes (\d+)',l)[1])for l in a);print(fmt,'PASS 768 actual eye positions/rays byte identical, no wall or 31-unit envelope crossing, exact orbit state/benchmarks, zero drops; peak',peak(p),'to',peak(q))
 for mode,num in [('mooncam-proof',56),('full',320),('moonload',9)]:
  x=b/'build'/f'{mode}-v{237 if mode!="mooncam-proof" else 238}-{fmt}';y=c/'build'/f'{mode}-v238-{fmt}';names=sorted((x/'build').glob('*.ppm'));assert len(names)==num;changed=[]
  for v in names:
   newp=y/'build'/v.name
   if v.read_bytes()!=newp.read_bytes():changed.append(v.name)
   if fmt=='cue':assert v.read_bytes()==Path(str(v).replace('-cue','-exe')).read_bytes() and newp.read_bytes()==Path(str(newp).replace('-cue','-exe')).read_bytes()
  if mode=='mooncam-proof':assert len(changed)==26 and not any('-orbit-1-' in n for n in changed)
  if mode=='full':
   assert all(n.startswith('moon-')for n in changed);k=('PASS ','FLY ','FRONTPHASE','BIRD ');assert len(lines(x,k))==250 and lines(x,k)==lines(y,k)
  if mode=='moonload':assert changed==['moonload-corridor.ppm'];assert lines(x,('MOONLOAD ','MOONPHASE '))==lines(y,('MOONLOAD ','MOONPHASE '))
  print(fmt,'PASS',mode,num,'views,',len(changed),'changed; close-up/unrelated views retained and EXE/CUE identical')
 p=qa/'build'/f'endurance-v233-final-0x75bcd15-{fmt}';q=c/'build'/f'endurance-v238-{fmt}';a,z=lines(p,('STRESS ','PASS STRESS ')),lines(q,('STRESS ','PASS STRESS '));assert len(a)==len(z)==30
 normstress=lambda l:re.sub(r'peakbytes \d+|peakpoly \d+|\d+ requested VBlanks|maxpoly \d+','',l);assert list(map(normstress,a))==list(map(normstress,z));print(fmt,'PASS endurance physical states exact; last record:',z[-1])
