"""Independent static local light field from observed C1504–1548/1584 colors.
No source pixels or original map used; positions are current recreated geometry."""
from pathlib import Path
import math
X0,Z0,STEP,NX,NZ=-1600,-480,80,44,41
pools=[
 (0,160,290,245,(248,205,58)),
 (-10,490,250,205,(222,174,42)),
 (-285,750,365,265,(65,171,87)),
 (-850,740,275,200,(37,76,49)),
 (-1280,740,420,365,(255,229,70)),
 (-1280,1240,250,280,(54,104,75)),
 (-1280,1670,225,230,(115,92,42)),
 (-1270,2270,380,300,(82,215,100)),
 (705,2240,290,260,(94,157,77)),
 (1150,2220,260,230,(70,111,65)),
 (1590,2250,265,280,(111,91,45)),
]
def light(x,z):
 rgb=[13,27,19]
 for cx,cz,rx,rz,col in pools:
  d=math.hypot((x-cx)/rx,(z-cz)/rz)
  d*=1+.09*math.sin(x*.021+z*.015)
  v=max(0,1-d)**.65
  for i,t in enumerate(col):rgb[i]=max(rgb[i],int([13,27,19][i]+(t-[13,27,19][i])*v))
 # Broad irregular recessed shadows along the rebuilt corridor.
 shade=1.
 for sx,sz,rx,rz,amount in [(-135,270,100,145,.48),(124,390,95,115,.45),(-1240,1320,125,180,.36),(-1180,2070,160,140,.35)]:
  q=((x-sx)/rx)**2+((z-sz)/rz)**2;shade*=1-amount*math.exp(-q*2)
 rgb=[max(8,int(c*shade)) for c in rgb]
 if x>1040:rgb=[max(8,c*3//5) for c in rgb]
 return (rgb[0]<<16)|(rgb[1]<<8)|rgb[2]
def wall_light(x,z):
 q=light(x,z);rgb=[(q>>16)&255,(q>>8)&255,q&255]
 # Warm wall reflection in entrance and lit room, independent of the
 # dark mossy floor. Dark corridor remains predominantly teal.
 v=max(0,1-math.hypot((x-30)/500,(z-250)/460))**.65
 w=max(0,1-math.hypot((x+1280)/450,(z-740)/360))**.65
 rgb=[min(255,int(c+d*v+e*w)) for c,d,e in zip(rgb,(55,25,4),(40,35,3))]
 shadow=max(0,1-math.hypot((x+1280)/520,(z-1430)/530))**.5
 rgb=[max(8,int(c*(1-k*shadow))) for c,k in zip(rgb,(.68,.22,.11))]
 return (rgb[0]<<16)|(rgb[1]<<8)|rgb[2]
with Path('src/moon_light_field.h').open('w') as f:
 f.write('/* Independent generated C 6/1/15 local warm/cool light field. */\n')
 f.write(f'#define MOON_LX0 ({X0})\n#define MOON_LZ0 ({Z0})\n#define MOON_LSTEP {STEP}\n#define MOON_LNX {NX}\n#define MOON_LNZ {NZ}\n')
 f.write('static const unsigned int moon_local_light[MOON_LNX*MOON_LNZ]={\n')
 for j in range(NZ):
  for i in range(0,NX,11):
   f.write(','.join('0x%06x'%light(X0+k*STEP,Z0+j*STEP) for k in range(i,min(i+11,NX)))+',\n')
 f.write('};\n')
 f.write('static const unsigned int moon_local_wall_light[MOON_LNX*MOON_LNZ]={\n')
 for j in range(NZ):
  for i in range(0,NX,11):
   f.write(','.join('0x%06x'%wall_light(X0+k*STEP,Z0+j*STEP) for k in range(i,min(i+11,NX)))+',\n')
 f.write('};\n')
