"""Independent source-guided broad swept orange/red fringe material, preserving existing face contour."""
from pathlib import Path
import math,re
p=Path('src/day_alice_textures.h')
def get(s,name):
 i=s.index(name);j=s.index('};',i);a=s.index('{',i)+1;w=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',s[a:j])];return a,j,w
def put(s,a,j,w):
 return s[:a]+'\n'+'\n'.join(','.join('0x%04x'%v for v in w[k:k+16])+',' for k in range(0,len(w),16))+'\n'+s[j:]
s=p.read_text();_,_,openface=get(s,'day_alice_face')
_,_,blink=get(s,'day_alice_blink')
new={}
for i,v in enumerate(openface):
 x,y=i%64,i//64;rr=v&31;gg=(v>>5)&31;bb=(v>>10)&31
 # Only visibly saturated orange-red hair; no skin, eyes or forehead band.
 if not (8<=y<=21 and rr>=18 and gg*10<rr*7 and bb<=10):continue
 t=(y-8)/13
 # A wide central swept lock, thin highlight following its tangent, shaded
 # lateral roots and secondary warm accents. Broad volumes, not pinstripes.
 center=34-4*t;dist=(x-center)
 main=max(0,1-abs(dist)/16)
 central=1 if abs(dist)<9-2*t else 0
 hl=math.exp(-((x-(center-3))/2.7)**2)
 side=math.exp(-((x-(12+3*t))/5)**2)
 shade=0.93+0.07*(1-t*t)
 r=24+5*main+2*central+hl+side
 g=5+9*main+3*central+7*hl+4*side
 b=1+1.5*main+1.7*hl+0.6*side
 q=((x*29+y*17)%5-2)*.24
 # Two tapered irregular folds bound the broad swept central lock.
 # Shaded roots merge into the neighboring orange-red volume, not stripes.
 fold1=math.exp(-((x-(44-5*t))/1.8)**2)*(0.65+0.35*t)
 fold2=math.exp(-((x-(19+3*t))/2.2)**2)*(0.7-0.25*t)
 r-=3.8*fold1+2.6*fold2;g-=5.5*fold1+4*fold2;b-=0.5*fold1
 target=(r*shade+q,g*shade+q,b+q)
 # Preserve some original lower hair contour highlights at the seam.
 blend=0.85 if y<20 else 0.55 if y==20 else 0.30
 target=tuple(max(1,min(31,round(z*blend+o*(1-blend)))) for z,o in zip(target,(rr,gg,bb)))
 new[i]=target[0]|(target[1]<<5)|(target[2]<<10)
for name in ['day_alice_face','day_alice_blink']:
 a,j,w=get(s,name)
 for i,z in new.items():
  if w[i]==openface[i]:w[i]=z
 s=put(s,a,j,w)
p.write_text(s)
print('candidate fringe words',len(new))
