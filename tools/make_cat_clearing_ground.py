"""Independently authored first-clearing RGB555 atlas, C 293.2–293.4.
Only palette/lighting observations and the previously estimated contour
inform the texture; no source frame pixels are copied or embedded.
"""
from pathlib import Path
import json,re
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter,distance_transform_edt
from scipy.spatial import cKDTree

def make_clearing_ground():
 rng=np.random.default_rng(625)
 N=256
 Y,X=np.mgrid[:N,:N]
 W=-1536+X*3072/255; Z=-768+Y*3072/255
 fit=json.load(open('docs/cat-camera-fit.json'))
 poly=[((p[0]+1536)*255/3072,(p[2]+768)*255/3072) for p in fit['path_world']]
 mask=Image.new('1',(N,N));ImageDraw.Draw(mask).polygon(poly,fill=1)
 inside=np.asarray(mask,bool)
 dist=distance_transform_edt(inside)-distance_transform_edt(~inside)
 # Broad emerald light pool in front and toward the right of the stone.
 # Preserve the nearly black farther woodland and cool teal foreground.
 spot=np.exp(-((W-180)**2/800000+(Z-540)**2/190000))
 rim=np.exp(-(np.maximum(-dist,0)/13)**2)*.66*np.exp(-(Z-720)**2/460000)
 light=np.maximum(spot,rim)
 far=np.clip((2200-Z)/1100,.04,1)
 broad=gaussian_filter(rng.normal(0,1,(N,N)),2.0)*17
 moss=gaussian_filter(rng.normal(0,1,(N,N)),.74)*12
 fine=rng.normal(0,1,(N,N))*1.8
 mottled=(broad+moss+fine)*(.38+.62*light)
 cool_shadow=(1-light)**3
 ground=np.stack([1+1.5*light+mottled*.08,11+70*light+4*cool_shadow+mottled,13+12*light+5*cool_shadow+mottled*.31],2)*far[:,:,None]
 # Irregular dark copper paving, with individual facets and worn edges.
 pts=[]
 for yy in range(-9,N+12,9):
  for xx in range(-10,N+13,10):
   pts.append([xx+rng.uniform(-4.4,4.4),yy+rng.uniform(-4.0,4.0)])
 pts=np.asarray(pts)
 ds,ids=cKDTree(pts).query(np.stack([X,Y],axis=2),k=2)
 gap=ds[:,:,1]-ds[:,:,0]
 cell=ids[:,:,0]
 variability=rng.normal(0,9,len(pts))[cell]
 ox=X-pts[cell,0]; oy=Y-pts[cell,1]
 facets=np.clip(((-.6*ox-.8*oy)+5)/10,0,1)
 # Uneven colored cell centers rather than a flat tile-color repeat.
 stone_light=np.exp(-((W-90)**2+(Z-850)**2)/530000)
 crack=np.clip((gap-.25)/1.9,0,1)
 shade=.18+.82*crack
 stone=np.stack([37+22*stone_light+variability+facets*7+moss*.8,
                 22+18*stone_light+variability*.65+facets*6+moss*.6,
                 7+5*stone_light+variability*.16+moss*.18],2)
 stone*=shade[:,:,None];stone*=far[:,:,None]
 out=np.where(inside[:,:,None],stone,ground)
 # Broken dark organic border between the stones and illuminated moss.
 edge=(dist>-5.5)&(dist<1.5)
 fade=np.clip((np.abs(dist)-.8)/5.5,0,1)
 out[edge]=out[edge]*(.23+.72*fade[edge,None])
 im=Image.fromarray(np.uint8(np.clip(out,0,255)),'RGB')
 draw=ImageDraw.Draw(im)
 # Fine ground-level leaf/stem brushwork with directional fringe.
 gy,gx=np.gradient(dist)
 points=np.argwhere((dist>-7.5)&(dist<.5))
 for _ in range(1900):
  y,x=points[int(rng.integers(len(points)))]
  # Negative distance gradient points away from the stone contour.
  dx,dy=-gx[y,x],-gy[y,x]
  length=float(rng.uniform(1.0,4.3)); bend=float(rng.uniform(-1.5,1.5))
  p=(int(round(x+dx*length-dy*bend)),int(round(y+dy*length+dx*bend)))
  q=float(rng.uniform(.45,1.15))
  if rng.random()<.23: col=(int(68*q),int(74*q),int(11*q))
  else: col=(int(8*q),int((32+20*light[y,x])*q),int(10*q))
  draw.line([(int(x),int(y)),p],fill=col,width=1)
 # Subtle scattered moss blades in lit floor; keep predominantly dark teal.
 for _ in range(5800):
  y,x=(int(q) for q in rng.integers(1,N-1,2))
  if dist[y,x]<-8 and rng.random()<light[y,x]*.72:
   c=np.array(im.getpixel((x,y)),float);c+=np.array([0,5,2])*rng.uniform(.4,1.6)
   draw.line([(x,y),(x+int(rng.integers(-1,2)),y-1)],fill=tuple(np.uint8(np.clip(c,0,255))),width=1)
 return im

if __name__=="__main__":
 im=make_clearing_ground()
 a=np.array(im,dtype=np.uint16)
 words=((a[:,:,0]>>3)|((a[:,:,1]>>3)<<5)|((a[:,:,2]>>3)<<10)).ravel()
 p=Path('src/cat_textures.h');s=p.read_text()
 new='static const uint16_t cat_ground_tex[65536] __attribute__((aligned(4)))={\n'+'\n'.join(','.join('0x%04x'%v for v in words[i:i+16])+',' for i in range(0,len(words),16))+'\n};'
 s,n=re.subn(r'static const uint16_t cat_ground_tex\[65536\].*?\};',new,s,count=1,flags=re.S);assert n==1
 p.write_text(s)
 if Path('build').is_dir():im.save('build/cat-clearing-material.png')
