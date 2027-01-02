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
# C1504/1508/1518 and C1540/1544: broad unlit brown floor
# between warm pools and concentrated cyan/green wall light. The gold
# chamber pool is retained. The position mapping is the local reconstruction.
def smooth(t):
 t=max(0.,min(1.,t))
 return t*t*(3-2*t)
def side_weight(x,z):
 return smooth((z-1050)/125)*smooth((x+1590)/130)*smooth((-1000-x)/130)
def entrance_weight(x,z):
 return smooth((x+300)/130)*smooth((300-x)/130)*smooth((690-z)/220)
def middle_weight(x,z):
 return smooth((-x-90)/220)*smooth((x+1110)/230)*smooth((z-420)/140)*smooth((1050-z)/140)
def unpack(q):return [(q>>16)&255,(q>>8)&255,q&255]
def pack(v):
 q=[max(2,min(255,round(c)))for c in v]
 return (q[0]<<16)|(q[1]<<8)|q[2]
def blend(a,b,t):return [u*(1-t)+v*t for u,v in zip(a,b)]
# C1508/1518 show a recessed green corridor with a dark turn;
# C1544 shows a dim side passage between brighter relief pools.
# Limit the added shadow to the estimated local geometry, not the golden room.
def turn_shadow(x,z):
 return smooth((z-540)/160)*smooth((1080-z)/150)*smooth((x+520)/200)*smooth((380-x)/160)
def recess_shadow(x,z):
 return side_weight(x,z)*smooth((z-1120)/190)*smooth((2230-z)/260)
# C1540: light is focused around the green relief, not the surrounding walls.
# Retain a central pool and fade toward the side stones/approach.
def relief_edge_shadow(x,z):
 return smooth((z-2110)/220)*smooth((2510-z)/140)*smooth((abs(x+1280)-38)/112)*smooth((x+1590)/90)*smooth((-1000-x)/90)
def relief_approach_shadow(x,z):
 return side_weight(x,z)*smooth((z-2050)/150)*smooth((2370-z)/160)
def floor_revised(x,z):
 rgb=unpack(light(x,z))
 en=entrance_weight(x,z)
 # A mottled cool/warm shadow band across the near tiled approach,
 # without flattening the brighter wall pool.
 phase=.5+.5*math.sin(x*.019+z*.014)
 rgb=blend(rgb,[rgb[0]*.63,rgb[1]*.61,rgb[2]*.49],en*(.64+.36*phase))
 # Near-camera floor in C1504 is much dimmer than the gold pool ahead.
 # Preserve the far bright center, taper the extra shadow by world z.
 near=en*(1-smooth((z+40)/300))
 rgb=blend(rgb,[rgb[0]*.38,rgb[1]*.41,rgb[2]*.30],near)
 m=middle_weight(x,z)
 rgb=blend(rgb,[rgb[0]*.53,rgb[1]*.48,rgb[2]*.43],m)
 w=side_weight(x,z)
 pool=math.exp(-((z-2320)/180)**2)
 lum=.30*rgb[0]+.60*rgb[1]+.10*rgb[2]
 dark=[lum*.48,lum*.30,lum*.11]
 lit=[rgb[0]*.82,rgb[1]*.70,rgb[2]*.50]
 rgb=blend(rgb,blend(dark,lit,pool),w)
 u=turn_shadow(x,z);v=recess_shadow(x,z)
 rgb=blend(rgb,[rgb[0]*.63,rgb[1]*.57,rgb[2]*.59],u)
 rgb=blend(rgb,[rgb[0]*.72,rgb[1]*.70,rgb[2]*.73],v)
 e=relief_edge_shadow(x,z);a=relief_approach_shadow(x,z)
 rgb=blend(rgb,[rgb[0]*.62,rgb[1]*.62,rgb[2]*.60],max(e,a*.8))
 return pack(rgb)
def wall_revised(x,z):
 rgb=unpack(wall_light(x,z))
 w=side_weight(x,z)
 pool=math.exp(-((z-2400)/180)**2)
 dark=[rgb[0]*.51,rgb[1]*.52,rgb[2]*.67]
 lit=[rgb[0]+rgb[1]*.26,rgb[1]*.87,rgb[2]*.53]
 rgb=blend(rgb,blend(dark,lit,pool),w)
 u=turn_shadow(x,z);v=recess_shadow(x,z)
 # Retain a cooler brighter right-side reflection at the observed turn.
 rgb=blend(rgb,[rgb[0]*.65,rgb[1]*.65,rgb[2]*.74],u*(.35+.65*smooth((80-x)/240)))
 rgb=blend(rgb,[rgb[0]*.57,rgb[1]*.60,rgb[2]*.72],v)
 e=relief_edge_shadow(x,z)
 rgb=blend(rgb,[rgb[0]*.48,rgb[1]*.55,rgb[2]*.65],e)
 return pack(rgb)
with Path('src/moon_light_field.h').open('w') as f:
 f.write('/* Independent generated C 6/1/15 local warm/cool light field. */\n')
 f.write(f'#define MOON_LX0 ({X0})\n#define MOON_LZ0 ({Z0})\n#define MOON_LSTEP {STEP}\n#define MOON_LNX {NX}\n#define MOON_LNZ {NZ}\n')
 f.write('static const unsigned int moon_local_light[MOON_LNX*MOON_LNZ]={\n')
 for j in range(NZ):
  for i in range(0,NX,11):
   f.write(','.join('0x%06x'%floor_revised(X0+k*STEP,Z0+j*STEP) for k in range(i,min(i+11,NX)))+',\n')
 f.write('};\n')
 f.write('static const unsigned int moon_local_wall_light[MOON_LNX*MOON_LNZ]={\n')
 for j in range(NZ):
  for i in range(0,NX,11):
   f.write(','.join('0x%06x'%wall_revised(X0+k*STEP,Z0+j*STEP) for k in range(i,min(i+11,NX)))+',\n')
 f.write('};\n')
