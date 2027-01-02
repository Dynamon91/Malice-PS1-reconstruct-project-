from pathlib import Path
from PIL import Image
import re,sys,numpy as np
b,c,bright,dark=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {x for x in a if a[x]!=z[x]}=={'moon_light_field.h'}
words=lambda p:[int(x,16)for x in re.findall(r'0x[0-9a-fA-F]{6}',p.decode())]
o,n=words(a['moon_light_field.h']),words(z['moon_light_field.h'])
assert len(o)==len(n)
print('PASS source-only local light field change;',sum(x!=y for x,y in zip(o,n)),'changed RGB nodes')
for fmt in ('exe','cue'):
 lines=lambda p,k:[x for x in(p/'trace.log').read_text().splitlines()if x.startswith(k)]
 norm=lambda l:re.sub(r' (?:polys|bytes|max polygons|peak) \d+','',l)
 x=b/'build'/f'mooncam-proof-v238-{fmt}';y=c/'build'/f'moonshade-v239-{fmt}'
 for k in ('MOONCORRIDOR ','MOONPACKET ','MOONBENCH '):assert list(map(norm,lines(x,k)))==list(map(norm,lines(y,k))),k
 p,q=lines(x,'MOONPACKET '),lines(y,'MOONPACKET ');assert len(p)==len(q)==768 and all(l.endswith('drop 0')for l in q)
 print(fmt,'PASS 768 orbit packets and native physical route/benchmarks exact, zero drops')
 for old,new,num in [('mooncam-proof','moonshade',56),('full','full',320),('moonload','moonload',9)]:
  x=b/'build'/f'{old}-v238-{fmt}';y=c/'build'/f'{new}-v239-{fmt}';names=sorted((x/'build').glob('*.ppm'));assert len(names)==num;changed=[];pixels=0
  for p in names:
   q=y/'build'/p.name;d=np.asarray(Image.open(p));e=np.asarray(Image.open(q))
   u=np.asarray(Image.open(bright/'build'/f'{new}-v239-exe/build'/p.name));v=np.asarray(Image.open(dark/'build'/f'{new}-v239-exe/build'/p.name))
   diff=np.any(d!=e,axis=2);support=np.any(d!=u,axis=2)|np.any(d!=v,axis=2)
   assert not (diff&~support).any(),p.name
   if diff.any():changed.append(p.name);pixels+=int(diff.sum())
   if fmt=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  if old=='full':
   assert all(n.startswith('moon-')for n in changed);k=('PASS ','FLY ','FRONTPHASE','BIRD ');assert len(lines(x,k))==250 and lines(x,k)==lines(y,k)
  if old=='moonload':
   assert changed==['moonload-corridor.ppm'];assert lines(x,('MOONLOAD ','MOONPHASE '))==lines(y,('MOONLOAD ','MOONPHASE '))
  print(fmt,'PASS',old,num,'views,',len(changed),'changed',pixels,'pixels entirely inside two independent render marker footprints')
 p=b/'build'/f'endurance-v238-{fmt}';q=c/'build'/f'endurance-v239-{fmt}';a,z=lines(p,('STRESS ','PASS STRESS ')),lines(q,('STRESS ','PASS STRESS '));assert len(a)==len(z)==30
 normstress=lambda l:re.sub(r'peakbytes \d+|peakpoly \d+|\d+ requested VBlanks|maxpoly \d+','',l);assert list(map(normstress,a))==list(map(normstress,z));print(fmt,'PASS endurance physical states exact;',z[-1])
