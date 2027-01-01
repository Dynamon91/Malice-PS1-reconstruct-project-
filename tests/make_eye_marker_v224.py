from pathlib import Path
import re,sys
def parse(p):
 s=(Path(p)/'src/day_alice_textures.h').read_text();i=s.index('day_alice_face');j=s.index('};',i);a=s.index('{',i)+1;w=list(map(lambda x:int(x,16),re.findall(r'0x[0-9a-f]{4}',s[a:j])));assert len(w)==4096;return s,a,j,w
old=parse(sys.argv[1])[3];new=parse(sys.argv[2])[3]
changed={i for i,(a,b) in enumerate(zip(old,new)) if a!=b}
assert len(changed)==705 and all(22<=i//64<=44 for i in changed)
for p in sys.argv[3:5]:
 s,a,j,w=parse(p)
 for i in changed:w[i]=0x7c1f
 s=s[:a]+'\n'+'\n'.join(','.join('0x%04x'%v for v in w[i:i+16])+',' for i in range(0,4096,16))+'\n'+s[j:]
 (Path(p)/'src/day_alice_textures.h').write_text(s)
