"""Verify C600–605 source-guided ride caption locally against actual omissions."""
from pathlib import Path
import numpy as np
from PIL import Image
import sys
old,new,omitold,omitnew=map(Path,sys.argv[1:5])
for f in (old/'src').iterdir():
 if f.name!='day_scene.h':assert f.read_bytes()==(new/'src'/f.name).read_bytes()
a,b=[(q/'src/day_scene.h').read_text() for q in (old,new)]
b=b.replace('#include "day_ride_font.h"\n','').replace('PACKED_TEXTURE(day_ride_font_tex)','PACKED_TEXTURE(day_dialog4_tex)')
i=b.index('static void day_dialog_draw(void)');j=b.index('/* Distant, visual-only horizon',i)
x=a.index('static void day_dialog_draw(void)');y=a.index('/* Distant, visual-only horizon',x)
assert b[:i]==a[:x] and b[j:]==a[y:]
print('PASS only ride invitation font/visual panel drawing changed; scripts, caption text, input lock and other pages unchanged')
for fmt in ('exe','cue'):
 a,b,c,d=[q/'build'/f'ride-caption-{fmt}' for q in (old,new,omitold,omitnew)]
 records=lambda q:[l for l in (q/'trace.log').read_text().splitlines() if l.startswith('CAP ')]
 actual=records(a)
 assert len(actual)==233 and actual==records(b)==records(c)==records(d) and all('drops 0' in t for t in actual)
 n=changed=pixels=0
 for p in (a/'build').glob('*.ppm'):
  x,y,u,v=[np.asarray(Image.open(q/'build'/p.name)) for q in (a,b,c,d)]
  mask=np.any(x!=y,2);support=np.any(x!=u,2)|np.any(y!=v,2)
  assert np.array_equal(u,v) and not (mask&~support).any() and not mask[:150].any() and not mask[225:].any(),p.name
  n+=1;changed+=int(mask.any());pixels+=int(mask.sum())
 assert n==124 and changed==85 and pixels==2037783
 print(fmt,'PASS 233 exact actual controller states and zero packet drops; 124 matched views, 85 caption-only changes, 2037783 pixels all y150–224; actual omissions exact')
 name='reveal-064.ppm';newim,neutral=[np.asarray(Image.open(q/'build'/name),dtype=np.int16) for q in (b,d)]
 expected=(np.rint(neutral*31/255).astype(int)//2)*255//31
 reg=(slice(152,225),slice(0,20))
 assert np.abs(newim[reg]-expected[reg]).max()<=2
 print(fmt,'PASS actual native ABR0 half-background blend matches every RGB channel of empty 73x20 pixel strip within two 8-bit levels')
 for a0,a1,want in [(156,180,(25,291,160,177)),(180,207,(25,87,183,198))]:
  m=np.any(np.abs(newim-expected)>8,2)[a0:a1,22:295]
  yy,xx=np.where(m);box=(xx.min()+22,xx.max()+22,yy.min()+a0,yy.max()+a0)
  assert box==want
 print(fmt,'PASS actual full caption glyph extents (25..291,160..177) and (25..87,183..198)')
 a,b=[q/'build'/f'full-{fmt}' for q in (old,new)]
 lines=lambda q:[l for l in (q/'trace.log').read_text().splitlines() if l.startswith(('PASS','bird '))]
 assert lines(a)==lines(b) and sum(l.startswith('PASS') for l in lines(b))==240 and sum(l.startswith('bird ') for l in lines(b))==6
 changed=pixels=0
 for p in sorted((a/'build').glob('*.ppm')):
  x,y=[np.asarray(Image.open(q/'build'/p.name)) for q in (a,b)];mask=np.any(x!=y,2)
  if mask.any():
   assert p.name.startswith('day-') and not mask[:150].any() and not mask[225:].any(),p.name
   changed+=1;pixels+=int(mask.sum())
 assert len(list((a/'build').glob('*.ppm')))==320
 print(fmt,'PASS 240 controls, six bird records exact; of 320 ordinary native views',changed,'local caption-only changed',pixels,'pixels; other views exact')
for mode in ('ride-caption','full'):
 a=new/'build'/f'{mode}-exe'/'build';b=new/'build'/f'{mode}-cue'/'build'
 for p in a.glob('*.ppm'):assert p.read_bytes()==(b/p.name).read_bytes(),p.name
print('PASS EXE/CUE all actual native views exact')
