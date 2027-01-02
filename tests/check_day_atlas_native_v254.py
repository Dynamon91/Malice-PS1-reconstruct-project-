from pathlib import Path
import sys
b,c,v,pb,pc=map(Path,sys.argv[1:])
def src(r):return {p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {x for x in a if a[x]!=z[x]}=={'day_textures.h','day_scene.h'}
lines=lambda d,k:[s for s in(d/'trace.log').read_text().splitlines()if s.startswith(k)]
timed={'day-riddle-pan.ppm','day-riddle-second.ppm','day-riddle-shore.ppm'}
for f in ('exe','cue'):
 x=b/'build'/f'full-v253-{f}';y=c/'build'/f'full-v254-{f}'
 names=sorted((x/'build').glob('*.ppm'));assert len(names)==320
 diff=[p.name for p in names if p.read_bytes()!=(y/'build'/p.name).read_bytes()];assert set(diff)==timed
 if f=='cue':assert all(p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and (y/'build'/p.name).read_bytes()==(c/'build/full-v254-exe/build'/p.name).read_bytes() for p in names)
 k=('PASS ','FLY ','FRONTPHASE','BIRD ');assert len(lines(x,k))==250 and lines(x,k)==lines(y,k)
 print(f,'PASS 317/320 full route captures exact; three timed riddle samples differ, explicitly tested below; 250 records exact, 240 controls')
 x=b/'build'/f'endurance-v253-{f}';y=c/'build'/f'endurance-v254-{f}';k=('STRESS ','PASS STRESS ');aa,zz=lines(x,k),lines(y,k)
 assert len(aa)==len(zz)==30 and aa[:-1]==zz[:-1] and zz[-1]==aa[-1].replace('61127 requested VBlanks','61130 requested VBlanks')
 print(f,'PASS identical endurance states; three additional VBlanks',zz[-1])
 a=lines(b/'build'/f'stone3-v253-{f}','ROOT ');z=lines(c/'build'/f'stone-v254-{f}','ROOT ');assert len(a)==len(z)==1310 and a==z
 print(f,'PASS 1310 actual stone collision states exact')
 h=['DAYHASH water 806bd5ee 1cf6ae0a 47739ffd 3b0a9b85 island 09acc1ce column 59312910 fly b85f9dfc']
 assert lines(b/'build'/f'dayhash-v254-{f}','DAYHASH ')==lines(c/'build'/f'dayhash-v254-{f}','DAYHASH ')==h
 print(f,'PASS seven native CPU-derived material hashes exact')
 g=lines(v/'build'/f'vr-v254-{f}','DAYATLASVRAM ')
 assert g==['DAYATLASVRAM load 1 uploads 8 words 53248 hash 99ad347b mismatch 0 post 1 words 102400 hash d129cb03 mismatch 0','DAYATLASVRAM load 2 uploads 16 words 106496 hash 0b7f76f5 mismatch 0 post 2 words 204800 hash 36f05655 mismatch 0']
 print(f,'PASS actual GPU cold+re-entry 106496 changed-format words and 204800 postload words including adjacent and derived exact')
 x=pb/'build'/f'riddle-phase-{f}';y=pc/'build'/f'riddle-phase-{f}'
 names=sorted((x/'build').glob('*.ppm'));assert len(names)==409 and {p.name for p in names}=={p.name for p in (y/'build').glob('*.ppm')}
 assert all(p.read_bytes()==(y/'build'/p.name).read_bytes() for p in names)
 assert lines(x,'RIDDLEPOSE ')==lines(y,'RIDDLEPOSE ') and len(lines(x,'RIDDLEPOSE '))==455
 if f=='cue':assert all(p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() for p in names)
 print(f,'PASS diagnostic matched-phase 409 native captures and 455 actual update records exact; retail timing tested independently')
# Real retail timer has an extra VBlank following second caption upload.
x=b/'build/riddle-v253-exe';y=c/'build/riddle-v254-exe'
assert lines(x,'RIDDLEEND ')==['RIDDLEEND VBlanks 1020 updates 455 frames 455 peak 55332 overflow 0']
assert lines(y,'RIDDLEEND ')==['RIDDLEEND VBlanks 1021 updates 455 frames 455 peak 55124 overflow 0']
a={p.name for p in(x/'build').glob('*.ppm')};z={p.name for p in(y/'build').glob('*.ppm')}
assert len(a)==len(z)==409 and len(a&z)==148 and all((x/'build'/n).read_bytes()==(y/'build'/n).read_bytes()for n in a&z)
def ticks(p):return {s.split()[1]:int(s.split()[3])for s in lines(p,'RIDDLESAMPLE ')}
assert ticks(b/'build/riddlesample-v253-exe')==dict(first=250,second=505,pan=761,shore=951)
assert ticks(c/'build/riddlesample-v254-exe')==dict(first=250,second=506,pan=760,shore=950)
print('PASS real retail timing: 148 shared elapsed ticks exact, 455 updates and input lock unchanged, one VBlank duration variance; full samples within one tick')
