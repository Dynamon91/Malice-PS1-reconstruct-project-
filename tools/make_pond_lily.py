"""Independently authored native lily-pad material from C435–444.
Broad curved radial veins, natural lobes and sparse dimples; no source pixels.
"""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
def make_lily():
    # 64x32 UV covers the same elliptical normalized disc as the renderer.
    ly,lx=np.mgrid[:32,:64];x=(lx-31.0)/29.0;y=(ly-16.0)/14.0
    rad=np.sqrt(x*x+y*y);a=np.arctan2(y,x)
    rng=np.random.default_rng(692)
    # Irregular softly illuminated sectors. The radial ridges widen at the rim.
    arc=a+.11*np.sin(3*a+rad*3)+.14*rad*np.sin(2*a+.4)
    veins=np.exp(-((np.sin(5.5*arc)**2)/(0.055+0.12*rad)))
    ridges=veins*(.82-.36*np.minimum(rad,1))*np.exp(-.6*rad)
    basin=(1-np.minimum(rad,1))**2
    lobes=np.cos(8*a+.8*rad)*np.sin(np.minimum(rad,1)*np.pi)**2
    noise=gaussian_filter(rng.normal(0,1,(32,64)),1.0)*5
    rim=np.exp(-((rad-.93)/.10)**2)
    green=67+53*ridges+42*basin-15*lobes+5*np.sin(a+1.1)*rad+7*rim+noise
    blue=8+18*ridges+20*basin+2*rim+noise*.2
    red=1+3*ridges+4*basin+noise*.15
    # Sparse dark water dimples and tiny raised highlights, independently placed.
    for cx,cy,r in [(-.45,-.22,.093),(.43,.34,.077),(.15,-.54,.069),(-.28,.56,.056)]:
        rr=np.sqrt((x-cx)**2+(y-cy)**2)/r
        shade=np.exp(-(rr/.78)**2)
        glint=np.exp(-(((x-cx+r*.23)/(r*.43))**2+((y-cy+r*.24)/(r*.48))**2))
        green+=-27*shade+36*glint;blue+=-3*shade+12*glint;red+=4*glint
    return Image.fromarray(np.uint8(np.clip(np.stack([red,green,blue],2),0,255)),'RGB')
