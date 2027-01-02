"""Diagnostic-only marker texture for the new slope primitives."""
from pathlib import Path
import re,sys
p=Path(sys.argv[1])/'src/day_scene.h';s=p.read_text()
a=s.index('static void day_skull_bank_slope_edge');b=s.index('static __attribute__((noinline)) void day_skull_bank_slopes',a);t=s[a:b]
def mark(m):
 a=m.group(1).split(',');assert len(a)==12,(m.group(0),a)
 return 'day_lit_tri('+','.join(a[:3]+['96','136']*3+['0x808080']*3)+');'
t,n=re.subn(r'day_lit_tri\(([^;]+)\);',mark,t);assert n==7
s=s[:a]+t+s[b:]
q='dialog_upload_indexed(&sb,(IndexedTexture)INDEXED_TEXTURE(skull_bank_tex));';assert q in s;s=s.replace(q,q+'static const uint32_t marker=0x7c1f7c1f;RECT mk={864,136,2,1};LoadImage(&mk,&marker);DrawSync(0);')
p.write_text(s)
