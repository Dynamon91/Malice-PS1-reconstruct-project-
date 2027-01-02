"""Lossless conversion only, 8-bit dictionaries preserving all RGB555 words."""
from pathlib import Path
import re,io
from pack_indexed import write_indexed
names=['day_atlas_tex','day_skull_stone_tex','day_cliff_tex','day_cliff_red_tex','day_cliff_pulse_tex','day_bird_body_tex','day_bird_nest_tex','day_exit_metal_tex']
p=Path('src/day_textures.h');s=p.read_text()
total=packed=0
for name in names:
 pattern=r'static const uint16_t '+name+r'\[(\d+)\][^=;]*=\s*\{([^}]+)\};'
 m=re.search(pattern,s,re.S);assert m,name
 words=[int(v,16)for v in re.findall(r'0x[0-9a-fA-F]+',m[2])];assert len(words)==int(m[1])
 out=io.StringIO();write_indexed(out,name,words);s=s[:m.start()]+out.getvalue()+s[m.end():]
 n=len(words);q=n+2*len(set(words));total+=2*n;packed+=q
 print(name,n,'words',len(set(words)),'unique',2*n-q,'bytes saved')
p.write_text(s)
print('data bytes',total,'->',packed,'saved',total-packed)
