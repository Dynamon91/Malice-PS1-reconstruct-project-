"""Visual obstruction checks of the isolated near-trunk route."""
from pathlib import Path
from PIL import Image
import numpy as np
root=Path(__file__).resolve().parents[1]
for fmt in ('exe','cue'):
    a=np.asarray(Image.open(root/f'build/camera-{fmt}/day-camera-approach.ppm').convert('RGB').crop((135,120,190,183)),dtype=np.int16)
    r,g,b=a.transpose(2,0,1)
    blue=int(((b>r*2)&(b>g*1.3)&(b>65)).sum())
    gray=int(((r>60)&(abs(r-g)<20)&(abs(g-b)<20)).sum())
    # v0.49 fixed same screen rectangle: 25 blue, 391 gray.
    # Camera angle changes, so these are visibility checks, not pose scores.
    assert blue>=110 and gray>=550,(fmt,blue,gray)
    print(f'PASS {fmt} visible blue footwear/lower body {25} -> {blue}; Bat gray pixels {391} -> {gray}')
