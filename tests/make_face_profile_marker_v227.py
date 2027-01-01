from pathlib import Path
import re,sys
# Alter precisely the face UV span containing affected shell triangles.
# Ring3..7 => v8..58; ring sectors 2..6 => u19..45.
def put(path,name,offset):
 s=path.read_text();i=s.index(name);j=s.index('};',i);a=s.index('{',i)+1;w=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',s[a:j])]
 for i in range(len(w)):
  x=i%64;y=i//64+offset
  if 19<=x<=45 and 8<=y<=58:w[i]=0x7c1f
 path.write_text(s[:a]+'\n'+'\n'.join(','.join('0x%04x'%v for v in w[k:k+16])+',' for k in range(0,len(w),16))+'\n'+s[j:])
for p in map(Path,sys.argv[1:]):
 for name in ['day_alice_face','day_alice_blink']:put(p/'src/day_alice_textures.h',name,0)
 put(p/'src/day_alice_half_lid_texture.h','day_alice_half_lid',23)
