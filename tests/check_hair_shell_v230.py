from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,r,mo,mn,wd,pn=map(Path,sys.argv[1:7]);prev=b
def arr(s):return np.array(Image.open(s).convert('RGB'))
def mask(a,b):return (a!=b).any(2)
def records(p):
 return [l for l in p.read_text().splitlines() if l.startswith(('PASS ','LID ','FLY ','FRONTPHASE','BIRD '))]
def normalize(l):return re.sub(r'(?:packetbytes |max polygons )\d+','',l)
def src(root):return {p.name:p.read_bytes() for p in (root/'src').iterdir()if p.is_file()}
a,c=src(b),src(r);assert a.keys()==c.keys();assert {k for k in a if a[k]!=c[k]}=={'day_alice_model.h'}
print('PASS only temple shell and tail geometry changed; texture and collision source unchanged')
for mode in ['full','phase']:
 oldname='full-v229' if mode=='full' else 'side-v229-phase';newname='full-v230' if mode=='full' else 'lock-v230-phase'
 paths=[b/'build'/f'{oldname}-exe',r/'build'/f'{newname}-exe',mo/'build'/f'lock-v230-{mode}-exe',mn/'build'/f'lock-v230-{mode}-exe']
 base=records(paths[0]/'trace.log');cand=records(paths[1]/'trace.log')
 assert len(base)==len(cand)
 assert list(map(normalize,base))==list(map(normalize,cand))
 assert list(map(normalize,records(paths[2]/'trace.log')))==list(map(normalize,base)) and records(paths[3]/'trace.log')==cand
 print('PASS',mode,len(base),'native records equal after normalizing render-only packet/polygon counts')
 if mode=='phase':
  dif=[int(re.search(r'packetbytes (\d+)',x)[1])-int(re.search(r'packetbytes (\d+)',y)[1]) for x,y in zip(cand,base) if x.startswith('LID ')]
  assert len(dif)==224 and all(l.endswith('drop 0')for l in cand if l.startswith('LID '))
  assert len(dif)==224
  print('phase packet changes',sum(d!=0 for d in dif),'range',min(dif),max(dif),'zero drops')
 views=sorted((paths[0]/'build').glob('*.ppm'));assert len(views)==(320 if mode=='full' else 224)
 changed=total=0
 for vp in views:
  a,c,o,n=[arr(p/'build'/vp.name) for p in paths]
  m=mask(a,c);support=mask(a,o)|mask(c,n)
  assert not (m&~support).any(),(vp.name,int((m&~support).sum()))
  if m.any():changed+=1;total+=int(m.sum())
  for i,p in enumerate(paths[:2]):
   cue=Path(str(p).replace('-exe','-cue'))
   q=cue/'build'/vp.name;assert q.exists(),q
   assert np.array_equal([a,c][i],arr(q)),str(q)
 print('PASS',mode,len(views),'views / format;',changed,'changed;',total,'pixels all within actual head/hair marker union; EXE / CUE exact')
 for p in paths[:2]:assert records(p/'trace.log')==records(Path(str(p).replace('-exe','-cue'))/'trace.log')
def lines(p,key):return [l for l in p.read_text().splitlines()if l.startswith(key)]
for f in ['exe','cue']:
 total=inside=0;poses=active=0
 for n in [-120,110,-230,250]:
  path=r/'build'/f'wedge-v230-{n}-{f}'/'trace.log';diag=wd/'build'/f'wedge-v230-{n}-{f}'/'trace.log';previous=prev/'build'/f'wedge-v229-{n}-{f}'/'trace.log'
  ls=lines(path,'FIRECORRIDOR ');ds=lines(diag,'FIRECORRIDOR ');bs=lines(previous,'FIRECORRIDOR ')
  norm=lambda l:re.sub(r' polys \d+','',l)
  assert len(ls)==len(ds)==len(bs)==84 and ls==ds and list(map(norm,ls))==list(map(norm,bs))
  vals=[tuple(map(int,re.search(r'samples (\d+) inside (\d+) feet (\d+) hair (\d+)',l).groups())) for l in lines(diag,'WEDGEVERT ')]
  total+=sum(t[0]for t in vals);inside+=sum(t[1]for t in vals);poses+=len(vals);active+=sum(t[0]>0 for t in vals)
  assert all(t[1:]==(0,0,0) for t in vals)
 assert (poses,active,inside)==(148,146,0) and total==497568
 print(f,'PASS wedge 148 poses/146 active,',total,'repeated vertex calls, zero strict interior; all routes normalized exact')
 old=prev/'build'/f'finalpillar-retail-v229-{f}'/'trace.log';new=r/'build'/f'finalpillar-retail-v230-{f}'/'trace.log'
 before=lines(old,'FINALPILLAR ');after=lines(new,'FINALPILLAR ')
 norm=lambda l:re.sub(r' motionp \d+','',l)
 assert len(before)==len(after)==308 and list(map(norm,before))==list(map(norm,after))
 d=pn/'build'/f'finalpillar-direct-v230-{f}'/'trace.log';n=pn/'build'/f'finalpillar-near-v230-{f}'/'trace.log'
 assert lines(d,'FINALPILLAR ')==after
 def parse(p):return {(m[1],int(m[2])):tuple(map(int,m.groups()[2:])) for l in lines(p,'FPCONTACT ')if (m:=re.search(r'FPCONTACT (\S+) (\d+) inside (\d+) feet (\d+) hair (\d+) outer (\d+) depth (\d+) samples (\d+)',l))}
 a=parse(d);nn=parse(n)
 assert len(a)==308 and sum(v[-1]>0 for v in a.values())==306 and all(v[:3]==(0,0,0)for v in a.values())
 assert len(nn)==353 and all(v[:3]==(0,0,0)for v in nn.values())
 def rootparse(p):
  return {(m[1],int(m[2])):tuple(map(int,m.groups()[2:])) for l in lines(p,'FINALPILLAR ')if (m:=re.search(r'FINALPILLAR (\S+) (\d+) frame (\d+) root (-?\d+) (-?\d+) (-?\d+) yaw (\d+) heading (\d+) hp (\d+) walls (\d+) motionp (\d+) drop (\d+)',l))}
 direct=rootparse(d);near=rootparse(n)
 for key,val in a.items():
  if val[-1]:continue
  opts=[(abs(x[1]-key[1]),x,v) for x,v in nn.items() if x[0]==key[0] and v[-1]>0 and near[x][1:4]==direct[key][1:4] and near[x][5:7]==direct[key][5:7]]
  assert opts,key
  delta,kk,v=min(opts);assert delta<=16
  print(f,'unsampled pose',key,'rechecked at nearby angle',kk,v[-1],'calls, zero inside')
 print(f,'PASS pillar 308 direct poses (306 active), 353 supplementary poses, no strict interior; actual retail and diagnostic state records match')
