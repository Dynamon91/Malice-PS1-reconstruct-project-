/* C 6/1/5 normal Alice and shoulder-carried Bat visual study.
 * Independently authored local geometry; no original mesh or texture data.
 * Build-specific: older A/B forest study retains its original model.
 */
#include "day_alice_textures.h"
static uint16_t day_alice_facepage,day_alice_blinkpage,day_bat_woodpage,day_bat_metalpage;
static void day_alice_load(void){
 RECT f={832,448,64,64},b={896,448,64,64},w={640,448,64,64},m={704,448,64,64};
 DrawSync(0);LoadImage(&f,(const uint32_t*)day_alice_face);DrawSync(0);
 LoadImage(&b,(const uint32_t*)day_alice_blink);DrawSync(0);
 LoadImage(&w,(const uint32_t*)day_bat_wood);DrawSync(0);
 LoadImage(&m,(const uint32_t*)day_bat_metal);DrawSync(0);
 day_alice_facepage=getTPage(2,0,832,256);day_alice_blinkpage=getTPage(2,0,896,256);
 day_bat_woodpage=getTPage(2,0,640,256);day_bat_metalpage=getTPage(2,0,704,256);
}
static void day_a_face_tri(Pos a,Pos b,Pos c,int bob){
 uint16_t saved=tpage;int old=texture_tint;tpage=alice_blink?day_alice_blinkpage:day_alice_facepage;if(day_hurt_timer&&(day_hurt_timer&4))texture_tint=0xff5555;
 ttri(alice_local(a.x,a.y,a.z),alice_local(b.x,b.y,b.z),alice_local(c.x,c.y,c.z),
 clamp((a.x+30)*63/60,0,63),192+clamp((a.y+194+bob)*63/78,0,63),
 clamp((b.x+30)*63/60,0,63),192+clamp((b.y+194+bob)*63/78,0,63),
 clamp((c.x+30)*63/60,0,63),192+clamp((c.y+194+bob)*63/78,0,63));
 tpage=saved;texture_tint=old;
}
static void day_a_head(int bob){
 // Cheek line tapering toward a small chin; deeper red scalp rear.
 const int rx[4]={23,30,27,19},rz[4]={20,27,25,18},yy[4]={-187,-165,-143,-125};
 Pos ring[4][8],top={0,-197-bob,-3},chin={0,-116-bob,6};
 for(int j=0;j<4;j++)for(int i=0;i<8;i++){
  int ang=i*512;ring[j][i]=(Pos){mul(rx[j],icos(ang)),yy[j]-bob,mul(rz[j],isin(ang))+2};
 }
 for(int i=0;i<8;i++){
  int n=(i+1)&7,face=i<4;unsigned col=tint(0xd93510,201+mul(48,icos(i*512-1024)));
  if(face)day_a_face_tri(top,ring[0][i],ring[0][n],bob);else a_tri(top,ring[0][i],ring[0][n],col);
  for(int j=0;j<3;j++){
   if(face){day_a_face_tri(ring[j][i],ring[j][n],ring[j+1][i],bob);day_a_face_tri(ring[j][n],ring[j+1][n],ring[j+1][i],bob);}
   else a_quad(ring[j][i],ring[j][n],ring[j+1][i],ring[j+1][n],col);
  }
  if(face)day_a_face_tri(chin,ring[3][n],ring[3][i],bob);else a_tri(chin,ring[3][n],ring[3][i],0xb63210);
 }
 // Blue band mostly visible across forehead; red bangs above and side locks.
 a_ell(0,-184-bob,1,29,4,26,0x174bc4);
 a_ell(0,-193-bob,-4,28,12,25,0xe04412);
 for(int side=-1;side<=1;side+=2)
  a_ell(side*28,-158-bob,8,6,18,9,0xc83a10);
}
static void day_a_tail(int side,int bob,int sway){
 // C 730, 1308, 1332: thick compact swept locks, not lateral ribbon shapes.
 // Narrow root, raised rounded crown and broader downward/backward lobe.
 // Six articulated rings, preserving the existing sway and head attachment.
 enum {R=6,N=6};
 Pos c[R]={
  {side*23,-186-bob,-5},
  {side*32,-200-bob+sway,-10},
  {side*39,-204-bob+sway,-20},
  {side*42,-187-bob+sway*2,-32-sway},
  {side*38,-166-bob+sway*2,-42-sway},
  {side*30,-150-bob+sway*3,-45-sway}};
 int w[R]={5,13,16,16,12,2},dep[R]={6,13,16,17,13,2};Pos r[R][N];
 a_ell(c[0].x,c[0].y,c[0].z,8,6,8,0xdfb12d);
 for(int j=0;j<R;j++){
  int a=j?j-1:j,b=j==R-1?j:j+1;
  tail_ring(r[j],c[j],c[b].x-c[a].x,c[b].y-c[a].y,w[j],dep[j]);
 }
 int old=cull_back;cull_back=0;
 const unsigned base[R-1]={0xd93e14,0xe62b0d,0xe0340e,0xd7310c,0xc5270a};
 for(int j=0;j<R-1;j++)for(int k=0;k<N;k++){
  int n=(k+1)%N;unsigned col=tint(base[j],203+mul(52,icos(k*683-1024)));
  a_quad(r[j][k],r[j][n],r[j+1][k],r[j+1][n],col);
 }
 for(int k=0;k<N;k++)a_tri(c[R-1],r[R-1][(k+1)%N],r[R-1][k],0xb82c0d);
 cull_back=old;
}
static Pos day_bat_point(Pos grip,int len,int x,int y,int ang,int drop){
 int cs=icos(ang),sn=isin(ang),cd=icos(drop),sd=isin(drop);
 int a=mul(len,cd)-mul(y,sd);
 return (Pos){grip.x+mul(a,sn)+mul(x,cs),grip.y+mul(len,sd)+mul(y,cd),grip.z-mul(a,cs)+mul(x,sn)};
}
static void day_bat_texquad(Pos a,Pos b,Pos c,Pos d,uint16_t page,int shade){
 uint16_t old=tpage;int os=texture_shade,ot=texture_tint;tpage=page;texture_shade=shade;texture_tint=0;
 ttri(alice_local(a.x,a.y,a.z),alice_local(b.x,b.y,b.z),alice_local(c.x,c.y,c.z),0,192,63,192,0,255);
 ttri(alice_local(b.x,b.y,b.z),alice_local(d.x,d.y,d.z),alice_local(c.x,c.y,c.z),63,192,63,255,0,255);
 tpage=old;texture_shade=os;texture_tint=ot;
}
static void day_bat_endtri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2,int shade){
 uint16_t old=tpage;int os=texture_shade,ot=texture_tint;
 tpage=day_bat_woodpage;texture_shade=shade;texture_tint=0;
 ttri(alice_local(a.x,a.y,a.z),alice_local(b.x,b.y,b.z),alice_local(c.x,c.y,c.z),u0,192+v0,u1,192+v1,u2,192+v2);
 tpage=old;texture_shade=os;texture_tint=ot;
}
static void day_a_bat(Pos grip,int angle,int drop){
 // Chamfered square head, stamped silver flanks and yellow-olive end.
 // Source C 728/1308/1332/1348. Dimensions and hidden sides are estimates.
 enum {N=8,R=5};
 const int dist[R]={-12,23,36,79,86},rad[R]={5,7,28,30,26};
 const int px[N]={-22,22,30,30,22,-22,-30,-30},py[N]={-30,-30,-22,22,30,30,22,-22};
 Pos r[R][N];
 for(int j=0;j<R;j++)for(int k=0;k<N;k++)
  r[j][k]=day_bat_point(grip,dist[j],px[k]*rad[j]/30,py[k]*rad[j]/30,angle,drop);
 int old=cull_back;cull_back=0;
 for(int j=0;j<R-1;j++)for(int k=0;k<N;k++){
  int n=(k+1)%N,shade=112+mul(18,isin(k*512));
  if(j==2 && !(k&1))
   day_bat_texquad(r[j][k],r[j][n],r[j+1][k],r[j+1][n],day_bat_metalpage,shade);
  else {
   unsigned col=j==0?0x96602d:j==1?0x8c6b40:j==3?0x73818b:0x9ca9ad;
   a_quad(r[j][k],r[j][n],r[j+1][k],r[j+1][n],tint(col,215+mul(38,isin(k*512))));
  }
 }
 Pos end=day_bat_point(grip,86,0,0,angle,drop);
 for(int k=0;k<N;k++){
  int n=(k+1)%N;
  day_bat_endtri(end,r[4][k],r[4][n],31,31,(px[k]+30)*63/60,(py[k]+30)*63/60,(px[n]+30)*63/60,(py[n]+30)*63/60,116);
 }
 Pos start=day_bat_point(grip,-12,0,0,angle,drop);
 for(int k=0;k<N;k++)a_tri(start,r[0][k],r[0][(k+1)%N],0x8f6030);
 cull_back=old;
}
// C 730/715 clothing silhouette: tailored overall bib over pale short
// upper shirt; original seam layout is unresolved, so keep details simple.
static void day_a_overalls(int bob){
 enum {N=8,R=5};
 const int y[R]={-116,-106,-91,-77,-54};
 const int rx[R]={16,20,16,15,22},rz[R]={11,14,13,13,16};
 Pos ring[R][N];
 for(int j=0;j<R;j++)for(int k=0;k<N;k++){
  int ang=k*512;
  ring[j][k]=(Pos){mul(rx[j],icos(ang)),y[j]-bob,mul(rz[j],isin(ang))};
 }
 for(int j=0;j<R-1;j++)for(int k=0;k<N;k++){
  int n=(k+1)%N, light=215+mul(37,isin(k*512+256));
  unsigned col=j==0?0xf0e3c5:j==1?0x1f43c0:j==2?0x153eb5:0x1734a8;
  a_quad(ring[j][k],ring[j][n],ring[j+1][k],ring[j+1][n],tint(col,light));
 }
 // Simple front bib and two blue straps. Slightly forward of the base mesh.
 a_quad((Pos){12,-106-bob,12},(Pos){-12,-106-bob,12},(Pos){12,-89-bob,14},(Pos){-12,-89-bob,14},0x2151d0);
 for(int side=-1;side<=1;side+=2){
  int left=side>0?5:12,right=side>0?12:5;
  a_quad((Pos){side*right,-115-bob,9},(Pos){side*left,-115-bob,10},(Pos){side*right,-106-bob,13},(Pos){side*left,-106-bob,14},0x214ec8);
 }
}
// Compact chunky C shoe: flat cream sole, deep blue body, cyan toe band
// and pale toe panel. Eight-point plan, layered bevel; no texture footprint.
static void day_a_shoe(Pos ankle){
 enum {N=8,R=5};
 const int xx[N]={-12,12,17,17,11,-11,-17,-17};
 const int zz[N]={-13,-13,-5,28,37,37,28,-5};
 const int yy[R]={10,6,0,-8,-14};
 const int sx[R]={100,100,100,93,65},sz[R]={100,100,98,90,54};
 Pos r[R][N];
 for(int j=0;j<R;j++)for(int k=0;k<N;k++){
  r[j][k]=(Pos){ankle.x+xx[k]*sx[j]/100,ankle.y+yy[j],ankle.z+11+(zz[k]-11)*sz[j]/100};
 }
 for(int j=0;j<R-1;j++)for(int k=0;k<N;k++){
  int n=(k+1)%N,front=k>=3&&k<=5;
  unsigned col=j==0?0xe8e5c7:j==1?0x173da9:j==2?(front?0x38cfe8:0x1b50c6):(front?0xd9e8d1:0x1644c5);
  a_quad(r[j+1][k],r[j+1][n],r[j][k],r[j][n],tint(col,221+mul(32,icos(k*512-1024))));
 }
 Pos top={ankle.x,ankle.y-14,ankle.z+11},bottom={ankle.x,ankle.y+10,ankle.z+11};
 for(int k=0;k<N;k++){
  int n=(k+1)%N;
  a_tri(top,r[R-1][k],r[R-1][n],k>=3&&k<=5?0x49d5e7:0x2353d0);
  a_tri(bottom,r[0][n],r[0][k],0xd4d8c2);
 }
}
static void day_a_body(int walk,int bob,int hair){
 day_a_head(bob);
 for(int side=-1;side<=1;side+=2)day_a_tail(side,bob,hair*side/2);
 // A blue fitted overall tunic with ivory collar and short sleeves, not a solid cylinder.
 a_limb((Pos){0,-124-bob,0},(Pos){0,-110-bob,0},8,10,0xe9a46c);
 day_a_overalls(bob);
 Pos grip={27,-104-bob,17};int angle=260,drop=-45;
 if(day_slash_timer){int f=isin(day_slash_timer*2048/16);angle=260+mul(2050,f);grip.y=-89-bob;grip.z=19+mul(23,f);}
 if(day_quake_timer){int f=isin(day_quake_timer*2048/22);drop=mul(890,f);angle=260+mul(750,f);grip.y=-104-bob+mul(25,f);}
 if(day_riding==1){grip=(Pos){24,-190,15};angle=365;drop=1100;}
 for(int side=-1;side<=1;side+=2){
  int stance=alice_motion?14:21,w=walk*side;
  Pos shoulder={side*18,-106-bob,0};
  Pos elbow={side*26,-85-bob,-w/2},wrist={side*28,-69-bob,5-w};
  if(side>0&&!sand_mode&&!fire_mode){elbow=(Pos){30,-96-bob,0};wrist=grip;}
  if(day_riding==1){elbow.y=-145;elbow.z=15;wrist.y=-198;wrist.z=15;if(side>0)wrist=grip;}
  a_ell(shoulder.x,shoulder.y,shoulder.z,10,13,10,0xeee3cc);
  a_limb(elbow,wrist,6,5,0xebaa72);a_limb(shoulder,elbow,7,6,0xe2a36d);
  a_ell(wrist.x,wrist.y,wrist.z,8,8,8,0xffd392);
  Pos hip={side*10,-57-bob,0},knee={side*(stance-3),-30-bob,w},ankle={side*stance,-11,w*2};
  if(day_riding==1){knee.y=-40;knee.z=24;ankle.z=48;}
  a_limb(hip,knee,12,9,0x152ca9);a_limb(knee,ankle,9,10,0x1d44c3);
  // Broad deep-blue footwear, cyan toe stripe, thick off-white sole.
  day_a_shoe(ankle);
  a_limb((Pos){ankle.x,ankle.y-13,ankle.z},(Pos){ankle.x,ankle.y-6,ankle.z},10,12,0xf0e9ce);
 }
 if(!sand_mode&&!fire_mode)day_a_bat(grip,angle,drop);
}
