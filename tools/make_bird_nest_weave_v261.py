"""Independent native olive woven nest material, reference C745/757/759.
No source pixels; only the existing 64x64 indexed nest tile is replaced."""
from pathlib import Path
import numpy as np,re,io
from PIL import Image
from scipy.ndimage import gaussian_filter
from pack_indexed import write_indexed
rng=np.random.default_rng(261)
y,x=np.mgrid[:64,:64];noise=gaussian_filter(rng.normal(size=(64,64)),.8);noise/=noise.std()
# Broad overlapping braided bands with uneven v-shaped bends, recessed gaps.
bend=(np.abs(((x+8)%29)-14.5)-7.2)*.40
phase=(y+bend+2.6*np.sin(x*.12)+.7*noise)%10.5
strand=np.exp(-((phase-3.0)**2)/3.2)*.84+np.exp(-((phase-5.0)**2)/1.8)*.41
cross=np.exp(-((((y-x*.20+1.5*np.sin(x*.22)+9)%16)-8)**2)/3.2)*.12
# Use one continuous vertical material across outer wall, rim, inner slope.
# The opening is shaded, the broad rim receives irregular warm highlights.
rim=.58+.42*np.exp(-((y-28)/15)**2)
rim*=.92+.08*np.sin(x*.22+y*.13)
shade=np.clip((.025+strand+cross+.052*noise)*rim,0,1)
# Use bounded RGB555 palette; moss-green dark gaps, yellow olive highlights.
level=np.uint8(np.round(shade*31));q=level.astype(float)/31
rr=np.uint8(8+116*q);gg=np.uint8(15+142*q);bb=np.uint8(3+24*q)
rgb=np.stack([rr,gg,bb],axis=-1);words=(rr.astype(np.uint16)>>3)|((gg.astype(np.uint16)>>3)<<5)|((bb.astype(np.uint16)>>3)<<10);words=np.maximum(words,1)
p=Path('src/day_textures.h');s=p.read_text();pat=r'static const uint16_t day_bird_nest_tex_palette\[\d+\].*?\};\s*static const uint8_t day_bird_nest_tex_indices\[4096\].*?\};'
m=re.search(pat,s,re.S);assert m
o=io.StringIO();write_indexed(o,'day_bird_nest_tex',words.ravel().tolist())
p.write_text(s[:m.start()]+o.getvalue().rstrip()+s[m.end():]);Path('build').mkdir(exist_ok=True);Image.fromarray(rgb).save('build/nest-weave-v261.png')
