"""Pack a reproducible PS1 disc with the pinned mkpsxiso v2.03.

The canonical UTC timestamp is metadata only. Copy the executable and
boot config; never modify timestamps of source or compiled executable.
"""
from pathlib import Path
import datetime,os,shutil,subprocess,sys
if len(sys.argv)!=2:raise SystemExit("usage: build_disc_reproducible.py path/to/mkpsxiso")
tool=Path(sys.argv[1]).resolve()
root=Path(__file__).resolve().parents[1]
src=root/'build'/'disc-inputs';src.mkdir(parents=True,exist_ok=True)
stamp=int(datetime.datetime(2026,12,30,14,22,6,tzinfo=datetime.timezone.utc).timestamp())
for original,name in ((root/'src'/'SYSTEM.CNF','SYSTEM.CNF'),(root/'build'/'malice-calibration.exe','malice-calibration.exe')):
 target=src/name
 shutil.copyfile(original,target)
 os.utime(target,(stamp,stamp))
subprocess.run([str(tool),'-y','disc.xml'],cwd=root,env={**os.environ,'TZ':'UTC'},check=True)
