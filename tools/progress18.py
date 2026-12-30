from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
b=Path('build')
im=Image.new('RGB',(1400,1150),'#101824');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,s,size=24,color='#dbeaf8',weight=False):d.text((x,y),s,font=ImageFont.truetype(bold if weight else font,size),fill=color)
def box(x,y,w,h):d.rounded_rectangle((x,y,x+w,y+h),18,fill='#1d2938',outline='#40546c',width=2)
txt(38,25,'MALICE · PLAYSTATION 1',42,weight=True)
txt(38,82,'Tappa 18 · Ottimizzazione della memoria',28,'#f1ae72')
txt(38,125,'Compressione senza perdita: spazio per sviluppare altre aree sulla PS1.',22)
for i,(a,c) in enumerate([('17','dialoghi compressi'),('−75,5%','dimensione dialoghi'),('+316 KiB','RAM statica liberata'),('71 × 2','verifiche per formato')]):
 x=38+i*338;box(x,174,315,105);txt(x+18,185,a,36,'#82dfb0',True);txt(x+18,239,c,18)
box(38,300,1324,240)
txt(60,320,'MEMORIA PRINCIPALE · margine statico prima di heap e stack',26,'#f4c888',True)
for y,n,label,col in [(390,497984,'v0.17   486 KiB','#70869e'),(458,821232,'v0.18   802 KiB','#82dfb0')]:
 txt(65,y,label,23,weight=True); d.rounded_rectangle((310,y,1310,y+33),8,fill='#0e1722');d.rounded_rectangle((310,y,310+1000*n/1048576,y+33),8,fill=col)
txt(1064,508,'Scala: 1 MiB',16)
box(38,560,650,245);box(712,560,650,245)
txt(63,578,'FATTO',29,'#82dfb0',True);txt(737,578,'DA FARE',29,'#ffc980',True)
left=['• 17 pagine, 233.472 pixel identici','• Superficie condivisa di 28 KiB','• 5 casi di stream malformato respinti','• 105/106 schermate identiche','• Regressioni EXE e BIN/CUE superate']
right=['• Capanna e indovinello iniziale','• Completare il percorso dopo il teschio','• Altre cinque aree documentate','• Modelli, animazioni, audio e UI','• Misurare RAM runtime; console fisica']
for i,z in enumerate(left):txt(63,626+i*32,z,20)
for i,z in enumerate(right):txt(737,626+i*32,z,20)
txt(38,828,'COPERTURA · 2 aree parziali giocabili su 7 documentate',24,'#f4c888',True)
areas=[('1','Bosco'),('2','Bosco felino'),('5','Isole erbose'),('7','Radura'),('9','Interno'),('13','Piloni'),('15','Ingresso lunare')]
for i,(n,lab) in enumerate(areas):
 x=38+i*191;box(x,875,179,93)
 txt(x+12,888,'6/1/'+n,23,'#82dfb0' if n in ('2','5') else '#ffc980',True)
 txt(x+12,928,lab,17)
box(38,990,1324,130)
txt(60,1006,'VERIFICA',21,'#82dfb0',True)
txt(60,1040,'Una schermata differisce di una lettera durante la rivelazione a tempo. Nessuna perdita di pixel.',20)
txt(60,1074,'Ricostruzione indipendente: tributo al team PS1 di Argonaut Games. Nessuna ROM originale recuperata.',18)
im.save(b/'malice-v0.18-progressione.png')
