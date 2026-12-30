"""Generate clipped water grid from provisional local pond outline.
No source pixels or original map coordinates. Each 192-unit tile has local UV.
"""
import math
CX,CZ,RX,RZ=-5950,5950,1650,1450
poly=[]
for i in range(40):
 a=2*math.pi*i/40
 k=1+.035*math.sin(3*a)+.02*math.sin(5*a)
 poly.append((CX+RX*k*math.cos(a),CZ+RZ*k*math.sin(a)))
def clip(points,axis,v,greater):
 out=[]
 for p,q in zip(points,points[1:]+points[:1]):
  a=p[axis]-v;b=q[axis]-v;inside=a>=0 if greater else a<=0;other=b>=0 if greater else b<=0
  if inside:out.append(p)
  if inside!=other:
   t=a/(a-b);out.append((p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1])))
 return out
tri=[]
for x in range(-7680,-4100,192):
 for z in range(4416,7488,192):
  p=poly[:]
  for axis,v,g in [(0,x,True),(0,x+192,False),(1,z,True),(1,z+192,False)]:
   if not p:break
   p=clip(p,axis,v,g)
  for i in range(1,len(p)-1):
   row=[]
   for a,b in (p[0],p[i],p[i+1]):
    row.extend([round(a),round(b),min(63,max(0,round((a-x)*63/192))),224+min(31,max(0,round((b-z)*31/192)))])
   tri.append(row)
with open('src/pond_water_mesh.h','w') as f:
 f.write('/* Generated clipped water tile mesh, local estimated coordinates. */\nstatic const short pond_water_mesh[][12]={\n')
 for row in tri:f.write('{'+','.join(map(str,row))+'},\n')
 f.write('};\n')
print(len(tri),'triangles')
