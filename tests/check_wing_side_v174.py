import re,sys,math
from pathlib import Path
trees=[]
def check(value,message):
 if not value: raise SystemExit("FAIL "+message)
def load_trees(source):
 global trees
 src=source.read_text()
 a=src.index('static const WingTree wing_trees[]')
 b=src.index('};',a)
 trees=[tuple(map(int,m)) for m in re.findall(r'\{(-?\d+),(-?\d+),(\d+),(\d+)\}',src[a:b]) if abs(int(m[0]))>370]
 check(len(trees)==28,"side tree inventory")
# PSn00bSDK 0.24 trig integer polynomial, independent geometry implementation.
def sn(a):
 u=((a-1024+1024)&2047)-1024
 v=(u*u)>>6
 value=(v*(19900-((879*v)>>12)))>>16
 return value-4096 if a&2048 else 4096-value
def cs(a):return sn(a+1024)
def mul(a,b):return a*b>>12
def ring(t,j):
 x,z,r,h=t;seed=(abs(x)+z//13)&7;rim=[107,94,112,97,102,92,109,96]
 out=[]
 for i in range(8):
  rr=(r+(25 if j==0 else 0)-12*j)*rim[(i+seed+j)&7]//100
  out.append((x+mul(rr,cs(i*512))+j*(4+(seed&3)),z+mul(rr,sn(i*512))+j*((seed&3)-1)*6))
 return out
def half(v):return int(v/2)
def polys(t):
 x,z,r,h=t;seed=(abs(x)+z//13)&7
 p,q=ring(t,0),ring(t,1)
 out=[p,q]+[[p[i],p[(i+1)%8],q[(i+1)%8],q[i]] for i in range(8)]
 for i in range(5):
  k=(i*8//5+seed)&7;n=(k+1)%8;a=k*512+256
  tip=(x+mul(r+60,cs(a)),z+mul(r+60,sn(a)))
  ridge=(half(q[k][0]+q[n][0]),half(q[k][1]+q[n][1]))
  out.extend(([p[k],tip,ridge],[tip,p[n],ridge]))
 return out
def segdist(p,a,b):
 dx=b[0]-a[0];dy=b[1]-a[1]
 den=dx*dx+dy*dy
 k=0 if not den else max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/den))
 return math.hypot(p[0]-a[0]-dx*k,p[1]-a[1]-dy*k)
def polydist(p,poly):
 inside=False;d=1e9
 for i,a in enumerate(poly):
  b=poly[(i+1)%len(poly)];d=min(d,segdist(p,a,b))
  if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]:inside=not inside
 return 0 if inside else d
def measure(path):
 states=[]
 for line in Path(path).read_text().splitlines():
  if line.startswith('EDGE '):
   m=re.fullmatch(r'EDGE (\d+) root (-?\d+) (-?\d+) (\d+) keys (\d+) collisions (\d+) hp (\d+) hit (\d+) down (\d+) jump (\d+) land (\d+) heading (-?\d+) run (\d+) mask (\d+)',line)
   check(m is not None,"malformed edge trace")
   states.append(tuple(map(int,m.groups())))
 check(states and states[-1][3]==7900,"route reaches terminal Z")
 geometry=[(t,polys(t)) for t in trees]
 roots=0;swept=0;min_d=10000;min_swept=10000;unique=set();prior=None
 for n,x,y,z,*_ in states:
  near=[(t,ps) for t,ps in geometry if abs(z-t[1])<t[2]+150]
  if near:
   d=min(polydist((x,z),p) for t,ps in near for p in ps)
   min_d=min(min_d,d)
   if d==0:roots+=1;unique.update(t[:2] for t,ps in near if any(polydist((x,z),p)==0 for p in ps))
   if prior:
    a,b=prior;N=max(abs(a-x),abs(b-z),1)
    # 1-unit sampling along each actual root motion, in addition to endpoints.
    for i in range(N+1):
     xx=a+(x-a)*i/N;zz=b+(z-b)*i/N
     d=min(polydist((xx,zz),p) for t,ps in near for p in ps)
     min_swept=min(min_swept,d)
     if d==0:swept+=1;break
  prior=x,z
 print(path,len(states),'roots inside',roots,'unique trunks',len(unique),'swept segments entering',swept,'min clearance',round(min_d,2),'min swept',round(min_swept,2),'final hp/jumps/lands',states[-1][6],states[-1][9],states[-1][10])
 return states,roots,swept,min_d,min_swept
if __name__=='__main__':
 import argparse
 ap=argparse.ArgumentParser()
 ap.add_argument("baseline",type=Path);ap.add_argument("candidate",type=Path)
 ap.add_argument("probes",type=Path,help="directory with baseline-left[/baseline-left-cue] traces")
 ap.add_argument("--candidate-probes",type=Path)
 args=ap.parse_args();B=args.baseline;P=args.candidate
 load_trees(B/'src/wing_scene.h')
 old_trees=trees[:];load_trees(P/'src/wing_scene.h')
 check(trees==old_trees,"side tree centres and dimensions unchanged")
 oldtot=0;newswept=0;min_clear=1e9;max_dx=0;exe_states={}
 for fmt in ['exe','cue']:
  for mode in ['left','right','jump']:
   old=args.probes/('baseline-'+mode+('' if fmt=='exe' else '-cue'))/'trace.log'
   new=(args.candidate_probes or P/'build')/f'edge-{mode}-{fmt}'/'trace.log'
   a,ar,asw,_,_=measure(old);b,br,bsw,md,ms=measure(new)
   check(ar>0 and asw>0,"baseline reproduces visible side-trunk penetration")
   check(br==bsw==0 and md>25 and ms>25,"candidate side root and sampled path separated")
   check(len(a)==len(b)==562,"forward updates preserved")
   # y, z, keys, hazard count, hp, hit, down, jump, landing, heading,
   # run and original hazard mask identical; only spatial root x changes.
   check(all(x[:1]+x[2:]==y[:1]+y[2:] for x,y in zip(a,b)),"normal auto-run, jump, hazard, health and inputs exact")
   check(b[-1][6]==5 and b[-1][9]==b[-1][10]==(3 if mode=='jump' else 0),"health/jump/landing exact")
   dx=max(abs(y[1]-x[1]) for x,y in zip(b,b[1:]))
   check(dx<=18,"lookahead limits abrupt lateral displacement")
   max_dx=max(max_dx,dx)
   if fmt=='exe':exe_states[mode]=b
   else:
    check(b==exe_states[mode],"EXE/CUE actual edge states identical")
    e=(args.candidate_probes or P/'build')/f'edge-{mode}-exe'/'build'
    c=new.parent/'build'
    imgs={x.name:x for x in e.glob('*.ppm')};other={x.name:x for x in c.glob('*.ppm')}
    check(len(imgs)>40 and set(imgs)==set(other),"edge screenshot inventory")
    check(all(imgs[x].read_bytes()==other[x].read_bytes() for x in imgs),"EXE/CUE edge screenshots identical")
   oldtot+=ar;newswept+=bsw;min_clear=min(min_clear,ms)
   print(f"PASS {fmt} {mode}: {ar} penetrating roots → {br}; {asw} sampled swept segments → {bsw}; same 562 updates")
 for fmt in ['exe','cue']:
  a=B/'build';b=P/'build'
  for mode in ['wingcrest','wingmodel','winglate']:
   p=a/f'{mode}-{fmt}';q=b/f'{mode}-{fmt}'
   old={x.name:x for x in p.glob('*.ppm')};new={x.name:x for x in q.glob('*.ppm')}
   count={'wingcrest':80,'wingmodel':67,'winglate':68}[mode]
   check(len(old)==count and set(old)==set(new),"target frame inventory")
   check(all(old[x].read_bytes()==new[x].read_bytes() for x in old),"target path screenshots exact")
   def lines(path):return [l for l in path.read_text().splitlines() if l.startswith(('WINGMODEL ','WINGCREST ','WINGLATE ','WINGBENCH ','WINGSTRESS ','WINGLATEBENCH '))]
   check(lines(p/'trace.log')==lines(q/'trace.log'),"target guest state and packet/benchmark trace exact")
  def records(path):return [l for l in path.read_text().splitlines() if l.startswith(('PASS ','bird '))]
  r=records(a/f'test-{fmt}.log');t=records(b/f'test-{fmt}.log')
  check(sum(x.startswith("PASS ") for x in r)==240 and sum(x.startswith("bird ") for x in r)==6 and r==t,"240 controls and six bird records exact")
  print(f"PASS {fmt}: 215 standard wing views, target route and packet records, 240 controls + six bird records unchanged")
 old={x.name:x for x in (B/'build').glob('*.ppm')}
 for fmt in ['exe','cue']:
  new={x.name:x for x in (P/'build'/f'full-{fmt}'/'build').glob('*.ppm')}
  check(len(old)==320 and set(old)==set(new),"full screenshot inventory")
  check(all(old[x].read_bytes()==new[x].read_bytes() for x in old),"full screenshots unchanged")
  print(f"PASS {fmt}: all 320 ordinary native screenshots byte-identical")
 print(f"PASS total {oldtot} baseline penetrating roots vs zero; sampled swept minimum {min_clear:.2f} units; max lateral step {max_dx}; both formats")
