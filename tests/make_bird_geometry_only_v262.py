"""Diagnostic-only isolate final creature geometry/contact from local lens change."""
from pathlib import Path
import sys,shutil
b,r=map(Path,sys.argv[1:]);shutil.copy2(b/'src/calibration.c',r/'src/calibration.c')
p=r/'src/day_scene.h';s=p.read_text();i=s.index('/* C747–751 overhead reveal');j=s.index('static int day_bird_head_at(',i);p.write_text(s[:i]+s[j:])
