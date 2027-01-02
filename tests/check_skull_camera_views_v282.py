#!/usr/bin/env python3
"""Check that native full-route reference frames are preserved."""
from pathlib import Path
import sys
a,b=map(Path,sys.argv[1:3])
old={p.name:p for p in a.glob('*.ppm')}; new={p.name:p for p in b.glob('*.ppm')}
assert len(old)==len(new)==322 and old.keys()==new.keys()
changed=[k for k in sorted(old) if old[k].read_bytes()!=new[k].read_bytes()]
print(f'{len(old)} full-route views; {len(changed)} changed: {changed}')
assert not changed
print('PASS all unrelated and ordinary route frames byte-exact.')
