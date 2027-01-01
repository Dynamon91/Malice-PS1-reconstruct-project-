"""Generate independent looping cyan flow tile; no source pixels."""
from pathlib import Path
import math
m=[]
for y0 in range(32):
 y=y0%16
 for x in range(64):
  # Layered horizontal cellular ripples, gently bent by x.
  w=math.sin(2*math.pi*(y/16+0.12*math.sin(2*math.pi*x/32)))
  q=math.sin(2*math.pi*(y/8+0.17*math.sin(2*math.pi*x/17)))
  rib=math.cos(2*math.pi*(x/10+y/80))
  shade=0.50+0.29*w+0.13*q+0.08*rib
  white=max(0,shade-.72)*2.1
  r=round(1+white*18);g=round(14+shade*17);b=round(20+shade*11)
  m.append(min(31,r)|(min(31,g)<<5)|(min(31,b)<<10))
assert m[:1024]==m[1024:]
h='/* Independent 64x32 repeating RGB555 flowing water tile. */\nstatic const uint16_t day_waterfall_tex[2048] __attribute__((aligned(4)))={\n'
for i in range(0,len(m),16):h+=' '+','.join('0x%04x'%v for v in m[i:i+16])+',\n'
h+='};\n'
foam=[]
for y in range(32):
 for x in range(64):
  dx=(x-31.5)/31.5;dy=(y-15.5)/15.5
  wobble=0.07*math.sin(13*dx+5*dy)*math.cos(10*dy)
  f=max(0,1.0-dx*dx-dy*dy+wobble)
  v=max(0,min(31,round(34*f*f)))
  foam.append((v|(min(31,v+2)<<5)|(min(31,v+4)<<10)|0x8000) if v else 0)
h+='/* Soft additive foam; zero texels outside silhouette. */\nstatic const uint16_t day_waterfall_foam_tex[2048] __attribute__((aligned(4)))={\n'
for i in range(0,len(foam),16):h+=' '+','.join('0x%04x'%v for v in foam[i:i+16])+',\n'
h+='};\n';Path('src/day_waterfall_texture.h').write_text(h)
