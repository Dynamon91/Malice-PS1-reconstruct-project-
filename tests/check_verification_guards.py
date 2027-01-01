"""Regression: optimized Python cannot silently skip critical verification."""
from pathlib import Path
import tempfile, subprocess, os, sys
ROOT=Path(__file__).resolve().parents[1]
message="Verification requires Python assertions; remove -O and PYTHONOPTIMIZE."
scripts=['tools/verify_disc_rebuild.py','tools/verify_retail_ram.py','tests/check_dialog_rle.py','tests/check_cat_ground_indexed_v167.py','tests/check_wing_fold_v168.py']
with tempfile.TemporaryDirectory() as td:
 a,b=Path(td)/'a',Path(td)/'b'
 for d in (a,b):
  d.mkdir();(d/'malice-calibration.bin').write_bytes(bytes(2352))
 env=os.environ.copy();env.pop('PYTHONOPTIMIZE',None)
 for file in scripts:
  for flag,environment in ((['-O'],env),([],dict(env,PYTHONOPTIMIZE='1'))):
   run=subprocess.run([sys.executable,*flag,str(ROOT/file),str(a),str(b)],env=environment,capture_output=True,text=True)
   if run.returncode==0 or run.stdout or run.stderr.strip()!=message:
    raise RuntimeError(f'{file}: verification did not fail closed: {run}')
   print('PASS optimized verification refused:',file, '-O' if flag else 'PYTHONOPTIMIZE=1')
 # Two equal one-sector images do not constitute a valid build without EXE/CUE.
 run=subprocess.run([sys.executable,str(ROOT/scripts[0]),str(a),str(b)],env=env,capture_output=True,text=True)
 if run.returncode==0 or 'PASS' in run.stdout:
  raise RuntimeError('normal verification accepted missing EXE/CUE')
 print('PASS incomplete build rejected normally')
