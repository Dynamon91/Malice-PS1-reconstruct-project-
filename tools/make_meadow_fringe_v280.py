"""Independent native low folded blade fringe, from supplied C710–718.
Two estimated material clearing anchors; no original positions claimed."""
import sys,math,random
from pathlib import Path
rng=random.Random(280)
rows=[]
for patch,(cx,cz,rx,rz,n) in enumerate([(980,4110,174,103,34),(1295,4306,130,116,26)]):
 for k in range(n):
  t=(k+rng.uniform(-.26,.26))*math.tau/n
  # The observed key route is clear in this reconstruction. Avoid a
  # visual obstruction of the real tested boot path near x=1000.
  x=cx+math.cos(t)*rx;z=cz+math.sin(t)*rz
  if patch==0 and abs(x-1001)<58:continue
  # offset the narrow folded blade inward; stay within the bank top.
  dx=-math.cos(t);dz=-math.sin(t);tx=-dz;tz=dx
  L=rng.randint(35,52);w=rng.randint(10,16);h=rng.randint(11,18);tw=rng.uniform(-8,8)
  a=(round(x+tx*w),-1,round(z+tz*w));b=(round(x-tx*w),-1,round(z-tz*w))
  m=(round(x+dx*L*.48+tx*tw*.5),-h,round(z+dz*L*.48+tz*tw*.5))
  tip=(round(x+dx*L+tx*tw),-h//2,round(z+dz*L+tz*tw))
  vs=[a,b,m,tip]
  if all(710<=v[0]<=1460 and 3980<=v[2]<=4460 for v in vs):rows.append((patch,vs))
p=Path(sys.argv[1])/'src/day_later_meadow_fringe.h'
p.write_text('/* Independent low meadow fringe; static positions within established support. */\nstatic const short meadow_fringe[][13]={\n'+',\n'.join('{'+','.join(map(str,[g]+[n for v in vs for n in v]))+'}' for g,vs in rows)+'\n};\n')
print(len(rows),'blades',sum(g==0 for g,_ in rows),sum(g==1 for g,_ in rows))
