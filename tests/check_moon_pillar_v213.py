#!/usr/bin/env python3
"""Verify the independently authored final twisted pillar material."""
from pathlib import Path
import sys,hashlib
import numpy as np
from PIL import Image
old,new,marker=map(Path,sys.argv[1:4])
def files(p):
    return {f.name:hashlib.sha256(f.read_bytes()).digest() for f in (p/'src').iterdir() if f.is_file()}
a,b=map(files,(old,new));assert b.keys()-a.keys()=={'moon_pillar_texture.h'}
assert {n for n in a if a[n]!=b[n]}=={'moon_scene.h'}
s=(new/'src/moon_scene.h').read_text()
s=s.replace('#include "moon_pillar_texture.h"\n','')
s=s.replace('RECT pillar={832,320,64,64};LoadImage(&pillar,(const uint32_t*)moon_pillar_tex);DrawSync(0);','')
i=s.index('static void moon_twisted_pillar');j=s.index('/* C1623',i)
x=s[i:j].replace('tpage=moon_platform_page;texture_tint=0x808080;','tpage=moon_page;texture_tint=0x3a6649;')
x=x.replace('64,64+63-(j+1)*21,127,64+63-j*21);','0,0,63,63);').replace('0x051b17','0x223e2c')
assert s[:i]+x+s[j:]==(old/'src/moon_scene.h').read_text()
print('PASS exact source diff: only pillar material, UVs and existing edge-strip tint; geometry, collider, gameplay and other assets unchanged')
def p(root,m,f):
    d=root/'build'/f'{m}-{f}'
    if not d.exists():d=root/'build'/f'{m.removesuffix("-pace")}-v213-{f}'
    return d
def cap(d):return {f.name:f for f in (d/'build').glob('*.ppm')}
def pic(x):return np.array(Image.open(x).convert('RGB'))
def lines(d):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith(('PASS','BIRD','bird ','FLY','HAZARD','MOONPINK','PINKPACKET','PINKSUMMARY'))]
modes=[('full',320),('moonhazard-pace',40),('moonhazardclose-pace',40),('moonpinknear',17),('moonpinkfast',17)]
for f in ('exe','cue'):
    n=px=0
    for m,count in modes:
        a,b=map(cap,[p(old,m,f),p(new,m,f)]);marks=cap(p(marker,m,'exe'))
        assert a.keys()==b.keys()==marks.keys() and len(a)==count
        la,lb=map(lines,[p(old,m,f),p(new,m,f)])
        assert la==lb,(m,f)
        if m=='full':assert sum(l.startswith('PASS')for l in la)==240
        if m.startswith('moonhazard'):
            packets=[l for l in lb if l.startswith('HAZARD ')];assert len(packets)==294 and all(l.endswith('drop 0')for l in packets)
        if m.startswith('moonpink'):assert len([l for l in lb if l.startswith('PINKPACKET')])==256
        c=dpx=0
        for name in sorted(a):
            u,v,z=[pic(t[name]) for t in (a,b,marks)]
            d=np.any(u!=v,2);rb=np.minimum(z[:,:,0],z[:,:,2]);mask=(rb>z[:,:,1])&(rb>0)
            assert not (d&~mask).any(),(m,name,int((d&~mask).sum()))
            c+=int(d.any());dpx+=int(d.sum())
        print(f,m,'PASS retail states and packet/VBlank records exact;',count,'native views;',c,'changed;',dpx,'pixels on actual pillar marker')
        n+=c;px+=dpx
    assert (n,px)==(119,2553641)
for m,_ in modes:
    a,b=[cap(p(new,m,f)) for f in ('exe','cue')]
    assert a.keys()==b.keys() and all(a[n].read_bytes()==b[n].read_bytes() for n in a)
    print(m,'EXE/CUE exact',len(a))
