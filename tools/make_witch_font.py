"""Independent narrow, crooked storybook lettering for the documented PS1 dialogue.
Paths are authored here, not traced/copied from source pixels. Coordinates are
native pixel units, rendered at 4x then coverage-quantized to RGB555.
"""
from PIL import Image,ImageDraw
import numpy as np
# Width, continuous calligraphic strokes (x,y). Ascenders 0..15,
# lower case x-height 5..15, descenders down to 17.
GLYPHS = {
'A':(8,'0,15 2,10 3,5 4,0 5,4 6,10 7,15;1,10 6,9;0,15 2,14;5,14 7,15'),
'C':(8,'7,3 5,1 2,2 1,6 1,11 3,14 6,15 7,12'),
'D':(8,'0,1 3,2 3,7 2,12 1,15;3,2 6,3 7,7 7,11 5,14 1,15'),
'E':(8,'7,2 2,1 2,6 3,10 2,15 7,14;2,8 6,7;6,1 7,4;7,12 7,14'),
'F':(8,'7,2 2,1 2,7 3,12 2,15;2,7 6,6;0,1 3,2;0,15 4,14'),
'H':(9,'1,1 2,5 1,10 2,15;7,1 6,6 7,10 6,15;2,8 6,7;0,0 3,2;5,2 8,0'),
'I':(5,'1,1 3,2 2,6 3,12 2,15;0,1 4,1;0,15 4,14'),
'J':(7,'3,1 6,1 5,5 5,12 3,15 1,15 0,12'),
'L':(7,'0,1 3,2 2,7 3,12 2,15 6,14 6,12'),
'M':(9,'0,15 1,10 1,1 2,3 4,10 6,3 7,1 7,10 8,15;0,15 2,14;6,14 8,15'),
'N':(9,'0,15 1,10 1,1 3,4 5,10 7,15 7,6 8,1;0,1 2,2;6,2 8,1'),
'O':(9,'5,1 2,2 1,7 1,11 3,15 6,14 7,10 7,5 5,1'),
'S':(8,'7,3 5,1 2,2 1,5 3,7 6,9 7,12 5,15 2,14 1,12'),
'T':(8,'0,3 1,1 7,1 7,3;4,2 3,7 4,12 3,15;2,15 5,14'),
'U':(9,'0,1 2,2 1,6 2,12 4,15 6,14 7,11 7,2 8,1'),
'W':(11,'0,1 2,4 3,14 5,10 5,4 6,9 8,15 9,5 10,1'),
'Y':(9,'0,1 2,3 4,8 7,2 8,1;4,8 3,12 4,15;2,15 6,14'),
'a':(7,'6,7 4,5 2,6 1,10 2,14 4,15 6,12;6,6 5,10 6,14 7,15'),
'b':(7,'1,0 2,3 1,11 2,15;2,8 4,5 6,7 6,12 4,15 2,14'),
'c':(6,'5,7 4,5 2,6 1,9 1,12 3,15 5,13'),
'd':(7,'6,0 5,4 6,9 5,14 7,15;5,7 3,5 1,7 1,12 3,15 5,13'),
'e':(7,'1,10 5,8 5,6 3,5 1,8 1,12 3,15 6,13'),
'f':(5,'5,2 4,0 2,1 1,4 2,8 1,12 2,15;0,6 4,6;1,15 3,14'),
'g':(7,'6,6 4,5 2,6 1,10 2,13 4,14 6,11;6,5 5,10 6,14 5,17 2,17 1,16'),
'h':(7,'1,0 2,4 1,10 2,15;2,8 4,5 6,7 5,11 6,15'),
'i':(5,'2,1 3,2 2,3;1,6 3,5 2,10 2,14 4,15'),
'j':(5,'3,1 4,2 3,3;1,6 3,5 3,11 2,17 0,16'),
'k':(7,'1,0 2,5 1,10 2,15;6,5 2,10 5,11 6,15'),
'l':(5,'3,0 1,2 2,6 1,11 2,14 4,15'),
'm':(10,'0,7 2,5 1,14 2,15;2,8 4,5 5,7 4,13 5,15;5,8 7,5 9,7 8,12 9,15'),
'n':(7,'0,7 2,5 1,11 2,15;2,8 4,5 6,7 5,12 6,15'),
'o':(7,'4,5 2,6 1,10 2,13 4,15 6,12 6,8 4,5'),
'p':(7,'0,7 2,5 1,11 2,17;2,8 4,5 6,7 6,11 4,14 2,13'),
'q':(7,'6,5 4,5 2,7 1,11 3,14 5,12;6,6 5,13 6,17'),
'r':(6,'0,7 2,5 1,11 2,15;2,8 4,5 5,7'),
's':(6,'5,7 3,5 1,7 2,9 4,10 5,12 3,15 1,13'),
't':(5,'3,2 2,6 3,10 2,13 3,15 4,14;0,6 4,6'),
'u':(7,'0,6 2,5 1,10 2,14 4,15 6,12;6,5 5,11 6,15'),
'v':(7,'0,6 2,7 3,14 4,15 6,8 6,5'),
'w':(10,'0,6 2,7 3,14 5,9 6,14 7,15 9,7 9,5'),
'x':(7,'1,5 3,9 6,15;6,5 4,9 1,15'),
'y':(7,'0,6 2,5 1,10 3,13 5,11 6,5;6,8 5,14 4,17 1,16'),
'z':(6,'1,7 2,5 5,6 1,14 5,15 5,13'),
'2':(7,'1,3 3,1 5,2 6,5 4,8 1,14 6,15 6,12'),
'3':(7,'1,2 4,1 6,3 5,6 3,8 5,8 6,11 5,14 2,15 1,13'),
'!':(4,'1,1 2,4 1,10;2,13 1,15'),
'?':(7,'1,3 3,0 5,1 6,4 4,7 3,10;3,13 3,15'),
'.':(4,'1,13 2,14 1,15'),
',':(4,'2,13 2,15 1,17'),
"'":(4,'2,1 2,3 1,5'),
}
SS=4
def glyph(ch):
    width,paths=GLYPHS[ch]
    mask=Image.new('L',((width+2)*SS,18*SS))
    d=ImageDraw.Draw(mask)
    for path in paths.split(';'):
        points=[tuple(float(n) for n in pair.split(',')) for pair in path.split()]
        # A tapered pen: thick verticals and fine connecting diagonals.
        for (x,y),(X,Y) in zip(points,points[1:]):
            stroke=1.65 if abs(Y-y)>=abs(X-x) else 1.25
            a=((x+1)*SS,y*SS+1);b=((X+1)*SS,Y*SS+1)
            d.line((a,b),fill=255,width=round(stroke*SS))
        for x,y in points[1:-1]:
            r=.45*SS;X=(x+1)*SS;Y=y*SS+1
            d.ellipse((X-r,Y-r,X+r,Y+r),fill=255)
    a=np.asarray(mask.resize((width+2,18),Image.Resampling.BOX),dtype=float)/255
    # Deliberate vertical cream-to-cyan shading; no compression/noise.
    colors=np.array([[240,242,229],[213,232,235],[139,190,218],[59,128,172]],float)
    y=np.arange(18)/17*3
    pal=np.stack([np.interp(y,np.arange(4),colors[:,i]) for i in range(3)],axis=1)
    rgb=np.round((a[:,:,None]**.85)*pal[:,None,:]).astype('uint8')
    rgb[a<.12]=0
    return Image.fromarray(rgb),width+1
def icon(ch):
    im=Image.new('RGB',(16,18));d=ImageDraw.Draw(im)
    d.ellipse((1,2,14,15),fill=(34,38,43),outline=(93,100,105))
    d.ellipse((3,4,12,13),fill=(18,21,28))
    col={'×':(120,158,240),'○':(224,103,101),'□':(216,130,194)}[ch]
    if ch=='×':
        d.line((5,6,10,11),fill=col,width=2);d.line((10,6,5,11),fill=col,width=2)
    elif ch=='○':d.ellipse((4,5,11,12),outline=col,width=2)
    else:d.rectangle((4,5,11,12),outline=col,width=2)
    return im,17
def draw_page(lines,page):
    out=Image.new('RGB',(256,56))
    for j,line in enumerate(lines):
        # Observed lines have wider tracking in the numerical list and
        # button tutorial than the compact greeting. Other lines retain
        # the authored natural widths so long lines fit without clipping.
        extra={(0,0):.24,(5,0):1.2,(5,1):1.0,(10,0):1.4}.get((page,j),0)
        x=4.0
        for ch in line:
            if ch==' ':
                x+=5+extra;continue
            im,advance=icon(ch) if ch in '×○□' else glyph(ch)
            X=round(x)
            if X+im.width>256:raise ValueError((line,x,ch))
            a=np.array(im);p=out.crop((X,j*18+2,X+im.width,j*18+20))
            # Black is transparent; avoid overlap erasing previous narrow stroke.
            out.paste(Image.fromarray(np.maximum(a,np.array(p))), (X,j*18+2))
            x+=advance+extra
    return out
