"""Re-create native visual-test reference atlases from checked-in RLE words."""
from pathlib import Path
import re
from PIL import Image
root=Path(__file__).resolve().parents[1]
def restore(header,name,w,h,target):
 s=(root/'src'/header).read_text()
 body=re.search(r'uint16_t\s+'+name+r'\[\d+\].*?\{(.*?)\};',s,re.S).group(1)
 words=[int(v,16) for v in re.findall(r'0x[0-9a-f]{4}',body)]
 out=[];i=0
 while i<len(words):
  code=words[i];i+=1;n=code&0x7fff
  assert n and len(out)+n<=w*h
  if code&0x8000:out.extend([words[i]]*n);i+=1
  else:out.extend(words[i:i+n]);i+=n
 assert len(out)==w*h and i==len(words)
 def expand(v):return (v<<3)|(v>>2)
 im=Image.new('RGB',(w,h));im.putdata([(expand(v&31),expand((v>>5)&31),expand((v>>10)&31)) for v in out])
 im.save(root/'build'/target)
 print(f'{target}: {len(out)} native RGB555 pixels')
restore('day_health_texture.h','day_health_tex_rle',64,192,'day-health.png')
restore('escort_textures.h','escort_dialog_rle',256,48,'escort-caption.png')
