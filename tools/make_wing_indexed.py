"""Lossless native dictionary compression of the existing authored wing atlas."""
from pathlib import Path
import re,sys
from pack_indexed import write_indexed
args=[x for x in sys.argv[1:] if x!='--raw'];p=Path(args[0] if args else 'src/wing_textures.h')
s=p.read_text()
def extract(name):
 start=s.index(' '+name+'[');end=s.index('};',start)
 return [int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',s[start:end])]
if ' wing_atlas_tex[' in s:
 words=extract('wing_atlas_tex')
else:
 words=[]
 for name in ('wing_atlas_upper','wing_atlas_lower'):
  pal=extract(name+'_palette');idx=extract(name+'_indices')
  words.extend(pal[k] for k in idx)
assert len(words)==16384
if '--raw' in sys.argv:
 print('static const uint16_t wing_atlas_tex[16384] __attribute__((aligned(4)))={')
 for i in range(0,len(words),16):print(','.join(f'0x{x:04x}' for x in words[i:i+16])+',')
 print('};')
else:
 with p.open('w') as f:
  f.write('/* Exact existing RGB555 atlas, losslessly indexed in two 128x64 halves. */\n')
  for name,part in [('wing_atlas_upper',words[:8192]),('wing_atlas_lower',words[8192:])]:
   write_indexed(f,name,part)
