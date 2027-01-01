from pathlib import Path
import re,sys
def get(path,name):
 s=path.read_text();i=s.index(name);j=s.index('};',i);a=s.index('{',i)+1;w=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',s[a:j])];return s,a,j,w
def put(path,name,idx):
 s,a,j,w=get(path,name)
 for i in idx:w[i]=0x7c1f
 path.write_text(s[:a]+'\n'+'\n'.join(','.join('0x%04x'%v for v in w[k:k+16])+',' for k in range(0,len(w),16))+'\n'+s[j:])
b,r,mo,mn=map(Path,sys.argv[1:5]);tex='src/day_alice_textures.h';half='src/day_alice_half_lid_texture.h'
op=get(b/tex,'day_alice_face')[3];cl=get(b/tex,'day_alice_blink')[3];pa=get(r/half,'day_alice_half_lid')[3]
n=op.copy();n[23*64:55*64]=pa
# Exactly the actual differing texel positions at a partial render versus baseline closed.
idx={i for i in range(8*64,4096) if n[i]!=cl[i] or op[i]!=cl[i]}
print('marker texels',len(idx),'rows',min(idx)//64,max(idx)//64)
assert min(idx)//64>=19 and max(idx)//64<=46
put(mo/tex,'day_alice_blink',idx)
put(mn/tex,'day_alice_face',idx)
put(mn/half,'day_alice_half_lid',{i-23*64 for i in idx if 23*64<=i<55*64})
