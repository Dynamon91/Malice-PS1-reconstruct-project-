"""Verify HUD and fade in rendered native 6/1/15 final-chamber captures."""
from PIL import Image
import numpy as np
atlas=np.array(Image.open('build/day-health.png').convert('RGB'))
def bright(rgb):return (rgb[:,:,0]>100)&(rgb[:,:,1]>100)&(rgb[:,:,2]>110)
for file,hp in [('moon-final-entry.ppm',4),('moon-final-purple.ppm',4),('moon-final-purple-jump.ppm',4),('moon-final-eight.ppm',4),('moon-final-sweep.ppm',4),('moon-final-zero.ppm',0)]:
 screen=np.array(Image.open('build/'+file).convert('RGB'))
 actual=bright(screen[11:43,18:82]);scores=[]
 for h in range(6):
  mask=bright(atlas[h*32:(h+1)*32])
  scores.append(min(int(np.sum((actual!=np.roll(np.roll(mask,dx,axis=1),dy,axis=0))[:25,30:46])) for dx in range(-2,3) for dy in range(-2,3)))
 print(file,'expected',hp,'best',np.argmin(scores),scores);assert np.argmin(scores)==hp
zero=np.array(Image.open('build/moon-final-zero.ppm').convert('RGB'))
fade=np.array(Image.open('build/moon-final-fade.ppm').convert('RGB'))
black=np.array(Image.open('build/moon-final-black.ppm').convert('RGB'))
print('brightness',zero.mean(),fade.mean(),black.mean())
assert 0<fade.mean()<zero.mean()*.72 and black.max()==0
print('PASS six final chamber HUD states, progressive darkening and black endpoint')
