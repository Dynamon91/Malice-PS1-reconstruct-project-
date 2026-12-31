"""Independently authored native lateral feline crown marks, C461/J34.
Two 16x32 crown side strips and 32x32 red-outer-ear modulation.
No captured pixels; retained red facet shades and tapered dark bars.
"""
from pathlib import Path
import numpy as np
from PIL import Image
from pack_texture import write_packed,pack_words
rgb=np.zeros((32,64,3),dtype=np.int32)
for half,base in [(0,(198,59,19)),(1,(217,71,20))]:
 for y in range(32):
  for u in range(16):
   d=u if half==0 else 15-u
   c=base
   # Narrow, slightly slanted bars terminating before the rear seam.
   for i,cy in enumerate((6,16,25)):
    center=cy+(d//6 if i!=1 else -d//7)
    reach=(13,15,11)[i]
    width=2.1-.08*d
    if d<reach and abs(y-center)<=width:
     c=(30,14,9) if i!=1 else (22,11,8)
   rgb[y,half*16+u]=c
# Neutral outer-ear material. Native per-facet tint preserves the existing
# red shades; three tapered charcoal bars cross the folded outer points.
for y in range(32):
 for u in range(32):
  gray=128
  x=abs(u-15.5)/15.5
  for i,cy in enumerate((7,16,24)):
   center=cy+int((u-15.5)*(.08 if i!=1 else -.07))
   width=(2.0 if i!=1 else 2.4)-.9*x
   if x<(.94 if i==1 else .85) and abs(y-center)<=width:
    gray=16 if i!=1 else 12
  rgb[y,32+u]=(gray,gray,gray)
pix=((rgb[:,:,0]>>3)|((rgb[:,:,1]>>3)<<5)|((rgb[:,:,2]>>3)<<10)).ravel()
with open('src/cat_crown_texture.h','w') as f:
 f.write('/* Independent RGB555 lateral feline crown texture, losslessly packed. */\n')
 write_packed(f,'cat_crown_tex_rle',pix)
if Path('build').is_dir():
 Image.fromarray(rgb.astype(np.uint8)).resize((256,256),Image.Resampling.NEAREST).save('build/cat-crown-material.png')
print(f'{len(pix)} native RGB555 words; {len(pack_words(pix))} packed words')
