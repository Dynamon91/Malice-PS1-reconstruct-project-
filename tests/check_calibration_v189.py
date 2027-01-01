"""Verify actual calibration floor/font recovery across scene changes."""
from pathlib import Path
import numpy as np
from PIL import Image
import sys
old,new,diag=map(Path,sys.argv[1:4])
for p in (old/'src').iterdir():
 if p.name not in ('calibration.c','day_scene.h','day_combat.h'):
  assert p.read_bytes()==(new/'src'/p.name).read_bytes()
p=(new/'src/day_scene.h').read_text();assert p.replace('forest_face_dirty|=3;calibration_tile_dirty=1;RECT r=','forest_face_dirty|=3;RECT r=',1)==(old/'src/day_scene.h').read_text()
p=(new/'src/day_combat.h').read_text();assert p.replace('debug_font_dirty=1;RECT r=','RECT r=',1)==(old/'src/day_combat.h').read_text()
p=(new/'src/calibration.c').read_text()
a=p.index('static unsigned calibration_tile_dirty;');b=p.index('static ',a+len('static unsigned calibration_tile_dirty;'))
# Strip the new definitions/function; compare all remaining source exactly.
b=p.index('\n}',p.index('static __attribute__((noinline)) void restore_debug_font(void)',a))+2
q=p[:a]+p[b+2:]
q=q.replace('forest_mode^=1;\n  if(!forest_mode&&calibration_tile_dirty){\n   RECT a={640,0,64,32};DrawSync(0);LoadImage(&a,(const uint32_t*)tex);DrawSync(0);\n   tpage=getTPage(2,0,640,0);calibration_tile_dirty=0;\n  }\n  pressed|=PAD_START;','forest_mode^=1;pressed|=PAD_START;')
q=q.replace('restore_debug_font();FntPrint','FntPrint')
assert q==(old/'src/calibration.c').read_text()
print('PASS scope limited to restoring overwritten existing calibration tile and SDK debug font; other source exact')
for fmt in ('exe','cue'):
 a,b=[d/'build'/f'grid-route-{fmt}' for d in (old,new)]
 traces=[[l for l in (q/'trace.log').read_text().splitlines() if l.startswith('GRID ')] for q in (a,b)]
 assert traces[0]==traces[1] and len(traces[0])==4
 assert all('drops 0' in l for l in traces[1])
 for name in ('cold-grid','reentered-day'):
  assert (a/'build'/f'{name}.ppm').read_bytes()==(b/'build'/f'{name}.ppm').read_bytes()
 x,y,z=[np.asarray(Image.open(q/'build'/name)) for q,name in [(a,'after-day-grid.ppm'),(b,'after-day-grid.ppm'),(b,'cold-grid.ppm')]]
 delta=np.any(x!=y,2);cold=np.any(y!=z,2)
 assert delta.sum()==49520 and not cold[150:].any() and not cold[:32].any()
 assert cold.sum()==376
 print(fmt,'PASS recovered floor and top label: cold vs returned bottom y150+ and text y0–31 byte-exact; 376 central actor animation pixels differ; 49520 old corrupt pixels corrected')
 u,v=[np.asarray(Image.open(q/'build/after-day-unavailable.ppm')) for q in (a,b)]
 m=np.any(u!=v,2);assert m.sum()==1048 and not m[:99].any() and not m[115:].any() and not m[:,:39].any() and not m[:,229:].any()
 print(fmt,'PASS 1048 pixels restored in missing-area label only; reentered day HUD/scene screenshot exact, HP5, original controller states exact')
 d=diag/'build'/f'grid-probe-{fmt}'/'trace.log';lines=d.read_text().splitlines()
 assert 'GRID VRAM cold 0 dirty-before 2048 restored 0' in lines
 assert 'FONT cold glyph 0 CLUT 0 restores 2' in lines
 for i in range(2):assert f'FONT restore {i} glyph-before 1024 clut-before 2 glyph-after 0 clut-after 0' in lines
 print(fmt,'PASS actual GPU readback in diagnostic: floor 2048 wrong words -> 0; each two font repairs 1024 wrong glyph words plus 2 CLUT words -> 0; cold exact')
 a,b=[d/'build'/f'full-{fmt}' for d in (old,new)]
 records=lambda q:[l for l in (q/'trace.log').read_text().splitlines() if l.startswith(('PASS','bird '))]
 assert records(a)==records(b) and sum(l.startswith('PASS') for l in records(b))==240 and sum(l.startswith('bird ') for l in records(b))==6
 files=list((a/'build').glob('*.ppm'));assert len(files)==320
 for p in files:assert p.read_bytes()==(b/'build'/p.name).read_bytes(),p.name
 print(fmt,'PASS all 240 controls, six bird records and 320 ordinary native screenshots byte-identical')
for mode in ('grid-route','full'):
 a=new/'build'/f'{mode}-exe'/'build';b=new/'build'/f'{mode}-cue'/'build'
 for p in a.glob('*.ppm'):assert p.read_bytes()==(b/p.name).read_bytes(),p.name
print('PASS EXE/CUE all actual native views identical')
