"""Diagnostic-only uniform colour override on creature body, head, legs, neck and beak."""
from pathlib import Path
import re,sys
p=Path(sys.argv[1])/'src/day_textures.h';s=p.read_text()
for name,word in [('day_bird_body_tex_palette','0x7c1f'),('day_bird_head_tex','0x7c1f')]:
 m=re.search(r'(static const uint16_t '+name+r'\[\d+\][^=]*=\{)(.*?)(\};)',s,re.S);assert m
 s=s[:m.start(2)]+re.sub(r'0x[0-9a-fA-F]+',word,m.group(2))+s[m.end(2):]
p.write_text(s)
p=Path(sys.argv[1])/'src/day_birds.h';s=p.read_text();i=s.index('static void bird_body(');j=s.index('static void day_bird_draw(',i);s=s[:i]+re.sub(r'0x[0-9a-fA-F]{6}','0xff00ff',s[i:j])+s[j:];p.write_text(s)
