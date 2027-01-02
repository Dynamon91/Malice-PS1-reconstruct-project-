from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,o,n,dr,qa=map(Path,sys.argv[1:]);roots=[b,c,o,n];f='moon_textures.h';name='moon_atlas_stone'
def arr(p):return np.array(Image.open(p).convert('RGB'))
def records(p):return [l for l in p.read_text().splitlines()if l.startswith(('PASS ','MOON','FLY ','FRONTPHASE','BIRD '))]
def src(r):return {p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {x for x in a if a[x]!=z[x]}=={f}
def parse(r):
 s=(r/'src'/f).read_text();i=s.index(name+'_palette');j=s.index('};',i);p=np.array([int(x,16)for x in re.findall(r'0x[0-9a-f]{4}',s[i:j])]);i=s.index(name+'_indices');j=s.index('};',i);ids=np.array([int(x,16)for x in re.findall(r'0x[0-9a-f]{2}',s[i:j])]);return p,ids,s[j:]
p,a0,rem=parse(b);q,c0,rem2=parse(c);assert np.array_equal(p,q) and rem==rem2 and len(p)==71 and len(a0)==8192
A,C=p[a0].reshape(64,128),q[c0].reshape(64,128);assert np.array_equal(A[:,64:],C[:,64:]);diff=(A!=C);assert diff.sum()==3913;print('PASS 3913 wall-tile RGB555 words changed; 4096 trim words, palette and all other tiles/source unchanged')
for m in (o,n):
 p0,i0,_=parse(m);assert np.all(p0[i0].reshape(64,128)[diff]==0x7c1f)
for mode,num,nrec in [('full',320,250),('moonwall',56,835),('moonload',9,11)]:
 paths=[r/'build'/f'{"full-v236" if mode=="full" and r==b else mode+"-v237"}-exe'for r in roots];base=records(paths[0]/'trace.log');assert len(base)==nrec,(mode,len(base))
 for x in paths:assert records(x/'trace.log')==base,(mode,x)
 if mode=='moonwall':assert len([x for x in base if x.startswith('MOONPACKET ')])==768 and all(x.endswith('drop 0')for x in base if x.startswith('MOONPACKET '));print('PASS 768 actual orbit packet records and 3 benchmarks exact')
 views=sorted((paths[0]/'build').glob('*.ppm'));assert len(views)==num;changed=total=0
 for vp in views:
  old,new,om,nm=[arr(p/'build'/vp.name)for p in paths];d=(old!=new).any(2);sup=(old!=om).any(2)|(new!=nm).any(2);assert not(d&~sup).any(),vp.name
  if d.any():
   changed+=1;total+=int(d.sum())
   if mode=='full':assert vp.name.startswith('moon-'),vp.name
   if mode=='moonload':assert vp.name=='moonload-corridor.ppm',vp.name
  for i,p in enumerate(paths[:2]):assert np.array_equal([old,new][i],arr(Path(str(p).replace('-exe','-cue'))/'build'/vp.name)),vp.name
 for p in paths[:2]:assert records(p/'trace.log')==records(Path(str(p).replace('-exe','-cue'))/'trace.log')
 print('PASS',mode,num,'views,',changed,'changed,',total,'pixels exclusively within actual wall marker; records and format exact')
for fmt in ('exe','cue'):
 h=2166136261
 for w in C.ravel():
  for v in (int(w)&255,int(w)>>8):h=((h^v)*16777619)&0xffffffff
 log=(dr/'build'/f'wall-v237-vram-{fmt}'/'trace.log').read_text().splitlines();a=[l for l in log if l.startswith('PINKVRAM ')]
 assert a==[f'PINKVRAM {tag} count {i} hash {h:08x} bad 0 adjacent 0'for i,tag in enumerate(['cold','reload-1','reload-2'],1)],a
 print(fmt,'PASS actual 8192 stone and trim words plus 16384 neighboring words, 3 actual loads; hash',hex(h))
 p=qa/'build'/f'endurance-v233-final-0x75bcd15-{fmt}'/'trace.log';q=c/'build'/f'endurance-v237-{fmt}'/'trace.log';st=lambda f:[l for l in f.read_text().splitlines() if l.startswith(('STRESS ','PASS STRESS '))];a,z=st(p),st(q);assert len(a)==len(z)==30
 no_vblank=lambda s:re.sub(r'\d+ requested VBlanks','VBlanks',s);assert list(map(no_vblank,a))==list(map(no_vblank,z))
 print(fmt,'PASS actual endurance state exact; last record:',z[-1])
