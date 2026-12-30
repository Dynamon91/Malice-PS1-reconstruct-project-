"""Verify actual 5/5 HUD in selected rendered sand-area frames."""
from PIL import Image
import numpy as np
atlas=np.array(Image.open('build/day-health.png').convert('RGB'))
def bright(rgb):return (rgb[:,:,0]>100)&(rgb[:,:,1]>100)&(rgb[:,:,2]>110)
for file in ['sand-entry.ppm','sand-clearing.ppm','sand-rock.ppm','sand-ramp.ppm','sand-plant.ppm','sand-limit.ppm','sand-late-clearing.ppm','sand-late-rock.ppm','sand-late-lamp.ppm','sand-late-wall.ppm','sand-late-shelf.ppm']:
 screen=np.array(Image.open('build/'+file).convert('RGB'))
 assert screen.shape[:2]==(240,320)
 actual=bright(screen[11:43,18:82])
 scores=[]
 for h in range(6):
  mask=bright(atlas[h*32:(h+1)*32])
  scores.append(min(int(np.sum((actual!=np.roll(np.roll(mask,dx,axis=1),dy,axis=0))[:25,30:46])) for dx in range(-2,3) for dy in range(-2,3)))
 print(file,'best',np.argmin(scores),scores)
 assert np.argmin(scores)==5
print('PASS eleven native sand-area HUD captures retain 5/5')
