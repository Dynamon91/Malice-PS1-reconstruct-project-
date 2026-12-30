from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
p=Path('reference/press-new')
im=Image.new('RGB',(1400,1030),'#101824');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,s,size=24,color='#dbeaf8',weight=False):d.text((x,y),s,font=ImageFont.truetype(bold if weight else font,size),fill=color)
txt(38,25,'MALICE PS1 · ARCHIVIO VISIVO',42,weight=True)
txt(38,85,'7 immagini distinte recuperate + 3 versioni a risoluzione superiore',26,'#82dfb0',True)
txt(38,126,'Non sono materiali PS2/Xbox. Provenienza e URL verificati nel catalogo allegato.',21)
rows=[
 ('archive-11643_MALCTITLE.png','Titolo / menu','Obscure Gamers · archivio'),
 ('borman-forum-2013-04-13.png','Bosco e Alice','Borman · aprile 2013'),
 ('borman-version2-header.png','Alice, versione 2','Borman / PtoPOnline'),
 ('archive-11637_MALCs9.jpg','Vasca e meccanismi','Obscure Gamers / Museum'),
 ('archive-11638_MALCs10.jpg','Area acquatica','Obscure Gamers / Museum'),
 ('archive-11639_MALCs12.jpg','Area innevata','Obscure Gamers / Museum'),
 ('museum-archive-MALCf.jpg','Render / arte di pagina','Museum · archivio 2010'),
 ('vandal-original-gallery-3.jpg','Incantesimo: testa enorme','Vandal · ris. superiore'),
 ('vandal-original-gallery-4.jpg','Salto nel bosco','Vandal · ris. superiore'),
 ('vandal-body-1.jpg','Concept con data 1999','Vandal · ris. superiore')]
for i,(f,label,src) in enumerate(rows):
 x=38+(i%5)*267;y=175+(i//5)*393
 d.rounded_rectangle((x,y,x+250,y+369),12,fill='#1d2938',outline='#40546c')
 q=Image.open(p/f).convert('RGB');q.thumbnail((238,260));im.paste(q,(x+(250-q.width)//2,y+12))
 txt(x+10,y+285,label,16,'#e1eef9',True);txt(x+10,y+313,src,15)
txt(38,975,'Nessuna scansione di stampa d’epoca verificata come PS1: i riferimenti Xbox/PS2 sono esclusi.',19,'#ffc980')
im.save('build/malice-ps1-archivio-visivo.png')
