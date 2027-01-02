from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,r,n,m,v=map(Path,sys.argv[1:6])
def arr(p):return np.array(Image.open(p).convert('RGB'))
def records(p):return [l for l in p.read_text().splitlines() if l.startswith(('PASS ','LID ','FLY ','FRONTPHASE','BIRD '))]
def lines(p,k):return [l for l in p.read_text().splitlines()if l.startswith(k)]
def src(root):return {p.name:p.read_bytes() for p in (root/'src').iterdir()if p.is_file()}
a,c=src(b),src(r);assert c.keys()-a.keys()=={'day_alice_boot_texture.h'} and not(a.keys()-c.keys());assert {k for k in a if a[k]!=c[k]}=={'day_alice_model.h'}
assert re.search(rb'const int yy\[R\]=\{10,2,-1,-8,-21\}',c['day_alice_model.h'])
def words(p):return [int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',p.read_text())]
cloth=words(r/'src/day_alice_clothing_texture.h');boot=words(r/'src/day_alice_boot_texture.h');neutral=words(n/'src/day_alice_boot_texture.h');marker=words(m/'src/day_alice_boot_texture.h');assert len(boot)==len(neutral)==len(marker)==1024
assert neutral==[cloth[(y+32)*64+min(x+20,40)] for y in range(32) for x in range(32)]
changed=[i for i in range(1024) if boot[i]!=neutral[i]];assert len(changed)==56 and all(marker[i]==(0x7c1f if i in changed else neutral[i])for i in range(1024));print('PASS 56 independent accent words, 968 exact duplicate base words; original atlas and geometric/collision sources unchanged')
for mode in ('full','phase'):
 oldname='full-v230' if mode=='full' else 'lock-v230-phase';newname='full-v231' if mode=='full' else 'boot-v231-phase';
 paths=[b/'build'/f'{oldname}-exe',r/'build'/f'{newname}-exe',n/'build'/f'boot-v231-{mode}-exe',m/'build'/f'boot-v231-{mode}-exe']
 base=records(paths[0]/'trace.log');assert len(base)==(250 if mode=='full' else 226)
 for p in paths:assert records(p/'trace.log')==base,(mode,p)
 views=sorted((paths[0]/'build').glob('*.ppm'));assert len(views)==(320 if mode=='full' else 224)
 count=total=0
 for vp in views:
  old,new,neu,mark=[arr(p/'build'/vp.name)for p in paths];assert np.array_equal(old,neu),(mode,vp.name,'neutral UV remap mismatch')
  delta=(old!=new).any(2);support=(neu!=mark).any(2);assert not(delta&~support).any(),(vp.name,int((delta&~support).sum()))
  if delta.any():count+=1;total+=int(delta.sum())
  for i,p in enumerate(paths[:2]):assert np.array_equal([old,new][i],arr(Path(str(p).replace('-exe','-cue'))/'build'/vp.name))
 for p in paths[:2]:assert records(p/'trace.log')==records(Path(str(p).replace('-exe','-cue'))/'trace.log')
 print('PASS',mode,len(base),'records exact; all',len(views),'neutral views identical to base; candidate',count,'changed views,',total,'pixels exclusively within true accent marker; EXE/CUE identical')
for f in ('exe','cue'):
 for d in (-120,110,-230,250):
  old=b/'build'/f'wedge-v230-{d}-{f}'/'trace.log';new=r/'build'/f'wedge-v231-{d}-{f}'/'trace.log';a,c=lines(old,'FIRECORRIDOR '),lines(new,'FIRECORRIDOR ');assert len(a)==84 and a==c
 old=b/'build'/f'finalpillar-retail-v230-{f}'/'trace.log';new=r/'build'/f'finalpillar-retail-v231-{f}'/'trace.log';a,c=lines(old,'FINALPILLAR '),lines(new,'FINALPILLAR ');assert len(a)==308 and a==c
 print(f,'PASS all 336 wedge + 308 final pillar actual native records byte identical; no geometry changed')
 h=2166136261
 for w in boot:
  for z in [w&255,w>>8]:h=((h^z)*16777619)&0xffffffff
 log=v/'build'/f'boot-v231-vram-{f}'/'trace.log';a=lines(log,'BOOTVRAM ');assert len(a)==1
 assert a[0]==f'BOOTVRAM loads 1 bad-tile 0 bad-vertical 0 bad-horizontal 0 hash {h:08x} bad-cloth 0 bad-face 0 later 1',a
 print(f,'PASS actual 1024-word tile GPU readback twice and adjacent 128-word boundaries, 4096-word cloth and open face exact; hash',hex(h))
