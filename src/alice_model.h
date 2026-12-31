/*
 * Independent low-poly study of Alice, reconstructed from video01 sightings.
 * Observations (seconds): 109, 135, 167, 385. Symmetry, face geometry, unseen
 * surfaces, limb rig and exact dimensions are interpretive, NOT recovered data.
 * Coordinates are local units; y increases downwards; +z is forward.
 */
static int alice_heading=0,alice_motion,alice_cs,alice_sn,alice_blink;
static Pos alice_local(int x,int y,int z){
 int c=alice_cs,s=alice_sn;
 if(wing_mode&&wing_down){int yy=y;y=-25+x/5;x=-yy;}else if(wing_mode&&wing_crouch)y=y*3/4;
 if(forest_mode){x=x*5/4;y=y*5/4;z=z*5/4;}
 return (Pos){player.x+mul(c,x)+mul(s,z),player.y+y,player.z-mul(s,x)+mul(c,z)};
}
static unsigned tint(unsigned rgb,int light){
 return ((((rgb>>16)&255)*light/256)<<16)|((((rgb>>8)&255)*light/256)<<8)|((rgb&255)*light/256);
}
static void a_tri(Pos a,Pos b,Pos c,unsigned rgb){
 if((day_mode||moon_mode||wing_mode||fire_mode||escort_mode)&&day_hurt_timer&&(day_hurt_timer&4))rgb=((128+((rgb>>16)&255)/2)<<16)|((((rgb>>8)&255)/5)<<8)|((rgb&255)/5);
 tri(alice_local(a.x,a.y,a.z),alice_local(b.x,b.y,b.z),alice_local(c.x,c.y,c.z),rgb);
}
static void a_quad(Pos a,Pos b,Pos c,Pos d,unsigned rgb){a_tri(a,b,c,rgb);a_tri(b,d,c,rgb);}
static void a_ell(int x,int y,int z,int rx,int ry,int rz,unsigned rgb){
 enum {N=6,R=2};
 const int rr[R]={3547,3547}, hh[R]={-2048,2048};
 Pos ring[R][N],top={x,y-ry,z},bottom={x,y+ry,z};
 for(int j=0;j<R;j++)for(int i=0;i<N;i++){
  int a=i*4096/N;
  ring[j][i]=(Pos){x+mul(mul(rx,rr[j]),icos(a)),y+mul(ry,hh[j]),z+mul(mul(rz,rr[j]),isin(a))};
 }
 for(int i=0;i<N;i++){
  int k=(i+1)%N, light=225+mul(28,icos(i*683-1024));
  a_tri(top,ring[0][i],ring[0][k],tint(rgb,light+10));
  for(int j=0;j<R-1;j++)a_quad(ring[j][i],ring[j][k],ring[j+1][i],ring[j+1][k],tint(rgb,light-(j*15)));
  a_tri(bottom,ring[R-1][k],ring[R-1][i],tint(rgb,light-28));
 }
}
// Tapered cross-section tube with the axis between p and q. Limb orientation
// is predominantly vertical; oriented cross-sections explicitly remain a study.
static void a_limb(Pos p,Pos q,int r0,int r1,unsigned rgb){
 Pos a[6],b[6];
 for(int i=0;i<6;i++){
  int ang=i*4096/6;
  a[i]=(Pos){p.x+mul(r0,icos(ang)),p.y,p.z+mul(r0,isin(ang))};
  b[i]=(Pos){q.x+mul(r1,icos(ang)),q.y,q.z+mul(r1,isin(ang))};
 }
 for(int i=0;i<6;i++){int k=(i+1)%6;unsigned col=tint(rgb,190+mul(55,icos(i*683-1024)));a_quad(a[i],a[k],b[i],b[k],col);a_tri(p,a[k],a[i],tint(rgb,238));a_tri(q,b[i],b[k],tint(rgb,170));}
}
static void a_hammer(int x,int y,int z){
 // Octagonal wooden head, gray metal/stone collar, rings on the exposed end.
 // Observed right-hand placement; exact material and engravings uncertain.
 Pos p={x,y-42,z},q={x,y+2,z};
 a_limb(p,q,5,5,0x96603b);
 Pos a[8],b[8],c[8];
 for(int i=0;i<8;i++){int ang=i*512;
  int ox=mul(30,icos(ang)),oy=mul(30,isin(ang));
  a[i]=(Pos){x+ox,y-1+oy,z-29};b[i]=(Pos){x+ox,y-1+oy,z+26};c[i]=(Pos){x+ox,y-1+oy,z+38};
 }
 for(int i=0;i<8;i++){int j=(i+1)&7;
  a_quad(a[i],a[j],b[i],b[j],tint(0xb7b7a3,180+mul(50,isin(i*512))));
  a_quad(b[i],b[j],c[i],c[j],tint(0xe4b65d,208+mul(42,isin(i*512))));
  a_tri((Pos){x,y-1,z+38},c[i],c[j],0xc28b39);
 }
 const int rr[5]={0,8,11,19,23};
 const unsigned palette[5]={0xd5a64f,0x95602c,0xe3b564,0xa36b35,0xdbae56};
 for(int i=0;i<8;i++){int j=(i+1)&7;
  for(int k=0;k<5;k++){int r0=rr[k],r1=k==4?30:rr[k+1];
   Pos d={x+mul(r0,icos(i*512)),y-1+mul(r0,isin(i*512)),z-29},
       e={x+mul(r0,icos(j*512)),y-1+mul(r0,isin(j*512)),z-29},
       f={x+mul(r1,icos(i*512)),y-1+mul(r1,isin(i*512)),z-29},
       g={x+mul(r1,icos(j*512)),y-1+mul(r1,isin(j*512)),z-29};
   a_quad(d,e,f,g,palette[k]);
  }
 }
}
static void a_head_tri(Pos a,Pos b,Pos c,int bob,int face,unsigned rgb){
 if(!face){a_tri(a,b,c,rgb);return;}
 uint16_t saved=tpage;tpage=facepage;
 ttri(alice_local(a.x,a.y,a.z),alice_local(b.x,b.y,b.z),alice_local(c.x,c.y,c.z),
 clamp((a.x+27)*63/54,0,63),clamp((a.y+194+bob)*63/76,0,63)+alice_blink,
 clamp((b.x+27)*63/54,0,63),clamp((b.y+194+bob)*63/76,0,63)+alice_blink,
 clamp((c.x+27)*63/54,0,63),clamp((c.y+194+bob)*63/76,0,63)+alice_blink);
 tpage=saved;
}
static void a_head(int bob){
 const int rad[3]={3520,4096,3520},h[3]={-2940,0,2940};
 Pos ring[3][8],top={0,-194-bob,0},bottom={0,-118-bob,0};
 for(int j=0;j<3;j++)for(int i=0;i<8;i++){
  int a=i*512;ring[j][i]=(Pos){mul(mul(27,rad[j]),icos(a)),-156-bob+mul(38,h[j]),mul(mul(25,rad[j]),isin(a))};
 }
 for(int i=0;i<8;i++){int k=(i+1)&7,face=i<4;unsigned rgb=tint(0xee6524,215+mul(40,icos(i*512-1024)));
  a_head_tri(top,ring[0][i],ring[0][k],bob,face,rgb);
  for(int j=0;j<2;j++){a_head_tri(ring[j][i],ring[j][k],ring[j+1][i],bob,face,rgb);a_head_tri(ring[j][k],ring[j+1][k],ring[j+1][i],bob,face,rgb);}
  a_head_tri(bottom,ring[2][k],ring[2][i],bob,face,rgb);
 }
}
static void tail_ring(Pos *ring,Pos p,int tx,int ty,int width,int depthz){
 int den=abs_i(tx)+abs_i(ty);if(!den)den=1;
 for(int k=0;k<6;k++){
  int a=k*4096/6,m=mul(width,icos(a));
  ring[k]=(Pos){p.x-m*ty/den,p.y+m*tx/den,p.z+mul(depthz,isin(a))};
 }
}
static void a_tail(int side,int bob,int sway){
 // Gold ties at the roots; faceted red tails bend upward or back/down
 // depending on animation state. Direct normal-form B reference 295–298.
 Pos c[4]={{side*22,-185-bob,-3},{side*39,-214-bob+sway,-8},{side*50,-195-bob+2*sway,-21-sway},{side*42,-151-bob+3*sway,-35-sway}};
 int w[4]={8,17,17,4},dep[4]={8,16,18,3};Pos r[4][6];
 a_ell(c[0].x,c[0].y,c[0].z,9,6,9,0xd4aa36);
 for(int j=0;j<4;j++){
  int a=j?j-1:j,b=j==3?j:j+1;
  tail_ring(r[j],c[j],c[b].x-c[a].x,c[b].y-c[a].y,w[j],dep[j]);
 }
 int old=cull_back;cull_back=0;
 for(int j=0;j<3;j++)for(int k=0;k<6;k++){int n=(k+1)%6;unsigned col=tint(j==0?0xc4441b:j==1?0xe4511a:0xd54b1a,205+mul(42,icos(k*683-1024)));a_quad(r[j][k],r[j][n],r[j+1][k],r[j+1][n],col);}
 cull_back=old;
}
#include "day_alice_model.h"
static void alice_draw(void){
 alice_blink=(g_trace.frames%115>=109)?64:0;
 int render_heading=day_mode&&day_riding==1?alice_heading-768:alice_heading;
 alice_cs=icos(render_heading);alice_sn=isin(render_heading);
 cull_back=1;
 int walk=alice_motion?mul(13,isin(steps*140)):0;
 int bob=alice_motion?abs_i(mul(3,isin(steps*140))):0;
 int arm=walk/2, hair=alice_motion?mul(9,isin(steps*140-512)):mul(13,isin(g_trace.frames*154));
 if(!grounded){walk=9;bob=0;hair=9;}
 if(day_mode||moon_mode||sand_mode||fire_mode||escort_mode){
  // The actual ride camera center is >600 units from Alice and the
  // model envelope is <400. Use the existing raw projection route
  // locally, retaining the 5/4 model scale and restoring scene mode.
  int was_forest=forest_mode;
  if(day_mode&&day_riding==1&&depth(player)>600)forest_mode=2;
  day_a_body(walk,bob,hair);forest_mode=was_forest;cull_back=0;return;
 }
 if(day_mode&&day_slash_timer)arm=mul(56,isin(day_slash_timer*2048/16));
 if(day_mode&&day_quake_timer)arm=-mul(43,isin(day_quake_timer*2048/22));
 // Large russet twin tails, blue band, warm pale face, white arms and blue trousers.
 a_head(bob);
 // Visible blue headband and red bangs/side locks.
 a_ell(0,-181-bob,-5,28,5,24,0x214dc2);
 a_ell(0,-190-bob,-4,25,9,22,0xdd4d19);
 for(int side=-1;side<=1;side+=2){
  a_tail(side,bob,hair*side);
  a_ell(side*24,-163-bob,12,5,21,6,0xc9421a);
 }

 a_limb((Pos){0,-123-bob,0},(Pos){0,-111-bob,0},8,9,0xecc692);
 a_limb((Pos){0,-114-bob,0},(Pos){0,-59-bob,0},20,17,0x203db2);
 a_limb((Pos){0,-120-bob,0},(Pos){0,-110-bob,0},13,15,0xf4eee2);
 a_limb((Pos){0,-68-bob,0},(Pos){0,-54-bob,0},19,22,0x172b87);
 for(int side=-1;side<=1;side+=2){
  int stance=alice_motion?13:23;int w=walk*side;int kick=(side>0&&kick_timer)?(kick_timer>6?32:18):0;
  Pos shoulder={side*18,-106-bob,0},elbow={side*26,-83-bob,-arm*side},wrist={side*31,-67-bob,-arm*side+5};
  if(day_mode&&day_riding==1){elbow.y=-145;elbow.z=15;wrist.y=-198;wrist.z=15;}
  a_limb(shoulder,elbow,8,7,0xf1dfbd);a_limb(elbow,wrist,6,5,0xe5ae72);
  a_ell(wrist.x,wrist.y,wrist.z,10,10,9,0xf1eee8);
  Pos hip={side*10,-57-bob,0},knee={side*(stance-4),-31-bob-kick/3,w+kick},ankle={side*stance,-11-kick/2,w*2+kick*2};
  if(day_mode&&day_riding==1){knee.y=-40;knee.z=24;ankle.y=-10;ankle.z=48;}
  a_limb(hip,knee,12,10,0x18278e);a_limb(knee,ankle,10,12,0x244cc5);
  a_ell(ankle.x,ankle.y+4,ankle.z+10,18,10,27,0x172b87);
  a_ell(ankle.x,ankle.y+10,ankle.z+10,18,4,27,0xc8d7cf);
  a_ell(ankle.x,ankle.y-8,ankle.z,13,6,15,0x38b3ce);
 }
 cull_back=0;
 if(!b_controls||!b_unarmed)a_hammer(37,-48-bob,arm+8);
}


// Apply scene lighting only to the actual emitted human-model packet range.
// F3/FT3 each place RGB at bytes 4..6 and the GPU command at byte 7.
// DMA length (byte 3) is validated against the packet struct and bounded
// to the range; no OT pointer, UV, geometry, command or other packet changes.
// Unlit routes keep their exact previous rendering path and CPU cost.
static void alice_draw_lit(unsigned light){
 unsigned char *start=next;
 alice_draw();
 if(day_hurt_timer&&(day_hurt_timer&4))return; // preserve the red hit flash
 int rr=(light>>16)&255,gg=(light>>8)&255,bb=light&255;
 for(unsigned char *p=start;(unsigned)(next-p)>=8u;){
  unsigned len=(p[3]+1u)*4u;
  if(len<8||len>(unsigned)(next-p))break;
  unsigned code=p[7]&0xfc;
  if((code==0x20&&len==sizeof(POLY_F3))||(code==0x24&&len==sizeof(POLY_FT3))){
   p[4]=clamp((p[4]*rr)>>7,0,255);p[5]=clamp((p[5]*gg)>>7,0,255);p[6]=clamp((p[6]*bb)>>7,0,255);
  }
  p+=len;
 }
}
