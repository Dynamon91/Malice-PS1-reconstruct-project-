"""Decode the packed menu using the actual native C decoder and check every word."""
from pathlib import Path
import argparse,hashlib,struct,subprocess,tempfile,sys,re
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'tools'))
from menu_atlas_pack import raw_atlas,write_menu_atlas,MENU_ROWS
p=argparse.ArgumentParser();p.add_argument('old_header',type=Path);a=p.parse_args()
raw,macros=raw_atlas(a.old_header.read_text())
header=(root/'src/menu_textures.h').read_text()
assert header[header.index('#define UI_HEADER'):]==macros
import io
s=io.StringIO();write_menu_atlas(s,raw);s.write(macros)
assert s.getvalue()==header
print('PASS exact deterministic strip generation and every original UI UV macro')
want=[4483,5728,5508,5682,4039]
sizes=[int(re.search(fr'menu_atlas_strip{i}\[(\d+)\]',header).group(1)) for i in range(5)]
assert sizes==want and (65536-sum(sizes))*2==80192
print('PASS packed strip words',sizes,'payload saving',80192,'bytes')
code=r'''
#include <stdio.h>
#include <stdint.h>
#include <stddef.h>
#include <assert.h>
#include "texture_rle.h"
#include "menu_textures.h"
static uint16_t store[14336+4];
int main(void){
 int y=256;
 for(int i=0;i<5;i++){
  size_t n=256u*menu_atlas_rows[i];
  assert(n<=14336&&y+menu_atlas_rows[i]<=512);
  for(unsigned j=0;j<14340;j++)store[j]=0x1234;
  assert(texture_unpack(store+2,n,menu_atlas_strips[i]));
  assert(store[0]==0x1234&&store[1]==0x1234);
  for(size_t j=n+2;j<14340;j++)assert(store[j]==0x1234);
  assert(fwrite(store+2,2,n,stdout)==n);
  y+=menu_atlas_rows[i];
 }
 assert(y==512);
 return 0;
}
'''
with tempfile.TemporaryDirectory() as td:
 t=Path(td);(t/'test.c').write_text(code)
 subprocess.run(['cc','-std=c99','-Wall','-Wextra','-O2','-I'+str(root/'src'),str(t/'test.c'),'-o',str(t/'test')],check=True)
 data=subprocess.check_output([str(t/'test')])
gold=struct.pack('<'+'H'*len(raw),*raw)
assert data==gold
offset=0
for i,rows in enumerate(MENU_ROWS):
 n=rows*256*2
 print(f'PASS strip {i+1} {rows} rows VRAM y={256+offset//512}: {hashlib.sha256(data[offset:offset+n]).hexdigest()}')
 offset+=n
assert offset==131072
print('PASS all 65536 VRAM words exact including bit15, guard words intact, gap-free rows 256..511; SHA256',hashlib.sha256(data).hexdigest())

h=2166136261
for byte in data:h=((h^byte)*16777619)&0xffffffff
assert h==0xb2ec946d
print('PASS original raw and decoded FNV32 b2ec946d, independently matching GPU readback')
