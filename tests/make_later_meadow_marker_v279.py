"""Diagnostic-only marker in the new independent meadow CLUT."""
from pathlib import Path
import re,sys
p=Path(sys.argv[1])/'src/day_later_meadow_texture.h';s=p.read_text();m=re.search(r'(static const uint16_t later_meadow_clut\[256\][^=]*=\{)(.*?)(\};)',s,re.S);assert m;p.write_text(s[:m.start(2)]+re.sub(r'0x[0-9a-fA-F]+','0x7c1f',m.group(2))+s[m.end(2):])
