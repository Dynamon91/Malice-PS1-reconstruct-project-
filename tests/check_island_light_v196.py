"""Island cap lighting: local renderer only, exact native omissions and controls."""
from pathlib import Path
import numpy as np
import sys,re
old,new,oldomit,newomit=map(Path,sys.argv[1:5])
for p in (old/'src').iterdir():
 if p.name!='day_scene.h':assert p.read_bytes()==(new/'src'/p.name).read_bytes(),p.name
a,b=[(p/'src/day_scene.h').read_text() for p in (old,new)]
i=b.index('/* Precomputed local grass tint');j=b.index('static void day_local_island(int id){',i)
table=b[i:j];assert len(re.findall(r'0x[0-9a-f]{6}',table))==36
b=b[:i]+b[j:]
b=b.replace('int u[8],v[8];const uint32_t *light=day_island_top_light[id];','int u[8],v[8],light[8];')
q='  u[i]=31+mul(30,cs);v[i]=31+mul(30,sn);\n }\n\n for(int i=0;i<8;i++){'
assert b.count(q)==1;b=b.replace(q,'  u[i]=31+mul(30,cs);v[i]=31+mul(30,sn);\n  if(detail)light[i]=clamp(96+mul(18,icos(ang-768)),76,116);\n }\n for(int i=0;i<8;i++){')
b=b.replace('u[i],v[i],light[8],light[i],light[k]);','u[i],v[i],164,light[i],light[k]);')
assert a==b
print('PASS only the four local cap light fields changed; 36 explicit precomputed colors consumed in both LODs, eliminating the old uninitialized distant-rim read; geometry, side material and collision unchanged')
def lines(p,tag):return [l for l in (p/'trace.log').read_text().splitlines() if l.startswith(tag)]
def img(p):
 b=p.read_bytes();assert b.startswith(b'P6\n320 240\n255\n') and len(b)==230415,p
 return np.frombuffer(b,dtype=np.uint8,offset=15).reshape(240,320,3)
def compare(a,b,c,d):
 n=changed=pixels=0;names=[]
 for p in sorted((a/'build').glob('*.ppm')):
  v,w,u,t=[img(q/'build'/p.name) for q in (a,b,c,d)]
  mask=np.any(v!=w,2);support=np.any(v!=u,2)|np.any(w!=t,2)
  assert np.array_equal(u,t) and not (mask&~support).any(),p.name
  if mask.any():names.append(p.name)
  n+=1;changed+=int(mask.any());pixels+=int(mask.sum())
 return n,changed,pixels,names
for fmt in ('exe','cue'):
 a,b,c,d=[p/'build'/f'{mode}-{fmt}' for p,mode in [(old,'invite-orbit3'),(new,'invite-orbit3'),(oldomit,'invite-orbit'),(newomit,'invite-orbit3')]]
 x=lines(a,('CAP ','FLIGHT '));assert len(x)==495 and x==lines(b,('CAP ','FLIGHT '))==lines(c,('CAP ','FLIGHT '))==lines(d,('CAP ','FLIGHT '))
 assert all(re.search(r'drops? 0$',l) for l in x)
 n,ch,pix,names=compare(a,b,c,d);assert n==386
 dist=sum(not n.startswith('flight-ride-') for n in names)
 print(fmt,'PASS 495 exact records, zero drops;',n,'matched views,',ch,'cap-top-only changes',pix,'pixels; actual omissions exact;',dist,'preflight/distant views changed')
 a,b,c,d=[p/'build'/f'{mode}-{fmt}' for p,mode in [(old,'full3'),(new,'full3'),(oldomit,'full'),(newomit,'full3')]]
 x,y,z,w=[lines(p,('PASS','bird ','FLY ')) for p in (a,b,c,d)]
 assert len(x)==len(y)==len(z)==len(w)==255 and x==y and z==w
 for u,v in zip(x,z):
  if u!=v:assert u.startswith('PASS C daylight 600 VBlanks updates 120 max polygons ') and v.startswith('PASS C daylight 600 VBlanks updates 120 max polygons ') and u.endswith('overflow 0') and v.endswith('overflow 0'),(u,v)
 n,ch,pix,names=compare(a,b,c,d);assert n==320 and all(s.startswith('day-') for s in names)
 print(fmt,'PASS 240 controls, all six bird and nine mounted flyer records; 320 ordinary native views;',ch,'day-cap-only changes',pix,'pixels;',320-ch,'exact')
 a,b,c,d=[p/'build'/f'island-horizon-{fmt}' for p in (old,new,oldomit,newomit)]
 for p in (a,b,c,d):assert 'ISLAND side=09acc1ce support=ffffffff' in lines(p,'ISLAND '),p
 for tag in ('PASS C horizon 128 orbit','PASS C horizon settles'):
  x,y,z,w=[lines(p,tag) for p in (a,b,c,d)];assert x and x==y==z==w
 n,ch,pix,names=compare(a,b,c,d)
 print(fmt,'PASS real island orbit 128 yaw increments, all 32 support edges and side atlas hash exact;',n,'matched route/orbit images,',ch,'cap-only changes',pix,'pixels')
for mode in ('invite-orbit3','full3','island-horizon'):
 a,b=[new/'build'/f'{mode}-{f}'/'build' for f in ('exe','cue')]
 files=list(a.glob('*.ppm'));assert all(p.read_bytes()==(b/p.name).read_bytes() for p in files)
 print(mode,'EXE/CUE',len(files),'matched native images, all exact')
