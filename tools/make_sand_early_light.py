"""Static source-guided warm sand shadow field, independent approximation."""
from pathlib import Path
def clamp(v,a,b):return max(a,min(b,v))
x=[-900,-720,-480,-300,-125,0,125,300,480,720,900]
z=[-220]
while z[-1]<2560:
 q=z[-1];n=min(q+160,2560)
 for k in (400,1520):
  if q<k<n:n=k
 z.append(n)
def tint(x,z):
 # Dark flank gradually emerges onto ochre plateau.
 if z<=400:
  k=clamp(35+(z+220)*93//620,35,128)
  return (k<<16)|(k<<8)|k
 # Broad overlapping irregular shadow pools under observed trunks/rocks.
 fields=[(-630,810,112,2100),(520,1360,108,1600),(-60,1110,100,1250),(-450,2140,68,1550),(470,2410,73,1700),(-790,420,89,1000)]
 sh=max(clamp(w-((x-cx)*(x-cx)+(z-cz)*(z-cz))//k,0,w) for cx,cz,w,k in fields)
 r=128-sh;g=128-(sh*3//4)
 return (r<<16)|(g<<8)|128
rows=[[tint(a,b) for a in x] for b in z]
p=Path('src/sand_early_light.h')
p.write_text('/* Independent static vertex light field, no source-frame pixels. */\nstatic const unsigned sand_early_tint[%d][11]={\n'%len(rows)+''.join('{'+','.join(f'0x{v:06x}' for v in row)+'},\n' for row in rows)+'};\n')
