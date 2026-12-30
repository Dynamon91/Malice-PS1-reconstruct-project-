/* C 6/1/15 1481–1520: observed eclipse and first green/gold corridor.
 * Geometry, camera, timing, light positions and local connections estimated.
 * V1 N corroborates celestial motif only; its outdoor level is not used.
 */
#include "moon_textures.h"
static uint16_t moon_page;
static unsigned moon_epoch,moon_tick,moon_phase,moon_reached,moon_walls,moon_lands;
enum {MOON_GROUND=0,MOON_END=1320};
static void moon_reset(void){
 player=(Pos){0,0,0};grounded=1;vy=0;yaw=0;alice_heading=0;alice_motion=0;steps=0;closeup=0;moon_zone=0;
 jump_age=peak=0;day_slash_timer=day_quake_timer=day_hurt_timer=day_riding=0;day_hp=5;
 moon_epoch=(unsigned)VSync(-1);moon_tick=0;moon_phase=1;moon_reached=moon_walls=moon_lands=0;
}
static void moon_load(void){
 RECT r={640,256,128,192};DrawSync(0);LoadImage(&r,(const uint32_t*)moon_atlas_tex);DrawSync(0);
 moon_page=getTPage(2,0,640,256);day_alice_load();day_combat_load();moon_reset();
}
static int moon_walkable(int x,int z){
 return (x>=-190&&x<=190&&z>=-340&&z<=900)||
        (x>=-1070&&x<=-190&&z>=535&&z<=900)||
        (x>=-1420&&x<=-1070&&z>=415&&z<=1025);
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
 if(moon_walkable(nx,nz)){player.x=nx;player.z=nz;}
 else if(dx||dz){moon_walls++;g_trace.collisions++;}
 alice_motion=!!(dx||dz);if(alice_motion){steps++;int a=dz>0?(dx>0?512:dx<0?3584:0):dz<0?(dx>0?1536:dx<0?2560:2048):dx>0?1024:3072;alice_heading=(a+yaw)&4095;}
 if(!moon_zone&&player.x<-240){moon_zone=1;yaw=3072;}
 if(moon_zone&&player.x>-190){moon_zone=0;yaw=0;}
 if(player.x<-1120){moon_reached=1;moon_zone=2;}
 else if(moon_zone==2)moon_zone=1;
 if((pressed&PAD_CROSS)&&grounded){grounded=0;vy=-19;jump_age=0;g_trace.jumps++;}
 if(!grounded){player.y+=vy;vy+=2;jump_age++;if(-player.y>peak)peak=-player.y;if(player.y>=0&&vy>0){player.y=0;vy=0;grounded=1;moon_lands++;g_trace.landings++;}}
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
 static const short lx[]={0,-280,-1300},lz[]={30,750,740};
 static const unsigned cols[]={0xd9d05d,0x68bf75,0xe6d25c};
 int cr=19,cg=36,cb=28;
 for(int i=0;i<3;i++){
  int dist=abs_i(x-lx[i])+abs_i(z-lz[i]);
  int v=clamp(550-dist,0,550);
  unsigned q=cols[i];int r=19+((q>>16)&255)*v/550,g=36+((q>>8)&255)*v/550,b=28+(q&255)*v/550;
  if(r>cr)cr=r;if(g>cg)cg=g;if(b>cb)cb=b;
 }
 return (clamp(cr,0,255)<<16)|(clamp(cg,0,255)<<8)|clamp(cb,0,255);
}
static void moon_floor(int x0,int z0,int x1,int z1){
 ground_pass=1;
 for(int z=z0;z<z1;z+=160)for(int x=x0;x<x1;x+=160){
  int xx=clamp(x+160,x0,x1),zz=clamp(z+160,z0,z1);
  if(!coarse_visible((x+xx)/2,(z+zz)/2,130))continue;
  texture_tint=moon_lighting((x+xx)/2,(z+zz)/2);
  f_texquad((Pos){x,0,z},(Pos){xx,0,z},(Pos){x,0,zz},(Pos){xx,0,zz},0,64,63,127);
 }
 ground_pass=0;
}
static void moon_wall(int x0,int z0,int x1,int z1){
 int len=abs_i(x1-x0)+abs_i(z1-z0);if(!len)return;
 for(int k=0;k<len;k+=160){
  int b=clamp(k+160,0,len),x=x0+(x1-x0)*k/len,z=z0+(z1-z0)*k/len,xx=x0+(x1-x0)*b/len,zz=z0+(z1-z0)*b/len;
  if(!coarse_visible((x+xx)/2,(z+zz)/2,200))continue;
  texture_tint=moon_lighting((x+xx)/2,(z+zz)/2);
  f_texquad((Pos){x,-104,z},(Pos){xx,-104,zz},(Pos){x,0,z},(Pos){xx,0,zz},64,0,127,63);
  f_texquad((Pos){x,-385,z},(Pos){xx,-385,zz},(Pos){x,-104,z},(Pos){xx,-104,zz},0,0,63,63);
  // A thin carved band bead, slightly inset from the wall face.
  quad((Pos){x,-108,z},(Pos){xx,-108,zz},(Pos){x,-115,z},(Pos){xx,-115,zz},tint(texture_tint,150));
 }
}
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
static void moon_corridor(void){
 uint16_t old=tpage;tpage=moon_page;cull_back=0;
 moon_floor(-240,-600,240,960);moon_floor(-1120,480,-240,960);moon_floor(-1480,360,-1120,1080);
 moon_wall(240,-600,240,960);moon_wall(-240,-600,-240,480);moon_wall(-240,-600,240,-600);
 moon_wall(-1120,960,240,960);moon_wall(-1120,480,-240,480);
 moon_wall(-1480,360,-1120,360);moon_wall(-1480,1080,-1120,1080);moon_wall(-1480,360,-1480,1080);
 moon_wall(-1120,360,-1120,480);moon_wall(-1120,960,-1120,1080);
 texture_tint=0;tpage=old;moon_chain();
 moon_sconce(214,60,0);moon_sconce(-290,938,1);moon_sconce(-1430,740,0);
 // Dark grounding shadow, independent mesh; not original scene data.
 for(int i=0;i<8;i++){int a=i*512,b=(i+1)*512;tri((Pos){player.x,-2,player.z},(Pos){player.x+mul(30,icos(a)),-2,player.z+mul(25,isin(a))},(Pos){player.x+mul(30,icos(b)),-2,player.z+mul(25,isin(b))},0x101911);}
 alice_draw();day_health_hud();
}
static void moon_render(void){setRGB0(&db[active].draw,0,0,0);if(moon_phase)moon_celestial();else moon_corridor();}
