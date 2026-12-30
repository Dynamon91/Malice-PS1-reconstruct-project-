import subprocess,numpy as np
from PIL import Image
from pathlib import Path
import csv
root=Path('reference')
def get(p,rate=5,w=64,h=48):
    b=subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-an','-vf',f'fps={rate},scale={w}:{h}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'])
    return np.frombuffer(b,np.uint8).reshape(-1,h,w,3)
a=get(root/'video01/source.mp4',rate=5,w=80,h=60)
out=[]
for k in (11,12,13):
    p=root/f'video{k}/source.mov'; t=get(p,rate=5,w=64,h=48)
    wins={}
    for crop in [0,1,2,3,4,5,6,7]:
        x=a[:,:,crop:80-crop] if crop else a
        x=np.stack([np.asarray(Image.fromarray(f).resize((64,48),Image.Resampling.BOX)) for f in x]).astype(np.int16)
        # use interior, omit lower watermark and HUD; compare 32x24 coarse pixels
        xx=x[:,4:41,5:59,:][:,::2,::2]
        for j,y in enumerate(t):
            yy=y[4:41:2,5:59:2].astype(np.int16)
            d=np.mean(np.abs(xx-yy),axis=(1,2,3))
            ind=int(np.argmin(d)); score=float(d[ind])
            if j not in wins or score<wins[j][0]:wins[j]=(score,ind/5,crop)
    for j,(d,at,c) in wins.items():out.append((k,j/5,at,d,c))
    print(k,'matches each second (clip time, source A time, error, crop):')
    print([(j/5, round(wins[j][1],1),round(wins[j][0],1),wins[j][2]) for j in range(0,len(t),5)])
with open('docs/tumblr-frame-comparison.csv','w') as f:
    w=csv.writer(f);w.writerow(['uploaded_video','clip_time_approx_s','nearest_A_time_approx_s','mean_absolute_rgb_error','crop_pixels_each_side_80wide']);w.writerows(out)
