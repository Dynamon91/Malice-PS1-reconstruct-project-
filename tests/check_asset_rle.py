"""Verify four compressed texture assets with the same C decoder used on PS1.
Golden hashes were captured from exact v0.32 arrays before compression.
"""
from pathlib import Path
import tempfile,subprocess,re,hashlib,struct,json
ROOT=Path(__file__).resolve().parents[1]
GOLD=json.loads((ROOT/'tests/asset-rgb555-v032.json').read_text())
with tempfile.TemporaryDirectory() as td:
    t=Path(td)
    entries=[]
    for page,entry in GOLD.items():
        entries.append(f'{{PACKED_TEXTURE({page}_rle),{entry["pixels"]}}}')
    source='''#include <assert.h>
#include <stdio.h>
#include "texture_rle.h"
#include "wing_late_textures.h"
#include "day_health_texture.h"
#include "day_textures.h"
int main(void){
 static uint16_t decoded[256*56+2];
 static const struct {PackedTexture data; size_t length;} pages[]={'''+',\n'.join(entries)+'''};
 for(unsigned i=0;i<sizeof pages/sizeof pages[0];i++){
  decoded[0]=0x1234;decoded[pages[i].length+1]=0x5678;
  assert(texture_unpack(decoded+1,pages[i].length,pages[i].data));
  assert(decoded[0]==0x1234 && decoded[pages[i].length+1]==0x5678);
  for(unsigned j=0;j<pages[i].length;j++){
   uint16_t w=decoded[j+1];putchar(w&255);putchar(w>>8);
  }
 }
 uint16_t bad1[]={0},bad2[]={0x8002},bad3[]={3,4,5},bad4[]={0x8004,0x5555},bad5[]={0x8001,0x1234};
 assert(!texture_unpack(decoded,3,(PackedTexture)PACKED_TEXTURE(bad1)));
 assert(!texture_unpack(decoded,3,(PackedTexture)PACKED_TEXTURE(bad2)));
 assert(!texture_unpack(decoded,3,(PackedTexture)PACKED_TEXTURE(bad3)));
 assert(!texture_unpack(decoded,3,(PackedTexture)PACKED_TEXTURE(bad4)));
 assert(!texture_unpack(decoded,3,(PackedTexture)PACKED_TEXTURE(bad5)));
 return 0;
}'''
    (t/'test.c').write_text(source)
    subprocess.run(['cc','-std=c99','-Wall','-Wextra','-O2','-I'+str(ROOT/'src'),str(t/'test.c'),'-o',str(t/'test')],check=True)
    data=subprocess.check_output([str(t/'test')]); i=0
    for page,entry in GOLD.items():
        n=entry['pixels']*2
        assert hashlib.sha256(data[i:i+n]).hexdigest()==entry['sha256'],page
        i+=n
        print('PASS',page,entry['pixels'],'RGB555 pixels unchanged')
    assert i==len(data)
    print('PASS five malformed/truncated/overflow streams rejected')
