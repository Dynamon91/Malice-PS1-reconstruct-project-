"""Verify native endurance results across EXE and BIN/CUE, not hardware."""
from pathlib import Path
import hashlib,re,sys
b,r=map(Path,sys.argv[1:]);defs=(r/'src/calibration.c').read_text();assert '#define PACKET_LEN (112*1024)' in defs
for p in (b/'src').iterdir():
 if p.is_file():assert p.read_bytes()==(r/'src'/p.name).read_bytes(),p.name
for e in ('exe','bin','cue'):assert (b/'build'/f'malice-calibration.{e}').read_bytes()==(r/'build'/f'malice-calibration.{e}').read_bytes()
print('PASS unchanged game source and independently rebuilt identical EXE/BIN/CUE')
expected=[1,2,5,7,9,13,15,15,13,9,7,5,2,1];total=frames=peak=polys=0;returns=0
for seed in ('0x75bcd15','0x2468ace1','0x9e3779b9'):
 lines=[]
 for fmt in ('exe','cue'):
  x=(r/'build'/f'endurance-v233-final-{seed}-{fmt}'/'trace.log').read_text().splitlines();a=[l for l in x if l.startswith(('STRESS ','PASS STRESS '))];lines.append(a)
  ent=[l for l in a if l.startswith('STRESS enter ')];out=[l for l in a if l.startswith('STRESS exit ')];assert len(ent)==len(out)==14
  assert [int(re.search(r' area (\d+)',l)[1])for l in ent]==expected
  assert all(re.search(r'overflow 0 drops 0$',l) for l in out)
  assert all(int(re.search(r'updates (\d+)',l)[1])>=500 for l in out)
  p=[l for l in a if l.startswith('PASS STRESS ')];assert len(p)==1 and p[0].endswith('no GPU errors or watchdog timeout')
  m=re.search(r'seed (\d+) 14 area entries incl re-entry, (\d+) actual updates, (\d+) requested VBlanks, (\d+) video frames, peakbytes (\d+) maxpoly (\d+)',p[0]);assert m and int(m[1])==int(seed,16)
  assert int(m[2])>=14000 and int(m[4])>=int(m[2]) and int(m[5])<=112*1024
  if fmt=='exe':total+=int(m[2]);frames+=int(m[3]);peak=max(peak,int(m[5]));polys=max(polys,int(m[6]));returns+=sum(l.startswith('STRESS continue-exit ')for l in a)
  print(fmt,p[0])
 assert lines[0]==lines[1],seed
print(f'PASS per format: 42 real area entries, {total} actual game updates, {frames} VBlanks, peak packet storage {peak}/{112*1024} bytes, peak polygons {polys}; normal Continue handled {returns} times. All seed traces identical across formats. No hardware test.')
