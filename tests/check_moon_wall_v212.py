#!/usr/bin/env python3
"""Verify the independently authored final-chamber wall material."""
from pathlib import Path
import re,sys,hashlib
import numpy as np
from PIL import Image
old,new,omit=map(Path,sys.argv[1:4])
def files(p):
    return {f.name:hashlib.sha256(f.read_bytes()).digest() for f in (p/'src').iterdir() if f.is_file()}
a,b,c=map(files,(old,new,omit))
assert set(b)-set(a)=={'moon_final_wall_texture.h'} and set(a)==set(c)
assert {n for n in a if a[n]!=b[n]}=={'moon_scene.h'}
assert {n for n in a if a[n]!=c[n]}=={'moon_scene.h'}
s=(new/'src/moon_scene.h').read_text()
s=s.replace('#include "moon_final_wall_texture.h"\n','')
s=s.replace('RECT wall={768,320,64,64};LoadImage(&wall,(const uint32_t*)moon_final_wall_tex);DrawSync(0);','')
i=s.index('/* The final chamber walls show');j=s.index('static void moon_final_room',i);s=s[:i]+s[j:]
s=s.replace('moon_final_wall_y(','moon_wall_y(')
assert s==(old/'src/moon_scene.h').read_text()
print('PASS only the final chamber wall draw/material and atlas upload change; all physics, collision, actor, floor and hazard logic preserved')
def p(root,m,f):
    d=root/'build'/f'{m}-{f}'
    if not d.exists():d=root/'build'/f'{m.removesuffix("-pace")}-v2-{f}'
    return d
def cap(d):return {f.name:f for f in (d/'build').glob('*.ppm')}
def pic(x):return np.array(Image.open(x).convert('RGB'))
def lines(d):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith(('PASS','BIRD','bird ','FLY','HAZARD ','MOONPINK'))]
def norm(l):return re.sub(r' bytes \d+| peak \d+','',l)
modes=[('full',320),('moonhazard-pace',40),('moonhazardclose-pace',40),('moonpinknear',17),('moonpinkfast',17)]
for f in ('exe','cue'):
    for mode,count in modes:
        roots=[p(r,mode,f) for r in (old,new,omit)]
        a,b,c=map(cap,roots);assert a.keys()==b.keys()==c.keys() and len(a)==count,(mode,len(a),len(b),len(c))
        ls=list(map(lines,roots));assert [norm(x)for x in ls[0]]==[norm(x)for x in ls[1]],mode
        if mode=='full':assert sum(l.startswith('PASS')for l in ls[0])==240
        if mode.startswith('moonhazard'):
            timings=lambda root:[tuple(map(int,m)) for m in re.findall(r'HAZARDPACE \w+ updates (\d+) VBlanks (\d+)',(root/'trace.log').read_text())]
            bt,at=timings(roots[0]),timings(roots[1]);assert len(bt)==len(at)==3 and all(y[0]==x[0] and y[1]<=x[1]+1 for x,y in zip(bt,at))
            print(f,mode,'retail VBlank timing',bt,'->',at)
            packets=[l for l in ls[1]if l.startswith('HAZARD ')];assert len(packets)==294 and all(l.endswith('drop 0')for l in packets)
            assert len([l for l in packets if l.startswith('HAZARD sweep-safe') and ' hp 4 ' in l and ' end 0 ' in l])==144
            assert len([l for l in packets if l.startswith('HAZARD orbit') and ' hp 4 ' in l])==128
            assert any('root 1630 -55 2320' in l and ' hp 0 ' in l and ' damage 5 'in l for l in packets)
            assert packets[-1].startswith('HAZARD black') and ' end 2 'in packets[-1]
            peak=max(int(re.search(r' bytes (\d+)',l)[1])for l in packets);assert peak<112*1024
            print(f,mode,'294 direct states exact; peak',peak)
        n=px=outside_old_omit=0
        for name in sorted(a):
            u,v,z=[pic(t[name]) for t in (a,b,c)]
            d=np.any(u!=v,2);m=np.any(u!=z,2)
            n+=int(d.any());px+=int(d.sum());outside_old_omit+=int((d&~m).sum())
        print(f,mode,'PASS exact retail trace;',count,'native views;',n,'changed;',px,'pixels; changed pixels equal to old wall-omission raster:',outside_old_omit)
for m,_ in modes:
    a,b=[cap(p(new,m,f)) for f in ('exe','cue')]
    assert a.keys()==b.keys() and all(a[n].read_bytes()==b[n].read_bytes() for n in a)
    print(m,'EXE/CUE exact',len(a))

# Diagnostic color marker uses the same wall planes, UVs and draw order;
# dithering, fade and additive overlay can raise the green channel.
if len(sys.argv)>4:
    marker=Path(sys.argv[4])
    for m,count in modes:
        a,b,c=[cap(p(r,m,'exe')) for r in (old,new,marker)]
        assert a.keys()==b.keys()==c.keys() and len(a)==count
        changed=outside=0
        for name in sorted(a):
            u,v,z=[pic(t[name]) for t in (a,b,c)]
            d=np.any(u!=v,2)
            rb=np.minimum(z[:,:,0],z[:,:,2]);mask=(rb>z[:,:,1])&(rb>0)
            changed+=int(d.sum());outside+=int((d&~mask).sum())
        assert outside==0,(m,outside)
        print(m,'PASS all',changed,'retail changed pixels inside visible wall-marker support')
