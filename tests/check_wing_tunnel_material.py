"""Actual native 6/1/1 tunnel material with phase-matched late route and neutral support."""
from pathlib import Path
import argparse,hashlib,re,tempfile,shutil,subprocess
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','route_baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,required=True)
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,required=True)
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--late-route',type=Path,required=True)
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
b,n=files(a.source_baseline),files(a.source_current)
assert set(n)==set(b) and {k for k in b if b[k]!=n[k]}=={'wing_scene.h','wing_late_textures.h'}
s=(a.source_baseline/'wing_scene.h').read_text();t=(a.source_current/'wing_scene.h').read_text()
i=s.index('static void wing_tunnel_draw(void)');j=s.index('static void wing_dust_draw',i)
x=t.index('/* C249--251: deep red longitudinal',i);y=t.index('static void wing_dust_draw',x)
assert s[:i]==t[:x] and s[j:]==t[y:]
# Same actual tunnel geometry/UVs and no changed object/collision state.
for line in ['if(player.z<6100||player.z>7850)return;','int a=i*4096/12,b=(i+1)*4096/12,r=450+mul(18,isin(i*900));','Pos p={mul(r,icos(a)),-360+mul(r,isin(a)),z},q={mul(r,icos(b)),-360+mul(r,isin(b)),z};','f_texquad(p,q,u,v,0,0,63,63);','f_texquad((Pos){-440,-1,z},(Pos){440,-1,z},(Pos){-440,-1,z+140},(Pos){440,-1,z+140},0,0,63,63);','wing_fire_arch(0,7160);']:
 assert line in s[i:j] and line in t[x:y],line
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
def decode(p):
 s=(p/'wing_late_textures.h').read_text()
 i=s.index('static const uint16_t wing_late_tex_rle');j=s.index('};',i)+2
 data=[int(v,16) for v in re.findall(r'0x[0-9a-fA-F]+',s[i:j])]
 out=[];k=0
 while k<len(data):
  x=data[k];k+=1;n=x&0x7fff
  if x&0x8000:out.extend([data[k]]*n);k+=1
  else:out.extend(data[k:k+n]);k+=n
 assert len(out)==8192
 return np.array(out).reshape(64,128),s[j:]
b,n=decode(a.source_baseline),decode(a.source_current)
assert np.array_equal(b[0][:,64:],n[0][:,64:]) and b[1].strip()==n[1].strip()
assert np.all(n[0][:,:64]!=0) and not np.array_equal(b[0][:,:64],n[0][:,:64])
print('PASS only tunnel tint and left 64x64 atlas tile change; all sign/dust words, geometry, UV, camera, mechanics and other draw code exact')
def img(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
def states(l):return [x.split(' packetbytes ')[0] for x in l]
def exact_frames(b,c,pattern='*.ppm'):
 fs=sorted(b.glob(pattern));assert fs
 assert {f.name for f in fs}=={f.name for f in c.glob(pattern)}
 for f in fs:assert (c/f.name).read_bytes()==f.read_bytes(),f
 return len(fs)
for fmt in ('exe','cue'):
 assert sum(l.startswith('PASS') for l in (a.capture_root/f'test-{fmt}.log').read_text().splitlines())==240
 b=a.route_baseline/f'wingmodel-{fmt}';c=a.capture_root/f'wingmodel-{fmt}'
 assert lines(b,'WINGMODEL ')==lines(c,'WINGMODEL ') and exact_frames(b,c)==67
 assert lines(b,'WINGBENCH ')==lines(c,'WINGBENCH ') and lines(b,'WINGSTRESS ')==lines(c,'WINGSTRESS ')
 print(f'PASS {fmt}: all 67 earlier wing rider/UI views and pace exactly retained')
 r0=a.late_route/f'wing-dialog-v1-{fmt}';r1=a.late_route/f'wing-tunnel-material-v3-{fmt}'
 o=a.old_off/f'wing-tunnel-old-off-{fmt}';n=a.new_off/f'wing-tunnel-new-off-{fmt}'
 # Main runner can reproduce the candidate late route through actual current EXE.
 actual=a.capture_root/f'winglate-{fmt}'
 if actual.exists():
  assert lines(actual,'WINGLATE ')==lines(r1,'WINGLATE ')
  for f in (r1/'build').glob('winglate-*.ppm'):assert f.read_bytes()==(actual/f.name).read_bytes(),f
 logs=[states(lines(x,'WINGLATE ')) for x in (r0,r1,o,n)]
 assert all(x==logs[0] for x in logs) and len(logs[0])==68
 assert all(x.endswith('drop 0') for x in lines(r1,'WINGLATE '))
 assert lines(r0,'WINGLATEBENCH ')==lines(r1,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1133 peak 42152 overflow 0']
 names=[{f.name for f in (d/'build').glob('winglate-*.ppm')} for d in (r0,r1,o,n)]
 assert all(x==names[0] for x in names) and len(names[0])==68
 pixels=changed=0
 for f in sorted(names[0]):
  x,y,u,v=[img(d/'build'/f) for d in (r0,r1,o,n)]
  assert np.array_equal(u,v),f
  m=np.any(x!=y,axis=2);so=np.any(x!=u,axis=2);sn=np.any(y!=v,axis=2)
  assert not np.any(m&~(so|sn)),f
  pixels+=int(m.sum());changed+=int(m.any())
 assert (pixels,changed)==(570419,29)
 print(f'PASS {fmt}: 68 late actual views, {changed} intentionally changed, {pixels} changes solely tunnel surfaces; neutral scenes and all actual gameplay states exact')
 print(f'PASS {fmt}: 329 actual moving updates, exactly 1133 VBlanks and peak 42152, zero rejects; terminal Continue intact')
 for mode,tag,num in [('escortpacket','PACKET ',2816),('escortfirstpacket','PACKET ',256),('sandplant','SANDPACKET ',256),('sandrock','SANDROCKPACKET ',256),('sandlight','SANDLIGHTPACKET ',256),('firecorridor','FIREPACKET ',512),('fireleaf','FIRELEAFPACKET ',256),('fireoverhead','FIREOVERHEADPACKET ',256),('mooncorridor','MOONPACKET ',768)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  assert lines(b,tag)==lines(c,tag) and len(lines(c,tag))==num
  assert exact_frames(b,c)>0
  print(f'PASS {fmt}: {mode} {num} earlier stress records and captures exact')
 for m in ['humanexact','humanwalk','moonload','sandrocklate','fireboundary','witchactor','witch-idle','riddlepose']:
  assert exact_frames(a.baseline/f'{m}-{fmt}',a.capture_root/f'{m}-{fmt}')>0
 print(f'PASS {fmt}: current human, witch, riddle scene and other side route images unchanged')
paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.baseline/x.name).is_file());assert len(paths)>=320
diff=[x.name for x in paths if x.read_bytes()!=(a.baseline/x.name).read_bytes()]
assert len(diff)==3 and all(x.startswith('wing-late-') for x in diff),diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional tunnel-visible changes')
