from pathlib import Path
import re,sys
def get(path,name):
 s=path.read_text();i=s.index(name);j=s.index('};',i);a=s.index('{',i)+1;w=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',s[a:j])];return s,a,j,w
def put(path,name,idx):
 s,a,j,w=get(path,name)
 for i in idx:w[i]=0x7c1f
 path.write_text(s[:a]+'\n'+'\n'.join(','.join('0x%04x'%v for v in w[k:k+16])+',' for k in range(0,len(w),16))+'\n'+s[j:])
b,r,mo,mn=map(Path,sys.argv[1:5]);tex='src/day_alice_textures.h';half='src/day_alice_half_lid_texture.h'
for f,name,offset in [(tex,'day_alice_face',0),(tex,'day_alice_blink',0),(half,'day_alice_half_lid',23)]:
 a=get(b/f,name)[3];d=get(r/f,name)[3]
 idx={i for i,(x,y) in enumerate(zip(a,d)) if x!=y}
 print(name,len(idx),'rows',min(idx)//64+offset,max(idx)//64+offset)
 assert all(22<=i//64+offset<=44 for i in idx)
 for p in (mo,mn):put(p/f,name,idx)
