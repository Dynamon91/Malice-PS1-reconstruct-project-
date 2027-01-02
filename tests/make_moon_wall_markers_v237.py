from pathlib import Path
import re,sys
b,r,o,n=map(Path,sys.argv[1:]);name='moon_atlas_stone';f='src/moon_textures.h'
def parse(root):
 s=(root/f).read_text();i=s.index(name+'_palette');j=s.index('};',i);p=[int(x,16)for x in re.findall(r'0x[0-9a-f]{4}',s[i:j])];i=s.index(name+'_indices');j=s.index('};',i);idx=[int(x,16)for x in re.findall(r'0x[0-9a-f]{2}',s[i:j])];return p,idx
p,b0=parse(b);q,c0=parse(r);assert p==q and len(p)==71;ix=[i for i,(a,c) in enumerate(zip(b0,c0))if p[a]!=q[c]];assert all(i%128<64 for i in ix);print('marker texels',len(ix))
for m in [o,n]:
 p0,a0=parse(m);s=(m/f).read_text();i=s.index(name+'_palette');j=s.index('};',i);s=s[:i]+s[i:j].replace('[71]','[72]')+'0x7c1f,\n'+s[j:];i=s.index(name+'_indices');j=s.index('};',i);a=s.index('{',i)+1
 for k in ix:a0[k]=71
 (m/f).write_text(s[:a]+'\n'+'\n'.join(','.join('0x%02x'%v for v in a0[k:k+32])+','for k in range(0,len(a0),32))+'\n'+s[j:])
