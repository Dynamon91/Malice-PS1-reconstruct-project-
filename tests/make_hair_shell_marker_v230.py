from pathlib import Path
import re,sys
def put(path,name):
 s=path.read_text();i=s.index(' '+name+'[');j=s.index('};',i);a=s.index('{',i)+1;w=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',s[a:j])]
 w=[0x7c1f]*len(w)
 path.write_text(s[:a]+'\n'+'\n'.join(','.join('0x%04x'%v for v in w[k:k+16])+',' for k in range(0,len(w),16))+'\n'+s[j:])
for p in map(Path,sys.argv[1:]):
 for name in ['day_alice_face','day_alice_blink']:put(p/'src/day_alice_textures.h',name)
 for name in ['day_alice_hair','day_alice_hair_half','day_alice_hair_warm']:put(p/'src/day_alice_hair_texture.h',name)
 put(p/'src/day_alice_half_lid_texture.h','day_alice_half_lid')
 f=p/'src/day_alice_model.h';s=f.read_text()
 # Mark untextured damage forehead band, whose lower ring is affected.
 s=s.replace('tint(0x3976d8,213+mul(36,isin(i*256)))','tint(0xff00ff,213+mul(36,isin(i*256)))')
 f.write_text(s)
