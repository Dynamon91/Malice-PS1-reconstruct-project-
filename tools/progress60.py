from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
b=Path('build')
im=Image.new('RGB',(1400,1695),'#101824');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,s,size=24,color='#dbeaf8',weight=False):d.text((x,y),s,font=ImageFont.truetype(bold if weight else font,size),fill=color)
def box(x,y,w,h):d.rounded_rectangle((x,y,x+w,y+h),18,fill='#1d2938',outline='#40546c',width=2)
txt(38,25,'MALICE · PLAYSTATION 1',42,weight=True)
txt(38,82,'Tappa 60 · Coda felina e correzione texture',28,'#f1ae72')
txt(38,125,'C 375–381 / 460–470 s · J 34–35 s, riferimento PS1 supplementare',20)
for i,(a,c) in enumerate([('7/7','aree parziali giocabili'),('42','immagini catalogate'),('63:32','video con sovrapposizioni'),('240','verifiche per formato')]):
 x=38+i*338;box(x,174,315,105);txt(x+18,185,a,36,'#82dfb0',True);txt(x+18,239,c,18)
box(38,300,650,256);box(712,300,650,256)
txt(63,318,'FATTO',29,'#82dfb0',True);txt(737,318,'DA FARE',29,'#ffc980',True)
left=['• Coda ad arco, estremità più larga','• Cinque fasce scure e ventre chiaro','• Texture del felino ricaricate a ogni ingresso','• Corrette anche corteccia e pod del bosco','• Otto angoli nativi, EXE = BIN/CUE']
right=['• Proporzioni corpo e orecchie felino','• Correzione inquadratura frontale','• Rifiniture dei boschi e altre aree','• Poi UI, animazioni, audio e gameplay','• Test su console PS1 fisica']
for i,z in enumerate(left):txt(63,369+i*34,z,20)
for i,z in enumerate(right):txt(737,369+i*34,z,20)
txt(38,577,'MAPPA DEL LAVORO · codici confermati dal selettore C',24,'#f4c888',True)
areas=[('1','Bosco / sagoma alata'),('2','Bosco felino / strega / stagno'),('5','Isole erbose / tutorial mazza'),('7','Radura / rampe'),('9','Interno infuocato'),('13','Piloni / scorta'),('15','Ingresso lunare / corridoi')]
for i,(n,lab) in enumerate(areas):
 x=38+(i%2)*682;y=622+(i//2)*43;box(x,y,650,38);txt(x+12,y+7,f'6/1/{n:<2}  {lab}',17);txt(x+460,y+7,'Parziale giocabile',16,'#82dfb0')
txt(38,808,'CONFRONTO PRIVATO · MODELLO E CORREZIONE DEL RIENTRO',24,'#f4c888',True)
for i,(p,lab) in enumerate([
 (b/'v060-source-tail.png','J 34 s · sagoma di riferimento'),
 (b/'v060-old-tail.png','v0.59 · coda arrotondata'),
 (b/'v060-new-tail.png','v0.60 · arco e strisce'),
 (b/'v060-old-replay.png','v0.59 · errore dopo ritorno dal giorno'),
 (b/'v060-new-replay.png','v0.60 · texture felino ripristinate'),
 (b/'v060-new-forest-replay.png','v0.60 · bosco A ripristinato')]):
 x=38+(i%3)*446;y=849+(i//3)*338
 a=Image.open(p).convert('RGB');a.thumbnail((420,315),Image.Resampling.NEAREST)
 if a.width<420 and a.height<315:
  k=min(420/a.width,315/a.height);a=a.resize((int(a.width*k),int(a.height*k)),Image.Resampling.NEAREST)
 d.rectangle((x,y,x+420,y+315),fill='#080d13');im.paste(a,(x+(420-a.width)//2,y+(315-a.height)//2));txt(x,y+315,lab,17,'#82dfb0' if i in (2,4,5) else '#f4c888')
box(38,1530,1324,143)
txt(60,1540,'VERIFICA',21,'#82dfb0',True)
txt(60,1571,'240 controlli per formato; 26.479 pixel modificati solo nelle otto regioni della coda.',20)
txt(60,1602,'Rientro felino: 5.280 pixel errati → 0. Bosco A: 18.353 → 921 (solo animazioni).',20)
txt(60,1634,'Nessuna variazione al volto o ambiente durante le otto orbite di prova.',18)
im.save(b/'malice-v0.60-progressione.png')
