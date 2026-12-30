from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
b=Path('build');r=Path('reference/video01/forest-track')
im=Image.new('RGB',(1400,1190),'#101824');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,s,size=24,color='#dbeaf8',weight=False):d.text((x,y),s,font=ImageFont.truetype(bold if weight else font,size),fill=color)
def box(x,y,w,h):d.rounded_rectangle((x,y,x+w,y+h),18,fill='#1d2938',outline='#40546c',width=2)
txt(38,25,'MALICE · PLAYSTATION 1',42,weight=True)
txt(38,81,'Tappa 3 · Prima geometria locale del bosco',28,'#f1ae72')
txt(38,125,'Studio tridimensionale iniziale: forme, distanze e resa grafica ancora da rifinire.',23)
for i,(a,c) in enumerate([('10','punti sul sentiero'),('1,53 px','errore 3 punti esclusi'),('2/2','formati PS1 testati'),('20 fps','aggiornamenti in emulazione')]):
 x=38+i*338;box(x,174,315,109);txt(x+18,185,a,36,'#82dfb0',True);txt(x+18,239,c,18)
box(38,309,650,252);box(712,309,650,252)
txt(63,328,'FATTO',29,'#82dfb0',True);txt(737,328,'DA FARE',29,'#ffc980',True)
left=['• Sentiero 3D da contorno misurato','• Due viste e tre punti di controllo separati','• Tronchi, baccello, pipistrelli e barriera','• HUD e primo avviso interattivo','• Collisioni e camera: test senza overflow']
right=['• Rifinitura modelli/texture e luce del bosco','• Completare il tratto visibile e altre aree','• Migliorare animazioni, camera e prestazioni','• Nemici, poteri, interazioni e HUD dinamico','• Validazione su console fisica']
for i,z in enumerate(left):txt(63,377+i*34,z,20)
for i,z in enumerate(right):txt(737,377+i*34,z,20)
txt(38,582,'CONFRONTO A · 2 finestre del filmato e ricostruzione nativa',24,'#f4c888',True)
for i,(ref,cap,lab) in enumerate([('011','initial','≈ 1:48,75 · prima vista'),('025','heldout','≈ 1:50,15 · seconda vista')]):
 x=38+i*682
 txt(x,620,lab,20,weight=True)
 im.paste(Image.open(r/f'{ref}.png'),(x,651))
 im.paste(Image.open(b/f'forest-{cap}.ppm'),(x+332,651))
 txt(x,895,'Filmato originale',18,'#f4c888');txt(x+332,895,'Build v0.03 (emulatore)',18,'#82dfb0')
txt(38,934,'PROVE IN EMULAZIONE',24,'#82dfb0',True)
for i,(n,lab) in enumerate([('path','Movimento'),('turned','Camera vicino\nal tronco'),('warning','Barriera e segnale')]):
 x=38+i*450;f=Image.open(b/f'forest-{n}.ppm').resize((256,192),Image.Resampling.NEAREST);im.paste(f,(x,974));txt(x+265,1010,lab,17)
# avoid overlong final labels with text break
im.save(b/'malice-v0.03-progressione.png')
