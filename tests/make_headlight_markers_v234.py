from pathlib import Path
import sys
for r,new in zip(map(Path,sys.argv[1:]),('(void)d;','(void)d;fshade=3;shade=3;','(void)d;fshade=250;shade=250;')):
 p=r/'src/day_alice_model.h';s=p.read_text();old='fshade=clamp(fshade+d,55,155);shade=clamp(shade+d*3/4,50,145);';assert s.count(old)==1;p.write_text(s.replace(old,new))
