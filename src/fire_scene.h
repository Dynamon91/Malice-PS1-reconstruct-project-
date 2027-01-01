/* C 6/1/9 opening, 1165–1185 s: warm interior, dark maroon route,
 * red concentric pad, violet shapes, gold facets, red chamber.
 * Local dimensions, contact locations and damage trigger are estimates. */
#include "fire_textures.h"
static uint16_t fire_page,fire_ring_page;
static unsigned fire_mask,fire_flash,fire_last,fire_ring_seen,fire_room_seen,fire_shelf_seen,fire_lands,fire_walls,fire_damage_seen;
static unsigned fire_late_seen,fire_late_damage,fire_puff,fire_zero_moves,fire_zero_jumps,fire_leaf_seen,fire_late_shelf,fire_late_ring;
static unsigned fire_recover,fire_return_ring,fire_portal,fire_portal_tick,fire_returns,fire_return_hit,fire_final_branch;
static int fire_puff_x,fire_puff_z;
enum {FIRE_END=4660,FIRE_GEMS=8,FIRE_BRANCH_MIN=3370,FIRE_BRANCH_MAX=3730,FIRE_PORTAL_X=1160};
static const short fire_gx[]={-180,0,180,165,160,0,-200,0},fire_gz[]={680,900,1180,1660,2280,2780,3200,3550},fire_gy[]={-75,-78,-95,-155,-70,-75,-150,-75};
static int fire_halfwidth(int z){return z<620?330:z<1100?410:z<2080?470:z<2900?560:z<3880?520:370;}
static int fire_height(int x,int z){
 if(x>=500&&x<=FIRE_PORTAL_X&&z>=FIRE_BRANCH_MIN&&z<=FIRE_BRANCH_MAX)return 0;
 if(z< -240||z>FIRE_END||abs_i(x)>fire_halfwidth(z))return 9999;
 if(x>=60&&x<=270&&z>=1510&&z<=1790)return -85;
 if(x<-100&&x>=-285&&z>=250&&z<=410)return -45;
 // Large local violet formation has a walk-blocking raised top.
 if(x>=-420&&x<=-180&&z>=2380&&z<=2620)return -110;
 // The local violet wedge has a trapezoidal top. Match the visible
 // top edges (not an inset rectangle); keep the tested rear departure
 // at z3310. Geometry and support are independent estimates.
 if(z>=3090&&z<=3310){
  int t=z-3090;
  if((x+360)*220>=30*t&&(x+45)*220<=-25*t)return -80;
 }
 return 0;
}
/* Root clearance around the visible purple wedge, below its top.
 * The support plane itself remains the exact trapezoid; a separate
 * guard prevents feet and the lower body entering the sloped sides.
 * Above the top, the existing jump/landing rules still apply. */
static int fire_wedge_guard(int x,int z,int y){
 return y>-80&&x>=-410&&x<=5&&z>=3010&&z<=3360;
}
static void fire_reset(void){
 player=(Pos){0,0,0};grounded=1;vy=0;yaw=0;alice_heading=0;alice_motion=0;steps=0;closeup=0;
 jump_age=peak=0;day_slash_timer=day_quake_timer=day_hurt_timer=day_riding=0;day_hp=5;day_damage=day_invuln=0;
 fire_mask=fire_flash=fire_last=fire_ring_seen=fire_room_seen=fire_shelf_seen=fire_lands=fire_walls=fire_damage_seen=0;
 fire_late_seen=fire_late_damage=fire_puff=fire_zero_moves=fire_zero_jumps=fire_leaf_seen=fire_late_shelf=fire_late_ring=0;
 fire_recover=fire_return_ring=fire_portal=fire_portal_tick=fire_returns=fire_return_hit=fire_final_branch=0;fire_puff_x=162;fire_puff_z=2200;
}
static void fire_load(void){
 RECT r={768,256,128,64},q={896,256,64,64};
 dialog_upload(&r,(PackedTexture)PACKED_TEXTURE(fire_atlas_rle));fire_page=getTPage(2,0,768,256);
 dialog_upload(&q,(PackedTexture)PACKED_TEXTURE(fire_rings_rle));fire_ring_page=getTPage(2,0,896,256);
 day_alice_load();day_combat_load();fire_reset();
}
static void fire_step(unsigned keys,unsigned pressed){
 if(pressed&PAD_START){fire_reset();return;}
 // Local presentation of the observed yellow entry, black and later interior return.
 // The intervening exterior glimpse has no demonstrated map connection.
 if(fire_portal==1||fire_portal==2){
  if(++fire_portal_tick>=16&&fire_portal==1)fire_portal=2;
  if(fire_portal_tick>=96){fire_portal=3;fire_returns++;player=(Pos){0,0,0};grounded=1;vy=0;yaw=0;alice_heading=0;alice_motion=0;day_hurt_timer=day_invuln=0;}
  return;
 }
 if(fire_flash)fire_flash--;if(fire_puff)fire_puff--;if(day_hurt_timer)day_hurt_timer--;if(day_invuln)day_invuln--;
 if(pressed&PAD_SELECT)closeup^=1;
 if(keys&PAD_L1)yaw=(yaw-32)&4095;if(keys&PAD_R1)yaw=(yaw+32)&4095;
 int dx=!!(keys&PAD_RIGHT)-!!(keys&PAD_LEFT),dz=!!(keys&PAD_UP)-!!(keys&PAD_DOWN);
 if((pressed&PAD_CROSS)&&grounded){grounded=0;vy=-21;jump_age=0;g_trace.jumps++;if(!day_hp)fire_zero_jumps++;}
 int oldx=player.x,oldz=player.z;
 int nx=player.x+mul(icos(yaw),dx*10)+mul(isin(yaw),dz*10),nz=player.z-mul(isin(yaw),dx*10)+mul(icos(yaw),dz*10);
 int h=fire_height(nx,nz);
 if(!fire_wedge_guard(nx,nz,player.y)&&h!=9999&&((grounded&&abs_i(h-player.y)<=7)||(!grounded&&player.y<=h+1))){
  if(!day_hp&&(nx!=player.x||nz!=player.z))fire_zero_moves++;player.x=nx;player.z=nz;if(grounded)player.y=h;
 }else if(dx||dz){fire_walls++;g_trace.collisions++;}
 // Motion follows accepted displacement while grounded, but intended
 // facing and directional airborne poses are retained.
 int moved=player.x!=oldx||player.z!=oldz;
 alice_motion=!!(dx||dz)&&(!grounded||moved);
 if(dx||dz){if(alice_motion)steps++;int a=dz>0?(dx>0?512:dx<0?3584:0):dz<0?(dx>0?1536:dx<0?2560:2048):dx>0?1024:3072;alice_heading=(a+yaw)&4095;}
 if(!grounded){player.y+=vy;vy+=2;jump_age++;if(-player.y>peak)peak=-player.y;
  h=fire_height(player.x,player.z);
  if(player.y>=h&&vy>0){player.y=h;vy=0;grounded=1;fire_lands++;g_trace.landings++;if(h==-85)fire_shelf_seen=1;if(h==-80)fire_late_shelf=1;}
 }
 if(player.z>=360&&player.z<=600&&abs_i(player.x)<165)fire_ring_seen=1;
 if(player.z>1160)fire_room_seen=1;
 // 5/5 before the bright chamber; 4/5 after the red flash in footage.
 // This local contact trigger is provisional, not recovered original hazard rules.
 if(!fire_damage_seen&&grounded&&player.z>=1280&&player.z<=1460&&abs_i(player.x)<130){
  day_hp--;day_damage++;fire_damage_seen=1;day_hurt_timer=25;day_invuln=55;
 }
 if(player.z>2080)fire_late_seen=1;
 // C 1186–1188 shows 3/5 and pale puff; C 1192 and subsequent motion show 0/5.
 // Local triggers are estimates, gated by prior state and never repeat.
 if(fire_damage_seen&&!(fire_late_damage&1)&&day_hp==4&&grounded&&player.z>=2180&&player.z<=2320&&abs_i(player.x-160)<130){
  day_hp--;day_damage++;fire_late_damage|=1;fire_puff=35;fire_puff_x=162;fire_puff_z=2200;day_hurt_timer=20;day_invuln=36;
 }
 if((fire_late_damage&1)&&!(fire_late_damage&2)&&day_hp==3&&!day_invuln&&grounded&&player.z>=2460&&player.z<=2640&&abs_i(player.x)<160){
  day_hp=0;day_damage+=3;fire_late_damage|=2;day_hurt_timer=20;day_invuln=36;
 }
 // No terminal transition here: C visibly retains movement at 0/5.
 if(abs_i(player.x-335)<230&&abs_i(player.z-2810)<170)fire_leaf_seen=1;
 if(player.z>=3400&&player.z<=3750&&abs_i(player.x)<280)fire_late_ring=1;
 // 1236–1237: displayed HP 0/5 to 1/5, cause not observable.
 if((fire_late_damage&2)&&!fire_recover&&!day_hp&&grounded&&player.z>=4150&&player.z<=4390&&abs_i(player.x)<250){day_hp=1;fire_recover=1;}
 if(fire_recover&&!fire_return_ring&&player.z>=3400&&player.z<=3750&&abs_i(player.x)<280){fire_return_ring=1;fire_puff=35;fire_puff_x=player.x;fire_puff_z=3550;}
 if(player.x>660&&player.z>=FIRE_BRANCH_MIN&&player.z<=FIRE_BRANCH_MAX)fire_final_branch=1;
 if(!fire_portal&&player.x>=1100&&player.z>=3430&&player.z<=3670){fire_portal=1;fire_portal_tick=0;alice_motion=0;}
 // After observed return to the opening, C1287 shows 1 to 0 with red reaction.
 if(fire_portal==3&&!fire_return_hit&&day_hp==1&&player.z>=430&&player.z<=590&&abs_i(player.x)<165){day_hp=0;day_damage++;fire_return_hit=1;day_hurt_timer=25;day_invuln=50;}

 for(int i=0;i<FIRE_GEMS;i++)if(!(fire_mask&(1u<<i))){
  int gx=player.x-fire_gx[i],gz=player.z-fire_gz[i];
  if(gx*gx+gz*gz<68*68&&abs_i(player.y-45-fire_gy[i])<76){fire_mask|=1u<<i;fire_last=i;fire_flash=24;}
 }
}
static void fire_quad(Pos a,Pos b,Pos c,Pos d,int mat){f_texquad(a,b,c,d,mat*32,0,mat*32+31,63);}
static unsigned fire_light(int x,int z,int y,int wall){
 // Source C1165/1169: wide yellow lower sides and dark maroon central
 // track; upper bark fades into darkness. C1181/1210 red pool is local.
 int r=clamp(235-z/5,24,235),g=clamp(220-z/5,13,220),b=clamp(80-z/18,9,80);
 int dx=x+310,dz=z-800,q=clamp(170-(dx*dx+dz*dz)/1350,0,170);
 r+=q;g+=q*4/5;b+=q/4;
 dx=x+150;dz=z-1450;q=clamp(197-(dx*dx+dz*dz)/1450,0,197);
 r+=q;g-=q/3;b+=q/2;
 if(z>=2080){
  int u=x+220,v=z-2850,red=clamp(190-(u*u+v*v)/1600,0,190);
  u=x-320;v=z-3440;int gold=clamp(180-(u*u+v*v)/1150,0,180);
  r=clamp(70+red+gold,0,255);g=clamp(48-red/4+gold,0,255);b=clamp(26+red/2+gold/4,0,255);
  if(z>=3880){int a=x+300,v=z-4210,q=clamp(195-(a*a+v*v)/1250,0,195);r=clamp(64+q,0,255);g=clamp(43+q,0,255);b=clamp(20+q/4,0,255);}
  if(x>520&&z>=FIRE_BRANCH_MIN&&z<=FIRE_BRANCH_MAX){int q=clamp((x-500)/3,0,220);r=clamp(95+q,0,255);g=clamp(80+q,0,255);b=clamp(25+q/4,0,255);}
 }
 // Local broad shade on the right of first opening and between scarlet pools.
 int a=x-250,v=z-1050,d=clamp(78-(a*a+v*v)/1500,0,78);
 a=x+110;v=z-2450;d+=clamp(52-(a*a+v*v)/1250,0,52);
 a=x-210;v=z-2920;d+=clamp(52-(a*a+v*v)/1100,0,52);
 r-=d;g-=d;b-=d/2;
 if(fire_portal==1&&x>520&&z>=FIRE_BRANCH_MIN&&z<=FIRE_BRANCH_MAX)return 0xffffb0;
 if(wall){
  int fade=clamp(164+y/3,5,164);r=r*fade/160;g=g*fade/160;b=b*fade/160;
 }
 return (clamp(r,0,255)<<16)|(clamp(g,0,255)<<8)|clamp(b,0,255);
}
static void fire_gttri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2,int wall,unsigned *ca,unsigned *cb,unsigned *cc){
 if(depth(a)<104||depth(b)<104||depth(c)<104){
  texture_tint=fire_light((a.x+b.x+c.x)/3,(a.z+b.z+c.z)/3,(a.y+b.y+c.y)/3,wall);ttri(a,b,c,u0,v0,u1,v1,u2,v2);texture_tint=0;return;}
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if(next+sizeof(POLY_GT3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_GT3*p=(POLY_GT3*)next;setPolyGT3(p);
 if(*ca==0xffffffffu)*ca=fire_light(a.x,a.z,a.y,wall);
 if(*cb==0xffffffffu)*cb=fire_light(b.x,b.z,b.y,wall);
 if(*cc==0xffffffffu)*cc=fire_light(c.x,c.z,c.y,wall);
 unsigned aa=*ca,bb=*cb,dd=*cc;
 setRGB0(p,aa>>16,(aa>>8)&255,aa&255);setRGB1(p,bb>>16,(bb>>8)&255,bb&255);setRGB2(p,dd>>16,(dd>>8)&255,dd&255);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);setUV3(p,u0,v0,u1,v1,u2,v2);p->tpage=tpage;p->clut=0;
 addPrim(db[active].ot+clamp(z+(ground_pass?500:0),1,OT_LEN-1),p);next+=sizeof(*p);g_trace.polys++;
}
static void fire_litquad(Pos a,Pos b,Pos c,Pos d,int mat,int wall){
 int u=mat*32,ul=u,ur=u+31,v=0,vr=63;
 if(wall){
  int segment=(a.z==b.z?a.x:a.z+240)/140,phase=segment&3;
  ul=u+phase*8;ur=ul+7;v=clamp(-a.y*63/730,0,63);vr=clamp(-c.y*63/730,0,63);
 }else{
  int phase=((a.z+240)/110)&3;v=phase*16;vr=v+15;
  if((a.x<0)^(phase&1)){ul=u+31;ur=u;}
 }
 unsigned ca=0xffffffffu,cb=0xffffffffu,cc=0xffffffffu,cd=0xffffffffu;
 fire_gttri(a,b,c,ul,v,ur,v,ul,vr,wall,&ca,&cb,&cc);fire_gttri(b,d,c,ur,v,ur,vr,ul,vr,wall,&cb,&cd,&cc);
}
// Local violet rounded growth, dark blue underside and purple cap.
// For the three existing raised collision rectangles, the top includes
// all four support corners. Scenic growths have no new collision.
static void fire_growth(int x,int z,int h,int rx,int rz){
 if(!coarse_visible(x,z,(rx>rz?rx:rz)+60))return;
 int sx=rx*4/5,sz=rz*4/5,supported=0;
 if(x==-190&&z==330){sx=95;sz=80;supported=1;}
 if(x==165&&z==1650){sx=105;sz=140;supported=1;}
 if(x==-300&&z==2500){sx=120;sz=120;supported=1;}
 Pos base[8],rim[8],top[8];static const short irregular[]={-5,8,2,-9,4,10,-4,1};
 for(int i=0;i<8;i++){
  int a=i*512,j=irregular[i];base[i]=(Pos){x+mul(rx*2/3+j,icos(a)),0,z+mul(rz*2/3+j,isin(a))};
  rim[i]=(Pos){x+mul(rx+j,icos(a)),h*2/3,z+mul(rz+j,isin(a))};
  if(supported){
   static const short dx[]={115,100,0,-100,-115,-100,0,100},dz[]={0,100,115,100,0,-100,-115,-100};
   top[i]=(Pos){x+sx*dx[i]/100,h,z+sz*dz[i]/100};
  }else top[i]=(Pos){x+mul(sx+j,icos(a)),h+(i%3-1)*4,z+mul(sz+j,isin(a))};
 }
 int old=cull_back;cull_back=1;
 for(int i=0;i<8;i++){int j=(i+1)&7;
  texture_shade=70+i*5;f_texquad(base[j],base[i],rim[j],rim[i],95,63,64,33);
  texture_shade=108+i*5;f_texquad(rim[j],rim[i],top[j],top[i],95,32,64,0);
  texture_shade=136;
  ttri((Pos){x,supported?h:h-8,z},top[j],top[i],80,14,80+mul(15,icos(j*512)),14+mul(14,isin(j*512)),80+mul(15,icos(i*512)),14+mul(14,isin(i*512)));
 }
 cull_back=old;texture_shade=128;
}
static void fire_hanging(int x,int z){
 // Irregular dark hanging silhouette visible in corridor.
 for(int i=0;i<8;i++){int y=-710+i*65,xx=x+mul(18,isin(i*550));moon_polyball(xx,y,z,20-i,0x151514,0x222020);
  if(i<7)box(xx,y,z,5,75,5,0x171811);}
}
static void fire_ring_draw(int x,int z,int rx,int rz){
 // Source C1228/1255/1287: wide irregular wood-ring motif, not a neon disc.
 // Visual only; ring contact region remains the existing local estimate.
 uint16_t old=tpage;tpage=fire_ring_page;texture_tint=0xb08e80;texture_shade=128;
 rx+=rx<200?60:75;rz+=rz<160?50:55;
 static const short scale[]={100,104,97,96,102,108,103,96,98,105,101,95,96,104,107,99};
 Pos ct={x,-3,z};
 for(int i=0;i<16;i++){
  int j=(i+1)&15,a=i*256,b=j*256;
  Pos p={x+mul(rx*scale[i]/100,icos(a)),-3,z+mul(rz*scale[i]/100,isin(a))};
  Pos q={x+mul(rx*scale[j]/100,icos(b)),-3,z+mul(rz*scale[j]/100,isin(b))};
  ttri(ct,p,q,32,32,32+mul(31,icos(a)),32+mul(31,isin(a)),32+mul(31,icos(b)),32+mul(31,isin(b)));
 }
 texture_tint=0;tpage=old;
}
/* C1230/1255: the later burn-ring motif extends over the chamber
 * floor, unlike the small first pad. Broad irregular outline follows
 * the existing corridor bounds; nothing new provides collision. */
static __attribute__((noinline)) void fire_late_ring_floor(void){
 static const short xz[16][2]={{508,0},{516,160},{468,286},{270,318},{0,324},{-260,308},{-482,290},{-515,168},{-508,0},{-516,-155},{-474,-310},{-250,-402},{0,-416},{250,-397},{490,-307},{515,-149}};
 uint16_t old=tpage;int oldpass=ground_pass;ground_pass=2;tpage=fire_ring_page;texture_tint=0xa98e80;texture_shade=128;
 Pos ct={0,-3,3550};
 for(int i=0;i<16;i++){
  int j=(i+1)&15;
  Pos p={xz[i][0],-3,3550+xz[i][1]},q={xz[j][0],-3,3550+xz[j][1]};
  int u=clamp(32+xz[i][0]*31/520,0,63),v=clamp(32+xz[i][1]*31/(xz[i][1]<0?420:325),0,63);
  int uu=clamp(32+xz[j][0]*31/520,0,63),vv=clamp(32+xz[j][1]*31/(xz[j][1]<0?420:325),0,63);
  Pos a={(ct.x+p.x)/2,-3,(ct.z+p.z)/2},b={(ct.x+q.x)/2,-3,(ct.z+q.z)/2};
  int au=(32+u)/2,av=(32+v)/2,bu=(32+uu)/2,bv=(32+vv)/2;
  ttri(ct,a,b,32,32,au,av,bu,bv);
  ttri(a,p,b,au,av,u,v,bu,bv);
  ttri(p,q,b,u,v,uu,vv,bu,bv);
 }
 texture_tint=0;tpage=old;ground_pass=oldpass;
}
static void fire_leaf_draw(void){
 // C1202–1204 broad folded green shell-like form with dark interior
 // and smaller pale basal leaflets. Identity and behavior unverified.
 int x=335,z=2810,y=-22;
 if(!coarse_visible(x,z,245))return;
 for(int i=0;i<3;i++){
  int a=i*1365+mul(24,isin(g_trace.frames*27+i*340));
  static const short radial[]={12,84,108,56},raise[]={-22,-92,-154,-205},width[]={16,64,59,27};
  Pos l[4],r[4],m[4];
  for(int j=0;j<4;j++){
   int cx=x+mul(radial[j],icos(a)),cz=z+mul(radial[j],isin(a)),yy=y+raise[j]+(i==1?j*5:0);
   l[j]=(Pos){cx+mul(width[j],isin(a)),yy,cz-mul(width[j],icos(a))};
   r[j]=(Pos){cx-mul(width[j],isin(a)),yy+7,cz+mul(width[j],icos(a))};
   m[j]=(Pos){cx+mul(j?18:0,icos(a)),yy-9,cz+mul(j?18:0,isin(a))};
  }
  // Folded panels with dark center and highlighted green edges.
  static const unsigned edge[]={0x39ae0f,0x198f08,0x4ab717};
  for(int j=0;j<3;j++){int k=j+1;
   sand_plant_gtri(l[j],l[k],m[j],edge[i],edge[i],0x041c06);sand_plant_gtri(m[j],l[k],m[k],0x041c06,edge[i],0x063207);
   sand_plant_gtri(m[j],m[k],r[j],0x063207,0x082607,0x247810);sand_plant_gtri(r[j],m[k],r[k],0x247810,0x082607,edge[i]);
  }
  Pos tip=m[3];tip.y+=5;tip.x-=mul(16,icos(a));tip.z-=mul(16,isin(a));
  tri(l[3],tip,m[3],0x52bd17);tri(tip,r[3],m[3],0x257d0d);
 }
 // Small lighter basal leaflets, preserve restrained observed-like sway.
 for(int i=0;i<5;i++){
  int a=i*819+mul(42,isin(g_trace.frames*27+i*340)),dx=mul(118,icos(a)),dz=mul(118,isin(a));
  Pos p={x,y-28,z},mid={x+dx/2,y-69,z+dz/2},tip={x+dx,y-30,z+dz};
  Pos l={mid.x+mul(32,isin(a)),mid.y+5,mid.z-mul(32,icos(a))},r={mid.x-mul(32,isin(a)),mid.y+5,mid.z+mul(32,icos(a))};
  tri(p,l,mid,0x60b619);tri(p,mid,r,0x285e0b);tri(l,tip,mid,0x79cb20);tri(mid,tip,r,0x2e870a);
 }
}
static void fire_puff_draw(void){
 if(!fire_puff)return;
 int t=35-fire_puff,y=-60-t*4;
 for(int i=0;i<6;i++){int a=i*683+t*34,r=8+t/2;moon_polyball(fire_puff_x+mul(r,icos(a)),y-i*11,fire_puff_z+mul(r,isin(a)),17+t/3,0xaab5a1,0x6a7462);}
}
static void fire_late_shapes(void){
 if(coarse_visible(-300,2500,250)){
  fire_growth(-300,2500,-110,150,155);
  fire_growth(-365,2430,-175,100,85);
  fire_growth(-275,2570,-165,105,85);
 }
 if(coarse_visible(220,2800,160))fire_growth(220,2770,-55,94,83);
 if(coarse_visible(-290,2910,160))fire_growth(-290,2910,-62,100,90);
 fire_leaf_draw();
 // Local triangular ledge at C1225, raised center is used for collision.
 if(coarse_visible(-200,3200,230)){
  Pos a={-360,-80,3090},b={-45,-80,3090},c={-70,-80,3310},d={-330,-80,3310},p={-190,70,3210};
  texture_shade=135;fire_quad(a,b,d,c,2);
  texture_shade=95;ttri(a,b,p,64,0,95,0,80,63);ttri(b,c,p,64,0,95,0,80,63);ttri(c,d,p,64,0,95,0,80,63);ttri(d,a,p,64,0,95,0,80,63);texture_shade=128;
 }
 if(coarse_visible(0,3550,420)){
  fire_late_ring_floor();fire_growth(-350,3520,-38,92,80);fire_growth(210,3690,-78,83,105);
  fire_hanging(60,3690);fire_hanging(-310,3400);
 }
 fire_puff_draw();
}
static void fire_overhead(int x,int y,int z,int r){
 // C1243: broad flattened violet lobes, dark blue ribbed underside.
 // Scenic only; exact hidden geometry and original placements unknown.
 Pos ring[4][8];static const short rad[]={63,94,100,72},yy[]={-70,-25,30,62};
 static const short irregular[]={-5,8,2,-9,4,10,-4,1};
 for(int j=0;j<4;j++)for(int i=0;i<8;i++){
  int a=i*512,r0=r*rad[j]/100+irregular[(i+(x<0?2:0))&7];
  ring[j][i]=(Pos){x+mul(r0*5/4,icos(a)),y+r*yy[j]/100,z+mul(r0,isin(a))};
 }
 Pos top={x-8,y-r*4/5,z},bottom={x,y+r*3/4,z};
 int old=cull_back;cull_back=1;
 for(int i=0;i<8;i++){int j=(i+1)&7;
  texture_shade=121+i*3;
  ttri(top,ring[0][j],ring[0][i],80,14,80+mul(15,icos(j*512)),14+mul(14,isin(j*512)),80+mul(15,icos(i*512)),14+mul(14,isin(i*512)));
  for(int k=0;k<3;k++){
   texture_shade=k==0?112+i*3:k==1?91+i*3:76+i*2;
   static const short uv[]={0,22,54,63};
   f_texquad(ring[k][i],ring[k][j],ring[k+1][i],ring[k+1][j],64,uv[k],95,uv[k+1]);
  }
  Pos a=ring[3][i],b=ring[3][j],m={(a.x*3+b.x)/4,(a.y*3+b.y)/4,(a.z*3+b.z)/4};
  tri(bottom,a,m,0x151d59);tri(bottom,m,b,i&1?0x0b1242:0x070b32);
 }
 cull_back=old;texture_shade=128;
}
static void fire_final_shapes(void){
 uint16_t old=tpage;tpage=fire_page;
 // Narrow upper passage and irregular overhead violet shapes observed C1236–1245.
 if(coarse_visible(0,4450,350)){
  fire_overhead(-166,-380,4445,114);fire_overhead(-15,-392,4430,128);fire_overhead(145,-395,4470,114);
  fire_overhead(-86,-488,4500,116);fire_overhead(86,-510,4510,118);
  Pos a={-360,-45,4040},b={-360,-45,4370},c={-490,-275,4070},d={-490,-290,4350};
  quad(a,b,c,d,0xffcf22);tri(c,d,(Pos){-390,-435,4210},0xffed65);
 }
 // Local lateral corridor from the large ring to bright polygon.
 if(player.z>3000){
  ground_pass=1;
  for(int x=520;x<FIRE_PORTAL_X;x+=100){int xx=clamp(x+100,520,FIRE_PORTAL_X);
   fire_litquad((Pos){x,0,FIRE_BRANCH_MIN},(Pos){xx,0,FIRE_BRANCH_MIN},(Pos){x,0,3490},(Pos){xx,0,3490},0,0);
   fire_litquad((Pos){x,0,3490},(Pos){xx,0,3490},(Pos){x,0,3610},(Pos){xx,0,3610},1,0);
   fire_litquad((Pos){x,0,3610},(Pos){xx,0,3610},(Pos){x,0,FIRE_BRANCH_MAX},(Pos){xx,0,FIRE_BRANCH_MAX},0,0);
  }
  ground_pass=0;
  for(int x=520;x<FIRE_PORTAL_X;x+=110){int xx=clamp(x+110,520,FIRE_PORTAL_X);
   for(int side=-1;side<=1;side+=2){int z=3550+side*180,z2=z+side*100;
    fire_litquad((Pos){x,0,z},(Pos){xx,0,z},(Pos){x,-160,z2},(Pos){xx,-160,z2},0,1);
    fire_litquad((Pos){x,-160,z2},(Pos){xx,-160,z2},(Pos){x,-590,z},(Pos){xx,-590,z},0,1);
   }
  }
  Pos center={FIRE_PORTAL_X,-245,3550},inner[8],rim[8];
  for(int i=0;i<8;i++){int a=i*512;inner[i]=(Pos){FIRE_PORTAL_X,-245+mul(263,icos(a)),3550+mul(197,isin(a))};rim[i]=(Pos){FIRE_PORTAL_X-9,-245+mul(340,icos(a)),3550+mul(260,isin(a))};}
  for(int i=0;i<8;i++){int j=(i+1)&7;tri(center,inner[i],inner[j],0xffe200);quad(inner[i],inner[j],rim[i],rim[j],0xfff45a);}
  fire_hanging(930,3425);
 }
 tpage=old;texture_shade=128;texture_tint=0;ground_pass=0;
}
// Independent uneven dark-track edge, continuous between strips. This
// is a visual material boundary on the same flat walkable surface.
static int fire_strip(int z,int side){
 int base=z<2080?180:200,amp=z<2080?43:91;
 int edge=base+mul(amp,isin(z*(z<2080?7:6)+side*180))+mul(17,isin(z*3+side*820));
 return clamp(edge,75,fire_halfwidth(z)-70);
}
static void fire_render(void){
 if(fire_portal==2){setRGB0(&db[active].draw,0,0,0);return;}
 setRGB0(&db[active].draw,fire_portal==1?255:3,fire_portal==1?224:1,fire_portal==1?0:6);tpage=fire_page;ground_pass=1;
 for(int z=-240;z<FIRE_END;){int zz=clamp(z+110,-240,FIRE_END);if(z<620&&zz>620)zz=620;if(z<1100&&zz>1100)zz=1100;if(z<2080&&zz>2080)zz=2080;if(z<2900&&zz>2900)zz=2900;if(z<3880&&zz>3880)zz=3880;if(z<FIRE_BRANCH_MIN&&zz>FIRE_BRANCH_MIN)zz=FIRE_BRANCH_MIN;if(z<FIRE_BRANCH_MAX&&zz>FIRE_BRANCH_MAX)zz=FIRE_BRANCH_MAX;
  int w=fire_halfwidth(z),ww=fire_halfwidth(zz-1);
  // Irregular burnt-red strip, warm surrounding bark.
  int x[5]={-w,-fire_strip(z,-1),0,fire_strip(z,1),w},xx[5]={-ww,-fire_strip(zz,-1),0,fire_strip(zz,1),ww};
  for(int i=0;i<4;i++){if(!coarse_visible((x[i]+x[i+1]+xx[i]+xx[i+1])/4,(z+zz)/2,260))continue;
   fire_litquad((Pos){x[i],0,z},(Pos){x[i+1],0,z},(Pos){xx[i],0,zz},(Pos){xx[i+1],0,zz},i==1||i==2?((z>=1200&&z<1600)||(z>=2670&&z<3100)?3:1):0,0);}
  z=zz;
 }
 // Concentric burnt-wood pad, slightly above floor to avoid overlap.
 ground_pass=0;fire_ring_draw(0,480,180,145);tpage=fire_page;
 // Rounded sloping inner walls, dark upper ceiling. Omit near camera wall section only.
 for(int z=-240;z<FIRE_END;){int zz=clamp(z+140,-240,FIRE_END);if(z<620&&zz>620)zz=620;if(z<1100&&zz>1100)zz=1100;if(z<2080&&zz>2080)zz=2080;if(z<2900&&zz>2900)zz=2900;if(z<3880&&zz>3880)zz=3880;if(z<FIRE_BRANCH_MIN&&zz>FIRE_BRANCH_MIN)zz=FIRE_BRANCH_MIN;if(z<FIRE_BRANCH_MAX&&zz>FIRE_BRANCH_MAX)zz=FIRE_BRANCH_MAX;
  int w=fire_halfwidth(z),ww=fire_halfwidth(zz-1);
  for(int side=-1;side<=1;side+=2){
   if(side>0&&z>=FIRE_BRANCH_MIN&&zz<=FIRE_BRANCH_MAX)continue;
   if(!coarse_visible(side*w,(z+zz)/2,280)|| (abs_i(camera_eye.x)>w-50&&side*camera_eye.x>0&&z<camera_eye.z+250))continue;
   Pos a={side*w,0,z},b={side*ww,0,zz},c={side*(w+150),-155,z},d={side*(ww+150),-155,zz};
   int mat=((z>=1150&&z<2080)||(z>=2580&&z<3150))&&side<0?3:0;fire_litquad(a,b,c,d,mat,1);
   Pos e={side*(w+100),-470,z},f={side*(ww+100),-470,zz};fire_litquad(c,d,e,f,mat,1);
   Pos g={side*(w-100),-730,z},h={side*(ww-100),-730,zz};fire_litquad(e,f,g,h,mat,1);
  }z=zz;
 }
 // Close the vertical side returns at the five existing collision-width
 // steps. Render-only: the walk boundary and center route are unchanged.
 static const short steps_z[]={620,1100,2080,2900,3880};
 for(int k=0;k<5;k++){
  int z=steps_z[k],w=fire_halfwidth(z-1),ww=fire_halfwidth(z);
  for(int side=-1;side<=1;side+=2){
   if(!coarse_visible(side*(w+ww)/2,z,260))continue;
   if(abs_i(camera_eye.x)>((w<ww?w:ww)-50)&&side*camera_eye.x>0&&z<camera_eye.z+250)continue;
   Pos a={side*w,0,z},b={side*ww,0,z},c={side*(w+150),-155,z},d={side*(ww+150),-155,z};
   int mat=((z>=1150&&z<2080)||(z>=2580&&z<3150))&&side<0?3:0;fire_litquad(a,b,c,d,mat,1);
   Pos e={side*(w+100),-470,z},f={side*(ww+100),-470,z};fire_litquad(c,d,e,f,mat,1);
   Pos g={side*(w-100),-730,z},h={side*(ww-100),-730,z};fire_litquad(e,f,g,h,mat,1);
  }
 }
 // Distinct yellow faceted side opening and red lit chamber wall (scenic only).
 if(player.z>=390&&coarse_visible(-330,800,230)){
  Pos a={-375,-70,650},b={-375,-70,930},c={-470,-300,680},d={-470,-310,910};
  quad(a,b,c,d,0xffd535);tri(c,d,(Pos){-390,-435,790},0xfff06a);
 }
 fire_growth(-190,330,-45,130,100);fire_growth(165,1650,-85,145,185);
 fire_growth(-350,1060,-110,95,115);fire_growth(335,1290,-120,105,125);
 fire_hanging(285,755);fire_hanging(-250,1130);if(player.z>=1650)fire_late_shapes();if(player.z>=2800)fire_final_shapes();
 for(int i=0;i<FIRE_GEMS;i++)if(!(fire_mask&(1u<<i)))moon_gem_draw(fire_gx[i],fire_gy[i],fire_gz[i],24,g_trace.frames*22,0xfff883,0xffd322,0xe6a004);
 if(fire_flash)moon_sparks(fire_gx[fire_last],fire_gy[fire_last],fire_gz[fire_last],fire_flash);
 int sy=fire_height(player.x,player.z)-2;Pos q={player.x,sy,player.z};
 for(int i=0;i<8;i++){int a=i*512,b=a+512;tri(q,(Pos){q.x+mul(35,icos(a)),sy,q.z+mul(23,isin(a))},(Pos){q.x+mul(35,icos(b)),sy,q.z+mul(23,isin(b))},0x291709);}
 // Warm/carmine local cast on the body; not a new game mechanic.
 unsigned al=fire_light(player.x,player.z,player.y-110,0);
 int ar=clamp(55+((al>>16)&255)/2,0,160),ag=clamp(50+((al>>8)&255)/2,0,150),ab=clamp(52+(al&255)/2,0,140);
 alice_draw_lit((ar<<16)|(ag<<8)|ab);day_health_hud();
}
