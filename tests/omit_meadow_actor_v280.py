from pathlib import Path
import sys
p=Path(sys.argv[1])/'src/day_scene.h';s=p.read_text();i=s.index('static void day_render(void)');t=s[i:];a=' alice_draw();';assert t.count(a)==1;t=t.replace(a,' if(player.z<3500||player.z>4460)alice_draw(); /* diagnostic actor visibility mask */');p.write_text(s[:i]+t)
