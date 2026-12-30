from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
b=Path('build');r=Path('reference/video03/menu');im=Image.new('RGB',(1400,1200),'#101824');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,s,size=24,color='#dbeaf8',weight=False):d.text((x,y),s,font=ImageFont.truetype(bold if weight else font,size),fill=color)
def box(x,y,w,h):d.rounded_rectangle((x,y,x+w,y+h),18,fill='#1d2938',outline='#40546c',width=2)
txt(38,25,'MALICE · PLAYSTATION 1',42,weight=True)
txt(38,81,'Tappa 5 · Menu, codici delle aree e fonti recuperate',28,'#f1ae72')
txt(38,125,'Quattro video separati per provenienza; menu C funzionante, livelli C non ancora ricostruiti.',21)
for i,(a,c) in enumerate([('48:20','durata totale dei 4 video'),('7','aree C identificate'),('16','codici area osservati'),('15','immagini distinte in archivio')]):
 x=38+i*338;box(x,174,315,109);txt(x+18,185,a,36,'#82dfb0',True);txt(x+18,239,c,18)
box(38,309,650,272);box(712,309,650,272)
txt(63,328,'FATTO',29,'#82dfb0',True);txt(737,328,'DA FARE',29,'#ffc980',True)
left=['• Titolo C con demo 3D e lettering ripulito','• Selettore, evidenziazione e Continue','• 7 transizioni selettore → area documentate','• 7 immagini nuove e 3 ad alta risoluzione','• Test menu nativo + regressioni A/B']
right=['• Collegare ogni codice al livello ricostruito','• Rifinire Alice, animazioni, luce e materiali','• Ricostruire sfondo esatto e demo del titolo','• Verificare Load Game / Options separati','• Validazione su console fisica']
for i,z in enumerate(left):txt(63,377+i*36,z,20)
for i,z in enumerate(right):txt(737,377+i*36,z,20)
txt(38,605,'MENU C · filmato originale e catture native',24,'#f4c888',True)
for i,(t,n,lab) in enumerate([(55,'title','Titolo'),(168,'selector','Selettore'),(255,'continue','Continue')]):
 x=38+i*450
 source=Image.open(r/f'{t:03}.png').crop((171,0,1108,720)).resize((320,240),Image.Resampling.LANCZOS)
 native=Image.open(b/f'menu-{n}.ppm')
 txt(x,640,lab,20,weight=True);im.paste(source,(x,670));txt(x+323,760,'Video C',16,'#f4c888')
 im.paste(native,(x,933));txt(x+323,1020,'Nativa',16,'#82dfb0')
txt(38,1177,'Demo di sfondo stimata. Le aree C non risultano ancora giocabili nel progetto.',18,'#afc2d7')
im.save(b/'malice-v0.05-progressione.png')
