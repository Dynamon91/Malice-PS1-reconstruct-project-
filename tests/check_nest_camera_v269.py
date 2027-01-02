from pathlib import Path
import math,re,sys
b,c,ba=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {n for n in a if a[n]!=z[n]}=={'calibration.c'}
lines=lambda r,k:[s for s in (r/'trace.log').read_text().splitlines()if s.startswith(k)]
def audit(p):
 rows=[s.split()for s in lines(p,'NESTCAM ')];assert len(rows)==1024
 prev=None;d=[];hits=[0,0,0]
 for s in rows:
  x,y,z=map(int,s[s.index('root')+1:s.index('root')+4]);eye=tuple(map(int,s[s.index('eye')+1:s.index('eye')+4]));ex,ey,ez=eye;key=tuple(s[1:3])
  if prev and key==prev[0]:d.append(math.dist(prev[1],eye))
  prev=key,eye
  for i,(plane,lo,hi,yl,yh) in enumerate([(6050,710,2630,-1340,-310),(5830,710,1470,-910,-310),(5750,1450,1840,-600,-310)]):
   if z<plane<ez:
    t=(plane-z)/(ez-z);xx=x+(ex-x)*t;yy=y-120+(ey-y+120)*t
    if lo<=xx<=hi and yl<=yy<=yh:hits[i]+=1
 return rows,hits,max(d),sum(int(s[-1])for s in rows)
for f in ('exe','cue'):
 x=ba/f'baseline-{f}';y=c/'build'/f'camera-v269-{f}'
 aa,ha,da,ba0=audit(x);zz,hz,dz,bz=audit(y)
 assert ha==[217,59,126] and hz==[0,0,0] and da<=38.1 and dz<=52 and bz==336
 assert [s[:s.index('eye')]+s[s.index('yaw'):s.index('blocked')]for s in aa]==[s[:s.index('eye')]+s[s.index('yaw'):s.index('blocked')]for s in zz]
 assert all(int(s.split()[-1])==0 for s in lines(y,'BIRDHEAD '))
 print(f,'PASS 1024 actual rays, three plane crossings',ha,'->',hz,'corrected',bz,'max adjacent eye displacement',round(da,2),'->',round(dz,2),'control yaw/root exact')
 for mode,n in [('full',322),('camera',96)]:
  u=b/'build'/f'full-v268-{f}' if mode=='full' else x
  v=c/'build'/f'{mode}-v269-{f}'
  names=sorted((u/'build').glob('*.ppm' if mode=='full' else 'birdhead-*.ppm'));assert len(names)==n
  changes=[p.name for p in names if p.read_bytes()!=(v/'build'/p.name).read_bytes()]
  if f=='cue':
   for p in names:
    assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes()
    q=v/'build'/p.name;assert q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  k=('PASS ','LEG ','bird ','head ','exit ','BIRD ','FLY ','FRONTPHASE')
  assert lines(u,k)==lines(v,k)
  print(f,'PASS',mode,n,'views',len(changes),'changed; normal route and controls exact',changes[:10])
 u=b/'build'/f'endurance-v268-{f}';v=c/'build'/f'endurance-v269-{f}';k=('STRESS ','PASS STRESS ');a=lines(u,k);z=lines(v,k);assert len(a)==len(z) and [re.sub(r'peakpoly \d+','peakpoly <render>',q)for q in a]==[re.sub(r'peakpoly \d+','peakpoly <render>',q)for q in z];dif=[(i,j)for i,j in zip(a,z)if i!=j];assert len(dif)==4 and all(int(re.search(r'peakpoly (\d+)',i).group(1))==int(re.search(r'peakpoly (\d+)',j).group(1))+1 for i,j in dif)
 print(f,'PASS endurance simulation/peak bytes exact, four per-area peak polygon counters reduced by one',lines(v,k)[-1])
print('PASS local camera ray correction and measured smoothness')
