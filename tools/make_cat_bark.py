"""Independent 64x64 RGB555 bark material for the C feline woodland.
Curved lengthwise ridges and moss, informed by dark PS1 footage only.
"""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from pack_texture import write_packed,pack_words
rng=np.random.default_rng(630)
y,x=np.mgrid[:64,:64]
u=x/64.;v=y/63.
# Curved broad ridges plus fine splitting grooves, not uniform stripes.
a=2*np.pi*(u*7.0+.22*np.sin(v*5.2+u*5)+.10*np.sin(v*15+u*17))
b=2*np.pi*(u*15.0-.17*np.sin(v*8.6+u*9))
ridge=(.5+.5*np.cos(a))**1.8
groove=(.5+.5*np.sin(b))**5
noise=gaussian_filter(rng.normal(0,1,(64,64)),.8)*13
moss=np.clip((v-.52)*2.1,0,1)*(.35+.65*(.5+.5*np.sin(u*19+v*8)))
lit=np.clip(.25+.75*ridge-.24*groove+noise*.018,.12,1)
r=15+35*lit+5*moss
g=20+60*lit+25*moss
b=26+49*lit+9*moss
rgb=np.uint8(np.clip(np.stack([r,g,b],2),0,255))
a=rgb.astype(np.uint16);words=((a[:,:,0]>>3)|((a[:,:,1]>>3)<<5)|((a[:,:,2]>>3)<<10)).ravel()
with open('src/cat_bark_texture.h','w') as f:
 f.write('/* Independent cat woodland bark texture, losslessly packed. */\n')
 write_packed(f,'cat_bark_tex_rle',words)
if Path('build').is_dir():Image.fromarray(rgb).resize((256,256),Image.Resampling.NEAREST).save('build/cat-bark-material.png')
print(f'{len(words)} RGB555 pixels; {len(pack_words(words))} packed words')
