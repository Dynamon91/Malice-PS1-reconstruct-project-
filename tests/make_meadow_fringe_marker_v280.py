from pathlib import Path
import re,sys
p=Path(sys.argv[1])/'src/day_scene.h';s=p.read_text();i=s.index('static __attribute__((noinline)) void day_meadow_fringe_draw');j=s.index('static void day_late_leaf_clump',i);t=s[i:j];t=re.sub(r'0x[0-9a-fA-F]+','0xff00ff',t);p.write_text(s[:i]+t+s[j:])
