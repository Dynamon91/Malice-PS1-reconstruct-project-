/* C 6/1/13 opening 1308–1352: dark foliage, turquoise curved trunk,
 * carved blue pillar, mossy ledge, pale winged shape and visible escort caption.
 * Local geometry, climbing path and guide movement are independent estimates. */
#include "escort_textures.h"
static uint16_t escort_page;
static unsigned escort_root_seen,escort_pillar_seen,escort_tiers,escort_lands,escort_walls,escort_dialog,escort_dialog_start,escort_seen,escort_active,escort_moves;
static int escort_npc_x,escort_npc_z;
enum {ESCORT_END=2300};
static int escort_height(int x,int z){
 if(z< -250||z>ESCORT_END)return 9999;
 if(z<820)return abs_i(x)<=560?0:9999;
 if(z<1050)return abs_i(x)<=230?-50:9999;
 if(z<1270)return abs_i(x)<=205?-100:9999;
 if(z<1450)return abs_i(x)<=190?-150:9999;
 return abs_i(x)<=420?-185:9999;
}
static void escort_reset(void){
 player=(Pos){0,0,0};grounded=1;vy=0;yaw=0;alice_heading=0;alice_motion=0;steps=0;closeup=0;
 jump_age=peak=0;day_slash_timer=day_quake_timer=day_hurt_timer=day_riding=0;day_hp=5;day_damage=day_invuln=0;
 escort_root_seen=escort_pillar_seen=escort_tiers=escort_lands=escort_walls=escort_dialog=escort_dialog_start=escort_seen=escort_active=escort_moves=0;
 escort_npc_x=0;escort_npc_z=1770;
}
static void escort_load(void){
 RECT r={768,256,128,64};dialog_upload(&r,(PackedTexture)PACKED_TEXTURE(escort_atlas_rle));escort_page=getTPage(2,0,768,256);
 RECT p={640,168,256,48};dialog_upload(&p,(PackedTexture)PACKED_TEXTURE(escort_dialog_rle));
 day_alice_load();day_combat_load();escort_reset();
}
static void escort_step(unsigned keys,unsigned pressed){
 if(pressed&PAD_START){escort_reset();return;}
 if(escort_dialog){
  if((pressed&PAD_CROSS)&&(unsigned)VSync(-1)-escort_dialog_start>=60){escort_dialog=0;escort_active=1;}
  return;
 }
 if(day_slash_timer)day_slash_timer--;if(day_quake_timer)day_quake_timer--;
 if(pressed&PAD_SQUARE)day_slash_timer=16;if(pressed&PAD_CIRCLE)day_quake_timer=22;
 if(pressed&PAD_SELECT)closeup^=1;
 if(keys&PAD_L1)yaw=(yaw-32)&4095;if(keys&PAD_R1)yaw=(yaw+32)&4095;
 int dx=!!(keys&PAD_RIGHT)-!!(keys&PAD_LEFT),dz=!!(keys&PAD_UP)-!!(keys&PAD_DOWN);
 if((pressed&PAD_CROSS)&&grounded){grounded=0;vy=-21;jump_age=0;g_trace.jumps++;}
 int nx=player.x+mul(icos(yaw),dx*10)+mul(isin(yaw),dz*10),nz=player.z-mul(isin(yaw),dx*10)+mul(icos(yaw),dz*10);
 int h=escort_height(nx,nz);
 if(h!=9999&&((grounded&&abs_i(h-player.y)<=7)||(!grounded&&player.y<=h+1))){
  player.x=nx;player.z=nz;if(grounded)player.y=h;
 }else if(dx||dz){escort_walls++;g_trace.collisions++;}
 alice_motion=!!(dx||dz);if(alice_motion){steps++;int a=dz>0?(dx>0?512:dx<0?3584:0):dz<0?(dx>0?1536:dx<0?2560:2048):dx>0?1024:3072;alice_heading=(a+yaw)&4095;}
 if(!grounded){player.y+=vy;vy+=2;jump_age++;if(-player.y>peak)peak=-player.y;
  h=escort_height(player.x,player.z);
  if(player.y>=h&&vy>0){player.y=h;vy=0;grounded=1;escort_lands++;g_trace.landings++;
   if(h==-50)escort_tiers|=1;if(h==-100)escort_tiers|=2;if(h==-150)escort_tiers|=4;if(h==-185)escort_tiers|=8;}
 }
 if(player.z>300)escort_root_seen=1;
 if(player.z>750)escort_pillar_seen=1;
 if(!escort_seen&&grounded&&player.z>=1650&&abs_i(player.x)<160){
  escort_seen=1;escort_dialog=1;escort_dialog_start=(unsigned)VSync(-1);alice_motion=0;
 }
 // Only provisional near-player flutter after the documented request.
 if(escort_active){
  int tx=clamp(player.x+75,-345,345),tz=clamp(player.z+35,1525,ESCORT_END-30);
  int dx=clamp(tx-escort_npc_x,-6,6),dz=clamp(tz-escort_npc_z,-6,6);
  if(dx||dz){escort_npc_x+=dx;escort_npc_z+=dz;escort_moves++;}
 }
}
static void escort_quad(Pos a,Pos b,Pos c,Pos d,int mat){f_texquad(a,b,c,d,mat*32,0,mat*32+31,63);}
static void escort_floor(int x0,int x1,int z0,int z1,int h,int mat,int side){
 ground_pass=1;
 for(int z=z0;z<z1;z+=120){int zz=clamp(z+120,z0,z1);
  for(int x=x0;x<x1;x+=120){int xx=clamp(x+120,x0,x1);if(!coarse_visible((x+xx)/2,(z+zz)/2,150))continue;
   texture_shade=mat==2?112:95+(int)((x*x+z*13)&31);
   escort_quad((Pos){x,h,z},(Pos){xx,h,z},(Pos){x,h,zz},(Pos){xx,h,zz},mat);
  }
 }
 ground_pass=0;
 if(side){
  texture_shade=84;
  for(int z=z0;z<z1;z+=120){int zz=clamp(z+120,z0,z1);
   escort_quad((Pos){x0,h,z},(Pos){x0,h,zz},(Pos){x0,h+140,z},(Pos){x0,h+140,zz},2);
   escort_quad((Pos){x1,h,z},(Pos){x1,h,zz},(Pos){x1,h+140,z},(Pos){x1,h+140,zz},2);}
  for(int x=x0;x<x1;x+=120){int xx=clamp(x+120,x0,x1);
   escort_quad((Pos){x,h,z0},(Pos){xx,h,z0},(Pos){x,h+140,z0},(Pos){xx,h+140,z0},2);}
 }
 texture_shade=128;
}
static void escort_root(void){
 // Broad curved turquoise trunk arches over route, moss on upper visible edge.
 static const short xx[]={-650,-460,-235,0,235,460,650},yy[]={50,-200,-355,-415,-365,-205,50},zz[]={350,380,405,420,430,440,460};
 Pos r[7][10];for(int j=0;j<7;j++)for(int i=0;i<10;i++){int a=i*4096/10,rad=120+(j==0||j==6?40:0);r[j][i]=(Pos){xx[j],yy[j]+mul(rad,icos(a)),zz[j]+mul(rad,isin(a))};}
 for(int j=0;j<6;j++)for(int i=0;i<10;i++){int k=(i+1)%10;texture_shade=95+i*5;escort_quad(r[j][i],r[j][k],r[j+1][i],r[j+1][k],i>=3&&i<=6?3:1);}
 texture_shade=128;
}
static void escort_column(int x,int z,int base,int height,int r){
 if(!coarse_visible(x,z,r+210))return;
 Pos ring[8][10];static const short taper[]={112,96,81,106,82,104,88,120};
 for(int j=0;j<8;j++)for(int i=0;i<10;i++){int a=i*4096/10,rr=r*taper[j]/100;ring[j][i]=(Pos){x+mul(rr,icos(a)),base-j*height/7,z+mul(rr,isin(a))};}
 for(int j=0;j<7;j++)for(int i=0;i<10;i++){int k=(i+1)%10;texture_shade=70+i*5+(j&1)*10;escort_quad(ring[j][i],ring[j][k],ring[j+1][i],ring[j+1][k],2);}
 texture_shade=128;
}
static void escort_trunk(int x,int z,int h,int r){
 if(!coarse_visible(x,z,r+120))return;
 Pos p[3][8];for(int j=0;j<3;j++)for(int i=0;i<8;i++){int a=i*512,rr=r+(j==0?25:j==2?-15:0);
 p[j][i]=(Pos){x+mul(rr,icos(a))+j*25,-j*h/2,z+mul(rr,isin(a))};}
 for(int j=0;j<2;j++)for(int i=0;i<8;i++){int k=(i+1)&7;texture_shade=43+i*7;escort_quad(p[j][i],p[j][k],p[j+1][i],p[j+1][k],1);}texture_shade=128;
}
static void escort_npc_draw(void){
 if(player.z<1250)return;
 int x=escort_npc_x,z=escort_npc_z,y=-280+mul(10,isin(g_trace.frames*92)),flap=mul(22,isin(g_trace.frames*256));
 moon_polyball(x,y,z,20,0xaac7aa,0x53789d);
 for(int side=-1;side<=1;side+=2){
  Pos a={x+side*8,y,z},b={x+side*40,y-13-flap,z+16},c={x+side*83,y-8-flap*2,z+24},d={x+side*94,y+1-flap*2,z+10},e={x+side*77,y+16-flap*2,z-9},f={x+side*45,y+22-flap,z-27};
  tri(a,b,c,0xc0adf1);tri(a,c,d,0xb7a3df);tri(a,d,e,0x7768c3);tri(a,e,f,0xa28ad8);
  for(int i=0;i<5;i++){int dx=side*(43+i*9);Pos q={x+dx,y+9-flap*2,z-10+i*4};tri((Pos){x+dx,y-flap*2,z+4+i*4},q,(Pos){x+dx+side*12,y+15-flap*2,z-1+i*3},0xb4a4e4);}

 }
}
static void escort_dialog_draw(void){
 if(!escort_dialog)return;
 if(next+sizeof(TILE)+sizeof(POLY_FT4)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 int w=clamp(((int)((unsigned)VSync(-1)-escort_dialog_start))*5,1,256);
 POLY_FT4*p=(POLY_FT4*)next;setPolyFT4(p);setRGB0(p,128,128,128);
 setXY4(p,25,156,25+w,156,25,204,25+w,204);setUV4(p,0,168,w-1,168,0,215,w-1,215);p->tpage=getTPage(2,0,640,0);p->clut=0;addPrim(db[active].ot,p);next+=sizeof(*p);
 TILE*b=(TILE*)next;setTile(b);setRGB0(b,0,0,0);setXY0(b,0,150);setWH(b,320,75);addPrim(db[active].ot,b);next+=sizeof(*b);
}
static void escort_render(void){
 setRGB0(&db[active].draw,1,4,4);tpage=escort_page;texture_tint=0;
 escort_floor(-560,560,-250,820,0,0,0);
 escort_floor(-230,230,820,1050,-50,2,1);escort_floor(-205,205,1050,1270,-100,2,1);escort_floor(-190,190,1270,1450,-150,2,1);
 escort_floor(-420,420,1450,ESCORT_END,-185,3,1);
 // Do not let the near side of the arch hide Alice after crossing it.
 if(player.z<620||camera_eye.z>550)escort_root();
 escort_trunk(-645,730,1050,170);escort_trunk(650,930,1200,195);escort_trunk(-620,1800,1200,145);escort_trunk(650,2100,1180,200);
 escort_column(-280,1250,95,700,110);escort_column(290,1530,30,730,125);escort_column(-370,2050,0,760,140);
 // Moss-covered upper caps and strands, decoration only.
 for(int i=0;i<7;i++){int x=-350+i*110,z=1470;texture_shade=102;escort_quad((Pos){x,-185,z},(Pos){x+73,-185,z},(Pos){x,-110,z+5},(Pos){x+58,-128,z+5},3);}
 texture_shade=128;
 int sy=escort_height(player.x,player.z)-2;Pos q={player.x,sy,player.z};
 for(int i=0;i<8;i++){int a=i*512,b=a+512;tri(q,(Pos){q.x+mul(35,icos(a)),sy,q.z+mul(23,isin(a))},(Pos){q.x+mul(35,icos(b)),sy,q.z+mul(23,isin(b))},0x09120b);}
 escort_npc_draw();alice_draw();day_health_hud();escort_dialog_draw();
}
