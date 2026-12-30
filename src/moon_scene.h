/* C 6/1/15 1481–1520: observed eclipse and first green/gold corridor.
 * Geometry, camera, timing, light positions and local connections estimated.
 * V1 N corroborates celestial motif only; its outdoor level is not used.
 */
#include "moon_textures.h"
#include "moon_platform_textures.h"
static uint16_t moon_page,moon_platform_page;
static unsigned moon_platform_mask,moon_platform_lands,moon_void_returns,moon_later_seen;
static Pos moon_safe;
static unsigned moon_epoch,moon_tick,moon_phase,moon_reached,moon_walls,moon_lands;
static unsigned moon_orb_state,moon_orb_tick,moon_orb_hits,moon_flash,moon_gold_seen,moon_gold_flash,moon_side_seen;
static int moon_orb_x,moon_orb_z;
enum {MOON_ORB_X=-1370,MOON_ORB_Z=825,MOON_GOLD_X=-1260,MOON_GOLD_Z=1570};
enum {MOON_GROUND=0,MOON_END=1320,MOON_VOID=9999};
static void moon_reset(void){
 player=(Pos){0,0,0};grounded=1;vy=0;yaw=0;alice_heading=0;alice_motion=0;steps=0;closeup=0;moon_zone=0;
 jump_age=peak=0;day_slash_timer=day_quake_timer=day_hurt_timer=day_riding=0;day_hp=5;
 day_damage=day_invuln=0;
 moon_orb_state=moon_orb_tick=moon_orb_hits=moon_flash=moon_gold_seen=moon_gold_flash=moon_side_seen=0;
 moon_orb_x=MOON_ORB_X;moon_orb_z=MOON_ORB_Z;
 moon_safe=player;moon_platform_mask=moon_platform_lands=moon_void_returns=moon_later_seen=0;
 moon_epoch=(unsigned)VSync(-1);moon_tick=0;moon_phase=1;moon_reached=moon_walls=moon_lands=0;
}
static void moon_load(void){
 RECT r={640,256,128,192};DrawSync(0);LoadImage(&r,(const uint32_t*)moon_atlas_tex);DrawSync(0);
 moon_page=getTPage(2,0,640,256);RECT p={768,256,128,64};LoadImage(&p,(const uint32_t*)moon_platform_tex);DrawSync(0);moon_platform_page=getTPage(2,0,768,256);day_alice_load();day_combat_load();moon_reset();
}
static int moon_old_floor(int x,int z){
 return (x>=-190&&x<=190&&z>=-340&&z<=900)||
        (x>=-1070&&x<=-190&&z>=535&&z<=900)||
        (x>=-1420&&x<=-1070&&z>=415&&z<=1025)||
        (x>=-1400&&x<=-1160&&z>=1025&&z<=2070)||
        (x>=-1420&&x<=-1140&&z>=2070&&z<=2370);
}
static int moon_platform_at(int x,int z){
 if(z>=2100&&z<=2370){
  if(x>=-1140&&x<=-650)return 1;
  if(x>=-500&&x<=-70)return 2;
  if(x>=60&&x<=430)return 3;
 }
 if(x>=430&&x<=970&&z>=2150&&z<=2370)return 4;
 return 0;
}
static int moon_height_at(int x,int z){
 int p=moon_platform_at(x,z);if(p)return p==1?0:p==2?-35:-55;
 return moon_old_floor(x,z)?0:MOON_VOID;
}
static int moon_gap(int x,int z){
 return z>=2100&&z<=2370&&((x>-650&&x<-500)||(x>-70&&x<60));
}
static void moon_encounter_step(void){
 if(day_hurt_timer)day_hurt_timer--;if(day_invuln)day_invuln--;
 if(moon_flash)moon_flash--;if(moon_gold_flash)moon_gold_flash--;
 // C 1522-1527: luminous orange/pale moving object and one visible HP loss.
 // Local motion/trigger here is a proxy, not a recovered enemy AI.
 if(!moon_orb_state&&player.x<-1120&&player.z<1010){moon_orb_state=1;moon_orb_tick=0;}
 if(moon_orb_state==1){
  if(++moon_orb_tick>16){
   int dx=player.x-moon_orb_x,dz=player.z-moon_orb_z;
   moon_orb_x+=clamp(dx,-4,4);moon_orb_z+=clamp(dz,-4,4);
   dx=player.x-moon_orb_x;dz=player.z-moon_orb_z;
   if(day_hp&&!day_invuln&&abs_i(player.y)<72&&dx*dx+dz*dz<64*64){
    day_hp--;day_damage++;day_hurt_timer=20;day_invuln=48;
    moon_orb_hits++;moon_flash=24;moon_orb_state=2;moon_orb_tick=0;
   }
   if(moon_orb_tick>175){moon_orb_state=2;moon_orb_tick=0;}
  }
 }else if(moon_orb_state==2){
  if(++moon_orb_tick<34){
   moon_orb_x+=clamp(MOON_ORB_X-moon_orb_x,-6,6);
   moon_orb_z+=clamp(470-moon_orb_z,-7,7);
  }
  else moon_orb_state=3; // resting near wall, visible orange form in C
 }
 if(player.z>1080)moon_side_seen=1;
 int dx=player.x-MOON_GOLD_X,dz=player.z-MOON_GOLD_Z;
 if(!moon_gold_seen&&abs_i(player.y)<90&&dx*dx+dz*dz<62*62){moon_gold_seen=1;moon_gold_flash=22;}
}
static void moon_step(unsigned keys,unsigned pressed){
 if(pressed&PAD_START){moon_reset();return;}
 if(moon_phase){
  moon_tick=clamp((int)((unsigned)VSync(-1)-moon_epoch),0,MOON_END);
  if(moon_tick>=MOON_END){moon_phase=0;return;}
  moon_phase=moon_tick<280?1:moon_tick<540?2:moon_tick<740?3:moon_tick<860?4:5;
  return;
 }
 if(day_slash_timer)day_slash_timer--;if(day_quake_timer)day_quake_timer--;
 if(pressed&PAD_SQUARE)day_slash_timer=16;if(pressed&PAD_CIRCLE)day_quake_timer=22;
 if(pressed&PAD_SELECT)closeup^=1;
 // Local corridor-camera axis follows the bend, not an asserted original control scheme.
 if(keys&PAD_L1)yaw=(yaw-32)&4095;if(keys&PAD_R1)yaw=(yaw+32)&4095;
 int dx=!!(keys&PAD_RIGHT)-!!(keys&PAD_LEFT),dz=!!(keys&PAD_UP)-!!(keys&PAD_DOWN);
 int nx=player.x+mul(icos(yaw),dx*10)+mul(isin(yaw),dz*10),nz=player.z-mul(isin(yaw),dx*10)+mul(icos(yaw),dz*10);
 int nh=moon_height_at(nx,nz);
 if((nh!=MOON_VOID&&(!grounded||abs_i(nh-player.y)<=22))||(!grounded&&moon_gap(nx,nz))){player.x=nx;player.z=nz;if(grounded)player.y=nh;}
 else if(dx||dz){moon_walls++;g_trace.collisions++;}
 alice_motion=!!(dx||dz);if(alice_motion){steps++;int a=dz>0?(dx>0?512:dx<0?3584:0):dz<0?(dx>0?1536:dx<0?2560:2048):dx>0?1024:3072;alice_heading=(a+yaw)&4095;}
 if(!moon_zone&&player.x<-240){moon_zone=1;yaw=3072;}
 if(moon_zone&&moon_zone<4&&player.x>-190){moon_zone=0;yaw=0;}
 if(player.x>-1080&&player.z>=2090&&player.z<=2390){if(moon_zone!=4)yaw=1024;moon_zone=4;}
 else if(player.z>1080&&player.x<-1120){if(moon_zone!=3)yaw=0;moon_zone=3;}
 else if(player.x<-1120){moon_reached=1;if(moon_zone==3)yaw=3072;moon_zone=2;}
 else if(moon_zone==2)moon_zone=1;
 if((pressed&PAD_CROSS)&&grounded){grounded=0;vy=-19;jump_age=0;g_trace.jumps++;}
 if(!grounded){
  player.y+=vy;vy+=2;jump_age++;if(-player.y>peak)peak=-player.y;
  int h=moon_height_at(player.x,player.z);
  if(h!=MOON_VOID&&player.y>=h&&vy>0){player.y=h;vy=0;grounded=1;moon_lands++;g_trace.landings++;if(moon_platform_at(player.x,player.z)>=2)moon_platform_lands++;}
  else if(player.y>260){player=moon_safe;vy=0;grounded=1;moon_void_returns++;} // local safety, original failure behavior unknown
 }
 if(grounded){int p=moon_platform_at(player.x,player.z);if(p)moon_platform_mask|=1u<<(p-1);if(p==4)moon_later_seen=1;moon_safe=player;}
 moon_encounter_step();
}
static void moon_sprite(int x,int y,int w,int h,int u,int v,int r,int g,int b,int z){
 if(next+sizeof(POLY_FT4)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_FT4*p=(POLY_FT4*)next;setPolyFT4(p);setRGB0(p,r,g,b);
 setXY4(p,x,y,x+w,y,x,y+h,x+w,y+h);setUV4(p,u,v,u+63,v,u,v+63,u+63,v+63);
 p->tpage=moon_page;p->clut=0;addPrim(db[active].ot+z,p);next+=sizeof(*p);
}
static void moon_celestial(void){
 unsigned t=moon_tick;if(moon_phase==5)return;
 int fade=t>740?clamp((860-(int)t)*128/120,0,128):128;
 // Native cloud panels move past the orbital disks; approximate time calibration.
 int cloudshade=t<120?50+t*78/120:clamp(128-((int)t-360)/5,45,128);
 if(t<740){
  int d=(int)t/12;
  moon_sprite(-50+d/2, -68+d/3,200,125,64,64,cloudshade,cloudshade,cloudshade,960);
  moon_sprite(126+d/3, -96+d/2,200,145,64,64,cloudshade,cloudshade,cloudshade,959);
  moon_sprite(-75+d/2, 135-d/5,218,122,64,64,cloudshade,cloudshade,cloudshade,958);
  moon_sprite(115-d/3, 145-d/7,230,123,64,64,cloudshade,cloudshade,cloudshade,957);
 }
 if(t>=280&&t<860){
  int p=clamp(((int)t-280)*4096/340,0,4096);
  int mx=252-mul(92,p),my=55+mul(45,p);
  int sm=clamp(26+((int)t-330)*30/300,26,56),mm=clamp(42+((int)t-380)*29/300,42,71);
  if(t>=360&&t<740){
   int sx=160,sy=55+mul(45,p),r=sm*2;
   if(t>600)r=clamp(112+((int)t-600)/2,112,150);
   moon_sprite(sx-r/2,sy-r/2,r,r,0,128,fade,fade,fade,300);
  }
  if(t>=540&&t<740){mx=160+clamp(620-(int)t,0,80)/4;my=100;}
  if(t>=740){mx=160;my=100;mm=clamp(71-((int)t-740)/3,22,71);}
  int r=t>=540&&t<740?fade*108/128:fade,g=t>=540&&t<740?fade*170/128:fade,b=t>=540&&t<740?fade*52/128:fade;
  moon_sprite(mx-mm/2,my-mm/2,mm,mm,64,128,r,g,b,200);
 }
 day_health_hud();
}
static unsigned moon_lighting(int x,int z){
 static const short lx[]={0,-280,-1300,-1270,705},lz[]={30,750,740,2270,2240};
 static const unsigned cols[]={0xd9d05d,0x68bf75,0xffd96a,0x86e576,0x4a9d48};
 int cr=19,cg=36,cb=28;
 for(int i=0;i<5;i++){
  int dist=abs_i(x-lx[i])+abs_i(z-lz[i]);
  int v=clamp(550-dist,0,550);
  unsigned q=cols[i];int r=19+((q>>16)&255)*v/550,g=36+((q>>8)&255)*v/550,b=28+(q&255)*v/550;
  if(r>cr)cr=r;if(g>cg)cg=g;if(b>cb)cb=b;
 }
 return (clamp(cr,0,255)<<16)|(clamp(cg,0,255)<<8)|clamp(cb,0,255);
}
static void moon_floor_y(int x0,int z0,int x1,int z1,int h){
 ground_pass=1;
 for(int z=z0;z<z1;z+=160)for(int x=x0;x<x1;x+=160){
  int xx=clamp(x+160,x0,x1),zz=clamp(z+160,z0,z1);
  if(!coarse_visible((x+xx)/2,(z+zz)/2,130))continue;
  texture_tint=moon_lighting((x+xx)/2,(z+zz)/2);
  f_texquad((Pos){x,h,z},(Pos){xx,h,z},(Pos){x,h,zz},(Pos){xx,h,zz},0,64,63,127);
 }
 ground_pass=0;
}
static void moon_floor(int x0,int z0,int x1,int z1){moon_floor_y(x0,z0,x1,z1,0);}
static void moon_wall_y(int x0,int z0,int x1,int z1,int h){
 int len=abs_i(x1-x0)+abs_i(z1-z0);if(!len)return;
 for(int k=0;k<len;k+=160){
  int b=clamp(k+160,0,len),x=x0+(x1-x0)*k/len,z=z0+(z1-z0)*k/len,xx=x0+(x1-x0)*b/len,zz=z0+(z1-z0)*b/len;
  if(!coarse_visible((x+xx)/2,(z+zz)/2,200))continue;
  texture_tint=moon_lighting((x+xx)/2,(z+zz)/2);
  f_texquad((Pos){x,h-104,z},(Pos){xx,h-104,zz},(Pos){x,h,z},(Pos){xx,h,zz},64,0,127,63);
  f_texquad((Pos){x,h-385,z},(Pos){xx,h-385,zz},(Pos){x,h-104,z},(Pos){xx,h-104,zz},0,0,63,63);
  // A thin carved band bead, slightly inset from the wall face.
  quad((Pos){x,h-108,z},(Pos){xx,h-108,zz},(Pos){x,h-115,z},(Pos){xx,h-115,zz},tint(texture_tint,150));
 }
}
static void moon_wall(int x0,int z0,int x1,int z1){moon_wall_y(x0,z0,x1,z1,0);}
static void moon_chain(void){
 // Alternating metal link rings suspended near the illuminated bend.
 for(int i=0;i<7;i++){
  int cy=-365+i*46,cx=-190-i*6,cz=650+i*7;
  for(int j=0;j<8;j++){
   int a=j*512,b=((j+1)&7)*512,ro=24,ri=16;
   Pos p={cx+(!(i&1)?mul(ro,icos(a)):0),cy+mul(ro,isin(a)),cz+((i&1)?mul(ro,icos(a)):0)};
   Pos q={cx+(!(i&1)?mul(ro,icos(b)):0),cy+mul(ro,isin(b)),cz+((i&1)?mul(ro,icos(b)):0)};
   Pos r={cx+(!(i&1)?mul(ri,icos(a)):0),cy+mul(ri,isin(a)),cz+((i&1)?mul(ri,icos(a)):0)};
   Pos s={cx+(!(i&1)?mul(ri,icos(b)):0),cy+mul(ri,isin(b)),cz+((i&1)?mul(ri,icos(b)):0)};
   quad(p,q,r,s,(j&1)?0x38493b:0x151f19);
  }
 }
}
static void moon_sconce(int x,int z,int green){
 box(x,-65,z,15,43,15,0x796b3e);
 int f=mul(8,isin(g_trace.frames*320));
 Pos a={x,-104,z},b={x-19,-138,z},c={x+19,-138,z},top={x+f,-192,z};
 tri(a,b,c,green?0x5ca640:0xb97826);tri(b,c,top,green?0x9fe068:0xffe26e);
 tri((Pos){x-12,-129,z+12},(Pos){x+12,-129,z+12},(Pos){x+f,-174,z+5},0xfff991);
}
static void moon_relief(int x,int z,int green,int axis){
 // Repeated gold/green raised ornament in C 1522 and 1540 (identity uncertain).
 unsigned dark=green?0x28583b:0x66551b, gold=green?0x9bd06f:0xd9b448, hi=green?0xc0e794:0xffe98a;
 // plane along z if axis=0, x if axis=1; modelling independent of footage pixels.
 for(int i=0;i<3;i++){
  int yy=-168-i*46;
  if(!axis){box(x,yy,z,9,38,58-i*11,dark);box(x+7,yy-5,z,10,26,46-i*9,gold);}
  else{box(x,yy,z,58-i*11,38,9,dark);box(x,yy-5,z-7,46-i*9,26,10,gold);}
 }
 for(int j=-1;j<=1;j+=2)for(int i=0;i<4;i++){
  int a=56+i*8,y=-130-i*42;
  if(!axis)box(x+8,y,z+j*a,12,16,24,hi);else box(x+j*a,y,z-8,24,16,12,hi);
 }
}
static void moon_polyball(int x,int y,int z,int r,unsigned a,unsigned b){
 Pos up={x,y-r,z},dn={x,y+r,z};Pos ring[8];
 for(int i=0;i<8;i++)ring[i]=(Pos){x+mul(r,icos(i*512)),y,z+mul(r,isin(i*512))};
 for(int i=0;i<8;i++){tri(up,ring[i],ring[(i+1)&7],i&1?a:b);tri(dn,ring[(i+1)&7],ring[i],tint(i&1?a:b,177));}
}
static void moon_sparks(int x,int y,int z,int t){
 for(int i=0;i<12;i++){
  int a=i*341+t*62,r=55+(24-t)*3,dx=mul(r,icos(a)),dz=mul(r,isin(a)),yy=y+mul(r,isin(a*2));
  Pos q={x+dx,yy,z+dz},u={q.x-14,q.y+15,q.z-4},v={q.x+15,q.y+11,q.z+4},w={q.x,q.y-22,q.z};
  tri(u,v,w,i&1?0xffe424:0xffffb1);
 }
}
static void moon_encounter_draw(void){
 if(coarse_visible(MOON_ORB_X,MOON_ORB_Z,260)||coarse_visible(moon_orb_x,moon_orb_z,180)){
  int y=moon_orb_state==3?-36:-73+mul(12,isin(g_trace.frames*180));
  moon_polyball(moon_orb_x,y,moon_orb_z,31,0xec5620,0xffb33e);
  if(moon_orb_state!=3){
   moon_polyball(moon_orb_x+8,y-7,moon_orb_z-5,20,0xffde55,0xfff6b8);
   for(int i=0;i<6;i++){int a=i*683+g_trace.frames*80;Pos p={moon_orb_x+mul(28,icos(a)),y+mul(28,isin(a)),moon_orb_z};tri(p,(Pos){p.x+mul(21,icos(a)),p.y+mul(21,isin(a)),p.z+5},(Pos){moon_orb_x,y,moon_orb_z+14},i&1?0xff9020:0xfff284);}
  }
 }
 if(moon_flash)moon_sparks(player.x,-95,player.z,moon_flash);
 if(!moon_gold_seen&&coarse_visible(MOON_GOLD_X,MOON_GOLD_Z,170))moon_polyball(MOON_GOLD_X,-85+mul(8,isin(g_trace.frames*120)),MOON_GOLD_Z,18,0xffda28,0xffee8a);
 if(moon_gold_flash)moon_sparks(MOON_GOLD_X,-85,MOON_GOLD_Z,moon_gold_flash);
}
static void moon_ruin_torch(int x,int h,int z){
 box(x,h,z,22,32,22,0x3c5640);box(x,h-32,z,15,20,15,0x55482c);
 int f=mul(8,isin(g_trace.frames*220+x)),q=mul(10,icos(g_trace.frames*173+z));
 for(int i=0;i<5;i++){
  int a=i*819;int dx=mul(15,icos(a)),dz=mul(15,isin(a));
  Pos b={x+dx,h-50,z+dz},c={x+mul(18,icos(a+1024)),h-66,z+mul(18,isin(a+1024))},t={x+f+dx/3,h-137-q-i*3,z+dz/3};
  tri(b,c,t,i&1?0xf9a021:0xffe26b);
  tri((Pos){x+dx/2,h-57,z+dz/2},(Pos){x-dx/2,h-63,z-dz/2},(Pos){x+f,h-106-q,z},0xffffbb);
 }
}
static void moon_ruin_platform(int x0,int x1,int h){
 const int z0=2070,z1=2410;
 uint16_t old=tpage;tpage=moon_platform_page;
 for(int x=x0;x<x1;x+=120)for(int z=z0;z<z1;z+=120){
  int xx=clamp(x+120,x0,x1),zz=clamp(z+120,z0,z1);
  if(!coarse_visible((x+xx)/2,(z+zz)/2,155))continue;
  texture_tint=0x78966d;ground_pass=1;
  f_texquad((Pos){x,h,z},(Pos){xx,h,z},(Pos){x,h,zz},(Pos){xx,h,zz},0,0,63,63);
  ground_pass=0;
 }
 texture_tint=0x605641;for(int z=z0;z<z1;z+=110){
  int zz=clamp(z+110,z0,z1);
  f_texquad((Pos){x0,h,z},(Pos){x0,h,zz},(Pos){x0,h+155,z},(Pos){x0,h+155,zz},64,0,127,63);
  f_texquad((Pos){x1,h,z},(Pos){x1,h,zz},(Pos){x1,h+155,z},(Pos){x1,h+155,zz},64,0,127,63);
 }
 for(int x=x0;x<x1;x+=120){
  int xx=clamp(x+120,x0,x1);
  f_texquad((Pos){x,h,z1},(Pos){xx,h,z1},(Pos){x,h+155,z1},(Pos){xx,h+155,z1},64,0,127,63);
  f_texquad((Pos){x,h,z0},(Pos){xx,h,z0},(Pos){x,h+155,z0},(Pos){xx,h+155,z0},64,0,127,63);
 }
 texture_tint=0;tpage=old;
 // Timber braces are modeled on the side faces, not a flat copied image.
 for(int x=x0;x+130<x1;x+=170){
  int xx=x+130;quad((Pos){x,h+133,z0-1},(Pos){x+17,h+143,z0-1},(Pos){xx-15,h+5,z0-1},(Pos){xx,h+15,z0-1},0x392b1d);
  quad((Pos){x,h+133,z1+1},(Pos){x+17,h+143,z1+1},(Pos){xx-15,h+5,z1+1},(Pos){xx,h+15,z1+1},0x392b1d);
 }
}
static void moon_ruin_pillar(int x,int h,int z){
 box(x,h,z,45,52,45,0x3a5741);
 box(x,h-52,z,30,185,30,0x31543b);
 box(x,h-237,z,38,26,38,0x476d50);
 // spiral lower relief on independent native textured quad.
 uint16_t old=tpage;tpage=moon_page;texture_tint=0x567d64;
 f_texquad((Pos){x-44,h-50,z-46},(Pos){x+44,h-50,z-46},(Pos){x-44,h,z-46},(Pos){x+44,h,z-46},64,0,127,63);
 tpage=old;texture_tint=0;
}
static void moon_ruin_route(void){
 if(player.z<1470)return;
 moon_ruin_platform(-1110,-650,0);moon_ruin_platform(-500,-70,-35);moon_ruin_platform(60,430,-55);
 uint16_t old=tpage;tpage=moon_page;
 moon_floor_y(430,2110,1020,2410,-55);
 moon_wall_y(430,2110,1020,2110,-55);moon_wall_y(430,2410,1020,2410,-55);moon_wall_y(1020,2110,1020,2410,-55);
 texture_tint=0;tpage=old;
 moon_ruin_pillar(-930,0,2435);moon_ruin_pillar(-270,-35,2435);moon_ruin_pillar(205,-55,2045);
 moon_ruin_torch(-715,0,2090);moon_ruin_torch(-450,-35,2390);moon_ruin_torch(-115,-35,2090);moon_ruin_torch(340,-55,2390);moon_relief(999,2240,1,0);
 // Timber rail glimpses are decorative at the extreme margins.
 box(-275,-72,2396,190,12,10,0x5c4027);box(245,-94,2084,160,12,10,0x5c4027);
}
static void moon_corridor(void){
 uint16_t old=tpage;tpage=moon_page;cull_back=0;
 moon_floor(-240,-600,240,960);moon_floor(-1120,480,-240,960);moon_floor(-1480,360,-1120,1080);moon_floor(-1450,1080,-1110,2420);
 moon_wall(240,-600,240,960);moon_wall(-240,-600,-240,480);moon_wall(-240,-600,240,-600);
 moon_wall(-1120,960,240,960);moon_wall(-1120,480,-240,480);
 moon_wall(-1480,360,-1120,360);moon_wall(-1480,1080,-1450,1080);moon_wall(-1110,1080,-1120,1080);moon_wall(-1480,360,-1480,1080);
 moon_wall(-1450,1080,-1450,2070);if(moon_zone!=4){moon_wall(-1450,2070,-1450,2420);moon_wall(-1450,2420,-1110,2420);}moon_wall(-1110,1080,-1110,2070);
 moon_wall(-1120,360,-1120,480);moon_wall(-1120,960,-1120,1080);
 // Chamber ceiling closes the room above the wall relief, like C.
 if(moon_zone>=2){texture_tint=0x5c6329;for(int x=-1480;x<-1120;x+=180)for(int z=360;z<1080;z+=180)
 f_texquad((Pos){x,-385,z},(Pos){x+180,-385,z},(Pos){x,-385,z+180},(Pos){x+180,-385,z+180},0,64,63,127);}
 texture_tint=0;tpage=old;moon_chain();
 moon_relief(-1465,700,0,0);moon_relief(-1280,2405,1,1);moon_encounter_draw();moon_ruin_route();
 moon_sconce(214,60,0);moon_sconce(-290,938,1);moon_sconce(-1430,740,0);
 // Dark grounding shadow, only above a solid landing surface.
 int sh=moon_height_at(player.x,player.z);
 if(sh!=MOON_VOID)for(int i=0;i<8;i++){int a=i*512,b=(i+1)*512;tri((Pos){player.x,sh-2,player.z},(Pos){player.x+mul(30,icos(a)),sh-2,player.z+mul(25,isin(a))},(Pos){player.x+mul(30,icos(b)),sh-2,player.z+mul(25,isin(b))},0x101911);}
 alice_draw();day_health_hud();
}
static void moon_render(void){setRGB0(&db[active].draw,0,0,0);if(moon_phase)moon_celestial();else moon_corridor();}
