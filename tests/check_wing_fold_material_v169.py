"""Verify source-guided native red-gold material, preserved airborne study and gates."""
if not __debug__:
 raise SystemExit("Verification requires Python assertions; remove -O and PYTHONOPTIMIZE.")
from pathlib import Path
import argparse,hashlib,subprocess,re,tempfile,shutil
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','current','old_neutral','new_neutral'):p.add_argument(v,type=Path)
a=p.parse_args()
def sources(d):return {x.name:hashlib.sha256(x.read_bytes()).digest() for x in (d/'src').iterdir() if x.is_file()}
b,n=sources(a.baseline),sources(a.current)
assert b.keys()==n.keys() and {x for x in b if b[x]!=n[x]}=={'wing_textures.h','wing_scene.h'}
s=(a.baseline/'src/wing_scene.h').read_text();t=(a.current/'src/wing_scene.h').read_text()
insertion=''' // Reserved local slot between dust and blink; keep the observed
 // saturated red airborne study unchanged while refining the ground material.
 RECT air={896,320,64,64};dialog_upload_indexed(&air,(IndexedTexture)INDEXED_TEXTURE(wing_fold_air_tex));
'''
assert t.replace(insertion,'').replace(' if(red)tpage=wing_dust_page;\n','')==s
assert 'RECT dust={896,256,64,64}' in s
alice=(a.current/'src/day_alice_model.h').read_text()
assert 'b={896,448,64,64}' in alice
assert 'f_texquad((Pos){x-r,-h*2,z},(Pos){x+r,-h*2,z},(Pos){x-r,-5,z},(Pos){x+r,-5,z},0,0,63,63)' in s
assert 'vv[]={64,94,127}' in s
# Every other wing surface, all controls, collision and native shape are unchanged.
for h in ('psx_harness.c','wing_late_harness.c'):
 assert (a.baseline/'tests'/h).read_bytes()==(a.current/'tests'/h).read_bytes()
raw0=(a.baseline/'src/wing_textures.h').read_text();raw1=(a.current/'src/wing_textures.h').read_text()
def extract(text,name):
 m=re.search(r'static const uint(8|16)_t '+name+r'\[(\d+)\] __attribute__\(\(aligned\(4\)\)\)=\{(.*?)\};',text,re.S)
 assert m,name
 v=np.array([int(x,16) for x in re.findall(r'0x[0-9a-f]{2,4}',m.group(3))],dtype=np.uint16)
 assert len(v)==int(m.group(2)),name
 return m,v
def decode(text,base,shape):
 _,pal=extract(text,base+'_palette');_,idx=extract(text,base+'_indices')
 assert len(pal)<=256 and idx.max()<len(pal)
 return pal[idx].reshape(shape)
u=decode(raw0,'wing_atlas_upper',(64,128));v=decode(raw1,'wing_atlas_upper',(64,128))
assert np.array_equal(u,v)
x=decode(raw0,'wing_atlas_lower',(64,128));y=decode(raw1,'wing_atlas_lower',(64,128));air=decode(raw1,'wing_fold_air_tex',(64,64))
assert np.array_equal(x[:,64:],y[:,64:]) and np.array_equal(x[:,:64],air)
assert np.all(y[:,:64]!=0)
changed=int((x[:,:64]!=y[:,:64]).sum())
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir();shutil.copy(a.baseline/'src/wing_textures.h',d/'src')
 subprocess.run(['python',str((a.current/'tools/make_wing_fold_material.py').resolve())],cwd=d,check=True)
 assert (d/'src/wing_textures.h').read_bytes()==(a.current/'src/wing_textures.h').read_bytes()
print(f'PASS independently regenerated new material: {changed}/4096 local opaque RGB555 words changed; other 12288 atlas words exact and original airborne tile exact')
print('PASS only the local material, non-overlapping 896,320 texture slot and red-airborne page selection change; geometry, shading math, collision, controls and all other source exact')
# Old and new common shell-omitted builds must match (the latter still uploads the changed textures).
def omit(text):
 i=text.index('/* Project the closed folded shell') if '/* Project the closed folded shell' in text else text.index('static void wing_appendage_draw')
 j=text.index(' // Small pale binding',i)
 return text[:i]+'static void wing_appendage_draw(int side,int bob){\n'+text[j:]
assert omit(t)==(a.new_neutral/'src/wing_scene.h').read_text()
assert omit(s)==(a.old_neutral/'src/wing_scene.h').read_text()
def img(p):return np.array(Image.open(p).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
for fmt in ('exe','cue'):
 for mode,num,changes,pixels in [('wingmodel',67,67,413807),('winglate',68,59,328124)]:
  b,c,o,n=[d/'build'/f'{mode}-{fmt}' for d in (a.baseline,a.current,a.old_neutral,a.new_neutral)]
  tag='WINGMODEL ' if mode=='wingmodel' else 'WINGLATE '
  traces=[lines(d,tag) for d in (b,c,o,n)]
  assert all(len(tr)==num for tr in traces)
  assert traces[0]==traces[1]
  assert all([x.split(' packetbytes ')[0] for x in tr]==[x.split(' packetbytes ')[0] for x in traces[0]] for tr in traces)
  assert traces[2]==traces[3]
  ns=[{f.name for f in d.glob(f'{mode}-*.ppm')} for d in (b,c,o,n)]
  assert all(ns[0]==z for z in ns) and len(ns[0])==num
  changed=total=airframes=0
  for f in sorted(ns[0]):
   u,v,w,z=[img(d/f) for d in (b,c,o,n)]
   assert np.array_equal(w,z),f
   delta=np.any(u!=v,2);support=np.any(u!=w,2)|np.any(v!=z,2)
   assert not (delta&~support).any(),f
   changed+=int(delta.any());total+=int(delta.sum())
   if mode=='winglate':
    row=next(x for x in traces[0] if x.startswith('WINGLATE '+f[len('winglate-'):-4]+' '))
    _,y,z=map(int,re.search(r' root (-?\d+) (-?\d+) (-?\d+)',row).groups())
    if y<0 and 3300<z<6600:assert not delta.any(),f;airframes+=1
  assert (changed,total)==(changes,pixels),(changed,total)
  if mode=='winglate':assert airframes==7
  for bench in ('WINGBENCH ','WINGSTRESS ','WINGLATEBENCH '):
   assert lines(b,bench)==lines(c,bench)
  print(f'PASS {fmt} {mode}: {num} paired frames and all actual packet/state/benchmark lines exact; {changed} material-local changed frames ({total} pixels); both omitted backgrounds exact')
  if airframes:print(f'PASS {fmt}: all {airframes} observed red-airborne route frames byte-identical')
# C180,185,195 development and C190 held-out manual source polygons.
# Source pixels classified R>40,R>1.3G,R>2B; compare relative local palette,
# not exact poses or a global fidelity percentage. Quantiles at 10/25/50/75/90.
refs=[
 (180,25,1,[[48,0,0],[58,0,0],[79,1,0],[107,14,3],[142,41,7]],94,50),
 (185,16,-1,[[45,0,0],[53,0,0],[86,2,0],[120,30,3],[148,73,11]],132,92),
 (195,8,1,[[56,0,0],[79,0,0],[117,3,0],[158,35,4],[191,78,12]],214,190),
 (190,16,1,[[45,0,0],[52,0,0],[66,4,0],[106,27,4],[149,48,9]],139,101)]
for c,pose,side,ref,oldscore,newscore in refs:
 f=f'wingmodel-idle-{pose:02d}.ppm';o=img(a.old_neutral/'build/wingmodel-cue'/f);scores=[]
 for r in (a.baseline,a.current):
  x=img(r/'build/wingmodel-cue'/f);m=np.any(x!=o,2)
  if side>0:m[:,:160]=False
  else:m[:,160:]=False
  v=x[m];v=v[(v[:,0]>40)&(v[:,0]>v[:,1]*1.3)&(v[:,0]>v[:,2]*2)]
  q=np.percentile(v,[10,25,50,75,90],axis=0).astype(int);scores.append(int(np.abs(q-np.array(ref)).sum()))
 assert scores==[oldscore,newscore],(c,scores)
 print(f'PASS C{c} selected local red/gold RGB distance {oldscore}→{newscore}'+(' (held-out)' if c==190 else ''))
for fmt in ('exe','cue'):
 o=(a.baseline/'build'/f'test-{fmt}.log').read_text().splitlines()
 n=(a.current/'build'/f'test-{fmt}.log').read_text().splitlines()
 op=[x for x in o if x.startswith('PASS')];npas=[x for x in n if x.startswith('PASS')]
 assert len(op)==len(npas)==240 and op==npas
 assert [x for x in o if x.startswith('bird ')]==[x for x in n if x.startswith('bird ')]
 print(f'PASS {fmt}: all 240 controls and six bird records exact')
base=a.baseline/'build';now=a.current/'build';names={x.name for x in base.glob('*.ppm')}
assert names=={x.name for x in now.glob('*.ppm')} and len(names)==320
changed=[f for f in sorted(names) if (base/f).read_bytes()!=(now/f).read_bytes()]
assert all(f.startswith('wing-') for f in changed),changed
for name in names:assert (now/'full-exe/build'/name).read_bytes()==(now/'full-cue/build'/name).read_bytes()
pixels=sum(int(np.any(img(base/f)!=img(now/f),2).sum()) for f in changed)
print(f'PASS full suite: 320 frames, {len(changed)} wing-only changed ({pixels} pixels), {320-len(changed)} byte-identical; EXE/CUE exact')
