"""Verify retained HUD and actual terminal dark/Continue screens."""
from PIL import Image
import numpy as np
atlas=np.array(Image.open('build/day-health.png').convert('RGB'))
def bright(rgb):return (rgb[:,:,0]>100)&(rgb[:,:,1]>100)&(rgb[:,:,2]>110)
for file in ['wing-late-arch.ppm','wing-late-heart.ppm','wing-late-tunnel.ppm','wing-late-end.ppm']:
 a=np.array(Image.open('build/'+file).convert('RGB'));actual=bright(a[11:43,18:82]);scores=[]
 for h in range(6):
  mask=bright(atlas[h*32:(h+1)*32]);scores.append(min(int(np.sum((actual!=np.roll(np.roll(mask,dx,axis=1),dy,axis=0))[:25,30:46])) for dx in range(-2,3) for dy in range(-2,3)))
 print(file,'best',np.argmin(scores),scores);assert np.argmin(scores)==4
def frame(name):return np.array(Image.open('build/'+name+'.ppm').convert('RGB'))
a,b,c=map(frame,['wing-late-end','wing-late-fade','wing-late-black'])
print('brightness',a.mean(),b.mean(),c.mean());assert 0<b.mean()<a.mean()*.72 and c.max()==0
yes,no=map(frame,['wing-late-continue','wing-late-continue-no'])
assert yes[65:105,70:250].max()>150 and no[65:105,70:250].max()>150
assert not np.array_equal(yes,no)
print('PASS four 4/5 HUD captures, progressive fade, black, distinct Continue choices')
