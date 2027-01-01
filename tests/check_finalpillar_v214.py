#!/usr/bin/env python3
"""Verify final-pillar actor clearance without changing earlier routes."""
from pathlib import Path
import re,sys,hashlib
import numpy as np
from PIL import Image
old,new,diagold,diagnew=map(Path,sys.argv[1:5])
def files(p):
    return {f.name:hashlib.sha256(f.read_bytes()).digest() for f in (p/'src').iterdir()if f.is_file()}
a,b=map(files,(old,new));assert a.keys()==b.keys()
assert {n for n in a if a[n]!=b[n]}=={'day_alice_model.h','moon_scene.h'}
s=(new/'src/moon_scene.h').read_text().replace('ez=z-2520','ez=z-2490').replace('  /* Final chamber: allow clearance for the actor body, not only its root. */\n','').replace('160*160||ex*ex+ez*ez<145*145','80*80||ex*ex+ez*ez<65*65').replace('moon_twisted_pillar(1550,2520,59)','moon_twisted_pillar(1550,2490,59)')
assert s==(old/'src/moon_scene.h').read_text()
s=(new/'src/day_alice_model.h').read_text();i=s.index(' // Narrow passage at the second twisted lunar pillar:');j=s.index(' int swing=active_walk',i)
assert s[:i]+s[j:]==(old/'src/day_alice_model.h').read_text()
print('PASS exact source diff: only the two final-pillar contact envelopes, second pillar position and local grounded stride cap')
def p(root,m,f):
    opts=[root/'build'/f'{m}-{f}']
    if root==old: opts.extend([root/'build'/f'{m}-v213-{f}',root/'build'/f'{m}-pace-{f}'])
    elif root==new: opts.append(root/'build'/f'{m}-clearance-{f}')
    for q in opts:
        if (q/'trace.log').exists():return q
    raise FileNotFoundError(opts)
def probe(root,f):
    names=['finalpillar-before-jump','finalpillar-jump']if root in (old,new) else ['finalpillar-samples']
    for n in names:
        q=root/'build'/f'{n}-{f}'
        if (q/'trace.log').exists():return q
    raise FileNotFoundError(root)
def cap(d):return {f.name:f for f in (d/'build').glob('*.ppm')}
def pic(x):return np.array(Image.open(x).convert('RGB'))
def lines(d):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith(('PASS','BIRD','bird ','FLY','HAZARD ','MOONPINK','PINKPACKET','PINKSUMMARY'))]
def norm(l):return re.sub(r' bytes \d+| peak \d+','',l)
def frec(d):
    return [re.sub(r' motionp \d+','',l)for l in (d/'trace.log').read_text().splitlines()if l.startswith('FINALPILLAR ')]
def fdiag(d):
    s=(d/'trace.log').read_text()
    assert 'PASS FINALPILLAR' in s
    return [(label,int(k),*[int(v)for v in vals]) for label,k,*vals in re.findall(r'FPCONTACT (\S+) (\d+) inside (\d+) feet (\d+) hair (\d+) outer (\d+) depth (\d+) samples (\d+)',s)]
def parse_root(l):
    r=re.search(r'FINALPILLAR (\S+) (\d+) frame (\d+) root (-?\d+) (-?\d+) (-?\d+) yaw (\d+) heading (\d+) hp (\d+) walls (\d+) drop (\d+)',l)
    assert r,l
    return (r[1],*[int(v)for v in r.groups()[1:]])
modes=[('full',320),('moonhazard',40),('moonhazardclose',40),('moonpinknear',17),('moonpinkfast',17)]
for f in ('exe','cue'):
    changed=px=0
    for m,count in modes:
        a,b=[cap(p(r,m,f)) for r in (old,new)];assert a.keys()==b.keys() and len(a)==count
        la,lb=[lines(p(r,m,f)) for r in (old,new)]
        assert [norm(l)for l in la]==[norm(l)for l in lb],(m,f)
        if m=='full':assert sum(l.startswith('PASS')for l in la)==240
        if m.startswith('moonhazard'):
            packets=[l for l in lb if l.startswith('HAZARD ')];assert len(packets)==294 and all(l.endswith('drop 0')for l in packets)
            assert len([l for l in packets if l.startswith('HAZARD sweep-safe') and ' hp 4 ' in l])==144
            assert len([l for l in packets if l.startswith('HAZARD orbit') and ' hp 4 ' in l])==128
            assert any('root 1630 -55 2320' in l and ' hp 0 ' in l and ' damage 5 'in l for l in packets)
            timing=lambda r:[tuple(map(int,x))for x in re.findall(r'HAZARDPACE \w+ updates (\d+) VBlanks (\d+)',(p(r,m,f)/'trace.log').read_text())]
            u,v=timing(old),timing(new);assert u[0]==v[0] and u[2]==v[2] and u[1][0]==v[1][0] and v[1][1]<=u[1][1]+1
            print(f,m,'VBlank pace',u,'->',v)
        if m.startswith('moonpink'):assert len([l for l in lb if l.startswith('PINKPACKET')])==256
        c=dpx=0
        for n in a:
            d=np.any(pic(a[n])!=pic(b[n]),2);c+=int(d.any());dpx+=int(d.sum())
            if d.any() and m=='full':assert n.startswith('moon-')
        print(f,m,'PASS normalized gameplay states exact;',count,'native views;',c,'changed;',dpx,'pixels')
        changed+=c;px+=dpx
    assert (changed,px)==(98,1532605)
    before,after=[probe(r,f)for r in (old,new)]
    db,da=[probe(r,f)for r in (diagold,diagnew)]
    assert frec(before)==frec(db) and frec(after)==frec(da)
    r0,r1=[list(map(parse_root,frec(q)))for q in (before,after)]
    assert len(r0)==len(r1)==308 and [(x[0],x[1]) for x in r0]==[(x[0],x[1])for x in r1]
    expected0={'one-west':(1290,2240),'one-north':(1370,2160),'two-west':(1480,2490),'two-north':(1550,2420)}
    expected1={'one-west':(1210,2240),'one-north':(1370,2080),'two-west':(1400,2520),'two-north':(1550,2370)}
    for rows,expected in [(r0,expected0),(r1,expected1)]:
        for x in rows:
            assert x[8]==4 and x[10]==0
            if x[1]==0 and x[0] in expected:
                assert (x[3],x[5])==expected[x[0]] and x[4]==-55
            if x[1]==0 and x[0].endswith('-jump'):
                assert (x[3],x[5])==expected[x[0][:-5]] and x[4]==-55
        for label in expected:
            assert min(z[4]for z in rows if z[0]==label+'-jump')==-155
    d0,d1=map(fdiag,(db,da));assert len(d0)==len(d1)==308
    def recheck(direct,droot,retail):
        near=droot/'build'/f'finalpillar-near2-samples-{f}'
        nd=fdiag(near);nr={ (x[0],x[1]):x for x in map(parse_root,frec(near))}
        base={ (x[0],x[1]):x for x in retail}
        for z in direct:
            if z[-1]>0:continue
            key=z[:2];x=base[key]
            opts=[t for t in nd if t[0]==z[0] and t[-1]>0 and abs(t[1]-z[1])<=16 and nr[t[:2]][3:6]==x[3:6] and nr[t[:2]][7:9]==x[7:9]]
            assert opts,key
            t=min(opts,key=lambda y:abs(y[1]-z[1]))
            print(f,'uncaptured vertex sample',key,'rechecked at nearby stationary angle',t[:2], 'samples',t[-1],'inside',t[2])
            yield t
    n0=list(recheck(d0,diagold,r0));n1=list(recheck(d1,diagnew,r1))
    assert len(n0)==1 and len(n1)==2
    assert all(x[2]==x[3]==x[4]==0 for x in d1+n1)
    print(f,'before:',sum(x[2]>0 for x in d0),'poses with interior vertices;',sum(x[2]for x in d0),'repeated calls, feet',sum(x[3]for x in d0),'hair',sum(x[4]for x in d0))
    print(f,'after: zero interior calls in',len(d1)-len(n1),'direct fully sampled poses plus',len(n1),'nearby same-root angle rechecks; samples',sum(x[-1]for x in d1),'conservative outer envelope candidates',sum(x[5]for x in d1))
    print(f,'PASS four actual axis approaches, jumps, orbits and retreat; diagnostic states match respective retail build')
for m,_ in modes:
    a,b=[cap(p(new,m,f)) for f in ('exe','cue')];assert a.keys()==b.keys() and all(a[n].read_bytes()==b[n].read_bytes() for n in a);print(m,'EXE/CUE exact',len(a))
a,b=[cap(probe(new,f))for f in ('exe','cue')];assert a.keys()==b.keys() and len(a)==308 and all(a[n].read_bytes()==b[n].read_bytes()for n in a);print('final pillar probe EXE/CUE exact 308')
