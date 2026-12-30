from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
b=Path('build');ref=Path('reference/daylight-v020')
im=Image.new('RGB',(1400,1310),'#101824');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,s,size=24,color='#dbeaf8',weight=False):d.text((x,y),s,font=ImageFont.truetype(bold if weight else font,size),fill=color)
def box(x,y,w,h):d.rounded_rectangle((x,y,x+w,y+h),18,fill='#1d2938',outline='#40546c',width=2)
txt(38,25,'MALICE · PLAYSTATION 1',42,weight=True)
txt(38,82,'Tappa 22 · Ingresso arancione e settima chiave',28,'#f1ae72')
txt(38,125,'C 6/1/5 · tratto finale visibile nel filmato, prima dell’ostruzione della camera (762–773 s).',20)
for i,(a,c) in enumerate([('2/7','aree parziali giocabili'),('3','teste scalabili'),('7','chiavi percorso locale'),('89','verifiche per formato')]):
 x=38+i*338;box(x,174,315,105);txt(x+18,185,a,36,'#82dfb0',True);txt(x+18,239,c,18)
box(38,300,650,256);box(712,300,650,256)
txt(63,318,'FATTO',29,'#82dfb0',True);txt(737,318,'DA FARE',29,'#ffc980',True)
left=['• Salita sulle tre teste abbassate','• Terrazza alta e ingresso ottagonale','• Cornice rame, rivetti, interno e tubo','• Settima chiave raccolta in salto','• Limite locale senza destinazione inventata']
right=['• Destinazione oltre l’ingresso: ignota','• Rifinire Alice, mazza e animazioni','• Nemici, salute e restanti aree','• Rifinitura modelli, UI e audio','• Test su console PS1 fisica']
for i,z in enumerate(left):txt(63,369+i*34,z,20)
for i,z in enumerate(right):txt(737,369+i*34,z,20)
txt(38,577,'MAPPA DEL LAVORO · codici confermati dal selettore di C',24,'#f4c888',True)
areas=[('1','Bosco / creatura alata','Da ricostruire'),('2','Bosco felino / strega / stagno','Parziale giocabile'),('5','Isole erbose / tutorial mazza','Parziale giocabile'),('7','Radura / rampe','Da ricostruire'),('9','Interno infuocato','Da ricostruire'),('13','Piloni / scorta','Da ricostruire'),('15','Ingresso lunare / corridoi','Da ricostruire')]
for i,(n,lab,stat) in enumerate(areas):
 x=38+(i%2)*682;y=622+(i//2)*43;box(x,y,650,38);txt(x+12,y+7,f'6/1/{n:<2}  {lab}',17);txt(x+460,y+7,stat,16,'#82dfb0' if n in ('2','5') else '#ffc980')
txt(38,808,'CONFRONTO E PROVE NATIVE · prima approssimazione',24,'#f4c888',True)
for i,(p,lab) in enumerate([(ref/'113.jpg','Fonte C · ingresso arancione'),(b/'day-bird-head-high.ppm','v0.22 · salita sulle teste'),(b/'day-exit-approach.ppm','v0.22 · cornice ottagonale'),(b/'day-exit-key.ppm','v0.22 · settima chiave')]):
 x=38+i*338;im.paste(Image.open(p).convert('RGB').resize((320,240)),(x,849));txt(x,1095,lab,18,'#82dfb0' if i>0 else '#f4c888')
box(38,1135,1324,143)
txt(60,1150,'VERIFICA',21,'#82dfb0',True)
txt(60,1183,'Percorso locale: 7 chiavi. Dopo l’ingresso il filmato è ostruito; nessuna destinazione inventata.',20)
txt(60,1217,'Due aree parziali su sette documentate; nessuna percentuale del gioco completo.',20)
txt(60,1249,'Ricostruzione indipendente: tributo al team PS1 di Argonaut Games. Nessuna ROM originale recuperata.',18)
im.save(b/'malice-v0.22-progressione.png')
