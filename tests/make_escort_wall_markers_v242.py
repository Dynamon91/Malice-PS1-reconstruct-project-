from pathlib import Path
import sys,re
b,c,bright,dark=map(Path,sys.argv[1:]);name='src/escort_stone_texture.h'
sys.path.insert(0,str(c/'tools'));from pack_texture import write_packed
def decode(r):
 p=[int(v,16)for v in re.findall(r'0x[0-9a-fA-F]{4}',(r/name).read_text())];o=[];i=0
 while i<len(p):
  n=p[i];i+=1
  if n&0x8000:o += [p[i]]*(n&0x7fff);i+=1
  else:o+=p[i:i+n];i+=n
 assert len(o)==4096;return o
old,new=decode(b),decode(c);ix=[i for i in range(len(old))if old[i]!=new[i]];assert ix and all(i%64>=32 for i in ix)
print('changed wall words',len(ix),'floor 2048 exact')
for root,val in [(bright,0x7c1f),(dark,0x0421)]:
 d=new[:]
 for i in ix:d[i]=val
 with (root/name).open('w')as f:
  f.write('/* diagnostic marker only */\n');write_packed(f,'escort_stone_rle',d)
