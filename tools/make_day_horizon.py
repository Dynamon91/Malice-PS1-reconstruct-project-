"""Independent, periodic paletted PS1 horizon art for C 6/1/5.

No reference pixels: C 605, 610, 730 are used only for the observed motifs,
proportions and colours (capped trunks, leaning weathered spires, blue haze,
rounded pale clouds). The placements are a visual approximation.
"""
from pathlib import Path
import re,sys
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter
W,H=512,64
local_mask=np.zeros((H,W),dtype=bool)
rng=np.random.default_rng(52615730)
y,x=np.mgrid[0:H,0:W]
def noise(sig,amp):
    f=gaussian_filter(rng.normal(size=(H,W)),sig,mode=('reflect','wrap'))
    return f*amp/max(f.std(),1e-8)
# Periodic cobalt sky, dense rounded cyan-white clouds in two loose belts.
cloud=np.zeros((H,W),float)
for _ in range(84):
    cx=rng.uniform(0,W);cy=rng.uniform(3,27)
    rx=rng.uniform(3.6,9.0);ry=rng.uniform(3.8,7.8)
    dx=np.minimum(abs(x-cx),W-abs(x-cx))
    blob=np.exp(-((dx/rx)**2+((y-cy)/ry)**2)*1.8)
    cloud+=blob*rng.uniform(.52,.92)
cloud=np.clip((cloud+noise(.9,.06)-.12)*1.35,0,1)
cloud*=np.clip((36-y)/10,0,1)
sky=np.zeros((H,W,3),float)
sky[:,:,0]=2+cloud*166
sky[:,:,1]=76+y*.18+cloud*185
sky[:,:,2]=187+y*.12+cloud*78
# Low, irregular blue-green distant island silhouettes underneath the spires.
def periodic_shape(cx,pts):
    mask=Image.new('L',(W,H));d=ImageDraw.Draw(mask)
    for off in (-W,0,W):d.polygon([(cx+px+off,py) for px,py in pts],fill=255)
    return np.asarray(mask,dtype=float)/255
def paint(mask,colors):
    global sky
    sky=sky*(1-mask[:,:,None])+np.asarray(colors)*mask[:,:,None]
# Gentle far ridge, not an asserted map.
ridge=gaussian_filter(rng.normal(size=W),4.0,mode='wrap')
ridge=47+np.clip(ridge*16,-7,7)
mask=(y>=ridge[None,:])&(y<=58)
ridge_col=np.zeros_like(sky)
ridge_col[:,:,0]=12;ridge_col[:,:,1]=50+noise(2.0,4);ridge_col[:,:,2]=71+noise(2.0,5)
paint(mask.astype(float),ridge_col)
def spire(cx,h,w,lean,base=56,far=False):
    # A bent, asymmetric pointed form with an uneven flank.
    pts=[(-w*.54,base),(-w*.48,base-3),(-w*.31,base-h*.40),
         (-w*.20+lean*.42,base-h*.72),(lean,base-h),
         (lean+w*.18,base-h*.76),(w*.24+lean*.44,base-h*.52),
         (w*.39,base-h*.22),(w*.60,base)]
    if not far:
        local_mask[:]|=periodic_shape(cx,pts)>0
        # C607: sharper uneven golden ridges and broader irregular
        # lower shoulders, silhouette still approximate.
        pts=[(-w*.68,base),(-w*.57,base-3),(-w*.45,base-h*.19),
             (-w*.32,base-h*.43),(-w*.14+lean*.42,base-h*.70),
             (lean,base-h),(lean+w*.14,base-h*.84),
             (w*.30+lean*.35,base-h*.51),(w*.50,base-h*.24),
             (w*.62,base)]
    mask=periodic_shape(cx,pts)
    if not far:local_mask[:]|=mask>0
    dx=((x-cx+W/2)%W)-W/2
    t=np.clip((base-y)/h,0,1);center=lean*t
    side=np.clip((dx-center)/max(w,1),-.6,.6)
    lit=np.exp(-((side+.18)/.27)**2)
    g=noise(1.0,3)+np.sin(y*.7+dx*.5)*3
    c=np.stack([20+lit*79+g,29+lit*62+g,22+lit*21+g*.3],axis=2)
    if far:c=c*.67+np.array([2,35,67])*.33
    else:
        # Sunlit ochre facets with dark blue-brown shadow, source C607.
        ridge=np.clip(lit*(.84+.16*np.sin(t*7+dx*.17)),0,1)
        c=np.stack([20+ridge*151+g,22+ridge*130+g,20+ridge*77+g*.3],axis=2)
    paint(mask,c)
# Multiple hand-arranged clusters, with smaller, muted silhouettes behind.
for cx in [4,23,37,56,71,91,112,135,162,183,203,225,249,265,281,300,322,346,363,384,404,420,451,476,493]:
    spire(cx,int(rng.integers(10,21)),float(rng.uniform(4,9)),float(rng.uniform(-2.2,2.2)),55,True)
for cx,h,w,lean in [(5,28,8,-2),(24,17,5,1.2),(32,34,10,2),(65,25,8,-2),(75,17,6,2),(100,31,9,-2),(123,24,7,2),(151,20,7,-1),(173,32,8,2),(190,18,6,-1),(216,30,9,-2),(235,23,7,2),(272,34,11,-2),(291,21,6,1),(315,26,8,-2),(332,18,6,1),(357,31,9,2),(380,25,7,-1),(396,33,10,2),(422,20,6,-2),(448,28,9,2),(468,21,7,-1),(491,31,8,-2)]:
    spire(cx,h,w,lean,57,False)
def stump(cx,h,w,base=57):
    top=base-h
    pts=[(-w*.45,base),(-w*.43,base-5),(-w*.38,top+7),
         (-w*.52,top+2),(-w*.52,top),(w*.52,top),
         (w*.49,top+4),(w*.37,top+9),(w*.40,base-4),(w*.48,base)]
    mask=periodic_shape(cx,pts)
    local_mask[:]|=mask>0
    dx=((x-cx+W/2)%W)-W/2
    curved=np.exp(-((dx+w*.10)/(w*.26))**2)
    grooves=3*np.sin(dx*.95+np.sin(y*.22))+noise(1.0,2.1)
    rings=9*np.sin((y-top)*.37)+5*np.sin((y-top)*.16+1.6)
    c=np.stack([12+curved*113+grooves+rings,5+curved*58+grooves+rings*.45,6+curved*32+grooves*.5],2)
    paint(mask,c)
    grass=[(-w*.57,top+1),(-w*.55,top-2),(-w*.40,top-3),(-w*.24,top-2),
           (-w*.04,top-4),(w*.11,top-3),(w*.31,top-4),(w*.49,top-2),(w*.57,top),
           (w*.47,top+2),(w*.26,top+3),(-w*.27,top+2)]
    mask=periodic_shape(cx,grass)
    local_mask[:]|=mask>0
    c=np.stack([9+curved*15,38+curved*62+noise(1,3),19+curved*18],2)
    paint(mask,c)
# Broad, flat green-topped warm trunks are distinctive in C 605/730.
for cx,h,w in [(15,34,14),(51,25,10),(112,32,15),(160,29,12),(228,36,16),(302,32,14),(352,26,11),(430,35,16),(482,27,11)]:
    stump(cx,h,w)
# Mist near the distant ground line, smoothly fading into the cobalt blue.
fog=np.clip((y-48)/15,0,1)**1.35
mist=np.exp(-((y-54)/4.2)**2)*.34
fc=np.stack([3+0*x,88+mist*55,196+mist*18],2)
sky=sky*(1-fog[:,:,None])+fc*fog[:,:,None]
sky=sky*(1-mist[:,:,None])+(np.array([7,117,185]))*mist[:,:,None]
# Join the native RGB(8,66,182) clear background without a hard band.
blend=np.clip((y-57)/6,0,1)
sky=sky*(1-blend[:,:,None])+np.array([8,66,182])*blend[:,:,None]
im=Image.fromarray(np.uint8(np.clip(sky,0,255)),'RGB')
# Retain exact prior native 16-bit words outside the edited silhouette
# support. Reuse its distinct RGB555 values and allocate the remaining
# palette entries only to independently authored local rocks.
base=Path(sys.argv[1]).read_text()
def words(name):
 t=base.split(name+'[')[1].split('};')[0]
 return [int(v,16) for v in re.findall(r'0x[0-9a-f]{4}',t)]
def unpack(name):
 x=words(name);out=[];i=0
 while i<len(x):
  n=x[i];i+=1
  if n&0x8000:out.extend([x[i]]*(n&32767));i+=1
  else:out.extend(x[i:i+n]);i+=n
 assert len(out)==8192
 return np.asarray(out,dtype=np.uint16).reshape(64,128)
oldp=np.concatenate((unpack('day_horizon_page0_rle'),unpack('day_horizon_page1_rle')),axis=1)
oldidx=np.empty((64,512),dtype=np.uint8);oldidx[:,0::2]=oldp&255;oldidx[:,1::2]=oldp>>8
oldpal=np.asarray(words('day_horizon_clut'),dtype=np.uint16);old=oldpal[oldidx]
pal=list(dict.fromkeys(map(int,oldpal)));n0=len(pal)
raw=np.asarray(im,dtype=np.uint16)
want=((raw[:,:,0]>>3)|((raw[:,:,1]>>3)<<5)|((raw[:,:,2]>>3)<<10))
want[want==0]=0x0400
# Quantize local source-guided RGB values into remaining distinct colors.
part=Image.fromarray(np.uint8(raw[local_mask][None,:,:]),'RGB').quantize(colors=256-n0,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
cl=np.asarray(part.getpalette(),dtype=np.uint16).reshape(-1,3)
for c in cl[:256-n0]:
 v0=int((c[0]>>3)|((c[1]>>3)<<5)|((c[2]>>3)<<10)) or 0x0400
 if v0 not in pal:pal.append(v0)
assert len(pal)<=256
def rgb(v):return (v&31,(v>>5)&31,(v>>10)&31)
lookup={c:i for i,c in enumerate(pal)}
idx=np.empty_like(oldidx)
for c in set(map(int,old.ravel())):idx[old==c]=lookup[c]
pa=np.asarray([rgb(c) for c in pal],dtype=np.int16)
for c in set(map(int,want[local_mask])):
 k=int(np.argmin(np.sum((pa-np.asarray(rgb(c)))**2,axis=1)))
 idx[local_mask&(want==c)]=k
v=np.asarray(pal+[pal[-1]]*(256-len(pal)),dtype=np.uint16)
assert np.all(v[idx][~local_mask]==old[~local_mask])
print('Rocks changed words',np.sum(v[idx]!=old),'exact nonlocal',np.sum(~local_mask),'unique palette',len(pal))
# Retain the exact previous native packet segmentation and packet
# counts to avoid changing stage-load timing. Literal packets can
# use any new indices. For repeated words choose one palette index
# for each byte: an unchanged pixel constrains its color, otherwise
# minimize aggregate RGB555 distance over that repeated run.
def structured(name,page):
 cols=slice(page*256,(page+1)*256)
 wanted=want[:,cols].reshape(-1,2)
 before=old[:,cols].reshape(-1,2)
 mask=local_mask[:,cols].reshape(-1,2)
 indices=idx[:,cols].reshape(-1,2).copy()
 packets=words(name);out=[];i=pos=0
 while i<len(packets):
  n=packets[i];i+=1;out.append(n)
  if n&0x8000:
   count=n&32767;i+=1
   pair=[]
   for byte in range(2):
    if not mask[pos:pos+count,byte].all():
     c=int(before[pos,byte]);assert np.all(before[pos:pos+count,byte]==c)
     k=lookup[c]
    else:
     pix=np.asarray([rgb(int(c)) for c in wanted[pos:pos+count,byte]])
     mean=pix.mean(axis=0);k=int(np.argmin(np.sum((pa-mean)**2,axis=1)))
    pair.append(k)
   indices[pos:pos+count,:]=pair
   out.append(pair[0]|(pair[1]<<8));pos+=count
  else:
   out.extend(int(a)|(int(b)<<8) for a,b in indices[pos:pos+n]);i+=n;pos+=n
 assert pos==8192 and len(out)==len(packets)
 idx[:,cols]=indices.reshape(H,256)
 return np.asarray(out,dtype=np.uint16)
r0=structured('day_horizon_page0_rle',0);r1=structured('day_horizon_page1_rle',1)
assert np.all(v[idx][~local_mask]==old[~local_mask])
print('Structured rocks changed words',np.sum(v[idx]!=old),'exact nonlocal',np.sum(~local_mask),'packet lengths',len(r0),len(r1))
def emit(f,name,val):
    flat=val.ravel()
    f.write(f'static const uint16_t {name}[{flat.size}] __attribute__((aligned(4)))={{\n')
    for i in range(0,len(flat),16):f.write(','.join(f'0x{x:04x}' for x in flat[i:i+16])+',\n')
    f.write('};\n')
with open('src/day_horizon_texture.h','w') as f:
    f.write('/* Independent C 6/1/5 panorama; native 8-bit indexed texture and RGB555 CLUT. Original RLE packet structure retained. */\n')
    emit(f,'day_horizon_page0_rle',r0)
    emit(f,'day_horizon_page1_rle',r1)
    emit(f,'day_horizon_clut',v)
Path('build').mkdir(exist_ok=True)
rgb555=np.stack([(v&31)*255//31,((v>>5)&31)*255//31,((v>>10)&31)*255//31],axis=1).astype(np.uint8)
Image.fromarray(rgb555[idx],'RGB').save('build/day-horizon-panorama.png')

Image.fromarray(np.uint8(local_mask)*255,'L').save('build/day-horizon-local-mask.png')
