from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,marker,vr=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes() for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert set(z)-set(a)=={'day_later_meadow_texture.h'} and not(set(a)-set(z)) and {n for n in a if a[n]!=z[n]}=={'day_scene.h'}
p=a['day_scene.h'].decode();s=z['day_scene.h'].decode()
start=s.index('/* 64-pixel 8-bit meadow');end=s.index('static void day_skull_ground',start);t=s[:start]+s[end:]
old='}else f_texquad((Pos){x,0,z},(Pos){xe,0,z},(Pos){x,0,ze},(Pos){xe,0,ze},0,0,63,63);'
new='''}else{int u=64+(x-710)*63/750,ue=64+(xe-710)*63/750,v=136+(z-3980)*31/480,ve=136+(ze-3980)*31/480;
    Pos a={x,0,z},b={xe,0,z},c={x,0,ze},d={xe,0,ze};
    day_later_meadow_tri(a,b,c,u,v,ue,v,u,ve);day_later_meadow_tri(b,d,c,ue,v,ue,ve,u,ve);}'''
assert t==p.replace('#include "day_skull_bank_texture.h"','#include "day_skull_bank_texture.h"\n#include "day_later_meadow_texture.h"').replace('dialog_upload_indexed(&sb,(IndexedTexture)INDEXED_TEXTURE(skull_bank_tex));','dialog_upload_indexed(&sb,(IndexedTexture)INDEXED_TEXTURE(skull_bank_tex));\n RECT lm={864,136,32,32},lc={640,130,256,1};LoadImage(&lm,(const uint32_t*)later_meadow_words);DrawSync(0);LoadImage(&lc,(const uint32_t*)later_meadow_clut);DrawSync(0);').replace(old,new)
s=z['day_later_meadow_texture.h'].decode();num=lambda name:[int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',re.search(name+r'\[\d+\].*?\{(.*?)\};',s,re.S).group(1))]
pal,words=num('later_meadow_clut'),num('later_meadow_words');assert len(pal)==256 and len(words)==1024
idx=[k for w in words for k in (w&255,w>>8)];assert len(idx)==2048 and all(pal[k] for k in idx)
print('PASS independent 2048 8-bit pixels packed as 1024 words,',len(set(idx)),'opaque palette entries used; separate 256-word CLUT; same top geometry and triangle count')
lines=lambda d,k:[s for s in (d/'trace.log').read_text(errors='replace').splitlines() if s.startswith(k)]
def mask(a):
 r,g,b=a.transpose(2,0,1).astype(int);return (r>g+8)&(b>g+8)&(r>20)&(b>20)
for f in ('exe','cue'):
 for mode,num in [('full',322),('bank',25)]:
  x=b/'build'/('full-v278-'+f if mode=='full' else f'bank-v278-{f}');y=c/'build'/f'{mode}-v279-{f}';v=marker/'build'/f'{mode}-v279-exe'
  names=sorted((x/'build').glob('*.ppm' if mode=='full' else 'bank-*.ppm'));assert len(names)==num,(mode,len(names))
  changes=[];pixels=0
  for p in names:
   q=y/'build'/p.name;aa,zz,vv=[np.array(Image.open(j)) for j in (p,q,v/'build'/p.name)]
   di=np.any(aa!=zz,axis=2);ms=mask(vv)&~mask(zz);assert not(di&~ms).any(),(p.name,int((di&~ms).sum()))
   if di.any():changes.append(p.name);pixels+=int(di.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  k=('PASS ','BIRD ','FLY ','FRONTPHASE','LEG ','bird ','head ','exit ');assert lines(x,k)==lines(y,k)
  if mode=='bank':
   l1,l2=lines(x,'BANK '),lines(y,'BANK ');assert len(l1)==len(l2)==98 and l1==l2
   print(f,'PASS 98 actual movement and packet records exact, both keys and collision unchanged')
  print(f,'PASS',mode,num,'views',len(changes),'changes',pixels,'pixels isolated to actual meadow marker; route exact')
 x=b/'build'/f'endurance-v278-{f}';y=c/'build'/f'endurance-v279-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
 y=vr/'build'/f'vr-v279-{f}';ll=lines(y,'MEADOWVRAM ');assert ll==['MEADOWVRAM loads 2 words 2560 hash a77f4185 mismatch 0 late 1 adjacentwords 4608 hash 04540615 mismatch 0 initial 1'],ll
 print(f,'PASS GPU',*ll,sep='\n')
print('PASS native 8-bit meadow material and local render regression')
