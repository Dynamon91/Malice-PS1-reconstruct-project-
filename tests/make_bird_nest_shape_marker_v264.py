"""Diagnostic-only nest material and interior override, same geometry."""
from pathlib import Path
import re,sys
p=Path(sys.argv[1])/'src/day_textures.h';s=p.read_text()
m=re.search(r'(static const uint16_t day_bird_nest_tex_palette\[\d+\][^=]*=\{)(.*?)(\};)',s,re.S);assert m
p.write_text(s[:m.start(2)]+re.sub(r'0x[0-9a-fA-F]+','0x7c1f',m.group(2))+s[m.end(2):])
p=Path(sys.argv[1])/'src/day_birds.h';s=p.read_text();i=s.index('static void bird_nest(');j=s.index('static void bird_leg(',i);assert '0x121d09' in s[i:j]
p.write_text(s[:i]+s[i:j].replace('0x121d09','0xff00ff')+s[j:])
