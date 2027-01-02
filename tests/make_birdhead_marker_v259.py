"""Diagnostic-only native head material override; preserves geometry/UV."""
from pathlib import Path
import re,sys
p=Path(sys.argv[1])/'src/day_textures.h';s=p.read_text();m=re.search(r'(static const uint16_t day_bird_head_tex\[4096\][^=]*=\{)(.*?)(\};)',s,re.S);assert m
a=re.sub(r'0x[0-9a-fA-F]+','0x7c1f',m.group(2));assert a.count('0x7c1f')==4096;p.write_text(s[:m.start(2)]+a+s[m.end(2):])
p=Path(sys.argv[1])/'src/day_birds.h';s=p.read_text();i=s.index(' tpage=day_bird_head_page;');j=s.index(' tpage=old;',i);t=s[i:j];t=re.sub(r'0x[0-9a-fA-F]{6}','0xff00ff',t);p.write_text(s[:i]+t+s[j:])
