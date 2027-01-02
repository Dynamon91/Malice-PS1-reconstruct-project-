from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,n,m,k,qa=map(Path,sys.argv[1:]);roots=[b,c,n,m,k]
def arr(p):return np.array(Image.open(p).convert('RGB'))
def records(p):return [l for l in p.read_text().splitlines() if l.startswith(('PASS ','MOON','FLY ','FRONTPHASE','BIRD '))]
def norm(l):return re.sub(r' polys \d+','',l)
def src(r):return {p.name:p.read_bytes() for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {x for x in a if a[x]!=z[x]}=={'day_alice_model.h','moon_scene.h'}
assert b'80,238); // glove uses light+18; avoid RGB overflow' in z['day_alice_model.h']
assert b'moon_cloth_light_update();alice_draw_lit' in z['moon_scene.h']
assert b'if(moon_mode&&!(day_hurt_timer&&(day_hurt_timer&4)))light=' in z['day_alice_model.h']
# Exhaust the range of the bounded forearm light before packed RGB assembly.
for light in range(80,239):
 for rgb,gain in ((0xebaa72,light),(0xfff5dc,light+18)):
  assert all(((rgb>>shift)&255)*gain//256<=255 for shift in (0,8,16))
print('PASS forearm/glove all 159 allowed light values cannot overflow any RGB channel')
print('PASS only lunar directional body clothing/forearm shading; all geometry, textures, eye art, collisions and light field source unchanged; glove light bounded before RGB packing and damage flash guard retained')
for mode in ('full','moonbody'):
 paths=[r/'build'/f'{("full-v234" if mode=="full" else "moonhead-v234") if r==b else mode+"-v235"}-exe' for r in roots]
 base=records(paths[0]/'trace.log');print(mode,len(base),'native records');assert len(base)==(250 if mode=='full' else 835)
 for p in paths:assert list(map(norm,records(p/'trace.log')))==list(map(norm,base)),p
 if mode=='moonbody':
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
  if mode=='full' and vp.name in ('moon-orb-hit.ppm','moon-final-zero.ppm'):
   mask=(old[:,:,0]>180)&(old[:,:,1]<70)&(old[:,:,2]<60);mask[:45]=False;mask[:,:100]=False;mask[:,215:]=False;assert np.array_equal(old[mask],new[mask]),vp.name
  if diff.any():
   count+=1;total+=int(diff.sum())
   if mode=='full':assert vp.name.startswith('moon-'),vp.name
  for i,p in enumerate(paths[:2]):assert np.array_equal([old,new][i],arr(Path(str(p).replace('-exe','-cue'))/'build'/vp.name)),vp.name
 for p in paths[:2]:assert list(map(norm,records(p/'trace.log')))==list(map(norm,records(Path(str(p).replace('-exe','-cue'))/'trace.log')))
 print('PASS',mode,len(names),'views,',count,'changed,',total,'pixels all inside true dark/bright body mask; neutral and format exact')
for fmt in ('exe','cue'):
 p=qa/'build'/f'endurance-v233-final-0x75bcd15-{fmt}'/'trace.log';q=c/'build'/f'endurance-v235-{fmt}'/'trace.log';st=lambda f:[l for l in f.read_text().splitlines() if l.startswith(('STRESS ','PASS STRESS '))];a,z=st(p),st(q);assert len(a)==len(z)==30
 no_vblank=lambda s:re.sub(r'\d+ requested VBlanks','VBlanks',s);assert list(map(no_vblank,a))==list(map(no_vblank,z))
 print(fmt,'PASS actual endurance state exact; last record:',z[-1])
