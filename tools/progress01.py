from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
b=Path('build');im=Image.new('RGB',(1400,920),'#101824');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,s,size=24,color='#dbeaf8',weight=False):d.text((x,y),s,font=ImageFont.truetype(bold if weight else font,size),fill=color)
def box(x,y,w,h):d.rounded_rectangle((x,y,x+w,y+h),18,fill='#1d2938',outline='#40546c',width=2)
txt(38,25,'MALICE · PLAYSTATION 1',42,weight=True)
txt(38,81,'Tappa 1 · Base tecnica 3D e fonti',28,'#f1ae72')
txt(38,125,'Prima calibrazione nativa: nessun modello o livello originale dichiarato ricostruito.',21)
for i,(a,c) in enumerate([('8','immagini catalogate'),('2','formati avviati'),('320×240','GPU PS1 nativa'),('600','frame stabili per prova')]):
 x=38+i*338;box(x,174,315,109);txt(x+18,185,a,36,'#82dfb0',True);txt(x+18,239,c,20)
box(38,309,650,282);box(712,309,650,282)
txt(63,328,'FATTO',29,'#82dfb0',True);txt(737,328,'DA FARE',29,'#ffc980',True)
left=['• Riferimenti della versione PS1 identificati','• PSn00bSDK e toolchain MIPS','• Rendering 3D GPU/GTE, texture e profondità','• Movimento, salto, camera e collisione','• EXE e BIN/CUE avviati in PCSX-ReARMed']
right=['• Analisi separata dei filmati forniti','• Identificare livelli, camera e HUD','• Modellare Alice e ambienti fedeli','• Ricostruire animazioni e meccaniche','• Validazione su hardware fisico']
for i,z in enumerate(left):txt(63,378+i*39,z,20)
for i,z in enumerate(right):txt(737,378+i*39,z,20)
for i,(n,label) in enumerate([('initial','Base 3D'),('move','Movimento'),('jump','Salto'),('camera','Camera ruotata')]):
 x=38+i*338;txt(x,628,label,20,weight=True);im.paste(Image.open(b/f'calibration-{n}.ppm').resize((300,225),Image.Resampling.NEAREST),(x,655))
txt(38,889,'Schermate effettive dell’emulatore: scena matematica di prova, da sostituire con la ricostruzione documentata.',18,'#afc2d7')
im.save(b/'malice-v0.01-progressione.png')
