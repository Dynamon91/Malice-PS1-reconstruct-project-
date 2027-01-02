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
 debug_font_dirty=1;RECT r={960,0,64,192};DrawSync(0);dialog_upload(&r,(PackedTexture)PACKED_TEXTURE(day_health_tex_rle));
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
 static const unsigned flanks[4]={0x9d550e,0xd58420,0xbdd3bd,0xebe2ad};
 for(int j=0;j<2;j++)for(int k=0;k<4;k++){
  int n=(k+1)&3;unsigned col=tint(flanks[k],j?255:224);
  foe_tri(ring[j][k],ring[j+1][n],ring[j][n],col);
  foe_tri(ring[j][k],ring[j+1][k],ring[j+1][n],col);
 }
 foe_tri(ring[0][0],ring[0][1],ring[0][2],0x8c4a16);
 foe_tri(ring[0][0],ring[0][2],ring[0][3],0x8c4a16);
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
/* C716.55 and 717.45 show a tall, tapered mask-like shell, two deep
 * vertical dark sockets, a tiny triangular nose, a narrow pale lower
 * neck, orange/cool facets and a flat pale cap with a blue rim.
 * The original topology and hidden surfaces remain unknown. The face
 * regions share the actual shell surface rather than floating eyeballs. */
static void foe_mask(int bob,unsigned hurt){
 static const short yy[6]={-116,-106,-66,-55,-37,-27};
 static const short rx[6]={13,29,25,20,16,13};
 static const short fr[6]={13,27,24,21,18,14};
 static const short bk[6]={12,24,22,18,14,10};
 /* C718–719: warm ochre rear facets visible when the opponent
 * turns; retain C716–717 pale sockets/front and blue rim. The cause
 * of the visible color change (material/light) is not established. */
 static const unsigned cols[8]={0xf2e5ad,0xd4dcb3,0xacc4a5,0xb76a13,0x9e500d,0xa8580d,0xcf8b2b,0xe5e2a8};
 Pos r[6][8];
 for(int j=0;j<6;j++){
  int x=rx[j],f=fr[j],b=bk[j],h=yy[j]-bob;
  r[j][0]=(Pos){-x*2/3,h,f};r[j][1]=(Pos){x*2/3,h,f};
  r[j][2]=(Pos){x,h,f/3};r[j][3]=(Pos){x,h,-b/3};
  r[j][4]=(Pos){x*2/3,h,-b};r[j][5]=(Pos){-x*2/3,h,-b};
  r[j][6]=(Pos){-x,h,-b/3};r[j][7]=(Pos){-x,h,f/3};
 }
 // Back and sides are closed; front row 1 is partitioned below.
 for(int j=0;j<5;j++)for(int k=0;k<8;k++){
  if(k==0&&j==1)continue;
  int n=(k+1)&7;
  unsigned col=cols[k];
  if(j==0)col=tint(col,242);
  if(j>=3)col=tint(col,220);
  if(hurt)col=tint(col,220);
  foe_quad(r[j][k],r[j][n],r[j+1][k],r[j+1][n],col);
 }
 for(int k=1;k<7;k++){
  foe_tri(r[0][0],r[0][k],r[0][k+1],0xe9dca0);
  foe_tri(r[5][0],r[5][k+1],r[5][k],0xd4d8b3);
 }
 // Fractions of the front face width, with taper at both socket ends.
 // Face partitions exactly follow the matching front-plane edges.
 static const short y[6]={-106,-100,-87,-76,-70,-66};
 static const short in[6]={11,5,4,5,7,10};
 static const short out[6]={11,17,17,15,12,10};
 static const short nose[6]={0,0,0,0,4,0};
 Pos p[6][8];
 for(int j=0;j<6;j++){
  int num=y[j]+106, w=(19*(40-num)+16*num)/40;
  int z=(27*(40-num)+24*num)/40;
  int ox=out[j]>w? w:out[j],ix=in[j],nx=nose[j];
  int x[8]={-w,-ox,-ix,-nx,nx,ix,ox,w};
  for(int k=0;k<8;k++)p[j][k]=(Pos){x[k],y[j]-bob,z};
 }
 for(int j=0;j<5;j++)for(int k=0;k<7;k++){
  unsigned c=k==1||k==5?0x081311:k==3&&j>=3?0x344c39:k<3?0xe4e7b6:0xb6d0bb;
  if(hurt&&k!=1&&k!=5)c=tint(c,220);
  foe_quad(p[j][k],p[j][k+1],p[j+1][k],p[j+1][k+1],c);
 }
 // Narrow neck and angular cap, separated by a blue band.
 static const short cy[4]={-116,-124,-128,-135};
 static const short cw[4]={10,16,19,22};
 static const short cd[4]={9,13,15,16};
 Pos c[4][4];
 for(int j=0;j<4;j++)for(int k=0;k<4;k++){
  int x=(k==0||k==3)?-cw[j]:cw[j],z=(k<2)?cd[j]:-cd[j];
  c[j][k]=(Pos){x,cy[j]-bob+(x/8),z};
 }
 for(int j=0;j<3;j++)for(int k=0;k<4;k++){
  int n=(k+1)&3;
  unsigned col=j==1?0x3346a0:j==0?0xcfb576:k<2?0xf9eac0:0xc2a06c;
  foe_quad(c[j][k],c[j][n],c[j+1][k],c[j+1][n],col);
 }
 foe_tri(c[3][0],c[3][1],c[3][2],0xf5ebbd);
 foe_tri(c[3][0],c[3][2],c[3][3],0xf5ebbd);
 // Dark open loop visible against the light cap in the two source angles.
 // It is a small closed faceted ring; attachment topology is estimated.
 Pos loop[2][2][8];
 for(int f=0;f<2;f++)for(int ring=0;ring<2;ring++)for(int k=0;k<8;k++){
  int a=k*512;
  loop[f][ring][k]=(Pos){-24+mul(ring?5:10,icos(a)),-119-bob+mul(ring?9:15,isin(a)),-17+f*4};
 }
 for(int k=0;k<8;k++){
  int n=(k+1)&7;
  for(int f=0;f<2;f++)foe_quad(loop[f][0][k],loop[f][0][n],loop[f][1][k],loop[f][1][n],f?0x182720:0x101b18);
  for(int r=0;r<2;r++)foe_quad(loop[0][r][k],loop[0][r][n],loop[1][r][k],loop[1][r][n],0x29372b);
 }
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
 foe_mask(bob,day_foe_state==2);
 for(int sign=-1;sign<=1;sign+=2)foe_ell((Pos){sign*15,-14,13},16,11,22,0x354da0);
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
