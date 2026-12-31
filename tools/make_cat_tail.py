"""Independent native tail material, informed by C/J visible stripe motifs.
U goes around the tail; V follows the tip-to-root axis. No captured pixels.
"""
from pathlib import Path
import numpy as np
from PIL import Image
from pack_texture import write_packed,pack_words
y,x=np.mgrid[:64,:64]
u=x*(2*np.pi/64);v=y/63
b=np.sin(u)
# C447.0–447.9: red/black brush dominates side and rear; C381 and C448.1 expose the pale underside.
# Restrict cream to the ventral arc; preserve the warm irregular border.
border=.45+.13*np.sin(2*np.pi*v*5+u*2)+.09*np.sin(2*np.pi*v*11-u*3)
pale=(b>border)|((b>.22)&(v<.075+.03*np.cos(3*u)+.015*np.sin(7*u)))
# Five detached tapering black bands, slanted differently around the body.
band=np.zeros((64,64),bool)
for j,(center,width,phase) in enumerate([(0.16,.045,.5),(.32,.058,1.8),(.49,.050,-.6),(.66,.043,2.4),(.83,.035,-1.7)]):
 mid=center+.025*np.sin(2*u+phase)+.014*np.cos(5*u-phase)
 # Preserve the previous separated dorsal stripe widths; extend the tapered
 # ends down the enlarged red flanks without joining neighboring bands.
 taper=np.where(b<0,np.clip((border-.67-b+.13)/.60,.15,1.0),
                np.clip((border-b+.13)/.95,.15,1.0))
 jagged=.009*np.sin(11*u+phase+v*93)+.006*np.cos(17*u-phase)
 band|=abs(v-mid)<width*(.35+.65*taper)+jagged
shade=.87+.13*np.cos(u+1.4)
red=np.stack([226*shade,47*shade+11*(1+b),14*shade],2)
dark=np.stack([14*shade,7*shade,5*shade],2)
# Pale lavender underside, deeper warm border deliberately only 1–2 texels.
cream=np.stack([222*shade+14,195*shade+12,205*shade+16],2)
warm=np.stack([210*shade+10,151*shade+10,129*shade+12],2)
rgb=np.where(band[:,:,None],dark,red)
rgb=np.where(((b>border-.09)&~pale)[:,:,None],warm,rgb)
rgb=np.where(pale[:,:,None],cream,rgb)
# Native 5-bit channels hold flat faceted shading with no video blocking.
rgb=np.uint8(np.clip(rgb,0,255));pixels=((rgb[:,:,0].astype(int)>>3)|((rgb[:,:,1].astype(int)>>3)<<5)|((rgb[:,:,2].astype(int)>>3)<<10)).ravel()
with open('src/cat_tail_texture.h','w') as f:
 f.write('/* Independent RGB555 feline tail, losslessly packed for PS1. */\n')
 write_packed(f,'cat_tail_tex_rle',pixels)
if Path('build').is_dir():
 Image.fromarray(rgb).resize((256,256),Image.Resampling.NEAREST).save('build/cat-tail-material.png')
print(f'{len(pixels)} RGB555 pixels; {len(pack_words(pixels))} packed words')
