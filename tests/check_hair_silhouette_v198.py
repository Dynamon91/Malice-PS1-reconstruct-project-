#!/usr/bin/env python3
"""Verify local compact ponytail geometry on actual native PS1 captures."""
from pathlib import Path
import hashlib,sys,re
import numpy as np
from PIL import Image
old,new,omit=map(Path,sys.argv[1:4])
def files(p):return {f.name:hashlib.sha256(f.read_bytes()).digest() for f in (p/'src').iterdir() if f.is_file()}
a,b,c=map(files,(old,new,omit));assert a.keys()==b.keys()==c.keys() and {n for n in a if a[n]!=b[n]}=={'day_alice_model.h'}
def no_tails(p):
 s=(p/'src/day_alice_model.h').read_text();i=s.index('static void day_a_tail(');j=s.index('static Pos day_bat_point',i)
 s=s[:i]+s[j:];t=' for(int side=-1;side<=1;side+=2)day_a_tail(side,bob,hair*side/2,lean);';assert s.count(t)==1
 return s.replace(t,' /* diagnostic omit only the two tails */')
assert no_tails(old)==no_tails(new)==(omit/'src/day_alice_model.h').read_text()
assert (old/'tests/psx_harness.c').read_bytes()==(new/'tests/psx_harness.c').read_bytes()
print('PASS source limited to existing two tails: all other meshes, materials, movement, collision and harness unchanged')
def p(d,mode,fmt):return d/'build'/f'{mode}-{fmt}'
def lines(d,t):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith(t)]
def pic(f):return np.array(Image.open(f).convert('RGB'))
def captures(d,tag=''):return {f.name:f for f in (d/'build').glob(tag+'*.ppm')}
def norm(s):return re.sub(r' polys \d+','',s)
for fmt in ('exe','cue'):
 x,y=[p(q,'full',fmt) for q in (old,new)];ctrl=[lines(q,('PASS','FLY','BIRD','bird ')) for q in (x,y)]
 assert ctrl[0]==ctrl[1] and sum(l.startswith('PASS')for l in ctrl[0])==240
 aa,bb=map(captures,(x,y));assert aa.keys()==bb.keys() and len(aa)==320
 changed=total=0
 for n in aa:
  u,v=pic(aa[n]),pic(bb[n]);d=np.any(u!=v,2)
  if d.any():
   yy,xx=np.where(d);assert n.startswith(('day-','moon-','sand-','fire-','escort-')) and xx.max()-xx.min()<120 and yy.max()-yy.min()<95,n
   changed+=1;total+=int(d.sum())
 assert (changed,total)==(200,136481)
 print(fmt,'PASS 240 controls, all flyer and bird records exact; 320 ordinary native views, 200 changed within local actor region, 136481 pixels, 120 exact')
 for m,t,num,want in [('humanexact','HUMANEXACT ',8,10786),('humanwalk','HUMANWALK ',31,33893)]:
  dirs=[p(q,m,fmt)for q in(old,new,omit)];ls=[lines(q,t)for q in dirs];assert ls[0]==ls[1] and all(len(l)==num for l in ls)
  assert [norm(l)for l in ls[0]]==[norm(l)for l in ls[2]]
  fs=[captures(q,m+'-')for q in dirs];assert fs[0].keys()==fs[1].keys()==fs[2].keys() and len(fs[0])==num
  total=area0=area1=0
  for name in sorted(fs[0]):
   u,v,o=[pic(f[name])for f in fs];d=np.any(u!=v,2);m0=np.any(u!=o,2);m1=np.any(v!=o,2)
   assert d.any() and not np.any(d&~(m0|m1)),name
   if m=='humanexact':assert m1.sum()<m0.sum(),name
   total+=int(d.sum());area0+=int(m0.sum());area1+=int(m1.sum())
  assert total==want
  print(fmt,m,'PASS',num,'exact records and views,',total,'changed pixels exclusively common tail omission support; visible areas',area0,'->',area1)
for m,t in [('full',''),('humanexact','humanexact-'),('humanwalk','humanwalk-')]:
 f,g=[captures(p(new,m,fmt),t)for fmt in ('exe','cue')];assert f.keys()==g.keys() and all(f[n].read_bytes()==g[n].read_bytes() for n in f);print(m,'EXE/CUE exact',len(f))
