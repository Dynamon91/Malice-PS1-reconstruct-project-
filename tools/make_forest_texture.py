"""Generate scene-specific native textures, not source video crops."""
import json, math
import numpy as np
from scipy.ndimage import gaussian_filter,distance_transform_edt
from scipy.spatial import cKDTree
from PIL import Image,ImageDraw
from pathlib import Path
rng=np.random.default_rng(501)
fit=json.load(open('docs/forest-camera-fit.json'))
N=256
xmin,zmin=-1280,-768
span=2560
poly=[((p[0]-xmin)*255/span,(p[2]-zmin)*255/span) for p in fit['path_world']]
m=Image.new('1',(N,N));ImageDraw.Draw(m).polygon(poly,fill=1)
inside=np.array(m,bool);dist=distance_transform_edt(inside)-distance_transform_edt(~inside)
Y,X=np.mgrid[:N,:N]
W=xmin+X*span/255;Z=zmin+Y*span/255
# Long-range color variation and a distinctly cyan pools-of-light area under hanging object.
light=np.exp(-((W-60)**2+(Z-700)**2)/290000)
noise=gaussian_filter(rng.normal(0,1,(N,N)),1.0)*9
noise2=gaussian_filter(rng.normal(0,1,(N,N)),4)*25
ground=np.stack([23+10*light+noise*.45,56+34*light+noise+noise2,88+30*light+noise+noise2],axis=2)
# Irregular stone cells. Seeded jitter, cracks from distance to two nearest cells.
pts=[]
for y in range(-9,N+12,10):
 for x in range(-9,N+12,12):pts.append([x+rng.uniform(-4,4),y+rng.uniform(-3,3)])
d,index=cKDTree(pts).query(np.stack([X,Y],axis=2),k=2)
gap=d[:,:,1]-d[:,:,0]
stone_jitter=rng.normal(0,7,len(pts))[index[:,:,0]]
crack=np.clip((gap-.25)/1.2,0,1)
stone=np.stack([60+28*light+stone_jitter+noise,89+84*light+stone_jitter+noise,110+66*light+stone_jitter+noise],axis=2)
stone=stone*(.46+.54*crack[:,:,None])
out=np.where(inside[:,:,None],stone,ground)
# Feathered dark grass border, carefully matched to the observed cobalt/teal palette.
edge=(np.abs(dist)<4.4)&~inside
out[edge]=np.array([12,36,49])+np.stack([noise[edge],noise[edge],noise[edge]],1)
image=Image.fromarray(np.uint8(np.clip(out,0,255)),'RGB')
draw=ImageDraw.Draw(image)
for _ in range(2200):
 y,x=rng.integers(1,N-1,2)
 if -5.7<dist[y,x]<.2:
  l=rng.integers(2,7);dx=rng.integers(-3,4);shade=rng.uniform(.65,1.3)
  draw.line([(x,y),(x+dx,y-l)],fill=tuple(int(c*shade) for c in (29,84,102)),width=1)
# Bark: draw winding grain, dark shading; tile around trunks, no video pixels.
T=64
y,x=np.mgrid[:T,:T]
bark=np.zeros((T,T,3))
waves=np.sin(x*.96+np.sin(y*.13)*.75)+.45*np.cos(x*2.7+y*.05)+.3*np.sin(x*.42-y*.07)
for k,(base,amp) in enumerate([(43,15),(38,13),(31,10)]):bark[:,:,k]=base+amp*waves+gaussian_filter(rng.normal(0,2,(T,T)),.7)
# carven band: repeating pale etched swirls over blue-gray ornament base, stylized only.
pod=Image.new('RGB',(64,64),'#36485a');pd=ImageDraw.Draw(pod)
for y in range(64):
 shade=int(8*math.sin(y*.18));pd.line([(0,y),(63,y)],fill=(53+shade,66+shade,83+shade))
pd.line([(0,3),(63,3)],fill='#95a7bb',width=2);pd.line([(0,59),(63,59)],fill='#8298aa',width=2)
for x0 in range(-8,72,16):
 for y0 in (13,35):pd.arc((x0,y0,x0+17,y0+16),0,330,fill='#8193ad',width=1);pd.ellipse((x0+7,y0+6,x0+9,y0+8),fill='#9caaba')
hud=Image.new('RGB',(64,32),'black')
hd=ImageDraw.Draw(hud)
# Pixel heart silhouette with warm lobes and specular highlight, independently drawn.
hd.ellipse((1,1,16,16),fill='#b64c29');hd.ellipse((12,1,27,16),fill='#a63a23')
hd.polygon([(2,9),(26,8),(25,16),(15,29),(12,26),(2,15)],fill='#a7472b')
hd.ellipse((4,3,13,11),fill='#ef9452');hd.ellipse((15,4,22,10),fill='#d06c35')
hd.line([(6,13),(15,23),(24,13)],fill='#de6736',width=2)
# Hand-pixel-styled 5/5 numerals.
from PIL import ImageFont
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13)
hd.text((30,7),'5/5',fill='#e8f4ff',font=font,stroke_width=0)
for name,img in [('forest_hud',hud),('forest_ground',image),('forest_bark',Image.fromarray(np.uint8(np.clip(bark,0,255)),'RGB')),('forest_pod',pod)]:
 img.save('build/'+name+'.png')
with open('src/forest_textures.h','w') as f:
 f.write('/* Independent generated RGB555 textures, no extracted video pixels. */\n')
 for name,img in [('forest_hud',hud),('forest_ground',image),('forest_bark',Image.fromarray(np.uint8(np.clip(bark,0,255)),'RGB')),('forest_pod',pod)]:
  pix=[(r>>3)|((g>>3)<<5)|((b>>3)<<10) for r,g,b in img.get_flattened_data()]
  f.write(f'static const uint16_t {name}_tex[{len(pix)}] __attribute__((aligned(4)))={{\n')
  for i in range(0,len(pix),16): f.write(','.join('0x%04x'%v for v in pix[i:i+16])+',\n')
  f.write('};\n')
