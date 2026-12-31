/* C 6/1/5 normal Alice and shoulder-carried Bat visual study.
 * Independently authored local geometry; no original mesh or texture data.
 * Build-specific: older A/B forest study retains its original model.
 */
#include "day_alice_textures.h"
#include "day_alice_hair_texture.h"
static uint16_t day_alice_facepage,day_alice_blinkpage,day_bat_woodpage,day_bat_metalpage,day_alice_hairpage;
static void day_alice_load(void){
 RECT f={832,448,64,64},b={896,448,64,64},w={640,448,64,64},m={704,448,64,64},h={960,448,64,64};
 DrawSync(0);LoadImage(&f,(const uint32_t*)day_alice_face);DrawSync(0);
 LoadImage(&b,(const uint32_t*)day_alice_blink);DrawSync(0);
 LoadImage(&w,(const uint32_t*)day_bat_wood);DrawSync(0);
 LoadImage(&m,(const uint32_t*)day_bat_metal);DrawSync(0);
 LoadImage(&h,(const uint32_t*)day_alice_hair);DrawSync(0);
 day_alice_facepage=getTPage(2,0,832,256);day_alice_blinkpage=getTPage(2,0,896,256);
 day_bat_woodpage=getTPage(2,0,640,256);day_bat_metalpage=getTPage(2,0,704,256);day_alice_hairpage=getTPage(2,0,960,256);
}
static void day_a_face_tri(Pos a,Pos b,Pos c,int bob){
 uint16_t saved=tpage;int old=texture_tint;tpage=alice_blink?day_alice_blinkpage:day_alice_facepage;if(day_hurt_timer&&(day_hurt_timer&4))texture_tint=0xff5555;
 ttri(alice_local(a.x,a.y,a.z),alice_local(b.x,b.y,b.z),alice_local(c.x,c.y,c.z),
 clamp((a.x+30)*63/60,0,63),192+clamp((a.y+194+bob)*63/78,0,63),
 clamp((b.x+30)*63/60,0,63),192+clamp((b.y+194+bob)*63/78,0,63),
 clamp((c.x+30)*63/60,0,63),192+clamp((c.y+194+bob)*63/78,0,63));
 tpage=saved;texture_tint=old;
}
static void day_a_hair_tri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2,int shade){
 uint16_t saved=tpage;int os=texture_shade,ot=texture_tint;
 tpage=day_alice_hairpage;texture_shade=shade;
 texture_tint=day_hurt_timer&&(day_hurt_timer&4)?0xff5555:0;
 ttri(alice_local(a.x,a.y,a.z),alice_local(b.x,b.y,b.z),alice_local(c.x,c.y,c.z),u0,192+v0,u1,192+v1,u2,192+v2);
 tpage=saved;texture_shade=os;texture_tint=ot;
}
static void day_a_hair_quad(Pos a,Pos b,Pos c,Pos d,int u0,int u1,int v0,int v1,int shade){
 day_a_hair_tri(a,b,c,u0,v0,u1,v0,u0,v1,shade);
 day_a_hair_tri(b,d,c,u1,v0,u1,v1,u0,v1,shade);
}
static void day_a_head(int bob){
 // Unified cranial shell: band is an integral strip, not a second
 // intersecting mesh. Round crown and fuller cheeks follow C and stills.
 enum {R=8,N=12};
 const int rx[R]={14,22,25,27,30,30,26,17},rz[R]={16,22,25,27,29,30,27,17};
 const int yy[R]={-199,-194,-188,-180,-165,-148,-132,-122},zc[R]={-2,-2,-1,-1,2,4,7,8};
 Pos ring[R][N],top={0,-207-bob,-3},chin={0,-116-bob,9};
 for(int j=0;j<R;j++)for(int i=0;i<N;i++){
  int ang=i*4096/N;ring[j][i]=(Pos){mul(rx[j],icos(ang)),yy[j]-bob,mul(rz[j],isin(ang))+zc[j]};
 }
 for(int i=0;i<N;i++){
  int n=(i+1)%N,face=i<N/2,shade=100+mul(24,icos(i*4096/N-1024));
  int u0=(i%6)*63/6,u1=(i%6+1)*63/6;
  // Closed crown even when the camera exposes upper/back facets.
  int old=cull_back;cull_back=0;
  day_a_hair_tri(top,ring[0][i],ring[0][n],(u0+u1)/2,0,u0,11,u1,11,shade);
  cull_back=old;
  for(int j=0;j<R-1;j++){
   if(j==2){
    unsigned col=tint(0x3976d8,213+mul(36,isin(i*4096/N)));
    a_quad(ring[j][i],ring[j][n],ring[j+1][i],ring[j+1][n],col);
   }else if(face&&j>=3){
    day_a_face_tri(ring[j][i],ring[j][n],ring[j+1][i],bob);day_a_face_tri(ring[j][n],ring[j+1][n],ring[j+1][i],bob);
   }else day_a_hair_quad(ring[j][i],ring[j][n],ring[j+1][i],ring[j+1][n],u0,u1,j*63/(R-1),(j+1)*63/(R-1),shade);
  }
  if(face)day_a_face_tri(chin,ring[R-1][n],ring[R-1][i],bob);
  else day_a_hair_tri(chin,ring[R-1][n],ring[R-1][i],(u0+u1)/2,63,u1,61,u0,61,shade);
 }
 // Two short, narrow textured temple locks blending into the scalp.
 for(int side=-1;side<=1;side+=2){
  Pos a={side*23,-181-bob,11},b={side*31,-171-bob,8},
      c={side*26,-153-bob,17},d={side*30,-144-bob,9},e={side*33,-158-bob,9};
  int old=cull_back;cull_back=0;
  day_a_hair_tri(a,b,c,8,2,49,10,14,43,127);
  day_a_hair_tri(b,e,c,49,10,58,39,14,43,108);
  day_a_hair_tri(c,e,d,14,43,58,39,30,63,103);cull_back=old;
 }
}
static void day_a_tail(int side,int bob,int sway){
 // Thick swept red locks, with curved 3D cross-section and strand atlas.
 enum {R=6,N=8};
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
  int a=j?j-1:j,b=j==R-1?j:j+1,tx=c[b].x-c[a].x,ty=c[b].y-c[a].y;
  int den=abs_i(tx)+abs_i(ty);if(!den)den=1;
  for(int k=0;k<N;k++){
   int ang=k*4096/N,m=mul(w[j],icos(ang));
   r[j][k]=(Pos){c[j].x-m*ty/den,c[j].y+m*tx/den,c[j].z+mul(dep[j],isin(ang))};
  }
 }
 int old=cull_back;cull_back=0;
 for(int j=0;j<R-1;j++)for(int k=0;k<N;k++){
  int n=(k+1)%N,shade=106+mul(26,icos(k*4096/N-1024));
  day_a_hair_quad(r[j][k],r[j][n],r[j+1][k],r[j+1][n],k*63/N,(k+1)*63/N,j*63/(R-1),(j+1)*63/(R-1),shade);
 }
 for(int k=0;k<N;k++)day_a_hair_tri(c[R-1],r[R-1][(k+1)%N],r[R-1][k],(k*2+1)*63/(N*2),63,(k+1)*63/N,61,k*63/N,61,100);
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
