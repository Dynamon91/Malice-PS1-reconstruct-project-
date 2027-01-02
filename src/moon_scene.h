/* C 6/1/15 1481–1520: observed eclipse and first green/gold corridor.
 * Geometry, camera, timing, light positions and local connections estimated.
 * V1 N corroborates celestial motif only; its outdoor level is not used.
 */
#include "moon_textures.h"
#include "moon_platform_textures.h"
#include "moon_chamber_texture.h"
#include "moon_relief_texture.h"
#include "moon_final_wall_texture.h"
#include "moon_pillar_texture.h"
static uint16_t moon_page,moon_platform_page,moon_chamber_page,moon_relief_page;
static unsigned moon_final_seen,moon_gem_mask,moon_gem_flash,moon_gem_last,moon_purple_seen,moon_purple_jumps,moon_sweep_tick,moon_end_state,moon_end_tick;
enum {MOON_GEMS=8,MOON_PINK_X=1260,MOON_PINK_Z=2010,MOON_HAZARD_X=1620,MOON_HAZARD_Z=2250};
static const short moon_gem_x[MOON_GEMS]={760,850,940,1120,1200,1360,1530,1630};
static const short moon_gem_z[MOON_GEMS]={2240,2240,2240,2240,2080,2040,2070,2390};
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
 moon_final_seen=moon_gem_mask=moon_gem_flash=moon_gem_last=moon_purple_seen=moon_purple_jumps=moon_sweep_tick=moon_end_state=moon_end_tick=0;
 moon_safe=player;moon_platform_mask=moon_platform_lands=moon_void_returns=moon_later_seen=0;
 moon_epoch=(unsigned)VSync(-1);moon_tick=0;moon_phase=1;moon_reached=moon_walls=moon_lands=0;
}
static void moon_load(void){
 RECT r0={640,256,128,64},r1={640,320,128,64},r2={640,384,128,64};
 dialog_upload_indexed(&r0,(IndexedTexture)INDEXED_TEXTURE(moon_atlas_stone));
 dialog_upload_indexed(&r1,(IndexedTexture)INDEXED_TEXTURE(moon_atlas_cloud));
 dialog_upload(&r2,(PackedTexture)PACKED_TEXTURE(moon_atlas_celestial_rle));
 moon_page=getTPage(2,0,640,256);RECT p={768,256,128,64};LoadImage(&p,(const uint32_t*)moon_platform_tex);DrawSync(0);moon_platform_page=getTPage(2,0,768,256);RECT q={896,256,64,64};LoadImage(&q,(const uint32_t*)moon_chamber_tex);DrawSync(0);moon_chamber_page=getTPage(2,0,896,256);RECT r={960,256,64,64};LoadImage(&r,(const uint32_t*)moon_relief_pink_tex);DrawSync(0);moon_relief_page=getTPage(2,0,960,256);RECT wall={768,320,64,64};LoadImage(&wall,(const uint32_t*)moon_final_wall_tex);DrawSync(0);RECT pillar={832,320,64,64};LoadImage(&pillar,(const uint32_t*)moon_pillar_tex);DrawSync(0);day_alice_load();day_combat_load();moon_reset();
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
 if(x>=970&&x<=1100&&z>=2150&&z<=2290)return 5;
 if(x>=1100&&x<=1720&&z>=1950&&z<=2560){
  int dx=x-1370,dz=z-2240,ex=x-1550,ez=z-2520;
  /* Final chamber: allow clearance for the actor body, not only its root. */
  if(dx*dx+dz*dz<160*160||ex*ex+ez*ez<145*145)return 0;
  return 5;
 }
 return 0;
}
static int moon_height_at(int x,int z){
 int p=moon_platform_at(x,z);if(p)return p==1?0:p==2?-35:-55;
 return moon_old_floor(x,z)?0:MOON_VOID;
}
static int moon_gap(int x,int z){
 return z>=2100&&z<=2370&&((x>-650&&x<-500)||(x>-70&&x<60));
}
static void moon_final_step(void){
 if(moon_gem_flash)moon_gem_flash--;
 for(int i=0;i<MOON_GEMS;i++)if(!(moon_gem_mask&(1u<<i))){
  int dx=player.x-moon_gem_x[i],dz=player.z-moon_gem_z[i];
  if(dx*dx+dz*dz<54*54&&abs_i(player.y+55)<86){moon_gem_mask|=1u<<i;moon_gem_last=i;moon_gem_flash=24;}
 }
 if(player.x>1090&&player.z>=1950&&player.z<=2560){
  moon_final_seen=1;moon_sweep_tick=(moon_sweep_tick+1)%144;
  int dx=player.x-MOON_PINK_X,dz=player.z-MOON_PINK_Z;
  if(dx*dx+dz*dz<94*94)moon_purple_seen=1;
  dx=player.x-MOON_HAZARD_X;dz=player.z-MOON_HAZARD_Z;
  // C 1630.6→1630.8: health 4/5 to 0/5 beside the orange object.
  // Local contact trigger is provisional, not recovered original damage rules.
  if(day_hp&&dx*dx+dz*dz<76*76&&abs_i(player.y+55)<75){
   day_damage+=day_hp;day_hp=0;day_hurt_timer=60;day_invuln=60;
   moon_end_state=1;moon_end_tick=0;alice_motion=0;vy=0;grounded=1;
  }
 }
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
 if(moon_end_state){if(moon_end_state==1){moon_end_tick++;if(day_hurt_timer)day_hurt_timer--;if(moon_end_tick>=62)moon_end_state=2;}return;}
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
 int oldx=player.x,oldz=player.z;
 int nx=player.x+mul(icos(yaw),dx*10)+mul(isin(yaw),dz*10),nz=player.z-mul(isin(yaw),dx*10)+mul(icos(yaw),dz*10);
 int nh=moon_height_at(nx,nz);
 if((nh!=MOON_VOID&&(!grounded||abs_i(nh-player.y)<=22))||(!grounded&&moon_gap(nx,nz))){player.x=nx;player.z=nz;if(grounded)player.y=nh;}
 else if(dx||dz){moon_walls++;g_trace.collisions++;}
 // Motion follows accepted displacement while grounded, but intended
 // facing and directional airborne poses are retained.
 int moved=player.x!=oldx||player.z!=oldz;
 alice_motion=!!(dx||dz)&&(!grounded||moved||(pressed&PAD_CROSS));
 if(dx||dz){if(alice_motion)steps++;int a=dz>0?(dx>0?512:dx<0?3584:0):dz<0?(dx>0?1536:dx<0?2560:2048):dx>0?1024:3072;alice_heading=(a+yaw)&4095;}
 if(!moon_zone&&player.x<-240){moon_zone=1;yaw=3072;}
 if(moon_zone&&moon_zone<4&&player.x>-190){moon_zone=0;yaw=0;}
 if(player.x>1090&&player.z>=1950&&player.z<=2560){if(moon_zone!=5)yaw=1024;moon_zone=5;}
 else if(player.x>-1080&&player.z>=2090&&player.z<=2390){if(moon_zone!=4)yaw=1024;moon_zone=4;}
 else if(player.z>1080&&player.x<-1120){if(moon_zone!=3)yaw=0;moon_zone=3;}
 else if(player.x<-1120){moon_reached=1;if(moon_zone==3)yaw=3072;moon_zone=2;}
 else if(moon_zone==2)moon_zone=1;
 if((pressed&PAD_CROSS)&&grounded){grounded=0;vy=-19;jump_age=0;g_trace.jumps++;if(moon_zone==5&&abs_i(player.x-MOON_PINK_X)<90&&abs_i(player.z-MOON_PINK_Z)<90)moon_purple_jumps++;}
 if(!grounded){
  player.y+=vy;vy+=2;jump_age++;if(-player.y>peak)peak=-player.y;
  int h=moon_height_at(player.x,player.z);
  if(h!=MOON_VOID&&player.y>=h&&vy>0){player.y=h;vy=0;grounded=1;moon_lands++;g_trace.landings++;if(moon_platform_at(player.x,player.z)>=2)moon_platform_lands++;}
  else if(player.y>260){player=moon_safe;vy=0;grounded=1;moon_void_returns++;} // local safety, original failure behavior unknown
 }
 if(grounded){int p=moon_platform_at(player.x,player.z);if(p)moon_platform_mask|=1u<<(p-1);if(p==4)moon_later_seen=1;moon_safe=player;}
 moon_encounter_step();moon_final_step();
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
 int cloudshade=t<280?clamp(52+(int)t/6,52,94):t<540?145:clamp(125-((int)t-540)/3,72,125);
 if(t<740){
  int d=(int)t;
  int top=clamp(128-((int)t-180)*128/210,0,128);
  int bottom=clamp(128-((int)t-440)*40/210,72,128);
  if(top>2){
   int top_light=cloudshade*top/128;
   moon_sprite(-50+d/15,-62-d/8,206,132,64,64,top_light,top_light*3/2,top_light*3/2,960);
   moon_sprite(188+d/12,-45-d/12,152,112,64,64,top_light,top_light*3/2,top_light*3/2,959);
  }
  int low_light=cloudshade*bottom/128;
  int right_light=low_light*clamp(128-(d-500),25,128)/128;
  moon_sprite(-83+d/9,133-d/19-clamp((d-230)/12,0,18)+clamp((d-440)/3,0,70),205,154,64,64,low_light,low_light,low_light,958);
  moon_sprite(190+d/16,157+d/20,181,125,64,64,right_light,right_light,right_light,957);
 }
 if(t>=280&&t<860){
  int p=clamp(((int)t-280)*4096/340,0,4096);
  int mx=252-mul(92,p),my=55+mul(45,p);
  int sm=clamp(26+((int)t-330)*30/300,26,56),mm=clamp(42+((int)t-380)*29/300,42,71);
  if(t>=360&&t<740){
   int sx=150,sy=55+mul(45,p),r=sm*2;
   if(t>600)r=clamp(112+((int)t-600)/2,112,150);
   moon_sprite(sx-r/2,sy-r/2,r,r,0,128,fade,fade,fade,300);
  }
  if(t>=540&&t<740){mx=166+clamp(620-(int)t,0,80)/4;my=102;}
  if(t>=740){mx=160;my=100;mm=clamp(71-((int)t-740)/3,22,71);}
  int r=t>=540&&t<740?fade*190/128:fade,g=t>=540&&t<740?fade*170/128:fade,b=t>=540&&t<740?fade*50/128:fade;
  moon_sprite(mx-mm/2,my-mm/2,mm,mm,64,128,r,g,b,200);
 }
 day_health_hud();
}
#include "moon_light_field.h"
static unsigned moon_lerp_light(unsigned a,unsigned b,int t){
 int r=(((a>>16)&255)*(MOON_LSTEP-t)+((b>>16)&255)*t)/MOON_LSTEP;
 int g=(((a>>8)&255)*(MOON_LSTEP-t)+((b>>8)&255)*t)/MOON_LSTEP;
 int c=((a&255)*(MOON_LSTEP-t)+(b&255)*t)/MOON_LSTEP;
 return (r<<16)|(g<<8)|c;
}
static unsigned moon_lighting(int x,int z){
 x=clamp(x-MOON_LX0,0,(MOON_LNX-1)*MOON_LSTEP-1);
 z=clamp(z-MOON_LZ0,0,(MOON_LNZ-1)*MOON_LSTEP-1);
 int ix=x/MOON_LSTEP,iz=z/MOON_LSTEP,fx=x%MOON_LSTEP,fz=z%MOON_LSTEP;
 const unsigned int *a=&moon_local_light[iz*MOON_LNX+ix];
 return moon_lerp_light(moon_lerp_light(a[0],a[1],fx),moon_lerp_light(a[MOON_LNX],a[MOON_LNX+1],fx),fz);
}
// World-polygon corners sample a nearby stored light node; native Gouraud
// interpolation blends across the polygon. Only the moving actor needs
// full bilinear world sampling. Vertical wall pairs share one node.
static unsigned moon_light_node_kind(int x,int z,int wall){
 int ix=clamp((x-MOON_LX0+MOON_LSTEP/2)/MOON_LSTEP,0,MOON_LNX-1);
 int iz=clamp((z-MOON_LZ0+MOON_LSTEP/2)/MOON_LSTEP,0,MOON_LNZ-1);
 return (wall?moon_local_wall_light:moon_local_light)[iz*MOON_LNX+ix];
}
static unsigned moon_light_node(int x,int z){return moon_light_node_kind(x,z,0);}
static unsigned moon_wall_color(unsigned c,int y,int h){
 int warm=clamp((((c>>16)&255)-((c>>8)&255))/2+((c>>16)&255)/5,0,44);
 return tint(c,256-clamp((h-y-105)/3,0,66-warm));
}
static void moon_gouraud_tri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2,unsigned ca,unsigned cb,unsigned cc){
 if((ca==cb&&cb==cc)||(forest_mode==1&&(depth(a)<104||depth(b)<104||depth(c)<104))){
  unsigned old=texture_tint;texture_tint=ca==cb&&cb==cc?ca:moon_light_node((a.x+b.x+c.x)/3,(a.z+b.z+c.z)/3);
  ttri(a,b,c,u0,v0,u1,v1,u2,v2);texture_tint=old;return;
 }
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if(cull_back&&((xy[2]-xy[0])*(xy[5]-xy[1])-(xy[3]-xy[1])*(xy[4]-xy[0]))<=0)return;
 if(next+sizeof(POLY_GT3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_GT3*p=(POLY_GT3*)next;setPolyGT3(p);
 setRGB0(p,ca>>16,(ca>>8)&255,ca&255);setRGB1(p,cb>>16,(cb>>8)&255,cb&255);setRGB2(p,cc>>16,(cc>>8)&255,cc&255);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);setUV3(p,u0,v0,u1,v1,u2,v2);p->tpage=tpage;p->clut=0;
 addPrim(db[active].ot+clamp(z+(ground_pass==2?450:ground_pass?500:0),1,OT_LEN-1),p);next+=sizeof(*p);g_trace.polys++;
}
static void moon_litquad(Pos a,Pos b,Pos c,Pos d,int u0,int v0,int u1,int v1,int wall,int h){
 unsigned ca=moon_light_node_kind(a.x,a.z,wall),cb=moon_light_node_kind(b.x,b.z,wall),cc,cd;
 if(wall){cc=moon_wall_color(ca,c.y,h);cd=moon_wall_color(cb,d.y,h);ca=moon_wall_color(ca,a.y,h);cb=moon_wall_color(cb,b.y,h);}
 else{cc=moon_light_node(c.x,c.z);cd=moon_light_node(d.x,d.z);}
 moon_gouraud_tri(a,b,c,u0,v0,u1,v0,u0,v1,ca,cb,cc);
 moon_gouraud_tri(b,d,c,u1,v0,u1,v1,u0,v1,cb,cd,cc);
}
static void moon_floor_y(int x0,int z0,int x1,int z1,int h){
 ground_pass=1;
 for(int z=z0;z<z1;z+=160)for(int x=x0;x<x1;x+=160){
  int xx=clamp(x+160,x0,x1),zz=clamp(z+160,z0,z1);
  if(!coarse_visible((x+xx)/2,(z+zz)/2,130))continue;
  texture_tint=moon_light_node((x+xx)/2,(z+zz)/2);
  int flip=((x/160)^(z/160))&1;moon_litquad((Pos){x,h,z},(Pos){xx,h,z},(Pos){x,h,zz},(Pos){xx,h,zz},flip?63:0,64,flip?0:63,127,0,h);
 }
 ground_pass=0;
}
static void moon_floor(int x0,int z0,int x1,int z1){moon_floor_y(x0,z0,x1,z1,0);}
static void moon_wall_y(int x0,int z0,int x1,int z1,int h){
 int len=abs_i(x1-x0)+abs_i(z1-z0);if(!len)return;
 for(int k=0;k<len;k+=160){
  int b=clamp(k+160,0,len),x=x0+(x1-x0)*k/len,z=z0+(z1-z0)*k/len,xx=x0+(x1-x0)*b/len,zz=z0+(z1-z0)*b/len;
  if(!coarse_visible((x+xx)/2,(z+zz)/2,200))continue;
  texture_tint=moon_light_node_kind((x+xx)/2,(z+zz)/2,1);
  int panel=((k/160)^(x0/160)^(z0/160))&1;int tu=64+panel*32;moon_litquad((Pos){x,h-104,z},(Pos){xx,h-104,zz},(Pos){x,h,z},(Pos){xx,h,zz},tu,0,tu+31,63,1,h);
  moon_litquad((Pos){x,h-385,z},(Pos){xx,h-385,zz},(Pos){x,h-104,z},(Pos){xx,h-104,zz},panel?63:0,0,panel?0:63,63,1,h);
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
/* C 1522 and 1540: carved arched stone ornament around a narrower,
 * glowing central plaque. Independently authored local relief mesh.
 * Orientation is toward the traversable interior at each existing site. */
static Pos moon_relief_point(int x,int z,int axis,int u,int y,int dep){
 // The old ornament's protruding boxes reached close to the root
 // limits. Seat the new relief in the actual wall plane. At all three
 // sites even its outermost crest retains 40 units of root clearance.
 int height=3+((dep-6)*(axis||x>=0?7:17))/23;
 if(axis)return(Pos){x+u,y,z+15-height};
 return(Pos){x<0?x-15+height:x+21-height,y,z+u};
}
/* Keep the shallow relief after its supporting wall's large OT
 * triangle at oblique views; cap the bias away from the actor. */
static void moon_relief_tri(Pos a,Pos b,Pos c,unsigned rgb,int u0,int v0,int u1,int v1,int u2,int v2,int tex,int bias){
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 z=clamp(z-bias,1,OT_LEN-1);
 if(tex){
  if(next+sizeof(POLY_FT3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
  POLY_FT3*p=(POLY_FT3*)next;setPolyFT3(p);setRGB0(p,rgb>>16,(rgb>>8)&255,rgb&255);
  setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);setUV3(p,u0,v0,u1,v1,u2,v2);p->tpage=moon_relief_page;p->clut=0;addPrim(db[active].ot+z,p);next+=sizeof(*p);
 }else{
  if(next+sizeof(POLY_F3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
  POLY_F3*p=(POLY_F3*)next;setPolyF3(p);setRGB0(p,rgb>>16,(rgb>>8)&255,rgb&255);
  setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);addPrim(db[active].ot+z,p);next+=sizeof(*p);
 }
 g_trace.polys++;
}
static void moon_relief_quad(Pos a,Pos b,Pos c,Pos d,unsigned rgb,int tex,int bias){
 moon_relief_tri(a,b,c,rgb,0,0,31,0,0,31,tex,bias);
 moon_relief_tri(b,d,c,rgb,31,0,31,31,0,31,tex,bias);
}
static void moon_relief(int x,int z,int green,int axis){
 // Backing, bevel, face and raised center use distinct local OT layers.
 // Near the root, never pull any layer ahead of its geometric bucket.
 int bias=(axis?abs_i(player.z-z):abs_i(player.x-x))>120?6:-3;
 static const short outer[9][2]={{-77,-127},{-88,-176},{-79,-225},{-50,-271},{0,-298},{50,-271},{79,-225},{88,-176},{77,-127}};
 static const short inner[9][2]={{-46,-127},{-53,-173},{-46,-212},{-29,-241},{0,-258},{29,-241},{46,-212},{53,-173},{46,-127}};
 unsigned dark=green?0x15382a:0x4d3b12,base=green?0x78bf6d:0xc9a134;
 unsigned light=green?0xc9e693:0xffe269,edge=green?0x3e754b:0x897025;
 
 Pos center=moon_relief_point(x,z,axis,0,-197,6);
 // A shallow dark arched backing gives the joints visible shadow.
 for(int i=0;i<8;i++)moon_relief_tri(center,moon_relief_point(x,z,axis,outer[i][0],outer[i][1],6),
  moon_relief_point(x,z,axis,outer[i+1][0],outer[i+1][1],6),dark,0,0,0,0,0,0,0,bias-2);
 moon_relief_tri(center,moon_relief_point(x,z,axis,outer[8][0],outer[8][1],6),
  moon_relief_point(x,z,axis,outer[0][0],outer[0][1],6),dark,0,0,0,0,0,0,0,bias-2);
 for(int i=0;i<8;i++){
  // The cut stones taper radially. Leave thin dark joints between them.
  int u[4]={(outer[i][0]*15+outer[i+1][0])/16,(outer[i+1][0]*15+outer[i][0])/16,
            (inner[i][0]*15+inner[i+1][0])/16,(inner[i+1][0]*15+inner[i][0])/16};
  int v[4]={(outer[i][1]*15+outer[i+1][1])/16,(outer[i+1][1]*15+outer[i][1])/16,
            (inner[i][1]*15+inner[i+1][1])/16,(inner[i+1][1]*15+inner[i][1])/16};
  int cu=(u[0]+u[1]+u[2]+u[3])/4,cv=(v[0]+v[1]+v[2]+v[3])/4;
  Pos a[4],b[4];for(int k=0;k<4;k++){
   a[k]=moon_relief_point(x,z,axis,u[k],v[k],8);
   b[k]=moon_relief_point(x,z,axis,(u[k]*7+cu)/8,(v[k]*7+cv)/8,19+(i==3||i==4?3:0));
  }
  unsigned face=i&1?base:tint(light,190);
  moon_relief_quad(a[0],a[1],b[0],b[1],tint(light,165),0,bias);
  moon_relief_quad(a[2],a[3],b[2],b[3],edge,0,bias);
  moon_relief_quad(a[0],a[2],b[0],b[2],tint(edge,185),0,bias);
  moon_relief_quad(a[1],a[3],b[1],b[3],base,0,bias);
  moon_relief_quad(b[0],b[1],b[2],b[3],face,1,bias+2);
 }
 // Independent central tapered relief, visible as a raised warm core
 // within the arch rather than several overlapping rectangular steps.
 static const short plaque[8][2]={{-26,-133},{-32,-168},{-17,-202},{-20,-235},{0,-258},{20,-235},{17,-202},{32,-168}};
 Pos p[8];for(int k=0;k<8;k++)p[k]=moon_relief_point(x,z,axis,plaque[k][0],plaque[k][1],17);
 Pos crest=moon_relief_point(x,z,axis,0,-194,29);
 for(int k=0;k<8;k++){
  int n=(k+1)&7;unsigned color=k==3||k==4?light:k<4?base:tint(light,222);
  moon_relief_tri(crest,p[k],p[n],color,16,16,clamp((plaque[k][0]+32)*31/64,0,31),clamp((-plaque[k][1]-130)*31/128,0,31),clamp((plaque[n][0]+32)*31/64,0,31),clamp((-plaque[n][1]-130)*31/128,0,31),1,bias+3);
 }
 // A compact plinth ties the plaque to the bottom of the stone arch.
 moon_relief_quad(moon_relief_point(x,z,axis,-40,-128,13),moon_relief_point(x,z,axis,40,-128,13),
      moon_relief_point(x,z,axis,-34,-145,18),moon_relief_point(x,z,axis,34,-145,18),base,0,bias+1);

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
 texture_tint=0x605e58;for(int z=z0;z<z1;z+=110){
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
 // Old diagonal braces retain geometry, now dark stone seams.
 for(int x=x0;x+130<x1;x+=170){
  int xx=x+130;quad((Pos){x,h+133,z0-1},(Pos){x+17,h+143,z0-1},(Pos){xx-15,h+5,z0-1},(Pos){xx,h+15,z0-1},0x171b10);
  quad((Pos){x,h+133,z1+1},(Pos){x+17,h+143,z1+1},(Pos){xx-15,h+5,z1+1},(Pos){xx,h+15,z1+1},0x171b10);
 }
}
/* C1560 shows dark carved vertical masonry rather than plain boxes.
 * Form a stepped/tapered shaft entirely inside the earlier base and
 * shaft envelope. All coordinates in the physical floor remain unchanged.
 * The existing stone atlas supplies independent spiral and flute relief. */
static __attribute__((noinline)) void moon_ruin_pillar(int x,int h,int z){
 /* The prior decorative base intersected actual foot and hair vertices
  * on the supported platform edge. Set it outward, above a lower stone
  * corbel connected to the existing rendered rim. No new walkable floor. */
 int side=z>2300?1:-1;
 int edge=side>0?2410:2070;
 z+=side>0?56:-78;
 int inner=edge-side*12,outer=z+side*45;
 int near=inner<outer?inner:outer,far=inner<outer?outer:inner;
 uint16_t op=tpage;int tint0=texture_tint,cb0=cull_back;tpage=moon_platform_page;cull_back=1;
 Pos a={x-43,h+20,near},b={x+43,h+20,near},c={x-43,h+20,far},d={x+43,h+20,far};
 Pos e={x-35,h+86,near},f={x+35,h+86,near},g={x-35,h+86,far},k={x+35,h+86,far};
 texture_tint=0x6a8b76;
 f_texquad(c,d,a,b,64,0,127,26);
 texture_tint=0x605e58;
 f_texquad(a,b,e,f,64,28,127,63);f_texquad(b,d,f,k,64,28,127,63);
 f_texquad(d,c,k,g,64,28,127,63);f_texquad(c,a,g,e,64,28,127,63);
 texture_tint=0;tpage=op;cull_back=cb0;
 // Low support under the outer pillar base, never a new collision floor.
 box(x,h+20,z,42,20,42,0x243b2c);
 texture_tint=tint0;

 enum{RINGS=7};const short dy[RINGS]={0,-12,-52,-135,-225,-237,-263};
 const short w[RINGS]={45,45,30,28,28,30,38};
 Pos r[RINGS][4];
 for(int j=0;j<RINGS;j++){
  int q=w[j],y=h+dy[j];r[j][0]=(Pos){x-q,y,z-q};r[j][1]=(Pos){x+q,y,z-q};
  r[j][2]=(Pos){x+q,y,z+q};r[j][3]=(Pos){x-q,y,z+q};
 }
 uint16_t old=tpage;int ot=texture_tint,oc=cull_back;tpage=moon_page;cull_back=1;
 const unsigned col[4]={0x385b48,0x2d4d3e,0x20382d,0x2d4d3e};
 for(int j=0;j<RINGS-1;j++){
  int u0=j==1||j==3?64:j==2?96:0,u1=u0+31;
  int v0=j==0?36:j>=4?8:0,v1=j==0?48:j>=4?23:63;
  for(int k=0;k<4;k++){
   int n=(k+1)&3;texture_tint=col[k];
   f_texquad(r[j+1][k],r[j+1][n],r[j][k],r[j][n],u0,v0,u1,v1);
  }
 }
 texture_tint=0;
 quad(r[RINGS-1][3],r[RINGS-1][2],r[RINGS-1][0],r[RINGS-1][1],0x293f31);
 tpage=old;texture_tint=ot;cull_back=oc;
}
static void moon_ruin_route(void){
 if(player.z<1470)return;
 moon_ruin_platform(-1110,-650,0);moon_ruin_platform(-500,-70,-35);moon_ruin_platform(60,430,-55);
 uint16_t old=tpage;tpage=moon_page;
 moon_floor_y(430,2110,1020,2410,-55);
 moon_wall_y(430,2110,1020,2110,-55);moon_wall_y(430,2410,1020,2410,-55);moon_wall_y(1020,2110,1020,2150,-55);moon_wall_y(1020,2290,1020,2410,-55);
 texture_tint=0;tpage=old;
 moon_ruin_pillar(-930,0,2435);moon_ruin_pillar(-270,-35,2435);moon_ruin_pillar(205,-55,2045);
 moon_ruin_torch(-715,0,2090);moon_ruin_torch(-450,-35,2390);moon_ruin_torch(-115,-35,2090);moon_ruin_torch(340,-55,2390);moon_relief(999,2335,1,0);
 // Dark stone rail glimpses remain decorative at the extreme margins.
 box(-275,-72,2396,190,12,10,0x162b22);box(245,-94,2084,160,12,10,0x162b22);
}
static void moon_gem_draw(int x,int y,int z,int r,int a,unsigned top,unsigned side,unsigned bottom){
 Pos u={x,y-r,z},d={x,y+r,z},p[6],q[6];
 for(int i=0;i<6;i++){int v=a+i*683;p[i]=(Pos){x+mul(r,icos(v)),y-r/3,z+mul(r,isin(v))};q[i]=(Pos){x+mul(r*3/4,icos(v+170)),y+r/2,z+mul(r*3/4,isin(v+170))};}
 for(int i=0;i<6;i++){int j=(i+1)%6;tri(u,p[i],p[j],tint(top,215+i*7));quad(p[i],p[j],q[i],q[j],tint(side,175+i*14));tri(d,q[j],q[i],tint(bottom,170+i*14));}
}
static void moon_twisted_pillar(int x,int z,int r){
 int old=cull_back;cull_back=0;
 uint16_t was=tpage;tpage=moon_platform_page;texture_tint=0x808080;
 Pos p[4][8];for(int j=0;j<4;j++)for(int i=0;i<8;i++){int a=i*512+j*200,rr=r+(j==0?13:j==3?6:0);p[j][i]=(Pos){x+mul(rr,icos(a)),-55-j*122,z+mul(rr,isin(a))};}
 for(int j=0;j<3;j++)for(int i=0;i<8;i++){int k=(i+1)&7;
 f_texquad(p[j+1][i],p[j+1][k],p[j][i],p[j][k],64,64+63-(j+1)*21,127,64+63-j*21);
 Pos a=p[j+1][i],b=p[j][i],u={a.x+mul(12,icos(i*512)),a.y,a.z+mul(12,isin(i*512))},v={b.x+mul(12,icos(i*512)),b.y,b.z+mul(12,isin(i*512))};quad(a,u,b,v,0x051b17);}
 texture_tint=0;tpage=was;cull_back=old;
}
/* C1623/C1625: broad mottled magenta body and golden lower rim.
 * The old two stacked pointed gems are replaced by one closed faceted
 * shell. Existing sway and interaction anchor stay untouched. */
static __attribute__((noinline)) void moon_pink_draw(void){
 int x=MOON_PINK_X+74+mul(7,isin(g_trace.frames*68)),z=MOON_PINK_Z+78,y=-246+mul(4,icos(g_trace.frames*88));
 enum{N=8,R=4};const short rad[R]={28,38,38,29},dy[R]={-28,-12,16,36},vv[R]={0,10,37,63};
 const short cx[N]={1,3,3,1,-1,-3,-3,-1},cz[N]={-3,-1,1,3,3,1,-1,-3};
 int cs=icos(400),sn=isin(400);
 Pos p[R][N];for(int j=0;j<R;j++)for(int k=0;k<N;k++){
  int dx=rad[j]*cx[k]/3,dz=rad[j]*cz[k]/3;
  p[j][k]=(Pos){x+mul(dx,cs)-mul(dz,sn),y+dy[j],z+mul(dx,sn)+mul(dz,cs)};
 }
 // The suspended display center is offset from the old proximity anchor
 // to avoid rendering through Alice on the observed approach. No new
 // collision or collection rule; exact original placement is unresolved.
 // Two pale strands terminate on the broadened upper face.
 quad((Pos){x-38,-400,z},(Pos){x-35,-400,z+3},(Pos){x-10,y-28,z},(Pos){x-7,y-28,z+3},0xcad3ad);
 quad((Pos){x+32,-400,z+6},(Pos){x+35,-400,z+8},(Pos){x+9,y-28,z+2},(Pos){x+12,y-28,z+4},0xd8dec7);
 uint16_t old=tpage;int ot=texture_tint,oc=cull_back;tpage=moon_relief_page;cull_back=1;
 Pos top={x,y-28,z},bot={x,y+36,z};
 for(int k=0;k<N;k++){
  int n=(k+1)%N,u=32+(k%4)*8,un=u+7;texture_tint=0x808080;
  ttri(top,p[0][n],p[0][k],48,4,u,0,un,0);
  for(int j=0;j<R-1;j++){
   f_texquad(p[j][k],p[j][n],p[j+1][k],p[j+1][n],u,vv[j],un,vv[j+1]);
  }
  ttri(bot,p[R-1][k],p[R-1][n],48,63,u,63,un,63);
 }
 tpage=old;texture_tint=ot;cull_back=oc;
}
/* C1630/C1631: square-faceted glowing core with bright branching veins.
 * Same center, animation clock and approximate original hit envelope.
 * The separate luminous sweep below is deliberately unchanged. */
static __attribute__((noinline)) void moon_hazard_core(int x,int y,int z,int a){
 const int rr[4]={25,28,28,25},dy[4]={-36,-29,29,36},vv[4]={32,35,60,63};
 const int xx[8]={2,3,3,2,-2,-3,-3,-2},zz[8]={-3,-2,2,3,3,2,-2,-3};
 Pos p[4][8];int cs=icos(a),sn=isin(a);
 for(int j=0;j<4;j++)for(int k=0;k<8;k++){int dx=rr[j]*xx[k]/3,dz=rr[j]*zz[k]/3;
  p[j][k]=(Pos){x+mul(dx,cs)-mul(dz,sn),y+dy[j],z+mul(dx,sn)+mul(dz,cs)};}
 uint16_t old=tpage;int ot=texture_tint,oc=cull_back;tpage=moon_relief_page;cull_back=1;
 Pos top={x,y-36,z},bot={x,y+36,z};
 for(int k=0;k<8;k++){int n=(k+1)%8;texture_tint=(k&1)?0x80776d:0x808080;
  ttri(top,p[0][n],p[0][k],16,48,0,32,31,32);
  for(int j=0;j<3;j++)f_texquad(p[j][k],p[j][n],p[j+1][k],p[j+1][n],0,vv[j],31,vv[j+1]);
  ttri(bot,p[3][k],p[3][n],16,48,0,63,31,63);
 }
 texture_tint=ot;tpage=old;cull_back=oc;
}
/* C1628 and C1631 show a broad warm streak with a pale bright
 * center and soft edges, separate from the faceted orange core.
 * The existing sweep center/clock and all contact rules are unchanged. */
static void moon_sweep_blend_tri(Pos a,Pos b,Pos c,unsigned ca,unsigned cb,unsigned cc){
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if(next+sizeof(POLY_G3)+sizeof(DR_TPAGE)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_G3*p=(POLY_G3*)next;setPolyG3(p);setSemiTrans(p,1);
 setRGB0(p,ca>>16,(ca>>8)&255,ca&255);setRGB1(p,cb>>16,(cb>>8)&255,cb&255);setRGB2(p,cc>>16,(cc>>8)&255,cc&255);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);
 unsigned bucket=clamp(z,1,OT_LEN-1);addPrim(db[active].ot+bucket,p);next+=sizeof(*p);
 DR_TPAGE*m=(DR_TPAGE*)next;setDrawTPage(m,0,1,getTPage(0,1,0,0));addPrim(db[active].ot+bucket,m);next+=sizeof(*m);g_trace.polys++;
}
static __attribute__((noinline)) void moon_sweep_glow(int x,int zs){
 enum{N=12};Pos outer[N],inner[N];const Pos center={x,-100,zs};
 for(int k=0;k<N;k++){int a=k*4096/N,cs=icos(a),sn=isin(a);
  outer[k]=(Pos){x+mul(120,cs),-100+mul(30,sn),zs+mul(36,sn)};
  inner[k]=(Pos){x+mul(88,cs),-100+mul(20,sn),zs+mul(24,sn)};
 }
 for(int k=0;k<N;k++){int n=(k+1)%N;unsigned edge=0xe6a918;
  moon_sweep_blend_tri(outer[k],outer[n],inner[k],0,0,edge);
  moon_sweep_blend_tri(inner[k],outer[n],inner[n],edge,0,edge);
  moon_sweep_blend_tri(center,inner[k],inner[n],0xffffb0,edge,edge);
 }
}
static void moon_hazard_draw(void){
 int x=MOON_HAZARD_X,z=MOON_HAZARD_Z,y=-140+mul(10,isin(g_trace.frames*170));
 int a=g_trace.frames*53;moon_hazard_core(x,y,z,a);
 int t=moon_sweep_tick,zs=1980+t*530/144;moon_sweep_glow(x,zs);
}
/* C1628 floor shows a local warm pool beneath the luminous streak.
 * Approximate floor-only modulation; no new light geometry, collider,
 * contact trigger, or change to the moving object's established clock. */
static unsigned moon_final_floor_light(int x,int z){
 unsigned c=moon_light_node(x,z);
 int zs=1980+moon_sweep_tick*530/144;
 int dx=abs_i(x-MOON_HAZARD_X),dz=abs_i(z-zs);
 int v=clamp(256-(dx*dx*256/(300*300)+dz*dz*256/(230*230)),0,256);
 v=v*v/256;
 int r=clamp(((c>>16)&255)+v*210/256,0,255);
 int g=clamp(((c>>8)&255)+v*178/256,0,255);
 int b=clamp((c&255)+v*44/256,0,255);
 return (r<<16)|(g<<8)|b;
}
static __attribute__((noinline)) void moon_final_floor_quad(int x,int z,int xx,int zz,unsigned ca,unsigned cb,unsigned cc,unsigned cd){
 Pos a={x,-55,z},b={xx,-55,z},c={x,-55,zz},d={xx,-55,zz};
 moon_gouraud_tri(a,b,c,0,0,63,0,0,63,ca,cb,cc);
 moon_gouraud_tri(b,d,c,63,0,63,63,0,63,cb,cd,cc);
}
/* The final chamber walls show dark teal carved rectangular bands
 * in supplied C1628/C1630/C1631. Same wall planes and decorative bead,
 * an independent material, no changed world support or collision. */
static unsigned moon_final_wall_light(int x,int z){
 unsigned c=moon_light_node_kind(x,z,1);
 return (clamp(((c>>16)&255)*3/4,0,255)<<16)|(clamp(((c>>8)&255)*5/4,0,255)<<8)|clamp((c&255)*7/4,0,255);
}
static void moon_final_wall_quad(Pos a,Pos b,Pos c,Pos d,int u0,int v0,int u1,int v1,int h){
 unsigned a0=moon_final_wall_light(a.x,a.z),b0=moon_final_wall_light(b.x,b.z);
 moon_gouraud_tri(a,b,c,u0,v0,u1,v0,u0,v1,moon_wall_color(a0,a.y,h),moon_wall_color(b0,b.y,h),moon_wall_color(a0,c.y,h));
 moon_gouraud_tri(b,d,c,u1,v0,u1,v1,u0,v1,moon_wall_color(b0,b.y,h),moon_wall_color(b0,d.y,h),moon_wall_color(a0,c.y,h));
}
static __attribute__((noinline)) void moon_final_wall_y(int x0,int z0,int x1,int z1,int h){
 int len=abs_i(x1-x0)+abs_i(z1-z0);if(!len)return;
 uint16_t old=tpage;tpage=moon_platform_page;
 for(int k=0;k<len;k+=160){
  int b=clamp(k+160,0,len),x=x0+(x1-x0)*k/len,z=z0+(z1-z0)*k/len,xx=x0+(x1-x0)*b/len,zz=z0+(z1-z0)*b/len;
  if(!coarse_visible((x+xx)/2,(z+zz)/2,200))continue;
  texture_tint=moon_final_wall_light((x+xx)/2,(z+zz)/2);
  int panel=((k/160)^(x0/160)^(z0/160))&1,u0=panel?63:0,u1=panel?0:63;
  moon_final_wall_quad((Pos){x,h-104,z},(Pos){xx,h-104,zz},(Pos){x,h,z},(Pos){xx,h,zz},u0,100,u1,127,h);
  moon_final_wall_quad((Pos){x,h-385,z},(Pos){xx,h-385,zz},(Pos){x,h-104,z},(Pos){xx,h-104,zz},u0,64,u1,99,h);
  quad((Pos){x,h-108,z},(Pos){xx,h-108,zz},(Pos){x,h-115,z},(Pos){xx,h-115,zz},tint(texture_tint,150));
 }
 tpage=old;
}
static void moon_final_room(void){
 // Gold objects also appear in the corridor before the chamber.
 for(int i=0;i<MOON_GEMS;i++)if(!(moon_gem_mask&(1u<<i))&&coarse_visible(moon_gem_x[i],moon_gem_z[i],100)&&abs_i(player.x-moon_gem_x[i])<1100)
  moon_gem_draw(moon_gem_x[i],-125+mul(9,isin(g_trace.frames*100+i*405)),moon_gem_z[i],i>=3?30:20,g_trace.frames*48+i*300,0xffec49,0xffca24,0xe69d08);
 if(moon_gem_flash)moon_sparks(moon_gem_x[moon_gem_last],-125,moon_gem_z[moon_gem_last],moon_gem_flash);
 if(player.x<400)return;
 uint16_t old=tpage;tpage=moon_page;
 moon_floor_y(1020,2150,1100,2290,-55);
 moon_wall_y(1020,2150,1100,2150,-55);moon_wall_y(1020,2290,1100,2290,-55);
 moon_final_wall_y(1100,1910,1760,1910,-55);moon_final_wall_y(1100,2600,1760,2600,-55);moon_final_wall_y(1760,1910,1760,2600,-55);
 if(moon_zone!=5){moon_final_wall_y(1100,1910,1100,2150,-55);moon_final_wall_y(1100,2290,1100,2600,-55);}
 // Mottled colored stone floor, not the video pixels.
 tpage=moon_chamber_page;ground_pass=1;
 unsigned lights[6][6];for(int ix=0;ix<=5;ix++)for(int iz=0;iz<=5;iz++)lights[ix][iz]=moon_final_floor_light(1100+ix*132,1910+iz*138);
 for(int x=1100;x<1760;x+=132)for(int z=1910;z<2600;z+=138){
  int xx=clamp(x+132,1100,1760),zz=clamp(z+138,1910,2600);
  if(!coarse_visible((x+xx)/2,(z+zz)/2,150))continue;
  texture_tint=moon_light_node((x+xx)/2,(z+zz)/2);
  int ix=(x-1100)/132,iz=(z-1910)/138;
  moon_final_floor_quad(x,z,xx,zz,lights[ix][iz],lights[ix+1][iz],lights[ix][iz+1],lights[ix+1][iz+1]);
 }
 ground_pass=0;texture_tint=0;tpage=old;
 moon_twisted_pillar(1370,2240,71);moon_twisted_pillar(1550,2520,59);
 moon_pink_draw();moon_hazard_draw();
}
static int moon_actor_luminance(unsigned c){return (((c>>16)&255)+2*((c>>8)&255)+(c&255))/4;}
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
 moon_relief(-1465,700,0,0);if(moon_zone<4)moon_relief(-1280,2405,1,1);moon_encounter_draw();if(moon_zone!=5)moon_ruin_route();moon_final_room();
 moon_sconce(214,60,0);moon_sconce(-290,938,1);moon_sconce(-1430,740,0);
 // Dark grounding shadow, only above a solid landing surface.
 int sh=moon_height_at(player.x,player.z);
 if(sh!=MOON_VOID)for(int i=0;i<8;i++){int a=i*512,b=(i+1)*512;tri((Pos){player.x,sh-2,player.z},(Pos){player.x+mul(30,icos(a)),sh-2,player.z+mul(25,isin(a))},(Pos){player.x+mul(30,icos(b)),sh-2,player.z+mul(25,isin(b))},0x101911);}
 // Source C1504--1548: actor crosses warm pools and deep shadow.
 unsigned al=moon_lighting(player.x,player.z);
 int ar=clamp(68+((al>>16)&255)*62/255,0,130),ag=clamp(60+((al>>8)&255)*73/255,0,133),ab=clamp(72+(al&255)*73/255,0,145);
 /* C1504--1548: side of the actor receives the adjacent warm/green
  * pool while the opposite side stays dim. Approximate the directional
  * component from the existing continuous local light field, not camera yaw.
  * No extra primitives, textures, or collision changes. */
 int gx=clamp((moon_actor_luminance(moon_lighting(player.x+120,player.z))-moon_actor_luminance(moon_lighting(player.x-120,player.z)))/4,-22,22);
 int gz=clamp((moon_actor_luminance(moon_lighting(player.x,player.z+120))-moon_actor_luminance(moon_lighting(player.x,player.z-120)))/4,-22,22);
 moon_head_light_x=mul(gx,icos(alice_heading))-mul(gz,isin(alice_heading));
 moon_head_light_z=mul(gx,isin(alice_heading))+mul(gz,icos(alice_heading));
 moon_cloth_light_update();alice_draw_lit((ar<<16)|(ag<<8)|ab);moon_head_light_x=moon_head_light_z=0;day_health_hud();
}
static void moon_death_fade(void){
 // Insert fade before the scene in OT[0], so it renders after the HUD.
 int n=clamp(1+((int)moon_end_tick-40)/7,1,3);
 if(next+n*sizeof(TILE)+sizeof(DR_TPAGE)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 for(int i=0;i<n;i++){TILE*p=(TILE*)next;setTile(p);setRGB0(p,0,0,0);setXY0(p,0,0);setWH(p,320,240);setSemiTrans(p,1);addPrim(db[active].ot,p);next+=sizeof(*p);}
 DR_TPAGE*m=(DR_TPAGE*)next;setDrawTPage(m,0,1,getTPage(0,0,0,0));addPrim(db[active].ot,m);next+=sizeof(*m);
}
static void moon_render(void){setRGB0(&db[active].draw,0,0,0);if(moon_phase)moon_celestial();else if(moon_end_state!=2){if(moon_end_state==1&&moon_end_tick>=40)moon_death_fade();moon_corridor();}}
