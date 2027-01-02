"""Diagnostic-only uniform colour override; no geometry changed."""
from pathlib import Path
import re,sys
p=Path(sys.argv[1])/'src/day_cliff.h';s=p.read_text()
i=s.index('static void day_cliff_marker_bowl' if 'day_cliff_marker_bowl' in s else 'static void day_cliff_marker(void)')
j=s.index(' // Tiny blue/purple cap',i)
p.write_text(s[:i]+re.sub(r'0x[0-9a-fA-F]{6}','0xff00ff',s[i:j])+s[j:])
