"""Diagnostic-only common metal material marker, opaque magenta."""
from pathlib import Path
import re,sys
p=Path(sys.argv[1])/'src/day_alice_textures.h';s=p.read_text();m=re.search(r'(static const uint16_t day_bat_metal\[4096\][^=]*=\{)(.*?)(\};)',s,re.S);assert m
p.write_text(s[:m.start(2)]+re.sub(r'0x[0-9a-fA-F]+','0x7c1f',m.group(2))+s[m.end(2):])
