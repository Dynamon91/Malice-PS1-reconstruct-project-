"""Fresh reference-guided face-only texture and VRAM re-entry proof."""
from pathlib import Path
import argparse,hashlib,re,subprocess,tempfile
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for n in ('baseline','candidate','marker'):p.add_argument(n,type=Path)
p.add_argument('--source46075',type=Path);p.add_argument('--source46200',type=Path);a=p.parse_args()
def sources(r):return {f.name:hashlib.sha256(f.read_bytes()).digest()for f in(r/'src').iterdir()if f.is_file()}
b,c,m=map(sources,(a.baseline,a.candidate,a.marker))
assert b.keys()==c.keys()==m.keys()
assert {n for n in b if b[n]!=c[n]}=={n for n in b if b[n]!=m[n]}=={'cat_textures.h'}
pat=r'(static const uint16_t cat_face_tex\[4096\] __attribute__\(\(aligned\(4\)\)\)=\{)(.*?)(\};)'
def atlas(r):
 s=(r/'src/cat_textures.h').read_text();m=re.search(pat,s,re.S);assert m
 data=np.array([int(x,16)for x in re.findall(r'0x[0-9a-f]{4}',m[2])],dtype='<u2').reshape((64,64))
 return s,m,data
s,u,o=atlas(a.baseline);t,v,n=atlas(a.candidate);q,w,z=atlas(a.marker)
assert t[:v.start()]==s[:u.start()] and t[v.end():]==s[u.end():]
assert q[:w.start()]==s[:u.start()] and q[w.end():]==s[u.end():] and np.all(z==0x7c1f)
assert hashlib.sha256(o.tobytes()).hexdigest()=='ff039f2e74adf427e454157563742ba9d96f88bfd687af05208fb05639ef5c9a'
assert hashlib.sha256(n.tobytes()).hexdigest()=='e7d82b181b409c5254029eddf8d0935e963aeda62077336abd4230696c958fda'
yy,xx=np.where(o!=n)
assert len(xx)==1253 and (xx.min(),yy.min(),xx.max(),yy.max())==(0,10,63,45)
assert not (o==0).any()and not(n==0).any()
with tempfile.TemporaryDirectory()as d:
 r=Path(d);(r/'src').mkdir();(r/'src/cat_textures.h').write_text(s)
 subprocess.run(['python',str((a.candidate/'tools/make_cat_face.py').resolve())],cwd=r,check=True)
 assert (r/'src/cat_textures.h').read_text()==t
assert (a.baseline/'tests/psx_harness.c').read_bytes()==(a.candidate/'tests/psx_harness.c').read_bytes()
print('PASS 1253/4096 authored RGB555 face words change (rows10–45 only), all opaque; deterministic generator reproduces full atlas; geometry, UV, rig, gameplay and all other assets exact')
def img(f):return np.array(Image.open(f).convert('RGB')).astype(int)
def mask(ar):
 r,g,b=ar.transpose(2,0,1);return (r>=200)&(b>=200)&(g<=24)
def lines(d,tag):return [l for l in(d/'trace.log').read_text().splitlines()if l.startswith(tag)]
def pixels(x,y):
 names={f.name for f in x.glob('*.ppm')};assert names=={f.name for f in y.glob('*.ppm')}
 return len(names),{n:k for n in sorted(names)if(k:=int(np.any(img(x/n)!=img(y/n),axis=2).sum()))}
for fmt in ('exe','cue'):
 for root in(a.baseline,a.candidate):assert sum(l.startswith('PASS')for l in(root/'build'/f'test-{fmt}.log').read_text().splitlines())==240
 for mode,tag,num,changed,want in [('catmodel','CATMODEL ',8,6,428),('catframe','CATFRAME ',52,20,1805),('pondjump','PONDJUMP ',23,9,210),('pondjump-side','PONDJUMP ',23,21,538)]:
  d=[r/'build'/f'{mode}-{f}'for r,f in[(a.baseline,fmt),(a.candidate,fmt),(a.marker,'exe')]]
  names={f.name for f in d[0].glob('*.ppm')};assert len(names)==num and all({f.name for f in q.glob('*.ppm')}==names for q in d)
  total=ch=0
  for name in names:
   old,new,mark=[img(q/name)for q in d];diff=np.any(old!=new,axis=2)
   assert not np.any(diff&~mask(mark)),(mode,name)
   total+=int(diff.sum());ch+=int(diff.any())
  assert (ch,total)==(changed,want)
  t=[lines(q,tag)for q in d];assert all(len(x)==num and x==t[0]for x in t)
  if fmt=='cue':
   for r in(a.baseline,a.candidate):assert pixels(r/'build'/f'{mode}-exe',r/'build'/f'{mode}-cue')==(num,{})
 print(f'PASS {fmt}: 106 actual views, 56 changed, 2981 differences exclusively inside native opaque face marker; all 106 state/poly records and both formats exact;240 checks')
 d=[r/'build'/f'catreplay-{f}'for r,f in[(a.baseline,fmt),(a.candidate,fmt),(a.marker,'exe')]]
 for r in d:assert (r/'catreplay-before.ppm').read_bytes()==(r/'catreplay-after.ppm').read_bytes()
 for typ in ('before','after'):
  old,new,mark=[img(q/f'catreplay-{typ}.ppm')for q in d];diff=np.any(old!=new,axis=2)
  assert diff.sum()==116 and not np.any(diff&~mask(mark))
 assert all(lines(q,'CATREPLAY ')==lines(d[0],'CATREPLAY ')for q in d)
 x,y=[r/'build'/f'forestreplay-{fmt}'for r in(a.baseline,a.candidate)]
 assert pixels(x,y)==(2,{}) and lines(x,'FORESTREPLAY ')==lines(y,'FORESTREPLAY ')
 for mode,tag in [('dayfoeloop','DAYFOELOOP '),('daylateleaves','DAYLATELEAVES ')]:
  x,y=[r/'build'/f'{mode}-{fmt}'for r in(a.baseline,a.candidate)]
  assert pixels(x,y)==(32,{})
  u,v=lines(x,tag),lines(y,tag);assert len(u)==len(v)==256 and u==v
 logs=[(r/'build'/f'test-{fmt}.log').read_text()for r in(a.baseline,a.candidate)]
 assert [s for s in logs[0].splitlines()if'600 VBlanks'in s]==[s for s in logs[1].splitlines()if'600 VBlanks'in s]
 print(f'PASS {fmt}: cat→day→cat re-entry byte-identical within each build, 116 face-only changes at matching entry; forest replay exact;64 prior day views and512 native states exact, five performance benchmarks exact')
n,m=pixels(a.baseline/'build',a.candidate/'build')
assert n==320 and m=={'cat-after-nest.ppm':32,'cat-flip.ppm':205,'cat-side.ppm':36,'cat-startle.ppm':32,'cat-swipe.ppm':32,'mushroom-land1.ppm':36,'mushroom-land2.ppm':36,'mushroom-land3.ppm':36,'witch-first.ppm':1,'witch-repeat.ppm':33,'witch-spores.ppm':13}
assert sum(f.read_bytes()==(a.candidate/'build'/f.name).read_bytes()for f in(a.baseline/'build').glob('*.ppm'))==309
print('PASS 320 full controller-suite images: 11 inspected face-local changes, 492 pixels, 309 byte-identical')
def green(f,box,threshold=25):
 x0,y0,x1,y1=box;r,g,b=img(f)[y0:y1,x0:x1].transpose(2,0,1)
 m=(g>r+threshold)&(g>b+threshold)&(g>60);y,x=np.where(m)
 return int(len(x)),int(x.max()-x.min()+1),int(y.max()-y.min()+1)
for view,box,want in [(2,(103,82,147,126),[(7,5,7),(10,5,7)]),(3,(128,125,144,141),[(19,11,5),(19,9,7)]),(4,(147,130,161,146),[(16,10,6),(17,8,8)]),(4,(164,130,178,146),[(17,10,7),(14,8,8)]),(5,(181,122,194,138),[(15,10,5),(24,9,7)]),(6,(193,83,225,129),[(7,4,6),(9,4,6)])]:
 q=[green(r/'build/catmodel-exe'/f'catmodel-{view}.ppm',box)for r in(a.baseline,a.candidate)]
 assert q==want
 print('PASS local iris crop view',view,box,'(green pixels,width,height)',q)
for src,box,want in [(a.source46075,(227,201,240,226),(100,10,22)),(a.source46200,(219,210,234,234),(119,13,21))]:
 if src:
  assert img(src).shape==(480,640,3) and green(src,box,22)==want
  print('PASS source local green eye crop',want,'directional shape only; perspective differs')
