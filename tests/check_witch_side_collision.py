"""Fresh native witch-house side collision proof."""
from pathlib import Path
import argparse,hashlib
import numpy as np
p=argparse.ArgumentParser()
for n in ('baseline','candidate','probe','older_cat','older_sand'):p.add_argument(n,type=Path)
a=p.parse_args()
def sha(r):return {f.name:hashlib.sha256(f.read_bytes()).digest()for f in(r/'src').iterdir()if f.is_file()}
b,c=map(sha,(a.baseline,a.candidate));assert b.keys()==c.keys() and {n for n in b if b[n]!=c[n]}=={'cat_witch.h'}
old=(a.baseline/'src/cat_witch.h').read_text();new=(a.candidate/'src/cat_witch.h').read_text()
assert 'yy[]={0,-210,-430,-625,-805},ww[]={235,275,315,470,580},depths[]={300,320,350,380,390}'in old
assert 'witch_house_y[]={0,-210,-430,-625,-805}'in new and 'witch_house_w[]={235,275,315,470,580},witch_house_depth[]={300,320,350,380,390}'in new
render=lambda s:s[s.index('static void witch_architecture(void)'):]
n=render(new).replace('witch_house_y','yy').replace('witch_house_w','ww').replace('witch_house_depth','depths')
o=render(old).replace(' static const short yy[]={0,-210,-430,-625,-805},ww[]={235,275,315,470,580},depths[]={300,320,350,380,390};\n','')
assert n==o
assert (a.baseline/'tests/psx_harness.c').read_bytes()==(a.candidate/'tests/psx_harness.c').read_bytes()
print('PASS only cat_witch.h guest changes, shared original facade ring values and renderer exact')
# Independently enumerate local integer root centers. Unsafe means inside or
# within a 112-unit Euclidean disk of at least one of the low three trapezoids.
X,Z=np.meshgrid(np.arange(-600,601,dtype=np.int64),np.arange(6708,7251,dtype=np.int64))
D=Z-6820;unsafe=np.zeros(X.shape,bool);covered=np.zeros(X.shape,bool)
for w,d in[(235,300),(275,320),(315,350)]:
 back=w*3//4;poly=[(-w,0),(w,0),(back,d),(-back,d)]
 ins=np.ones(X.shape,bool);near=np.zeros(X.shape,bool)
 for i,(x0,z0)in enumerate(poly):
  x1,z1=poly[(i+1)%4];dx,dz=x1-x0,z1-z0;px,pz=X-x0,D-z0;cross=dx*pz-dz*px;dot=px*dx+pz*dz;L=dx*dx+dz*dz
  ins&=cross>=0
  near|=((dot<0)&(px*px+pz*pz<112**2))|((dot>L)&((X-x1)**2+(D-z1)**2<112**2))|((dot>=0)&(dot<=L)&(cross*cross<112**2*L))
 unsafe|=ins|near
 covered|=(D>=-112)&(D<=d+112)&(4*d*abs(X)+w*D<4*d*(w+115))
oldguard=(Z>6680)&(abs(X)<270)
assert (X.size,unsafe.sum(),(unsafe&~oldguard).sum(),(unsafe&~(oldguard|covered)).sum())==(652143,417474,125336,0)
print('PASS independent radial-clearance coverage: 652143 reachable local integer centers,417474 unsafe within112 of low trapezoids; old local door guard accepted125336, new0')
def lines(d,tag):return [l for l in(d/'trace.log').read_text().splitlines()if l.startswith(tag)]
def exact(x,y,count):
 n={f.name for f in x.glob('*.ppm')};assert len(n)==count and n=={f.name for f in y.glob('*.ppm')}
 assert all((x/f).read_bytes()==(y/f).read_bytes()for f in n)
for fmt in('exe','cue'):
 for r in(a.baseline,a.candidate):assert sum(l.startswith('PASS')for l in(r/'build'/f'test-{fmt}.log').read_text().splitlines())==240
 d=[a.probe/'build'/f'witchside-{mode}-{fmt}'for mode in('before','after')]
 for after,q in enumerate(d):
  want=['WITCHSIDE post repeat x 242 y 0 z 6680 yaw 0','WITCHSIDE start x 462 y 0 z 6955 yaw 0',f'WITCHSIDE walk x {407 if after else 275} y 0 z 6955 blocked {35 if after else 23}',f'WITCHSIDE jump x {407 if after else 275} y 0 z 6955 apex -132 blocked 30',f'WITCHSIDE retreat x {539 if after else 407} y 0 z 6955']
  assert lines(q,'WITCHSIDE ')==want
  assert lines(q,'PASS WITCHSIDE ')==['PASS WITCHSIDE native side approach/blocked jump/retreat']
  if fmt=='cue':exact(q,a.probe/'build'/f'witchside-{"after" if after else "before"}-exe',4)
 assert (d[0]/'witchside-start.ppm').read_bytes()==(d[1]/'witchside-start.ppm').read_bytes()
 print(f'PASS {fmt}: identical approach x462 z6955; old walk x275/head penetrates wall, new x407/35 blocked; jump apex-132/30 blocked exact, retreat132 retained')
 for mode,tag,num,nrec in [('catmodel','CATMODEL ',8,8),('catframe','CATFRAME ',52,52),('pondjump','PONDJUMP ',23,23),('pondjump-side','PONDJUMP ',23,23),('dayfoeloop','DAYFOELOOP ',32,256),('daylateleaves','DAYLATELEAVES ',32,256),('witchpath','WPATH ',16,7)]:
  x,y=[r/'build'/f'{mode}-{fmt}'for r in(a.baseline,a.candidate)];exact(x,y,num);u,v=lines(x,tag),lines(y,tag);assert len(u)==len(v)==nrec and u==v
  if mode=='witchpath':assert lines(x,'WITCHCAM ')==lines(y,'WITCHCAM ') and len(lines(x,'WITCHCAM '))==10
 x,y=[r/'build'/f'catgait-after-{fmt}'for r in(a.older_cat,a.candidate)]
 assert lines(x,'CATGAIT ')==lines(y,'CATGAIT ') and len(lines(x,'CATGAIT '))==3
 for obj in('trunk','rock'):
  x,y=[r/'build'/f'sandblock-after-{obj}-{fmt}'for r in(a.older_sand,a.candidate)];exact(x,y,5);assert lines(x,'SANDBLOCK ')==lines(y,'SANDBLOCK ')
 print(f'PASS {fmt}: 186 prior model/witch/day views plus10 sand collision views and all tagged states exact; feline gait state exact; 240 control checks')
exact(a.baseline/'build',a.candidate/'build',320)
print('PASS all 320 fresh controller-suite images byte-identical to v0.159')
