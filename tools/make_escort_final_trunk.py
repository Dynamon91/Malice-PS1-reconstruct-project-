"""Independent native green-lit bark and dark grooves, RGB555."""
import math,random
from PIL import Image
from pack_texture import write_packed
words=[];im=Image.new('RGB',(64,64))
rng=random.Random(941459)
grids={k:[[rng.random() for _ in range(k)] for __ in range(k)] for k in (3,6,12)}
def noise(x,y,k):
 a=x*k/64;b=y*k/64;i=int(a);j=int(b);u=a-i;v=b-j
 u=u*u*(3-2*u);v=v*v*(3-2*v);g=grids[k]
 return (g[j%k][i%k]*(1-u)+g[j%k][(i+1)%k]*u)*(1-v)+(g[(j+1)%k][i%k]*(1-u)+g[(j+1)%k][(i+1)%k]*u)*v
def clamp(x,a,b):return max(a,min(b,x))
for y in range(64):
 for x in range(64):
  # Warped broke-up ridged bark, coarse and small moss patches.
  # Avoid straight monochromatic bands on the large native cylinders.
  u=x*2*math.pi/64;v=y*2*math.pi/64
  warped=9*u+3.1*math.sin(v)+1.2*math.sin(2*v+u)+2.4*(noise(x,y,3)-.5)
  grooves=.5+.5*math.sin(warped)
  crease=grooves**8*(.15+.80*noise(x+19,y,6))
  field=.47*noise(x,y,3)+.33*noise(x+13,y,6)+.20*noise(x+5,y+21,12)
  lit=.18+1.00*(.5+.5*math.tanh(7.5*(field-.5)))
  moss=clamp((noise(x+17,y+9,3)+.55*noise(x+5,y+11,6)-.48)/.75,0,1)
  fleck=(noise(x+5,y+37,12)-.5)*15
  ridge=.65+.35*(.5+.5*math.sin(4*u+1.2*math.sin(2*v)))
  r=(20+92*moss)*lit*ridge*(1-.83*crease)+fleck
  g=(68+145*moss)*lit*ridge*(1-.78*crease)+fleck
  b=(48+40*moss)*lit*ridge*(1-.82*crease)+.6*fleck
  rr,gg,bb=(int(clamp(z,8,255))>>3 for z in (r,g,b));w=rr|(gg<<5)|(bb<<10);assert 0<w<0x8000
  words.append(w);im.putpixel((x,y),(rr*8,gg*8,bb*8))
with open('src/escort_final_trunk_texture.h','w') as f:
 f.write('/* Independent RGB555 final-clearing green-lit bark, no captured pixels. */\n')
 write_packed(f,'escort_final_trunk_rle',words)
im.save('build/escort-final-trunk-texture.png')
