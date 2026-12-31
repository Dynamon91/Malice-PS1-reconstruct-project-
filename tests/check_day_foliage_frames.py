"""Native silhouette and foliage regression, not a source geometry match."""
from pathlib import Path
from collections import deque
from PIL import Image
import numpy as np
import sys,hashlib
root=Path(__file__).resolve().parents[1]
# Preserve the exact old v0.49 tests for the archived comparison. New
# native captures have a deliberately different root grade and camera.
historical=len(sys.argv)>1 and sys.argv[1]!='--v051'
prior051=len(sys.argv)>2 and sys.argv[1]=='--v051'
frames=Path(sys.argv[2]) if prior051 else Path(sys.argv[1]) if historical else root/'build'
def patch(name,box):
    return np.asarray(Image.open(frames/f'{name}.ppm').convert('RGB').crop(box),dtype=np.int16)
def largest(mask):
    seen=np.zeros(mask.shape,dtype=bool);big=[]
    for y,x in np.argwhere(mask):
        if seen[y,x]:continue
        queue=deque([(int(y),int(x))]);seen[y,x]=True;pts=[]
        while queue:
            yy,xx=queue.popleft();pts.append((yy,xx))
            for y2,x2 in ((yy-1,xx),(yy+1,xx),(yy,xx-1),(yy,xx+1)):
                if 0<=y2<mask.shape[0] and 0<=x2<mask.shape[1] and mask[y2,x2] and not seen[y2,x2]:
                    seen[y2,x2]=True;queue.append((y2,x2))
        if len(pts)>len(big):big=pts
    selected=np.zeros(mask.shape,dtype=np.uint8)
    for yy,xx in big:selected[yy,xx]=1
    return len(big),selected
# Fixed lower-trunk regions. Olive bark threshold excludes the grass.
old_roots=[
 ('day-initial',(0,65,125,120),4116,4400),
 ('day-gem',(15,70,130,220),11281,13000),
]
new_roots=[
 # Initial framing unchanged; lower roots intentionally grade down so that
 # they do not rise into Alice outside the established collision radius.
 ('day-initial',(0,65,125,120),4116,4300),
 # New camera angle sees a different portion of the continuous root.
 ('day-gem',(0,65,125,120),None,3900),
]
for name,box,baseline,minimum in (old_roots if historical else new_roots):
    r,g,b=patch(name,box).transpose(2,0,1)
    mask=(r>32)&(g>30)&(r>2*b)&(g>2*b)&(r<150)
    total=int(mask.sum());connected,component=largest(mask)
    assert (baseline is None or connected>baseline) and connected>=minimum,(name,total,connected)
    if historical or prior051:
        assert connected*1000>=total*(995 if historical else 999),(name,total,connected)
    else:
        # The v0.52 painted background adds five disconnected warm
        # pixels in the gem rectangle; they are not trunk bark. Prove
        # actual connected trunk coverage EXACTLY equal to the v0.51
        # foreground component, a stronger invariant than the ratio.
        expected={'day-initial':'b1066f7929abb05ce411da3f18be79740a21271d4ae90ae5571dd06d86e3165d',
                  'day-gem':'cf8e91e104bfaa4090a5eb51179b329d6033eea47047e6ec8c7f272d0fd619c6'}
        assert hashlib.sha256(component.tobytes()).hexdigest()==expected[name],(name,total,connected)
    print(f'PASS {name}: connected lower bark pixels {str(baseline)+" -> " if baseline is not None else "(new viewpoint) "}{connected}; {connected}/{total} in one component'+('' if historical or prior051 else '; exact v0.51 foreground mask'))
# Teal blade colour presence in two fixed bank sections, avoiding Alice and HUD.
old_leaves=[
 ('day-initial',(226,100,286,145),658,950),
 ('day-gem',(204,92,278,135),885,980),
]
new_leaves=[
 ('day-initial',(226,100,286,145),658,950),
 # Camera exposes a near-trunk group that was behind the old view's root.
 ('day-gem',(40,160,135,220),None,320),
]
for name,box,baseline,minimum in (old_leaves if historical else new_leaves):
    r,g,b=patch(name,box).transpose(2,0,1)
    count=int(((g>39)&(b>=16)&(g>b*1.35)&(b>=r*.85)&(r<100)).sum())
    assert (baseline is None or count>baseline) and count>=minimum,(name,count)
    print(f'PASS {name}: selected bank teal/green pixels {str(baseline)+" -> " if baseline is not None else "(new viewpoint) "}{count}')

if not historical:
    # Render shell: the only elevated rings must stay inside the 308-unit
    # established collision radius. Root tips beyond it are at ground level.
    import re
    scene=(root/'src/day_scene.h').read_text()
    assert 'static const short ys[]={0,-10,-86,-235,-700,-1500};' in scene
    m=re.search(r'static const short flare\[N\]=\{([^}]*)\}',scene)
    assert m and max(map(int,m.group(1).split(',')))<=308
    assert 'j==1?310:j==2?flare[i]' in scene
    print('PASS root grade: only shallow 0..10-unit decorative outer shell; elevated flare within collision radius')
