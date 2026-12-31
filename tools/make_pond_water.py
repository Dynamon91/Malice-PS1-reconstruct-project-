"""Independent seamless 64x32 PS1 pond-water texture (C425–450).
Layered periodic clouds and rounded cellular ripples, not source pixels.
"""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
def make_water():
    y,x=np.mgrid[:32,:64];rng=np.random.default_rng(710)
    # Periodic multiscale mottling, with elliptical texel proportions
    # compensating for 64x32 UVs on one square world cell.
    def field(sy,sx):
        v=gaussian_filter(rng.normal(0,1,(32,64)),(sy,sx),mode='wrap')
        return (v-v.mean())/v.std()
    broad=field(3.0,6.0);mid=field(1.05,2.1);micro=field(.46,.86)
    # Soft cellular depressions, not an excessively regular sine lattice.
    # Periodic nearest/second-nearest distance to irregular seeds.
    seeds=[]
    for j in range(5):
      for i in range(5):
        seeds.append(((i+.5+rng.uniform(-.35,.35))*64/5,(j+.5+rng.uniform(-.35,.35))*32/5))
    d=[]
    for cx,cy in seeds:
        dx=np.minimum(abs(x-cx),64-abs(x-cx))/2
        dy=np.minimum(abs(y-cy),32-abs(y-cy))
        d.append(dx*dx+dy*dy)
    m=np.sort(np.stack(d),axis=0)
    cell=np.exp(-m[0]/12.5)
    borders=np.exp(-((np.sqrt(m[1])-np.sqrt(m[0]))/.85)**2)
    motif=6.2*(cell-cell.mean())-2.7*(borders-borders.mean())
    light=6.8*broad+5.0*mid+2.3*micro+motif
    g=113+light*1.35;b=112+light*1.23+1.6*field(1.2,2.4)
    r=np.clip(.9+light*.035,0,3.8)
    return Image.fromarray(np.uint8(np.clip(np.stack([r,g,b],axis=2),0,255)),'RGB')
