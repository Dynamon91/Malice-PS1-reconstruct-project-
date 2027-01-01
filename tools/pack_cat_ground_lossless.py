"""Losslessly index the two original 16-bit native cat atlas arrays.

Usage: python tools/pack_cat_ground_lossless.py prior/src/cat_textures.h src/cat_textures.h
The prior uncompressed header remains in the previous Git revision.
"""
from pathlib import Path
import argparse,io,re
from pack_indexed import write_indexed
p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('destination',type=Path);a=p.parse_args()
text=a.source.read_text()
for name,count in (('cat_ground_tex',65536),('cat_ground2_tex',32768)):
 m=re.search(r'static const uint16_t '+name+r'\['+str(count)+r'\][^{]*\{(.*?)\};',text,re.S)
 assert m,name
 words=[int(v,16)for v in re.findall(r'0x[0-9a-fA-F]{4}',m.group(1))]
 assert len(words)==count
 buf=io.StringIO();write_indexed(buf,name,words)
 text=text[:m.start()]+buf.getvalue().rstrip('\n')+text[m.end():]
a.destination.write_text(text)
