from pathlib import Path
import sys,re,numpy as np
b,c,m,n=map(Path,sys.argv[1:]);f='src/moon_light_field.h'
def parse(root,name):
 s=(root/f).read_text();i=s.index(name+'[');j=s.index('};',i);a=s.index('{',i)+1;w=np.array([int(x,16)for x in re.findall(r'0x[0-9a-f]{6}',s[a:j])]);return s,a,j,w
for name in ['moon_local_light','moon_local_wall_light']:
 _,_,_,old=parse(b,name);_,_,_,new=parse(c,name);ix=np.flatnonzero(old!=new);print(name,len(ix))
 for root,val in [(m,0xff00ff),(n,0x020202)]:
  s,a,j,w=parse(root,name);w[ix]=val;(root/f).write_text(s[:a]+'\n'+'\n'.join(','.join('0x%06x'%v for v in w[k:k+11])+',' for k in range(0,len(w),11))+'\n'+s[j:])
