/* C ~715–720.5 s: local meadow opponent and health-gauge study.
 * Appearance from visible frames, local placement and attack timing estimated.
 * No inferred original name, hitpoints, exact AI or damage timing.
 */
#include "day_health_texture.h"
enum {DAY_FOE_X=1260,DAY_FOE_Z=4290,DAY_FOE_MAXHP=2};
static unsigned day_hp,day_damage,day_invuln,day_foe_hp,day_foe_hits,day_foe_state,day_foe_phase;
static int foe_cs,foe_sn,day_foe_heading;
static uint16_t day_health_page;
static void day_combat_load(void){
 RECT r={960,0,64,192};DrawSync(0);dialog_upload(&r,(PackedTexture)PACKED_TEXTURE(day_health_tex_rle));
 day_health_page=getTPage(2,0,960,0);
}
static void day_combat_reset(void){
 day_hp=5;day_damage=day_invuln=day_hurt_timer=day_foe_hits=day_foe_state=day_foe_phase=0;
 day_foe_hp=DAY_FOE_MAXHP;day_foe_heading=2048;
}
static int day_foe_distance2(void){
 int dx=player.x-DAY_FOE_X,dz=player.z-DAY_FOE_Z;
 return dx*dx+dz*dz;
}
static int day_foe_face(void){
 int dx=player.x-DAY_FOE_X,dz=player.z-DAY_FOE_Z;
 if(abs_i(dx)*2<abs_i(dz))return dz>=0?0:2048;
 if(abs_i(dz)*2<abs_i(dx))return dx>=0?1024:3072;
 return dz>=0?(dx>=0?512:3584):(dx>=0?1536:2560);
}
static void day_combat_attack(int quake){
 if(!day_foe_hp||day_foe_state==2||abs_i(player.y)>115)return;
 int dx=DAY_FOE_X-player.x,dz=DAY_FOE_Z-player.z;
 int along=mul(dx,isin(alice_heading))+mul(dz,icos(alice_heading));
 int across=mul(dx,icos(alice_heading))-mul(dz,isin(alice_heading));
 if(!(quake?dx*dx+dz*dz<265*265:along>0&&along<200&&abs_i(across)<88))return;
 day_foe_hits++;day_foe_hp--;day_foe_phase=0;day_foe_state=day_foe_hp?2:3;
}
static void day_combat_step(void){
 if(day_hurt_timer)day_hurt_timer--;if(day_invuln)day_invuln--;
 if(day_foe_state==3){if(day_foe_phase<45)day_foe_phase++;return;}
 if(day_foe_state==2){if(++day_foe_phase>=18){day_foe_state=0;day_foe_phase=0;}return;}
 int d2=day_foe_distance2();
 if(day_foe_state==0){
  if(day_hp&&abs_i(player.y)<65&&d2<220*220){
   day_foe_state=1;day_foe_phase=0;day_foe_heading=day_foe_face();
  }
  return;
 }
 if(++day_foe_phase==22){
  // Visible health decreases in C; local timing and radius are estimated.
  if(day_hp&&!day_invuln&&abs_i(player.y)<75&&d2<175*175){
   day_hp--;day_damage++;day_hurt_timer=18;day_invuln=42;
  }
 }
 if(day_foe_phase>=64){day_foe_state=0;day_foe_phase=0;}
}
static Pos foe_local(Pos p){
 return (Pos){DAY_FOE_X+mul(p.x,foe_cs)+mul(p.z,foe_sn),p.y,DAY_FOE_Z-mul(p.x,foe_sn)+mul(p.z,foe_cs)};
}
static void foe_tri(Pos a,Pos b,Pos c,unsigned rgb){tri(foe_local(a),foe_local(b),foe_local(c),rgb);}
static void foe_quad(Pos a,Pos b,Pos c,Pos d,unsigned rgb){foe_tri(a,b,c,rgb);foe_tri(b,d,c,rgb);}
static void foe_ell(Pos p,int rx,int ry,int rz,unsigned rgb){
 Pos a[6],b[6],t={p.x,p.y-ry,p.z},s={p.x,p.y+ry,p.z};
 for(int k=0;k<6;k++){int g=k*4096/6;
  a[k]=(Pos){p.x+mul(rx,icos(g)),p.y-ry/3,p.z+mul(rz,isin(g))};
  b[k]=(Pos){p.x+mul(rx*3/4,icos(g)),p.y+ry/2,p.z+mul(rz*3/4,isin(g))};
 }
 for(int k=0;k<6;k++){int n=(k+1)%6;int shade=205+mul(44,icos(k*682-1024));
  foe_tri(t,a[k],a[n],tint(rgb,shade+7));foe_quad(a[k],a[n],b[k],b[n],tint(rgb,shade));foe_tri(s,b[n],b[k],tint(rgb,shade-20));}
}
static void foe_rod(Pos a,Pos b,int ra,int rb,unsigned col){
 Pos p[6],q[6];int dx=b.x-a.x,dy=b.y-a.y,dz=b.z-a.z;
 int m=abs_i(dx)+abs_i(dy);if(!m)m=1;
 // Weapon predominantly extends sideways/up; perpendicular local ring.
 for(int i=0;i<6;i++){int g=i*683,r=mul(ra,icos(g)),s=mul(rb,icos(g));
  p[i]=(Pos){a.x-r*dy/m,a.y+r*dx/m,a.z+mul(ra,isin(g))};
  q[i]=(Pos){b.x-s*dy/m,b.y+s*dx/m,b.z+mul(rb,isin(g))};
 }(void)dz;
 for(int i=0;i<6;i++){int n=(i+1)%6;
  foe_quad(p[i],p[n],q[i],q[n],tint(col,195+mul(40,icos(i*683))));foe_tri(a,p[n],p[i],col);foe_tri(b,q[i],q[n],col);}
}
/* Source C716.8/717.2: flared pale mallet, warmer reverse and dark cross.
 * Exact original vertices/UV unknown. This closed faceted replacement
 * retains the existing animation pivots and gameplay collision logic. */
static int foe_mallet_length(int x,int y,int z){
 unsigned n=x*x+y*y+z*z,r=0,bit=1u<<30;
 while(bit>n)bit>>=2;
 while(bit){if(n>=r+bit){n-=r+bit;r=(r>>1)+bit;}else r>>=1;bit>>=2;}
 return r?(int)r:1;
}
static Pos foe_mallet_point(Pos p,Pos t,Pos u,Pos v,int a,int b,int c){
 return (Pos){p.x+((a*t.x+b*u.x+c*v.x)>>10),p.y+((a*t.y+b*u.y+c*v.y)>>10),p.z+((a*t.z+b*u.z+c*v.z)>>10)};
}
static void foe_club(Pos grip,Pos top){
 int dx=top.x-grip.x,dy=top.y-grip.y,dz=top.z-grip.z;
 int len=foe_mallet_length(dx,dy,dz),planar=foe_mallet_length(dx,dy,0);
 Pos t={dx*1024/len,dy*1024/len,dz*1024/len};
 Pos u={-dy*1024/planar,dx*1024/planar,0};
 if(!dx&&!dy)u=(Pos){1024,0,0};
 Pos v={(t.y*u.z-t.z*u.y)>>10,(t.z*u.x-t.x*u.z)>>10,(t.x*u.y-t.y*u.x)>>10};
 Pos stem=foe_mallet_point(top,t,u,v,-20,0,0);
 foe_rod(grip,stem,9,13,0x985424);
 static const int ax[3]={-25,-8,28},wid[3]={15,21,34},dep[3]={14,20,29};
 static const int sx[4]={-1,1,1,-1},sy[4]={-1,-1,1,1};
 Pos ring[3][4];
 for(int j=0;j<3;j++)for(int k=0;k<4;k++)
  ring[j][k]=foe_mallet_point(top,t,u,v,ax[j],sx[k]*wid[j],sy[k]*dep[j]);
 int saved=cull_back;cull_back=1;
 static const unsigned flanks[4]={0xb99562,0xe9bc70,0xbdd3bd,0xebe2ad};
 for(int j=0;j<2;j++)for(int k=0;k<4;k++){
  int n=(k+1)&3;unsigned col=tint(flanks[k],j?255:224);
  foe_tri(ring[j][k],ring[j+1][n],ring[j][n],col);
  foe_tri(ring[j][k],ring[j+1][k],ring[j+1][n],col);
 }
 foe_tri(ring[0][0],ring[0][1],ring[0][2],0x8e613b);
 foe_tri(ring[0][0],ring[0][2],ring[0][3],0x8e613b);
 // Interior cross tiles, all coplanar with cap; perimeter is unsplit.
 const int gx[4]={-23,-6,6,23},gy[4]={-19,-5,5,19};
 Pos q[4][4];
 for(int y=0;y<4;y++)for(int x=0;x<4;x++)q[y][x]=foe_mallet_point(top,t,u,v,28,gx[x],gy[y]);
 for(int y=0;y<3;y++)for(int x=0;x<3;x++){
  unsigned rgb=(x==1||y==1)?0x282420:0xe9e9b5;
  foe_tri(q[y][x],q[y+1][x],q[y][x+1],rgb);
  foe_tri(q[y][x+1],q[y+1][x],q[y+1][x+1],rgb);
 }
 Pos inner[4][4]={{q[0][0],q[0][1],q[0][2],q[0][3]},
                  {q[0][3],q[1][3],q[2][3],q[3][3]},
                  {q[3][3],q[3][2],q[3][1],q[3][0]},
                  {q[3][0],q[2][0],q[1][0],q[0][0]}};
 for(int k=0;k<4;k++){
  int n=(k+1)&3;
  foe_tri(ring[2][k],inner[k][3],ring[2][n],0xe9e9b5);
  for(int m=0;m<3;m++)foe_tri(ring[2][k],inner[k][m],inner[k][m+1],0xe9e9b5);
 }
 cull_back=saved;
}
static void day_foe_draw(void){
 if(abs_i(player.x-DAY_FOE_X)>1100||abs_i(player.z-DAY_FOE_Z)>1400||!coarse_visible(DAY_FOE_X,DAY_FOE_Z,160))return;
 foe_cs=icos(day_foe_heading);foe_sn=isin(day_foe_heading);int old=cull_back;cull_back=0;
 if(day_foe_state==3){
  if(day_foe_phase<45){
   int t=day_foe_phase,h=mul(75,isin(clamp(t,0,44)*2048/44));
   foe_ell((Pos){-30-t,-26-h,10},29,23,27,0xd18a33);
   foe_ell((Pos){35+t,-18-h/2,20},21,15,22,0xae3020);
   foe_ell((Pos){8,-10-h/3,-30-t},16,12,16,0x2d3f8e);
   foe_club((Pos){-35-t,-10,25},(Pos){-91-t,-24-h/2,0});
  }
  cull_back=old;return;
 }
 int bob=day_foe_state==2?mul(22,isin(day_foe_phase*2048/18)):mul(3,isin(g_trace.frames*96));
 unsigned coat=day_foe_state==2?0xef7623:0xe69632;
 foe_ell((Pos){0,-70-bob,0},30,48,25,coat);
 foe_ell((Pos){0,-68-bob,14},24,34,17,0xeed99a);
 // Dark round eyes and short pale snout, small flattened head cap.
 for(int s=-1;s<=1;s+=2){foe_ell((Pos){s*15,-98-bob,20},8,9,9,0x252928);foe_ell((Pos){s*15,-14,13},16,11,22,0x354da0);}
 foe_ell((Pos){0,-79-bob,27},14,11,10,0xead7aa);
 foe_ell((Pos){0,-119-bob,0},21,7,18,0xf5df92);foe_ell((Pos){0,-114-bob,0},22,4,19,0x5b68b4);
 // Red circular side loop with a real hole.
 for(int k=0;k<8;k++){int a=k*512,b=((k+1)&7)*512;
  foe_quad((Pos){-31,-62-bob+mul(18,icos(a)),mul(18,isin(a))},(Pos){-31,-62-bob+mul(18,icos(b)),mul(18,isin(b))},
    (Pos){-31,-62-bob+mul(10,icos(a)),mul(10,isin(a))},(Pos){-31,-62-bob+mul(10,icos(b)),mul(10,isin(b))},0xd13b22);}
 Pos shoulder={22,-80-bob,0},grip={35,-71-bob,8},top={67,-170-bob,-9};
 if(day_foe_state==1){
  int phase=day_foe_phase;
  int f=phase<22?isin(phase*1024/22):phase<42?isin((42-phase)*1024/20):0;
  top=(Pos){67-mul(20,f),-170-bob+mul(116,f),-9+mul(109,f)};
 }
 foe_rod(shoulder,grip,10,8,coat);foe_ell(grip,11,10,11,0xf3cb72);foe_club(grip,top);
 cull_back=old;
}
static void day_health_hud(void){
 if(next+sizeof(POLY_FT4)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_FT4*p=(POLY_FT4*)next;setPolyFT4(p);setRGB0(p,128,128,128);
 int v=clamp(day_hp,0,5)*32;setXY4(p,18,11,82,11,18,43,82,43);
 setUV4(p,0,v,63,v,0,v+31,63,v+31);p->tpage=day_health_page;p->clut=0;addPrim(db[active].ot,p);next+=sizeof(*p);
}
