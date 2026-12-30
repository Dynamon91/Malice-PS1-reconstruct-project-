"""Verify actual native tutorial screen text states and dynamic health."""
from PIL import Image
import numpy as np
atlas=np.array(Image.open('build/day-health.png').convert('RGB'))
def bright(rgb):return (rgb[:,:,0]>100)&(rgb[:,:,1]>100)&(rgb[:,:,2]>110)
pages=[]
for n in range(1,7):
 a=np.array(Image.open(f'build/wing-page{n}.ppm').convert('RGB'))
 mask=bright(a[156:204,25:281])
 assert mask.sum()>350
 assert all(not np.array_equal(mask,p) for p in pages);pages.append(mask)
 print('page',n,'visible light glyph pixels',int(mask.sum()))
for file,hp in [('wing-page1.ppm',5),('wing-jump.ppm',5),('wing-down.ppm',4),('wing-recover.ppm',4)]:
 screen=np.array(Image.open('build/'+file).convert('RGB'));actual=bright(screen[11:43,18:82]);scores=[]
 for h in range(6):
  mask=bright(atlas[h*32:(h+1)*32])
  scores.append(min(int(np.sum((actual!=np.roll(np.roll(mask,dx,axis=1),dy,axis=0))[:25,30:46])) for dx in range(-2,3) for dy in range(-2,3)))
 print(file,'expected',hp,'best',np.argmin(scores),scores);assert np.argmin(scores)==hp
print('PASS six distinct visible tutorial pages and four rendered health states')
