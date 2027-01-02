from pathlib import Path
import sys
p=Path(sys.argv[1]);sys.path.insert(0,str(p/'tools'))
from pack_texture import write_packed
with (p/'src/escort_left_stone_texture.h').open('w')as f:write_packed(f,'escort_left_stone_rle',[0x7c1f]*2048)
