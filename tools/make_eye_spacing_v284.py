#!/usr/bin/env python3
"""Independent one-texel shift of the existing eye artwork toward the
nose, with all three lid states shifted consistently; no geometry edit."""
from pathlib import Path
import numpy as np,re,sys
r=Path(sys.argv[1])/'src';step=int(sys.argv[2]) if len(sys.argv)>2 else 1
assert step in (1,2)
def rgb(v):return (v&31,v>>5&31,v>>10&31)
def pack(q):return int(q[0])|int(q[1])<<5|int(q[2])<<10
def skin(v):
 R,G,B=rgb(v);return R>=G+2 and R>18 and G>10 and B>5 and R-G<18
def hair(v):
 R,G,B=rgb(v);return R>G+10 and B<9
for f,name,offset in [('day_alice_textures.h','day_alice_face',0),('day_alice_textures.h','day_alice_blink',0),('day_alice_half_lid_texture.h','day_alice_half_lid',23)]:
 p=r/f;s=p.read_text();i=s.index(name);j=s.index('};',i);a=s.index('{',i)+1;w0=np.array([int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',s[a:j])],dtype=np.uint16).reshape(-1,64);w=w0.copy()
 for x0,x1,side in [(14,28,1),(36,50,-1)]:
  mask=np.zeros(w0.shape,bool)
  for y in range(max(22-offset,0),min(44-offset,len(w0))):
   for x in range(x0,x1+1):
    v=int(w0[y,x])
    R,G,B=rgb(v)
    # Preserve the surrounding warm soft eyelid shadow with the eye,
    # rather than leaving a second faint border at the old location.
    shadow=25<=y+offset<=42 and R<=23 and G<=19 and B<=14 and R>=G+2
    if (not skin(v) or shadow) and not hair(v):mask[y,x]=True
  # Restore only vacated original eyelash/iris pixels from neighboring
  # original skin samples, not flat-fill neighboring hair or nose.
  for y,x in zip(*np.where(mask)):
   l=x-1
   while l>=x0-3 and (mask[y,l] or not skin(int(w0[y,l]))):l-=1
   rr=x+1
   while rr<=x1+3 and (mask[y,rr] or not skin(int(w0[y,rr]))):rr+=1
   if l<x0-3 and rr>x1+3:raise RuntimeError(('no skin',name,y,x))
   if l<x0-3:w[y,x]=w0[y,rr]
   elif rr>x1+3:w[y,x]=w0[y,l]
   else:
    al=rgb(int(w0[y,l]));ar=rgb(int(w0[y,rr]));q=[round((al[k]*(rr-x)+ar[k]*(x-l))/(rr-l))for k in range(3)];w[y,x]=pack(q)
  # Shift artwork on its original discrete atlas. Do not cover fringe.
  for y,x in zip(*np.where(mask)):
   dst=x+side*step
   if not hair(int(w0[y,dst])):w[y,dst]=w0[y,x]
   else: w[y,x]=w0[y,x]
 d=np.where(w!=w0);assert len(d[0]) and min(d[0])+offset>=22 and max(d[0])+offset<=43
 print(name,len(d[0]),min(d[0])+offset,max(d[0])+offset)
 vals=w.ravel();p.write_text(s[:a]+'\n'+'\n'.join(','.join('0x%04x'%int(x) for x in vals[k:k+16])+',' for k in range(0,len(vals),16))+'\n'+s[j:])
