from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
b=Path('build');im=Image.new('RGB',(1400,1695),'#101824');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,s,size=24,color='#dbeaf8',weight=False):d.text((x,y),s,font=ImageFont.truetype(bold if weight else font,size),fill=color)
def box(x,y,w,h):d.rounded_rectangle((x,y,x+w,y+h),18,fill='#1d2938',outline='#40546c',width=2)
txt(38,25,'MALICE · PLAYSTATION 1',42,weight=True)
txt(38,82,'Tappa 73 · Cristalli dello stagno',28,'#f1ae72')
txt(38,125,'Tre oggetti osservati · Posizioni stimate · Controlli nativi PS1',20)
for i,(a,c) in enumerate([('7/7','aree parziali giocabili'),('3/3','nuovi contatti verificati'),('76 → 0','pixel verdi sul fungo*'),('240','verifiche per formato')]):
 x=38+i*338;box(x,174,315,105);txt(x+18,185,a,36,'#82dfb0',True);txt(x+18,239,c,18)
box(38,300,650,256);box(712,300,650,256);txt(63,318,'FATTO',29,'#82dfb0',True);txt(737,318,'DA FARE',29,'#ffc980',True)
left=['• Tre cristalli visibili e raccoglibili','• Salto diagonale dal fungo verificato','• Raccolta in aria e sull’acqua, senza duplicati','• Correzione del difetto grafico sul fungo','• Prestazioni ripristinate e reset verificato']
right=['• Animazioni felino durante il salto','• Rifinitura di modelli e ambienti','• Ulteriori interfacce e meccaniche osservate','• Effetti sonori e audio da rifinire','• Test su console PS1 fisica']
for i,z in enumerate(left):txt(63,369+i*34,z,20)
for i,z in enumerate(right):txt(737,369+i*34,z,20)
txt(38,577,'MAPPA DEL LAVORO · codici confermati dal selettore C',24,'#f4c888',True)
areas=[('1','Bosco / sagoma alata'),('2','Bosco felino / strega / stagno'),('5','Isole erbose / tutorial mazza'),('7','Radura / rampe'),('9','Interno infuocato'),('13','Piloni / scorta'),('15','Ingresso lunare / corridoi')]
for i,(n,lab) in enumerate(areas):
 x=38+(i%2)*682;y=622+(i//2)*43;box(x,y,650,38);txt(x+12,y+7,f'6/1/{n:<2}  {lab}',17);txt(x+460,y+7,'Parziale giocabile',16,'#82dfb0')
txt(38,808,'VERIFICA NATIVA · PRIMA, DOPO E PERCORSO',24,'#f4c888',True)
old=Path('evidence/v072-current-baseline/pondcap-cue');new=b/'pondcap-cue';g=b/'pondgems-cue'
lst=[(old/'pondcap-landing.ppm','v0.72 · prima'),(new/'pondcap-landing.ppm','v0.73 · tre cristalli'),(g/'pondgems-pickup-0.ppm','Primo contatto · in aria'),(g/'pondgems-before-1.ppm','Avvicinamento al secondo'),(g/'pondgems-pickup-1.ppm','Secondo contatto · acqua'),(g/'pondgems-return.ppm','Ritorno · nessun duplicato')]
for i,(p,lab) in enumerate(lst):
 x=38+i%3*446;y=849+i//3*338
 im.paste(Image.open(p).convert('RGB').resize((420,315),Image.Resampling.NEAREST),(x,y));txt(x,y+315,lab,17,'#82dfb0' if i else '#f4c888')
box(38,1530,1324,143);txt(60,1540,'VERIFICA',21,'#82dfb0',True)
txt(60,1571,'240 controlli + 10 nuove viste per formato. 164 altre viste e 14 menu pixel-identici.',19)
txt(60,1602,'* Correzione grafica locale. Tre posizioni stimate, non percentuale di accuratezza dell’intero gioco.',19)
txt(60,1634,'Nessuna ROM originale recuperata. Ricostruzione parziale, test in emulatore.',18)
im.save(b/'malice-v0.73-progressione.png',optimize=True)
