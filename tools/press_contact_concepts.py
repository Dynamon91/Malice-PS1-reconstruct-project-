from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
p=Path('reference/press-new/additional');im=Image.new('RGB',(1400,1520),'#101824');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,s,size=24,color='#dbeaf8',weight=False):d.text((x,y),s,font=ImageFont.truetype(bold if weight else font,size),fill=color)
txt(38,25,'MALICE PS1 · CONCEPT RECUPERATI',42,weight=True)
txt(38,85,'8 tavole inedite nel nostro archivio + 1 inquadratura in gioco',26,'#82dfb0',True)
txt(38,126,'Ripubblicazioni moderne di design attribuiti a PS1; alcune tavole riportano il 1999.',21)
rows=[('instagram-2026-concept-02.jpg','Alice · studio frontale'),('instagram-2026-concept-03.jpg','Gatto · testa e coda'),('instagram-2026-concept-04.jpg','Gatto · silhouette e posa'),('instagram-2026-concept-05.jpg','Gatto · espressione'),('instagram-2026-concept-06.jpg','Creatura con grande becco'),('instagram-2026-concept-07.jpg','Dog-God · pose'),('instagram-2026-concept-08.jpg','Creatura · studio rosso'),('instagram-2026-concept-09.jpg','Creatura · studio a matita'),('reddit-2026-crosspost.jpg','Alice · nuova vista 3/4')]
for i,(f,label) in enumerate(rows):
 x=38+(i%3)*450;y=175+(i//3)*430;d.rounded_rectangle((x,y,x+426,y+414),12,fill='#1d2938',outline='#40546c')
 q=Image.open(p/f).convert('RGB');w,h=q.size;q.thumbnail((406,345));im.paste(q,(x+(426-q.width)//2,y+7));txt(x+12,y+357,label,21,'#e1eef9',True);txt(x+12,y+386,f'{w} × {h}',16)
txt(38,1490,'34 riferimenti distinti complessivi, senza immagini Xbox/PS2. Nessuna prova di diffusione alla stampa.',18,'#ffc980')
im.save('build/malice-ps1-archivio-concept.png')
