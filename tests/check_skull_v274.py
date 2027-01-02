from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,mo,mn,vr=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes() for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {n for n in a if a[n]!=z[n]}=={'day_textures.h','day_skull_mesh.h','day_scene.h'}
pat=r'(static const uint16_t day_skull_stone_tex_palette\[\d+\][^=]*=\{)(.*?)(\};\s*static const uint8_t day_skull_stone_tex_indices\[4096\][^=]*=\{)(.*?)(\};)'
aa,zz=a['day_textures.h'].decode(),z['day_textures.h'].decode();m,n=[re.search(pat,s,re.S)for s in (aa,zz)];assert aa[:m.start()]==zz[:n.start()] and aa[m.end():]==zz[n.end():]
def words(m):
 p=[int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',m.group(2))];i=[int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',m.group(4))];return len(p),[p[x] for x in i]
p,aa=words(m);q,zz=words(n);assert p==18 and len(aa)==len(zz)==4096 and all(zz)
print('PASS only local skull dictionary',p,'->',q,'entries,',sum(x!=y for x,y in zip(aa,zz)),'changed words')
p=r'(static const short skull_xy\[\]\[2\]=\{)(.*?)(\};)'
s,t=a['day_skull_mesh.h'].decode(),z['day_skull_mesh.h'].decode();m,n=[re.search(p,x,re.S)for x in (s,t)];assert s[:m.start()]==t[:n.start()] and s[m.end():]==t[n.end():];v,w=[np.array([list(map(int,x)) for x in re.findall(r'\{(-?\d+),(-?\d+)\}',k.group(2))]) for k in (m,n)]
tris=np.array([list(map(int,x)) for x in re.findall(r'\{(\d+),(\d+),(\d+)\}',re.search(r'skull_faces\[\]\[3\]=\{(.*?)\};',s).group(1))]);assert np.array_equal(v[:28],w[:28])
def area(x):
 a,b,c=x[tris].transpose(1,0,2);u=b-a;w=c-a;return u[:,0]*w[:,1]-u[:,1]*w[:,0]
assert np.all(area(v)*area(w)>0) and np.min(abs(area(w)))>=100
print('PASS fixed 28 outer vertices;',len(v),'vertices,',len(tris),'faces,',int(np.any(v!=w,axis=1).sum()),'moved; all orientations retained; min doubled area',int(np.min(abs(area(w)))))
s,t=a['day_scene.h'].decode(),z['day_scene.h'].decode();i=s.index('static void skull_cavity');j=s.index('static void day_skull_render');i2=t.index('static void skull_cavity');j2=t.index('static void day_skull_render');assert s[:i]==t[:i2] and s[j:]==t[j2:]
print('PASS only skull cavity tint, vertex table and stone definition; collision function unchanged')
lines=lambda d,k:[s for s in (d/'trace.log').read_text(errors='replace').splitlines() if s.startswith(k)]
def mask(a):
 r,g,b=a.transpose(2,0,1).astype(int);return (r>g+8)&(b>g+8)&(r>20)&(b>20)
for f in ('exe','cue'):
 for mode,num in [('full',322),('skull',72)]:
  x=b/'build'/('full-v273-'+f if mode=='full' else f'skull-v274-{f}');y=c/'build'/f'{mode}-v274-{f}';u=mo/'build'/f'{mode}-v274-exe';v=mn/'build'/f'{mode}-v274-exe'
  names=sorted((x/'build').glob('*.ppm' if mode=='full' else 'skull-*.ppm'));assert len(names)==num,(mode,len(names))
  changes=[];pixels=0
  for p in names:
   q=y/'build'/p.name;aa,zz,uu,vv=[np.array(Image.open(j)) for j in (p,q,u/'build'/p.name,v/'build'/p.name)]
   di=np.any(aa!=zz,axis=2);ms=(mask(uu)&~mask(aa))|(mask(vv)&~mask(zz));assert not(di&~ms).any(),(p.name,int((di&~ms).sum()))
   if di.any():changes.append(p.name);pixels+=int(di.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  k=('PASS ','BIRD ','FLY ','FRONTPHASE','LEG ','bird ','head ','exit ');assert lines(x,k)==lines(y,k)
  if mode=='skull':
   norm=lambda l:[re.sub(r' bytes \d+',' bytes x',s) for s in l]
   l1,l2=lines(x,'SKULLSTATE '),lines(y,'SKULLSTATE ');assert len(l1)==len(l2)==768 and norm(l1)==norm(l2)
   p1,p2=lines(x,'SKULLPEAK '),lines(y,'SKULLPEAK ');assert len(p1)==len(p2)==6
   assert [s.split()[-1] for s in p1]==[s.split()[-1] for s in p2]
   print(f,'PASS 768 actual orbital records exact except render packet byte count; peaks', [int(s.split()[-2]) for s in p1], '->', [int(s.split()[-2]) for s in p2], 'timing exact')
  print(f,'PASS',mode,num,'views',len(changes),'changes',pixels,'pixels isolated to actual skull markers; unchanged route')
 x=b/'build'/f'endurance-v273-{f}';y=c/'build'/f'endurance-v274-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
 y=vr/'build'/f'vr-v274-{f}';ll=lines(y,'SKULLVRAM ');assert len(ll)==2 and all('mismatch 0' in s and s.endswith('mismatch 0') for s in ll),ll
 print(f,'PASS GPU',*ll,sep='\n')
print('PASS native skull geometry, material and local render regression')
