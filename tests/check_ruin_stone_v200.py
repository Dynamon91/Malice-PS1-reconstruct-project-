#!/usr/bin/env python3
"""Verify the independently authored moon-platform carved stone material."""
from pathlib import Path
import hashlib,sys,re,subprocess,tempfile
import numpy as np
from PIL import Image
old,new,mark=map(Path,sys.argv[1:4])
def files(p):return {f.name:hashlib.sha256(f.read_bytes()).digest()for f in(p/'src').iterdir()if f.is_file()}
a,b,c=map(files,(old,new,mark));assert a.keys()==b.keys()==c.keys() and {n for n in a if a[n]!=b[n]}=={'moon_scene.h','moon_platform_textures.h'} and {n for n in b if b[n]!=c[n]}=={'moon_scene.h','moon_platform_textures.h'}
def words(p):
 s=(p/'src/moon_platform_textures.h').read_text();m=re.search(r'moon_platform_tex\[8192\].*?\{(.*?)\};',s,re.S);return np.array([int(x,16)for x in re.findall(r'0x[0-9a-fA-F]+',m.group(1))]).reshape(64,128)
a,b,c=map(words,(old,new,mark));assert np.array_equal(a[:,:64],b[:,:64]) and np.array_equal(a[:,:64],c[:,:64]);assert np.count_nonzero(a[:,64:]!=b[:,64:])==4096 and np.all(c[:,64:]==0x7c1f)
t=(old/'src/moon_scene.h').read_text()
i=t.index('static void moon_ruin_platform');j=t.index('static void moon_ruin_pillar',i)
u=t[i:j].replace('texture_tint=0x605641','texture_tint=0x605e58').replace('0x392b1d','0x171b10').replace('Timber braces are modeled on the side faces, not a flat copied image.','Old diagonal braces retain geometry, now dark stone seams.')
t=t[:i]+u+t[j:];t=t.replace('// Timber rail glimpses are decorative at the extreme margins.','// Dark stone rail glimpses remain decorative at the extreme margins.').replace('0x5c4027);box(245,-94,2084,160,12,10,0x5c4027)','0x162b22);box(245,-94,2084,160,12,10,0x162b22)')
assert t==(new/'src/moon_scene.h').read_text()
i=t.index('static void moon_ruin_platform');j=t.index('static void moon_ruin_pillar',i)
u=t[i:j].replace('0x171b10','0xd020d0');t=t[:i]+u+t[j:];t=t.replace('0x162b22);box(245,-94,2084,160,12,10,0x162b22)','0xd020d0);box(245,-94,2084,160,12,10,0xd020d0)')
assert t==(mark/'src/moon_scene.h').read_text()
with tempfile.TemporaryDirectory() as tmp:
 p=Path(tmp)/'atlas.h';subprocess.run([sys.executable,str(new/'tools/make_moon_ruin_stone_v200.py'),str(old/'src/moon_platform_textures.h'),str(p)],check=True);assert p.read_bytes()==(new/'src/moon_platform_textures.h').read_bytes()
print('PASS only 4096 right-side RGB555 words and existing decorative tint/colors change; ground texture, geometry, collision and gameplay exact')
def d(p,m,f,side):
 if m=='full' and side=='new' and f=='cue':m='full2'
 return p/'build'/f'{m}-{f}'
def cap(p):return {f.name:f for f in(p/'build').glob('*.ppm')}
def pic(p):return np.array(Image.open(p).convert('RGB'))
def lines(p):return [l for l in(p/'trace.log').read_text().splitlines()if l.startswith(('PASS','BIRD','bird ','FLY','RUINPACKET','RUINSUMMARY'))]
for fmt in ('exe','cue'):
 for mode,count,changed,px in [('full',320,7,49806),('moonruin2',227,31,306588)]:
  roots=[d(p,mode,fmt,side)for p,side in zip((old,new,mark),('old','new','mark'))];a,b,c=map(cap,roots);assert a.keys()==b.keys()==c.keys() and len(a)==count
  ls=list(map(lines,roots));assert ls[0]==ls[1]==ls[2]
  if mode=='full':assert sum(l.startswith('PASS')for l in ls[0])==240
  if mode=='moonruin2':
   packets=[l for l in ls[0]if l.startswith('RUINPACKET')];assert len(packets)==384 and all(l.endswith('drop 0')for l in packets)
   assert sum(l.startswith('RUINSUMMARY')for l in ls[0])==3
  n=total=0
  for name in sorted(a):
   u,v,z=[pic(t[name])for t in(a,b,c)];diff=np.any(u!=v,2);support=np.any(u!=z,2)
   assert not np.any(diff&~support),name
   if diff.any():assert name.startswith(('moon-','moonruin-')),name
   n+=int(diff.any());total+=int(diff.sum())
  assert (n,total)==(changed,px)
  print(fmt,mode,'PASS exact controller/packet records;',count,'native views;',n,'changed',total,'pixels exclusively actual marker coverage')
for mode in ('full','moonruin2'):
 a,b=[cap(d(new,mode,f,'new'))for f in('exe','cue')];assert a.keys()==b.keys() and all(a[n].read_bytes()==b[n].read_bytes()for n in a);print(mode,'EXE/CUE exact',len(a))
