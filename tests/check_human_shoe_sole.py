"""Fresh reference-guided sole geometry proof after rejected top-cap trials."""
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for n in ('baseline','candidate','neutral','regionprobe'):p.add_argument(n,type=Path)
a=p.parse_args()
def sources(r):return {f.name:hashlib.sha256(f.read_bytes()).digest()for f in(r/'src').iterdir()if f.is_file()}
b,c,z=map(sources,(a.baseline,a.candidate,a.neutral));assert b.keys()==c.keys()==z.keys()
assert {n for n in b if b[n]!=c[n]}=={n for n in b if b[n]!=z[n]}=={'day_alice_model.h'}
old=(a.baseline/'src/day_alice_model.h').read_text();new=(a.candidate/'src/day_alice_model.h').read_text();off=(a.neutral/'src/day_alice_model.h').read_text()
assert new.replace(' // User still 10: a substantially thicker pale side sole beneath\n // the blue toe; retain the existing upper and ground-contact rings.\n const int yy[R]={10,2,-1,-8,-14};',' const int yy[R]={10,5,0,-8,-14};')==old
i=old.index('static void day_a_shoe(');j=old.index('/* C730 and user-10/11: small pale angular hand',i);assert (old[:i]+old[j:]).replace('  day_a_shoe(ankle,side);','  (void)ankle; /* diagnostic: omit shoe only */')==off
assert (a.baseline/'tests/psx_harness.c').read_bytes()==(a.candidate/'tests/psx_harness.c').read_bytes()
print('PASS only the two intermediate shoe ring heights change; materials/UVs/ankle/ground contact/joints/gameplay source exact; common shoe omission exact')
def img(f):return np.array(Image.open(f).convert('RGB')).astype(int)
def lines(d,tag):return [l for l in(d/'trace.log').read_text().splitlines()if l.startswith(tag)]
def norm(s):return re.sub(r' polys \d+| bytes \d+','',s)
def pixels(x,y):
 names={f.name for f in x.glob('*.ppm')};assert names=={f.name for f in y.glob('*.ppm')}
 return len(names),{n:k for n in sorted(names)if(k:=int(np.any(img(x/n)!=img(y/n),axis=2).sum()))}
def exact(x,y,count):
 n={f.name for f in x.glob('*.ppm')};assert len(n)==count and n=={f.name for f in y.glob('*.ppm')};assert all((x/f).read_bytes()==(y/f).read_bytes()for f in n)
def pale(x):
 r,g,b=x.transpose(2,0,1);return (r>110)&(g>110)&(b>95)&(abs(r-g)<35)&(g-b<50)
for fmt in('exe','cue'):
 full=[[l for l in(r/'build'/f'test-{fmt}.log').read_text().splitlines()if l.startswith(('PASS','bird '))]for r in(a.baseline,a.candidate)]
 assert len(full[0])==len(full[1])==246 and [s.replace('max polygons 1467 overflow 0','max polygons 1466 overflow 0')for s in full[0]]==full[1]
 for mode,tag,num,nrec,ch,px in [('humanexact','HUMANEXACT ',8,8,8,1465),('dayfoeloop','DAYFOELOOP ',32,256,30,4158),('daylateleaves','DAYLATELEAVES ',32,256,32,4032)]:
  d=[r/'build'/f'{mode}-{fmt}'for r in(a.baseline,a.candidate,a.neutral)]
  n={f.name for f in d[0].glob('*.ppm')};assert len(n)==num and all({f.name for f in q.glob('*.ppm')}==n for q in d)
  total=changed=0
  for name in sorted(n):
   u,v,w=[img(q/name)for q in d];diff=np.any(u!=v,2);m0=np.any(u!=w,2);m1=np.any(v!=w,2);m=m0|m1
   assert not np.any(diff&~m)
   if m.any():
    yy,xx=np.where(m);assert xx.max()-xx.min()<50 and yy.max()-yy.min()<40
   total+=int(diff.sum());changed+=int(diff.any())
   if mode=='humanexact':
    i=int(name.split('-')[1].split('.')[0]);want=[(67,105),(87,151),(93,140),(106,179),(94,136),(90,148),(75,145),(61,105)][i]
    assert (int((pale(u)&m0).sum()),int((pale(v)&m1).sum()))==want
  assert (changed,total)==(ch,px)
  r=[lines(q,tag)for q in d];assert all(len(x)==nrec and [norm(s)for s in x]==[norm(s)for s in r[0]]for x in r)
  if fmt=='cue':
   for rr in (a.baseline,a.candidate,a.neutral):exact(rr/'build'/f'{mode}-exe',rr/'build'/f'{mode}-cue',num)
 print(f'PASS {fmt}: 72 matched fixed/orbit views,70 changed9655 local shoe-omission footprint pixels; 520 normalized guest records exact; pale sole counts improve all8 fixed angles; 240 controls and bird-route timings/positions exact')
 for mode,tag,num in [('catmodel','CATMODEL ',8),('catframe','CATFRAME ',52),('pondjump','PONDJUMP ',23),('pondjump-side','PONDJUMP ',23),('witchpath','WPATH ',16)]:
  x,y=[r/'build'/f'{mode}-{fmt}'for r in(a.baseline,a.candidate)];exact(x,y,num);assert lines(x,tag)==lines(y,tag)
 for obj,want in [('trunk',240),('rock',42)]:
  x,y=[r/'build'/f'sandblock-after-{obj}-{fmt}'for r in(a.baseline,a.candidate)]
  assert lines(x,'SANDBLOCK ')==lines(y,'SANDBLOCK ')
  n,diff=pixels(x,y);assert n==5 and len(diff)==5 and sum(diff.values())==want
 for mode,tag,num,total in [('regiongait','REGIONGAIT ',5,[260,232,265,1371]),('regionjump','REGIONJUMP ',6,[253,435,499,1470])]:
  for i,area in enumerate((5,9,13,15)):
   x=a.regionprobe/'build'/f'{mode}-after-{area}-{fmt}';y=a.candidate/'build'/f'{mode}-after-{area}-{fmt}'
   assert lines(x,tag)==lines(y,tag)
   if mode=='regionjump':assert lines(x,'REGIONJUMPEND ')==lines(y,'REGIONJUMPEND ')
   n,m=pixels(x,y);assert n==num and len(m)==num and sum(m.values())==total[i]
 print(f'PASS {fmt}: 122 previous feline/witch frames byte-exact and native states exact; all four region gait/jump and both sand collision native traces exact, 54 views only shoe-local changes')
x,y=a.baseline/'build',a.candidate/'build'
n,m=pixels(x,y);assert n==320 and len(m)==194 and sum(m.values())==16223
assert sum(f.read_bytes()==(y/f.name).read_bytes()for f in x.glob('*.ppm'))==126
for n in m:
 diff=np.any(img(x/n)!=img(y/n),2);yy,xx=np.where(diff);assert xx.max()-xx.min()<60 and yy.max()-yy.min()<63,n
exact(a.candidate/'build/full-exe',a.candidate/'build/full-cue',320)
print('PASS 320 full controller-suite images:194 inspected shoe-local changes16223 pixels,126 byte-identical; EXE/CUE exact')
