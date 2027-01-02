"""Integrate source-guided tapered temple hair into the closed head shell; independently authored."""
from pathlib import Path
import math,re
p=Path('src/day_alice_textures.h');q=Path('src/day_alice_half_lid_texture.h')
def get(s,name):
 i=s.index(name);j=s.index('};',i);a=s.index('{',i)+1;w=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',s[a:j])];return a,j,w
def put(s,a,j,w):
 return s[:a]+'\n'+'\n'.join(','.join('0x%04x'%v for v in w[k:k+16])+',' for k in range(0,len(w),16))+'\n'+s[j:]
s=p.read_text();new={}
for y in range(16,49):
 t=(y-16)/32
 # Broad upper temple, then a tapered angular lock down toward cheek/jaw.
 # Outer arc joins existing hair at the back; no reach into either eye.
 if y<23:edge=11+(y-16)*.22
 elif y<31:edge=12.5-(y-23)*.10
 elif y<39:edge=11.7-(y-31)*.62
 else:edge=6.75-(y-39)*.66
 for x in range(64):
  dist=min(x,63-x)
  if dist>edge:continue
  # Warm red-orange edge and deeper back volume, independent lock shape.
  d=dist/max(1,edge);highlight=max(0,1-abs(d-.74)*3.2)
  r=19+6*d+4*highlight
  g=4+3.0*d+7.0*highlight
  b=1+1.6*highlight
  taper=1-.23*t
  jitter=((x*29+y*17)%5-2)*.22
  rr,gg,bb=(max(1,min(31,round(r*taper+jitter))),max(1,min(31,round(g*taper+jitter))),max(1,min(31,round(b+jitter))))
  new[y*64+x]=rr|(gg<<5)|(bb<<10)
for name in ['day_alice_face','day_alice_blink']:
 a,j,w=get(s,name)
 for i,z in new.items():w[i]=z
 s=put(s,a,j,w)
p.write_text(s)
s=q.read_text();a,j,w=get(s,'day_alice_half_lid')
for i,z in new.items():
 if 23*64<=i<55*64:w[i-23*64]=z
q.write_text(put(s,a,j,w))
print('side lock mask',len(new),'words; maximum reach 12 texels')
