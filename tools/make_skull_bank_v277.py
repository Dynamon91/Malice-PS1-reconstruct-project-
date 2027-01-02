"""Independent C696–710 skull-bank color and moss field; no source pixels.
Existing walkable rectangle remains geometrically identical."""
from pathlib import Path
import numpy as np,sys
from PIL import Image
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
x,y=np.meshgrid(np.linspace(0,1,64),np.linspace(0,1,32))
rng=np.random.default_rng(277)
noise=(np.sin(x*25+y*11)+.5*np.sin(x*49-y*29)+.4*np.cos(x*75+y*52))*.05
smooth=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
grass=np.stack((13+noise*30,62+noise*110,33+noise*60),-1)
# Broad sandy cape to the right of the skull, smaller light left shoulder.
right=smooth((x-.59+noise*.26+.025*np.sin(y*17))/ .15)*smooth((1.0-y+noise*.15)/.41)
left=smooth((.18-x+noise*.15)/.17)*smooth((.84-y+noise*.2)/.26)*.88
sand=np.maximum(right,left)
# Keep small independent mottled moss patches in the warm pale ground.
moss=np.zeros_like(x)
for cx,cy,r in [(.75,.36,.081),(.81,.40,.038),(.86,.64,.053),(.70,.58,.065),(.09,.31,.073),(.10,.36,.043),(.07,.53,.052),(.92,.10,.045),(.77,.83,.051)]:
 d=np.sqrt(((x-cx)*1.25)**2+((y-cy)*.73)**2); moss=np.maximum(moss,smooth((r-d+noise*.24+.014*np.sin(y*47+x*39))/.034))
sand*=1-moss*.85
warm=np.stack((166+noise*100,177+noise*90,99+noise*60),-1)
rgb=grass*(1-sand[...,None])+warm*sand[...,None]
# Cyan water bounce fades towards the interior, strongest at front.
f=smooth((.32-y)/.32)*.76
cool=np.stack((37+noise*28,111+noise*46,122+noise*38),-1)
rgb=rgb*(1-f[...,None])+cool*f[...,None]
rgb+=rng.normal(0,3.8,(32,64,1))
words=np.clip(np.round(rgb/8),0,31).astype(np.uint16);words=(words[:,:,0]|words[:,:,1]<<5|words[:,:,2]<<10).ravel()
pal,idx=np.unique(words,return_inverse=True);assert len(pal)<=256 and np.all(pal)
fmt=lambda a,k:',\n'.join(','.join(f'0x{x:0{k}x}' for x in a[i:i+16]) for i in range(0,len(a),16))
p=root/'src/day_skull_bank_texture.h';p.write_text('/* Independently authored skull bank, C696-710; no source pixels. */\n'+f'static const uint16_t skull_bank_tex_palette[{len(pal)}] __attribute__((aligned(4)))={{\n'+fmt(pal,4)+'\n};\nstatic const uint8_t skull_bank_tex_indices[2048] __attribute__((aligned(4)))={\n'+fmt(idx,2)+'\n};\n')
print('palette',len(pal))
Path('/tmp').mkdir(exist_ok=True);Image.fromarray(np.uint8(np.clip(rgb,0,255))).resize((512,256),Image.Resampling.NEAREST).save('/tmp/v277-bank-texture.png')
