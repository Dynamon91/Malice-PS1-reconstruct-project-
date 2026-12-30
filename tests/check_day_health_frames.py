"""Check rendered health glyphs against distinct independently drawn states."""
from PIL import Image
import numpy as np
atlas=np.array(Image.open('build/day-health.png').convert('RGB'))
for h in range(6):
 a=atlas[h*32:(h+1)*32]
 assert np.any(a)
 for k in range(h):assert not np.array_equal(a,atlas[k*32:(k+1)*32])
def bright(rgb):return (rgb[:,:,0]>100)&(rgb[:,:,1]>100)&(rgb[:,:,2]>110)
for hp in [4,3,2]:
 screen=np.array(Image.open(f'build/day-health{hp}.ppm').convert('RGB'))
 assert screen.shape[:2]==(240,320)
 # White numerator glyph, robust to one-pixel GPU raster alignment and
 # transparent background; compare against every candidate state.
 actual=bright(screen[11:43,18:82])
 scores=[]
 for h in range(6):
  mask=bright(atlas[h*32:(h+1)*32])
  scores.append(min(int(np.sum((actual!=np.roll(np.roll(mask,dx,axis=1),dy,axis=0))[:25,30:46]))
                    for dx in range(-2,3) for dy in range(-2,3)))
 print(hp,'expected state mismatch',scores[hp],'best',np.argmin(scores),scores)
 assert np.argmin(scores)==hp
print('PASS 6 unique HUD states, 3 observed dynamic frame glyphs')
