"""Static source-guided late ochre shadow and warm lamp field."""
from pathlib import Path
def clamp(v,a,b):return max(a,min(b,v))
x=[-940,-690,-500,-300,-145,-125,0,125,145,300,500,680,940];z=[2560]
while z[-1]<5200:
 q=z[-1];n=min(q+110,5200)
 for k in (3220,3800,4850,4960,5000):
  if q<k<n:n=k
 z.append(n)
def tint(x,z):
 # Irregular merged root shadows and darker green patches, not square tiles.
 fields=[(-760,3490,104,2350),(680,3420,94,1900),(-660,4210,112,2100),(825,4630,108,2100),(-160,4700,91,1700),(0,3840,67,1800),(350,4080,55,1250),(-300,5050,98,1650),(310,5090,100,1650)]
 sh=max(clamp(w-((x-cx)*(x-cx)+(z-cz)*(z-cz))//k,0,w) for cx,cz,w,k in fields)
 r=125-sh;g=80-sh//4;b=128-sh//3
 # Lamp light fades smoothly; strongly yellow center.
 dx=x-370;dz=z-4360;light=clamp(185-(dx*dx+dz*dz)//565,0,185)
 r=clamp(r+light,0,255);g=clamp(g+light,0,255);b=clamp(b-light//2,0,255)
 return (r<<16)|(g<<8)|b
rows=[[tint(a,b) for a in x] for b in z]
Path('src/sand_late_light.h').write_text('/* Independent static shadow/light vertex field. */\nstatic const unsigned sand_late_tint[%d][13]={\n'%len(rows)+''.join('{'+','.join(f'0x{v:06x}' for v in row)+'},\n' for row in rows)+'};\n')
