"""Native forehead-band material and geometry proof. User PS1 still 10 and C730."""
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for n in ('baseline','candidate','neutral'):p.add_argument(n,type=Path)
a=p.parse_args()
def sources(r):return {f.name:hashlib.sha256(f.read_bytes()).digest()for f in(r/'src').iterdir()if f.is_file()}
old,new,off=map(sources,(a.baseline,a.candidate,a.neutral))
assert old.keys()==new.keys()==off.keys()
assert {n for n in old if old[n]!=new[n]}=={'day_alice_model.h','day_alice_textures.h'}
assert {n for n in old if old[n]!=off[n]}=={'day_alice_model.h'}
b=(a.baseline/'src/day_alice_model.h').read_text();c=(a.candidate/'src/day_alice_model.h').read_text();z=(a.neutral/'src/day_alice_model.h').read_text()
i=b.index('    unsigned col=tint(0x3976d8');j=b.index('\n   }else if(face&&j>=3)',i)
ci=c.index('    // Source C730 and user still 10: narrow cyan highlight');cj=c.index('\n   }else if(face&&j>=3)',ci)
assert c[:ci].replace('yy[R]={-199,-194,-192,-184,-165','yy[R]={-199,-194,-190,-184,-165')==b[:i] and c[cj:]==b[j:]
assert 'if(day_hurt_timer&&(day_hurt_timer&4)){' in c[ci:cj]
assert b[i:j] in c[ci:cj].replace('     ','    ')
assert z==b[:b.index('   if(j==2){')]+'''   if(j==1||j==2){ /* common diagnostic omission of band and adjacent upper strip */'''+b[j:]
t0=(a.baseline/'src/day_alice_textures.h').read_text();t1=(a.candidate/'src/day_alice_textures.h').read_text()
def texture(s):
 m=re.search(r'(static const uint16_t day_alice_face\[4096\][^{]*\{)(.*?)(\};)',s,re.S);return m,[int(n,16)for n in re.findall(r'0x[0-9a-fA-F]{4}',m.group(2))]
m0,u=texture(t0);m1,v=texture(t1)
assert len(u)==len(v)==4096 and u[512:]==v[512:] and sum(x!=y for x,y in zip(u[:512],v[:512]))==512
assert t0[:m0.start()]==t1[:m1.start()] and t0[m0.end():]==t1[m1.end():]
assert all(v) and (10*63//78)==8
assert (a.baseline/'tests/psx_harness.c').read_bytes()==(a.candidate/'tests/psx_harness.c').read_bytes()
print('PASS sole material change uses 512 previously unaddressed face words; 2-unit upper band ring change, existing red damage-flash branch; common omission of upper strip and band; all other source exact')
def img(f):return np.array(Image.open(f).convert('RGB')).astype(int)
def lines(d,tag):return [l for l in(d/'trace.log').read_text().splitlines()if l.startswith(tag)]
def norm(s):return re.sub(r' polys \d+| bytes \d+','',s)
def exact(x,y,count):
 n={f.name for f in x.glob('*.ppm')};assert len(n)==count and n=={f.name for f in y.glob('*.ppm')};assert all((x/f).read_bytes()==(y/f).read_bytes()for f in n)
def blue(u):
 r,g,b=u.transpose(2,0,1);return (b>100)&(b>g+25)&(b>r+35)
for fmt in('exe','cue'):
 full=[[l for l in(r/'build'/f'test-{fmt}.log').read_text().splitlines()if l.startswith(('PASS','bird '))]for r in(a.baseline,a.candidate)]
 assert len(full[0])==len(full[1])==246
 for x,y in zip(*full):
  assert x==y or (x.startswith('PASS C daylight 600 VBlanks updates 120 max polygons ') and y.startswith('PASS C daylight 600 VBlanks updates 120 max polygons ')and x.endswith(' overflow 0')and y.endswith(' overflow 0')),(x,y)
 for mode,tag,num,nrec,ch,px in [('humanexact','HUMANEXACT ',8,8,8,1353),('dayfoeloop','DAYFOELOOP ',32,256,30,3875),('daylateleaves','DAYLATELEAVES ',32,256,32,3826)]:
  d=[r/'build'/f'{mode}-{fmt}'for r in(a.baseline,a.candidate,a.neutral)]
  n={f.name for f in d[0].glob('*.ppm')};assert len(n)==num and all({f.name for f in q.glob('*.ppm')}==n for q in d)
  total=changed=0
  for name in sorted(n):
   u,v,w=[img(q/name)for q in d];diff=np.any(u!=v,2);m0=np.any(u!=w,2);m1=np.any(v!=w,2);m=m0|m1
   assert not np.any(diff&~m),name
   if m.any():
    yy,xx=np.where(m);assert xx.max()-xx.min()<64 and yy.max()-yy.min()<40
   total+=int(diff.sum());changed+=int(diff.any())
   if mode=='humanexact':
    i=int(name.split('-')[1].split('.')[0]);want=[(171,227),(34,47),(70,103),(138,174),(161,206),(139,184),(86,117),(37,53)][i]
    assert (int((blue(u)&m0).sum()),int((blue(v)&m1).sum()))==want
  assert (changed,total)==(ch,px),(mode,changed,total)
  r=[lines(q,tag)for q in d];assert all(len(x)==nrec and [norm(s)for s in x]==[norm(s)for s in r[0]]for x in r)
  if fmt=='cue':
   for rr in (a.baseline,a.candidate,a.neutral):exact(rr/'build'/f'{mode}-exe',rr/'build'/f'{mode}-cue',num)
 print(f'PASS {fmt}: 72 matched fixed/orbit views, 70 changed 9054 pixels exclusively band and upper-strip omission footprint; 520 normalized guest records exact; blue counts increase all 8; 240 controls and all bird traces intact')
x,y=a.baseline/'build',a.candidate/'build'
names={f.name for f in x.glob('*.ppm')};assert len(names)==320 and names=={f.name for f in y.glob('*.ppm')}
changed=total=0
for name in sorted(names):
 u,v=img(x/name),img(y/name);diff=np.any(u!=v,2)
 if diff.any():
  yy,xx=np.where(diff);assert xx.max()-xx.min()<66 and yy.max()-yy.min()<50,name
  changed+=1;total+=int(diff.sum())
  assert name.startswith(('day-','escort-','fire-','moon-','sand-','wing-')),name
exact(a.candidate/'build/full-exe',a.candidate/'build/full-cue',320)
print(f'PASS 320 full controller-suite images: {changed} local changes, {total} pixels, {320-changed} byte-identical; EXE/CUE exact')
for fmt in ('exe','cue'):
 for mode,areas,counts,wants in [
  ('regiongait',(5,9,13,15),5,(519,408,400,876)),
  ('regionjump',(5,9,13,15),6,(519,470,784,989)),
  ('sandblock',('trunk','rock'),5,(109,191))]:
  for area,want in zip(areas,wants):
   d=[r/'build'/f'{mode}-after-{area}-{fmt}'for r in(a.baseline,a.candidate)]
   assert lines(d[0],mode.upper())==lines(d[1],mode.upper())
   n={f.name for f in d[0].glob('*.ppm')};assert len(n)==counts and n=={f.name for f in d[1].glob('*.ppm')}
   total=0
   for name in n:
    diff=np.any(img(d[0]/name)!=img(d[1]/name),axis=2);assert diff.any()
    yy,xx=np.where(diff);assert xx.max()-xx.min()<65 and yy.max()-yy.min()<50
    total+=int(diff.sum())
   assert total==want
   if fmt=='cue':exact(a.candidate/'build'/f'{mode}-after-{area}-exe',d[1],counts)
 print(f'PASS {fmt}: all four regional blocked-gait and directional-jump probes and both sand collisions retain exact tagged guest states; 54 local band changes across paired captures')
# The first textured trial stayed blue on the red flash. The final guest
# uses the previous red flat response for this phase, not blue texture tint.
for name,want in [('day-health2.ppm',24),('day-health3.ppm',30),('day-health4.ppm',25),('moon-orb-hit.ppm',48),('moon-final-zero.ppm',51),('fire-damage.ppm',45),('fire-late-puff.ppm',13)]:
 u,v=img(x/name),img(y/name);diff=np.any(u!=v,2)
 assert int(diff.sum())==want and np.all(v[:,:,0][diff]>v[:,:,2][diff]+30),name
print('PASS seven actual damaged frames retain red response throughout every changed local pixel; no dark-blue regression')
