"""Generate original RGB555 narrow red strands; no source image input."""
from pathlib import Path
import math,random
N=64
rng=random.Random(175)
coarse=[[rng.randrange(-9,10) for _ in range(9)] for x in range(17)]
def value(x,y):
 # Smooth diagonal strands and independent small-scale mottling.
 xx=x+2*math.sin(y*.19)+1.2*math.sin(y*.43+x*.12)
 strand=(math.sin(xx*.76)+.5*math.sin(xx*1.83+y*.11))*7
 u=x/4;v=y/8;i=int(u);j=int(v);f=u-i;g=v-j
 lo=coarse[i][j]*(1-g)+coarse[i][j+1]*g
 hi=coarse[i+1][j]*(1-g)+coarse[i+1][j+1]*g
 mott=lo*(1-f)+hi*f
 grain=((x*29+y*17+x*y*7)%13)-6
 if y<16:
  r=120+strand*2+mott*1.4+grain*2
  g=max(0,(r-110)*.36);b=max(0,(r-115)*.22)
 else:
  r=46+strand*1.25+mott*1.50+grain
  if (x+y//4)%17 in (1,2):r+=14
  g=max(0,(r-48)*.18);b=max(0,(r-55)*.12)
 r=max(8,min(154,int(r)));g=max(0,min(31,int(g)));b=max(0,min(20,int(b)))
 return (r>>3)|((g>>3)<<5)|((b>>3)<<10)
values=[value(x,y) for y in range(N) for x in range(N)]
assert all(values)
palette=sorted(set(values));assert len(palette)<=256
indices=[palette.index(x) for x in values]
def emit(name,typ,a,fmt,n):
 return f"static const {typ} {name}[{len(a)}] __attribute__((aligned(4)))={{\n"+''.join(','.join(fmt(x) for x in a[i:i+n])+',\n' for i in range(0,len(a),n))+'};\n'
p=Path(__file__).resolve().parents[1]/'src/wing_head_texture.h'
p.write_text('/* Independently authored local red hair, lossless indexed RGB555. */\n'+emit('wing_head_hair_palette','uint16_t',palette,lambda i:f'0x{i:04x}',16)+emit('wing_head_hair_indices','uint8_t',indices,lambda i:f'0x{i:02x}',24))
print(len(palette),'opaque colours;',len(indices),'pixels')
