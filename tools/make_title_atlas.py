"""Clean UI lettering from USER-SUPPLIED C video (no audio).
Only static title/menu lettering isolated; source backgrounds excluded.
RGB555 PS1 atlas with 1-bit semitransparency on logo glow.
"""
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
from pathlib import Path
from scipy.ndimage import gaussian_filter
r=Path('reference/video03')
def frame(t,folder='menu'):
 f=r/folder/(f'{t:03}.png' if folder=='menu' else f'{t:04}.png')
 return Image.open(f).convert('RGB').crop((171,0,1108,720)).resize((320,240),Image.Resampling.LANCZOS)
ts=[55,60,65,85,95,105,115,117,118,119,120]
arr=np.stack([np.asarray(frame(t),dtype=np.float32) for t in ts])
# stationary bright foreground across moving backgrounds; q0 suppresses
# changing 3D demo; q20 helps keep flashing core. Discard all other video pixels.
a=np.percentile(arr,0,axis=0)[30:144,34:290]
g=np.percentile(arr,20,axis=0)[30:144,34:290]
core=np.clip((.7*np.minimum(a[:,:,0],a[:,:,1])+.3*np.minimum(g[:,:,0],g[:,:,1])-16)/125,0,1)
core[core<.035]=0
glow=gaussian_filter(core,2.1)*1.25
logo=np.stack([core*215+glow*20,core*235+glow*100,core*250+glow*210],2)
logo=np.uint8(np.clip(logo,0,255))
logoim=Image.fromarray(logo,'RGB')
logoim.save('build/title-clean-logo.png')
atlas=Image.new('RGB',(256,256),'black');atlas.paste(logoim,(0,0))
entries=[]
# uniform selector dark-background frames: isolate antialiased glyph intensity.
def glyph(t,rect,folder='menu',bright=False):
 im=frame(t,folder).crop(rect)
 a=np.array(im,dtype=np.float32);bg=np.percentile(a.reshape(-1,3),20,axis=0)
 # foreground red/green channels discriminate dark blue or black background.
 v=np.maximum(a[:,:,0]-bg[0],a[:,:,1]-bg[1]);v=np.clip((v-3)/(max(50,np.percentile(v,99)))*1.12,0,1)
 v[v<.055]=0
 out=np.stack([v*205,v*233,v*255],2).astype(np.uint8)
 return Image.fromarray(out)
def place(name,im,x,y):
 atlas.paste(im,(x,y));entries.append((name,x,y,im.width,im.height))
place('header',glyph(168,(75,10,250,42)),0,116)
place('sub',glyph(125,(108,144,199,166)),0,149)
place('intro',glyph(148,(132,165,174,187)),93,149)
place('level',glyph(155,(132,165,176,187)),137,149)
place('area',glyph(165,(116,184,193,208)),0,172)
place('return',glyph(168,(135,208,186,229)),79,172)
# source digits for values that appear. Digit 3 selected, 1 selected, 5 selected,
# 6/2/7/9/13 from observed screens. For bright blue background isolate source
# foreground relative to uniform field via red channel.
digits={
 'd0':(165,(195,185,206,207),'menu'),
 'd1':(150,(203,144,215,166),'menu'),
 'd2':(505,(195,185,206,207),'codes'),
 'd3':(125,(202,144,215,166),'menu'),
 'd4':(1155,(195,185,207,207),'codes'),
 'd5':(163,(202,144,215,166),'menu'),
 'd6':(165,(202,144,215,166),'menu'),
 'd7':(800,(195,185,207,207),'codes'),
 'd8':(1158,(195,185,207,207),'codes'),
 'd9':(1160,(195,185,207,207),'codes')}
for i,(name,(t,b,folder)) in enumerate(digits.items()):place(name,glyph(t,b,folder),i*14,200)
# Static prompt isolated across only New Game-visible frames.
def title_text(frames,rect):
 q=np.stack([np.asarray(frame(t),dtype=np.float32) for t in frames])
 x0,y0,x1,y1=rect;q=q[:,y0:y1,x0:x1,:]
 v=np.percentile(np.minimum(q[:,:,:,0],q[:,:,:,1]),20,axis=0)
 v=np.clip((v-23)/130,0,1);v[v<.05]=0
 out=np.stack([v*205,v*233,v*255],2).astype(np.uint8)
 return Image.fromarray(out)
place('newgame',title_text([55,60,65,115,117,118,119,120],(196,162,276,184)),176,116)
place('demo',title_text([35,95],(122,22,196,44)),182,141)
def on_black(t,rect,boost=False):
 a=np.array(frame(t).crop(rect),dtype=np.float32)
 if boost:a=a*(240/max(50,np.percentile(a,99)))
 a[a<8]=0
 return Image.fromarray(np.uint8(np.clip(a,0,255)),'RGB')
place('continue',on_black(255,(95,77,211,104)),132,172)
place('yes',on_black(255,(41,128,79,153)),0,224)
place('no',on_black(255,(228,128,262,153),True),39,224)
# Independently generated blue water / vertically flowing sheet and rock
# texture. Use separate strips inside the atlas, each native 48x24.
Y,X=np.mgrid[:24,:48]
f=(np.sin(X*.46+np.sin(Y*.29)*1.4)+np.cos(Y*.53+np.sin(X*.29)*1.5)+np.sin((X+Y)*.31))/6+.5
rgb=np.stack([4+9*f,25+65*f,88+110*f],2)
water=Image.fromarray(np.uint8(np.clip(rgb,0,255)),'RGB')
place('water',water,208,208)
f=(np.sin(X*.67+Y*.018)+np.sin(X*.21+Y*.07)*.65+np.cos(Y*.3-X*.13)*.25)/3+.5
rgb=np.stack([5+12*f,48+93*f,140+114*f],2)
place('fall',Image.fromarray(np.uint8(np.clip(rgb,0,255)),'RGB'),208,232)
Y,X=np.mgrid[:32,:48];r=np.random.default_rng(59)
f=gaussian_filter(r.random((32,48)),1.0)*.7+np.sin(.22*X+.18*Y+.4*np.sin(Y*.6))*.15
rock=np.stack([13+35*f,22+47*f,29+54*f],2)
place('rock',Image.fromarray(np.uint8(np.clip(rock,0,255)),'RGB'),82,224)
atlas.save('build/title-menu-atlas.png')
pix=[]
for i,(rr,gg,bb) in enumerate(atlas.get_flattened_data()):
 v=(rr>>3)|((gg>>3)<<5)|((bb>>3)<<10)
 if i//256<114 and v:v|=0x8000
 pix.append(v)
with open('src/menu_textures.h','w') as f:
 f.write('/* Clean UI lettering derived only from user-supplied C video; independent water texture. */\nstatic const uint16_t menu_atlas_tex[65536] __attribute__((aligned(4)))={\n')
 for i in range(0,len(pix),16):f.write(','.join('0x%04x'%v for v in pix[i:i+16])+',\n')
 f.write('};\n')
 for n,x,y,w,h in entries:f.write(f'#define UI_{n.upper()} {x},{y},{w},{h}\n')
