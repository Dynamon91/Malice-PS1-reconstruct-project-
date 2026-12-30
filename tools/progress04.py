from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
b=Path('build');r=Path('reference/video02/keyframes')
im=Image.new('RGB',(1400,1170),'#101824');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,s,size=24,color='#dbeaf8',weight=False):d.text((x,y),s,font=ImageFont.truetype(bold if weight else font,size),fill=color)
def box(x,y,w,h):d.rounded_rectangle((x,y,x+w,y+h),18,fill='#1d2938',outline='#40546c',width=2)
txt(38,25,'MALICE · PLAYSTATION 1',42,weight=True)
txt(38,81,'Tappa 4 · Secondo filmato, Alice e comandi documentati',28,'#f1ae72')
txt(38,125,'Le due fonti restano separate. Volto normale e meccaniche ora documentati nel filmato B.',21)
for i,(a,c) in enumerate([('18:51','durata totale dei filmati'),('31.861','frame sorgente B'),('106','campioni del filmato B'),('2/2','formati PS1 testati')]):
 x=38+i*338;box(x,174,315,109);txt(x+18,185,a,36,'#82dfb0',True);txt(x+18,239,c,18)
box(38,309,650,272);box(712,309,650,272)
txt(63,328,'FATTO',29,'#82dfb0',True);txt(737,328,'DA FARE',29,'#ffc980',True)
left=['• Catalogo separato della versione 2','• Volto normale ridisegnato; occhi e battito','• Codini, guanti, fascia e scarpe rivisti','• L1/R2, doppio salto, calcio: studio B','• Regressioni A e comandi B verificati']
right=['• Rifinire ancora mesh e texture di Alice','• Migliorare luce e vegetazione del bosco','• Nemici e reazione al calcio, boss e rami','• Completare le sezioni note dei livelli','• Validazione su console fisica']
for i,z in enumerate(left):txt(63,377+i*36,z,20)
for i,z in enumerate(right):txt(737,377+i*36,z,20)
txt(38,605,'ALICE NORMALE · confronti visivi (non modello definitivo)',24,'#f4c888',True)
for i,(t,n,lab) in enumerate([(295,'b-front','Occhi aperti'),(297,'b-blink','Battito delle palpebre')]):
 x=38+i*682
 source=Image.open(r/f'{t:03}.png').crop((540,140,780,475)).resize((172,240),Image.Resampling.LANCZOS)
 native=Image.open(b/f'{n}.ppm').crop((105,58,214,209)).resize((172,240),Image.Resampling.NEAREST)
 im.paste(source,(x,650));im.paste(native,(x+190,650))
 txt(x,897,'Video B',18,'#f4c888');txt(x+190,897,'PS1 nativa',18,'#82dfb0');txt(x+380,732,lab,19)
txt(38,936,'CONTROLLO B · prove native, nel sandbox (non mappa B)',23,'#82dfb0',True)
for i,(n,lab) in enumerate([('b-doublejump','Doppio salto'),('b-kick','Calcio'),('forest-heldout','Regressione A')]):
 x=38+i*450
 im.paste(Image.open(b/f'{n}.ppm').resize((256,192),Image.Resampling.NEAREST),(x,971));txt(x+266,1010,lab,18)
im.save(b/'malice-v0.04-progressione.png')
