from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,mo,mn,vr=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes() for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert set(z)-set(a)=={'day_skull_bank_texture.h'} and not(set(a)-set(z)) and {n for n in a if a[n]!=z[n]}=={'day_scene.h'}
p=a['day_scene.h'].decode();s=z['day_scene.h'].decode()
# All changes strictly limited to bank asset upload and first two rows' existing UVs.
t=p.replace('#include "day_skull_mesh.h"','#include "day_skull_mesh.h"\n#include "day_skull_bank_texture.h"').replace(' day_cliff_soil_page=getTPage(2,0,768,0);',' RECT sb={800,136,64,32};dialog_upload_indexed(&sb,(IndexedTexture)INDEXED_TEXTURE(skull_bank_tex));\n day_cliff_soil_page=getTPage(2,0,768,0);')
a0='for(int x=l;x<r;x+=260){int xe=x+260;if(xe>r)xe=r;f_texquad((Pos){x,0,z},(Pos){xe,0,z},(Pos){x,0,ze},(Pos){xe,0,ze},0,0,63,63);}'
a1='''for(int x=l;x<r;x+=260){int xe=x+260;if(xe>r)xe=r;
   if(z<3980){tpage=getTPage(2,0,768,0);int u=32+(x+235)*63/1435,ue=32+(xe+235)*63/1435,v=136+(z-3460)*31/520,ve=136+(ze-3460)*31/520;
    f_texquad((Pos){x,0,z},(Pos){xe,0,z},(Pos){x,0,ze},(Pos){xe,0,ze},u,v,ue,ve);tpage=groundpage;
   }else f_texquad((Pos){x,0,z},(Pos){xe,0,z},(Pos){x,0,ze},(Pos){xe,0,ze},0,0,63,63);
  }'''
assert t.replace(a0,a1)==s
p=z['day_skull_bank_texture.h'].decode();m=re.search(r'skull_bank_tex_palette\[\d+\].*?\{(.*?)\};',p,re.S);i=re.search(r'skull_bank_tex_indices\[\d+\].*?\{(.*?)\};',p,re.S)
num=lambda m:[int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',m.group(1))]
palette,idx=num(m),num(i);assert len(idx)==2048 and max(idx)<len(palette)<=256 and all(palette)
print('PASS independent 2048 RGB555 words,',len(palette),'palette entries; unchanged geometry, all other assets and collision')
lines=lambda d,k:[s for s in (d/'trace.log').read_text(errors='replace').splitlines() if s.startswith(k)]
def mask(a):
 r,g,b=a.transpose(2,0,1).astype(int);return (r>g+8)&(b>g+8)&(r>20)&(b>20)
for f in ('exe','cue'):
 for mode,num in [('full',322),('bank',25)]:
  x=b/'build'/('full-v276-'+f if mode=='full' else f'bank-v277-{f}');y=c/'build'/f'{mode}-v277-{f}';u=mo/'build'/f'{mode}-v277-exe';v=mn/'build'/f'{mode}-v277-exe'
  names=sorted((x/'build').glob('*.ppm' if mode=='full' else 'bank-*.ppm'));assert len(names)==num,(mode,len(names))
  changes=[];pixels=0
  for p in names:
   q=y/'build'/p.name;aa,zz,uu,vv=[np.array(Image.open(j)) for j in (p,q,u/'build'/p.name,v/'build'/p.name)]
   di=np.any(aa!=zz,axis=2);ms=(mask(uu)&~mask(aa))|(mask(vv)&~mask(zz));assert not(di&~ms).any(),(p.name,int((di&~ms).sum()))
   if di.any():changes.append(p.name);pixels+=int(di.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  k=('PASS ','BIRD ','FLY ','FRONTPHASE','LEG ','bird ','head ','exit ');assert lines(x,k)==lines(y,k)
  if mode=='bank':
   l1,l2=lines(x,'BANK '),lines(y,'BANK ');assert len(l1)==len(l2)==98 and l1==l2
   print(f,'PASS 98 actual bank movement and packet records exact, both keys and collision unchanged')
  print(f,'PASS',mode,num,'views',len(changes),'changes',pixels,'pixels isolated to actual bank markers; route exact')
 x=b/'build'/f'endurance-v276-{f}';y=c/'build'/f'endurance-v277-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
 y=vr/'build'/f'vr-v277-{f}';ll=lines(y,'SKULLBANKVRAM ');assert len(ll)==1 and ll[0].count('mismatch 0')==2,ll
 print(f,'PASS GPU',*ll,sep='\n')
print('PASS native skull bank material and local render regression')
