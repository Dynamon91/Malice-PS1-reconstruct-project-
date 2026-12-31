from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
b=Path('build');im=Image.new('RGB',(1400,1695),'#101824');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,s,size=24,color='#dbeaf8',weight=False):d.text((x,y),s,font=ImageFont.truetype(bold if weight else font,size),fill=color)
def box(x,y,w,h):d.rounded_rectangle((x,y,x+w,y+h),18,fill='#1d2938',outline='#40546c',width=2)
txt(38,25,'MALICE · PLAYSTATION 1',42,weight=True)
txt(38,82,'Tappa 72 · Fungo blu sopra le ninfee',28,'#f1ae72')
txt(38,125,'Modello indipendente · Geometria fissa · Gradiente nativo PS1',20)
for i,(a,c) in enumerate([('7/7','aree parziali giocabili'),('16/16','bordi supporto verificati'),('526 → 42','scarto cromatico locale*'),('240','verifiche per formato')]):
 x=38+i*338;box(x,174,315,105);txt(x+18,185,a,36,'#82dfb0',True);txt(x+18,239,c,18)
box(38,300,650,256);box(712,300,650,256);txt(63,318,'FATTO',29,'#82dfb0',True);txt(737,318,'DA FARE',29,'#ffc980',True)
left=['• Cappello oblungo e gambo ciano scolpiti','• Indaco da lontano, viola in primo piano','• Corrette sovrapposizioni grafiche sul bordo','• 16 bordi reali, collisione invariata','• 28 inquadrature e 240 controlli superati']
right=['• Ultimi oggetti osservati sopra l’acqua','• Dettagli delle inquadrature e animazioni','• Rifinitura di altri modelli e ambienti','• UI, effetti sonori e gameplay residui','• Test su console PS1 fisica']
for i,z in enumerate(left):txt(63,369+i*34,z,20)
for i,z in enumerate(right):txt(737,369+i*34,z,20)
txt(38,577,'MAPPA DEL LAVORO · codici confermati dal selettore C',24,'#f4c888',True)
areas=[('1','Bosco / sagoma alata'),('2','Bosco felino / strega / stagno'),('5','Isole erbose / tutorial mazza'),('7','Radura / rampe'),('9','Interno infuocato'),('13','Piloni / scorta'),('15','Ingresso lunare / corridoi')]
for i,(n,lab) in enumerate(areas):
 x=38+(i%2)*682;y=622+(i//2)*43;box(x,y,650,38);txt(x+12,y+7,f'6/1/{n:<2}  {lab}',17);txt(x+460,y+7,'Parziale giocabile',16,'#82dfb0')
txt(38,808,'VERIFICA NATIVA · PRIMA E DOPO · TRE INQUADRATURE',24,'#f4c888',True)
old=Path('evidence/v071-current-baseline/pondmodel-cue');oldc=Path('release/v071/verify/build/pondcap-cue');new=b/'pondmodel-cue';newc=b/'pondcap-cue'
lst=[(old/'pondmodel-lily2.ppm','v0.71','Avvicinamento'),(oldc/'pondcap-zoom-1.ppm','v0.71','Zoom'),(oldc/'pondcap-orbit-6.ppm','v0.71','Profilo'),(new/'pondmodel-lily2.ppm','v0.72','Avvicinamento'),(newc/'pondcap-zoom-1.ppm','v0.72','Zoom'),(newc/'pondcap-orbit-6.ppm','v0.72','Profilo')]
for i,(p,v,lab) in enumerate(lst):
 x=38+i%3*446;y=849+i//3*338
 im.paste(Image.open(p).convert('RGB').resize((420,315),Image.Resampling.NEAREST),(x,y));txt(x,y+315,f'{v} · {lab}',17,'#82dfb0' if i>=3 else '#f4c888')
box(38,1530,1324,143);txt(60,1540,'VERIFICA',21,'#82dfb0',True)
txt(60,1571,'240 controlli + 29 viste dello stagno per formato. 164 altre viste e 14 menu pixel-identici.',19)
txt(60,1602,'* Distanza sui colori del cappello da lontano; da vicino 518 → 144. Nessuna percentuale globale.',19)
txt(60,1634,'Nessuna ROM originale recuperata. Ricostruzione parziale, test in emulatore.',18)
im.save(b/'malice-v0.72-progressione.png',optimize=True)
