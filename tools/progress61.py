from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
b=Path('build')
im=Image.new('RGB',(1400,1695),'#101824');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,s,size=24,color='#dbeaf8',weight=False):d.text((x,y),s,font=ImageFont.truetype(bold if weight else font,size),fill=color)
def box(x,y,w,h):d.rounded_rectangle((x,y,x+w,y+h),18,fill='#1d2938',outline='#40546c',width=2)
txt(38,25,'MALICE · PLAYSTATION 1',42,weight=True)
txt(38,82,'Tappa 61 · Proporzioni e inquadratura felina',28,'#f1ae72')
txt(38,125,'C 375–381 / 460–470 s · J 32–37 s, riferimento PS1 supplementare',20)
for i,(a,c) in enumerate([('7/7','aree parziali giocabili'),('42','immagini catalogate'),('63:32','video con sovrapposizioni'),('240','verifiche per formato')]):
 x=38+i*338;box(x,174,315,105);txt(x+18,185,a,36,'#82dfb0',True);txt(x+18,239,c,18)
box(38,300,650,256);box(712,300,650,256)
txt(63,318,'FATTO',29,'#82dfb0',True);txt(737,318,'DA FARE',29,'#ffc980',True)
left=['• Corpo felino più compatto e guance larghe','• Orecchie chiuse con interno chiaro','• Camera normale e zoom senza tagli osservati','• 52 pose native, EXE = BIN/CUE','• Coda, controlli e rientro texture preservati']
right=['• Rifinitura palette e vegetazione 6/1/2','• Modelli e ambienti strega e stagno','• Materiali e modelli delle altre aree','• Poi UI, animazioni, audio e gameplay','• Test su console PS1 fisica']
for i,z in enumerate(left):txt(63,369+i*34,z,20)
for i,z in enumerate(right):txt(737,369+i*34,z,20)
txt(38,577,'MAPPA DEL LAVORO · codici confermati dal selettore C',24,'#f4c888',True)
areas=[('1','Bosco / sagoma alata'),('2','Bosco felino / strega / stagno'),('5','Isole erbose / tutorial mazza'),('7','Radura / rampe'),('9','Interno infuocato'),('13','Piloni / scorta'),('15','Ingresso lunare / corridoi')]
for i,(n,lab) in enumerate(areas):
 x=38+(i%2)*682;y=622+(i//2)*43;box(x,y,650,38);txt(x+12,y+7,f'6/1/{n:<2}  {lab}',17);txt(x+460,y+7,'Parziale giocabile',16,'#82dfb0')
txt(38,808,'CONFRONTO PRIVATO · MODELLO E CAMERA',24,'#f4c888',True)
for i,(p,lab) in enumerate([
 (b/'v061-source-ears.png','J 37 s · riferimento frontale'),
 (b/'v061-old-ears.png','v0.60 · orecchie sottili'),
 (b/'v061-new-ears.png','v0.61 · interno chiaro'),
 (b/'v061-old-frame.png','v0.60 · zoom taglia la coda'),
 (b/'v061-new-frame.png','v0.61 · zoom intero'),
 (b/'v061-new-flip.png','v0.61 · salto in zoom intero')]):
 x=38+(i%3)*446;y=849+(i//3)*338
 a=Image.open(p).convert('RGB');a.thumbnail((420,315),Image.Resampling.NEAREST)
 if a.width<420 and a.height<315:
  k=min(420/a.width,315/a.height);a=a.resize((int(a.width*k),int(a.height*k)),Image.Resampling.NEAREST)
 d.rectangle((x,y,x+420,y+315),fill='#080d13');im.paste(a,(x+(420-a.width)//2,y+(315-a.height)//2));txt(x,y+315,lab,17,'#82dfb0' if i in (2,4,5) else '#f4c888')
box(38,1530,1324,143)
txt(60,1540,'VERIFICA',21,'#82dfb0',True)
txt(60,1571,'240 controlli per formato; 11.775 pixel modificati solo nelle zone testa/corpo.',20)
txt(60,1602,'In 52 pose provate: 31 inquadrature con modello al bordo → 0.',20)
txt(60,1634,'Geometria della coda, controlli, salto e rientro da 6/1/5 preservati.',18)
im.save(b/'malice-v0.61-progressione.png')
