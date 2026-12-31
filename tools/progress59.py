from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
b=Path('build')
im=Image.new('RGB',(1400,1695),'#101824');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,s,size=24,color='#dbeaf8',weight=False):d.text((x,y),s,font=ImageFont.truetype(bold if weight else font,size),fill=color)
def box(x,y,w,h):d.rounded_rectangle((x,y,x+w,y+h),18,fill='#1d2938',outline='#40546c',width=2)
txt(38,25,'MALICE · PLAYSTATION 1',42,weight=True)
txt(38,82,'Tappa 59 · Modello felino: volto e guance',28,'#f1ae72')
txt(38,125,'C 375–381 / 460–470 s · J 32–39 s, riferimento PS1 supplementare',20)
for i,(a,c) in enumerate([('7/7','aree parziali giocabili'),('42','immagini catalogate'),('63:32','video con sovrapposizioni'),('240','verifiche per formato')]):
 x=38+i*338;box(x,174,315,105);txt(x+18,185,a,36,'#82dfb0',True);txt(x+18,239,c,18)
box(38,300,650,256);box(712,300,650,256)
txt(63,318,'FATTO',29,'#82dfb0',True);txt(737,318,'DA FARE',29,'#ffc980',True)
left=['• Testa chiusa con tre anelli ottagonali','• Occhi verdi e guance più chiare','• Orecchie e muso modellati separatamente','• Otto angoli nativi, EXE = BIN/CUE','• Ambiente, corpo e controlli invariati']
right=['• Coda, strisce e posa felina','• Correzione inquadratura frontale','• Rifiniture dei boschi e altre aree','• Poi UI, animazioni, audio e gameplay','• Test su console PS1 fisica']
for i,z in enumerate(left):txt(63,369+i*34,z,20)
for i,z in enumerate(right):txt(737,369+i*34,z,20)
txt(38,577,'MAPPA DEL LAVORO · codici confermati dal selettore C',24,'#f4c888',True)
areas=[('1','Bosco / sagoma alata'),('2','Bosco felino / strega / stagno'),('5','Isole erbose / tutorial mazza'),('7','Radura / rampe'),('9','Interno infuocato'),('13','Piloni / scorta'),('15','Ingresso lunare / corridoi')]
for i,(n,lab) in enumerate(areas):
 x=38+(i%2)*682;y=622+(i//2)*43;box(x,y,650,38);txt(x+12,y+7,f'6/1/{n:<2}  {lab}',17);txt(x+460,y+7,'Parziale giocabile',16,'#82dfb0')
txt(38,808,'CONFRONTO PRIVATO · ancora approssimazioni',24,'#f4c888',True)
for i,(p,lab) in enumerate([
 (b/'v059-source-face.png','J 37 s · riferimento frontale'),
 (b/'v059-old-3.png','v0.58 · testa piatta'),
 (b/'v059-new-3.png','v0.59 · nuovo modello'),
 (b/'v059-source-profile.png','J 34 s · riferimento profilo'),
 (b/'v059-old-5.png','v0.58 · tre quarti'),
 (b/'v059-new-5.png','v0.59 · guance e occhio')]):
 x=38+(i%3)*446;y=849+(i//3)*338
 a=Image.open(p).convert('RGB');a.thumbnail((420,315),Image.Resampling.NEAREST)
 if a.width<420 and a.height<315:
  k=min(420/a.width,315/a.height);a=a.resize((int(a.width*k),int(a.height*k)),Image.Resampling.NEAREST)
 d.rectangle((x,y,x+420,y+315),fill='#080d13');im.paste(a,(x+(420-a.width)//2,y+(315-a.height)//2));txt(x,y+315,lab,17,'#82dfb0' if i%3==2 else '#f4c888')
box(38,1530,1324,143)
txt(60,1540,'VERIFICA',21,'#82dfb0',True)
txt(60,1571,'240 controlli per formato; otto viste di orbita native identiche fra EXE e CUE.',20)
txt(60,1602,'5.854 pixel modificati solo nel volto; verde visibile frontale: 0 → 42 pixel.',20)
txt(60,1634,'Nessuna modifica a corpo, coda o ambiente nelle otto viste controllate.',18)
im.save(b/'malice-v0.59-progressione.png')
