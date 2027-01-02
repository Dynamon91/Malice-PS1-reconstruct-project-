from pathlib import Path
import math,re,sys
b,c,bd,cd=map(Path,sys.argv[1:]);src=lambda r:{p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {x for x in a if a[x]!=z[x]}=={'escort_scene.h'}
p=re.compile(r'BODY (\w+) (\d+) frame (\d+) root (-?\d+) (-?\d+) (-?\d+) poseframe (\d+) verts (\d+) xmin (-?\d+) xmax (-?\d+) zmin (-?\d+) zmax (-?\d+) exact (\d+) depth (\d+) footprint (\d+) maxr2 (\d+)')
lines=lambda d,k:[s for s in(d/'trace.log').read_text().splitlines()if s.startswith(k)]
def parse(path):return [(m[1],*map(int,m.groups()[1:]))for s in path.read_text().splitlines() if(m:=p.fullmatch(s))]
for f in ('exe','cue'):
 total_old=total_new=contacts=0;calls=0
 for mode,rmode,numold,numnew in [('body','body2',959,963),('entry','entry',257,266),('combat','combat',434,434)]:
  x=bd/'build'/f'{mode}-v244-{f}';y=cd/'build'/f'{mode}-v244-{f}';ro=b/'build'/f'{rmode}-v244-{f}';rn=c/'build'/f'{rmode}-v244-{f}';k=('NPCWALL ','PLAYERENTRY ')
  assert lines(x,k)==lines(ro,k) and lines(y,k)==lines(rn,k)
  assert len(lines(x,k))==numold and len(lines(y,k))==numnew
  a,z=parse(x/'trace.log'),parse(y/'trace.log');assert len(a)==numold and len(z)==numnew
  assert all(t[6]==t[2]-1 and t[7]>0 for t in a+z)
  assert all(t[12]==0 and t[13]==0 and t[14]==0 for t in z)
  assert all(abs(t[3])<=148 for t in z if 4228<=t[5]<=5162)
  assert max(t[15]for t in a+z)<112*112
  assert all(' hp 4 ' in t and t.endswith('drop 0') for t in lines(x,k) if t.startswith('PLAYERENTRY '))
  assert all(' hp 4 ' in t and t.endswith('drop 0') for t in lines(y,k) if t.startswith('PLAYERENTRY '))
  old_n=sum(t[12]>0 for t in a);total_old+=len(a);total_new+=len(z);contacts+=old_n;calls+=sum(t[12] for t in a)
  print(f,'PASS',mode,len(a),'->',len(z),'body samples; wall intersection frames',old_n,'-> 0; max penetration',max(t[13]for t in a),'-> 0; maximum radial extent',round(math.sqrt(max(t[15]for t in a+z)),2),'units; diagnostic/retail physical traces exact')
  if mode=='entry':
   assert any('edge 4220' in l for l in lines(y,'PASS PLAYERENTRY')) and any('edge 4300' in l for l in lines(x,'PASS PLAYERENTRY'))
  if mode=='body':
   names=sorted((rn/'build').glob('*.ppm'));assert len(names)==24
   for v in names:
    assert v.read_bytes()==(y/'build'/v.name).read_bytes()
    if f=='cue':assert v.read_bytes()==Path(str(v).replace('-cue','-exe')).read_bytes()
   print(f,'PASS 24 actual candidate retail/diagnostic orbit captures identical')
 assert contacts==1013 and total_old==1650 and total_new==1663
 print(f,'PASS',contacts,'baseline affected frames -> 0; duplicate triangle vertex submissions',calls,'-> 0, not unique incidents')
 x=b/'build'/f'full-v243-{f}';y=c/'build'/f'full-v244-{f}';k=('PASS ','FLY ','FRONTPHASE','BIRD ');assert len(lines(x,k))==250 and lines(x,k)==lines(y,k)
 names=sorted((x/'build').glob('*.ppm'));assert len(names)==320
 for v in names:assert v.read_bytes()==(y/'build'/v.name).read_bytes()
 print(f,'PASS all 250 native states and 320 whole-route captures unchanged')
 x=b/'build'/f'endurance-v243-{f}';y=c/'build'/f'endurance-v244-{f}';k=('STRESS ','PASS STRESS ');assert len(lines(x,k))==30 and lines(x,k)==lines(y,k);print(f,'PASS identical endurance trace',lines(y,k)[-1])
