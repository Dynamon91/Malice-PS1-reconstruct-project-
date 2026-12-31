"""Repaint only the 64x64 feline facial material, from visual observations.
No video pixels or original game assets are used. UV: head front half arc.
"""
from pathlib import Path
import re
from PIL import Image,ImageDraw
def make_face():
 face=Image.new('RGB',(64,64),'#c93a13')
 d=ImageDraw.Draw(face)
 # Broad white cheek crescents, extending around the lateral head.
 for flip in (False,True):
  def poly(pts,c):
   d.polygon([(63-x if flip else x,y) for x,y in pts], fill=c)
  poly([(0,23),(8,15),(16,19),(28,31),(32,40),(30,62),(4,63),(0,56)],'#dce7dc')
  poly([(0,38),(11,49),(26,45),(31,54),(27,63),(0,63)],'#b9bbcc')
  # Dark outer eyelid and vivid green iris, angled down toward nose.
  poly([(7,25),(13,19),(23,22),(30,32),(27,41),(17,43),(8,36)],'#2b3226')
  poly([(9,27),(15,23),(23,25),(27,32),(24,38),(17,39),(11,34)],'#4a991f')
  poly([(14,25),(20,24),(24,28),(22,38),(17,39),(14,33)],'#73d33a')
  poly([(19,25),(23,27),(23,36),(19,38),(17,33)],'#102a19')
  poly([(13,27),(17,26),(18,30),(14,31)],'#efffee')
  poly([(0,0),(7,0),(12,9),(8,17),(0,10)],'#33180e')
  poly([(18,0),(23,0),(25,12),(21,16)],'#2d170d')
 # red forehead tapers into the nasal bridge; narrow stripes stop at brow
 d.polygon([(29,0),(34,0),(35,17),(32,25),(29,17)],fill='#4a1b0c')
 d.polygon([(24,12),(32,18),(39,12),(35,30),(32,41),(28,30)],fill='#c93a13')
 d.polygon([(27,43),(36,43),(39,57),(32,63),(25,57)],fill='#e8f0df')
 return face

if __name__=="__main__":
 face=make_face()
 # retain alpha-independent native RGB555 4096 words
 a=[]
 for r,g,b in face.get_flattened_data():
  a.append((r>>3)|((g>>3)<<5)|((b>>3)<<10))
 p=Path('src/cat_textures.h');s=p.read_text()
 new='static const uint16_t cat_face_tex[4096] __attribute__((aligned(4)))={\n'+'\n'.join(' '+','.join('0x%04x'%x for x in a[i:i+16])+',' for i in range(0,len(a),16))+'\n};'
 s,n=re.subn(r'static const uint16_t cat_face_tex\[4096\] __attribute__\(\(aligned\(4\)\)\)=\{.*?\};',new,s,count=1,flags=re.S)
 assert n==1;p.write_text(s)
 if Path('build').is_dir():face.resize((256,256),Image.Resampling.NEAREST).save('build/cat-face-material.png')
