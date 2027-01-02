"""Independent native Gouraud bone material from user-supplied C694–696.
Warm flared ends, green/cyan shaft, shaded lower faces. No source pixels."""
from pathlib import Path
import sys
p=Path(sys.argv[1])/'src/day_scene.h';s=p.read_text()
a=s.index(' for(int j=0;j<7;j++)for(int i=0;i<8;i++){',s.index('static void day_bone_render'))
end=s.index(' if(!(day_keymask&2))',a)
# Order is the existing octagonal rim (top at index 6); the same
# 128 front/closed triangle vertices are submitted with per-vertex colours.
colors=[]
base=[(235,143,35),(210,153,41),(150,169,86),(122,168,113),(122,168,113),(150,169,86),(210,153,41),(235,143,35)]
shade=[.63,.43,.33,.42,.70,.89,1.0,.90]
for tr in base:
 row=[]
 for i,f in enumerate(shade):
  r,g,b=tr;cool=[-15,-22,-12,-6,8,7,0,-12][i]
  c=(max(0,min(255,round(r*f+cool))),max(0,min(255,round(g*f+max(0,-cool//2)))),max(0,min(255,round(b*f-cool))))
  row.append('0x%02x%02x%02x'%c)
 colors.append('{'+','.join(row)+'}')
new=' static const unsigned bone_light[8][8]={'+',\n'.join(colors)+'};\n'
new+=''' for(int j=0;j<7;j++)for(int i=0;i<8;i++){int k=(i+1)&7;
  day_leaf_tri(r[j][i],r[j][k],r[j+1][i],bone_light[j][i],bone_light[j][k],bone_light[j+1][i]);
  day_leaf_tri(r[j][k],r[j+1][k],r[j+1][i],bone_light[j][k],bone_light[j+1][k],bone_light[j+1][i]);}
 for(int i=0;i<8;i++){int k=(i+1)&7;
  day_leaf_tri((Pos){DAY_BONE_X,DAY_BONE_Y+28,DAY_BONE_Z-145},r[0][i],r[0][k],0x98621e,bone_light[0][i],bone_light[0][k]);
  day_leaf_tri((Pos){DAY_BONE_X,DAY_BONE_Y+28,DAY_BONE_Z+145},r[7][i],r[7][k],0x98621e,bone_light[7][i],bone_light[7][k]);}
'''
p.write_text(s[:a]+new+s[end:])
