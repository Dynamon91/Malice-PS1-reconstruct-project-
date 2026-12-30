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
 // Fuller cheek line tapering toward a small chin; orange scalp rear.
 const int rx[4]={23,30,27,19},rz[4]={20,27,25,18},yy[4]={-187,-165,-143,-125};
 Pos ring[4][8],top={0,-197-bob,-3},chin={0,-116-bob,6};
 for(int j=0;j<4;j++)for(int i=0;i<8;i++){
  int ang=i*512;ring[j][i]=(Pos){mul(rx[j],icos(ang)),yy[j]-bob,mul(rz[j],isin(ang))+2};
 }
 for(int i=0;i<8;i++){
  int n=(i+1)&7,face=i<4;unsigned col=tint(0xee5210,203+mul(44,icos(i*512-1024)));
  if(face)day_a_face_tri(top,ring[0][i],ring[0][n],bob);else a_tri(top,ring[0][i],ring[0][n],col);
  for(int j=0;j<3;j++){
   if(face){day_a_face_tri(ring[j][i],ring[j][n],ring[j+1][i],bob);day_a_face_tri(ring[j][n],ring[j+1][n],ring[j+1][i],bob);}
   else a_quad(ring[j][i],ring[j][n],ring[j+1][i],ring[j+1][n],col);
  }
  if(face)day_a_face_tri(chin,ring[3][n],ring[3][i],bob);else a_tri(chin,ring[3][n],ring[3][i],0xd04410);
 }
 // Blue band mostly visible across forehead; red bangs above and side locks.
 a_ell(0,-184-bob,1,29,4,26,0x174bc4);
 a_ell(0,-194-bob,-3,27,9,23,0xee4e0b);
 for(int side=-1;side<=1;side+=2)
  a_ell(side*28,-158-bob,8,6,18,9,0xc8490d);
}
static void day_a_tail(int side,int bob,int sway){
 // Thin gold ties; broad lobes curving out and backwards rather than sharp rigid triangles.
 Pos c[5]={{side*24,-185-bob,-4},{side*39,-207-bob+sway,-7},
  {side*56,-212-bob+sway,-17},{side*65,-193-bob+sway*2,-36-sway},
  {side*54,-171-bob+sway*3,-47-sway}};
 int w[5]={6,13,16,12,2},dep[5]={7,13,16,10,2};Pos r[5][6];
 a_ell(c[0].x,c[0].y,c[0].z,9,7,9,0xdfb12d);
 for(int j=0;j<5;j++){int a=j?j-1:j,b=j==4?j:j+1;tail_ring(r[j],c[j],c[b].x-c[a].x,c[b].y-c[a].y,w[j],dep[j]);}
 int old=cull_back;cull_back=0;
 for(int j=0;j<4;j++)for(int k=0;k<6;k++){
  int n=(k+1)%6;unsigned col=tint(j==0?0xf3530c:0xed4609,205+mul(50,icos(k*683-1024)));
  a_quad(r[j][k],r[j][n],r[j+1][k],r[j+1][n],col);
 }
 for(int k=0;k<6;k++)a_tri(c[4],r[4][(k+1)%6],r[4][k],0xd33c0c);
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
static void day_a_bat(Pos grip,int angle,int drop){
 // Long tapered wooden body, polygonal cut end, pale riveted metal collar.
 // Angle and drop follow current strike; the shaft always begins at the hand.
 enum {N=6,R=6};const int dist[R]={-12,9,29,43,70,86},rad[R]={5,6,21,30,30,25};
 Pos r[R][N];
 for(int j=0;j<R;j++)for(int k=0;k<N;k++){
  int a=k*4096/N+341;
  r[j][k]=day_bat_point(grip,dist[j],mul(rad[j],icos(a)),mul(rad[j],isin(a)),angle,drop);
 }
 int old=cull_back;cull_back=0;
 // Collar covers two central sections; shaft and exposed ends remain wooden.
 for(int j=0;j<R-1;j++)for(int k=0;k<N;k++){
  int n=(k+1)%N,shade=105+mul(20,isin(k*683));
  if(j==2||j==3)day_bat_texquad(r[j][k],r[j][n],r[j+1][k],r[j+1][n],day_bat_metalpage,shade+7);
  else day_bat_texquad(r[j][k],r[j][n],r[j+1][k],r[j+1][n],day_bat_woodpage,shade);
 }
 // Concentric hexagonal end-grain accents; separately modeled not a billboard.
 Pos end=day_bat_point(grip,86,0,0,angle,drop);const int rr[]={0,7,10,17,20,25};
 const unsigned cols[]={0xdba447,0x946029,0xe5b755,0xb27b36,0xd4a048};
 for(int k=0;k<N;k++)for(int j=0;j<5;j++){
  int a=k*4096/N+341,b=((k+1)%N)*4096/N+341;
  Pos p=day_bat_point(grip,86,mul(rr[j],icos(a)),mul(rr[j],isin(a)),angle,drop),
      q=day_bat_point(grip,86,mul(rr[j],icos(b)),mul(rr[j],isin(b)),angle,drop),
      f=day_bat_point(grip,86,mul(rr[j+1],icos(a)),mul(rr[j+1],isin(a)),angle,drop),
      g=day_bat_point(grip,86,mul(rr[j+1],icos(b)),mul(rr[j+1],isin(b)),angle,drop);
  if(!j)a_tri(end,f,g,cols[j]);else a_quad(p,q,f,g,cols[j]);
 }
 Pos start=day_bat_point(grip,-12,0,0,angle,drop);
 for(int k=0;k<N;k++)a_tri(start,r[0][k],r[0][(k+1)%N],0xb08040);
 cull_back=old;
}
static void day_a_body(int walk,int bob,int hair){
 day_a_head(bob);
 for(int side=-1;side<=1;side+=2)day_a_tail(side,bob,hair*side/2);
 // A blue fitted overall tunic with ivory collar and short sleeves, not a solid cylinder.
 a_limb((Pos){0,-124-bob,0},(Pos){0,-110-bob,0},8,10,0xe9a46c);
 a_limb((Pos){0,-115-bob,0},(Pos){0,-78-bob,0},20,15,0x174bc8);
 a_limb((Pos){0,-79-bob,0},(Pos){0,-54-bob,0},16,22,0x142ba2);
 a_quad((Pos){-12,-116-bob,15},(Pos){0,-102-bob,21},(Pos){0,-118-bob,18},(Pos){12,-116-bob,15},0xf3e6cf);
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
  a_ell(ankle.x,ankle.y+7,ankle.z+11,16,5,25,0xe8e8d1);
  a_ell(ankle.x,ankle.y+2,ankle.z+11,16,10,24,0x1534a8);
  a_ell(ankle.x,ankle.y-4,ankle.z+16,13,4,19,0x38d4e4);
  a_limb((Pos){ankle.x,ankle.y-13,ankle.z},(Pos){ankle.x,ankle.y-6,ankle.z},10,12,0xf0e9ce);
 }
 if(!sand_mode&&!fire_mode)day_a_bat(grip,angle,drop);
}
