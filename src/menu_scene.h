/*
 * Reference C title attract screen and area selector. The static lettering
 * is isolated from user-supplied footage; all 3D demo geometry is independent.
 * Selector values are observed examples, not proof of full original ranges.
 */
#include "menu_textures.h"
#include "title_world_texture.h"
enum {MENU_PLAY=0,MENU_TITLE=1,MENU_SELECTOR=2,MENU_UNAVAILABLE=3,MENU_CONTINUE=4};
static int menu_state=MENU_TITLE,menu_row=3,menu_sub=0,menu_level=0,menu_area=0,menu_choice=0,menu_ticks;
static unsigned menu_last;
enum {TITLE_VISIBLE=1440,TITLE_BLACK=420,TITLE_DEMO_START=1860,TITLE_DEMO_END=3300,TITLE_LOOP=3720};
static unsigned title_epoch,title_elapsed,title_phase,title_label,title_route,title_local;
static uint16_t title_world_page;
static void title_begin(void){title_epoch=(unsigned)VSync(-1);title_elapsed=title_phase=title_route=title_local=0;title_label=1;}

static const int subs[]={1,2,3,4,5,6};
static const int areas[]={0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15};
static unsigned game_last;
static void menu_atlas_load(int is_menu){
 if(is_menu){
  // Each stripe fits the existing shared 14336-word staging surface.
  // dialog_upload waits for DMA before each reuse; same full VRAM page.
  RECT r={640,256,256,0};
  for(unsigned i=0;i<5;i++){
   r.h=menu_atlas_rows[i];dialog_upload(&r,menu_atlas_strips[i]);r.y+=r.h;
  }
  RECT t={896,256,128,192};dialog_upload_indexed_strips(&t,(IndexedTexture)INDEXED_TEXTURE(title_world_tex));title_world_page=getTPage(2,0,896,256);
 }else{
  RECT r={640,256,256,256};dialog_upload_indexed_strips(&r,(IndexedTexture)INDEXED_TEXTURE(forest_ground_tex));
 }
}
static void ui_sprite(int x,int y,int u,int v,int w,int h,int shade,int add){
 if(next+sizeof(POLY_FT4)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_FT4*p=(POLY_FT4*)next;setPolyFT4(p);setRGB0(p,shade,shade,shade);
 setXY4(p,x,y,x+w,y,x,y+h,x+w,y+h);setUV4(p,u,v,u+w-1,v,u,v+h-1,u+w-1,v+h-1);
 p->tpage=getTPage(2,add?1:0,640,256);p->clut=0;if(add)setSemiTrans(p,1);
 addPrim(db[active].ot,p);next+=sizeof(*p);
}
static void ui_digit(int d,int x,int y,int shade){
 switch(d){
 case 0:ui_sprite(x,y,UI_D0,shade,0);break;case 1:ui_sprite(x,y,UI_D1,shade,0);break;
 case 2:ui_sprite(x,y,UI_D2,shade,0);break;case 3:ui_sprite(x,y,UI_D3,shade,0);break;
 case 4:ui_sprite(x,y,UI_D4,shade,0);break;case 5:ui_sprite(x,y,UI_D5,shade,0);break;
 case 6:ui_sprite(x,y,UI_D6,shade,0);break;case 7:ui_sprite(x,y,UI_D7,shade,0);break;
 case 8:ui_sprite(x,y,UI_D8,shade,0);break;
 case 9:ui_sprite(x,y,UI_D9,shade,0);break;
 }
}
static void ui_number(int v,int x,int y,int shade){if(v>=10){ui_digit(v/10,x,y,shade);x+=9;}ui_digit(v%10,x,y,shade);}
static void title_platform(int x,int y,int z,int r,int down,int ornate){
 if(!coarse_visible(x,z,r+100))return;
 Pos a[8],b[8],c[8];for(int i=0;i<8;i++){int ang=i*512;a[i]=(Pos){x+mul(r,icos(ang)),y,z+mul(r,isin(ang))};b[i]=(Pos){x+mul(r*7/8,icos(ang)),y+down,z+mul(r*7/8,isin(ang))};c[i]=(Pos){a[i].x,y+30,a[i].z};}
 uint16_t save=tpage;tpage=title_world_page;
 for(int i=0;i<8;i++){int j=(i+1)&7;
  int u=ornate?64:0,v=ornate?64:0;
  ttri((Pos){x,y,z},a[i],a[j],u+31,v+31,u+31+mul(30,icos(i*512)),v+31+mul(30,isin(i*512)),u+31+mul(30,icos(j*512)),v+31+mul(30,isin(j*512)));
  f_texquad(a[i],a[j],c[i],c[j],ornate?64:0,0,ornate?127:63,63);
  f_texquad(c[i],c[j],b[i],b[j],0,0,63,63);
 }
 tpage=save;
}
static void title_gem(int x,int y,int z){
 Pos t={x,y-58,z},b={x,y+20,z},p[6];
 for(int i=0;i<6;i++)p[i]=(Pos){x+mul(24,icos(i*683)),y,z+mul(24,isin(i*683))};
 for(int i=0;i<6;i++){int j=(i+1)%6;tri(t,p[i],p[j],(i&1)?0xf0cd00:0xffe652);tri(b,p[i],p[j],(i&1)?0xd0a406:0xe9c12b);}
}
/* Scene-specific approximate path, measured shot order (I 17.5–40.5).
 * Time and pose interpolation are a native attract animation, not a game replay.
 */
typedef struct {short t,x,y,z,yaw,head;} TitlePose;
static const TitlePose title_poses[]={
 {0,0,0,0,0,0},{120,0,0,0,480,0},{240,0,0,0,0,0},
 {315,120,-100,280,0,0},{390,460,-100,650,180,550},
 {480,610,-155,940,180,300},{570,780,-170,1350,512,300},
 {660,990,-165,1660,1024,1024},{750,1270,-130,1660,1024,1024},
 {870,1580,-60,1310,1536,1536},{960,1660,-100,1040,2048,2048},
 {1080,1660,-100,1040,2048,2048},{1170,1660,-100,1040,2304,2048},
 {1270,1470,-120,620,2304,2304},{1380,1120,-45,430,3072,3072},{1440,1120,-45,430,3072,3072}};
static void title_update(void){
 title_elapsed=((unsigned)VSync(-1)-title_epoch)%TITLE_LOOP;
 title_phase=title_elapsed<TITLE_VISIBLE?0:title_elapsed<TITLE_DEMO_START?1:title_elapsed<TITLE_DEMO_END?2:3;
 title_local=title_phase==2?title_elapsed-TITLE_DEMO_START:clamp(title_elapsed,0,TITLE_VISIBLE-1);
 title_label=title_phase==0?1:title_phase==2&&((title_local/30)&1)?2:0;
 if(title_phase==1||title_phase==3){alice_motion=0;return;}
 unsigned i=0;while(i+1<sizeof(title_poses)/sizeof(title_poses[0])-1&&title_local>=title_poses[i+1].t)i++;
 TitlePose a=title_poses[i],b=title_poses[i+1];int f=(title_local-a.t)*4096/(b.t-a.t);
 player=(Pos){a.x+mul(b.x-a.x,f),a.y+mul(b.y-a.y,f),a.z+mul(b.z-a.z,f)};
 // Arcs during the observed rock/platform traversal, estimated magnitude.
 if(i==2||i==3||i==5||i==12)player.y-=mul(95,isin(f/2));
 yaw=(a.yaw+mul(b.yaw-a.yaw,f))&4095;alice_heading=(a.head+mul(b.head-a.head,f))&4095;
 alice_motion=a.x!=b.x||a.z!=b.z;grounded=!(i==2||i==3||i==5||i==12);steps=title_local/2;
 title_route=i;
}
static void title_beam(Pos a,Pos b,int width,int material){
 if(!coarse_visible((a.x+b.x)/2,(a.z+b.z)/2,400))return;
 int dx=b.x-a.x,dz=b.z-a.z,den=abs_i(dx)+abs_i(dz);if(!den)return;
 int xx=dz*width/den,zz=-dx*width/den;
 Pos p={a.x-xx,a.y,a.z-zz},q={a.x+xx,a.y,a.z+zz},r={b.x-xx,b.y,b.z-zz},s={b.x+xx,b.y,b.z+zz};
 uint16_t old=tpage;tpage=title_world_page;
 int u=material==1?0:64,v=64;f_texquad(p,q,r,s,u,v,u+63,v+63);
 quad(p,r,(Pos){p.x,p.y+35,p.z},(Pos){r.x,r.y+35,r.z},material==1?0x66421e:0x182b28);
 quad(q,s,(Pos){q.x,q.y+35,q.z},(Pos){s.x,s.y+35,s.z},material==1?0x51391b:0x162522);tpage=old;
}
static void title_arch(void){
 int x=860,z=1650;
 if(!coarse_visible(x,z,650))return;
 uint16_t old=tpage;tpage=title_world_page;
 // Three green-blue carved panels, gold bordered ledge in I 25.5–27.5.
 for(int i=0;i<3;i++){int a=x-410+i*265;
 f_texquad((Pos){a,-830,z+180},(Pos){a+260,-830,z+180},(Pos){a,-160,z+180},(Pos){a+260,-160,z+180},64,0,127,63);
 f_texquad((Pos){a,-165,z-140},(Pos){a+260,-165,z-140},(Pos){a,-165,z+180},(Pos){a+260,-165,z+180},64,64,127,127);
 }
 tpage=old;
}
static void title_fall(int x,int z,int y,int width,int dy){
 if(!coarse_visible(x,z,width+200))return;
 uint16_t old=tpage;tpage=groundpage;
 for(int i=0;i<4;i++){int a=y+i*dy/4,b=y+(i+1)*dy/4;f_texquad((Pos){x-width,a,z},(Pos){x+width,a,z},(Pos){x-width,b,z+35},(Pos){x+width,b,z+35},208,232,255,255);}
 tpage=old;
}
static void title_moon(void){
 if(title_local<1120||title_local>=1310)return;
 int phase=title_local-1120,r=clamp(35+phase*2,35,310);Pos c={1660,-480,1005};
 // The circular face effect is a newly drawn translucent-looking billboard
 // in the native 3D world; no source-video pixels or reconstructed face mesh.
 int rx=view.m[0][0],rz=view.m[0][2],uy=view.m[1][1],ux=view.m[1][0],uz=view.m[1][2];
 Pos a={c.x-mul(r,rx)-mul(r,ux),c.y-mul(r,uy),c.z-mul(r,rz)-mul(r,uz)};
 Pos b={c.x+mul(r,rx)-mul(r,ux),c.y-mul(r,uy),c.z+mul(r,rz)-mul(r,uz)};
 Pos d={c.x-mul(r,rx)+mul(r,ux),c.y+mul(r,uy),c.z-mul(r,rz)+mul(r,uz)};
 Pos e={c.x+mul(r,rx)+mul(r,ux),c.y+mul(r,uy),c.z+mul(r,rz)+mul(r,uz)};
 uint16_t old=tpage;tpage=title_world_page;f_texquad(a,b,d,e,0,128,63,191);tpage=old;
}
static void title_world(void){
 uint16_t save=tpage;tpage=groundpage;ground_pass=1;texture_tint=0x70b0d0;
 for(int z=-1400;z<3500;z+=600)for(int x=-1400;x<3500;x+=600){
  if(abs_i(x+300-player.x)>2300||abs_i(z+300-player.z)>2300||!coarse_visible(x+300,z+300,600))continue;
  f_texquad((Pos){x,550,z},(Pos){x+600,550,z},(Pos){x,550,z+600},(Pos){x+600,550,z+600},208,208,255,231);
 }
 ground_pass=0;texture_tint=0;
 title_platform(0,0,0,295,550,0);title_platform(460,-100,650,155,650,0);title_platform(610,-155,940,165,705,0);
 title_platform(-550,100,800,115,450,0);title_platform(-720,-400,1300,145,950,0);
 title_platform(1450,-480,2450,145,1030,0);title_platform(1660,-100,1040,255,650,1);title_platform(1120,-45,430,205,600,1);
 title_arch();title_beam((Pos){610,-155,940},(Pos){780,-170,1350},105,1);
 title_beam((Pos){780,-170,1350},(Pos){990,-165,1660},105,1);
 title_beam((Pos){990,-165,1660},(Pos){1270,-130,1660},135,0);
 // Blue sloping ramp followed by the darker narrow connector.
 tpage=groundpage;f_texquad((Pos){1150,-130,1560},(Pos){1390,-130,1760},(Pos){1460,-60,1210},(Pos){1700,-60,1410},208,232,255,255);
 title_beam((Pos){1660,-100,1040},(Pos){1470,-120,620},75,0);
 title_beam((Pos){1470,-120,620},(Pos){1120,-45,430},75,0);
 title_fall(-650,1250,-400,100,950);title_fall(1450,2450,-480,140,1030);title_fall(1000,1950,-580,250,1130);
 if(title_local<390)title_gem(470,-175,650);if(title_local<570)title_gem(780,-245,1350);
 if(title_local<960){title_gem(1550,-155,1040);title_gem(1780,-155,1040);}
 if(title_local<1380)title_gem(1200,-130,430);
 title_moon();alice_draw();tpage=save;
}
static void menu_render(void){
 if(menu_state==MENU_TITLE){
  if(title_phase==1||title_phase==3){setRGB0(&db[active].draw,0,0,0);return;}
  setRGB0(&db[active].draw,5,5,50);title_world();
  int shade=116+mul(12,isin(title_local*17));
  ui_sprite(34,30,0,0,256,114,shade,1);
  if(title_label==2)ui_sprite(122,22,UI_DEMO,128,0);
  else if(title_label==1)ui_sprite(196,162,UI_NEWGAME,128,0);
 }else if(menu_state==MENU_SELECTOR||menu_state==MENU_UNAVAILABLE){
  setRGB0(&db[active].draw,5,5,50);
  ui_sprite(75,10,UI_HEADER,128,0);
  int c=menu_row==0?128:45;ui_sprite(108,144,UI_SUB,c,0);ui_number(subs[menu_sub],202,144,c);
  c=menu_row==1?128:45;
  if(menu_level<2)ui_sprite(132,165,UI_INTRO,c,0);else ui_sprite(132,165,UI_LEVEL,c,0);
  ui_number(menu_level%2,178,165,c);
  c=menu_row==2?128:45;ui_sprite(116,184,UI_AREA,c,0);ui_number(areas[menu_area],195,184,c);
  ui_sprite(135,208,UI_RETURN,menu_row==3?128:45,0);
 }else{
  setRGB0(&db[active].draw,0,0,0);
  ui_sprite(95,77,UI_CONTINUE,128,0);ui_sprite(41,128,UI_YES,menu_choice==0?128:42,0);ui_sprite(228,128,UI_NO,menu_choice==1?128:42,0);
 }
}
static void menu_play_a(unsigned keys){
 menu_state=MENU_PLAY;escort_mode=0;fire_mode=0;sand_mode=0;wing_mode=0;moon_mode=day_mode=cat_mode=cat_compare=0;menu_atlas_load(0);forest_reload_shared();forest_restore_face();forest_mode=1;player=(Pos){0,0,-115};
 vy=0;grounded=1;closeup=0;yaw=0;alice_heading=1024;b_controls=b_unarmed=0;
 lookaround=look_pitch=kick_timer=jump_age=double_used=peak=0;forest_compare=forest_sign=0;
 game_last=keys;
}
static void menu_play_cat(unsigned keys){
 menu_state=MENU_PLAY;escort_mode=0;fire_mode=0;sand_mode=0;wing_mode=0;moon_mode=day_mode=0;forest_mode=1;cat_mode=1;forest_compare=forest_sign=cat_compare=0;
 b_controls=b_unarmed=0;lookaround=look_pitch=kick_timer=jump_age=double_used=peak=0;
 cat_load_ground();cat_reset();game_last=keys;
}
static void menu_play_day(unsigned keys){
 menu_state=MENU_PLAY;escort_mode=0;fire_mode=0;sand_mode=0;wing_mode=0;moon_mode=0;day_mode=1;cat_mode=cat_compare=0;forest_mode=1;forest_compare=forest_sign=0;
 b_controls=b_unarmed=0;lookaround=look_pitch=kick_timer=jump_age=double_used=peak=0;day_load();game_last=keys;
}
static void menu_play_moon(unsigned keys){
 menu_state=MENU_PLAY;escort_mode=0;fire_mode=0;sand_mode=0;wing_mode=0;moon_mode=1;day_mode=cat_mode=cat_compare=0;forest_mode=1;forest_compare=forest_sign=0;
 b_controls=b_unarmed=0;lookaround=look_pitch=kick_timer=jump_age=double_used=peak=0;moon_load();game_last=keys;
}
static void menu_play_wing(unsigned keys){
 menu_state=MENU_PLAY;escort_mode=0;fire_mode=0;sand_mode=0;wing_mode=1;moon_mode=day_mode=cat_mode=cat_compare=0;forest_mode=1;forest_compare=forest_sign=0;
 b_controls=b_unarmed=0;lookaround=look_pitch=kick_timer=jump_age=double_used=peak=0;wing_load();game_last=keys;
}
static void menu_play_sand(unsigned keys){
 menu_state=MENU_PLAY;escort_mode=0;fire_mode=0;sand_mode=1;wing_mode=moon_mode=day_mode=cat_mode=cat_compare=0;forest_mode=1;forest_compare=forest_sign=0;
 b_controls=b_unarmed=0;lookaround=look_pitch=kick_timer=jump_age=double_used=peak=0;sand_load();game_last=keys;
}
static void menu_play_fire(unsigned keys){
 menu_state=MENU_PLAY;escort_mode=0;fire_mode=1;sand_mode=wing_mode=moon_mode=day_mode=cat_mode=cat_compare=0;forest_mode=1;forest_compare=forest_sign=0;
 b_controls=b_unarmed=0;lookaround=look_pitch=kick_timer=jump_age=double_used=peak=0;fire_load();game_last=keys;
}
static void menu_play_escort(unsigned keys){
 menu_state=MENU_PLAY;escort_mode=1;fire_mode=sand_mode=wing_mode=moon_mode=day_mode=cat_mode=cat_compare=0;forest_mode=1;forest_compare=forest_sign=0;
 b_controls=b_unarmed=0;lookaround=look_pitch=kick_timer=jump_age=double_used=peak=0;escort_load();game_last=keys;
}
static void menu_escort_return(unsigned keys){
 // C ends at the selector; cause unknown. Explicit development shortcut only.
 escort_mode=0;menu_state=MENU_SELECTOR;menu_row=3;menu_ticks=0;menu_last=keys;menu_atlas_load(1);
}
static void menu_wing_continue(unsigned keys){
 menu_state=MENU_CONTINUE;menu_choice=0;menu_last=keys;menu_ticks=0;menu_atlas_load(1);
}
static void menu_open(unsigned keys){
 menu_state=MENU_TITLE;menu_ticks=0;menu_last=keys;menu_atlas_load(1);title_begin();
 b_controls=b_unarmed=escort_mode=fire_mode=sand_mode=wing_mode=moon_mode=day_mode=cat_mode=cat_compare=0;forest_compare=0;forest_mode=1;
}
static void menu_step(unsigned keys){
 unsigned pressed=keys&~menu_last;menu_last=keys;menu_ticks++;
 if(pressed&PAD_TRIANGLE){menu_play_a(keys);return;}
 if(menu_state==MENU_TITLE){
  title_update();
  if((keys&(PAD_L1|PAD_R1))==(PAD_L1|PAD_R1)){menu_state=MENU_CONTINUE;menu_choice=0;return;}
  if(pressed&(PAD_CROSS|PAD_START)){menu_state=MENU_SELECTOR;menu_row=3;return;}
 }else if(menu_state==MENU_SELECTOR){
  if(pressed&PAD_UP)menu_row=(menu_row+3)&3;
  if(pressed&PAD_DOWN)menu_row=(menu_row+1)&3;
  int delta=!!(pressed&PAD_RIGHT)-!!(pressed&PAD_LEFT);
  if(delta){if(menu_row==0)menu_sub=(menu_sub+delta+6)%6;else if(menu_row==1)menu_level=(menu_level+delta+4)%4;else if(menu_row==2)menu_area=(menu_area+delta+16)%16;}
  if((pressed&PAD_CROSS)&&menu_row==3){if(subs[menu_sub]==6&&menu_level==3&&areas[menu_area]==1)menu_play_wing(keys);else if(subs[menu_sub]==6&&menu_level==3&&areas[menu_area]==2)menu_play_cat(keys);else if(subs[menu_sub]==6&&menu_level==3&&areas[menu_area]==5)menu_play_day(keys);else if(subs[menu_sub]==6&&menu_level==3&&areas[menu_area]==7)menu_play_sand(keys);else if(subs[menu_sub]==6&&menu_level==3&&areas[menu_area]==9)menu_play_fire(keys);else if(subs[menu_sub]==6&&menu_level==3&&areas[menu_area]==13)menu_play_escort(keys);else if(subs[menu_sub]==6&&menu_level==3&&areas[menu_area]==15)menu_play_moon(keys);else menu_state=MENU_UNAVAILABLE;}
  if(pressed&PAD_CIRCLE){menu_state=MENU_TITLE;menu_ticks=0;title_begin();}
 }else if(menu_state==MENU_UNAVAILABLE){
  if(pressed&(PAD_CROSS|PAD_CIRCLE))menu_state=MENU_SELECTOR;
 }else{
  if(pressed&(PAD_LEFT|PAD_RIGHT))menu_choice^=1;
  if(pressed&(PAD_CROSS|PAD_CIRCLE)){
   if(wing_mode&&wing_finish==2){
    if((pressed&PAD_CROSS)&&menu_choice==0)menu_play_wing(keys);
    else{wing_mode=0;menu_state=MENU_SELECTOR;menu_row=3;menu_ticks=0;}
   }else{menu_state=MENU_TITLE;menu_ticks=0;title_begin();}
  }
 }
}
