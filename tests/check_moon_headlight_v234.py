from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,n,m,k,qa=map(Path,sys.argv[1:]);roots=[b,c,n,m,k]
def arr(p):return np.array(Image.open(p).convert('RGB'))
def records(p):return [l for l in p.read_text().splitlines() if l.startswith(('PASS ','MOON','FLY ','FRONTPHASE','BIRD '))]
def norm(l):return re.sub(r' polys \d+','',l)
def src(r):return {p.name:p.read_bytes() for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {x for x in a if a[x]!=z[x]}=={'day_alice_model.h','moon_scene.h'}
assert b'/4,-22,22)' in z['moon_scene.h'] and b'moon_head_light_x=moon_head_light_z=0;' in z['moon_scene.h']
assert z['day_alice_model.h'].replace(b'fshade=clamp(fshade+d,55,155);shade=clamp(shade+d*3/4,50,145);',b'(void)d;')==src(n)['day_alice_model.h']
assert z['day_alice_model.h'].replace(b'fshade=clamp(fshade+d,55,155);shade=clamp(shade+d*3/4,50,145);',b'(void)d;fshade=3;shade=3;')==src(m)['day_alice_model.h']
assert z['day_alice_model.h'].replace(b'fshade=clamp(fshade+d,55,155);shade=clamp(shade+d*3/4,50,145);',b'(void)d;fshade=250;shade=250;')==src(k)['day_alice_model.h']
print('PASS only lunar directional head shading, all model geometry, textures, collisions and light field source unchanged')
for mode in ('full','moonhead'):
 paths=[r/'build'/f'{"full-v232" if mode=="full" and r==b else mode+"-v234"}-exe' for r in roots]
 base=records(paths[0]/'trace.log');print(mode,len(base),'native records');assert len(base)==(250 if mode=='full' else 835)
 for p in paths:assert list(map(norm,records(p/'trace.log')))==list(map(norm,base)),p
 if mode=='moonhead':
  for p in paths:assert [x for x in records(p/'trace.log') if x.startswith('MOONPACKET ')]==[x for x in base if x.startswith('MOONPACKET ')]
  assert all(x.endswith('drop 0')for x in base if x.startswith('MOONPACKET '))
  assert len([x for x in base if x.startswith('MOONPACKET ')])==768
  print('PASS 768 actual orbit packet records exact, 3 benchmarks exact')
 names=sorted((paths[0]/'build').glob('*.ppm'));assert len(names)==(320 if mode=='full' else 56)
 count=total=0
 for vp in names:
  old,new,neu,dark,bright=[arr(p/'build'/vp.name)for p in paths];assert np.array_equal(old,neu),(vp.name,'neutral changed')
  diff=(old!=new).any(2);support=(neu!=dark).any(2)|(neu!=bright).any(2)
  assert not(diff&~support).any(),(vp.name,int((diff&~support).sum()))
  if diff.any():
   count+=1;total+=int(diff.sum())
   if mode=='full':assert vp.name.startswith('moon-'),vp.name
  for i,p in enumerate(paths[:2]):assert np.array_equal([old,new][i],arr(Path(str(p).replace('-exe','-cue'))/'build'/vp.name)),vp.name
 for p in paths[:2]:assert list(map(norm,records(p/'trace.log')))==list(map(norm,records(Path(str(p).replace('-exe','-cue'))/'trace.log')))
 print('PASS',mode,len(names),'views,',count,'changed,',total,'pixels all inside true dark/bright head mask; neutral and format exact')
for fmt in ('exe','cue'):
 p=qa/'build'/f'endurance-v233-final-0x75bcd15-{fmt}'/'trace.log';q=c/'build'/f'endurance-v234-0x75bcd15-{fmt}'/'trace.log';st=lambda f:[l for l in f.read_text().splitlines() if l.startswith(('STRESS ','PASS STRESS '))];a,z=st(p),st(q);assert len(a)==len(z)==30
 no_vblank=lambda s:re.sub(r'\d+ requested VBlanks','VBlanks',s);assert list(map(no_vblank,a))==list(map(no_vblank,z))
 print(fmt,'PASS actual endurance state exact; last record:',z[-1])
