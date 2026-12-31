"""Verify text-only changes to actual native controller captures and RGB555 packs."""
from pathlib import Path
import argparse,re,hashlib
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('old_font_captures',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v068/verify/src'))
p.add_argument('--source-frames',type=Path)
p.add_argument('--source-current',type=Path,default=Path('src'))
a=p.parse_args()
root=Path(__file__).resolve().parents[1]
def rgb(p):return np.array(Image.open(p).convert('RGB'))
def arrays(p):
 return {m[0]:m[1] for m in re.findall(r'static const uint16_t (\w+)\[\d+\].*?=\{(.*?)\};',p.read_text(),re.S)}
def decoded(s):
 data=[int(x,16) for x in re.findall(r'0x[0-9a-f]+',s)]
 out=[];i=0
 while i<len(data):
  c=data[i];i+=1
  if c&0x8000:out.extend([data[i]]*(c&0x7fff));i+=1
  else:out.extend(data[i:i+c]);i+=c
 return np.array(out,dtype=np.uint16).reshape(56,256)
def bbox(m):
 y,x=np.where(m);return int(x.min()),int(y.min()),int(x.max()),int(y.max())
def mask(w):
 r=w&31;g=(w>>5)&31;b=(w>>10)&31
 return (r>=5)&(g>=8)&(b>=8)
def local_diff(old,new,expected=None):
 m=(rgb(old)!=rgb(new)).any(2);n=int(m.sum())
 if expected is not None:assert bool(n)==expected,(old,n)
 assert not m[:155].any() and not m[216:].any() and not m[:,:25].any() and not m[:,281:].any(),(old,bbox(m))
 return n
old={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in a.source_baseline.iterdir() if f.is_file()}
new={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in a.source_current.iterdir() if f.is_file()}
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'cat_textures.h','cat_witch.h'}
o,n=[arrays(b/'cat_textures.h') for b in (a.source_baseline,a.source_current)]
names=[f'cat_witch_dialog{i}_tex' for i in range(12)]
assert set(o)==set(n) and [k for k in o if o[k]!=n[k]]==names
assert len(o)==24
w0,w1=[[decoded(a[k]) for k in names] for a in (o,n)]
print('PASS only 12 caption arrays changed; all 12 non-caption arrays and all other native source files byte-identical except caption quad')
oldscene=(a.source_baseline/'cat_witch.h').read_text()
assert (a.source_current/'cat_witch.h').read_text()==oldscene.replace('opaque bottom band, blue text revealed horizontally','subtitle band, blue text revealed horizontally').replace('25,155,25+width,155,25,211,25+width,211','25,160,25+width,160,25,216,25+width,216')
assert all(not w[:2].any() and not w[:,:3].any() and not w[:,-1].any() for w in w1)
assert all((w&0x8000==0).all() for w in w1)
print('PASS all 12 native RGB555 pages retain transparent margins and valid high bit; caption Y +5, texture, width/reveal, prompt, panel and gameplay code unchanged')
reference=[(330,0,0,(25,157,222,180),190),(350,5,0,(25,157,153,178),120),(350,5,1,(25,177,172,198),138),(370,10,0,(25,175,283,200),252)]
err=[0,0]
for sec,idx,row,roi,target in reference:
 if a.source_frames:
  im=np.array(Image.open(a.source_frames/f'C{sec}.png').convert('RGB').resize((320,240),Image.Resampling.LANCZOS)).astype(float)
  x,y,X,Y=roi;r,g,b=im[y:Y,x:X].transpose(2,0,1)
  bb=bbox((r>40)&(g>65)&(b>65)&(b>=r*.85)&(g>=r*.85))
  assert bb[2]-bb[0]+1==target,(sec,row,bb)
 m0=mask(w0[idx][row*17:(row+1)*17]);m1=mask(w1[idx][row*18:(row+1)*18])
 b0,b1=bbox(m0),bbox(m1);s0=b0[2]-b0[0]+1;s1=b1[2]-b1[0]+1;h0=b0[3]-b0[1]+1;h1=b1[3]-b1[1]+1
 assert abs(s1-target)<abs(s0-target) and h1>h0,(sec,row,s0,s1,h0,h1)
 err[0]+=abs(s0-target);err[1]+=abs(s1-target)
 print(f'PASS C{sec} line {row+1}: selected source width {target}, authored width {s0}->{s1}, bright glyph height {h0}->{h1}')
print(f'PASS selected four line-width absolute errors combined {err[0]}->{err[1]} pixels (local measure, not whole-game fidelity)')
for fmt in ('exe','cue'):
 base=a.old_font_captures/f'witchfont-{fmt}';cur=a.capture_root/f'witchfont-{fmt}'
 records=lambda x:[s for s in (x/'trace.log').read_text().splitlines() if s.startswith('WFONT ')]
 assert records(base)==records(cur) and len(records(cur))==15
 files=sorted(cur.glob('wfont-*.ppm'));assert len(files)==14
 assert {f.name for f in files}=={f'wfont-page-{i:02}.ppm' for i in range(1,13)}|{'wfont-prompt.ppm','wfont-reveal.ppm'}
 pixels=0
 for f in files:
  pixels+=local_diff(base/f.name,f,True)
  assert np.array_equal(rgb(f),rgb(a.capture_root/f'witchfont-{"cue" if fmt=="exe" else "exe"}'/f.name))
 # Reveal and prompt are captured at identical controller phases. The changed
 # reveal extent ends near x89 (less than half the greeting line).
 m=(rgb(base/'wfont-reveal.ppm')!=rgb(cur/'wfont-reveal.ppm')).any(2)
 assert bbox(m)[2]<100
 for f in ('wfont-reveal.ppm','wfont-prompt.ppm'):
  assert np.array_equal(rgb(base/f)[211:219,299:308],rgb(cur/f)[211:219,299:308])
 print(f'PASS {fmt}: all twelve pages, partial reveal and prompt; {pixels} changed pixels confined to caption bounds, exact control phases, no overflow')
 count=[0,0]
 for mode,wanted in [('catframe',52),('catmodel',8),('catground',4),('cattrunk',8),('catreplay',2),('forestreplay',2),('horizon',26),('witchpath',16),('witchactor',12),('witch-idle',32)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  fs=list(b.glob('*.ppm'));assert len(fs)==wanted,(mode,len(fs))
  for f in fs:
   change=mode=='witch-idle' or (mode=='witchpath' and f.stem.rsplit('-',1)[-1] in ('dialog','items','circle','square'))
   local_diff(f,c/f.name,change);count[change]+=1
 for side in ('left','right'):
  f=a.baseline/f'witch-entry/{side}-{fmt}/view.ppm';q=a.capture_root/f'witch-entry/{side}-{fmt}/view.ppm'
  local_diff(f,q,True);count[1]+=1
 assert count==[126,38]
 print(f'PASS {fmt}: 126 non-caption views exact, 38 conversation/idle/lateral captures changed only inside caption bounds')
 for f in (a.baseline/f'menuatlas-{fmt}').glob('*.ppm'):
  assert np.array_equal(rgb(f),rgb(a.capture_root/f'menuatlas-{fmt}'/f.name)),f
 print(f'PASS {fmt}: all 14 native menu/return views exact')
 log=(a.capture_root/f'test-{fmt}.log').read_text()
 assert sum(x.startswith('PASS') for x in log.splitlines())==240
 for s in ('PASS C witch 600 VBlanks, updates 300 max polygons 1274 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','bird approach move: 232 VBlanks, 45 simulation updates, x1485 z5583 y-310'):
  assert s in log
 print(f'PASS {fmt}: all 240 controls and prior performance thresholds')
