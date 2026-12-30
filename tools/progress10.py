from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
b=Path('build');r=Path('reference/video03/spore-area')
im=Image.new('RGB',(1400,1180),'#101824');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,s,size=24,color='#dbeaf8',weight=False):d.text((x,y),s,font=ImageFont.truetype(bold if weight else font,size),fill=color)
def box(x,y,w,h):d.rounded_rectangle((x,y,x+w,y+h),18,fill='#1d2938',outline='#40546c',width=2)
txt(38,25,'MALICE · PLAYSTATION 1',42,weight=True)
txt(38,81,'Tappa 10 · Percorso laterale e stagno',28,'#f1ae72')
txt(38,125,'C 6/1/2 · Ricostruzione locale da filmato, ancora non definitiva.',21)
for i,(a,c) in enumerate([('17','cristalli nel percorso'),('5','ninfee ricostruite'),('38','riferimenti statici PS1'),('38','verifiche per formato')]):
 x=38+i*338;box(x,174,315,109);txt(x+18,185,a,36,'#82dfb0',True);txt(x+18,239,c,18)
box(38,309,650,272);box(712,309,650,272)
txt(63,328,'FATTO',29,'#82dfb0',True);txt(737,328,'DA FARE',29,'#ffc980',True)
left=['• Sentiero laterale, radici e arco di edera','• Sei cristalli aggiuntivi, acqua e sponda','• Ninfee, fiori blu e piattaforma rialzata','• Salti tra ninfee e fungo verificati','• Controllo memoria PS1 e regressioni A/B']
right=['• Cristalli sospesi, comportamento acqua','• Oggetti richiesti e reazioni dei mostri','• Rifinitura felino, strega, materiali e UI','• Completare le altre aree C','• Validazione su console fisica']
for i,z in enumerate(left):txt(63,377+i*36,z,20)
for i,z in enumerate(right):txt(737,377+i*36,z,20)
txt(38,606,'CONFRONTO · filmato C e ricostruzione nativa (composizione stimata)',23,'#f4c888',True)
for i,(ref,cap,lab) in enumerate([('144','pond-shore','7:05,50 · sponda'),('168','pond-lily2','7:37,50 · ninfee')]):
 # first label is 425.5 seconds = 7:05.5; second 437.5 = 7:17.5.
 if i:lab='7:17,50 · ninfee'
 x=38+i*682;txt(x,641,lab,20,weight=True)
 im.paste(Image.open(r/f'{ref}.png'),(x,671));im.paste(Image.open(b/f'{cap}.ppm'),(x+332,671))
 txt(x,915,'Video C',18,'#f4c888');txt(x+332,915,'PS1 nativa',18,'#82dfb0')
txt(38,952,'PROVE NATIVE',24,'#82dfb0',True)
for i,(n,lab) in enumerate([('side-arch','Passaggio\nsotto radice'),('pond-lily1','Prima\nninfea'),('pond-cap','Fungo\nrialzato')]):
 x=38+i*450;f=Image.open(b/f'{n}.ppm').resize((256,192),Image.Resampling.NEAREST);im.paste(f,(x,984));txt(x+266,1020,lab,18)
im.save(b/'malice-v0.10-progressione.png')
