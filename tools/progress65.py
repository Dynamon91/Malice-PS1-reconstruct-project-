from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
b=Path('build')
im=Image.new('RGB',(1400,1695),'#101824');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,s,size=24,color='#dbeaf8',weight=False):d.text((x,y),s,font=ImageFont.truetype(bold if weight else font,size),fill=color)
def box(x,y,w,h):d.rounded_rectangle((x,y,x+w,y+h),18,fill='#1d2938',outline='#40546c',width=2)
txt(38,25,'MALICE · PLAYSTATION 1',42,weight=True)
txt(38,82,'Tappa 65 · Dimora, radici e lanterne della strega',28,'#f1ae72')
txt(38,125,'C 330–400 s · dettagli della dimora · riferimenti PS1',20)
for i,(a,c) in enumerate([('7/7','aree parziali giocabili'),('42','immagini catalogate'),('63:32','video con sovrapposizioni'),('240','verifiche per formato')]):
 x=38+i*338;box(x,174,315,105);txt(x+18,185,a,36,'#82dfb0',True);txt(x+18,239,c,18)
box(38,300,650,256);box(712,300,650,256)
txt(63,318,'FATTO',29,'#82dfb0',True);txt(737,318,'DA FARE',29,'#ffc980',True)
left=['• Mura arrotondate e illuminazione calda','• Tetto a nove fasce con punta rialzata','• 13 anelli curvi, sei radici e cinque lanterne','• Errore UV della corteccia corretto','• Prestazioni e controlli v0.64 conservati']
right=['• Modello e animazioni della strega','• Inquadratura dei dialoghi e proporzioni','• Modelli e ambienti dello stagno','• Altre aree, UI, animazioni, audio e gameplay','• Test su console PS1 fisica']
for i,z in enumerate(left):txt(63,369+i*34,z,20)
for i,z in enumerate(right):txt(737,369+i*34,z,20)
txt(38,577,'MAPPA DEL LAVORO · codici confermati dal selettore C',24,'#f4c888',True)
areas=[('1','Bosco / sagoma alata'),('2','Bosco felino / strega / stagno'),('5','Isole erbose / tutorial mazza'),('7','Radura / rampe'),('9','Interno infuocato'),('13','Piloni / scorta'),('15','Ingresso lunare / corridoi')]
for i,(n,lab) in enumerate(areas):
 x=38+(i%2)*682;y=622+(i//2)*43;box(x,y,650,38);txt(x+12,y+7,f'6/1/{n:<2}  {lab}',17);txt(x+460,y+7,'Parziale giocabile',16,'#82dfb0')
txt(38,808,'CONFRONTO PRIVATO · MATERIALI E ARCHITETTURA',24,'#f4c888',True)
for i,(p,lab) in enumerate([
 (b/'v059-ref/C350.png','C 350 s · dimora della strega'),
 (b/'v065-baseline/witchpath-cue/witchpath-dialog.ppm','v0.64 · muri e radici'),
 (b/'witchpath-cue/witchpath-dialog.ppm','v0.65 · dimora rifinita'),
 (b/'v059-ref/C375.png','C 375 s · luce e lanterne'),
 (b/'v065-baseline/witchpath-cue/witchpath-door.ppm','v0.64 · ingresso'),
 (b/'witchpath-cue/witchpath-door.ppm','v0.65 · ingresso rifinito')]):
 x=38+(i%3)*446;y=849+(i//3)*338
 a=Image.open(p).convert('RGB').resize((420,315),Image.Resampling.NEAREST)
 im.paste(a,(x,y));txt(x,y+315,lab,17,'#82dfb0' if i in (2,5) else '#f4c888')
box(38,1530,1324,143)
txt(60,1540,'VERIFICA',21,'#82dfb0',True)
txt(60,1571,'240 controlli per formato; sei campioni di colore migliorati.',20)
txt(60,1602,'21.984 pixel del felino invariati in nove viste della porta, per formato.',20)
txt(60,1634,'76 immagini precedenti identiche per formato; stesso ritmo, zero overflow.',18)
im.save(b/'malice-v0.65-progressione.png')
