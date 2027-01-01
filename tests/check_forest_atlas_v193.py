"""Lossless native forest and title atlases, GPU readback and regressions."""
from pathlib import Path
import tempfile,subprocess,re,sys,hashlib,struct
old,new,clean,diagold,diagnew=map(Path,sys.argv[1:6])
def sources(p):return {f.name:hashlib.sha256(f.read_bytes()).digest() for f in (p/'src').iterdir() if f.is_file()}
a,b=map(sources,(old,new));assert a.keys()==b.keys()
assert {n for n in a if a[n]!=b[n]}=={'forest_textures.h','title_world_texture.h','menu_scene.h','calibration.c'}
a,b=[(p/'src/menu_scene.h').read_text() for p in (old,new)]
assert a.replace('LoadImage(&t,(const uint32_t*)title_world_tex);DrawSync(0);','dialog_upload_indexed_strips(&t,(IndexedTexture)INDEXED_TEXTURE(title_world_tex));').replace('DrawSync(0);LoadImage(&r,(const uint32_t*)forest_ground_tex);DrawSync(0);','dialog_upload_indexed_strips(&r,(IndexedTexture)INDEXED_TEXTURE(forest_ground_tex));')==b
a,b=[(p/'src/calibration.c').read_text() for p in (old,new)]
assert a.replace('LoadImage(&g,(const uint32_t*)forest_ground_tex);DrawSync(0);','dialog_upload_indexed_strips(&g,(IndexedTexture)INDEXED_TEXTURE(forest_ground_tex));')==b
print('PASS only exact atlas encoding and three upload calls changed; existing staging buffer reused')
def arr(s,name):
 m=re.search(r'static const uint(?:8|16)_t '+name+r'\[(\d+)\][^{]*\{(.*?)\};',s,re.S);assert m,name
 values=[int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',m.group(2))];assert len(values)==int(m.group(1)),name
 return values
hashes={};rawbytes=packedbytes=0
for f,name,count,pals in [('forest_textures.h','forest_ground_tex',65536,183),('title_world_texture.h','title_world_tex',24576,142)]:
 a,b=[(p/'src'/f).read_text() for p in (old,new)]
 w=arr(a,name);pal=arr(b,name+'_palette');idx=arr(b,name+'_indices')
 assert len(w)==len(idx)==count and len(pal)==pals and w==[pal[x] for x in idx]
 raw=struct.pack('<'+'H'*len(w),*w);h=2166136261
 for x in raw:h=((h^x)*16777619)&0xffffffff
 hashes[name]=f'{h:08x}';rawbytes+=len(raw);packedbytes+=len(idx)+2*len(pal)
 print('PASS',name,count,'exact RGB555 words',hashlib.sha256(raw).hexdigest(),'FNV',hashes[name])
assert hashes=={'forest_ground_tex':'ae1a934f','title_world_tex':'75a8e429'}
assert (rawbytes,packedbytes)==(180224,90762)
with tempfile.TemporaryDirectory() as d:
 subprocess.run(['python',str(new/'tools/pack_forest_title_lossless.py'),str(old/'src'),d],check=True)
 for f in ('forest_textures.h','title_world_texture.h'):assert (Path(d)/f).read_bytes()==(new/'src'/f).read_bytes()
print('PASS independent lossless regeneration; 90,112 words and 89,462 raw asset bytes saved')
def lines(p,tag):return [l for l in (p/'trace.log').read_text().splitlines() if l.startswith(tag)]
def exact(a,b,count):
 f={p.name for p in (a/'build').glob('*.ppm')};assert len(f)==count and f=={p.name for p in (b/'build').glob('*.ppm')}
 assert all((a/'build'/x).read_bytes()==(b/'build'/x).read_bytes() for x in f)
for fmt in ('exe','cue'):
 for d in (diagold,diagnew):
  p=d/'build'/f'forestatlas-{fmt}'
  v=lines(p,'MATLAS VRAM ')
  assert len(v)==7 and all('forest ae1a934f' in t and 'title 75a8e429' in t and t.count('bad 0')==2 for t in v),v
  assert 'forest ae1a934f count 3 bad 0 title 75a8e429 count 4 bad 0' in v[-1],v[-1]
 print(fmt,'PASS actual GPU readback 3×65,536 forest and 4×24,576 title words per guest; zero mismatches, unchanged hashes')
 a,b=[p/'build'/f'forestatlas0-{fmt}' for p in (old,new)]
 x,y=[lines(p,'MATLAS ') for p in (a,b)]
 changes=[(u,v) for u,v in zip(x,y) if u!=v]
 expected=[('boot 33','boot 36'),('selector-A state 4','selector-A state 6'),('A-title state 7','A-title state 8'),('day-title state 6','day-title state 7'),('cat-title state 6','cat-title state 7'),('A-reentry state 6','A-reentry state 8')]
 assert len(x)==len(y) and len(changes)==6
 for (u,v),(s,t) in zip(changes,expected):assert s in u and u.replace(s,t)==v,(u,v)
 exact(a,b,14);print(fmt,'PASS all 14 menu/forest restore views exact; only load timing 1–3 VBlanks changed (about 17–50 ms at 60 Hz)')
 a=old/'build'/f'full4-{fmt}';b=new/'build'/f'full0-{fmt}'
 x,y=[lines(p,('PASS','bird ','FLY ')) for p in (a,b)]
 assert len(x)==len(y)==255 and sum(l.startswith('PASS') for l in y)==240
 for u,v in zip(x,y):
  if u!=v:assert u.startswith('PASS boot after ') and re.sub(r'after \d+ emu','after N emu',u)==re.sub(r'after \d+ emu','after N emu',v),(u,v)
 exact(a,b,320)
 print(fmt,'PASS 240 controls, all six bird and nine mounted flyer records; 320 ordinary native views byte-identical')
 a,b=[p/'build'/f'invite-orbit4-{fmt}' for p in (old,new)]
 x,y=[lines(p,('CAP ','FLIGHT ')) for p in (a,b)];assert len(x)==495 and x==y
 exact(a,b,386);print(fmt,'PASS 495 cap/flight records and 386 actual views exact')
for mode in ('forestatlas0','full0','invite-orbit4'):
 a,b=[new/'build'/f'{mode}-{f}' for f in ('exe','cue')]
 exact(a,b,{'forestatlas0':14,'full0':320,'invite-orbit4':386}[mode])
for fmt in ('exe','bin','cue'):
 a,b=[(p/'build'/f'malice-calibration.{fmt}').read_bytes() for p in (new,clean)]
 assert a==b
print('PASS complete clean EXE/BIN/CUE byte identical; EXE/CUE all native images exact')
assert 'geometric gap 37012 bytes' in (old/'build/verify-retail.log').read_text()
assert 'geometric gap 126356 bytes' in (new/'build/verify-retail.log').read_text()
print('PASS linked geometric gap 37,012 -> 126,356 bytes (+89,344); not runtime free memory')
