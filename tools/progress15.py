from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
b=Path('build');ref=Path('reference/daylight-v015')
im=Image.new('RGB',(1400,1310),'#101824');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,s,size=24,color='#dbeaf8',weight=False):d.text((x,y),s,font=ImageFont.truetype(bold if weight else font,size),fill=color)
def box(x,y,w,h):d.rounded_rectangle((x,y,x+w,y+h),18,fill='#1d2938',outline='#40546c',width=2)
txt(38,25,'MALICE · PLAYSTATION 1',42,weight=True)
txt(38,82,'Tappa 15 · Isole adiacenti e chiave',28,'#f1ae72')
txt(38,125,'C 6/1/5 · salti tra le isole, chiave locale e HUD; posizioni e regole stimate.',20)
for i,(a,c) in enumerate([('2/7','aree parziali giocabili'),('3','isole con atterraggio testato'),('1','chiave locale raccoglibile'),('61','verifiche per formato')]):
 x=38+i*338;box(x,174,315,105);txt(x+18,185,a,36,'#82dfb0',True);txt(x+18,239,c,18)
box(38,300,650,256);box(712,300,650,256)
txt(63,318,'FATTO',29,'#82dfb0',True);txt(737,318,'DA FARE',29,'#ffc980',True)
left=['• Collisioni sulle quattro isole locali','• Salti tra tre piattaforme verificati','• Chiave 3D rotante e contatore HUD','• Raccolta unica, ritorno e reset','• 61 verifiche per EXE e BIN/CUE']
right=['• Percorso dietro albero e nido','• Roccia a forma di teschio e altre chiavi','• Rotta verso l’isola più alta','• Restanti aree, modelli, gameplay e audio','• Ottimizzazione e test console fisica']
for i,z in enumerate(left):txt(63,369+i*34,z,20)
for i,z in enumerate(right):txt(737,369+i*34,z,20)
txt(38,577,'MAPPA DEL LAVORO · codici confermati dal selettore di C',24,'#f4c888',True)
areas=[('1','Bosco / creatura alata','Da ricostruire'),('2','Bosco felino / strega / stagno','Parziale giocabile'),('5','Isole erbose / tutorial mazza','Parziale giocabile'),('7','Radura / rampe','Da ricostruire'),('9','Interno infuocato','Da ricostruire'),('13','Piloni / scorta','Da ricostruire'),('15','Ingresso lunare / corridoi','Da ricostruire')]
for i,(n,lab,stat) in enumerate(areas):
 x=38+(i%2)*682;y=622+(i//2)*43;box(x,y,650,38);txt(x+12,y+7,f'6/1/{n:<2}  {lab}',17);txt(x+460,y+7,stat,16,'#82dfb0' if n in ('2','5') else '#ffc980')
txt(38,808,'CONFRONTO E PROVE NATIVE · geometria e pose stimate',24,'#f4c888',True)
for i,(p,lab) in enumerate([(ref/'exact-624.5.png','Fonte C · chiave visibile'),(b/'day-key-launch.ppm','v0.15 · dalla prima isola'),(b/'day-key-hud.ppm','v0.15 · chiave raccolta'),(b/'day-west-island.ppm','v0.15 · isola a ovest')]):
 x=38+i*338;im.paste(Image.open(p).convert('RGB').resize((320,240)),(x,849));txt(x,1095,lab,18,'#82dfb0' if i>0 else '#f4c888')
box(38,1135,1324,143)
txt(60,1150,'VERIFICA',21,'#82dfb0',True)
txt(60,1183,'Atterraggio chiave: x2214 / z1600 / y−180 · ritorno e salto a ovest · raccolta unica.',20)
txt(60,1217,'Il filmato mostra la chiave sull’isola, non la raccolta riuscita; logica locale stimata.',20)
txt(60,1249,'Ricostruzione indipendente: tributo al team PS1 di Argonaut Games. Nessuna ROM originale recuperata.',18)
im.save(b/'malice-v0.15-progressione.png')
