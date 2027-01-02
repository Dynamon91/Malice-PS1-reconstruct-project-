#!/usr/bin/env python3
"""Independent PS1 iris artwork study: two distinct specular glints.
Source stills show a strong upper glint and a smaller separate reflection
below it; no source pixels are sampled/copied. Keep eye geometry and lid
timing, bounded local RGB555 palette edits only."""
from pathlib import Path
import numpy as np,re,sys
r=Path(sys.argv[1])/'src'
strength=int(sys.argv[2]) if len(sys.argv)>2 else 1
def rgb(v):return (v&31,v>>5&31,v>>10&31)
def pack(q):return int(q[0])|int(q[1])<<5|int(q[2])<<10
for f,name,offset in [('day_alice_textures.h','day_alice_face',0),('day_alice_half_lid_texture.h','day_alice_half_lid',23)]:
 p=r/f;s=p.read_text();i=s.index(name);j=s.index('};',i);a=s.index('{',i)+1;w0=np.array([int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',s[a:j])],dtype=np.uint16).reshape(-1,64);w=w0.copy()
 for right in (False,True):
  def xy(x,y):return (y-offset,64-x if right else x)
  # Rebalance the lower iris gradient. Dark green immediately beside
  # the pupil is visible in the source; retain the dark upper lash.
  for y in range(31,43):
   for x in range(18,25):
    yy,xx=xy(x,y);R,G,B=rgb(int(w0[yy,xx]))
    # Only existing green iris samples, not skin/sclera/black lash.
    if G>=R+3 and G>=B+3 and 6<=G<=24:
     rr=min(31,R+1);gg=min(31,G+2);bb=min(31,B+min(4,strength+1))
     w[yy,xx]=pack((rr,gg,bb))
  # A separate, much smaller white-green secondary catchlight within
  # the lower pupil, not merged into the upper specular disk.
  # Partially closed frame uses the same relative iris coordinates.
  for x,y,q in [(21,34,(8,13,10)),(22,34,(13,21,17)),(21,35,(16,24,20)),(22,35,(27,31,27)),(23,35,(12,20,16)),(22,36,(17,25,20))]:
   yy,xx=xy(x,y)
   if strength==2 and (x,y)==(21,35):q=(24,29,25)
   # Do not place the glint into an eyelid/skin or existing pale edge.
   R,G,B=rgb(int(w0[yy,xx]))
   if max(R,G,B)<=17 and R<=G+2 and B<=G+2:w[yy,xx]=pack(q)
  # Lower corners: soften the square eyelashes into the adjacent skin
  # rather than making the entire iris/narrow pupil brighter.
  for x,y in [(18,43),(23,43),(24,43),(17,42),(25,41)]:
   yy,xx=xy(x,y);R,G,B=rgb(int(w0[yy,xx]))
   if max(R,G,B)<=16 and R>=G and G>=B:
    # dark brown half-tone gives the lower lash a gentler tapered edge
    w[yy,xx]=pack((min(31,R+5),min(31,G+3),min(31,B+2)))
 d=np.where(w!=w0);assert len(d[0]) and min(d[0])+offset>=31 and max(d[0])+offset<=43
 assert all(17<=x<=25 or 39<=x<=47 for x in d[1])
 print(name,len(d[0]),min(d[0])+offset,max(d[0])+offset)
 vals=w.ravel();p.write_text(s[:a]+'\n'+'\n'.join(','.join('0x%04x'%int(x) for x in vals[k:k+16])+',' for k in range(0,len(vals),16))+'\n'+s[j:])
