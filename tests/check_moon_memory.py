"""Lossless native moon atlas storage and real cold/re-entry checks."""
from pathlib import Path
import argparse,hashlib,re,struct,subprocess,tempfile,shutil
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path)
p.add_argument('load_baseline',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v107/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v107/fire-overhead-prep/refined/tests/psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--generators',type=Path,default=Path('tools'))
p.add_argument('--baseline-full',type=Path)
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'moon_textures.h','moon_scene.h'}
s=(a.source_baseline/'moon_scene.h').read_text();n=(a.source_current/'moon_scene.h').read_text()
assert n==s.replace('RECT r={640,256,128,192};DrawSync(0);LoadImage(&r,(const uint32_t*)moon_atlas_tex);DrawSync(0);','RECT r0={640,256,128,64},r1={640,320,128,64},r2={640,384,128,64};\n dialog_upload_indexed(&r0,(IndexedTexture)INDEXED_TEXTURE(moon_atlas_stone));\n dialog_upload_indexed(&r1,(IndexedTexture)INDEXED_TEXTURE(moon_atlas_cloud));\n dialog_upload(&r2,(PackedTexture)PACKED_TEXTURE(moon_atlas_celestial_rle));')
h=a.old_harness.read_text();q=a.new_harness.read_text();start=' if(argc>4&&!strcmp(argv[4],"moonload")){';end=' if(argc>4&&!strcmp(argv[4],"menuatlas")){'
assert q.count(start)==1 and q[:q.index(start)]==h[:h.index(end)] and q[q.index(end):]==h[h.index(end):]
print('PASS only exact atlas storage/upload and optional actual load harness change; gameplay/geometry/VRAM destinations unchanged')
def words(s):return [int(w,16) for w in re.findall(r'0x[0-9a-f]{4}',s)]
old=words((a.source_baseline/'moon_textures.h').read_text())
s=(a.source_current/'moon_textures.h').read_text()
assert len(old)==24576
sizes=[]
for k,m in enumerate(['moon_atlas_stone','moon_atlas_cloud']):
 paltext,indtext=s.split(m+'_palette',1)[1].split(m+'_indices',1)
 pal=words(paltext);ind=[int(w,16) for w in re.findall(r'0x[0-9a-f]{2}',indtext.split('};',1)[0])]
 assert len(pal)<=256 and len(ind)==8192 and [pal[i] for i in ind]==old[k*8192:(k+1)*8192]
 sizes.append(2*len(pal)+len(ind))
 print(f'PASS indexed strip {k}: {len(pal)} unique, exact 8192 words')
r=words(s.split('moon_atlas_celestial_rle',1)[1]);i=0;decoded=[]
while i<len(r):
 packet=r[i];i+=1;n=packet&0x7fff;assert n and len(decoded)+n<=8192
 if packet&0x8000:decoded.extend([r[i]]*n);i+=1
 else:decoded.extend(r[i:i+n]);i+=n
assert i==len(r) and decoded==old[16384:]
sizes.append(2*len(r))
print(f'PASS celestial RLE exact 8192 words; total saved {49152-sum(sizes)} bytes; SHA256 {hashlib.sha256(struct.pack("<24576H",*old)).hexdigest()}')
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir();(d/'build').mkdir()
 for name in ['make_moon_textures.py','pack_indexed.py','pack_texture.py']:shutil.copy(a.generators/name,d/name)
 subprocess.run(['python',str(d/'make_moon_textures.py')],cwd=d,check=True)
 assert (d/'src/moon_textures.h').read_bytes()==(a.source_current/'moon_textures.h').read_bytes()
print('PASS independent generator exact')
def lines(p,tag):return [l for l in (p/'trace.log').read_text().splitlines() if l.startswith(tag)]
def exact_frames(b,c,pattern='*.ppm'):
 fs=sorted(b.glob(pattern));assert fs
 assert {f.name for f in fs}=={f.name for f in c.glob(pattern)}
 for f in fs:assert (c/f.name).read_bytes()==f.read_bytes(),f
 return len(fs)
for fmt in ('exe','cue'):
 b=a.load_baseline/f'moonload-{fmt}';c=a.capture_root/f'moonload-{fmt}'
 assert exact_frames(b,c)==9
 old=lines(b,'MOONLOAD ');new=lines(c,'MOONLOAD ');assert len(old)==len(new)==3
 for o,n in zip(old,new):
  os=o.split();ns=n.split();assert os[:3]==ns[:3] and os[4:]==ns[4:]
  assert int(ns[3])<=int(os[3])+1
  print(f'PASS {fmt} {ns[1]} transition {os[3]} -> {ns[3]} VBlanks, next {os[6]} -> {ns[6]}')
 assert lines(b,'MOONPHASE ')==lines(c,'MOONPHASE ') and len(lines(c,'MOONPHASE '))==6
 print(f'PASS {fmt}: all nine actual transition/phase captures and six phase ticks identical')
 assert sum(l.startswith('PASS') for l in (a.capture_root/f'test-{fmt}.log').read_text().splitlines())==240
 for m,tag in [('escortpacket','PACKET '),('escortfirstpacket','PACKET '),('sandplant','SANDPACKET '),('sandrock','SANDROCKPACKET '),('sandlight','SANDLIGHTPACKET '),('firecorridor','FIREPACKET '),('fireleaf','FIRELEAFPACKET '),('fireoverhead','FIREOVERHEADPACKET ')]:
  b=a.baseline/f'{m}-{fmt}';c=a.capture_root/f'{m}-{fmt}'
  if not b.exists():continue
  count=exact_frames(b,c);old=lines(b,tag);new=lines(c,tag);assert old==new
  print(f'PASS {fmt}: prior {m} {count} captures, {len(new)} matched counters')
if a.baseline_full:
 paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.baseline_full/x.name).is_file());assert len(paths)>100
 diff=[x.name for x in paths if x.read_bytes()!=(a.baseline_full/x.name).read_bytes()];assert not diff,diff
 print(f'PASS {len(paths)} matching full-suite native captures byte-identical across all areas')
