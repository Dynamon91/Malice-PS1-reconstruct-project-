"""Lossless native atlas optimization: exact RGB555 words and native execution."""
from pathlib import Path
import argparse,hashlib,re,struct,subprocess,tempfile
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,required=True);p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,required=True);p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--generator',type=Path,default=Path('tools/make_wing_indexed.py'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
b,n=files(a.source_baseline),files(a.source_current)
assert set(n)==set(b) and {k for k in b if b[k]!=n[k]}=={'wing_scene.h','wing_textures.h'}
s=(a.source_baseline/'wing_scene.h').read_text();t=(a.source_current/'wing_scene.h').read_text()
old='RECT r={640,256,128,128};DrawSync(0);LoadImage(&r,(const uint32_t*)wing_atlas_tex);DrawSync(0);wing_page=getTPage(2,0,640,256);'
new='RECT r={640,256,128,64},l={640,320,128,64};dialog_upload_indexed(&r,(IndexedTexture)INDEXED_TEXTURE(wing_atlas_upper));dialog_upload_indexed(&l,(IndexedTexture)INDEXED_TEXTURE(wing_atlas_lower));wing_page=getTPage(2,0,640,256);'
assert s.replace(old,new)==t and a.old_harness.read_bytes()==a.new_harness.read_bytes()
def extract(path,name):
 s=path.read_text();i=s.index(' '+name+'[');j=s.index('};',i)
 return [int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',s[i:j])]
orig=extract(a.source_baseline/'wing_textures.h','wing_atlas_tex')
decoded=[]
for label,expected in [('upper',176),('lower',122)]:
 pal=extract(a.source_current/'wing_textures.h','wing_atlas_'+label+'_palette')
 idx=extract(a.source_current/'wing_textures.h','wing_atlas_'+label+'_indices')
 assert len(pal)==expected and len(idx)==8192 and max(idx)<len(pal)
 decoded.extend(pal[k] for k in idx)
assert orig==decoded and len(decoded)==16384
print('PASS all 16384 original RGB555 words identical, native atlas payload 32768->16980 bytes; 15788 bytes saved')
gen=a.generator.resolve()
with tempfile.TemporaryDirectory() as d:
 d=Path(d);dst=d/'wing_textures.h';dst.write_bytes((a.source_baseline/'wing_textures.h').read_bytes())
 subprocess.run(['python',str(gen),str(dst)],check=True)
 assert dst.read_bytes()==(a.source_current/'wing_textures.h').read_bytes()
 subprocess.run(['python',str(gen),str(dst)],check=True)
 assert dst.read_bytes()==(a.source_current/'wing_textures.h').read_bytes()
 code=d/'test.c';code.write_text(r'''
#include <assert.h>
#include <stdint.h>
#include "texture_indexed.h"
#include "wing_textures.h"
int main(void){
 static uint16_t out[8194];
 const IndexedTexture a=INDEXED_TEXTURE(wing_atlas_upper),b=INDEXED_TEXTURE(wing_atlas_lower);
 out[0]=0xAAAA;out[8193]=0xBBBB;
 for(int k=0;k<2;k++){
  IndexedTexture t=k?b:a;
  assert(texture_unpack_indexed(out+1,8192,t));
  for(int i=0;i<8192;i++)assert(out[i+1]==t.palette[t.indices[i]]);
  assert(out[0]==0xAAAA && out[8193]==0xBBBB);
  assert(!texture_unpack_indexed(out+1,8191,t));
  t.palette_count=0;assert(!texture_unpack_indexed(out+1,8192,t));
  uint8_t idx[]={0,255};uint16_t pal[]={123};IndexedTexture bad={pal,idx,1,2};
  assert(!texture_unpack_indexed(out+1,2,bad));
  assert(out[0]==0xAAAA && out[8193]==0xBBBB);
 }
}
''')
 subprocess.run(['gcc','-std=c99','-O2','-I',str(a.source_current.resolve()),str(code),'-o',str(d/'test')],check=True)
 subprocess.run([str(d/'test')],check=True)
 print('PASS deterministic conversion and real decoder output/bounds/canaries')
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
def exact_frames(b,c,pattern='*.ppm'):
 fs=sorted(b.glob(pattern));assert fs
 assert {f.name for f in fs}=={f.name for f in c.glob(pattern)}
 for f in fs:assert (c/f.name).read_bytes()==f.read_bytes(),f
 return len(fs)
for fmt in ('exe','cue'):
 assert sum(l.startswith('PASS') for l in (a.capture_root/f'test-{fmt}.log').read_text().splitlines())==240
 for mode,tag,num in [('winglate','WINGLATE ',68),('wingmodel','WINGMODEL ',67),('escortpacket','PACKET ',2816),('escortfirstpacket','PACKET ',256),('sandplant','SANDPACKET ',256),('sandrock','SANDROCKPACKET ',256),('sandlight','SANDLIGHTPACKET ',256),('firecorridor','FIREPACKET ',512),('fireleaf','FIRELEAFPACKET ',256),('fireoverhead','FIREOVERHEADPACKET ',256),('mooncorridor','MOONPACKET ',768)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  assert lines(b,tag)==lines(c,tag) and len(lines(c,tag))==num
  assert exact_frames(b,c)>0
  if mode=='winglate':assert lines(b,'WINGLATEBENCH ')==lines(c,'WINGLATEBENCH ')
  if mode=='wingmodel':assert lines(b,'WINGBENCH ')==lines(c,'WINGBENCH ') and lines(b,'WINGSTRESS ')==lines(c,'WINGSTRESS ')
  print(f'PASS {fmt}: {mode} {num} earlier native records and captures exact')
 for m in ['humanexact','humanwalk','moonload','sandrocklate','fireboundary','witchactor','witch-idle','riddlepose']:
  assert exact_frames(a.baseline/f'{m}-{fmt}',a.capture_root/f'{m}-{fmt}')>0
 print(f'PASS {fmt}: current human, witch, riddle scene and other side route images unchanged')
paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.baseline/x.name).is_file());assert len(paths)>=320
diff=[x.name for x in paths if x.read_bytes()!=(a.baseline/x.name).read_bytes()]
assert not diff,diff
print(f'PASS all {len(paths)} matching full-suite frames identical')
