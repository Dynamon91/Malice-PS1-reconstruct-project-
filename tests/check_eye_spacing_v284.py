#!/usr/bin/env python3
"""Verify same two-texel inward translation for all three lid states.
Native local RGB555 art only; physical movement and camera unchanged."""
from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,r,mo,mn,dr=map(Path,sys.argv[1:6])
def arr(s):return np.array(Image.open(s).convert('RGB'))
def mask(a,b):return (a!=b).any(2)
def records(p):
 return [l for l in p.read_text().splitlines() if l.startswith(('PASS ','LID ','FLY ','FRONTPHASE','BIRD '))]
def atlas(root,name,file='day_alice_textures.h'):
 s=(root/'src'/file).read_text();i=s.index(name);j=s.index('};',i)
 return np.array([int(v,16) for v in re.findall(r'0x[0-9a-f]{4}',s[i:j])])
a={p.name:p.read_bytes() for p in (b/'src').iterdir()if p.is_file()};z={p.name:p.read_bytes() for p in (r/'src').iterdir()if p.is_file()}
assert a.keys()==z.keys() and {k for k in a if a[k]!=z[k]}=={'day_alice_textures.h','day_alice_half_lid_texture.h'}
for name in ['day_bat_wood','day_bat_metal']:
 assert np.array_equal(atlas(b,name),atlas(r,name))
for name,file,offset,count in [('day_alice_face','day_alice_textures.h',0,502),('day_alice_blink','day_alice_textures.h',0,88),('day_alice_half_lid','day_alice_half_lid_texture.h',23,250)]:
 x=atlas(b,name,file);y=atlas(r,name,file);q=np.flatnonzero(x!=y)
 assert len(q)==count and min(q)//64+offset>=22 and max(q)//64+offset<=43
 for p in (mo,mn):
  u=atlas(p,name,file);assert np.array_equal(np.flatnonzero(u!=x),q) and np.all(u[q]==0x7c1f)
 # Compare the native texture's actual iris green core or closed lash
 # texels in both eyes, including colors; all translate exactly 2 U.
 def core(words,lo,hi):
  w=words.reshape(-1,64)[31-offset:43-offset,lo:hi];R=w&31;G=(w>>5)&31;B=(w>>10)&31
  m=((G>R+3)&(G>B+3)&(G>6)) if 'blink' not in name else ((R<=17)&(G<=12)&(B<=10))
  yy,xx=np.where(m);return {(int(i+31),int(j+lo),int(w[i,j])) for i,j in zip(yy,xx)}
 for lo,hi,side in [(14,32,1),(32,51,-1)]:
  old=core(x,lo,hi);new=core(y,lo,hi);expected={(i,j+side*2,v) for i,j,v in old}
  assert old and expected==new,(name,lo,len(old),len(new))
  print(name,'left' if side==1 else 'right',len(old),'core texels translated exactly 2 toward nose; RGB555 values/height preserved')
 print('PASS',name,count,'local words, exact independent marker support')
pa=atlas(r,'day_alice_half_lid','day_alice_half_lid_texture.h')
h=2166136261
for v in pa:
 for byt in (int(v)&255,int(v)>>8):h=((h^byt)*16777619)&0xffffffff
print(f'PASS bat words exact; 502 open + 88 closed + 250 intermediate local RGB555 words modified; strip FNV-1a {h:08x}')
for mode in ['full','phase']:
 oldname='eye-v283-full' if mode=='full' else 'eye-v284-phase';newname='eye-v284-'+mode
 paths=[b/'build'/f'{oldname}-exe',r/'build'/f'{newname}-exe',mo/'build'/f'eye-v284-{mode}-exe',mn/'build'/f'eye-v284-{mode}-exe']
 assert all(records(p/'trace.log')==records(paths[0]/'trace.log') for p in paths[1:])
 print('PASS',mode,len(records(paths[0]/'trace.log')),'actual native records equal')
 views=sorted((paths[0]/'build').glob('*.ppm'));assert len(views)==(322 if mode=='full' else 448)
 changed=total=0;closed=0
 for vp in views:
  a,c,o,n=[arr(p/'build'/vp.name) for p in paths]
  m=mask(a,c);support=mask(a,o)|mask(c,n)
  assert not (m&~support).any(),(vp.name,int((m&~support).sum()))
  if m.any():
   changed+=1;total+=int(m.sum())
   if mode=='phase' and int(vp.stem.split('-')[-1]) in (112,113,114):closed+=1
  for i,p in enumerate(paths[:2]):
   cue=Path(str(p).replace('-exe','-cue'));q=cue/'build'/vp.name
   assert q.exists() and np.array_equal([a,c][i],arr(q)),str(q)
 print('PASS',mode,len(views),'views / format;',changed,'changed;',total,'pixels all within actual eye marker union; EXE / CUE exact')
 if mode=='phase':
  assert closed>0
  print('PASS',closed,'closed-phase views shifted consistently, frame timing identical')
 for p in paths[:2]:assert records(p/'trace.log')==records(Path(str(p).replace('-exe','-cue'))/'trace.log')
for fmt in ('exe','cue'):
 p=dr/'build'/f'eye-v284-vram-{fmt}'/'trace.log';l=[x for x in p.read_text().splitlines() if x.startswith('LIDVRAM ')]
 assert l==[f'LIDVRAM loads 1 bad-strip 0 bad-upper 0 bad-lower 0 hash {h:08x} bad-face 0 bad-blink 0 later 1'],l
 print(f'PASS {fmt}: two actual 2048-word strip readbacks, both neighboring rectangles 6144 words exact, 4096 open and 4096 closed words exact per readback')
for fmt in ('exe','cue'):
 p=b/'build'/f'eye-v283-endurance-{fmt}'/'trace.log';q=r/'build'/f'eye-v284-endurance-{fmt}'/'trace.log';st=lambda f:[l for l in f.read_text().splitlines() if l.startswith(('STRESS ','PASS STRESS '))]
 a,z=st(p),st(q);assert len(a)==len(z)==30 and a==z
 print(fmt,'PASS actual endurance state exact; last record:',z[-1])
