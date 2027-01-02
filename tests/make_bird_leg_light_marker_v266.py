"""Diagnostic-only marker for the two standing/folding leg shafts, excluding neck/feet."""
from pathlib import Path
import re,sys
p=Path(sys.argv[1])/'src/day_birds.h';s=p.read_text()
if 'static void bird_leg_graw' in s:
 for k in ('upper','knee','foot'):
  s,n=re.subn(r'(static const unsigned '+k+r'\[4\]=\{)[^}]+(\};)',r'\g<1>0xff00ff,0xff00ff,0xff00ff,0xff00ff\2',s);assert n==1
else:
 old='i&1?color:((color&0xfefefe)>>1)+((color&0xfcfcfc)>>2)'
 assert old in s
 s=s.replace(old,'(color==0xeecf34||color==0xf6a027)?0xff00ff:(i&1?color:((color&0xfefefe)>>1)+((color&0xfcfcfc)>>2))')
p.write_text(s)
