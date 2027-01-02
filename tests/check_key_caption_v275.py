from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,vr=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes() for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert set(z)-set(a)=={'day_key_font.h'} and not(set(a)-set(z)) and {n for n in a if a[n]!=z[n]}=={'day_scene.h'}
p=a['day_scene.h'].decode();s=z['day_scene.h'].decode()
# All changes strictly limited to page asset and shared caption display branches.
t=p.replace('#include "day_ride_font.h"','#include "day_ride_font.h"\n#include "day_key_font.h"').replace('PACKED_TEXTURE(day_dialog5_tex)','PACKED_TEXTURE(day_key_font_tex)').replace('(day_page==4?sizeof(DR_TPAGE):0)','((day_page==4||day_page==5)?sizeof(DR_TPAGE):0)').replace('int sw=day_page==4?(w*267+255)/256:w;setXY4(p,25,156,25+sw,156,25,204,25+sw,204);','int sw=day_page==4?(w*267+255)/256:day_page==5?(w*291+255)/256:w;setXY4(p,25,156,25+sw,156,25,204,25+sw,204);').replace('day_page==4?152:150','(day_page==4||day_page==5)?152:150').replace('day_page==4?73:75','(day_page==4||day_page==5)?73:75').replace('if(day_page==4)setSemiTrans(b,1)','if(day_page==4||day_page==5)setSemiTrans(b,1)').replace('if(day_page==4){DR_TPAGE*m=','if(day_page==4||day_page==5){DR_TPAGE*m=')
assert t==s
def unpack(s,name):
 m=re.search(r'static const uint16_t '+name+r'\[\d+\][^=]*=\{(.*?)\};',s,re.S);assert m
 p=[int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',m.group(1))];o=[];i=0
 while i<len(p):
  h=p[i];i+=1;n=h&0x7fff;assert n
  if h&0x8000:o.extend([p[i]]*n);i+=1
  else:o.extend(p[i:i+n]);i+=n
 assert len(o)==12288;return o
old=unpack(a['day_textures.h'].decode(),'day_dialog5_tex');new=unpack(z['day_key_font.h'].decode(),'day_key_font_tex')
print('PASS only authored caption and page-5 display branch, 12288 words,',sum(x!=y for x,y in zip(old,new)),'changed; all other source assets exact')
lines=lambda d,k:[s for s in (d/'trace.log').read_text(errors='replace').splitlines() if s.startswith(k)]
for f in ('exe','cue'):
 for mode,num in [('full',322),('keycaption',41)]:
  x=b/'build'/('full-v274-'+f if mode=='full' else f'keycaption-v275-{f}');y=c/'build'/f'{mode}-v275-{f}'
  names=sorted((x/'build').glob('*.ppm' if mode=='full' else 'keycaption-*.ppm'));assert len(names)==num,(mode,len(names))
  changes=[];pixels=0
  for p in names:
   q=y/'build'/p.name;aa,zz=[np.array(Image.open(j)) for j in (p,q)]
   di=np.any(aa!=zz,axis=2);assert not di[:150].any() and not di[225:].any(),p.name
   if di.any():
    if mode=='full':assert p.name=='day-bone-key.ppm',p.name
    else:assert int(p.stem.split('-')[-1])<170,p.name # displayed framebuffer can retain last page until next frame
    changes.append(p.name);pixels+=int(di.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  k=('PASS ','BIRD ','FLY ','FRONTPHASE','LEG ','bird ','head ','exit ');assert lines(x,k)==lines(y,k)
  if mode=='keycaption':
   norm=lambda l:[re.sub(r' bytes \d+',' bytes x',s) for s in l]
   l1,l2=lines(x,'KEYCAP '),lines(y,'KEYCAP ');assert len(l1)==len(l2)==241 and norm(l1)==norm(l2)
   assert next(s for s in l1 if ' page 0 ' in s).startswith('KEYCAP 165 ') and next(s for s in l2 if ' page 0 ' in s).startswith('KEYCAP 165 ')
   print(f,'PASS 241 actual records exact except packets; page ends at same relative VBlank 165, key state unchanged')
  print(f,'PASS',mode,num,'views',len(changes),'changes',pixels,'pixels isolated to active caption band; route exact',changes)
 x=b/'build'/f'endurance-v274-{f}';y=c/'build'/f'endurance-v275-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
 y=vr/'build'/f'vr-v275-{f}';ll=lines(y,'KEYCAPVRAM ');assert ll==['KEYCAPVRAM uploads 1 words 12288 hash dd91d033 mismatch 0 post 1 words 8192 hash 4bfb2295 mismatch 0'],ll
 print(f,'PASS GPU',*ll,sep='\n')
print('PASS native key caption and local render regression')
