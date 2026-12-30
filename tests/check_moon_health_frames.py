"""Verify actual rendered HP numerator states after the moon orb interaction."""
from PIL import Image
import numpy as np
atlas=np.array(Image.open('build/day-health.png').convert('RGB'))
def bright(rgb):return (rgb[:,:,0]>100)&(rgb[:,:,1]>100)&(rgb[:,:,2]>110)
for file,hp in [('moon-orb-approach.ppm',5),('moon-orb-hit.ppm',4),('moon-orb-rest.ppm',4),('moon-gold-flash.ppm',4),('moon-green-relief.ppm',4)]:
 screen=np.array(Image.open('build/'+file).convert('RGB'))
 assert screen.shape[:2]==(240,320)
 actual=bright(screen[11:43,18:82])
 scores=[]
 for h in range(6):
  mask=bright(atlas[h*32:(h+1)*32])
  scores.append(min(int(np.sum((actual!=np.roll(np.roll(mask,dx,axis=1),dy,axis=0))[:25,30:46])) for dx in range(-2,3) for dy in range(-2,3)))
 print(file,'expected',hp,'best',np.argmin(scores),scores)
 assert np.argmin(scores)==hp
print('PASS five native moon HUD captures, one damage and no invented reward')
