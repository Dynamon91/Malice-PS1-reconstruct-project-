from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
p=Path('reference/press-new/additional')
rows=[(1,'Gatto, insetto e portale'),(2,'Casa della strega'),(3,'Stagno e ninfee'),(5,'Incantesimo testa enorme'),(6,'Vasca fluorescente'),(7,'Camera verde a piastrelle'),(8,'Alice: modello 3/4'),(9,'Alice: profilo'),(10,'Personaggio e perle'),(11,'Alice nel bosco')]
im=Image.new('RGB',(1400,920),'#101824');d=ImageDraw.Draw(im);font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,s,size=24,color='#dbeaf8',weight=False):d.text((x,y),s,font=ImageFont.truetype(bold if weight else font,size),fill=color)
txt(38,25,'MALICE PS1 · ALTRE 10 IMMAGINI',42,weight=True)
txt(38,85,'34 riferimenti statici distinti in totale · nessuna immagine Xbox o PS2',26,'#82dfb0',True)
txt(38,126,'Ripubblicate l’8 marzo 2026; data originale e build individuale non documentate.',21)
for i,(k,label) in enumerate(rows):
 x=38+(i%5)*267;y=176+(i//5)*337
 d.rounded_rectangle((x,y,x+250,y+310),12,fill='#1d2938',outline='#40546c')
 q=Image.open(p/f'reddit-2026-{k:02}.jpg').resize((238,178));im.paste(q,(x+6,y+9))
 txt(x+10,y+207,label,16,'#e1eef9',True);txt(x+10,y+244,'512 × 384 · fonte PS1',15)
txt(38,863,'Fonte: r/psx, galleria conservata · non verificata come materiale stampa contemporaneo.',20,'#ffc980')
im.save('build/malice-ps1-archivio-visivo-2.png')
