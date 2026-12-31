from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
b=Path('build');im=Image.new('RGB',(1400,1695),'#101824');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,s,size=24,color='#dbeaf8',weight=False):d.text((x,y),s,font=ImageFont.truetype(bold if weight else font,size),fill=color)
def box(x,y,w,h):d.rounded_rectangle((x,y,x+w,y+h),18,fill='#1d2938',outline='#40546c',width=2)
txt(38,25,'MALICE · PLAYSTATION 1',42,weight=True)
txt(38,82,'Tappa 79 · Striature laterali del capo',28,'#f1ae72')
txt(38,125,'Tempie e pieghe esterne · Materiale RGB555 · PS1 nativa',20)
for i,(a,c) in enumerate([('7/7','aree parziali giocabili'),('143','pose verificate per formato'),('0 → 3','segni visibili per lato*'),('240','verifiche per formato')]):
 x=38+i*338;box(x,174,315,105);txt(x+18,185,a,36,'#82dfb0',True);txt(x+18,239,c,18)
box(38,300,650,256);box(712,300,650,256);txt(63,318,'FATTO',29,'#82dfb0',True);txt(737,318,'DA FARE',29,'#ffc980',True)
left=['• Striature sulle tempie e sui bordi esterni','• Texture nativa 64 × 32 RGB555','• Materiale RLE: 2.048 parole in 365','• Ripristino texture al cambio di scena','• Occhi, guance, geometria e fisica invariati']
right=['• Rifinitura del materiale del corpo felino','• Modelli dei due attori alati dell’area 13','• Rifinitura di altri ambienti e interfacce','• Effetti sonori e audio originali da creare','• Test su console PS1 fisica']
for i,z in enumerate(left):txt(63,369+i*34,z,20)
for i,z in enumerate(right):txt(737,369+i*34,z,20)
txt(38,577,'MAPPA DEL LAVORO · codici confermati dal selettore C',24,'#f4c888',True)
areas=[('1','Bosco / sagoma alata'),('2','Bosco felino / strega / stagno'),('5','Isole erbose / tutorial mazza'),('7','Radura / rampe'),('9','Interno infuocato'),('13','Piloni / scorta'),('15','Ingresso lunare / corridoi')]
for i,(n,lab) in enumerate(areas):
 x=38+i%2*682;y=622+i//2*43;box(x,y,650,38);txt(x+12,y+7,f'6/1/{n:<2}  {lab}',17);txt(x+460,y+7,'Parziale giocabile',16,'#82dfb0')
txt(38,808,'VERIFICA NATIVA · PRIMA E DOPO · STRIATURE LATERALI',24,'#f4c888',True)
old=Path('evidence/v078-current-baseline');new=b
lst=[(old/'catmodel-cue/catmodel-2.ppm','v0.78 · profilo sinistro'),(old/'catmodel-cue/catmodel-6.ppm','v0.78 · profilo destro'),(old/'catmodel-cue/catmodel-0.ppm','v0.78 · posteriore'),(new/'catmodel-cue/catmodel-2.ppm','v0.79 · profilo sinistro'),(new/'catmodel-cue/catmodel-6.ppm','v0.79 · profilo destro'),(new/'catmodel-cue/catmodel-0.ppm','v0.79 · posteriore')]
for i,(p,lab) in enumerate(lst):
 x=38+i%3*446;y=849+i//3*338
 crop=[(89,76,153,124),(170,74,234,122),(128,65,192,113)][i%3]
 im.paste(Image.open(p).convert('RGB').crop(crop).resize((420,315),Image.Resampling.NEAREST),(x,y));txt(x,y+315,lab,17,'#82dfb0' if i>=3 else '#f4c888')
box(38,1530,1324,143);txt(60,1540,'VERIFICA',21,'#82dfb0',True)
txt(60,1571,'240 controlli + 143 pose per formato. Stagno: 300/600 aggiornamenti. Nessun sovraccarico.',19)
txt(60,1602,'* Tre segni separati nelle due viste laterali campionate, non fedeltà globale.',19)
txt(60,1634,'Nessuna ROM originale recuperata. Ricostruzione parziale, test in emulatore.',18)
im.save(b/'malice-v0.79-progressione.png',optimize=True)
