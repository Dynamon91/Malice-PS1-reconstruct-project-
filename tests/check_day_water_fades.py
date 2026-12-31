"""Verify the runtime-generated fade material and native lower water edge.

The baseline is generated native v0.52, not source footage; its numerical
edge mask is included so the test runs without private reference imagery.
"""
from pathlib import Path
import re, json, hashlib, sys
import numpy as np
from PIL import Image
root=Path(__file__).resolve().parents[1]
# Later verified visual revisions may intentionally overlap these old
# captures. Run the exact historical assertions against the retained
# native archive rather than silently relaxing their thresholds.
capture_root=root/'build'
argv=sys.argv[1:]
log_root=root/'build'
if '--log-root' in argv:
    idx=argv.index('--log-root');log_root=Path(argv[idx+1]);del argv[idx:idx+2]
if '--capture-root' in argv:
    idx=argv.index('--capture-root')
    capture_root=Path(argv[idx+1])
    del argv[idx:idx+2]
src=(root/'src/day_textures.h').read_text()
m=re.search(r'day_atlas_tex\[\d+\].*?\{(.*?)\};',src,re.S)
a=np.array([int(v,16) for v in re.findall(r'0x[0-9a-f]{4}',m.group(1))],dtype=np.uint16).reshape(192,128)
water=a[64:128,:64].copy()
rgb=np.stack([water&31,(water>>5)&31,(water>>10)&31],2).astype(np.int64)
clear=np.array([1,8,22],dtype=np.int64)
t=(np.arange(64,dtype=np.int64)*4096+31)//63
blend=((t*t)>>12)*(3*4096-2*t)>>12
hashes=[]
for source,alpha,inner,outer,edge in [
 (rgb[:,::-1],blend[None,:,None],(slice(None),0),(slice(None),-1),water[:,-1]),
 (rgb,blend[None,:,None],(slice(None),0),(slice(None),-1),water[:,0]),
 (rgb[::-1,:],blend[:,None,None],(0,slice(None)),(-1,slice(None)),water[-1,:]),
 (rgb,blend[:,None,None],(0,slice(None)),(-1,slice(None)),water[0,:])]:
    c=((source*(4096-alpha)+clear*alpha+2048)>>12).astype(np.uint16)
    p=c[:,:,0]|(c[:,:,1]<<5)|(c[:,:,2]<<10)
    assert np.array_equal(p[inner],edge) and np.all(p[outer]==(1|(8<<5)|(22<<10)))
    h=2166136261
    for b in p.astype('<u2').tobytes():h=((h^b)*16777619)&0xffffffff
    hashes.append(f'{h:08x}')
print('PASS four native RGB555 64x64 transition masks have exact old inner edges and clear-blue outer edges')
baseline=json.loads((root/'tests/day_water_edge_baseline.json').read_text())
if argv:
    d=Path(argv[0])
    for n,v in baseline.items():
        p=d/'horizon-cue'/f'day-horizon-orbit-{n}.ppm'
        assert hashlib.sha256(p.read_bytes()).hexdigest()==v['frame_sha256']
        a=np.asarray(Image.open(p),dtype=np.int16)[120:240]
        r,g,b=a.transpose(2,0,1);c=(r==8)&(g==64)&(b==180);w=(r<50)&(g>95)&(b>200)
        e=(c[:-1]&w[1:])|(w[:-1]&c[1:]);dt=np.abs(a[1:]-a[:-1]).sum(2)
        assert np.flatnonzero(e).tolist()==v['edge_indices'] and int(c.sum())==v['clear_count'] and int(dt[e].sum())==v['old_sum_l1']
    print('PASS archived v0.52 native frame hashes and five numerical masks reproduce')
for fmt in ('exe','cue'):
    log=(log_root/f'test-horizon-{fmt}.log').read_text()
    m=re.search(r'WATER fades ([0-9a-f]{8}) ([0-9a-f]{8}) ([0-9a-f]{8}) ([0-9a-f]{8}) strips=(\d+)',log)
    assert m and list(m.groups()[:4])==hashes and int(m.group(5))>0,fmt
    print(f'PASS {fmt}: all four runtime-generated tile hashes match; {m.group(5)} visible fade strips at first island')
    base=capture_root/f'horizon-{fmt}'
    frame=lambda n:np.asarray(Image.open(base/f'day-horizon-orbit-{n}.ppm').convert('RGB'),dtype=np.int16)
    for n,v in baseline.items():
        a=frame(n)[120:240]
        dt=np.abs(a[1:]-a[:-1]).sum(2).ravel()
        idx=v['edge_indices'];before=v['old_sum_l1']/len(idx);after=float(dt[idx].mean())
        count=int((a==[8,64,180]).all(2).sum())
        assert after<=40 and after<=before*.30 and dt[idx].max()<=100,(fmt,n,before,after,dt[idx].max())
        assert count<=v['clear_count']*.05,(fmt,n,count)
        print(f'PASS {fmt} orbit {n}: {len(idx)} old edge samples mean RGB L1 {before:.1f} -> {after:.1f}; lower clear pixels {v["clear_count"]} -> {count}')
    a=frame('000')
    # Preserve genuine nearby water and the independently established skyline.
    for box,sha in [
      ((270,205,310,240),'21848f828b3c53b70e874ab424f77341054ea8bc74944afef2177472d26bca87'),
      ((80,0,320,30),'87e4d9f1ef5c6f3bb61582e474686d0c5015dab21f1159d3f057ceb190cbd6ee'),
      ((220,30,320,110),'6beec4958f2678c548daccee6fa5d253f6899ef3028e394469a5cfbcda9349f3')]:
        x,y,X,Y=box
        assert hashlib.sha256(a[y:Y,x:X].astype(np.uint8).tobytes()).hexdigest()==sha,(fmt,box)
    print(f'PASS {fmt}: 1400 nearby water pixels and 15200 skyline pixels byte-identical to v0.52')
    med=np.median(a[120:125,270:310].reshape(-1,3),0).astype(int);err=int(np.abs(med-[0,87,200]).sum())
    assert err<51 and err<=25,(fmt,med,err)
    print(f'PASS {fmt}: transition near upper blue band median {tuple(map(int,med))}, C610 sampled RGB L1 51 -> {err}')
