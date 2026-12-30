"""64x64 independent normal-face art, informed by reference B 295–298s.
Unlike v0.02/0.03, does not extrapolate the comical enlarged-head spell.
"""
from PIL import Image,ImageDraw
w=256
im=Image.new('RGB',(w,w));p=im.load()
for y in range(w):
 for x in range(w):
  edge=abs(x-128)/128
  p[x,y]=(int(232-17*edge-10*y/256),int(174-23*edge),int(119-17*edge))
d=ImageDraw.Draw(im)
# Large, almost rectangular vertically elongated eyes, dark lash contours,
# green irises and two white reflections. A small mouth in the normal face.
for x in [80,176]:
 d.rounded_rectangle((x-40,72,x+40,190),radius=15,fill='#3a302f')
 d.rounded_rectangle((x-34,80,x+34,184),radius=13,fill='#e8dfc9')
 d.ellipse((x-24,85,x+23,177),fill='#243b24')
 d.ellipse((x-18,90,x+18,172),fill='#6f9e55')
 d.ellipse((x-11,93,x+11,166),fill='#101b1b')
 d.ellipse((x-11,87,x+2,112),fill='#fff5cf')
 d.ellipse((x+4,146,x+13,162),fill='#b9e8bf')
 d.line([(x-37,76),(x+34,76)],fill='#493229',width=7)
# nose and understated lower lip: no spell grin or exposed rows of teeth.
d.ellipse((112,162,143,184),fill='#c4885c')
d.arc((108,193,148,212),5,170,fill='#a36c50',width=3)
# Red-orange fringe/bangs visible across the forehead in normal footage.
d.polygon([(0,0),(256,0),(256,84),(224,72),(201,72),(187,57),(171,69),(148,67),(133,73),(111,64),(92,73),(70,67),(48,83),(30,70),(0,106)],fill='#b43d18')
for x in range(10,250,10):
 length=53+(x*19%26)
 d.line([(x,0),(max(0,x-6),length)],fill=('#ed6c27' if x%30 else '#8d2c19'),width=3)
blink=im.copy();bd=ImageDraw.Draw(blink)
for x in [80,176]:
 bd.rounded_rectangle((x-40,72,x+40,190),radius=15,fill='#d3a379')
 bd.arc((x-34,89,x+34,164),10,170,fill='#594333',width=7)
 bd.arc((x-32,102,x+32,176),5,170,fill='#483428',width=5)
im=im.resize((64,64),Image.Resampling.LANCZOS)
blink=blink.resize((64,64),Image.Resampling.LANCZOS)
im.save('build/alice-face-texture.png');blink.save('build/alice-blink-texture.png')
with open('src/alice_face_texture.h','w') as f:
 f.write('/* Independent normal face study, source B 295–298s. */\n')
 for name,img in [('alice_face_tex',im),('alice_blink_tex',blink)]:
  pix=[(r>>3)|((g>>3)<<5)|((b>>3)<<10) for r,g,b in img.get_flattened_data()]
  f.write(f'static const uint16_t {name}[4096] __attribute__((aligned(4)))={{\n')
  for i in range(0,len(pix),16): f.write(','.join('0x%04x'%v for v in pix[i:i+16])+',\n')
  f.write('};\n')
