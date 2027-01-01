#!/usr/bin/env python3
"""Compare native v196 and v197 captures, plus v196 actor/key render omissions."""
from pathlib import Path
import math,sys
import numpy as np
old,new,actor,key=[Path(p) for p in sys.argv[1:5]]
def images(d):
    return {f.name:f for f in (d/'build').glob('*.ppm')}
def pixels(f):
    b=f.read_bytes();assert b.startswith(b'P6\n320 240\n255\n') and len(b)==230415,f
    return np.frombuffer(b,dtype=np.uint8,offset=15).reshape(240,320,3)
def trace(d):
    return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith(('PASS','FLY','BIRD','CAP','FLIGHT','ISLAND','HAZE','FERNS'))]
def inspect(a,b,o=None,k=None):
    aa,bb=images(a),images(b);assert aa.keys()==bb.keys()
    oo,kk=images(o) if o else {},images(k) if k else {}
    result=[]
    for name in sorted(aa):
        x,y=pixels(aa[name]),pixels(bb[name]);m=np.any(x!=y,2)
        assert not np.any(y>x),name
        if o:assert not np.any(m&np.any(x!=pixels(oo[name]),2)),(name,'actor overdraw')
        if k:assert not np.any(m&np.any(x!=pixels(kk[name]),2)),(name,'key overdraw')
        if m.any():result.append((name,int(m.sum())))
    return len(aa),len(result),sum(v for _,v in result),result
# Conservative support proof. The SDK's fixed-point angles used for the octagon
# are cardinal values and 2896 for the 45 degree diagonals.
cs=(4096,2896,0,-2896,-4096,-2896,0,2896)
sn=(0,2896,4096,2896,0,-2896,-4096,-2896)
count=0;limit=1e9
for r in (205,150,155,190):
    R=r-18
    for x in range(-R,R+1):
        for z in range(-R,R+1):
            if x*x+z*z>=R*R:continue
            rx=max(0,min(42,R-math.isqrt(x*x+z*z)-2));rz=rx*3//4
            if rx<4:continue
            count+=1
            for u,v in zip(cs,sn):
                xx=x+(rx*u>>12);zz=z+(rz*v>>12)
                assert xx*xx+zz*zz<R*R
                limit=min(limit,R-math.hypot(xx,zz))
for u,v in zip(cs,sn):
    xx=42*u>>12;zz=-25+(31*v>>12)
    assert xx*xx+zz*zz<132*132
print(f'PASS geometric support: {count} eligible player centers, {count*8} rim vertices, min margin {limit:.5f}; eight adjacent key vertices inside support')
for fmt in ('exe','cue'):
    for oldmode,newmode in [('full3','full'),('invite-orbit3','invite-orbit'),('island-horizon','island-horizon')]:
        a=old/'build'/f'{oldmode}-{fmt}';b=new/'build'/f'{newmode}-{fmt}'
        assert trace(a)==trace(b),(fmt,newmode,'controller records')
        if newmode=='full':
            assert sum(l.startswith('PASS') for l in trace(b))==240
        if newmode=='invite-orbit':
            assert len([l for l in trace(b) if l.startswith(('CAP','FLIGHT'))])==495
        o=actor/'build'/f'island-horizon-{fmt}' if newmode=='island-horizon' else None
        k=key/'build'/f'island-horizon-{fmt}' if newmode=='island-horizon' else None
        if o: assert trace(a)==trace(o)==trace(k), 'omission records differ'
        result=inspect(a,b,o,k)
        if newmode=='invite-orbit':assert result[1]==0
        print(fmt,newmode,'PASS exact controller records; darkening only; images',result)
        if o:print('PASS zero changed pixels overlapping actual actor or key render omission masks')
for mode in ('full','invite-orbit','island-horizon'):
    a=images(new/'build'/f'{mode}-exe');b=images(new/'build'/f'{mode}-cue')
    assert a.keys()==b.keys() and all(a[n].read_bytes()==b[n].read_bytes() for n in a),mode
    print(mode,'EXE/CUE exact',len(a))
