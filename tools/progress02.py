from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
b=Path('build');r=Path('reference/video01/keyframes')
im=Image.new('RGB',(1400,1120),'#101824');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,s,size=24,color='#dbeaf8',weight=False):d.text((x,y),s,font=ImageFont.truetype(bold if weight else font,size),fill=color)
def box(x,y,w,h):d.rounded_rectangle((x,y,x+w,y+h),18,fill='#1d2938',outline='#40546c',width=2)
txt(38,25,'MALICE · PLAYSTATION 1',42,weight=True)
txt(38,81,'Tappa 2 · Primo filmato e studio 3D di Alice',28,'#f1ae72')
txt(38,125,'Ricostruzione interpretativa del personaggio; la scena di prova non è un livello originale.',21)
for i,(a,c) in enumerate([('9:59','durata filmato'),('17.971','frame sorgente'),('120','campioni visuali'),('2/2','formati PS1 testati')]):
 x=38+i*338;box(x,174,315,109);txt(x+18,185,a,36,'#82dfb0',True);txt(x+18,239,c,20)
box(38,309,650,272);box(712,309,650,272)
txt(63,328,'FATTO',29,'#82dfb0',True);txt(737,328,'DA FARE',29,'#ffc980',True)
left=['• Base nativa 3D PS1 funzionante','• Catalogo del montaggio PlayStation Museum','• Modello poligonale di Alice, volto e martello','• Prima animazione di cammino e salto','• EXE / BIN-CUE: test e zero overflow']
right=['• Confronto delle altre versioni del prototipo','• Rifinitura personaggio, texture e animazioni','• Ricostruzione del bosco e dei livelli','• HUD, nemici, poteri e interazioni','• Verifica su console fisica']
for i,z in enumerate(left):txt(63,377+i*36,z,20)
for i,z in enumerate(right):txt(737,377+i*36,z,20)
txt(38,604,'RIFERIMENTO A · fotogrammi forniti dall’utente',24,'#f4c888',True)
for i,(n,lab) in enumerate([(109,'01:49 · martello'),(167,'02:47 · retro'),(229,'03:49 · volto sotto incantesimo')]):
 x=38+i*450;f=Image.open(r/f'{n:03}.png')
 f.thumbnail((360,190));im.paste(f,(x,644));txt(x,839,lab,18)
txt(38,875,'BUILD v0.02 · catture effettive dell’emulatore',24,'#82dfb0',True)
for i,(n,lab) in enumerate([('rear','Retro'),('side','Profilo'),('front','Fronte')]):
 x=38+i*450;f=Image.open(b/f'model-{n}.ppm').resize((256,192),Image.Resampling.NEAREST);im.paste(f,(x,914));txt(x+275,977,lab,20)
im.save(b/'malice-v0.02-progressione.png')
