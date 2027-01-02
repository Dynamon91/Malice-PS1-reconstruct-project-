"""Diagnostic-only marker for geometry shared by the old flat and new Gouraud bone."""
from pathlib import Path
import re,sys
p=Path(sys.argv[1])/'src/day_scene.h';s=p.read_text();i=s.index('static void day_bone_render');j=s.index(' if(!(day_keymask&2))',i);t=s[i:j]
if 'bone_light[8][8]' in t:
 a=t.index(' static const unsigned bone_light[8][8]');t=t[:a]+re.sub(r'0x[0-9a-fA-F]+','0xff00ff',t[a:])
else:
 t=re.sub(r'0x[0-9a-fA-F]+','0xff00ff',t)
assert t!=s[i:j];p.write_text(s[:i]+t+s[j:])
