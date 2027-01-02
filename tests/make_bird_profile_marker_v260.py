"""Diagnostic-only marker for head, neck, and beak geometry."""
from pathlib import Path
import re,sys
p=Path(sys.argv[1])/'src/day_textures.h';s=p.read_text();m=re.search(r'(static const uint16_t day_bird_head_tex\[4096\][^=]*=\{)(.*?)(\};)',s,re.S);assert m
a=re.sub(r'0x[0-9a-fA-F]+','0x7c1f',m.group(2));assert a.count('0x7c1f')==4096;p.write_text(s[:m.start(2)]+a+s[m.end(2):])
p=Path(sys.argv[1])/'src/day_birds.h';s=p.read_text();i=s.index(' bird_leg(na,nb');j=s.index(' for(int i=0;i<3;i++){int dz=10',i);s=s[:i]+re.sub(r'0x[0-9a-fA-F]{6}','0xff00ff',s[i:j])+s[j:]
i=s.index(' tpage=day_bird_head_page;');j=s.index(' #undef BH',i);s=s[:i]+re.sub(r'0x[0-9a-fA-F]{6}','0xff00ff',s[i:j])+s[j:];p.write_text(s)
