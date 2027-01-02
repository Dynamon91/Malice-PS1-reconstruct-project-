from pathlib import Path
import sys
for r,v in zip(map(Path,sys.argv[1:]),(255,2)):
 p=r/'src/escort_scene.h';s=p.read_text();i=s.index('   if((mat==0||mat==3)&&z<2440){');j=s.index('\n   if(mat==4)',i)
 s=s[:i]+f'   if((mat==0||mat==3)&&z<2440)texture_shade={v}; /* independent marker */'+s[j:];p.write_text(s)
