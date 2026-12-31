"""Native silhouette and foliage regression, not a source geometry match."""
from pathlib import Path
from collections import deque
from PIL import Image
import numpy as np
root=Path(__file__).resolve().parents[1]
def patch(name,box):
    return np.asarray(Image.open(root/f'build/{name}.ppm').convert('RGB').crop(box),dtype=np.int16)
def largest(mask):
    seen=np.zeros(mask.shape,dtype=bool);big=0
    for y,x in np.argwhere(mask):
        if seen[y,x]:continue
        queue=deque([(int(y),int(x))]);seen[y,x]=True;n=0
        while queue:
            yy,xx=queue.popleft();n+=1
            for y2,x2 in ((yy-1,xx),(yy+1,xx),(yy,xx-1),(yy,xx+1)):
                if 0<=y2<mask.shape[0] and 0<=x2<mask.shape[1] and mask[y2,x2] and not seen[y2,x2]:
                    seen[y2,x2]=True;queue.append((y2,x2))
        big=max(big,n)
    return big
# Fixed lower-trunk regions. Olive bark threshold excludes the grass.
for name,box,baseline,minimum in [
 ('day-initial',(0,65,125,120),4116,4400),
 ('day-gem',(15,70,130,220),11281,13000),
]:
    r,g,b=patch(name,box).transpose(2,0,1)
    mask=(r>32)&(g>30)&(r>2*b)&(g>2*b)&(r<150)
    total=int(mask.sum());connected=largest(mask)
    assert connected>baseline and connected>=minimum and connected*1000>=total*995,(name,total,connected)
    print(f'PASS {name}: connected lower bark pixels {baseline} -> {connected}; {connected}/{total} in one component')
# Teal blade colour presence in two fixed bank sections, avoiding Alice and HUD.
for name,box,baseline,minimum in [
 ('day-initial',(226,100,286,145),658,950),
 ('day-gem',(204,92,278,135),885,980),
]:
    r,g,b=patch(name,box).transpose(2,0,1)
    count=int(((g>39)&(b>=16)&(g>b*1.35)&(b>=r*.85)&(r<100)).sum())
    assert count>baseline and count>=minimum,(name,count)
    print(f'PASS {name}: selected bank teal/green pixels {baseline} -> {count}')
