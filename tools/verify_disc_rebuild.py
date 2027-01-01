"""Verify clean rebuild of a mkpsxiso 2.03 single-data-track disc.
The ISO directory/PVD timestamps and their dependent EDC/ECC vary by build time.
All other bytes must agree; the exact EXE and CUE must also agree.
"""

if not __debug__:
    raise SystemExit("Verification requires Python assertions; remove -O and PYTHONOPTIMIZE.")

from pathlib import Path
import sys
a,b=map(Path,sys.argv[1:3])
for ext in ('exe','cue'):
    assert (a/f'malice-calibration.{ext}').read_bytes()==(b/f'malice-calibration.{ext}').read_bytes(),ext
    print(f'PASS clean rebuilt {ext.upper()} byte-identical')
p=(a/'malice-calibration.bin').read_bytes()
q=(b/'malice-calibration.bin').read_bytes()
assert len(p)==len(q) and len(p)%2352==0
# mkpsxiso emits PVD sector 16 and (in this fixed volume layout) root directory
# sector 22. Offsets below cover *only* timestamp fields (raw Mode 2 Form 1).
ts={16:set(range(198,205))|set(range(837,854)),22:set(range(42,49))|set(range(90,97))|set(range(138,145))}
changed=[]
for sector in range(len(p)//2352):
    x=p[sector*2352:(sector+1)*2352];y=q[sector*2352:(sector+1)*2352]
    if x==y:continue
    assert sector in ts,sector
    diff={i for i in range(2072) if x[i]!=y[i]}
    assert diff and diff<=ts[sector],(sector,diff)
    changed.append(sector)
print(f'PASS {len(p)//2352} matching disc sectors outside timestamp fields and dependent EDC/ECC; changed metadata sectors: {changed}')
