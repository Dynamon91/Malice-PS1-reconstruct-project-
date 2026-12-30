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
# Dark blue-gray billows, independently created cloud panel.
cloud=Image.new('RGB',(128,128));p=cloud.load()
blobs=[(8,73,28,22),(35,52,32,28),(61,85,32,26),(84,43,28,23),(113,76,34,32),(18,111,30,29),(73,119,38,19)]
for y in range(128):
 for x in range(128):
  v=0
  for a,b,rx,ry in blobs:
   d=((x-a)/rx)**2+((y-b)/ry)**2
   glow=math.exp(-d*2.7)*(0.65+0.35*max(0,min(1,(b-y+ry)/ry)))
   v=max(v,glow)
  p[x,y]=(int(v*55),int(v*92),int(v*112))
cloud=cloud.resize((64,64),Image.Resampling.LANCZOS)
# Sun: asymmetric spiked corona, yellow-green spiral.
sun=Image.new('RGB',(128,128));p=sun.load()
for y in range(128):
 for x in range(128):
  dx=x-63.5;dy=y-63.5;a=math.atan2(dy,dx);rr=math.hypot(dx,dy)
  edge=33+24*max(0,math.cos(a*11+0.2))**8+5*math.sin(3*a)
  if rr<edge:
   g=max(0,1-(rr-25)/max(1,edge-25))
   p[x,y]=(int(146+109*g),int(177+78*g),int(7+78*g))
d=ImageDraw.Draw(sun)
d.ellipse((35,35,92,92),fill=(239,249,50))
pts=[]
for i in range(240):
 t=i/239*math.pi*4.2;rad=3+i/239*21
 pts.append((64+rad*math.cos(t),64+rad*math.sin(t)))
d.line(pts,fill=(166,211,40),width=6)
sun=sun.resize((64,64),Image.Resampling.LANCZOS)
# Orb face, sculptural dark blue/cyan stone relief. Green tint applied when aligned.
m=Image.new('RGB',(128,128));p=m.load()
for y in range(128):
 for x in range(128):
  dx=(x-63.5)/57;dy=(y-63.5)/57;q=dx*dx+dy*dy
  if q<1:
   light=max(0,1-q)**.5*(0.62-0.18*dx-0.25*dy)
   p[x,y]=(int(17+light*82),int(28+light*98),int(30+light*116))
d=ImageDraw.Draw(m)
for x in [43,84]:
 d.ellipse((x-17,43,x+17,62),fill=(23,43,49))
 d.ellipse((x-11,49,x+11,58),fill=(62,84,86))
 d.arc((x-18,30,x+18,57),195,340,fill=(81,99,104),width=5)
d.polygon([(64,50),(56,74),(66,79),(75,72)],fill=(76,95,101))
d.line([(43,88),(53,92),(63,94),(76,92),(87,87)],fill=(24,40,47),width=5)
d.arc((43,76,89,101),20,160,fill=(79,102,105),width=2)
d.arc((7,7,121,121),188,300,fill=(162,190,57),width=2)
m=m.resize((64,64),Image.Resampling.LANCZOS)
atlas=Image.new('RGB',(128,192))
for img,xy in [(wall,(0,0)),(trim,(64,0)),(floor,(0,64)),(cloud,(64,64)),(sun,(0,128)),(m,(64,128))]:atlas.paste(img,xy)
atlas.save('build/moon-atlas.png')
px=[(a>>3)|((b>>3)<<5)|((c>>3)<<10) for a,b,c in atlas.get_flattened_data()]
with open('src/moon_textures.h','w') as f:
 f.write('/* Independent C 6/1/15 stone, sky and celestial art. */\nstatic const uint16_t moon_atlas_tex[24576] __attribute__((aligned(4)))={\n')
 for i in range(0,len(px),16):f.write(','.join('0x%04x'%v for v in px[i:i+16])+',\n')
 f.write('};\n')
