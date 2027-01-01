"""Read-only retail 2 MiB layout gate; no stack/runtime-margin claim."""

if not __debug__:
    raise SystemExit("Verification requires Python assertions; remove -O and PYTHONOPTIMIZE.")

from pathlib import Path
import argparse,struct,re
p=argparse.ArgumentParser();p.add_argument('roots',nargs='+',type=Path);a=p.parse_args()
RAM_START=0x80000000;RAM_END=0x80200000
def le32(b,o):return struct.unpack_from('<I',b,o)[0]
def check_range(start,size,tag):
 assert RAM_START<=start<RAM_END and 0<=size<=RAM_END-start,(tag,hex(start),size)
 return start+size
def iso_payload(raw,lba,size):
 out=bytearray()
 for i in range((size+2047)//2048):
  s=raw[(lba+i)*2352:(lba+i+1)*2352]
  assert len(s)==2352 and s[15]==2 and not s[18]&0x20
  out.extend(s[24:2072])
 return bytes(out[:size])
def rec(d,i):
 n=d[i];assert n>=34 and i+n<=len(d)
 q=d[i:i+n];name=q[33:33+q[32]]
 extent,size=le32(q,2),le32(q,10)
 assert struct.unpack_from('>I',q,6)[0]==extent and struct.unpack_from('>I',q,14)[0]==size
 return n,name,extent,size
for root in a.roots:
 elf=(root/'malice-calibration.elf').read_bytes();exe=(root/'malice-calibration.exe').read_bytes();raw=(root/'malice-calibration.bin').read_bytes()
 assert elf[:6]==b'\x7fELF\x01\x01' and exe[:8]==b'PS-X EXE' and len(raw)%2352==0
 h=struct.unpack_from('<16sHHIIIIIHHHHHH',elf);entry,phoff,shoff=h[4:7];phsize,phnum,shsize,shnum=h[9:13]
 assert phsize>=32 and shsize>=40
 alloc=[];loads=[]
 for i in range(shnum):
  row=struct.unpack_from('<10I',elf,shoff+i*shsize)
  if row[2]&2 and row[5]:alloc.append(check_range(row[3],row[5],'ELF SHF_ALLOC'))
 for i in range(phnum):
  row=struct.unpack_from('<8I',elf,phoff+i*phsize)
  if row[0]==1:
   assert row[4]<=row[5] and row[1]+row[4]<=len(elf)
   loads.append(check_range(row[2],row[5],'ELF PT_LOAD mem'))
   check_range(row[3],row[5],'ELF physical load')
 assert alloc and loads and max(alloc)<=max(loads)
 pc,gp,addr,size,_,_,bss,bss_size,sp,spoff=struct.unpack_from('<10I',exe,0x10)
 assert pc==entry and addr<=pc<addr+size and size%2048==0 and len(exe)==2048+size
 load_end=check_range(addr,size,'PS-X EXE padded load')
 if bss_size:check_range(bss,bss_size,'PS-X EXE header BSS')
 if sp:check_range(sp+spoff,1,'PS-X EXE requested stack')
 pvd=iso_payload(raw,16,2048);assert pvd[:7]==b'\x01CD001\x01'
 _,_,lba,length=rec(pvd,156);directory=iso_payload(raw,lba,length)
 files={};i=0
 while i<len(directory):
  if not directory[i]:i=(i//2048+1)*2048;continue
  n,name,lba,length=rec(directory,i);files[name]=(lba,length);i+=n
 cnf=iso_payload(raw,*files[b'SYSTEM.CNF;1']);assert iso_payload(raw,*files[b'MALICE.EXE;1'])==exe
 match=re.search(rb'^STACK\s*=\s*([0-9A-Fa-f]+)',cnf,re.M);assert match
 disc_sp=int(match.group(1),16);check_range(disc_sp,1,'disc requested stack')
 high=max(max(alloc),max(loads),load_end)
 assert high<disc_sp
 print(root)
 print(f'PASS retail alloc/load: ELF highest allocated {max(alloc):08x}; PT_LOAD end {max(loads):08x}; EXE padded end {load_end:08x}; exact EXE embedded in BIN')
 print(f'PASS boot metadata: entry {entry:08x}; EXE stack fields {sp:08x}/{spoff:08x}; disc STACK {disc_sp:08x}; geometric gap {disc_sp-high} bytes (not runtime free memory)')
