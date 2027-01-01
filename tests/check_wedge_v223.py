from pathlib import Path
import re,sys
b,r,d=map(Path,sys.argv[1:4])
for fmt in ('exe','cue'):
 def lines(p,key):return [s for s in p.read_text().splitlines() if s.startswith(key)]
 a=r/'build'/f'full-v223-{fmt}'/'trace.log';z=b/'build'/f'full-v222-{fmt}'/'trace.log'
 for key in ('PASS ','FLY ','FRONTPHASE'):
  x,y=lines(a,key),lines(z,key);assert x==y,(fmt,key)
 assert len(lines(a,'PASS '))==240
 print(f'PASS {fmt}: 240 native route checks, flyer and front-face phase records exact')
 totals=[0]*4;active=0;poses=0
 for n in (-120,110,-230,250):
  x=r/'build'/f'wedge-guard-{n}-{fmt}'/'trace.log';y=d/'build'/f'wedge-guard-{n}-{fmt}'/'trace.log'
  assert lines(x,'FIRECORRIDOR ')==lines(y,'FIRECORRIDOR ')
  assert len(lines(x,'FIRECORRIDOR '))==84
  assert 'PASS FLANK' in x.read_text()
  expected={'walk':(0,3000,12) if n in (-120,110) else (0,3120,0),'approach':(-80,3150,None) if n in (-120,110) else (0,3200,None),'depart':(0,2950,None) if n in (-120,110) else (0,3000,None)}
  for key,(yy,zz,ww) in expected.items():
   line=lines(x,'FLANK '+key+' ')[0]
   assert f'root {-200+n} {yy} {zz}' in line and 'hp 0 mask 59' in line,(fmt,n,line)
   if ww is not None:assert f'wall-delta {ww}' in line
  vals=[tuple(map(int,re.search(r'samples (\d+) inside (\d+) feet (\d+) hair (\d+)',l).groups())) for l in lines(y,'WEDGEVERT ')]
  assert len(vals)==37 and all(c[1:]==(0,0,0) for c in vals)
  for v in vals:
   totals=[a+b for a,b in zip(totals,v)];active+=v[0]>0;poses+=1
  print(f'PASS {fmt}: delta {n}, 84 actual route records match diagnostic; exact walk/jump/depart; zero strict interior calls')
 assert (poses,active,totals)==(148,146,[500196,0,0,0])
 print(f'PASS {fmt}: {poses} sampled poses, {active} active, {totals[0]} repeated transformed vertex calls, zero strict interior (not exhaustive collision proof)')
