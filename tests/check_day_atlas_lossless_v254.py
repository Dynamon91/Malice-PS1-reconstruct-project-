from pathlib import Path
import re,sys,hashlib
b,c=map(Path,sys.argv[1:])
names=['day_atlas_tex','day_skull_stone_tex','day_cliff_tex','day_cliff_red_tex','day_cliff_pulse_tex','day_bird_body_tex','day_bird_nest_tex','day_exit_metal_tex']
def arr(s,name):
 m=re.search(r'static const uint(?:8|16)_t '+name+r'\[(\d+)\][^=;]*=\s*\{([^}]+)\};',s,re.S);assert m,name
 v=[int(x,16)for x in re.findall(r'0x[0-9a-fA-F]+',m[2])];assert len(v)==int(m[1]);return v
a=(b/'src/day_textures.h').read_text();z=(c/'src/day_textures.h').read_text()
total=packed=0
for n in names:
 x=arr(a,n);p=arr(z,n+'_palette');i=arr(z,n+'_indices');assert len(p)<=256 and max(i)<len(p)
 y=[p[k]for k in i];assert x==y
 h=hashlib.sha256(b''.join(v.to_bytes(2,'little')for v in y)).hexdigest()
 total+=len(x)*2;packed+=len(i)+len(p)*2
 print('PASS',n,len(y),'exact RGB555 words',h)
assert total==106496 and packed==54412
print('PASS',total,'->',packed,'bytes,',total-packed,'saved without loss')
