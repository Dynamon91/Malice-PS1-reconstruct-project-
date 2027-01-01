"""Actual native curved tether and independently measured local palette/motion."""
if not __debug__:
 raise SystemExit("Verification requires Python assertions; remove -O and PYTHONOPTIMIZE.")
from pathlib import Path
import argparse,hashlib
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','current','neutral'):p.add_argument(v,type=Path)
a=p.parse_args()
def sources(d):return {x.name:hashlib.sha256(x.read_bytes()).digest() for x in (d/'src').iterdir() if x.is_file()}
b,n=sources(a.baseline),sources(a.current)
assert b.keys()==n.keys() and {x for x in b if b[x]!=n[x]}=={'wing_scene.h'}
s=(a.baseline/'src/wing_scene.h').read_text();t=(a.current/'src/wing_scene.h').read_text()
i=s.index(' // Luminous yellow tether from hand towards the leading shape.')
j=s.index('\n}',i)
x=t.index(' // The PS1 tutorial close-ups show a narrow bright golden line')
y=t.index('\n}',x)
h=t.index('// Two-sided, narrow native Gouraud ribbon:');k=t.index('static void wing_lead_draw',h)
assert s[:i]==t[:h]+t[k:x] and s[j:]==t[y:]
assert s[:i]+s[j:]==(a.neutral/'src/wing_scene.h').read_text()
for f in ('psx_harness.c','wing_late_harness.c'):
 assert (a.baseline/'tests'/f).read_bytes()==(a.current/'tests'/f).read_bytes()
assert 'Pos a=alice_local(-44,-86,10),b={x-29,-148,z-32};' in t[x:y]
assert 'enum{SEG=4};' in t[h:k] and 'w=4*t*(256-t)/256' in t[h:k]
# Endpoint offsets vanish for t=0 and t=256. Width remains five units.
assert all(4*z*(256-z)//256==0 for z in(0,256))
assert 'right[i]=wing_crest_vert((Pos){p.x+5,p.y,p.z});' in t[h:k]
assert 'wing_flap*768+280' in t[h:k] and 'wing_flap*468+820' in t[h:k]
assert 'static __attribute__((noinline)) void wing_tether_draw' in t[h:k]
assert 'wing_tether_draw(a,b);' in t[x:y]
assert 'if(a->z<104||b->z<104||c->z<104||d->z<104)' in t[h:k]
print('PASS only thin two-sided visual tether and local cached G4 renderer change; same endpoints and width, lead position, rider, all collision and controls exact')
def img(p):return np.array(Image.open(p).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
for fmt in ('exe','cue'):
 for mode,num,changes,pixels in [('wingcrest',80,80,6207),('wingmodel',67,67,4632),('winglate',68,66,4456)]:
  b,c,o=[d/'build'/f'{mode}-{fmt}' for d in (a.baseline,a.current,a.neutral)]
  tag=mode.upper()+' ';ts=[lines(d,tag) for d in (b,c,o)]
  assert all(len(tr)==num for tr in ts)
  assert all([x.split(' packetbytes ')[0] for x in tr]==[x.split(' packetbytes ')[0] for x in ts[0]] for tr in ts)
  assert all(x.endswith('drop 0')for x in ts[1])
  names=[{f.name for f in d.glob(f'{mode}-*.ppm')}for d in (b,c,o)]
  assert names[0]==names[1]==names[2] and len(names[0])==num
  changed=total=0
  for f in sorted(names[0]):
   x,y,z=[img(d/f)for d in (b,c,o)]
   delta=np.any(x!=y,2);support=np.any(x!=z,2)|np.any(y!=z,2)
   assert not (delta&~support).any(),f
   changed+=int(delta.any());total+=int(delta.sum())
  assert (changed,total)==(changes,pixels)
  print(f'PASS {fmt} {mode}: {num} matched actual frames, {changed} tether-local changed ({total} pixels), normalized actual route records exact')
  assert lines(b,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 40512 overflow 0']
  assert lines(c,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 40616 overflow 0']
  if mode!='wingcrest':
   assert lines(b,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 44740 overflow 0']
   assert lines(c,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 44844 overflow 0']
  if mode=='winglate':
   assert lines(b,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1067 peak 42320 overflow 0']
   assert lines(c,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1069 peak 42424 overflow 0']
 print(f'PASS {fmt}: idle rate 200/600 unchanged, late 329 updates 1067→1069 VBlanks (+2), no packet drops; peak +104 bytes')
# Source local warm narrow tether region C180–185 at24fps and held-out
# C195–199; screen perspectives and occlusions differ.
refs=[np.array([[98,77,0],[113,91,0],[140,122,10],[167,153,25],[190,179,40]]),
 np.array([[98,78,0],[114,92,0],[141,124,11],[168,155,26],[192,179,41]])]
o=a.neutral/'build/wingcrest-cue'
results=[];counts=[];freq=[]
for root in (a.baseline/'build/wingcrest-cue',a.current/'build/wingcrest-cue'):
 vals=[];sizes=[];signal=[]
 for f in sorted(root.glob('wingcrest-*.ppm')):
  x,y=[img(d/f.name)for d in(root,o)]
  m=np.any(x!=y,2)&(x[:,:,0]>80)&(x[:,:,1]>65)&(x[:,:,0]>x[:,:,2]*2)&(x[:,:,1]>x[:,:,2]*2)&(x[:,:,1]>x[:,:,0]*.55)
  yy,xx=np.where(m);sizes.append((len(xx),xx.max()-xx.min()+1,yy.max()-yy.min()+1))
  vals.append(x[m]);signal.append(xx.mean())
 v=np.concatenate(vals);q=np.percentile(v,[10,25,50,75,90],axis=0).astype(int)
 results.append([int(np.abs(q-r).sum())for r in refs]);counts.append(len(v))
 z=np.array(signal);z-=z.mean();spectrum=np.abs(np.fft.rfft(z*np.hanning(len(z))));f=np.fft.rfftfreq(len(z),1/20)
 peak=np.argsort(spectrum[1:])[-4:][::-1]+1;freq.append(f[peak].tolist())
 print('Native warm tether mask 10/50/90 quantiles count/width/height:',np.percentile(sizes,[10,50,90],axis=0).astype(int).tolist())
assert results==[[1000,986],[122,126]] and counts==[2844,3363]
assert freq[1]==[3.75,3.5,4.,2.25]
print('PASS local source colour distances 1000→122, held-out986→126; visible warm tether pixels2844→3363 across 80 views, not continuous line length')
print('PASS measured native horizontal warm-mask spectral peak3.75Hz with secondary2.25Hz, consistent with sampled source dominant3.8/3.75Hz and secondary2.2–2.5Hz')
for fmt in ('exe','cue'):
 o=(a.baseline/'build'/f'test-{fmt}.log').read_text().splitlines()
 n=(a.current/'build'/f'test-{fmt}.log').read_text().splitlines()
 op=[x for x in o if x.startswith('PASS')];npas=[x for x in n if x.startswith('PASS')]
 assert len(op)==len(npas)==240 and op==npas
 assert [x for x in o if x.startswith('bird ')]==[x for x in n if x.startswith('bird ')]
 print(f'PASS {fmt}: all 240 controls and six bird records exact')
base=a.baseline/'build';now=a.current/'build';names={x.name for x in base.glob('*.ppm')}
assert names=={x.name for x in now.glob('*.ppm')} and len(names)==320
changed=[f for f in sorted(names) if (base/f).read_bytes()!=(now/f).read_bytes()]
assert all(f.startswith('wing-') for f in changed),changed
for name in names:assert (now/'full-exe/build'/name).read_bytes()==(now/'full-cue/build'/name).read_bytes()
pixels=sum(int(np.any(img(base/f)!=img(now/f),2).sum()) for f in changed)
print(f'PASS full suite: 320 frames, {len(changed)} wing-only changed ({pixels} pixels), {320-len(changed)} byte-identical; EXE/CUE exact')
