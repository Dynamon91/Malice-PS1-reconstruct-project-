"""Independent native olive root and moss RGB555 material; no source pixels."""
import math
from PIL import Image
from pack_texture import write_packed
words=[];im=Image.new('RGB',(64,64))
def clamp(x,a,b):return max(a,min(b,x))
# Deterministic periodic value noise, no photographed/captured texture.
import random
rng=random.Random(93142)
grids={k:[[rng.random() for _ in range(k)] for __ in range(k)] for k in (3,5,8,16)}
def noise(x,y,k):
 a=x*k/64;b=y*k/64;i=int(a);j=int(b);u=a-i;v=b-j
 u=u*u*(3-2*u);v=v*v*(3-2*v);g=grids[k]
 return (g[j%k][i%k]*(1-u)+g[j%k][(i+1)%k]*u)*(1-v)+(g[(j+1)%k][i%k]*(1-u)+g[(j+1)%k][(i+1)%k]*u)*v
for y in range(64):
 for x in range(64):
  # Broad irregular spots, subtle bark grain and continuous moss.
  f=.68*noise(x,y,5)+.22*noise(x+13,y+8,8)+.10*noise(x+31,y+4,16)
  grain=(noise(x+7,y,16)-.5)*.8
  illum=.18+.98*(.5+.5*math.tanh(5.5*(f-.48)))
  moss=clamp((noise(x+29,y+14,3)+.45*noise(x+8,y+5,8)-.55)/.65,0,1)
  r=(141-53*moss)*illum+5*grain
  g=(165+18*moss)*illum+6*grain
  b=(32-7*moss)*illum+3*grain
  rr,gg,bb=(int(clamp(z,8,255))>>3 for z in (r,g,b));w=rr|(gg<<5)|(bb<<10);assert 0<w<0x8000
  words.append(w);im.putpixel((x,y),(rr*8,gg*8,bb*8))
with open('src/escort_arch_texture.h','w') as f:
 f.write('/* Independent RGB555 olive root and moss material. */\n')
 write_packed(f,'escort_arch_rle',words)
im.save('build/escort-arch-texture.png')
