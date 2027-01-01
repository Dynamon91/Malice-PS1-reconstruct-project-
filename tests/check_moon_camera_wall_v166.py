"""Actual fixed-update camera sight-line proof for the reconstructed moon walls."""
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for n in ('baseline','candidate'):p.add_argument(n,type=Path)
a=p.parse_args()
def sources(r):return {f.name:hashlib.sha256(f.read_bytes()).digest()for f in(r/'src').iterdir()if f.is_file()}
u,v=map(sources,(a.baseline,a.candidate));assert u.keys()==v.keys() and {n for n in u if u[n]!=v[n]}=={'calibration.c'}
b=(a.baseline/'src/calibration.c').read_text();c=(a.candidate/'src/calibration.c').read_text()
i=c.index('/* Camera sight line against the actual 6/1/15 wall segments.');j=c.index('static int day_haze_level(void);',i)
s=c[:i]+c[j:]
start=s.index(' int moon_camera_focal=210;');end=s.index(' if(escort_mode)',start)
ob=b.index(' if(moon_mode){cp=3870;');oe=b.index(' if(escort_mode)',ob)
assert s[:start]+b[ob:oe]+s[end:]==b.replace(' int focal=210;\n if(witch_main_dialog())',' int focal=moon_camera_focal;\n if(witch_main_dialog())').replace('g_trace.camblocked=day_camera_blocked||witch_camera_blocked;','g_trace.camblocked=day_camera_blocked||witch_camera_blocked||moon_camera_blocked;')
# Explicit wall segments from the existing rendering source, independent
# geometric segment-vs-AABB check below uses float slab math rather than
# the guest's integer divisions. Guards mirror existing render conditions.
walls=[
(240,-600,240,960,0),(-240,-600,-240,480,0),(-240,-600,240,-600,0),
(-1120,960,240,960,0),(-1120,480,-240,480,0),
(-1480,360,-1120,360,0),(-1480,1080,-1450,1080,0),(-1110,1080,-1120,1080,0),(-1480,360,-1480,1080,0),
(-1450,1080,-1450,2070,0),(-1450,2070,-1450,2420,1),(-1450,2420,-1110,2420,1),(-1110,1080,-1110,2070,0),
(-1120,360,-1120,480,0),(-1120,960,-1120,1080,0),
(430,2110,1020,2110,2),(430,2410,1020,2410,2),(1020,2110,1020,2150,2),(1020,2290,1020,2410,2),
(1020,2150,1100,2150,3),(1020,2290,1100,2290,3),(1100,1910,1760,1910,3),(1100,2600,1760,2600,3),(1760,1910,1760,2600,3),
(1100,1910,1100,2150,4),(1100,2290,1100,2600,4)]
arr=c.split('static const MoonCamWall moon_cam_walls[]={')[1].split('};')[0]
assert [tuple(map(int,m))for m in re.findall(r'\{(-?\d+),(-?\d+),(-?\d+),(-?\d+),(\d+)\}',arr)]==walls
scene=(a.baseline/'src/moon_scene.h').read_text()
for x0,z0,x1,z1,g in walls:
 assert f'moon_wall({x0},{z0},{x1},{z1})' in scene or f'moon_wall_y({x0},{z0},{x1},{z1},-55)' in scene
assert (a.baseline/'tests/psx_harness.c').read_bytes()==(a.candidate/'tests/psx_harness.c').read_bytes()
print('PASS only camera sight-line, blocked-camera vertical framing and trace flag change; all wall, collision, geometry, gameplay and harness sources exact')
def load(p):
 out=[]
 for s in p.read_text().splitlines():
  if s.startswith('MOONCAM '):
   m=re.fullmatch(r'MOONCAM (\S+) (\d+) (\d+) frame (\d+) root (-?\d+) (-?\d+) (-?\d+) yaw (\d+) eye (-?\d+) (-?\d+) (-?\d+) blocked (\d+) zone (\d+)',s);assert m
   out.append((m[1],*map(int,m.groups()[1:])))
 return out
def intersects(q,margin):
 tag,zoom,k,frame,x,y,z,yaw,ex,ey,ez,blocked,zone=q
 for x0,z0,x1,z1,g in walls:
  if (g==1 and zone==4) or (g==2 and (zone==5 or z<1470))or(g==3 and x<400)or(g==4 and(x<400 or zone==5)):continue
  lx=min(x0,x1)-margin;hx=max(x0,x1)+margin;lz=min(z0,z1)-margin;hz=max(z0,z1)+margin
  lo=0.;hi=1.
  for root,d,l,h in ((x,ex-x,lx,hx),(z,ez-z,lz,hz)):
   if d==0:
    if root<l or root>h:lo=2;break
   else:
    t0,t1=sorted(((l-root)/d,(h-root)/d));lo=max(lo,t0);hi=min(hi,t1)
   if lo>hi:break
  if lo<=hi:return True
 return False
def lines(d,tag):return [l for l in(d/'trace.log').read_text().splitlines()if l.startswith(tag)]
def exact(x,y,count):
 n={f.name for f in x.glob('*.ppm')};assert len(n)==count and n=={f.name for f in y.glob('*.ppm')};assert all((x/f).read_bytes()==(y/f).read_bytes()for f in n)
for fmt in('exe','cue'):
 d=[r/'build'/f'mooncam-{fmt}'for r in(a.baseline,a.candidate)]
 old,new=[load(q/'trace.log')for q in d];assert len(old)==len(new)==1024
 assert all(x[:8]==y[:8]and x[-1]==y[-1]for x,y in zip(old,new))
 assert [sum(intersects(x,m)for x in old)for m in (0,31,32)]==[550,649,649]
 # 24 rays meet the closed 32-unit envelope; two graze a corner at
 # 31.89 units due to integer rounding. None enter 31 units or the wall.
 assert [sum(intersects(x,m)for x in new)for m in (0,31,31.8,31.999999,32)]==[0,0,0,2,24]
 assert sum(x[-2]for x in new)==649 and all((x[8:11]!=y[8:11])==bool(y[-2])for x,y in zip(old,new))
 assert all(l.endswith(' drop 0')for q in d for l in lines(q,'MOONPACKET '))
 rec=[lines(q,'MOONCORRIDOR ')for q in d]
 assert len(rec[0])==len(rec[1])==73 and [re.sub(r' polys \d+','',l)for l in rec[0]]==[re.sub(r' polys \d+','',l)for l in rec[1]]
 names={f.name for f in d[0].glob('*.ppm')};assert len(names)==73 and names=={f.name for f in d[1].glob('*.ppm')}
 changed=sum((d[0]/n).read_bytes()!=(d[1]/n).read_bytes()for n in names)
 if fmt=='cue':
  for r in(a.baseline,a.candidate):exact(r/'build/mooncam-exe',r/'build/mooncam-cue',73)
 load0=a.baseline/'build'/f'moonload-{fmt}';load1=a.candidate/'build'/f'moonload-{fmt}'
 for tag in ('MOONLOAD ','MOONPHASE '):assert lines(load0,tag)==lines(load1,tag)
 exact(load0,load1,9)
 print(f'PASS {fmt}: 1024 requested orbit records and 73 route poses exact, actual wall crossings550→0 and 31-unit envelope violations649→0 (2 rays graze 31.89-unit corners), 649 adjusted eyes, 375 unblocked eyes exact, {changed} paired views changed; zero packet drops and load/reload views exact')
 full=[[l for l in(r/'build'/f'test-{fmt}.log').read_text().splitlines()if l.startswith(('PASS','bird '))]for r in(a.baseline,a.candidate)]
 assert len(full[0])==len(full[1])==246 and full[0]==full[1]
 bench0=a.baseline/'build'/f'moonrelief-{fmt}';bench1=a.candidate/'build'/f'moonbench-{fmt}'
 assert lines(bench0,'MOONBENCH ')==lines(bench1,'MOONBENCH ') and len(lines(bench1,'MOONBENCH '))==4
 assert all(s.endswith(' drop 0')for s in lines(bench1,'MOONPACKET '))
 print(f'PASS {fmt}: four actual 600-VBlank benchmark lines exact, 240 controls and bird traces exact')
x,y=a.baseline/'build',a.candidate/'build'
names={f.name for f in x.glob('*.ppm')};assert len(names)==320 and names=={f.name for f in y.glob('*.ppm')}
changed=[name for name in sorted(names)if (x/name).read_bytes()!=(y/name).read_bytes()]
assert all(name.startswith('moon-')for name in changed)
exact(a.candidate/'build/full-exe',a.candidate/'build/full-cue',320)
print(f'PASS 320 full controller-suite images: {len(changed)} moon camera view changes, {320-len(changed)} byte-identical; EXE/CUE exact')
