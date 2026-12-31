"""Independently painted procedural materials for C 6/1/15. No extracted frames."""
from PIL import Image,ImageDraw,ImageFilter
import math,random
r=random.Random(615)
# Independently modelled stone relief for C1504--1548. Thick, crooked
# joints, rounded shoulders and shallow carved motifs. No extracted pixels.
import numpy as np
from scipy.ndimage import distance_transform_edt,gaussian_filter
S=128
yy,xx=np.mgrid[:S,:S]
def wave(x,y):
 return (np.sin(x*.115+y*.073)*9+np.sin(x*.221-y*.141)*6+
         np.sin(x*.048-y*.208)*9+np.sin(x*.49+y*.37)*2)
# Each native material uses a bounded luminance/hue ramp. Quantize final
# RGB555-compatible values explicitly; preserve the other atlas tiles.
def palette(lum,hue):
 v=np.clip(np.round(lum/8)*8,8,248).astype(np.int32)
 ratios=np.array([[1.0,1.0,.76],[.85,1.0,.73],[1.0,.92,.70],[.87,.94,.86]])
 c=ratios[np.asarray(hue,dtype=np.int32)]*v[...,None]
 return np.clip(np.round(c/8)*8,8,248).astype(np.uint8)
def poly_mask(points):
 im=Image.new('L',(S,S));ImageDraw.Draw(im).polygon(points,fill=255)
 return np.asarray(im)>0
def bevel_shade(mask,base,seed):
 dist=distance_transform_edt(mask)
 bevel=np.minimum(1,dist/7)**.65
 height=bevel*(8+2.6*np.sin(xx*.075+yy*.061+seed)+1.4*np.sin(xx*.22-yy*.095+seed))
 dy,dx=np.gradient(height)
 # Upper-left highlight, undercut lower/right sides, soft broad face.
 normal=(.75*dx+.62*dy+1.6)/np.sqrt(dx*dx+dy*dy+1)
 lum=(base+55*np.clip(normal/1.6,-.7,1.2)+wave(xx+seed*3,yy)+
      18*np.sin(xx*.07+yy*.05+seed))*bevel+19*(1-bevel)
 return lum
wall_lum=19+wave(xx,yy)*.35;wall_hue=np.ones((S,S),np.uint8)
rows=[(-6,35,[-26,37,101,154]),(32,66,[-6,62,132]),(63,98,[-27,37,102,151]),(94,134,[-5,64,133])]
for row,(y0,y1,edges) in enumerate(rows):
 for k,(x0,x1) in enumerate(zip(edges,edges[1:])):
  q=(row*5+k*3)%7;d=(row+k*2)%5
  points=[(x0+3,y0+7+d),(x0+10,y0+2),(x1-10,y0+1+q//2),
          (x1-2,y0+8),(x1-4-d,y1-7),(x1-12,y1-3-q//2),
          (x0+8,y1-3),(x0+2+d,y1-10)]
  msk=poly_mask(points);lum=bevel_shade(msk,105+q*6,row*7+k)
  wall_lum[msk]=lum[msk];wall_hue[msk]=(row+k)%3
wall=Image.fromarray(palette(wall_lum,wall_hue)).resize((64,64),Image.Resampling.LANCZOS)
# Final palette after resampling to keep indexed native storage bounded.
def requant(im):
 q=np.asarray(im,dtype=np.float32);val=q.max(axis=2)
 ratios=np.array([[1.,1.,.76],[.85,1.,.73],[1.,.92,.70],[.87,.94,.86]])
 norm=q/np.maximum(val[...,None],1)
 hues=np.argmin(((norm[:,:,None,:]-ratios[None,None,:,:])**2).sum(axis=3),axis=2)
 return Image.fromarray(palette(val,hues))
wall=requant(wall)
# Irregular moss-rimmed slab with softly sculpted shoulder. The floor
# geometry/collision does not change; alternating UV orientation is native.
floor_lum=24+wave(xx+5,yy+7)*.4;floor_hue=np.ones((S,S),np.uint8)
mask=poly_mask([(7,14),(21,5),(100,7),(119,19),(123,55),(116,110),(103,121),(24,123),(7,109),(4,63)])
lum=bevel_shade(mask,108,23);floor_lum[mask]=lum[mask];floor_hue[mask]=np.where((np.sin(xx*.11+yy*.06)[mask]>.35),2,0)
floor=requant(Image.fromarray(palette(floor_lum,floor_hue)).resize((64,64),Image.Resampling.LANCZOS))
# Two shallow sculptural lower-band motifs in a 64-wide tile. A spiral
# and a ribbed fan inspired by the recorded lower wall; exact original
# carving and unseen repetitions remain unknown.
def trim_panel(fan):
 h=Image.new('L',(S,S),14);d=ImageDraw.Draw(h)
 d.rounded_rectangle((4,7,123,122),10,fill=60)
 d.rounded_rectangle((11,14,116,114),8,fill=100)
 d.rounded_rectangle((19,22,108,106),5,fill=75)
 if fan:
  for i in range(-2,3):
   pts=[(64,91),(64+i*9,70),(64+i*16,50),(64+i*18,33)]
   d.line(pts,fill=133,width=8,joint='curve')
  d.ellipse((54,79,74,97),fill=132)
 else:
  pts=[(30,85),(30,42),(43,32),(93,39),(96,78),(82,92),(48,88),(45,60),(70,53),(79,65),(69,75)]
  d.line(pts,fill=27,width=13,joint='curve')
  d.line([(x-3,y-3) for x,y in pts],fill=128,width=5,joint='curve')
 z=gaussian_filter(np.asarray(h,dtype=float),1.7)
 dy,dx=np.gradient(z)
 lum=32+z*1.06+np.clip(1.3*dx+1.8*dy,-78,78)+wave(xx+13,yy+2)*.65
 hue=np.where(z>80,2,1)
 return requant(Image.fromarray(palette(lum,hue)).resize((32,64),Image.Resampling.LANCZOS))
trim=Image.new('RGB',(64,64));trim.paste(trim_panel(False),(0,0));trim.paste(trim_panel(True),(32,0))
# Independently shaded blue-gray billows with large curling lobes, deep
# clefts and transparent outer edge. A bounded grayscale ramp preserves
# the exact indexed storage of the unaffected original floor tile.
cloud=Image.new('RGB',(128,128));p=cloud.load()
lobes=[(26,66,23,27,.87),(49,42,27,24,1.0),(82,54,23,28,.79),(96,87,28,21,.58),(61,85,32,28,.57),(34,101,20,17,.34)]
for y in range(128):
 for x in range(128):
  v=0
  for a,b,rx,ry,amp in lobes:
   dx=(x-a)/rx;dy=(y-b)/ry;D=math.hypot(dx,dy)
   angle=math.atan2(dy,dx)
   swirl=.74+.26*math.sin(5.5*D-1.42*angle+0.9)
   soft=math.exp(-D*D*1.65)*amp*swirl
   v=max(v,soft)
  # A few darker channels inside the overlapping billows.
  v*=1-.34*math.exp(-((x-75)/15)**2-((y-77)/14)**2)
  edge=max(0,min(1,min(x,y,127-x,127-y)/12))
  v=max(0,min(1,(v-.035)*edge))
  shade=round(v*40)/40
  p[x,y]=(int(shade*114),int(shade*157),int(shade*186))
cloud=cloud.resize((64,64),Image.Resampling.LANCZOS)
p=cloud.load()
for y in range(64):
 for x in range(64):
  q=max(0,min(40,round(p[x,y][2]*40/186)))/40
  p[x,y]=(int(q*114),int(q*157),int(q*186))
# Independently modelled angular corona: unequal blade-shaped rays, dense
# bright yellow-green polygonal core and distinct broad inner spiral.
sun=Image.new('RGB',(128,128));p=sun.load()
rays=[(-2.87,58,0.12),(-2.30,51,0.16),(-1.83,39,0.17),(-1.44,63,0.11),(-0.88,44,0.18),(-0.26,52,0.14),(0.37,36,0.18),(0.97,49,0.13),(1.72,62,0.17),(2.28,41,0.18),(2.81,49,0.13)]
def wrap(v):return (v+math.pi)%(2*math.pi)-math.pi
def poly_radius(angle,r,n=10):
 t=(angle+math.pi/n)%(2*math.pi/n)-math.pi/n
 return r*math.cos(math.pi/n)/math.cos(t)
for y in range(128):
 for x in range(128):
  dx=x-63.5;dy=y-63.5;a=math.atan2(dy,dx);rr=math.hypot(dx,dy)
  core=poly_radius(a,32,10)
  edge=max(core+(L-core)*max(0,1-abs(wrap(a-A))/w) for A,L,w in rays)
  if rr<edge:
   if rr<core:
    value=max(0,min(1,(core-rr)/8))
    p[x,y]=(int(216+28*value),int(235+8*value),int(22+57*value))
   else:
    value=max(0,min(1,(edge-rr)/max(1,edge-core)))
    p[x,y]=(int(36+156*value),int(80+153*value),int(2+16*value))
d=ImageDraw.Draw(sun)
pts=[]
for i in range(190):
 t=i/189*math.pi*3.1;rad=3+i/189*22
 pts.append((64+rad*math.cos(t+0.65),64+rad*math.sin(t+0.65)))
d.line(pts,fill=(176,228,7),width=8,joint='curve')
sun=sun.resize((64,64),Image.Resampling.LANCZOS)
# Tilted sculpted stone relief, created from an original height field.
# The sockets, eyelids, brow, cheekbones, nose ridge and closed mouth are
# volumes (not line-drawn expressions). Light arrives from upper left.
m=Image.new('RGB',(128,128));p=m.load()
def ga(x,y,cx,cy,rx,ry):return math.exp(-((x-cx)/rx)**2-((y-cy)/ry)**2)
def relief(x,y):
 q=x*x+y*y
 z=0.36*max(0,1-q)**.64
 for side in (-1,1):
  z+=.105*ga(x,y,side*.37,-.31,.33,.15) # brow
  z-=.15*ga(x,y,side*.38,-.16,.25,.19) # socket
  z+=.095*ga(x,y,side*.39,-.08,.22,.07) # raised lid
  z+=.13*ga(x,y,side*.46,.23,.27,.25) # cheeks
  z-=.045*ga(x,y,side*.44,.48,.20,.26)
 z+=.18*ga(x,y,.01,-.11,.12,.32)
 z+=.22*ga(x,y,.015,.22,.17,.13)
 z-=.045*ga(x,y,-.14,.28,.08,.05)+.045*ga(x,y,.15,.28,.08,.05)
 z+=.042*ga(x,y,0,.49,.24,.055)
 z-=.065*ga(x,y,0,.55,.26,.045)
 z+=.065*ga(x,y,0,.63,.24,.085)+.07*ga(x,y,0,.76,.30,.15)
 return z
for Y in range(128):
 for X in range(128):
  dx=(X-63.5)/57;dy=(Y-63.5)/57;angle=math.atan2(dy,dx)
  edge=poly_radius(angle,1.04,12);rr=math.hypot(dx,dy)
  if rr>edge:continue
  # tilted face: upper edge rotated clockwise
  th=.31;x=math.cos(th)*dx+math.sin(th)*dy;y=-math.sin(th)*dx+math.cos(th)*dy
  fx=(relief(x+.012,y)-relief(x-.012,y))/.024
  fy=(relief(x,y+.012)-relief(x,y-.012))/.024
  diffuse=max(0,(-.58*(-fx)-.47*(-fy)+.46)/math.sqrt(1+fx*fx+fy*fy))
  lam=max(0,min(1,.52-.52*dx-.2*dy))
  shade=max(0,min(1,(.12+.78*diffuse)*lam))
  # fine stone grain, dark right side, naturally shaded lower relief
  grain=math.sin(38*x+17*y)*math.sin(27*y-9*x)*.027
  v=max(0,min(1,shade+grain))
  c=(int(5+79*v),int(10+126*v),int(11+145*v))
  # faint narrow faceted half rim facing the light; not a full outline
  if rr>edge-.025 and -3.1<angle<-0.67:c=(157,188,28)
  p[X,Y]=c
m=m.resize((64,64),Image.Resampling.LANCZOS)
atlas=Image.new('RGB',(128,192))
for img,xy in [(wall,(0,0)),(trim,(64,0)),(floor,(0,64)),(cloud,(64,64)),(sun,(0,128)),(m,(64,128))]:atlas.paste(img,xy)
atlas.save('build/moon-atlas.png')
px=[(a>>3)|((b>>3)<<5)|((c>>3)<<10) for a,b,c in atlas.get_flattened_data()]
from pack_indexed import write_indexed
from pack_texture import write_packed
with open('src/moon_textures.h','w') as f:
 f.write('/* Independent C 6/1/15 art, exact per-strip native storage. */\n')
 write_indexed(f,'moon_atlas_stone',px[:8192])
 write_indexed(f,'moon_atlas_cloud',px[8192:16384])
 write_packed(f,'moon_atlas_celestial_rle',px[16384:])
