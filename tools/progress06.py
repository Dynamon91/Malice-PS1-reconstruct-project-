from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
b=Path('build');r=Path('reference/video03/cat-track')
im=Image.new('RGB',(1400,1180),'#101824');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,s,size=24,color='#dbeaf8',weight=False):d.text((x,y),s,font=ImageFont.truetype(bold if weight else font,size),fill=color)
def box(x,y,w,h):d.rounded_rectangle((x,y,x+w,y+h),18,fill='#1d2938',outline='#40546c',width=2)
txt(38,25,'MALICE · PLAYSTATION 1',42,weight=True)
txt(38,81,'Tappa 6 · Prima sezione C: forma felina',28,'#f1ae72')
txt(38,125,'Subcontinent 6 / Level 1 / Area 2: radura giocabile, livello completo ancora da ricostruire.',21)
for i,(a,c) in enumerate([('5/5','cristalli raccolti nei test'),('14','punti sul terreno'),('34','riferimenti statici PS1'),('2/2','formati PS1 testati')]):
 x=38+i*338;box(x,174,315,109);txt(x+18,185,a,36,'#82dfb0',True);txt(x+18,239,c,18)
box(38,309,650,272);box(712,309,650,272)
txt(63,328,'FATTO',29,'#82dfb0',True);txt(737,328,'DA FARE',29,'#ffc980',True)
left=['• Codice 6/1/2 collegato alla prima radura','• Contorno del terreno da filmato C','• Modello felino 3D, strisce e salto/rotazione','• Cinque cristalli, scintille e collisioni','• Test di ritorno al titolo e regressioni A/B']
right=['• Rifinitura felino, materiali, luce e camera','• Proseguire verso nido, strega e stagno','• Dialoghi e interazioni documentate','• Completare le altre aree C','• Validazione su console fisica']
for i,z in enumerate(left):txt(63,377+i*36,z,20)
for i,z in enumerate(right):txt(737,377+i*36,z,20)
txt(38,606,'CONFRONTO · filmato C e prima ricostruzione nativa (non definitiva)',23,'#f4c888',True)
for i,(ref,cap,lab) in enumerate([('007','initial','≈ 4:53,20 · radura'),('010','side','≈ 4:53,50 · profilo')]):
 x=38+i*682;txt(x,641,lab,20,weight=True)
 im.paste(Image.open(r/f'{ref}.png'),(x,671));im.paste(Image.open(b/f'cat-{cap}.ppm'),(x+332,671))
 txt(x,915,'Video C',18,'#f4c888');txt(x+332,915,'PS1 nativa',18,'#82dfb0')
txt(38,952,'PROVE NATIVE',24,'#82dfb0',True)
for i,(n,lab) in enumerate([('selector','Selettore\n6/1/2'),('first-pickup','Raccolta\ncristalli'),('flip','Salto e\nrotazione')]):
 x=38+i*450;f=Image.open(b/f'cat-{n}.ppm').resize((256,192),Image.Resampling.NEAREST);im.paste(f,(x,984));txt(x+266,1020,lab,18)
im.save(b/'malice-v0.06-progressione.png')
