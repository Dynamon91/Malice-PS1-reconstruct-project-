from pathlib import Path
import re,sys,math
import numpy as np
r=Path(sys.argv[1])/'src';sx=float(sys.argv[2]);sy=float(sys.argv[3]);out=[]
def rgb(w):return (w&31,(w>>5)&31,(w>>10)&31)
def is_skin(w):
 R,G,B=rgb(w);return R>=G+2 and R>18 and G>10 and B>5 and R-G<18
# All eye material samples bounded to previously studied eye region.
for file,name,offset in [('day_alice_textures.h','day_alice_face',0),('day_alice_half_lid_texture.h','day_alice_half_lid',23)]:
 p=r/file;s=p.read_text();i=s.index(name);j=s.index('};',i);a=s.index('{',i)+1;w0=np.array([int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',s[a:j])],dtype=np.uint16).reshape(-1,64);w=w0.copy();h=w.shape[0]
 for x0,x1,cx in [(14,28,21),(36,50,43)]:
  # The independent old eyelash/iris silhouette, excluding adjacent skin/hair.
  mask=np.zeros(w0.shape,bool)
  for y in range(max(23-offset,0),min(43-offset,h)):
   for x in range(x0,x1+1):
    v=int(w0[y,x]);R,G,B=rgb(v)
    if not is_skin(v) and not (R>G+10 and B<9):mask[y,x]=True
  # Reconstruct only vacant eye-border texels by nearest surrounding skin.
  for y,x in zip(*np.where(mask)):
   l=x-1
   while l>=x0-1 and (mask[y,l] or (not is_skin(int(w0[y,l])) or rgb(int(w0[y,l]))[0]<25)):l-=1
   rr=x+1
   while rr<=x1+1 and (mask[y,rr] or (not is_skin(int(w0[y,rr])) or rgb(int(w0[y,rr]))[0]<25)):rr+=1
   if l<x0-1 and rr>x1+1:
    # Near the hair boundary fall back to the original validated skin sample.
    l=x-1
    while l>=x0-1 and (mask[y,l] or not is_skin(int(w0[y,l]))):l-=1
    rr=x+1
    while rr<=x1+1 and (mask[y,rr] or not is_skin(int(w0[y,rr]))):rr+=1
    if l<x0-1 and rr>x1+1:raise RuntimeError('no skin sample')
   if l<x0-1:w[y,x]=w0[y,rr]
   elif rr>x1+1:w[y,x]=w0[y,l]
   else:
    # Interpolate source-local skin gradient rather than a flat fill.
    a0=rgb(int(w0[y,l]));b0=rgb(int(w0[y,rr]));q=[round((a0[k]*(rr-x)+b0[k]*(x-l))/(rr-l))for k in range(3)];w[y,x]=q[0]|(q[1]<<5)|(q[2]<<10)
  cy=32.5-offset
  for y in range(max(22-offset,0),min(44-offset,h)):
   for x in range(x0,x1+1):
    ox=round(cx+(x-cx)/sx);oy=round(cy+(y-cy)/sy)
    if 0<=oy<h and 0<=ox<64 and mask[oy,ox] and (mask[y,x] or is_skin(int(w0[y,x]))):
     rv,gv,bv=rgb(int(w0[oy,ox]));
     # The source still shows pale scleral edge beside the emerald iris,
     # not a broad opaque gray ring. Keep dark outer/upper lashes intact.
     if 11<=min(rv,gv,bv) and max(rv,gv,bv)<=25 and max(rv,gv,bv)-min(rv,gv,bv)<=4 and (abs(ox-cx)>=4):
      rv=min(31,rv+4);gv=min(31,gv+4);bv=min(31,bv+4)
     elif gv>rv+3 and gv>bv+3 and gv>=13:
      gv=min(31,gv+2)
     w[y,x]=rv|(gv<<5)|(bv<<10)
 d=np.where(w!=w0);assert len(d[0]) and min(d[0])+offset>=22 and max(d[0])+offset<=43
 print(name,len(d[0]),min(d[0])+offset,max(d[0])+offset)
 vals=w.ravel();p.write_text(s[:a]+'\n'+'\n'.join(','.join('0x%04x'%int(x) for x in vals[k:k+16])+',' for k in range(0,len(vals),16))+'\n'+s[j:])
