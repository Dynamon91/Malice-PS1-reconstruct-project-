from pathlib import Path
import re,sys
D=Path(sys.argv[1]);p=D/'src/day_terrace_patch_texture.h';s=p.read_text()
a=re.search(r'_palette\[\d+\].*?\{([^}]+)\}',s,re.S);b=re.search(r'_indices\[\d+\].*?\{([^}]+)\}',s,re.S)
pal=[int(x,16)for x in re.findall(r'0x[0-9a-fA-F]+',a[1])];idx=[int(x,16)for x in re.findall(r'0x[0-9a-fA-F]+',b[1])];words=[0 if pal[i]==0 else 0x7c1f for i in idx]
sys.path.insert(0,str(D/'tools'));from pack_indexed import write_indexed
with p.open('w')as f:write_indexed(f,'day_terrace_patches',words)
