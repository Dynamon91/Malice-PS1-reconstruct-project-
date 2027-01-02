"""Diagnostic-only matched-phase playback using actual observed baseline ticks."""
from pathlib import Path
import sys
ticks=[int(l.split()[1]) for l in Path(sys.argv[1]).read_text().splitlines() if l.startswith('RIDDLEPOSE ')]
assert len(ticks)==455 and ticks[0]==1
for d in map(Path,sys.argv[2:]):
 p=d/'src/day_scene.h';s=p.read_text();i=s.index('static void day_load(void)')
 q='/* Diagnostic-only matched-phase input: actual baseline elapsed ticks, not retail timing. */\nstatic const unsigned short day_phase_ticks[]={'+','.join(map(str,ticks))+'};\nstatic unsigned day_phase_i;\n'
 s=s[:i]+q+s[i:]
 s=s.replace('static void day_load(void){','static void day_load(void){\n day_phase_i=1;')
 s=s.replace('day_intro_tick=1+(unsigned)VSync(-1)-day_intro_start;','day_intro_tick=day_phase_i<sizeof(day_phase_ticks)/sizeof(day_phase_ticks[0])?day_phase_ticks[day_phase_i++]:1020;')
 p.write_text(s)
