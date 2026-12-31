"""Tail-only native orbital comparison and scene-transition texture regression."""
from pathlib import Path
import argparse, re, hashlib, subprocess, tempfile
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path)
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--capture-root',type=Path,default=Path('build'))
a=p.parse_args()
bounds=[(112,164,203,240),(140,156,240,240),(140,132,244,209),
        (145,118,224,204),(124,111,188,195),(97,116,177,201),
        (74,135,179,214),(81,158,177,240)]
def frame(root,mode,fmt,name):
 return np.asarray(Image.open(root/f'{mode}-{fmt}'/f'{mode}-{name}.ppm')).astype(np.int32)
def cat_trace(root,fmt):
 path=root/f'catmodel-{fmt}'/'trace.log'
 return [tuple(map(int,m.groups())) for m in re.finditer(r'^CATMODEL (\d+) yaw (\d+) frame (\d+) heading (\d+) polys (\d+) root (-?\d+) (-?\d+) (-?\d+)$',path.read_text(),re.M)]
def delta(x,y):return np.any(x!=y,2)
total=0
for i,(l,t,r,b) in enumerate(bounds):
 old=frame(a.baseline,'catmodel','exe',i);new=frame(a.capture_root,'catmodel','exe',i)
 assert np.array_equal(old,frame(a.baseline,'catmodel','cue',i))
 assert np.array_equal(new,frame(a.capture_root,'catmodel','cue',i))
 diff=delta(old,new);outside=diff.copy();outside[t:b,l:r]=False
 assert not outside.any(),(i, int(outside.sum()))
 assert diff.sum()>2000
 total+=int(diff.sum())
 print(f'PASS orbit {i}: {diff.sum()} changed tail pixels, outside exact; EXE=CUE')
for fmt in ('exe','cue'):
 old=cat_trace(a.baseline,fmt);new=cat_trace(a.capture_root,fmt)
 assert len(old)==len(new)==8
 assert all(x[:4]+x[5:]==y[:4]+y[5:] for x,y in zip(old,new))
 assert all(abs(x[4]-y[4])<=20 for x,y in zip(old,new))
 print(f'PASS {fmt}: all eight player roots, headings, simulation ticks and camera yaw identical; packet variation <=20')
# Directional contour measure of the projected brush, not a reconstruction
# accuracy score. Side views are not the original camera calibration.
def contour(frame,n):
 l,t,r,b=(143,125,240,215) if n==2 else (70,125,164,215)
 f=frame[t:b,l:r]
 mask=((f[:,:,0]>110)&(f[:,:,0]>f[:,:,1]+35))|((f[:,:,0]>105)&(f[:,:,1]>90)&(f[:,:,2]>100)&(f[:,:,0]<f[:,:,2]+70))
 tip,mid=((75,97),(46,61)) if n==2 else ((0,20),(35,50))
 def bot(group):return int(np.median([np.where(mask[:,i])[0].max()+t for i in range(*group) if mask[:,i].any()]))
 return bot(tip)-bot(mid),bot(tip),bot(mid)
for n in [2,6]:
 old=contour(frame(a.baseline,'catmodel','exe',n),n);new=contour(frame(a.capture_root,'catmodel','exe',n),n)
 assert old[0]<0 and new[0]>0,(n,old,new)
 print(f'PASS side {n}: tip-minus-middle underside {old[0]} -> {new[0]} native pixels; lowered blunt end, elevated arch')
print(f'PASS {total} changed pixels confined to eight tail regions; head and environment outside exact')
# Reproduce old VRAM contamination and verify new entry paths with real input.
for fmt in ('exe','cue'):
 for mode in ('catreplay','forestreplay'):
  old0=frame(a.baseline,mode,fmt,'before');old1=frame(a.baseline,mode,fmt,'after')
  new0=frame(a.capture_root,mode,fmt,'before');new1=frame(a.capture_root,mode,fmt,'after')
  for root in (a.baseline,a.capture_root):
   for state in ('before','after'):
    assert np.array_equal(frame(root,mode,'exe',state),frame(root,mode,'cue',state)),(mode,state)
  # Both replay traces must show the exact same root and view, with
  # matching before/after geometry count within each revision.
  def parse_replay(root):
   log=(root/f'{mode}-{fmt}'/'trace.log').read_text()
   assert (f'{mode.upper()} scene 3 after selector 5') in log
   rows=[tuple(map(int,m.groups())) for m in re.finditer(r'^'+mode.upper()+r' (\d+) frames (\d+) yaw (\d+) root (-?\d+) (-?\d+) (-?\d+) polys (\d+)$',log,re.M)]
   assert len(rows)==2 and rows[0][2:]==rows[1][2:]
   return rows
  old_trace=parse_replay(a.baseline);new_trace=parse_replay(a.capture_root)
  assert all(x[:6]==y[:6] for x,y in zip(old_trace,new_trace))
  if mode=='catreplay':assert new_trace[0][1]%1024==new_trace[1][1]%1024
  od=delta(old0,old1);nd=delta(new0,new1)
  if mode=='catreplay':
   assert od.sum()==5280 and not nd.any(),(fmt,od.sum(),nd.sum())
  else:
   # Alice idle hair and moving blue distant creatures are legitimate
   # global-phase differences; no pixels outside these two bounded windows.
   outside=nd.copy();outside[104:165,128:191]=False;outside[54:94,204:302]=False
   assert od.sum()==18353 and not outside.any() and nd.sum()==921,(fmt,od.sum(),nd.sum(),outside.sum())
  print(f'PASS {fmt} {mode}: {od.sum()} old mismatch pixels -> {nd.sum()} final; {"all pixels exact" if mode=="catreplay" else "animation-only inside two windows"}')
# Use the same native C RLE decoder, sentinel guard and golden authored hash.
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as td:
 path=Path(td)
 (path/'tail.c').write_text("""#include <assert.h>
#include <stdio.h>
#include "texture_rle.h"
#include "cat_tail_texture.h"
int main(void){
 static uint16_t p[4098];p[0]=0x1234;p[4097]=0x5678;
 assert(texture_unpack(p+1,4096,(PackedTexture)PACKED_TEXTURE(cat_tail_tex_rle)));
 assert(p[0]==0x1234&&p[4097]==0x5678);
 for(int i=1;i<=4096;i++){putchar(p[i]&255);putchar(p[i]>>8);}
 return 0;
}""")
 subprocess.run(['cc','-std=c99','-Wall','-O2','-I'+str(a.source_current),str(path/'tail.c'),'-o',str(path/'tail')],check=True)
 data=subprocess.check_output([str(path/'tail')])
 assert hashlib.sha256(data).hexdigest()=='3a0ae9fc37703d692766fd648002c7a433ea09976f43b02fb060f453a5d1ccdc'
 words=np.frombuffer(data,dtype='<u2').reshape((64,64))
 for u in (40,44,48,52,56):
  dark=(words[:,u]&31)<4
  assert sum(dark&~np.r_[False,dark[:-1]])==5
 print('PASS 4096 native RGB555 words decoded exactly; five detached dark bands at five dorsal columns')
