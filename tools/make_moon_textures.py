"""Independently painted procedural materials for C 6/1/15. No extracted frames."""
from PIL import Image,ImageDraw,ImageFilter
import math,random
r=random.Random(615)
# Wall tiles: irregular polygonal relief, moss cracks and dark mortar.
S=128
wall=Image.new('RGB',(S,S),(15,30,27));d=ImageDraw.Draw(wall)
for row in range(3):
 y=row*43-2
 xs=[-20,28,69,105,149] if row%2 else [-8,43,86,138]
 for a,b in zip(xs,xs[1:]):
  p=[(a+3,y+4),(b-4,y+1),(b-2,y+5),(b-5,y+37),(a+7,y+40),(a+1,y+34)]
  base=r.randrange(118,179);d.polygon(p,fill=(base-8,base+9,base-17))
  d.line([p[0],p[1],p[2]],fill=(min(255,base+37),min(255,base+43),base+5),width=4)
  d.line([p[2],p[3],p[4],p[5]],fill=(base//2,base*2//3,base//2),width=4)
  d.line([(a+4,y+7),(a+7,y+31)],fill=(base+12,base+15,base-4),width=3)
wall=wall.filter(ImageFilter.GaussianBlur(1.0))
# Stone floor, single irregular block shaded and beveled.
floor=Image.new('RGB',(S,S),(21,35,20));d=ImageDraw.Draw(floor)
d.polygon([(8,5),(117,8),(123,21),(116,117),(10,122),(5,100)],fill=(159,163,111))
d.line([(8,8),(115,11),(120,23)],fill=(204,208,139),width=9)
d.line([(117,24),(114,115),(13,120)],fill=(73,88,49),width=10)
d.line([(12,17),(12,98)],fill=(192,197,122),width=5)
floor=floor.filter(ImageFilter.GaussianBlur(2.0))
# Lower band: carved spiral stone panel and ribbed edges.
trim=Image.new('RGB',(S,S),(40,53,35));d=ImageDraw.Draw(trim)
d.rounded_rectangle((5,7,122,121),radius=8,fill=(121,137,86),outline=(58,72,48),width=7)
d.rounded_rectangle((13,13,113,113),radius=5,outline=(194,195,132),width=5)
pts=[(31,82),(31,39),(85,39),(85,86),(49,86),(49,56),(68,56),(68,69)]
d.line(pts,fill=(51,67,42),width=13,joint='curve');d.line([(x-2,y-2) for x,y in pts],fill=(185,190,126),width=5,joint='curve')
trim=trim.filter(ImageFilter.GaussianBlur(1.2))
for im in [wall,floor,trim]:
 p=im.load()
 for y in range(S):
  for x in range(S):
   n=r.randrange(-11,12);col=p[x,y];p[x,y]=tuple(max(0,min(255,c+n)) for c in col)
wall=wall.resize((64,64),Image.Resampling.LANCZOS)
floor=floor.resize((64,64),Image.Resampling.LANCZOS)
trim=trim.resize((64,64),Image.Resampling.LANCZOS)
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
