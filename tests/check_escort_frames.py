"""Verify actual 5/5 HUD and escort caption in rendered area 13 frames."""
from PIL import Image
import numpy as np
from pathlib import Path
import argparse
parser=argparse.ArgumentParser()
parser.add_argument('--capture-root',type=Path,default=Path('build'))
parser.add_argument('--legacy-bright-green',action='store_true',help='Replay the former saturated-green assertion on an archived pre-v0.88 build')
args=parser.parse_args()
root=args.capture_root
atlas=np.array(Image.open('build/day-health.png').convert('RGB'))
def bright(rgb):return (rgb[:,:,0]>100)&(rgb[:,:,1]>100)&(rgb[:,:,2]>110)
for file,hp in [(n,5) for n in ['escort-entry.ppm','escort-root.ppm','escort-pillar-base.ppm','escort-tier1.ppm','escort-tier2.ppm','escort-tier3.ppm','escort-ledge.ppm','escort-dialog.ppm','escort-accepted.ppm','escort-follow.ppm','escort-gap-edge.ppm','escort-gap-land.ppm','escort-gold.ppm','escort-first-reaction.ppm','escort-second-approach.ppm','escort-bat-reaction.ppm']]+[(n,4) for n in ['escort-hp4.ppm','escort-gold2.ppm','escort-pink.ppm','escort-stone.ppm','escort-inner.ppm','escort-inner-climb.ppm','escort-green-entry.ppm','escort-green-gold.ppm','escort-green-stem.ppm','escort-lower-edge.ppm','escort-lower.ppm','escort-upper.ppm','escort-final-leaf.ppm','escort-final-lower.ppm','escort-final-flowers.ppm','escort-final-stem.ppm','escort-limit.ppm']]:
 screen=np.array(Image.open(root/file).convert('RGB'))
 assert screen.shape[:2]==(240,320)
 actual=bright(screen[11:43,18:82])
 scores=[]
 for h in range(6):
  mask=bright(atlas[h*32:(h+1)*32])
  scores.append(min(int(np.sum((actual!=np.roll(np.roll(mask,dx,axis=1),dy,axis=0))[:25,30:46])) for dx in range(-2,3) for dy in range(-2,3)))
 print(file,'best',np.argmin(scores),scores)
 assert np.argmin(scores)==hp
print('PASS 33 native escort-area HUD captures confirm 5/5 and 4/5')

cap=bright(np.asarray(Image.open('build/escort-caption.png').convert('RGB')))
scr=bright(np.asarray(Image.open(root/'escort-dialog.ppm').convert('RGB'))[156:204,25:281])
# GPU rasterization and RGB555 quantization can move an edge by one pixel.
from scipy.ndimage import binary_dilation
precision=(scr&binary_dilation(cap,iterations=1)).sum()/scr.sum()
recall=(cap&binary_dilation(scr,iterations=1)).sum()/cap.sum()
print('caption glyphs',int(scr.sum()),'reference',int(cap.sum()),'within one pixel precision/recall',float(precision),float(recall))
assert scr.sum()>700 and min(precision,recall)>.95
print('PASS visible native caption matches generated three-line glyph image within one pixel')

pink=np.asarray(Image.open(root/'escort-pink.ppm').convert('RGB'))
n=int(((pink[:,:,0]>150)&(pink[:,:,2]>80)&(pink[:,:,1]<80)).sum())
print('visible magenta bloom pixels',n)
assert n>400
print('PASS visible magenta blooms')

green=np.asarray(Image.open(root/'escort-green-entry.ppm').convert('RGB')).astype(np.int32)
# v0.88 intentionally reduces the previously over-saturated atlas.
# Presence must be tested independently of requiring thousands of
# channel>120 pixels. Keep the historical check for archived builds.
r,g,b=green.transpose(2,0,1)
if args.legacy_bright_green:
 n=int(((g>120)&(g>r*2)&(g>b*2)).sum())
 print('legacy visible bright green foliage pixels',n)
 assert n>2500
else:
 mask=(g>50)&(g>r*2)&(g>b*2)
 highlights=(g>100)&(g>r*2)&(g>b*2)
 print('visible green foliage pixels',int(mask.sum()),'lower image',int(mask[100:].sum()),'highlights',int(highlights.sum()))
 assert mask.sum()>5000 and mask[100:].sum()>3500 and highlights.sum()>2000
print('PASS visible green clearing')

assert np.asarray(Image.open(root/'escort-final-black.ppm').convert('RGB')).max()==0
print('PASS explicit return black frame')
sel=np.asarray(Image.open(root/'escort-final-selector.ppm').convert('RGB'))
assert bright(sel[15:42,65:255]).sum()>100 and bright(sel[194:225,110:220]).sum()>35
print('PASS rendered selector title and Return glyphs')
