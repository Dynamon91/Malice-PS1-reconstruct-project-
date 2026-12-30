"""Independent native materials for C 6/1/5; no reference frame pixels."""
from pack_texture import write_packed
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from scipy.ndimage import gaussian_filter
from pathlib import Path
rng=np.random.default_rng(6125)
N=64;y,x=np.mgrid[:N,:N]
n=gaussian_filter(rng.normal(0,1,(N,N)),.7)*16
g=gaussian_filter(rng.normal(0,1,(N,N)),2)*36
def rgb(r,g,b):return Image.fromarray(np.uint8(np.clip(np.stack(np.broadcast_arrays(r,g,b),2),0,255)),'RGB')
grass=rgb(7+n*.2,91+n+g,12+n*.25)
d=ImageDraw.Draw(grass)
for _ in range(160):
 a,b=rng.integers(0,64,2);c=int(rng.integers(34,116));d.line((a,b,a+int(rng.integers(-3,4)),b-int(rng.integers(1,5))),fill=(c//8,c,c//6))
shore=rgb(88+n+g*.4,119+n+g*.4,41+n*.4)
waterwave=np.cos(x*.70+np.sin(y*.34)*1.5)*np.sin(y*.66+np.sin(x*.29)*1.3);light=(np.abs(waterwave)>.64)*25+g*.3
water=rgb(4+n*.12,145+light+n*.15,210+light+n*.1)
grooves=np.sin(x*1.1+np.sin(y*.12)*1.5)+.4*np.sin(x*2.7+y*.04)
bark=rgb(100+grooves*33+n,65+grooves*24+n,13+grooves*6+n*.3)
atlas=Image.new('RGB',(128,192))
for pos,t in zip([(0,0),(64,0),(0,64),(64,64)],[grass,shore,water,bark]):atlas.paste(t,pos)
# Procedural painted sky backdrop, not a sampled screenshot.
yy,xx=np.mgrid[:64,:128]
cloud=gaussian_filter(rng.random((64,128)),2.0)
cloud=(cloud-cloud.min())/(cloud.max()-cloud.min())
belt=np.exp(-((yy-36)/11)**2)
alpha=np.clip((cloud-.43)*3.1,0,1)*belt
sky=rgb(8+199*alpha,69+yy*.45+157*alpha,192+62*alpha)
atlas.paste(sky,(0,128))
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',14)
def dialog(lines):
 o=Image.new('RGB',(256,48),'black');d=ImageDraw.Draw(o)
 for i,line in enumerate(lines):
  x=3;y=2+i*19;d.text((x+1,y+1),line,font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",13 if len(line)>29 else 14),fill='#29415b');d.text((x,y),line,font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",13 if len(line)>29 else 14),fill='#c5ddec')
 return o
pages=[dialog(["A quick bit of info on","using Alice's Bat..."]),dialog(["Press □ to slash an enemy","infront of you."]),dialog(["Press ○ to make a quake","which will hit all enemies nearby."]),dialog(["Hey, Alice! Jump up here to catch","a ride..."]),dialog(["This key looks like one of many...!"])]
# Three-line timed riddle captions transcribed from the later-build footage.
def intro_dialog(lines):
 o=Image.new("RGB",(256,48),"black");d=ImageDraw.Draw(o)
 fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',12)
 for i,line in enumerate(lines):
  d.text((3,i*15),line,font=fnt,fill='#c5ddec',stroke_width=1,stroke_fill='#29415b')
 return o
pages += [intro_dialog(["Riddle me this..? I smells a rat","I sniffs me a girl,","I sniffs me a cat?"]),intro_dialog(["By my rattling beetle'd bones,","She will not have my magic","Moonstones"])]
def out(name,im):
 a=np.asarray(im,dtype=np.uint16);v=(a[:,:,0]>>3)|((a[:,:,1]>>3)<<5)|((a[:,:,2]>>3)<<10)
 if name=='day_keyhud_tex':
  write_packed(f,name+'_rle',v.ravel());return
 if name.startswith('day_dialog'):
  write_packed(f,name,v.ravel());return
 f.write(f'static const uint16_t {name}[{v.size}] __attribute__((aligned(4)))={{\n')
 vals=v.ravel()
 for i in range(0,len(vals),16):f.write(','.join(f'0x{x:04x}' for x in vals[i:i+16])+',\n')
 f.write('};\n')
# Independently redrawn key HUD icon and numeral, informed by C 699/712.
# Image uses native black transparent RGB555 background.
keyhud=Image.new('RGB',(128,64))
kd=ImageDraw.Draw(keyhud)
kd.ellipse((4,2,16,15),outline='#a9762a',width=3)
kd.ellipse((5,2,16,13),outline='#e8ca6c',width=2)
kd.line([(12,12),(25,26)],fill='#a97931',width=5)
kd.line([(12,12),(25,26)],fill='#e8c15a',width=2)
kd.line([(20,20),(26,16)],fill='#e5c25b',width=3)
kd.line([(24,24),(30,20)],fill='#b88d3b',width=3)
nf=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',13)
kd.text((34,8),'1',font=nf,fill='#d3e2e8',stroke_width=1,stroke_fill='#537385')
kd.text((47,8),'2',font=nf,fill='#d3e2e8',stroke_width=1,stroke_fill='#537385')
kd.text((60,8),'3',font=nf,fill='#d3e2e8',stroke_width=1,stroke_fill='#537385')
kd.text((73,8),'4',font=nf,fill='#d3e2e8',stroke_width=1,stroke_fill='#537385')
for j in range(5,8):kd.text((34+(j-1)*13,8),str(j),font=nf,fill='#d3e2e8',stroke_width=1,stroke_fill='#537385')
kd.text((34,40),'8',font=nf,fill='#d3e2e8',stroke_width=1,stroke_fill='#537385')
stone_n=gaussian_filter(rng.normal(0,1,(64,64)),1.0)*18
skull_stone=rgb(73+stone_n,119+stone_n,130+stone_n)
# Dark layered rock behind the lower red caps, separately drawn, no source pixels.
cy,cx=np.mgrid[:64,:64]
noise=gaussian_filter(rng.normal(0,1,(64,64)),.65)*14
strata=np.sin((cy+2*np.sin(cx*.12))*.65)*8+np.cos(cy*.18)*5
cliff=rgb(7+noise*.2+strata*.25,18+noise*.4+strata*.7,50+noise+strata*1.4)
# C shows a soft red-to-violet rim with a small central fleck.
rr=np.sqrt(((cx-31.5)/31.5)**2+((cy-31.5)/31.5)**2)
rim=np.clip((rr-.54)*2.1,0,1)
light=np.exp(-((cx-22)**2+(cy-20)**2)/500)*19
spot=np.exp(-((cx-31)**2+(cy-31)**2)/4)*35
capred=rgb(190+36*(1-rim)+light-115*rim+spot,13+light*.4,33+90*rim+light*.4+spot)
cappulse=rgb(148+45*(1-rim)-128*rim+light+spot,8+light*.15+spot*.4,210+29*(1-rim)+light+spot)
# Independently painted texture motifs of the tall nest creatures.
n=gaussian_filter(rng.normal(0,1,(64,64)),.8)*20
body=rgb(153+20*np.sin(cx*.12)+n,36+14*np.cos(cy*.16)+n*.5,13+n*.25)
d=ImageDraw.Draw(body)
for j in range(5):
 xx,yy=rng.integers(1,63,2);r=int(rng.integers(3,7));d.polygon([(xx-r,yy),(xx-r//2,yy-r),(xx+r//2,yy-r+2),(xx+r,yy+1),(xx+r//3,yy+r),(xx-r//2,yy+r)],fill=(int(rng.integers(58,91)),int(rng.integers(128,197)),int(rng.integers(13,40))))
a=np.arctan2(cy-31.5,cx-31.5)
r=np.hypot(cx-31.5,cy-31.5)/32
m=(np.cos(a*5+r*5)+1)/2
head=rgb(77+105*r.clip(0,1)+n+25*m,47+40*(1-r.clip(0,1))+n*.4+36*m,106+95*(1-r.clip(0,1))+n+25*m)
d=ImageDraw.Draw(head)
d.polygon([(0,23),(14,13),(27,17),(17,28),(8,46),(0,48)],fill='#678e33')
d.polygon([(45,0),(58,7),(61,15),(49,19),(37,10)],fill='#8b311d')
nest=Image.new('RGB',(64,64),'#172605');nd=ImageDraw.Draw(nest)
for yy in range(0,64,5):
 for xx in range(-16,64,18):
  off=(yy//5)%2*9;v=int(rng.integers(55,120))
  nd.line([(xx+off,yy+3),(xx+off+7,yy),(xx+off+14,yy+1),(xx+off+18,yy+3)],fill=(v*2//3,v,8),width=2)
  nd.line([(xx+off,yy+4),(xx+off+9,yy+3),(xx+off+18,yy+5)],fill=(20,38,5),width=1)


# Oxidized copper / glowing orange metal rim, independently painted.
n=gaussian_filter(rng.normal(0,1,(64,64)),.8)*14
band=np.exp(-((cy-10)/3)**2)*75+np.exp(-((cy-54)/3)**2)*98
light=np.exp(-((cy-32)/16)**2)*24
metal=rgb(115+band+light+n,34+band*.65+light*.3+n*.5,9+band*.20+n*.25)
d=ImageDraw.Draw(metal)
for xx in (8,29,51):
 d.rectangle((xx-4,29,xx+4,37),fill='#9f4b24');d.rectangle((xx-3,29,xx+3,34),fill='#e9a458')
Path('build').mkdir(exist_ok=True)
with open('src/day_textures.h','w') as f:
 f.write('/* Independent generated C 6/1/5 materials and tutorial captions. */\n');out('day_atlas_tex',atlas);out('day_keyhud_tex',keyhud);out('day_skull_stone_tex',skull_stone);out('day_cliff_tex',cliff);out('day_cliff_red_tex',capred);out('day_cliff_pulse_tex',cappulse);out('day_bird_body_tex',body);out('day_bird_head_tex',head);out('day_bird_nest_tex',nest);out('day_exit_metal_tex',metal)
 for i,p in enumerate(pages):out(f'day_dialog{i+1}_tex',p)
atlas.save('build/day-atlas.png')
