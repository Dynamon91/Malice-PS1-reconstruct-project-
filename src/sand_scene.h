/* C 6/1/7, 810–862s: dark flank, ochre clearing, mossy rocks,
 * gold objects, violet tree ramp, orange-green plant.
 * Local walkable geometry and mechanics are independent estimates. */
#include "sand_textures.h"
static uint16_t sand_page;
static unsigned sand_mask,sand_flash,sand_last,sand_ramp,sand_rocks,sand_plant,sand_walls,sand_lands;
static const short sand_rx[]={-220,0,240},sand_rz[]={980,1200,1010};
static const short sand_gh[]={-78,-115,-90,-205,-270};
static const short sand_gx[]={0,-220,0,0,0},sand_gz[]={650,980,1200,1860,2160};
static int sand_height(int x,int z){
 if(abs_i(x)>(z<400?480:900)||z< -220||z>2560) return 9999;
 if(z<400)return (400-z)/3;
 if(z>=1520&&abs_i(x)<=125)return -clamp((z-1520)/3,0,220);
 for(int i=0;i<3;i++)if(abs_i(x-sand_rx[i])<=105&&abs_i(z-sand_rz[i])<=100)return i==1?-65:-42;
 return 0;
}
static void sand_reset(void){
 player=(Pos){0,133,0};grounded=1;vy=0;yaw=0;alice_heading=0;alice_motion=0;steps=0;closeup=0;
 jump_age=peak=0;day_slash_timer=day_quake_timer=day_hurt_timer=day_riding=0;day_hp=5;day_damage=day_invuln=0;
 sand_mask=sand_flash=sand_last=sand_ramp=sand_rocks=sand_plant=sand_walls=sand_lands=0;
}
static void sand_load(void){
 RECT r={768,256,128,64};DrawSync(0);LoadImage(&r,(const uint32_t*)sand_tex);DrawSync(0);sand_page=getTPage(2,0,768,256);
 day_alice_load();day_combat_load();sand_reset();
}
static void sand_step(unsigned keys,unsigned pressed){
 if(pressed&PAD_START){sand_reset();return;}
 if(sand_flash)sand_flash--;
 if(pressed&PAD_SELECT)closeup^=1;
 if(keys&PAD_L1)yaw=(yaw-32)&4095;if(keys&PAD_R1)yaw=(yaw+32)&4095;
 int dx=!!(keys&PAD_RIGHT)-!!(keys&PAD_LEFT),dz=!!(keys&PAD_UP)-!!(keys&PAD_DOWN);
 if((pressed&PAD_CROSS)&&grounded){grounded=0;vy=-21;jump_age=0;g_trace.jumps++;}
 int nx=player.x+mul(icos(yaw),dx*10)+mul(isin(yaw),dz*10),nz=player.z-mul(isin(yaw),dx*10)+mul(icos(yaw),dz*10);
 int h=sand_height(nx,nz);
 if(h!=9999&&((grounded&&abs_i(h-player.y)<=7)||(!grounded&&player.y<=h+1))){
  player.x=nx;player.z=nz;if(grounded)player.y=h;
 }else if(dx||dz){sand_walls++;g_trace.collisions++;}
 alice_motion=!!(dx||dz);if(alice_motion){steps++;int a=dz>0?(dx>0?512:dx<0?3584:0):dz<0?(dx>0?1536:dx<0?2560:2048):dx>0?1024:3072;alice_heading=(a+yaw)&4095;}
 if(!grounded){player.y+=vy;vy+=2;jump_age++;if(-player.y>peak)peak=-player.y;
  h=sand_height(player.x,player.z);
  if(player.y>=h&&vy>0){player.y=h;vy=0;grounded=1;sand_lands++;g_trace.landings++;if(h==-42||h==-65)sand_rocks++;}
 }
 if(player.z>1720&&abs_i(player.x)<=125)sand_ramp=1;
 if(player.z>2130&&abs_i(player.x)<=125)sand_plant=1;
 for(int i=0;i<5;i++)if(!(sand_mask&(1u<<i))){
  int gx=player.x-sand_gx[i],gz=player.z-sand_gz[i];
  if(gx*gx+gz*gz<65*65&&abs_i(player.y-45-sand_gh[i])<75){sand_mask|=1u<<i;sand_last=i;sand_flash=24;}
 }
}
static void sand_quad(Pos a,Pos b,Pos c,Pos d,int mat){f_texquad(a,b,c,d,mat*32,0,mat*32+31,63);}
static void sand_rock(int x,int z,int h,int r){
 Pos base[8],cap[8];for(int i=0;i<8;i++){int a=i*512;int rr=r+(i%3-1)*12;base[i]=(Pos){x+mul(rr,icos(a)),0,z+mul(rr,isin(a))};cap[i]=(Pos){x+mul(rr*3/4,icos(a)),h,z+mul(rr*3/4,isin(a))};}
 for(int i=0;i<8;i++){int j=(i+1)&7;texture_shade=80+i*7;sand_quad(base[i],base[j],cap[i],cap[j],2);
  texture_shade=135;ttri((Pos){x,h,z},cap[i],cap[j],48,32,47+mul(15,icos(i*512)),mul(30,isin(i*512))+32,47+mul(15,icos(j*512)),mul(30,isin(j*512))+32);}
 texture_shade=128;
}
static void sand_trunk(int x,int z,int r,int height){
 if(!coarse_visible(x,z,r+160))return;
 Pos p[3][8];for(int j=0;j<3;j++)for(int i=0;i<8;i++){int a=i*512,rr=r+(j==0?55:j==2?-18:0);p[j][i]=(Pos){x+mul(rr,icos(a))+j*25,-j*height/2,z+mul(rr,isin(a))};}
 for(int j=0;j<2;j++)for(int i=0;i<8;i++){int k=(i+1)&7;texture_shade=46+i*10;sand_quad(p[j][i],p[j][k],p[j+1][i],p[j+1][k],2);}texture_shade=128;
}
static void sand_plant_draw(void){
 int x=65,z=2250,y=-220; 
 box(x,y,z,11,190,11,0x37862b);
 for(int i=0;i<6;i++){int ang=i*683+mul(44,isin(g_trace.frames*27+i*340));int dx=mul(118,icos(ang)),dz=mul(118,isin(ang));
 Pos a={x,y-80,z},b={x+dx/2,y-160,z+dz/2},c={x+dx,y-60,z+dz},l={b.x+mul(20,isin(ang)),b.y+5,b.z-mul(20,icos(ang))},rr={b.x-mul(20,isin(ang)),b.y+5,b.z+mul(20,icos(ang))};
 tri(a,l,b,0x59bd23);tri(a,b,rr,0x237619);tri(l,c,b,0x24a227);tri(b,c,rr,0x1b5b13);}
 moon_gem_draw(x,y-223,z,65,g_trace.frames*9,0xff9632,0xd96b10,0x8b2f0a);
 for(int i=0;i<8;i++){int a=i*512;Pos p={x+mul(48,icos(a)),y-197,z+mul(48,isin(a))},q={x+mul(56,icos(a)),y-150,z+mul(56,isin(a))};tri((Pos){x,y-190,z},p,q,0x7bbd24);}
}
static void sand_render(void){
 setRGB0(&db[active].draw,19,12,100);tpage=sand_page;ground_pass=1;
 // Grid strips use exact walk surface heights. Violet ramp and brown floor separate.
 for(int z=-220;z<2560;){int zz=clamp(z+160,-220,2560);if(z<400&&zz>400)zz=400;if(z<1520&&zz>1520)zz=1520;
  static const short edges[]={-900,-720,-480,-300,-125,0,125,300,480,720,900};
  for(int i=0;i<10;i++){int x=edges[i],xx=edges[i+1];if(z<400&&(x< -480||xx>480))continue;if(z>=1520&&x>=-125&&xx<=125)continue;if(!coarse_visible((x+xx)/2,(z+zz)/2,150))continue;
   int h=z<400?(400-z)/3:0,hh=zz<400?(400-zz)/3:0;
   int mat=(z>700&&(i==0||i==9||((z/160+i)%11==0)))?1:0;
   texture_shade=z<400?45:128;
   sand_quad((Pos){x,h,z},(Pos){xx,h,z},(Pos){x,hh,zz},(Pos){xx,hh,zz},mat);
  }z=zz;
 }
 // Solid ramp, same slope as collision, over the ground.
 for(int z=1520;z<2560;z+=130){int zz=clamp(z+130,1520,2560);
  int h=-clamp((z-1520)/3,0,220),hh=-clamp((zz-1520)/3,0,220);
  texture_shade=120;sand_quad((Pos){-125,h-1,z},(Pos){125,h-1,z},(Pos){-125,hh-1,zz},(Pos){125,hh-1,zz},3);
  texture_shade=60;sand_quad((Pos){-125,0,z},(Pos){-125,0,zz},(Pos){-125,h,z},(Pos){-125,hh,zz},3);
  sand_quad((Pos){125,0,z},(Pos){125,0,zz},(Pos){125,h,z},(Pos){125,hh,zz},3);
 }
 ground_pass=0;texture_shade=128;
 // Exposed dark cliff sides and irregular tree silhouettes, not a regular corridor.
 for(int z=-220;z<400;z+=155){int zz=clamp(z+155,-220,400),h=(400-z)/3,hh=(400-zz)/3;
  texture_shade=49;sand_quad((Pos){-480,h,z},(Pos){-480,hh,zz},(Pos){-550,h+280,z},(Pos){-550,hh+280,zz},2);
  sand_quad((Pos){480,h,z},(Pos){480,hh,zz},(Pos){550,h+280,z},(Pos){550,hh+280,zz},2);
 }
 sand_trunk(-730,260,150,970);sand_trunk(900,510,190,1100);
 sand_trunk(-1000,1200,225,1290);sand_trunk(820,1450,190,1170);
 sand_trunk(-500,2190,210,1440);sand_trunk(500,2560,240,1360);
 sand_trunk(930,2420,170,1150);
 for(int i=0;i<3;i++)sand_rock(sand_rx[i],sand_rz[i],i==1?-65:-42,135);
 // Purple rounded protuberances on the sides of the dark ramp.
 for(int i=0;i<4;i++){int x=i&1?210:-210,z=1700+i*195;moon_polyball(x,-135-i*22,z,62,0x532fac,0x30216c);moon_polyball(x+18,-157-i*22,z+12,42,0x6935bd,0x38277d);}
 sand_plant_draw();
 for(int i=0;i<5;i++)if(!(sand_mask&(1u<<i)))moon_gem_draw(sand_gx[i],sand_gh[i],sand_gz[i],24,g_trace.frames*22,0xfff883,0xffd322,0xe6a004);
 if(sand_flash)moon_sparks(sand_gx[sand_last],sand_gh[sand_last],sand_gz[sand_last],sand_flash);
 // Ground shadow at actual local height.
 int sy=sand_height(player.x,player.z)-2;Pos q={player.x,sy,player.z};
 for(int i=0;i<8;i++){int a=i*512,b=a+512;tri(q,(Pos){q.x+mul(35,icos(a)),sy,q.z+mul(23,isin(a))},(Pos){q.x+mul(35,icos(b)),sy,q.z+mul(23,isin(b))},0x39271a);}
 alice_draw();day_health_hud();
}
