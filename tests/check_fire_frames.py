"""Verify actual 5/5, 4/5, 3/5, 1/5 and 0/5 HUD in selected rendered fiery-area frames."""
from PIL import Image
import numpy as np
atlas=np.array(Image.open('build/day-health.png').convert('RGB'))
def bright(rgb):return (rgb[:,:,0]>100)&(rgb[:,:,1]>100)&(rgb[:,:,2]>110)
for file,hp in [('fire-entry.ppm',5),('fire-rings.ppm',5),('fire-gold.ppm',5),('fire-yellow.ppm',5),('fire-room.ppm',5),('fire-damage.ppm',4),('fire-health4.ppm',4),('fire-shelf.ppm',4),('fire-old-limit.ppm',4),('fire-late-puff.ppm',3),('fire-late-health3.ppm',3),('fire-late-zero.ppm',0),('fire-late-move-zero.ppm',0),('fire-late-leaf.ppm',0),('fire-late-wedge.ppm',0),('fire-late-rings.ppm',0),('fire-old-late-limit.ppm',0),('fire-final-health1.ppm',1),('fire-final-cluster.ppm',1),('fire-final-ring-return.ppm',1),('fire-final-yellow.ppm',1),('fire-final-enter.ppm',1),('fire-final-return.ppm',1),('fire-limit.ppm',0)]:
 screen=np.array(Image.open('build/'+file).convert('RGB'))
 assert screen.shape[:2]==(240,320)
 actual=bright(screen[11:43,18:82])
 scores=[]
 for h in range(6):
  mask=bright(atlas[h*32:(h+1)*32])
  scores.append(min(int(np.sum((actual!=np.roll(np.roll(mask,dx,axis=1),dy,axis=0))[:25,30:46])) for dx in range(-2,3) for dy in range(-2,3)))
 print(file,'best',np.argmin(scores),scores)
 assert np.argmin(scores)==hp
print('PASS 24 native fiery-area HUD captures confirm 5/5, 4/5, 3/5, 1/5 and 0/5')

assert np.array(Image.open('build/fire-final-black.ppm').convert('RGB')).max()==0
print('PASS black transition has no residual scene or HUD')
