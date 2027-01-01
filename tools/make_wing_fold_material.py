"""Re-author the existing red-gold wing tile, preserving all other RGB555 words.
The PS1 video C180/185/195 motivates a crimson inner fold, dark distal
blade and irregular warm elongated highlights. No source pixels are read.
"""
from pathlib import Path
import math,re
if not __debug__:
 raise SystemExit("Verification requires Python assertions; remove -O and PYTHONOPTIMIZE.")
p=Path('src/wing_textures.h');s=p.read_text()
def extract(name):
 m=re.search(r'static const uint(8|16)_t '+name+r'\[(\d+)\] __attribute__\(\(aligned\(4\)\)\)=\{(.*?)\};',s,re.S)
 assert m,name
 v=[int(x,16) for x in re.findall(r'0x[0-9a-f]{2,4}',m.group(3))]
 assert len(v)==int(m.group(2))
 return m,v
pm,pal=extract('wing_atlas_lower_palette');im,idx=extract('wing_atlas_lower_indices')
words=[pal[x] for x in idx];assert len(words)==8192
old=words[:]
for y in range(64):
 for x in range(64):
  u=x/63;v=y/63
  # The bright red inside edge falls off toward the swept tip.
  inner=math.exp(-((v-.82+.10*math.sin(math.pi*u))/.20)**2)*math.exp(-((u-.28)/.46)**2)
  ridge=math.exp(-((v-.52-.12*math.sin(math.pi*u))/.30)**2)
  warp=v+.09*math.sin(u*math.pi)+.045*math.sin(u*6.2+v*2)
  grain=.5+.5*math.sin(warp*42+math.sin(u*10)*1.5)
  gold=math.exp(-((u-.43)/.35)**2)*ridge*(.32+.68*grain**2)
  fade=.58+.42*math.sin(math.pi*u)**.6
  noise=1+.09*math.sin(x*.81+y*.47)+.04*math.cos(x*1.63-y*.94)
  r=(25+38*fade+108*inner+150*gold)*noise
  g=(1+6*inner+160*gold)*noise
  b=(1+3*inner+23*gold)*noise
  # RGB555 quantization is deterministic and every tile word opaque.
  r,g,b=[max(0,min(255,int(c))) for c in (r,g,b)]
  g=(g//16)*16;b=(b//16)*16
  words[y*128+x]=(r>>3)|((g>>3)<<5)|((b>>3)<<10) or 0x8000
assert all(words[y*128+64:(y+1)*128]==old[y*128+64:(y+1)*128] for y in range(64))
pal=sorted(set(words));assert len(pal)<=256,len(pal)
lookup={c:i for i,c in enumerate(pal)}
idx=[lookup[w] for w in words]
def arr(m,vals,bits):
 n=16 if bits==16 else 24
 header=m.group(0)[:m.group(0).index('{')+1]
 header=re.sub(r'\[\d+\]',f'[{len(vals)}]',header)
 return header+'\n'+''.join(','.join(f'0x{v:0{bits//4}x}' for v in vals[i:i+n])+',\n' for i in range(0,len(vals),n))+'};'
s=s[:im.start()]+arr(im,idx,8)+s[im.end():]
s=s[:pm.start()]+arr(pm,pal,16)+s[pm.end():]
# Keep the already-tested red-cast airborne material in a separate
# 64x64 slot. The prior native words are kept exactly, not re-painted.
air=[old[y*128+x] for y in range(64) for x in range(64)]
ap=sorted(set(air));ai={v:i for i,v in enumerate(ap)}
def named(name,vals,bits):
 n=16 if bits==16 else 24
 return f'\nstatic const uint{bits}_t {name}[{len(vals)}] __attribute__((aligned(4)))={{\n'+''.join(','.join(f'0x{x:0{bits//4}x}' for x in vals[j:j+n])+',\n' for j in range(0,len(vals),n))+'};\n'
assert len(ap)<=256
s+=named('wing_fold_air_tex_palette',ap,16)+named('wing_fold_air_tex_indices',[ai[x] for x in air],8)
p.write_text(s)
print('red-gold tile 4096 words, unchanged 4096 other lower words, palette',len(pal))
