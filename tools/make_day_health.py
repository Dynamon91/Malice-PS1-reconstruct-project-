"""Independent painterly health HUD variants, C 715–723. No source pixels."""
from PIL import Image,ImageDraw,ImageFont
from math import sqrt
im=Image.new('RGB',(64,192))
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',14)
for hp in range(6):
 # Supersampled red heart with curved lobes and a warm highlight.
 h=Image.new('RGB',(256,128));d=ImageDraw.Draw(h)
 mask=Image.new('L',(256,128));md=ImageDraw.Draw(mask)
 md.ellipse((6,12,65,68),fill=255);md.ellipse((50,12,109,68),fill=255)
 md.polygon([(7,42),(109,42),(105,67),(87,87),(58,112),(30,87),(10,67)],fill=255)
 pix=h.load();mp=mask.load()
 for y in range(128):
  for x in range(115):
   if mp[x,y]:
    a=max(0,1-sqrt(((x-25)/44)**2+((y-28)/50)**2));b=max(0,1-sqrt(((x-78)/50)**2+((y-26)/70)**2))
    pix[x,y]=(int(142+105*a+35*b),int(18+62*a+18*b),int(7+30*a))
 h=h.resize((64,32),Image.Resampling.LANCZOS)
 # Sharp diagonal, two independent digit positions. Source glyph proportions approximate.
 d=ImageDraw.Draw(h)
 d.text((34,4),str(hp),font=font,fill='#dceaf3',stroke_width=1,stroke_fill='#365978')
 d.line((43,25,48,9),fill='#cbdce8',width=2)
 d.text((49,12),'5',font=font,fill='#dceaf3',stroke_width=1,stroke_fill='#365978')
 im.paste(h,(0,hp*32))
im.save('build/day-health.png')
pix=[(r>>3)|((g>>3)<<5)|((b>>3)<<10) for r,g,b in im.get_flattened_data()]
with open('src/day_health_texture.h','w') as f:
 f.write('/* Independent C-style health gauge, six native RGB555 states. */\nstatic const uint16_t day_health_tex[12288] __attribute__((aligned(4)))={\n')
 for i in range(0,len(pix),16): f.write(','.join('0x%04x'%v for v in pix[i:i+16])+',\n')
 f.write('};\n')
