from pathlib import Path
import math,re,sys
import numpy as np
p=Path(sys.argv[2]);s=Path(sys.argv[1]).read_text();m=re.search(r'(static const uint16_t moon_platform_tex\[8192\][^{]*\{)(.*?)(\};)',s,re.S);u=[int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',m.group(2))];a=np.array(u).reshape(64,128)
# Authored repeating carved stone. Upper band spiral is elliptical in
# tile space, lower lip has three shallow stone relief channels.
q=np.linspace(0,math.pi*5,160)
spiral=[(32+(2+1.6*t)*math.cos(t),14+(1+0.68*t)*math.sin(t))for t in q]
def dist(x,y,pts):return min(math.hypot(x-a,y-b)for a,b in pts)
def pack(c):
 r,g,b=[max(0,min(31,round(v*31/255)))for v in c];return max(1,r|g<<5|b<<10)
for y in range(64):
 for x in range(64):
  noise=3*math.sin(x*.33+y*.37)+2*math.cos(x*.7-y*.51)+2*math.sin(x*.12+y*.71)
  if y<27:
   d=dist(x,y,spiral);ridge=max(0,1-abs(d-1.0)/1.8);shadow=max(0,1-abs(d-3.1)/1.4)
   edge=1.0 if y in (1,2,23,24) else 0
   c=(10+16*ridge-6*shadow+10*edge+noise*.5,25+35*ridge-14*shadow+15*edge+noise,26+37*ridge-14*shadow+17*edge+noise)
   if y==0 or y in (25,26):c=(7,15,14)
  else:
   xx=(x%21)-10;cy=y-44;d=math.hypot(xx/7,cy/15)
   ridge=max(0,1-abs(d-.72)*5);shadow=max(0,1-abs(d-1.04)*8);seam=3 if x%21 in (0,20) else 0
   c=(29+25*ridge-13*shadow-seam+noise,18+17*ridge-8*shadow-seam+noise*.5,9+10*ridge-6*shadow+noise*.25)
   if y>=60:c=(15+noise,10+noise*.5,5)
  a[y,x+64]=pack(c)
v=a.reshape(-1).tolist();body='\n'+''.join(' '+','.join(f'0x{x:04x}'for x in v[i:i+16])+',\n'for i in range(0,len(v),16))
p.write_text((s[:m.start()]+m.group(1)+body+m.group(3)+s[m.end():]).replace("Independent mossy platform and timber textures.","Independent mossy platform and carved stone textures."))
print('changed side words',sum(x!=y for x,y in zip(u,v)))
