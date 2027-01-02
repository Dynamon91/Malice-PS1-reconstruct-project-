"""Diagnostic-only native indexed nest colour override; geometry unchanged."""
from pathlib import Path
import re,sys
p=Path(sys.argv[1])/'src/day_textures.h';s=p.read_text();m=re.search(r'(static const uint16_t day_bird_nest_tex_palette\[\d+\][^=]*=\{)(.*?)(\};)',s,re.S);assert m
a=re.sub(r'0x[0-9a-fA-F]+','0x7c1f',m.group(2));assert a.count('0x7c1f')>0;p.write_text(s[:m.start(2)]+a+s[m.end(2):])
