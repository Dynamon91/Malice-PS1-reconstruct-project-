#!/usr/bin/env python3
"""Verify the wider free glove and confirm that the carried grip/contacts stay unchanged."""
from pathlib import Path
import re,sys,hashlib
import numpy as np
from PIL import Image
old,new,omit,diag=map(Path,sys.argv[1:5])
def files(p):return {f.name:hashlib.sha256(f.read_bytes()).digest()for f in (p/'src').iterdir()if f.is_file()}
a,b,c=map(files,(old,new,omit))
assert a.keys()==b.keys()==c.keys() and {n for n in a if a[n]!=b[n]}=={'day_alice_model.h'}
def strip(p):
 s=(p/'src/day_alice_model.h').read_text()
 if p==new:
  i=s.index('/* User still 10 shows a wider angular free ivory glove');j=s.index('static void day_a_hand',i);s=s[:i]+s[j:]
  return s.replace(' if(!gripping){day_a_free_hand(w,side);return;}',' if(!gripping)return;')
 return s.replace('static void day_a_hand(Pos w,int side,int gripping){\n','static void day_a_hand(Pos w,int side,int gripping){\n if(!gripping)return;\n')
assert strip(old)==strip(new)==(omit/'src/day_alice_model.h').read_text()
print('PASS only the free glove draw changes; the previous gripping hand, wrist, animation, textures, and physics source are exact')
def d(root,m,f):return root/'build'/f'{m}-{f}'
def cap(p,pattern='*.ppm'):return {f.name:f for f in (p/'build').glob(pattern)}
def pic(x):return np.array(Image.open(x).convert('RGB'))
def lines(p,tags):return [l for l in (p/'trace.log').read_text().splitlines() if l.startswith(tags)]
def norm(l):return re.sub(r'(polys|polygons|packetbytes|bytes|peak)\s*\d+',r'\1 N',l)
for f in ('exe','cue'):
 for mode,count,want in [('humanphaseexact',8,(6,334,130)),('humanwalk',31,(27,364,77))]:
  roots=[d(r,mode,f)for r in (old,new,omit)];a,b,c=[cap(p,'human*.ppm') for p in roots];assert a.keys()==b.keys()==c.keys() and len(a)==count
  ls=[lines(p,('HUMANEXACT','HUMANWALK'))for p in roots];assert [norm(x)for x in ls[0]]==[norm(x)for x in ls[1]]==[norm(x)for x in ls[2]] and len(ls[1])==count
  n=px=extent=0
  for name in sorted(a):
   u,v,z=[pic(t[name])for t in (a,b,c)];delta=np.any(u!=v,2);support=np.any(u!=z,2)|np.any(v!=z,2)
   assert not (delta&~support).any(),name
   n+=int(delta.any());px+=int(delta.sum());extent=max(extent,int(support.sum()))
  assert (n,px,extent)==want
  print(f,mode,'PASS exact state; actual free-glove marker-local support;',count,'views;',n,'changed;',px,'pixels; maximum support',extent)
 # Absolute-phase frontal pale footprint and side view are independently isolated.
 pa,pb,pc=[d(r,'humanphaseexact',f) for r in (old,new,omit)]
 for angle,want in ((3,(93,13,12,123,17,13)),(4,(67,10,10,101,14,12)),(5,(71,11,11,74,12,11))):
  name=f'humanexact-{angle}.ppm';a,b,c=[pic(p/'build'/name).astype(int)for p in (pa,pb,pc)];t=[]
  for x in (a,b):
   m=np.any(x!=c,2)&(x.min(2)>120)&(x.max(2)-x.min(2)<100);ys,xs=np.where(m);t.extend((m.sum(),xs.max()-xs.min()+1,ys.max()-ys.min()+1))
  assert tuple(t)==want; print(f,'pale glove angle',angle,tuple(t))
 roots=[d(r,'full',f)for r in (old,new)];a,b=map(cap,roots);assert a.keys()==b.keys() and len(a)==320
 ls=[lines(p,('PASS','BIRD','bird ','FLY'))for p in roots];assert list(map(norm,ls[0]))==list(map(norm,ls[1])) and sum(l.startswith('PASS')for l in ls[1])==240
 ds=[np.any(pic(a[n])!=pic(b[n]),2).sum() for n in a];assert (sum(v>0 for v in ds),sum(ds),max(ds))==(183,5550,85)
 print(f,'full PASS 240 controls, bird/flyer records exact except render counters; 320 images; 183 changed, 5550 pixels, maximum 85 per image. The targeted actual marker independently proves support.')
 for mode,tags,count,peak in [('escortpacket2',('PACKET ','PACKETSUMMARY','PACKETTOTAL','PASS'),2816,101688),('sandplant',('SANDPACKET ','SANDPACKETSUMMARY','SAND','PASS'),256,61148),('firecorridor',('FIREPACKET ','FIREPACKETSUMMARY','FIREBENCH','PASS'),512,67696)]:
  ls=[lines(d(r,mode,f),tags)for r in (old,new)]
  assert list(map(norm,ls[0]))==list(map(norm,ls[1]))
  packet=[x for x in ls[1]if x.startswith(('PACKET ','SANDPACKET ','FIREPACKET '))];assert len(packet)==count
  assert max(int(v)for x in ls[1]for v in re.findall(r'\b(?:bytes|peak) (\d+)',x))==peak
  assert all(int(v)==0 for x in ls[1]for v in re.findall(r'\b(?:drop|overflow) (\d+)',x))
  print(f,mode,count,'actual packet/state records; peak',peak,'zero drops; benchmark timing identical')
 for mode in ('moonhazard-pace','moonhazardclose-pace'):
  roots=[d(r,mode,f)for r in(old,new)];ls=[lines(p,('HAZARD ',))for p in roots];assert list(map(norm,ls[0]))==list(map(norm,ls[1])) and len(ls[1])==294
  timings=lambda p:re.findall(r'HAZARDPACE \w+ updates (\d+) VBlanks (\d+)',(p/'trace.log').read_text())
  t,u=map(timings,roots);assert len(t)==len(u)==3 and all(a[0]==b[0] and int(b[1])-int(a[1])<=1 for a,b in zip(t,u))
  print(f,mode,'exact tested contact/damage sequence and only +1 normal orbit VBlank (close unchanged):',t,u)
 for m in ['moonpillarallfast','moonpillarallnearangle']:
  s=(d(diag,m,f)/'trace.log').read_text();a=[tuple(map(int,x))for x in re.findall(r'PILLARCONTACT \S+ \d+ actual vertices (\d+) feet (\d+) hair (\d+) max depth (\d+)',s)];z=[tuple(map(int,x))for x in re.findall(r'PILLARENV \S+ \d+ nearest plane (-?\d+) below floor (-?\d+)',s)]
  assert len(a)==len(z)==72 and all(x==(0,0,0,0)for x in a) and max(x[0]for x in z)==-5 and max(x[1]for x in z)==-1 and sum(x[0]==-32768 for x in z)==(2 if m=='moonpillarallfast' else 0)
  print(f,m,'72/72 no interior vertex contacts, >=5 plane separation; 2 absent envelope samples rechecked' if m=='moonpillarallfast' else '72/72 no contacts, all actual envelope samples')
for m,pattern,count in [('full','*.ppm',320),('humanphaseexact','human*.ppm',8),('humanwalk','human*.ppm',31),('escortpacket2','escortpacket*.ppm',352),('sandplant','*.ppm',23),('firecorridor','*.ppm',58),('moonhazard-pace','*.ppm',40),('moonhazardclose-pace','*.ppm',40)]:
 a,b=[cap(d(new,m,f),pattern)for f in ('exe','cue')];assert a.keys()==b.keys() and len(a)==count and all(a[n].read_bytes()==b[n].read_bytes()for n in a)
 print(m,'EXE/CUE exact',len(a))
