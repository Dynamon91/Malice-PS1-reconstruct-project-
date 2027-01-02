"""Diagnostic-only marker: top magenta, sides red, yellow, cyan."""
from pathlib import Path
import re,sys
p=Path(sys.argv[1])/'src/day_birds.h';s=p.read_text();i=s.index('static void day_bird_ground_draw');j=s.index('static void bird_nest(',i);q=s[i:j]
q=q.replace('f_texquad(','quad(').replace(',0,0,63,63);',',0xff00ff);')
q=q.replace('(Pos){xe,90,5430},0,64,63,127);','(Pos){xe,90,5430},0xff0000);')
q=q.replace('(Pos){xe,90,5750},0,64,63,127);','(Pos){xe,90,5750},0xffff00);')
q=q.replace('(Pos){2610,90,5750},0,64,63,127);','(Pos){2610,90,5750},0x00ffff);')
assert 'f_texquad' not in q and '0,64,63,127' not in q
p.write_text(s[:i]+q+s[j:])
