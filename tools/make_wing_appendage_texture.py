"""Independently paint curved red-gold striations in the existing wing tile.
All other atlas words and tutorial pages are preserved. No source pixels."""
from pathlib import Path
import math,re
from PIL import Image
p=Path('src/wing_textures.h');s=p.read_text()
a=s.index('static const uint16_t wing_atlas_tex');b=s.index('};',a)+2
old=s[a:b];words=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',old)]
assert len(words)==128*128
im=Image.new('RGB',(64,64));px=im.load()
for y in range(64):
 for x in range(64):
  # Broad curving amber veins follow the long red form, with narrow glowing
  # edges and a shaded maroon underside. Asymmetry comes from the 3D joints.
  u=x/63;v=y/63
  shift=v+.11*math.sin(u*math.pi)+.065*u
  stripe=max(0,math.cos((shift-.5)*math.pi*12+.65*math.sin(u*math.pi*2)))**2
  long=math.exp(-((u-.56)/.42)**2)*math.exp(-((v-.45)/.31)**2)
  gold=long*(.38+.62*stripe)
  edge=max(0,1-abs(v-.94)/.075)
  shadow=.68+.32*math.sin(math.pi*v)
  grain=.075*math.sin(x*.77+y*.32)+.045*math.cos(x*1.76+y*.64)
  rr=(96+92*gold+84*edge)*shadow*(1+grain)
  gg=(12+112*gold+44*edge)*shadow*(1+grain)
  bb=(9+21*gold+9*edge)*shadow*(1+grain)
  col=tuple(max(0,min(255,int(c))) for c in (rr,gg,bb));px[x,y]=col
  w=(col[0]>>3)|((col[1]>>3)<<5)|((col[2]>>3)<<10)
  words[(y+64)*128+x]=w or 0x8000
header=old[:old.index('{')+1]+'\n'
for i in range(0,len(words),16):header+=','.join(f'0x{x:04x}' for x in words[i:i+16])+',\n'
header+='};'
p.write_text(s[:a]+header+s[b:]);im.save('build/wing-appendage-texture.png')
