from pathlib import Path
import re,sys
for r in map(Path,sys.argv[1:]):
 p=r/'src/escort_scene.h';s=p.read_text();i=s.index('static void escort_npc_draw(void)');j=s.index('static void escort_dialog_draw',i)
 s=s[:i]+re.sub(r'0x[0-9a-fA-F]{6}', '0xff00ff',s[i:j])+s[j:];p.write_text(s)
