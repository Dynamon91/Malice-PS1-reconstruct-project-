"""Lossless palette, native scrolling viewport and motif checks.

The palette and silhouette checks compare documented visual motifs, not
an aggregate original-game similarity score or recovered original map.
"""
import hashlib,re,sys
from pathlib import Path
from PIL import Image
import numpy as np
root=Path(__file__).resolve().parents[1]
# Exact prior native capture acceptance remains runnable after later foreground edits.
capture_root=Path(sys.argv[sys.argv.index('--capture-root')+1]) if '--capture-root' in sys.argv else root/'build'
src=(root/'src/day_horizon_texture.h').read_text()
def arr(name):
    m=re.search(rf'{name}\[(\d+)\].*?\{{(.*?)\}};',src,re.S)
    w=np.array([int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',m.group(2))],dtype=np.uint16)
    assert len(w)==int(m.group(1))
    return w
def unpack(w):
    a=[];i=0
    while i<len(w):
        p=int(w[i]);i+=1;n=p&0x7fff
        assert n and len(a)+n<=8192
        if p&0x8000:assert i<len(w);a.extend([int(w[i])]*n);i+=1
        else:assert i+n<=len(w);a.extend(w[i:i+n]);i+=n
    assert len(a)==8192
    return np.array(a,dtype=np.uint16).reshape(64,128)
p0,p1=arr('day_horizon_page0_rle'),arr('day_horizon_page1_rle')
p=np.concatenate([unpack(p0),unpack(p1)],axis=1)
idx=np.empty((64,512),dtype=np.uint8);idx[:,0::2]=p&255;idx[:,1::2]=p>>8
pal=arr('day_horizon_clut')
assert len(pal)==256 and np.all(pal!=0) and np.all(pal<32768)
rgb=np.stack([(pal&31)*255//31,((pal>>5)&31)*255//31,((pal>>10)&31)*255//31],axis=1).astype(np.uint8)
im=rgb[idx]
assert hashlib.sha256(im.tobytes()).hexdigest()=='a84eebe22d1b4f6d1d62a90801d0abc440b73146f79bc2251088db80b31bc288'
assert np.all(im[-1]==[8,65,180])
print(f'PASS indexed panorama decodes exactly: 512x64, 256 nontransparent RGB555 colours, {len(p0)+len(p1)} packed words instead of 16384; bottom clear colour retained')
for fmt in ('exe','cue'):
    base=capture_root/f'horizon-{fmt}'
    def frame(n):return np.asarray(Image.open(base/f'day-horizon-orbit-{n}.ppm').convert('RGB'),dtype=np.int16)
    log=(root/f'build/test-horizon-{fmt}.log').read_text()
    assert '128 orbit increments, 1 full wraps, 2 page crossings, 54 split-page views' in log
    assert 'settles at original yaw 512, offset 8, pages 1 after wrap' in log
    a=frame('000');b=frame('settled')
    # Stable cloud field and right distant silhouettes; dynamic Alice pose excluded.
    assert np.array_equal(a[:30,80:320],b[:30,80:320])
    assert np.array_equal(a[30:110,220:320],b[30:110,220:320])
    print(f'PASS {fmt}: 15,200 selected sky/skyline RGB pixels exactly restore after full camera orbit')
    box=a[30:110,220:320];r,g,q=box.transpose(2,0,1)
    warm=(r>g*1.15)&(g>q*1.1)&(r>25)&(r<140)&(q<85)
    n=int(warm.sum()); med=np.median(box[warm],axis=0).astype(int)
    # Native v0.51 empty sky had zero warm pixels in this same rectangle.
    # C605 documented warm left horizon pixels have median (61,30,19).
    err=int(np.abs(med-[61,30,19]).sum())
    assert n>=1000 and err<=25,(fmt,n,med,err)
    print(f'PASS {fmt}: warm silhouette pixels 0 -> {n}, native RGB median {tuple(map(int,med))}, reference-palette L1 {err}')
    box=a[:30,80:320];r,g,q=box.transpose(2,0,1)
    cloud=(r>90)&(g>145)&(q>170)&(q>r)&(g>r)
    n=int(cloud.sum());med=np.median(box[cloud],axis=0).astype(int)
    err=int(np.abs(med-[120,208,242]).sum())
    assert n>=1200 and err<=55,(fmt,n,med,err)
    print(f'PASS {fmt}: pale cloud pixels {n}, native RGB median {tuple(map(int,med))}, C730 palette L1 {err}')
    for j in ('048','112'):
        a=frame(j)[:18,150:181]
        assert a[:,:,2].min()>=170,(fmt,j,a[:,:,2].min())
    print(f'PASS {fmt}: both page-crossing selected sky seam windows have no blank/dark pixels')
