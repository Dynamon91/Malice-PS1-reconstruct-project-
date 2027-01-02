from pathlib import Path
import sys
for p in map(Path,sys.argv[1:]):
 p=p/'src/day_alice_model.h';s=p.read_text();i=s.index('static void day_a_cloth_tri(');j=s.index('static void day_a_cloth_quad(',i);a=s[i:j];a=a.replace('texture_tint=day_hurt_timer&&(day_hurt_timer&4)?0xff5555:0;','texture_tint=shade==-1?0xff00ff:day_hurt_timer&&(day_hurt_timer&4)?0xff5555:0;');s=s[:i]+a+s[j:];i=s.index('static void day_a_sleeve(');j=s.index('static void day_a_overalls(',i);a=s[i:j];a=a.replace('shade=118+mul(12,isin(k*512))','shade=-1');p.write_text(s[:i]+a+s[j:])
