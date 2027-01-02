from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,r,mo,mn,wd,pn,prev,wdprev,pprev,vr=map(Path,sys.argv[1:11])
def arr(s):return np.array(Image.open(s).convert('RGB'))
def mask(a,b):return (a!=b).any(2)
def records(p):
 return [l for l in p.read_text().splitlines() if l.startswith(('PASS ','LID ','FLY ','FRONTPHASE','BIRD '))]
def normalize(l):return re.sub(r'(?:packetbytes |max polygons )\d+','',l)
def src(root):return {p.name:p.read_bytes() for p in (root/'src').iterdir()if p.is_file()}
a,c=src(b),src(r);assert a.keys()==c.keys();assert {k for k in a if a[k]!=c[k]}=={'day_alice_model.h','day_alice_textures.h','day_alice_half_lid_texture.h'}
# No eye pixel is edited; the new hair lock only affects the outer 13 columns.
for name,file,offset,count in [('day_alice_face','day_alice_textures.h',0,622),('day_alice_blink','day_alice_textures.h',0,622),('day_alice_half_lid','day_alice_half_lid_texture.h',23,450)]:
 def words(p):
  s=(p/'src'/file).read_text();i=s.index(name);j=s.index('};',i);return [int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',s[i:j])]
 x,y=words(b),words(r);d=[i for i,(u,v) in enumerate(zip(x,y)) if u!=v]
 assert len(d)==count and all(min(i%64,63-i%64)<=12 and 16<=i//64+offset<=48 for i in d)
 assert all(not (((x[i]>>5)&31)>(x[i]&31)*1.1 and ((x[i]>>5)&31)>((x[i]>>10)&31)*1.1) for i in d)
print('PASS only temple material and removal of six detached side triangles; shell and gameplay source unchanged, eye colors preserved')
for mode in ['full','phase']:
 oldname='full-v228' if mode=='full' else 'fringe-v228-phase';newname='full-v229' if mode=='full' else 'side-v229-phase'
 paths=[b/'build'/f'{oldname}-exe',r/'build'/f'{newname}-exe',mo/'build'/f'side-v229-{mode}-exe',mn/'build'/f'side-v229-{mode}-exe']
 base=records(paths[0]/'trace.log');cand=records(paths[1]/'trace.log')
 assert len(base)==len(cand)
 assert list(map(normalize,base))==list(map(normalize,cand))
 assert list(map(normalize,records(paths[2]/'trace.log')))==list(map(normalize,base)) and records(paths[3]/'trace.log')==cand
 print('PASS',mode,len(base),'native records equal after normalizing render-only packet/polygon counts')
 if mode=='phase':
  dif=[int(re.search(r'packetbytes (\d+)',x)[1])-int(re.search(r'packetbytes (\d+)',y)[1]) for x,y in zip(cand,base) if x.startswith('LID ')]
  assert len(dif)==224 and all(l.endswith('drop 0')for l in cand if l.startswith('LID '))
  assert dif==[-192]*224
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
 print('PASS',mode,len(views),'views / format;',changed,'changed;',total,'pixels all within actual face marker union; EXE / CUE exact')
 for p in paths[:2]:assert records(p/'trace.log')==records(Path(str(p).replace('-exe','-cue'))/'trace.log')
def lines(p,key):return [l for l in p.read_text().splitlines()if l.startswith(key)]
for f in ['exe','cue']:
 total=inside=0;poses=active=0
 for n in [-120,110,-230,250]:
  path=r/'build'/f'wedge-v229-{n}-{f}'/'trace.log';diag=wd/'build'/f'wedge-v229-{n}-{f}'/'trace.log';previous=prev/'build'/f'wedge-v227-{n}-{f}'/'trace.log'
  ls=lines(path,'FIRECORRIDOR ');ds=lines(diag,'FIRECORRIDOR ');bs=lines(previous,'FIRECORRIDOR ')
  norm=lambda l:re.sub(r' polys \d+','',l)
  assert len(ls)==len(ds)==len(bs)==84 and ls==ds and list(map(norm,ls))==list(map(norm,bs))
  vals=[tuple(map(int,re.search(r'samples (\d+) inside (\d+) feet (\d+) hair (\d+)',l).groups())) for l in lines(diag,'WEDGEVERT ')]
  total+=sum(t[0]for t in vals);inside+=sum(t[1]for t in vals);poses+=len(vals);active+=sum(t[0]>0 for t in vals)
  assert all(t[1:]==(0,0,0) for t in vals)
 assert (poses,active,inside)==(148,146,0) and total<=500196
 print(f,'PASS wedge 148 poses/146 active,',total,'repeated vertex calls, zero strict interior; all routes normalized exact')
 old=prev/'build'/f'finalpillar-retail-v227-{f}'/'trace.log';new=r/'build'/f'finalpillar-retail-v229-{f}'/'trace.log'
 before=lines(old,'FINALPILLAR ');after=lines(new,'FINALPILLAR ')
 norm=lambda l:re.sub(r' motionp \d+','',l)
 assert len(before)==len(after)==308 and list(map(norm,before))==list(map(norm,after))
 d=pn/'build'/f'finalpillar-direct-v229-{f}'/'trace.log';n=pn/'build'/f'finalpillar-near-v229-{f}'/'trace.log'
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
 l=lines(vr/'build'/f'lock-vram-{f}'/'trace.log','LIDVRAM ')
 assert len(l)==1 and 'loads 1 bad-strip 0 bad-upper 0 bad-lower 0' in l[0] and 'bad-face 0 bad-blink 0 later 1' in l[0]
 print(f,'PASS actual strip, adjacent open and closed face readback exact;',l[0])
