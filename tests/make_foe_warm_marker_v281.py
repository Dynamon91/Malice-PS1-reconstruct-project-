"""Diagnostic-only marker for touched rear shell and mallet colors."""
from pathlib import Path
import re,sys
p=Path(sys.argv[1])/'src/day_combat.h';s=p.read_text()
a=re.search(r'(static const unsigned cols\[8\]=\{)([^}]+)(\};)',s);assert a
v=a.group(2).split(',');assert len(v)==8
for i in [3,4,5,6]:v[i]='0xff00ff'
s=s[:a.start(2)]+','.join(v)+s[a.end(2):]
a=re.search(r'(static const unsigned flanks\[4\]=\{)([^}]+)(\};)',s);assert a
v=a.group(2).split(',');v[0]=v[1]='0xff00ff';s=s[:a.start(2)]+','.join(v)+s[a.end(2):]
i=s.index('static void foe_club');j=s.index('/* C716.55',i);t=s[i:j];t=t.replace('0x8e613b','0xff00ff').replace('0x986226','0xff00ff').replace('0x8c4a16','0xff00ff');p.write_text(s[:i]+t+s[j:])
