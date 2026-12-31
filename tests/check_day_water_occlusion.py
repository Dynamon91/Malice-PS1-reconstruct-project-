"""Native water/panorama priority regression, from recorded controller orbit.
The numeric manifest describes our own v0.53 and v0.54 frames, not original
game assets. Optional archived native baseline independently verifies the
pixel classification; public tests require no source footage.
"""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from PIL import Image
root=Path(__file__).resolve().parents[1]
# Later verified visual revisions may intentionally overlap these old
# captures. Run the exact historical assertions against the retained
# native archive rather than silently relaxing their thresholds.
capture_root=root/'build'
argv=sys.argv[1:]
if '--capture-root' in argv:
    idx=argv.index('--capture-root')
    capture_root=Path(argv[idx+1])
    del argv[idx:idx+2]
samples=json.loads((root/'tests/day_water_occlusion_baseline.json').read_text())
def rgb(p):
    return np.asarray(Image.open(p).convert('RGB'),dtype=np.uint8)
def sha(x):
    return hashlib.sha256(x.tobytes()).hexdigest()
def warm(a):
    r,g,b=a.astype(np.int16).transpose(2,0,1)
    return (r>g*1.15)&(g>b*1.1)&(r>25)&(r<140)&(b<85)
for fmt in ('exe','cue'):
    changed=restored=0
    for n,v in samples.items():
        name=f'day-horizon-orbit-{n}.ppm'
        b=rgb(capture_root/f'horizon-{fmt}'/name)
        assert b.shape==(240,320,3)
        assert sha(b[120:])==v['lower_rgb_sha'],(fmt,n,'near-water or foreground changed')
        assert sha(b)==v['new_rgb_sha'],(fmt,n,'native orbit changed')
        nw=int(warm(b[:120]).sum())
        assert nw==v['new_warm']
        if argv:
            a=rgb(Path(argv[0])/f'horizon-{fmt}'/name)
            assert sha(a)==v['old_rgb_sha']
            diff=(a!=b).any(2)
            assert not diff[120:].any()
            assert sha(diff[:120].astype(np.uint8))==v['changed_mask_sha']
            assert int(diff.sum())==v['changed']
            r,g,bl=a.astype(np.int16).transpose(2,0,1)
            old_water=(r<48)&(bl>120)&(bl>g)
            assert not (diff&~old_water).any(),(fmt,n,'non-water pixels modified')
            assert int(warm(a[:120]).sum())==v['old_warm']
            assert int((diff[:120]&warm(b[:120])).sum())==nw-v['old_warm']
        changed+=v['changed'];restored+=nw-v['old_warm']
        print(f'PASS {fmt} orbit {n}: {v["changed"]} blue overlay pixels replaced; {nw-v["old_warm"]} warm silhouette pixels restored; all lower 38,400 RGB pixels exact')
    assert changed==62734 and restored==7721
    print(f'PASS {fmt}: {changed:,} corrected upper pixels in ten captures; {restored:,} restored warm pixels; 384,000 lower pixels byte-identical to v0.53')
