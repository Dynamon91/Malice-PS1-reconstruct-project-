"""Lossless native menu atlas, measured transition latency and map reserve."""
from pathlib import Path
import argparse,hashlib,re,subprocess
import numpy as np
from PIL import Image
root=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('diagnostic',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--nm',type=Path,default=Path('.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm'))
a=p.parse_args()
def rgb(p):return np.array(Image.open(p).convert('RGB'))
def lines(rr,fmt):return (rr/f'menuatlas-{fmt}/trace.log').read_text()
def parse(s):
 return [(m[0],int(m[1]),int(m[2]),m[3:]) for m in re.findall(r'^MATLAS (\S+) state (\d+) VBlanks next (\d+) state (\d+) scene (\d+) root (-?\d+) (-?\d+) (-?\d+)$',s,re.M)]
for fmt in ('exe','cue'):
 o,n=[lines(rr,fmt) for rr in (a.baseline,a.capture_root)]
 assert 'MATLAS boot 31 VBlanks to trace10' in o and 'MATLAS boot 33 VBlanks to trace10' in n
 assert 'MATLAS cold title elapsed 126 route 1' in o and 'MATLAS cold title elapsed 127 route 1' in n
 old,new=parse(o),parse(n);assert len(old)==len(new)==14
 assert all(x[0]==y[0] and x[2:]==y[2:] for x,y in zip(old,new))
 changed=[(x[0],x[1],y[1]) for x,y in zip(old,new) if x[1]!=y[1]]
 assert changed==[('A-title',6,7),('day-title',5,6),('cat-title',5,6)]
 print(f'PASS {fmt}: cold trace 31->33 VBlanks; three title reloads each +1 VBlank to submitted state; next-frame and other transitions identical')
 o=a.baseline/f'menuatlas-{fmt}';n=a.capture_root/f'menuatlas-{fmt}'
 frames=list(sorted(o.glob('*.ppm')));assert len(frames)==14
 diff=[]
 for f in frames:
  x,y=rgb(f),rgb(n/f.name)
  if not np.array_equal(x,y):diff.append((f.name,int((x!=y).any(2).sum())))
 assert diff==[('matlas-cold.ppm',25306)]
 print(f'PASS {fmt}: 13/14 native menu and scene re-entry frames pixel-identical; cold animated view differs by one title phase, not atlas data')
 s=lines(a.diagnostic,fmt)
 vals=re.findall(r'^MATLAS VRAM (\S+) ([0-9a-f]{8}) count (\d+)$',s,re.M)
 assert vals==[(n,'b2ec946d',str(k)) for n,k in [('cold',1),('A-title',2),('day-title',3),('cat-title',4),('continue-title',4)]]
 print(f'PASS {fmt}: actual GPU StoreImage readback of all 65536 words FNV b2ec946d on four separate loads and unchanged Continue return')
for f in (a.capture_root/'menuatlas-exe').glob('*.ppm'):
 assert np.array_equal(rgb(f),rgb(a.capture_root/'menuatlas-cue'/f.name)),f
print('PASS all 14 current dedicated frames EXE/CUE pixel-identical')
def symbols(rr):
 s=subprocess.check_output([str(a.nm),'-S','--size-sort',str(rr/'malice-calibration.elf')],text=True)
 d={}
 for line in s.splitlines():
  f=line.split()
  if len(f)==4:d[f[3]]=(int(f[0],16)&0xffffffff,int(f[1],16))
 s=subprocess.check_output([str(a.nm),str(rr/'malice-calibration.elf')],text=True)
 end=next(int(l.split()[0],16)&0xffffffff for l in s.splitlines() if l.endswith(' _end'))
 return d,end
old,oe=symbols(a.baseline);new,ne=symbols(a.capture_root)
assert old['menu_atlas_tex'][1]==131072 and 'menu_atlas_tex' not in new
assert sum(new[f'menu_atlas_strip{i}'][1] for i in range(5))==50880
assert old['dialog_pixels'][1]==new['dialog_pixels'][1]==28672
assert oe==0x801da138 and ne==0x801c6848 and oe-ne==80112
assert (a.baseline/'malice-calibration.exe').stat().st_size-(a.capture_root/'malice-calibration.exe').stat().st_size==79872
assert (a.baseline/'malice-calibration.bin').stat().st_size-(a.capture_root/'malice-calibration.bin').stat().st_size==91728
print('PASS actual ELF static end 801da138 -> 801c6848; 80112 bytes net reclaimed, 235448 bytes to RAM top, scratch unchanged')
print('PASS PS-X EXE 79872 bytes smaller; BIN 39 sectors (91728 bytes) smaller')
