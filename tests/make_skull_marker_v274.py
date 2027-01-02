"""Diagnostic-only native isolation of old/new skull geometry and material."""
from pathlib import Path
import re,sys
root=Path(sys.argv[1]);p=root/'src/day_textures.h';s=p.read_text();m=re.search(r'(static const uint16_t day_skull_stone_tex_palette\[\d+\][^=]*=\{)(.*?)(\};)',s,re.S);assert m
p.write_text(s[:m.start(2)]+re.sub(r'0x[0-9a-fA-F]+','0x7c1f',m.group(2))+s[m.end(2):])
p=root/'src/day_scene.h';s=p.read_text();a=s.index('static void skull_cavity');b=s.index(' // Key remains visibly',a);t=s[a:b];t=t.replace('quad(a,b,aa,bb,0x243b42)','quad(a,b,aa,bb,0xff00ff)').replace('quad(a,b,aa,bb,rim)','quad(a,b,aa,bb,0xff00ff)').replace('tri(mid,aa,bb,0x020609)','tri(mid,aa,bb,0xff00ff)').replace('aa,bb,0x4d7883)','aa,bb,0xff00ff)')
assert 'quad(a,b,aa,bb,0xff00ff)' in t;p.write_text(s[:a]+t+s[b:])
