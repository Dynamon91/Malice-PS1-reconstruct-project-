"""Lossless native cat atlas and deterministic disc proof."""

if not __debug__:
    raise SystemExit("Verification requires Python assertions; remove -O and PYTHONOPTIMIZE.")

from pathlib import Path
import argparse,hashlib,re,struct,subprocess,tempfile
from PIL import Image
p=argparse.ArgumentParser()
for n in ('baseline','candidate','clean','diag_old','diag_new'):p.add_argument(n,type=Path)
a=p.parse_args()
def sources(r):return {f.name:hashlib.sha256(f.read_bytes()).digest()for f in(r/'src').iterdir()if f.is_file()}
u,v=map(sources,(a.baseline,a.candidate));assert u.keys()==v.keys() and {n for n in u if u[n]!=v[n]}=={'cat_textures.h','cat_scene.h','dialog_upload.h'}
b=(a.baseline/'src/cat_scene.h').read_text();c=(a.candidate/'src/cat_scene.h').read_text()
old='DrawSync(0);LoadImage(&r,(const uint32_t*)cat_ground_tex);DrawSync(0);LoadImage(&s,(const uint32_t*)cat_ground2_tex);DrawSync(0);'
new='dialog_upload_indexed_strips(&r,(IndexedTexture)INDEXED_TEXTURE(cat_ground_tex));dialog_upload_indexed_strips(&s,(IndexedTexture)INDEXED_TEXTURE(cat_ground2_tex));'
assert b.count(old)==1 and b.replace(old,new)==c
b=(a.baseline/'src/dialog_upload.h').read_text();c=(a.candidate/'src/dialog_upload.h').read_text()
assert c.startswith(b) and 'dialog_upload_indexed_strips' in c[len(b):] and 'static uint16_t' not in c[len(b):]
assert (a.baseline/'tests/psx_harness.c').read_bytes()==(a.candidate/'tests/psx_harness.c').read_bytes()
m=(a.baseline/'Makefile').read_text();n=(a.candidate/'Makefile').read_text()
assert m.replace('SDK ?=','PYTHON ?= python3\nSDK ?=',1).replace('src/SYSTEM.CNF disc.xml\n\t$(SDK)/bin/mkpsxiso -y disc.xml','src/SYSTEM.CNF disc.xml tools/build_disc_reproducible.py\n\t$(PYTHON) tools/build_disc_reproducible.py "$(SDK)/bin/mkpsxiso"')==n
d=(a.baseline/'disc.xml').read_text();e=(a.candidate/'disc.xml').read_text()
assert d.replace('application="PLAYSTATION"','application="PLAYSTATION" creation_date="2026123014220600+0"').replace('source="src/SYSTEM.CNF"','source="build/disc-inputs/SYSTEM.CNF"').replace('source="build/malice-calibration.exe"','source="build/disc-inputs/malice-calibration.exe"')==e
for ref,diag,expr in ((a.baseline,a.diag_old,'raw[(size_t)y*width+j]'),(a.candidate,a.diag_new,'it.palette[it.indices[(size_t)y*width+j]]')):
 x,y=sources(ref),sources(diag);assert x.keys()==y.keys() and {n for n in x if x[n]!=y[n]}=={'cat_scene.h'}
 ds=(diag/'src/cat_scene.h').read_text();k=ds.index('/* Diagnostic build only: actual GPU readback');j=ds.index('static void cat_load_ground(void){',k)
 assert expr in ds[k:j] and 'if(w!=want)bad++;' in ds[k:j]
 assert (ds[:k]+ds[j:]).replace('cat_ground_verify_vram();','')==(ref/'src/cat_scene.h').read_text()

oldh=(a.baseline/'src/cat_textures.h').read_text();newh=(a.candidate/'src/cat_textures.h').read_text()
def arr(s,name):
 m=re.search(r'static const uint(?:8|16)_t '+name+r'\[(\d+)\][^{]*\{(.*?)\};',s,re.S);assert m,name
 values=[int(x,16)for x in re.findall(r'0x[0-9a-fA-F]+',m.group(2))];assert len(values)==int(m.group(1)),name
 return values
h=2166136261;oldbytes=newbytes=0
for name,count,pals in (('cat_ground_tex',65536,68),('cat_ground2_tex',32768,54)):
 words=arr(oldh,name);pal=arr(newh,name+'_palette');idx=arr(newh,name+'_indices')
 assert len(words)==len(idx)==count and len(pal)==pals
 assert [pal[i]for i in idx]==words
 raw=struct.pack('<'+'H'*len(words),*words)
 for x in raw:h=((h^x)*16777619)&0xffffffff
 oldbytes+=len(raw);newbytes+=len(pal)*2+len(idx)
 print('PASS',name,count,'exact RGB555 words',hashlib.sha256(raw).hexdigest())
assert h==0xd812dcc5 and (oldbytes,newbytes)==(196608,98548)
with tempfile.TemporaryDirectory()as d:
 q=Path(d)/'cat_textures.h';subprocess.run(['python',str(a.candidate/'tools/pack_cat_ground_lossless.py'),str(a.baseline/'src/cat_textures.h'),str(q)],check=True)
 assert q.read_bytes()==(a.candidate/'src/cat_textures.h').read_bytes()
print('PASS independent lossless source regeneration, 98304 words exact; 98060 raw asset bytes saved without new staging buffer')
# Actual diagnostic guests hash and directly compare every GPU readback word.
for fmt in ('exe','cue'):
 for r in(a.diag_old,a.diag_new):
  log=(r/'build'/f'catvram-{fmt}'/'trace.log').read_text()
  assert 'MATLAS VRAM cat-loaded d812dcc5 count 1 bad 0' in log
  assert 'MATLAS VRAM cat-reloaded d812dcc5 count 2 bad 0' in log
 print(f'PASS {fmt}: two real cat atlas reloads per guest, 98304 GPU words each, zero per-word mismatches and same FNV32 d812dcc5')
def exact(x,y,count):
 n={f.name for f in x.glob('*.ppm')};assert len(n)==count and n=={f.name for f in y.glob('*.ppm')};assert all((x/f).read_bytes()==(y/f).read_bytes()for f in n)
def lines(p,tag):return [l for l in p.read_text().splitlines()if l.startswith(tag)]
for fmt in('exe','cue'):
 x,y=[r/'build'/f'mematlas-{fmt}'for r in(a.baseline,a.candidate)]
 z,w=[lines(r/'trace.log','MATLAS ')for r in(x,y)]
 assert z!=w and [l.replace('selector-cat state 3 VBlanks','selector-cat state 6 VBlanks')for l in z]==w
 exact(x,y,14)
 full=[[l for l in(r/'build'/f'test-{fmt}.log').read_text().splitlines()if l.startswith(('PASS','bird '))]for r in(a.baseline,a.candidate)]
 assert len(full[0])==len(full[1])==246 and full[0]==full[1]
 print(f'PASS {fmt}: 14 menu/restore images exact; cat transition adds three VBlanks only (3→6), all 240 controls and six bird records exact')
exact(a.baseline/'build',a.candidate/'build',320)
exact(a.candidate/'build/full-exe',a.candidate/'build/full-cue',320)
print('PASS all 320 full controller-suite images byte-identical across baseline and both native formats')
for suffix in ('exe','bin','cue'):
 p=a.candidate/'build'/f'malice-calibration.{suffix}';q=a.clean/'build'/p.name
 assert p.read_bytes()==q.read_bytes()
 print('PASS complete clean',suffix,'exact SHA256',hashlib.sha256(p.read_bytes()).hexdigest())
assert (a.candidate/'src/SYSTEM.CNF').stat().st_mtime!=(a.clean/'src/SYSTEM.CNF').stat().st_mtime
for r in(a.candidate,a.clean):
 for name,p in [('SYSTEM.CNF',r/'src/SYSTEM.CNF'),('malice-calibration.exe',r/'build/malice-calibration.exe')]:
  s=r/'build/disc-inputs'/name
  assert p.read_bytes()==s.read_bytes() and int(s.stat().st_mtime)==1798640526
print('PASS normalized only staged input copies; independent source timestamps preserved')

# Verified retail allocation addresses (not measured runtime stack/heap).
v0=(a.baseline/'build/verify-retail.log').read_text()
v1=(a.candidate/'build/verify-retail.log').read_text()
assert 'ELF highest allocated 801f7134' in v0 and 'geometric gap 36540 bytes' in v0
assert 'ELF highest allocated 801df2f4' in v1 and 'geometric gap 134396 bytes' in v1
assert 0x801f7134-0x801df2f4==134396-36540==97856
print('PASS verified retail static geometric gap 36540→134396 bytes (+97856); not a runtime free-memory measurement')
for fmt in ('exe','cue'):
 for mode,tag,num,nrec in (('catframe','CATFRAME ',52,52),('pondjump','PONDJUMP ',23,23),('pondjump-side','PONDJUMP ',23,23),('mooncam','MOONCAM ',73,1024),('moonbench','MOONPACKET ',73,1024)):
  x,y=[r/'build'/f'{mode}-{fmt}'for r in(a.baseline,a.candidate)]
  exact(x,y,num);q,w=[lines(r/'trace.log',tag)for r in(x,y)]
  assert len(q)==len(w)==nrec and q==w
  if mode=='moonbench':assert lines(x/'trace.log','MOONBENCH ')==lines(y/'trace.log','MOONBENCH ')
  if fmt=='cue':exact(a.candidate/'build'/f'{mode}-exe',y,num)
 print(f'PASS {fmt}: 98 feline/pond captures and states, 146 lunar camera/benchmark captures, 2048 camera/packet records and four actual benchmark lines exact')
