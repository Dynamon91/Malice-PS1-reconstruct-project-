"""Diagnostic-only marker for exit floor and its three exterior side panels."""
from pathlib import Path
import sys
p=Path(sys.argv[1])/'src/day_exit.h';s=p.read_text();i=s.index('static void day_exit_draw');j=s.index(' // Octagonal aperture framed',i);q=s[i:j]
q=q.replace('f_texquad(','quad(').replace(',0,0,63,63);',',0xff00ff);')
q=q.replace('(Pos){x+130,DAY_CLIFF_Y,5750},0,64,63,127);','(Pos){x+130,DAY_CLIFF_Y,5750},0xff0000);')
q=q.replace('(Pos){1450,DAY_CLIFF_Y,DAY_EXIT_FRONT},0,64,63,127);','(Pos){1450,DAY_CLIFF_Y,DAY_EXIT_FRONT},0xffff00);')
q=q.replace('(Pos){1840,DAY_CLIFF_Y,DAY_EXIT_FRONT},0,64,63,127);','(Pos){1840,DAY_CLIFF_Y,DAY_EXIT_FRONT},0x00ffff);')
assert 'f_texquad' not in q and '0,64,63,127' not in q
s=s[:i]+q+s[j:]
# Central wall ring and the two boundary strips, distinct orange.
s=s.replace('f_texquad(w[i],w[j],a[i],a[j],0,64,63,127);','quad(w[i],w[j],a[i],a[j],0xff8000);')
s=s.replace('f_texquad((Pos){1370,DAY_EXIT_Y,DAY_EXIT_FRONT},(Pos){1450,DAY_EXIT_Y,DAY_EXIT_FRONT},(Pos){1370,DAY_CLIFF_Y,DAY_EXIT_FRONT},(Pos){1450,DAY_CLIFF_Y,DAY_EXIT_FRONT},0,64,63,127);','quad((Pos){1370,DAY_EXIT_Y,DAY_EXIT_FRONT},(Pos){1450,DAY_EXIT_Y,DAY_EXIT_FRONT},(Pos){1370,DAY_CLIFF_Y,DAY_EXIT_FRONT},(Pos){1450,DAY_CLIFF_Y,DAY_EXIT_FRONT},0xff8000);')
s=s.replace('f_texquad((Pos){1840,DAY_EXIT_Y,DAY_EXIT_FRONT},(Pos){1890,DAY_EXIT_Y,DAY_EXIT_FRONT},(Pos){1840,DAY_CLIFF_Y,DAY_EXIT_FRONT},(Pos){1890,DAY_CLIFF_Y,DAY_EXIT_FRONT},0,64,63,127);','quad((Pos){1840,DAY_EXIT_Y,DAY_EXIT_FRONT},(Pos){1890,DAY_EXIT_Y,DAY_EXIT_FRONT},(Pos){1840,DAY_CLIFF_Y,DAY_EXIT_FRONT},(Pos){1890,DAY_CLIFF_Y,DAY_EXIT_FRONT},0xff8000);')
p.write_text(s)
