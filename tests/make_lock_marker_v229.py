from pathlib import Path
import re,sys
def get(path,name):
 s=path.read_text();i=s.index(name);j=s.index('};',i);a=s.index('{',i)+1;w=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',s[a:j])];return s,a,j,w
def put(path,name,idx):
 s,a,j,w=get(path,name)
 for i in idx:w[i]=0x7c1f
 path.write_text(s[:a]+'\n'+'\n'.join(','.join('0x%04x'%v for v in w[k:k+16])+',' for k in range(0,len(w),16))+'\n'+s[j:])
b,r,mo,mn=map(Path,sys.argv[1:]);tex='src/day_alice_textures.h';half='src/day_alice_half_lid_texture.h'
for file,name,offset in [(tex,'day_alice_face',0),(tex,'day_alice_blink',0),(half,'day_alice_half_lid',23)]:
 a=get(b/file,name)[3];d=get(r/file,name)[3];idx={i for i,(x,y) in enumerate(zip(a,d)) if x!=y}
 print(name,len(idx),'rows',min(idx)//64+offset,max(idx)//64+offset)
 assert all(min(i%64,63-i%64)<=12 and 16<=i//64+offset<=48 for i in idx)
 for p in (mo,mn):
  mark=idx.copy()
  if file==tex and name=='day_alice_face':mark.add(25*64+1)
  put(p/file,name,mark)
# Old detached side triangles only: point UVs to the solid marker texel in the
# already-loaded face page. Same geometry, sort depth, textured packet type.
p=mo/'src/day_alice_model.h';s=p.read_text()
needle='static void day_a_head_pose(int bob,int lean){'
helper='''static __attribute__((noinline)) void day_a_side_marker_tri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2,int shade){
 uint16_t saved=tpage;int os=texture_shade,ot=texture_tint;
 tpage=day_alice_facepage;texture_shade=shade;
 texture_tint=day_hurt_timer&&(day_hurt_timer&4)?0xff5555:0;
 ttri(alice_local(a.x,a.y,a.z),alice_local(b.x,b.y,b.z),alice_local(c.x,c.y,c.z),1,217,1,217,1,217);
 tpage=saved;texture_shade=os;texture_tint=ot;
}
'''
assert needle in s;s=s.replace(needle,helper+needle,1)
a=s.index(' // Narrow swept locks sit behind the projected eye surface.');z=s.index(' alice_blink=savedblink;',a)
s=s[:a]+s[a:z].replace('day_a_hair_tri(','day_a_side_marker_tri(')+s[z:]
p.write_text(s)
