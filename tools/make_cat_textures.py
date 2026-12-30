from pack_texture import write_packed
"""Reconstructed independent materials using C area 6/1/2 measured floor.
No source frame pixels used as textures; palette and silhouettes informed by C/B.
"""
import json,numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter,distance_transform_edt
from scipy.spatial import cKDTree
rng=np.random.default_rng(312)
N=256; xmin,zmin=-1536,-768;span=3072
fit=json.load(open('docs/cat-camera-fit.json'));poly=[((p[0]-xmin)*255/span,(p[2]-zmin)*255/span) for p in fit['path_world']]
m=Image.new('1',(N,N));ImageDraw.Draw(m).polygon(poly,fill=1);inside=np.asarray(m,bool)
dist=distance_transform_edt(inside)-distance_transform_edt(~inside)
Y,X=np.mgrid[:N,:N];W=xmin+X*span/255;Z=zmin+Y*span/255
# green spotlight at the patch, nearly black far woodland, mottled/mossy floor.
light=np.exp(-((W-70)**2+(Z-940)**2)/480000)
far=np.clip((2200-Z)/1100,.04,1)
noise=gaussian_filter(rng.normal(0,1,(N,N)),.8)*10
fine=rng.normal(0,1,(N,N))*2.2
ground=np.stack([3+5*light+noise*.15,15+58*light+noise+fine,7+14*light+noise*.35],axis=2)*far[:,:,None]
# broad irregular dark copper cobbles; patch radii from projected contour.
pts=[]
for yy in range(-10,N+12,9):
 for xx in range(-10,N+12,10):pts.append([xx+rng.uniform(-3.7,3.7),yy+rng.uniform(-3.6,3.6)])
ds,ids=cKDTree(pts).query(np.stack([X,Y],axis=2),k=2);gap=ds[:,:,1]-ds[:,:,0]
j=rng.normal(0,6,len(pts))[ids[:,:,0]]
crack=np.clip((gap-.1)/1.3,0,1)
stone=np.stack([26+40*light+j+noise,14+23*light+j*.6+noise*.6,3+8*light+noise*.2],2)
stone*=.24+.76*crack[:,:,None];stone*=far[:,:,None]
out=np.where(inside[:,:,None],stone,ground)
# dark serrated border, visible mustard/olive highlights in C.
edge=(dist>-5)&(dist<1);out[edge]=np.array([6,18,3])+noise[edge,None]*.25
im=Image.fromarray(np.uint8(np.clip(out,0,255)),'RGB');d=ImageDraw.Draw(im)
for _ in range(5000):
 y,x=rng.integers(1,N-1,2)
 if -6<dist[y,x]<.4:
  dx=int(rng.integers(-4,5));dy=int(rng.integers(-5,5));c=float(rng.uniform(.25,1.3))
  d.line([(x,y),(x+dx,y+dy)],fill=(int(68*c),int(76*c),int(8*c)),width=1)
# Cat body is a striped curled magical form, not a four-legged regular cat.
U,V=np.meshgrid(np.linspace(0,2*np.pi,64),np.linspace(0,1,64));belly=np.sin(U)
stripe=(np.sin(V*2*np.pi*3.5 + .90*np.sin(U*4)+.60*np.cos(U*7)+.27*np.sin(V*49+U*3))>.12)
shade=.78+.20*np.cos(U+1.1);grain=rng.normal(0,2,(64,64))
red=np.stack([205*shade+grain,(33+23*(.5+.5*np.cos(U)))*shade+grain,9*shade+grain],2)
black=np.stack([12*shade+grain,5*shade+grain,4*shade+grain],2)
body=np.where(stripe[:,:,None],black,red)
white=np.stack([227*shade+grain,188*shade+grain,154*shade+grain],2)
white2=np.stack([232*shade+grain,207*shade+grain,225*shade+grain],2)
body=np.where((belly>-.30+np.sin(V*60)*.09)[:,:,None],white2,body)
body=np.where(((belly>-.40)&(belly<=-.30))[:,:,None],white,body)
body=Image.fromarray(np.uint8(np.clip(body,0,255)),'RGB')
# Independently drawn feline muzzle + glinting green eyes; low-res polygons.
face=Image.new('RGB',(64,64),'#be2f13');fd=ImageDraw.Draw(face)
fd.polygon([(0,2),(18,0),(24,17),(14,20),(0,14)],fill='#18100c')
fd.polygon([(64,2),(46,0),(40,17),(50,20),(64,14)],fill='#18100c')
fd.polygon([(3,20),(28,15),(31,29),(25,40),(6,36)],fill='#e8ddae');fd.polygon([(33,29),(36,15),(61,20),(58,36),(39,40)],fill='#e8ddae')
fd.ellipse((6,19,29,37),fill='#789b31');fd.ellipse((35,19,58,37),fill='#789b31')
fd.ellipse((17,19,23,36),fill='#17251a');fd.ellipse((42,19,48,36),fill='#17251a')
fd.ellipse((8,34,32,55),fill='#e8dfc7');fd.ellipse((32,34,56,55),fill='#e8dfc7')
fd.polygon([(27,34),(37,34),(32,41)],fill='#19120c');fd.arc((15,38,49,54),10,170,fill='#49301e',width=3)
# Second localized clearing: two observed patches at C 306.5/315.5;
# local coordinates estimated, not a recovered global layout.
# Half-width atlas in remaining PS1 VRAM, preserving the initial patch.
NX,NZ=128,256
Y2,X2=np.mgrid[:NZ,:NX]
W2=-1536+X2*3072/127;Z2=2304+Y2*3072/255
light2=np.maximum(np.exp(-((W2-40)**2+(Z2-2780)**2)/440000),.8*np.exp(-((W2-360)**2+(Z2-3550)**2)/320000))
light2=np.maximum(light2,.8*np.exp(-((W2-150)**2+(Z2-4230)**2)/390000));light2=np.maximum(light2,.85*np.exp(-((W2-260)**2+(Z2-4870)**2)/260000))
seam=np.clip((Z2-2304)/120,0,1)
fade=np.where(Z2<4000,np.clip((4400-Z2)/650,.03,1),np.clip(.47+(Z2-4000)/1800,.47,1))
noise2=gaussian_filter(rng.normal(0,1,(NZ,NX)),.7)*11
base2=np.stack([4+5*light2+noise2*.15,10+75*light2+noise2,5+18*light2+noise2*.32],2)*seam[:,:,None]*fade[:,:,None]
poly2=[(-470,2640),(-230,2490),(85,2450),(450,2540),(620,2820),(470,3010),(170,3100),(-140,3080),(-420,2930)]
poly3=[(90,3370),(300,3290),(540,3320),(700,3480),(640,3650),(390,3730),(120,3650),(-80,3510)]
m2=Image.new('1',(NX,NZ));dd=ImageDraw.Draw(m2)
poly4=[(-350,3950),(-70,3820),(300,3850),(530,4030),(460,4320),(160,4460),(-230,4330)]
poly5=[(-100,4640),(180,4520),(500,4620),(600,4880),(450,5100),(160,5130),(-130,4910)]
for polygon in (poly2,poly3,poly4,poly5):dd.polygon([((x+1536)*127/3072,(z-2304)*255/3072) for x,z in polygon],fill=1)
ins2=np.asarray(m2,bool);dist2=distance_transform_edt(ins2)-distance_transform_edt(~ins2)
pts2=[(x+rng.uniform(-2.2,2.2),y+rng.uniform(-3.2,3.2)) for x in range(-5,NX+8,6) for y in range(-8,NZ+10,9)]
ds2,ids2=cKDTree(pts2).query(np.stack([X2,Y2],2),k=2)
crack2=np.clip((ds2[:,:,1]-ds2[:,:,0]-.1)/1.0,0,1)
stone2=np.stack([20+37*light2+noise2,12+22*light2+noise2*.5,3+6*light2+noise2*.2],2)*(.22+.78*crack2[:,:,None])*seam[:,:,None]*fade[:,:,None]
out2=np.where(ins2[:,:,None],stone2,base2)
edge2=(dist2>-4)&(dist2<1);out2[edge2]=np.array([6,19,3])+noise2[edge2,None]*.21
im2=Image.fromarray(np.uint8(np.clip(out2,0,255)),'RGB');d2=ImageDraw.Draw(im2)
for _ in range(3500):
 y,x=rng.integers(1,NZ-1),rng.integers(1,NX-1)
 if -5<dist2[y,x]<.4:
  dx=int(rng.integers(-2,3));dy=int(rng.integers(-4,5));c=float(rng.uniform(.25,1.3))
  d2.line([(x,y),(x+dx,y+dy)],fill=(int(68*c),int(76*c),int(8*c)),width=1)
# Dark red wicker material inspired by woven lines in 307–315s; all newly drawn.
nest=Image.new('RGB',(64,64),'#210b04');nd=ImageDraw.Draw(nest)
for y in range(0,64,5):
 for x in range(-16,64,16):
  phase=(y//5)%2*7
  a=x+phase;v=int(rng.integers(55,103))
  nd.line([(a,y+2),(a+5,y),(a+12,y+1),(a+16,y+3)],fill=(v,int(v*.28),int(v*.07)),width=2)
  nd.line([(a,y+4),(a+9,y+3),(a+16,y+5)],fill=(v//2,v//9,3),width=1)
# New bitmap lettering, not sampled from video. Two observed dialogue lines.
caption=Image.new('RGB',(256,40),'black');cap=ImageDraw.Draw(caption)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',15)
for j,line in enumerate(["Fly da coop, liddle boidies","Time ta leave da nest..."]):
 cap.text((1,j*19),line,font=font,fill='#bfd9ed',stroke_width=1,stroke_fill='#233f60')
# Repeatable green-blue flagstone and moss textures, newly drawn as model materials.
def stone_material(n,w,h,base,jitter,cell):
 yy,xx=np.mgrid[:h,:w]
 pts=[(x+rng.uniform(-cell*.38,cell*.38),y+rng.uniform(-cell*.38,cell*.38)) for x in range(-cell,w+cell,cell) for y in range(-cell,h+cell,cell)]
 ds,ii=cKDTree(pts).query(np.stack([xx,yy],2),k=2)
 edge=np.clip((ds[:,:,1]-ds[:,:,0]-.2)/1.4,0,1)
 val=rng.normal(0,jitter,len(pts))[ii[:,:,0]]+gaussian_filter(rng.normal(0,1,(h,w)),.8)*jitter
 a=np.array(base)[None,None,:]+val[:,:,None]
 a*=.28+.72*edge[:,:,None]
 return Image.fromarray(np.uint8(np.clip(a,0,255)),'RGB')
flag=stone_material(1,64,64,[20,57,51],8,22)
grass=Image.new('RGB',(64,64));yy,xx=np.mgrid[:64,:64];g=gaussian_filter(rng.normal(0,1,(64,64)),.8)*18
grass=Image.fromarray(np.uint8(np.clip(np.stack([8+g*.25,49+g,24+g*.38],2),0,255)),'RGB')
wall=stone_material(1,64,64,[145,85,36],26,13)
roof=stone_material(1,64,32,[26,45,103],8,7)
# Text was read from the user's C footage, not captured pixels; first seven observed pages.
pages=[
 ["Hello little kitte... Alice?","Alice!!!"],
 ["My goodness me, what on Earth","happened to you?"],
 ["What??? A dog??? I don't have my","hearing aid with me, sweetie..."],
 ["Hmmm, I think we should turn you","back into a proper young lady,","don't you?"],
 ["I'll need some special items to","magic you back."],
 ["3 Eyes of Newt","2 Crow's Feathers","and some Deadly Nightshade"],
 ["Wait a second! These spores might","help you..."],
 ["Jump up onto these to reach those","difficult to get to places..."],
 ["Oh dear, where's my head? Some","other things you should know..."],
 ["Use × to jump,","○ to startle any scary monsters,"],
 ["and use □ to hit them back if","they get fresh with you."],
 ["You haven't got everything I need","yet, dearie..."]]
dialogues=[]
dfont=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',12)
for i,page in enumerate(pages):
 dia=Image.new('RGB',(256,56),'black');dd=ImageDraw.Draw(dia)
 for j,line in enumerate(page):
  x=2
  for ch in line:
   color={'×':'#7b9dff','○':'#ee7066','□':'#f08bc6'}.get(ch,'#bfd9ed')
   dd.text((int(x),j*17),ch,font=dfont,fill=color,stroke_width=1,stroke_fill='#233f60')
   x+=dd.textlength(ch,font=dfont)
 dialogues.append(('cat_witch_dialog'+str(i),dia))
# Small native textures for pond, independently painted and procedurally synthesized.
wy,wx=np.mgrid[:32,:64];wave=np.sin(wx*.41+np.sin(wy*.55)*1.5)+np.sin(wy*.62+np.cos(wx*.21)*2)
n=gaussian_filter(rng.normal(0,1,(32,64)),.65)*13
water=Image.fromarray(np.uint8(np.clip(np.stack([4+wave*1.1+n*.16,111+wave*5+n*.45,116+wave*6+n*.5],2),0,255)),'RGB')
ly,lx=np.mgrid[:32,:64];dx=(lx-31.5)/31.5;dy=(ly-15.5)/15.5;rad=np.sqrt(dx*dx+dy*dy);ang=np.arctan2(dy,dx)
vein=np.maximum(0,np.cos(ang*10+rad*1.5))**12*(1-rad.clip(0,1))
lc=np.stack([8+vein*32,90+vein*88+np.sin(rad*20)*3,21+vein*24],2)
leaf=Image.fromarray(np.uint8(np.clip(lc,0,255)),'RGB')
images=[('cat_water',water),('cat_lily',leaf),('cat_ground',im),('cat_body',body),('cat_face',face),('cat_ground2',im2),('cat_nest',nest),('cat_caption',caption),('cat_flagstone',flag),('cat_house_grass',grass),('cat_house_wall',wall),('cat_house_roof',roof)]+dialogues
with open('src/cat_textures.h','w') as f:
 f.write('/* Independent cat forest + striped body materials; video-derived measurements, no source pixels. */\n')
 for name,img in images:
  img.save('build/'+name+'.png');pix=[(r>>3)|((g>>3)<<5)|((b>>3)<<10) for r,g,b in img.get_flattened_data()]
  if name.startswith('cat_witch_dialog'):
   write_packed(f,name+'_tex',pix);continue
  f.write(f'static const uint16_t {name}_tex[{len(pix)}] __attribute__((aligned(4)))={{\n')
  for i in range(0,len(pix),16): f.write(','.join('0x%04x'%v for v in pix[i:i+16])+',\n')
  f.write('};\n')
