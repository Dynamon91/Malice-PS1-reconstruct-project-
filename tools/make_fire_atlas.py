"""Independent native RGB555 warm bark, dark ground, violet growth and red wood-ring studies."""
from pathlib import Path
import math,random
r=random.Random(61933)
pixels=[]
for y in range(64):
 for x in range(128):
  i=x//32;u=x%32;n=r.randint(-6,6)
  w=math.sin(u*.19+1.6*math.sin(y*.045))+math.sin(u*.09+y*.067)
  # Organic longitudinal warm bark and dark maroon track. Tile 2
  # and circular ring words remain exactly the previous study.
  a=u*2*math.pi/32;b=y*2*math.pi/64
  warp=.32*math.sin(1.7*b)+.16*math.cos(3*b+a)
  groove=math.sin(3*a+warp+.42*math.sin(b))+.47*math.cos(5*a+2*b)
  patch=math.sin(2*a+.7*math.sin(b))+.65*math.cos(3*b-a)
  if i==0: rgb=(138+int(10*patch+4*groove+n/4),117+int(10*patch+4*groove+n/5),max(0,int(4+3*patch)))
  elif i==1:
   rgb=(max(8,int(39+11*groove+8*patch+n/4)),max(0,int(9+4*groove+2*patch)),max(0,int(3+2*groove)))
  elif i==2:
   # C1181/C1192: deep blue underside, magenta/violet upper mottled growth.
   t=y/63
   field=math.sin(2*a+.7*math.sin(b))+.63*math.cos(3*b-a)+.35*math.sin(4*a+2*b)
   top=max(0,min(1,(.78-t)/.55))
   R=int(17+(118-17)*top+9*field+n/3)
   G=int(3+2*field+n/4)
   B=int(48+(86-48)*top+8*field+n/2)
   rgb=(max(8,R),max(0,G),max(8,B))
  else:
   v=math.sin(2*a+.85*math.sin(b))+.52*math.cos(3*b-a)
   rgb=(max(20,int(137+22*v+8*groove+n/4)),max(0,int(22+6*v)),max(0,int(37+9*v)))
  pixels.append(sum((max(0,min(255,c))>>3)<<(5*k) for k,c in enumerate(rgb)))
rings=[]
# Independent warped concentric growth, warm orange center and broad brown
# outer wood, narrow irregular dark grooves rather than a neon target.
for y in range(64):
 for x in range(64):
  dx=x-31.5;dy=y-31.5;ang=math.atan2(dy,dx)
  radius=math.hypot(dx,dy)
  rad=radius+1.5*math.sin(ang*5+.10*radius)+.9*math.sin(ang*9-.08*radius)+.5*math.sin(ang*3+radius*.17)
  phase=rad*1.02+.83*math.sin(rad*.33)+.64*math.sin(ang*4+rad*.18)
  wave=.5+.5*math.sin(phase)
  groove=wave**2.6
  hot=max(0,1-radius/29)**1.4
  outer= max(0,min(1,(radius-24)/10))
  small=.5+.5*math.sin(4*ang+radius*.25)
  n=r.randrange(-6,7)
  R=126+int(65*hot)-int(66*groove*(1-.44*outer))+int(12*small+n)
  G=72-int(34*hot)-int(35*groove*(1-.44*outer))+int(6*small+n/2)
  B=12-int(6*hot)-int(8*groove)+int(3*small+n/4)
  # Deep red core with broken darker mottling; dissolve into muted brown grain.
  core=max(0,1-radius/8)
  m=.5+.5*math.sin(3*ang+radius*.8)
  R-=int(105*core*(.65+.35*m));G-=int(27*core);B-=int(5*core)
  R=int(R*(1-outer*.32));G=int(G*(1-outer*.24))
  # Small muted knots in the outer grain.
  for kx,ky in ((12,43),(50,40)):
   kr=math.hypot(x-kx,(y-ky)*1.3)
   if kr<5.2:
    q=(.5+.5*math.sin(kr*2.7))**3*(1-kr/6)
    R-=int(42*q);G-=int(22*q);B-=int(3*q)
  rgb=(max(8,R),max(0,G),max(0,B))
  rings.append(sum((max(0,min(255,c))>>3)<<(k*5) for k,c in enumerate(rgb)))
from pack_texture import write_packed
with open('src/fire_textures.h','w') as f:
 f.write('/* Independent RGB555 native palette studies; no captured video pixels. */\n')
 write_packed(f,'fire_atlas_rle',pixels);write_packed(f,'fire_rings_rle',rings)
