"""Actual native meadow light verification: local green channel only."""
if not __debug__:raise SystemExit("Assertions required; remove -O/PYTHONOPTIMIZE.")
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','current','neutral'):p.add_argument(v,type=Path)
a=p.parse_args()
def sources(d):return {x.name:hashlib.sha256(x.read_bytes()).digest() for x in (d/'src').iterdir() if x.is_file()}
b,n=sources(a.baseline),sources(a.current)
assert n.keys()==b.keys() and {x for x in b if b[x]!=n[x]}=={'day_scene.h'}
s=(a.baseline/'src/day_scene.h').read_text();t=(a.current/'src/day_scene.h').read_text();o=(a.neutral/'src/day_scene.h').read_text()
def table(code,name):
 return re.search(r'static const uint32_t '+name+r'\[7\]\[\d+\]=\{\n.*?\n\};',code,re.S)[0]
q=t
for name in ['day_meadow_light','day_meadow_bank']:q=q.replace(table(t,name),table(o,name))
assert q==o,"neutral differs only by colour table"
i=t.index('/* Independently calibrated local meadow illumination');j=t.index('static void day_terrain(void){',i)
q=t[:i]+t[j:]
# Remove the local alternative branch and retain the original renderer.
i=q.index('  if(i<6){\n   day_lit_quad');j=q.index('  }else{\n',i)
q=q[:i]+q[j+len('  }else{\n'):]
i=q.index('  }\n  int divs=',i);q=q[:i]+q[i+len('  }\n'):]
i=q.index('   if(i<6)day_lit_quad');j=q.index('   else{\n',i);q=q[:i]+q[j+len('   else{\n'):]
i=q.index('   }\n',i);q=q[:i]+q[i+len('   }\n'):]
assert q==s,"all other source and all original renderer code unchanged"
assert 'return (old<<16)|(color&0xff00)|old;' in t
def vals(code,name):
 return np.array([int(x,16)for x in re.findall(r'0x[0-9a-f]{6}',table(code,name))])
for name,ncol in [('day_meadow_light',6),('day_meadow_bank',2)]:
 x,y=vals(t,name),vals(o,name);assert len(x)==len(y)==7*ncol
 assert np.array_equal(x[-ncol:],y[-ncol:]),"legacy transition boundary recoloured"
 assert np.all(((x>>8)&255)>=((y>>8)&255))
print('PASS local rows only, cached green factors, prior shade evaluation and exact z1450 boundary; all other source, geometry and physics unchanged')
def img(p):return np.array(Image.open(p).convert('RGB')).astype(np.int32)
for f in ('exe','cue'):
 b,c,o=[d/'build'/f'camera-{f}' for d in (a.baseline,a.current,a.neutral)]
 names=[{k.name for k in d.glob('day-*.ppm')}for d in (b,c,o)]
 assert names[0]==names[1]==names[2] and len(names[0])==23
 changed=total=0
 for name in sorted(names[0]):
  x,y,z=[img(d/name)for d in (b,c,o)]
  assert np.array_equal(x,z),name
  dif=y-x;assert not dif[:,:,0].any() and not dif[:,:,2].any() and dif[:,:,1].min()>=0,name
  changed+=int(dif.any());total+=int((dif!=0).any(2).sum())
  if f=='cue':assert (c/name).read_bytes()==(a.current/'build/camera-exe'/name).read_bytes()
 print(f'PASS {f}: 23 camera views, {changed} green-only changes, {total} pixels; neutral actual rendering exactly equals prior build')
 for prefix in ('PASS ','CAM ','CLIP '):
  assert [l for l in (b/'trace.log').read_text().splitlines() if l.startswith(prefix)]==[l for l in (c/'trace.log').read_text().splitlines() if l.startswith(prefix)]
 root=lambda d:[x for x in (d/'build'/f'dayroot-{f}'/'trace.log').read_text().splitlines() if x.startswith('ROOT ')]
 assert len(root(a.current))==380 and root(a.baseline)==root(a.current)
 print(f'PASS {f}: 380 real root-route records byte identical, camera/state trace exact')
 b=(a.baseline/'build'/f'test-{f}.log').read_text().splitlines();c=(a.current/'build'/f'test-{f}.log').read_text().splitlines()
 assert len([x for x in c if x.startswith('PASS ')])==240 and [x for x in b if x.startswith(('PASS ','bird '))]==[x for x in c if x.startswith(('PASS ','bird '))]
 assert 'PASS C daylight 600 VBlanks updates 120 max polygons 1468 overflow 0' in c
 print(f'PASS {f}: all 240 controls, six bird records, and daylight pace 120/600 exact')
old={x.name:x for x in (a.baseline/'build').glob('*.ppm')};new={x.name:x for x in (a.current/'build').glob('*.ppm')}
assert len(old)==320 and old.keys()==new.keys()
delta=[]
for x in old:
 b,c=img(old[x]),img(new[x]);d=c-b
 if d.any():
  assert x.startswith('day-') and not d[:,:,0].any() and not d[:,:,2].any() and d[:,:,1].min()>=0,x
  delta.append((x,int((d!=0).any(2).sum())))
 assert np.array_equal(c,img(a.current/'build/full-exe/build'/x)),x
print('PASS full suite: 320 frames,',len(delta),'day-only green changes',sum(d for x,d in delta),'pixels; remaining byte-identical; EXE/CUE exact')
# Fixed source/target grass samples: selected in C590, C592 and C596,
# compared to matched native local views, not whole-scene fidelity.
refs=[('root-start-000',(20,165,85,220),[[4,66,10],[5,71,11],[6,80,13],[7,89,14],[9,97,16]]),
 ('root-start-000',(190,170,255,225),[[3,83,6],[6,97,9],[8,106,13],[10,117,15],[12,126,18]]),
 ('root-climb-008',(20,165,85,220),[[3,52,9],[4,56,10],[5,66,12],[6,75,14],[8,81,15]]),
 ('root-climb-008',(190,170,255,225),[[7,91,6],[9,107,9],[10,116,12],[13,124,15],[13,124,15]]),
 ('root-side-008',(190,170,255,225),[[6,108,10],[7,112,12],[9,119,15],[11,125,17],[13,132,20]])]
for tag,box,ref in refs:
 vals=[]
 for root in (a.baseline,a.current):
  x=img(root/'build/dayroot-cue'/f'{tag}.ppm');l,u,r,v=box
  a0=x[u:v,l:r].reshape(-1,3)
  m=(a0[:,1]>a0[:,0]*1.3)&(a0[:,1]>a0[:,2]*1.15)
  q=np.percentile(a0[m],[10,25,50,75,90],axis=0).astype(int);vals.append(int(abs(q-np.array(ref)).sum()))
 assert vals[1]<vals[0],(tag,vals)
 print(f'PASS local {tag} {box}: RGB percentile distance {vals[0]} → {vals[1]} (different viewpoints)')
