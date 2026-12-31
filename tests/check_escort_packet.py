"""Reproduce packet starvation and verify bounded native scene rendering."""
from pathlib import Path
import argparse,hashlib
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument('instrumented_old',type=Path)
p.add_argument('old_original',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v085/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v086/packet-prep/original-psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--baseline-full',type=Path)
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'calibration.c','escort_scene.h'}
s=(a.source_baseline/'calibration.c').read_text()
o=s.replace('uint32_t fernmask,fernpolys,farislets;} Trace;','uint32_t fernmask,fernpolys,farislets,packetbytes,packetpolys,packetdrops;} Trace;')
o=o.replace('  camera();g_trace.polys=0;','  camera();g_trace.polys=0;unsigned packet_before=g_trace.overflow;')
o=o.replace('  DrawSync(0);VSync(0);','  g_trace.packetbytes=(unsigned)(next-db[active].packets);g_trace.packetpolys=g_trace.polys;g_trace.packetdrops=g_trace.overflow-packet_before;\n  DrawSync(0);VSync(0);',1)
assert (a.instrumented_old.parent/'src/calibration.c').read_text()==o
io=files(a.instrumented_old.parent/'src');assert set(io)==set(old) and {k for k in old if old[k]!=io[k]}=={'calibration.c'}
assert (a.source_current/'calibration.c').read_text()==o.replace('#define PACKET_LEN (96*1024)','#define PACKET_LEN (112*1024)')
s=(a.source_baseline/'escort_scene.h').read_text()
f='static void escort_quad(Pos a,Pos b,Pos c,Pos d,int mat){'
o=s.replace(f,'/* Local dark corridor draw distance; avoid submitting wholly distant\n * geometry when the free camera looks back across the complete map. */\nstatic int escort_far(Pos a,Pos b,Pos c,int limit){return player.z>=4750&&depth(a)>limit&&depth(b)>limit&&depth(c)>limit;}\n'+f)
o=o.replace(f,f+'if(escort_far(a,b,c,2500)&&depth(d)>2500)return;')
f='static void escort_glowtri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2){'
o=o.replace(f,f+'\n if(escort_far(a,b,c,2500))return;')
assert o==(a.source_current/'escort_scene.h').read_text()
print('PASS renderer correction only: 96 ->112 KiB per packet buffer, 12-byte completed-frame counters, conservative wholly-distant (>2500 camera depth) Area13 quad/triangle culling only at z>=4750; near mesh, gameplay, actors, textures and other sources exact')
h=a.old_harness.read_text();q=a.new_harness.read_text()
h=h.replace('uint32_t fernmask,fernpolys,farislets;} Trace;','uint32_t fernmask,fernpolys,farislets,packetbytes,packetpolys,packetdrops;} Trace;')
start=' if(argc>4&&!strcmp(argv[4],"escortpacket")){';end=' if(argc>4&&!strcmp(argv[4],"menuatlas")){'
assert q.count(start)==1 and q[:q.index(start)]==h[:h.index(end)] and q[q.index(end):]==h[h.index(end):]
print('PASS harness only extends trace tail and adds optional controller stress; normal 240 test route exact')
def lines(d,tag):return [l.split() for l in (d/'trace.log').read_text().splitlines() if l.startswith(tag)]
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
for fmt in ('exe','cue'):
 b=a.instrumented_old/f'escortpacket-{fmt}';c=a.capture_root/f'escortpacket-{fmt}';bo=a.old_original/f'escortpacket-{fmt}'
 old=lines(b,'PACKET ');new=lines(c,'PACKET ');os=lines(b,'PACKETSUMMARY ');ns=lines(c,'PACKETSUMMARY ');orig=lines(bo,'PACKETSUMMARY ')
 assert len(old)==len(new)==2816 and len(os)==len(ns)==22
 assert [x[:7] for x in old]==[x[:7] for x in new]
 assert [x[:12] for x in os]==[x[:12] for x in ns]
 assert all(int(x[8])<=98304 for x in old) and all(int(x[8])<=114688 for x in new)
 assert max(int(x[8]) for x in old)==98304 and max(int(x[8]) for x in new)==94572
 assert sum(int(x[-1]) for x in old)==401613 and sum(int(x[-1])>0 for x in old)==431
 assert all(int(x[-1])==0 for x in new) and all(int(x[-3])==0 for x in ns)
 assert lines(b,'PACKETTOTAL ')==[['PACKETTOTAL','overflow','401613','cap','98304']]
 assert lines(c,'PACKETTOTAL ')==[['PACKETTOTAL','overflow','0','cap','114688']]
 # Uninstrumented original baseline independently reproduces early orbit
 # drop totals; the telemetry itself is not causing the failure.
 assert [x[:12]+[x[-3]] for x in orig[:8]]==[x[:12]+[x[-3]] for x in os[:8]]
 print(f'PASS {fmt}: 22 actual full camera orbits (2816 sampled simulation frames), 401,613 rejected submissions across 431 frames ->0. Completed-frame packet high-water 98,304 (saturated) ->94,572 of114,688; 20,116 bytes measured margin. Controller position, yaw, health, zoom and frame sequence exact.')
 r=rgb(b/'escortpacket-interior-center-008.ppm')[11:43,18:82]
 rr,gg,bb=r.transpose(2,0,1);mask=((rr>100)&(rr>gg*1.6)&(rr>bb*1.8))|((rr>100)&(gg>100)&(bb>110))
 assert int(mask.sum())==615
 fs=sorted(b.glob('*.ppm'));assert len(fs)==352
 counts=[0,0];mins=[615,615];sums=[0,0]
 for f in fs:
  for i,d in enumerate((b,c)):
   im=rgb(d/f.name)
   other=(a.instrumented_old if i==0 else a.capture_root)/f'escortpacket-{"cue" if fmt=="exe" else "exe"}'/f.name
   assert np.array_equal(im,rgb(other))
   x=int(((im[11:43,18:82]==r).all(2)&mask).sum())
   counts[i]+=x==615;mins[i]=min(mins[i],x);sums[i]+=x
 assert counts==[297,352] and mins==[0,615] and sums==[182655,216480]
 print(f'PASS {fmt}: all 352 sampled native screenshots preserve the 615 known HUD pixels exactly, versus 297/352 before (55 absent entirely); EXE/CUE captures identical.')
if not a.skip_full:
 for fmt in ('exe','cue'):
  log=(a.capture_root/f'test-{fmt}.log').read_text()
  assert sum(l.startswith('PASS') for l in log.splitlines())==240
  for phrase in ('PASS C witch 600 VBlanks, updates 300 max polygons 1287 overflow 0','PASS C pond 600 VBlanks, updates 300 max polygons 934 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','PASS C raised stone threshold reached, no inferred nest delivery','PASS C last local lower passage reached at unchanged 4/5','PASS C selector replay restores escort opening and all local state'):
   assert phrase in log,phrase
  print(f'PASS {fmt}: 240 controls and prior budgets retained')
if a.baseline_full:
 paths=sorted(x for x in a.capture_root.glob('*.ppm') if not x.name.startswith('escort-') and (a.baseline_full/x.name).is_file())
 assert len(paths)>100
 diff=[x.name for x in paths if x.read_bytes()!=(a.baseline_full/x.name).read_bytes()]
 assert not diff,diff
 print(f'PASS {len(paths)} matching full-suite non-Area13 capture files byte-identical across old/new build')
