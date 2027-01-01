"""Generate an original periodic low-res woodland soil/moss study.
No source image data. Preserve existing authored green floor edge pixels."""
from pathlib import Path
import math,re,random
N=128;H=64
root=Path(__file__).resolve().parents[1]
src=(root/'src/wing_textures.h').read_text()
def vals(name):
 s=src.split(name+'[')[1].split('};',1)[0].split('{',1)[1]
 return [int(i,16) for i in re.findall(r'0x[0-9a-fA-F]+',s)]
pal=vals('wing_atlas_upper_palette');idx=vals('wing_atlas_upper_indices')
assert len(idx)==8192
ground=[[pal[idx[y*128+x%64]] for x in range(N)] for y in range(H)]
rng=random.Random(178)
def field(nx,ny):
 a=[[rng.random() for _ in range(nx+1)] for y in range(ny)]
 a.append(a[0][:]);return a
large=field(8,4);small=field(16,16);fleck=field(32,32)
def smooth(t):return t*t*(3-2*t)
def f(a,x,y):
 nx=len(a[0])-1;ny=len(a)-1;u=x*nx/(N-1);v=(y%63)*ny/63
 i=min(nx-1,int(u));j=min(ny-1,int(v));u=smooth(u-i);v=smooth(v-j)
 return (a[j][i]*(1-u)+a[j][i+1]*u)*(1-v)+(a[j+1][i]*(1-u)+a[j+1][i+1]*u)*v
def rgb(v):return (v&31,(v>>5)&31,(v>>10)&31)
def pack(r,g,b):return max(1,min(31,int(r))|(min(31,max(0,int(g)))<<5)|(min(31,max(0,int(b)))<<10))
# Independently placed interrupted root/leaf streaks, concentrated
# on the uneven banks of the dirt strip, with periodic y wrapping.
scratches=[]
for i in range(48):
 x=rng.uniform(14,112);y=rng.uniform(0,63)
 dx=rng.uniform(6,23)*(1 if x<64 else -1);dy=rng.uniform(-7,7)
 scratches.append((x,y,dx,dy,rng.uniform(.75,2.1),rng.uniform(.4,1.0)))
def scratch(x,y):
 amount=0
 for xx,yy,dx,dy,width,gain in scratches:
  v=(y-yy+31.5)%63-31.5
  u=x-xx;t=max(0,min(1,(u*dx+v*dy)/(dx*dx+dy*dy)))
  dist=math.hypot(u-t*dx,v-t*dy)
  amount=max(amount,max(0,1-dist/width)*gain*(.5+.5*math.sin(math.pi*t)))
 return amount
# Dark irregular earth, narrow rut shadows and ochre root streaks.
def material(x,y):
 phase=2*math.pi*y/63
 center=63+5*math.sin(phase)+3*math.sin(phase*2+.6)
 u=(x-center)/64
 edge=1-smooth(max(0,min(1,(abs(u)-.62)/.36)))
 n=f(large,x,y);m=f(small,x,y);k=f(fleck,x,y)
 wav=math.sin(x*.44+3.0*math.sin(phase)+m*3)
 wav2=math.sin(x*.82-2.0*math.cos(phase*2)+n*4)
 rut=max(0,1-abs(abs(u)-.24-0.05*math.sin(phase*2))*7)
 root=scratch(x,y)
 ochre=max(0,(k-.62)/.38)*max(0,wav)*n
 r=3+6*n+3*m+2*k+3*max(0,wav)*max(.12,n)+1.4*max(0,wav2)*m-4*rut+15*root+6*ochre
 g=.6+2.6*n+1.6*m+1.1*max(0,wav)-1.2*rut+10*root+5*ochre
 b=.15+1.1*m+.5*k+2*root
 if k>.87 and abs(u)<.77:r+=2;g+=.8
 return (max(1,r),max(0,g),max(0,b)),edge
def make(entry):
 out=[]
 for y in range(H):
  ramp=smooth(y/63) if entry else 1
  for x in range(N):
   soil,e=material(x,y);w=e*ramp;base=rgb(ground[y][x])
   if x<4 or x>=N-4 or w==0:out.append(ground[y][x]);continue
   out.append(pack(*(base[i]*(1-w)+soil[i]*w+.5 for i in range(3))))
 return out
# Retain exact original green words where transition is zero. Quantize
# generated mixed colours only when necessary to stay below RGB555 index cap.
def encode(pixels):
 base=set(v for r in ground for v in r)
 colors=sorted(set(pixels)|base)
 if len(colors)>256:
  # Select most frequent generated colours alongside every original edge
  # colour, then approximate rare words in five-bit channels.
  from collections import Counter
  counts=Counter(pixels)
  ranked=[v for v,_ in sorted(counts.items(),key=lambda z:(-z[1],z[0])) if v not in base]
  colors=sorted(base|set(ranked[:256-len(base)]))
  def near(v):
   p=rgb(v);return min(colors,key=lambda w:sum((i-j)**2 for i,j in zip(p,rgb(w))))
  remap={v:v if v in colors else near(v) for v in set(pixels)}
  pixels=[remap[v] for v in pixels]
 assert len(colors)<=256 and all(v!=0 for v in pixels)
 return colors,[colors.index(v) for v in pixels]
def emit(name,typ,a,fmt,n):
 return f"static const {typ} {name}[{len(a)}] __attribute__((aligned(4)))={{\n"+''.join(','.join(fmt(x) for x in a[i:i+n])+',\n' for i in range(0,len(a),n))+'};\n'
text='/* Independent woodland trail and soft entry/exit transition in RGB555. */\n'
for name,entry in [('wing_trail',False),('wing_trail_entry',True)]:
 c,i=encode(make(entry))
 text+=emit(name+'_palette','uint16_t',c,lambda v:f'0x{v:04x}',16)+emit(name+'_indices','uint8_t',i,lambda v:f'0x{v:02x}',24)
 print(name,len(c),'palette colours',len(i),'opaque pixels')
(root/'src/wing_trail_texture.h').write_text(text)
