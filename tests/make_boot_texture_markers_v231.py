from pathlib import Path
import re,sys
for mode,p in zip(('neutral','marker'),map(Path,sys.argv[1:])):
 p=p/'src';v=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',(p/'day_alice_clothing_texture.h').read_text())];f=p/'day_alice_boot_texture.h';s=f.read_text();w=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',s)];base=[v[(y+32)*64+min(x+20,40)] for y in range(32) for x in range(32)]
 a=base if mode=='neutral' else [0x7c1f if x!=y else x for x,y in zip(w,base)];f.write_text(s[:s.index('{')+1]+'\n'+'\n'.join(','.join('0x%04x'%x for x in a[i:i+16])+',' for i in range(0,len(a),16))+'\n};\n')
