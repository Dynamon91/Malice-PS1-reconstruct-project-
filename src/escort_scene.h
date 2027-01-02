/* C 6/1/13 opening 1308–1352: dark foliage, turquoise curved trunk,
 * carved blue pillar, mossy ledge, pale winged shape and visible escort caption.
 * Local geometry, climbing path and guide movement are independent estimates. */
#include "escort_textures.h"
#include "escort_green_textures.h"
#include "escort_pillar_texture.h"
#include "escort_root_texture.h"
#include "escort_left_stone_texture.h"
#include "escort_stone_texture.h"
#include "escort_arch_texture.h"
#include "escort_final_trunk_texture.h"
static uint16_t escort_page,escort_green_page;
static unsigned escort_root_seen,escort_pillar_seen,escort_tiers,escort_lands,escort_walls,escort_dialog,escort_dialog_start,escort_seen,escort_active,escort_moves;
static int escort_npc_x,escort_npc_z;
static unsigned escort_late,escort_voids,escort_gold_mask,escort_gold_flash,escort_gold_last,escort_foe_stage,escort_foe_tick,escort_foe_contacts,escort_foe_hits,escort_foe_flash,escort_flowers,escort_stone;
static int escort_foe_x,escort_foe_z;
static Pos escort_safe;
static unsigned escort_inner,escort_green,escort_stem,escort_lower,escort_upper,escort_newlands;
static unsigned escort_leaf_seen,escort_lastlower,escort_lastupper,escort_laststem,escort_return_state,escort_return_tick;
enum {ESCORT_END=9100,ESCORT_GEMS=4};
static const short escort_gx[]={0,250,-120,180},escort_gz[]={2660,3240,3440,5500};
static int escort_gap(int x,int z){return abs_i(x)<=420&&z>2300&&z<2440;}
#include "escort_left_stone_clearance.h"
static int escort_stone_cell(int x,int z){
 unsigned lo=stone_rows[z],hi=stone_rows[z+1]-1;
 while(lo<hi){unsigned mid=(lo+hi)>>1;if(x<=stone_runs[mid*2])hi=mid;else lo=mid+1;}
 return -(int)stone_runs[lo*2+1];
}
static __attribute__((noinline)) int escort_stone_floor(int x,int z){
 if(x<STONE_X0||x>STONE_X0+(STONE_NX-1)*10||z<STONE_Z0||z>STONE_Z0+(STONE_NZ-1)*10)return 0;
 int ix=(x-STONE_X0)/10,iz=(z-STONE_Z0)/10,j=clamp(ix+1,0,STONE_NX-1),k=clamp(iz+1,0,STONE_NZ-1);
 int a=escort_stone_cell(ix,iz),b=escort_stone_cell(j,iz),c=escort_stone_cell(ix,k),d=escort_stone_cell(j,k);
 if(b<a)a=b;if(c<a)a=c;if(d<a)a=d;return a;
}
static int escort_height(int x,int z){
 if(z< -250||z>ESCORT_END)return 9999;
 if(z<820)return abs_i(x)<=560?escort_stone_floor(x,z):9999;
 if(z<1050)return abs_i(x)<=230?-50:9999;
 if(z<1270)return abs_i(x)<=205?-100:9999;
 if(z<1450)return abs_i(x)<=190?-150:9999;
 if(z<=2300)return abs_i(x)<=420?-185:9999;
 if(z<2440)return 9999;
 if(z<3290)return abs_i(x)<=560?-185:9999;
 if(z<3750)return abs_i(x)<=420?-185:9999;
 if(z<4310)return abs_i(x)<=470?-185:9999;
 if(z<5050)return abs_i(x)<=260?-215:9999;
 if(z<5280)return abs_i(x)<=240?-260:9999;
 if(z<6050)return abs_i(x)<=570?-290:9999;
 if(z<6220)return abs_i(x)<=280?-220:9999;
 if(z<7800)return abs_i(x)<=510?-290:9999;
 if(z<8000)return abs_i(x)<=280?-230:9999;
 return abs_i(x)<=500?-290:9999;
}
static void escort_reset(void){
 player=(Pos){0,0,0};grounded=1;vy=0;yaw=0;alice_heading=0;alice_motion=0;steps=0;closeup=0;
 jump_age=peak=0;day_slash_timer=day_quake_timer=day_hurt_timer=day_riding=0;day_hp=5;day_damage=day_invuln=0;
 escort_root_seen=escort_pillar_seen=escort_tiers=escort_lands=escort_walls=escort_dialog=escort_dialog_start=escort_seen=escort_active=escort_moves=0;
 escort_npc_x=0;escort_npc_z=1770;escort_safe=player;
 escort_late=escort_voids=escort_gold_mask=escort_gold_flash=escort_gold_last=escort_foe_stage=escort_foe_tick=escort_foe_contacts=escort_foe_hits=escort_foe_flash=escort_flowers=escort_stone=0;escort_foe_x=280;escort_foe_z=2770;escort_inner=escort_green=escort_stem=escort_lower=escort_upper=escort_newlands=0;
 escort_leaf_seen=escort_lastlower=escort_lastupper=escort_laststem=escort_return_state=escort_return_tick=0;
}
static void escort_load(void){
 RECT r={768,256,128,64};dialog_upload(&r,(PackedTexture)PACKED_TEXTURE(escort_atlas_rle));escort_page=getTPage(2,0,768,256);
 RECT col={768,320,32,64};dialog_upload(&col,(PackedTexture)PACKED_TEXTURE(escort_pillar_rle));
 RECT root={800,320,96,64};dialog_upload(&root,(PackedTexture)PACKED_TEXTURE(escort_root_rle));
 RECT stone={896,320,64,64};dialog_upload(&stone,(PackedTexture)PACKED_TEXTURE(escort_stone_rle));
 RECT finaltrunk={768,384,64,64};dialog_upload(&finaltrunk,(PackedTexture)PACKED_TEXTURE(escort_final_trunk_rle));
 RECT arch={896,384,64,64};dialog_upload(&arch,(PackedTexture)PACKED_TEXTURE(escort_arch_rle));
 RECT g={896,256,64,64};dialog_upload(&g,(PackedTexture)PACKED_TEXTURE(escort_green_rle));escort_green_page=getTPage(2,0,896,256);
 RECT rock={960,256,32,64};dialog_upload(&rock,(PackedTexture)PACKED_TEXTURE(escort_left_stone_rle));
 RECT p={640,168,256,48};dialog_upload(&p,(PackedTexture)PACKED_TEXTURE(escort_dialog_rle));
 day_alice_load();day_combat_load();escort_reset();
}
static void escort_encounter(unsigned pressed){
 if(escort_gold_flash)escort_gold_flash--;if(escort_foe_flash)escort_foe_flash--;
 for(int i=0;i<ESCORT_GEMS;i++)if(!(escort_gold_mask&(1u<<i))){
  int dx=player.x-escort_gx[i],dz=player.z-escort_gz[i];
  if(dx*dx+dz*dz<65*65&&abs_i(player.y+(i==3?290:185))<95){escort_gold_mask|=1u<<i;escort_gold_last=i;escort_gold_flash=24;}
 }
 if(!escort_foe_stage&&player.z>=2600){escort_foe_stage=1;escort_foe_tick=0;}
 if(escort_foe_stage==3&&player.z>=3150){escort_foe_stage=4;escort_foe_tick=0;}
 if(escort_foe_stage==1||escort_foe_stage==4){
  escort_foe_tick++;
  int dx=player.x-escort_foe_x,dz=player.z-escort_foe_z;
  escort_foe_x+=clamp(dx,-4,4);escort_foe_z+=clamp(dz,-4,4);
  dx=player.x-escort_foe_x;dz=player.z-escort_foe_z;
  if((pressed&(PAD_SQUARE|PAD_CIRCLE))&&dx*dx+dz*dz<165*165){escort_foe_hits++;escort_foe_flash=24;}
  // Local staged contacts, not recovered original enemy AI.
  // C1371 red feedback remains 5/5; C1381 displays 4/5.
  if(escort_foe_tick>15&&dx*dx+dz*dz<76*76&&abs_i(player.y+185)<100){
   escort_foe_contacts++;day_hurt_timer=22;day_invuln=45;escort_foe_flash=20;
   if(escort_foe_stage==1){escort_foe_stage=2;escort_foe_tick=0;}
   else{if(day_hp)day_hp--;day_damage++;escort_foe_stage=5;escort_foe_tick=0;}
  }
 }else if(escort_foe_stage==2){
  if(++escort_foe_tick>=32){escort_foe_stage=3;escort_foe_x=220;escort_foe_z=3350;}
  else{escort_foe_x+=4;escort_foe_z+=4;}
 }else if(escort_foe_stage==5){
  if(escort_foe_tick<36){escort_foe_tick++;escort_foe_x+=4;escort_foe_z+=3;}
 }
}
/* A native body vertex audit (bat excluded) measured peak horizontal
 * radius 104.3 units during walking, stationary poses and jumps.
 * Preserve the existing floor height and follower logic; reserve a
 * conservative 112-unit player clearance from the reconstructed blue
 * corridor panels (x +/-260, z 4340..5050), including both end caps. */
/* C1328–1332: visibly bent, alternating bulb-and-rim blue columns.
 * Independent source-guided geometry; share centers with clearance.
 * The tall columns cannot be jumped over in this reconstructed area. */
static const short escort_col_x[]={-280,290,-370},escort_col_z[]={1250,1530,2050},escort_col_base[]={95,30,0},escort_col_height[]={700,730,760},escort_col_radius[]={110,125,140};
static const short escort_col_y[]={0,5,18,29,33,45,57,62,81,100};
static const short escort_col_taper[]={105,118,92,115,91,111,85,116,94,105};
static const short escort_col_bend[]={0,4,19,29,34,48,56,67,79,90};
static const short escort_col_drift[]={0,-6,-13,-9,-5,9,16,24,29,36};
static Pos escort_col_center(int id,int j){
 int sign=escort_col_x[id]<0?-1:1;
 return (Pos){escort_col_x[id]+sign*escort_col_bend[j],escort_col_base[id]-escort_col_height[id]*escort_col_y[j]/100,escort_col_z[id]+escort_col_drift[j]};
}
static int escort_column_clear(int x,int z){
 /* Conservative capsule union of the outward-curved ring centerline,
  * with the measured native body radius 104.3 plus 8 units. */
 for(int id=0;id<3;id++){
  if(abs_i(x-escort_col_x[id])>420||abs_i(z-escort_col_z[id])>360)continue;
  for(int j=0;j<9;j++){
   Pos a=escort_col_center(id,j),b=escort_col_center(id,j+1);
   int dx=b.x-a.x,dz=b.z-a.z,n=dx*dx+dz*dz;
   int t=(x-a.x)*dx+(z-a.z)*dz;
   t=clamp(t,0,n);
   int cx=a.x+(n?dx*t/n:0),cz=a.z+(n?dz*t/n:0);
   int r=escort_col_radius[id]*(escort_col_taper[j]>escort_col_taper[j+1]?escort_col_taper[j]:escort_col_taper[j+1])/100+112;
   dx=x-cx;dz=z-cz;if(dx*dx+dz*dz<r*r)return 0;
  }
 }return 1;
}
static int escort_player_wall_clear(int x,int z){
 return z<4228||z>5162||abs_i(x)<=148;
}
/* Static conservative body clearance from the reconstructed root mesh
 * and measured native per-height body envelope. Rows are losslessly
 * run encoded; normal centered walking and the later route remain open.
 * Unknown original collision behavior is not claimed. */
#include "escort_root_clearance.h"
static int escort_root_cell(int x,int z){
 unsigned lo=root_clear_rows[z],hi=root_clear_rows[z+1]-1;
 while(lo<hi){unsigned mid=(lo+hi)>>1;if(x<=root_clear_runs[mid*2])hi=mid;else lo=mid+1;}
 return (int)root_clear_runs[lo*2+1]-144;
}
static int escort_root_limit(int x,int z){
 if(x<ROOT_CLEAR_X0||x>ROOT_CLEAR_X0+(ROOT_CLEAR_NX-1)*ROOT_CLEAR_STEP||z<ROOT_CLEAR_Z0||z>ROOT_CLEAR_Z0+(ROOT_CLEAR_NZ-1)*ROOT_CLEAR_STEP)return -144;
 int ix=(x-ROOT_CLEAR_X0)/ROOT_CLEAR_STEP,iz=(z-ROOT_CLEAR_Z0)/ROOT_CLEAR_STEP;
 int j=clamp(ix+1,0,ROOT_CLEAR_NX-1),k=clamp(iz+1,0,ROOT_CLEAR_NZ-1),a=escort_root_cell(ix,iz),b=escort_root_cell(j,iz),c=escort_root_cell(ix,k),d=escort_root_cell(j,k);
 if(b>a)a=b;if(c>a)a=c;if(d>a)a=d;return a;
}
static void escort_step(unsigned keys,unsigned pressed){
 if(escort_return_state){if(escort_return_state==1&&++escort_return_tick>=32)escort_return_state=2;return;}
 if(pressed&PAD_START){escort_reset();return;}
 if(escort_dialog){
  if((pressed&PAD_CROSS)&&(unsigned)VSync(-1)-escort_dialog_start>=60){escort_dialog=0;escort_active=1;}
  return;
 }
 if(day_hurt_timer)day_hurt_timer--;if(day_invuln)day_invuln--;if(day_slash_timer)day_slash_timer--;if(day_quake_timer)day_quake_timer--;
 if(pressed&PAD_SQUARE)day_slash_timer=16;if(pressed&PAD_CIRCLE)day_quake_timer=22;
 if(pressed&PAD_SELECT)closeup^=1;
 if(keys&PAD_L1)yaw=(yaw-32)&4095;if(keys&PAD_R1)yaw=(yaw+32)&4095;
 int dx=!!(keys&PAD_RIGHT)-!!(keys&PAD_LEFT),dz=!!(keys&PAD_UP)-!!(keys&PAD_DOWN);
 if((pressed&PAD_CROSS)&&grounded){grounded=0;vy=-21;jump_age=0;g_trace.jumps++;}
 int oldx=player.x,oldz=player.z;
 int nx=player.x+mul(icos(yaw),dx*10)+mul(isin(yaw),dz*10),nz=player.z-mul(isin(yaw),dx*10)+mul(icos(yaw),dz*10);
 int h=escort_height(nx,nz);
 int rootlimit=(nz>=100&&nz<=800)?escort_root_limit(nx,nz):-144;
 if(escort_player_wall_clear(nx,nz)&&escort_column_clear(nx,nz)&&(nz<100||nz>800||(player.y>=rootlimit&&h>=rootlimit))&&((h!=9999&&((grounded&&abs_i(h-player.y)<=7)||(!grounded&&player.y<=h+1)))||(!grounded&&escort_gap(nx,nz)))){
  player.x=nx;player.z=nz;if(grounded)player.y=h;
 }else if(dx||dz){escort_walls++;g_trace.collisions++;}
 // Motion follows accepted displacement while grounded, but intended
 // facing and directional airborne poses are retained.
 int moved=player.x!=oldx||player.z!=oldz;
 alice_motion=!!(dx||dz)&&(!grounded||moved);
 if(dx||dz){if(alice_motion)steps++;int a=dz>0?(dx>0?512:dx<0?3584:0):dz<0?(dx>0?1536:dx<0?2560:2048):dx>0?1024:3072;alice_heading=(a+yaw)&4095;}
 if(!grounded){player.y+=vy;vy+=2;jump_age++;if(player.z>=100&&player.z<=800){int limit=escort_root_limit(player.x,player.z);if(limit>-144&&player.y<limit){player.y=limit;if(vy<0)vy=0;}}if(-player.y>peak)peak=-player.y;
  h=escort_height(player.x,player.z);
  if(h!=9999&&player.y>=h&&vy>0){player.y=h;vy=0;grounded=1;escort_lands++;g_trace.landings++;
   if(player.z>=5050)escort_newlands++;if(h==-50)escort_tiers|=1;if(h==-100)escort_tiers|=2;if(h==-150)escort_tiers|=4;if(h==-185)escort_tiers|=8;}
  else if(player.y>escort_safe.y+230){player=escort_safe;grounded=1;vy=0;escort_voids++;}
 }
 if(grounded)escort_safe=player;
 if(player.z>=2440)escort_late=1;
 if(player.z>=3850&&abs_i(player.x)<300)escort_flowers=1;
 if(player.z>=4310&&player.y==-215)escort_stone=1;
 if(player.z>=4750&&player.z<5050)escort_inner=1;
 if(player.z>=5280&&player.z<6050&&player.y==-290)escort_green=1;
 if(player.z>=5820&&player.z<6050&&abs_i(player.x)<300)escort_stem=1;
 if(player.z>=6050&&player.z<6220&&player.y==-220)escort_lower=1;
 if(player.z>=6220&&player.y==-290)escort_upper=1;
 if(player.z>=7200&&player.z<=7500&&abs_i(player.x-160)<240)escort_leaf_seen=1;
 if(player.z>=7800&&player.z<8000&&player.y==-230)escort_lastlower=1;
 if(player.z>=8000&&player.y==-290)escort_lastupper=1;
 if(player.z>=8640&&abs_i(player.x)<300)escort_laststem=1;
 escort_encounter(pressed);
 if(player.z>300)escort_root_seen=1;
 if(player.z>750)escort_pillar_seen=1;
 if(!escort_seen&&grounded&&player.z>=1650&&abs_i(player.x)<160){
  escort_seen=1;escort_dialog=1;escort_dialog_start=(unsigned)VSync(-1);alice_motion=0;
 }
 // Only provisional near-player flutter after the documented request.
 if(escort_active){
  int tx=clamp(player.x+75,-345,345),tz=clamp(player.z+35,1525,ESCORT_END-30);
  /* The recreated solid inner corridor faces start at x +/-260, z 4340..5050.
   * The wing tips extend at most 93 units along either horizontal axis. Keep its center
   * inside +/-162 before any tip reaches either wall. This is local
   * follower clearance, not a reconstruction of original quest AI. */
  int inside=escort_npc_z>=4240&&escort_npc_z<=5150;
  if(inside||(tz>=4240&&tz<=5150))tx=clamp(tx,-162,162);
  int dx=clamp(tx-escort_npc_x,-6,6),dz=clamp(tz-escort_npc_z,-6,6);
  int nx=escort_npc_x+dx,nz=escort_npc_z+dz;
  if(nz>=4240&&nz<=5150&&abs_i(nx)>162){
   // At an end of the passage, let the follower turn inward before
   // crossing; never snap its position or alter Alice's collision.
   if(escort_npc_z<4240)nz=4239;
   else if(escort_npc_z>5150)nz=5151;
   else nz=escort_npc_z;
  }
  if(nx!=escort_npc_x||nz!=escort_npc_z){escort_npc_x=nx;escort_npc_z=nz;escort_moves++;}
 }
}
/* Local dark corridor draw distance; avoid submitting wholly distant
 * geometry when the free camera looks back across the complete map. */
static int escort_far(Pos a,Pos b,Pos c,int limit){return player.z>=4750&&depth(a)>limit&&depth(b)>limit&&depth(c)>limit;}
static void escort_quad(Pos a,Pos b,Pos c,Pos d,int mat){if(escort_far(a,b,c,2500)&&depth(d)>2500)return;
 if(mat>=4){int u=128+(mat-4)*32;f_texquad(a,b,c,d,u,64,u+31,127);}
 else f_texquad(a,b,c,d,mat*32,0,mat*32+31,63);
}
static void escort_floor(int x0,int x1,int z0,int z1,int h,int mat,int side){
 ground_pass=1;
 for(int z=z0;z<z1;z+=120){int zz=clamp(z+120,z0,z1);
  for(int x=x0;x<x1;x+=120){int xx=clamp(x+120,x0,x1);if(!coarse_visible((x+xx)/2,(z+zz)/2,150))continue;
   texture_shade=mat==2?112:mat==4?(z<4490?150:z<4870?150-(z-4490)*80/380:z<5050?70:84+(z-5050)*28/230):95+(int)((x*x+z*13)&31);
   // C1314–1325: deep almost-black forest floor below the bright
   // turquoise root; C1329–1338: a modest localized green pool on
   // the raised mossy ledge. Keep the carved blue stone and later
   // clearings unchanged. Geometry, collision and texture stay intact.
   if((mat==0||mat==3)&&z<2440){
    int noise=(x*x+z*13)&15;
    if(z<820){
     texture_shade=31+(noise>>1);
     if(z>=240&&z<660&&abs_i(x)<280)texture_shade+=9;
    }else if(z>=1450){
     int light=abs_i(x+120)+abs_i(z-1740);
     texture_shade=47+(noise>>1)+clamp((440-light)/20,0,18);
    }
   }
   if(mat==4){int flip=((x/120)^(z/120))&1;f_texquad((Pos){x,h,z},(Pos){xx,h,z},(Pos){x,h,zz},(Pos){xx,h,zz},flip?159:128,64,flip?128:159,127);}
   else escort_quad((Pos){x,h,z},(Pos){xx,h,z},(Pos){x,h,zz},(Pos){xx,h,zz},mat);
  }
 }
 ground_pass=0;
 if(side){
  texture_shade=84;
  for(int z=z0;z<z1;z+=120){int zz=clamp(z+120,z0,z1);
   escort_quad((Pos){x0,h,z},(Pos){x0,h,zz},(Pos){x0,h+140,z},(Pos){x0,h+140,zz},mat==4?5:2);
   escort_quad((Pos){x1,h,z},(Pos){x1,h,zz},(Pos){x1,h+140,z},(Pos){x1,h+140,zz},mat==4?5:2);}
  if(side==1)for(int x=x0;x<x1;x+=120){int xx=clamp(x+120,x0,x1);
   escort_quad((Pos){x,h,z0},(Pos){xx,h,z0},(Pos){x,h+140,z0},(Pos){xx,h+140,z0},mat==4?5:2);}
 }
 texture_shade=128;
}
/* C1312–1317 shows a low, elongated dark indigo stone beside the
 * left approach to the turquoise root. Only the visible form is known;
 * placement and concealed shape are independent candidate estimates.
 * Support height uses a conservative map from these triangles, not recovered collision data. */
static __attribute__((noinline)) void escort_left_stone(void){
 if(!coarse_visible(-295,90,280))return;
 static const short vx[8]={-350,-275,-222,-235,-285,-350,-387,-392};
 static const short vz[8]={-154,-118,-8,152,282,260,131,-22};
 static const short tx[8]={-332,-284,-263,-271,-299,-344,-359,-361};
 static const short tz[8]={-92,-67,10,140,214,191,109,-10};
 static const short ty[8]={-31,-44,-51,-48,-32,-30,-41,-36};
 Pos rim[8],top[8];for(int i=0;i<8;i++){rim[i]=(Pos){vx[i],0,vz[i]};top[i]=(Pos){tx[i],ty[i],tz[i]};}
 Pos c={-314,-53,51};
 uint16_t old=tpage;tpage=getTPage(2,0,960,256);
 for(int i=0;i<8;i++){int j=(i+1)&7;
  int u=(top[i].x+392)*31/170,v=(top[i].z+154)*63/436;
  int uu=(top[j].x+392)*31/170,vv=(top[j].z+154)*63/436;
  int ru=(rim[i].x+392)*31/170,rv=(rim[i].z+154)*63/436;
  int rru=(rim[j].x+392)*31/170,rrv=(rim[j].z+154)*63/436;
  texture_shade=82;ttri(top[i],top[j],c,u,v,uu,vv,14,30);
  texture_shade=57;ttri(rim[i],rim[j],top[i],ru,rv,rru,rrv,u,v);
  ttri(rim[j],top[j],top[i],rru,rrv,uu,vv,u,v);
 }
 texture_shade=128;tpage=old;
}
static void escort_root(void){
 // C1313.5/1314/1314.5: asymmetric root sweeps from a thin
 // low left limb into a broad high right trunk, rather than a
 // symmetric round arch. Preserve center route and old UV layout;
 // exact hidden root cross-section remains an independent estimate.
 static const short xx[]={-690,-500,-275,-55,170,420,710},yy[]={15,-110,-320,-475,-515,-435,-350},zz[]={400,395,405,420,435,450,475};
 static const short ry[]={65,90,120,140,165,245,390},rz[]={70,100,120,140,170,205,245};
 Pos r[7][10];for(int j=0;j<7;j++)for(int i=0;i<10;i++){int a=i*4096/10;r[j][i]=(Pos){xx[j],yy[j]+mul(ry[j],icos(a)),zz[j]+mul(rz[j],isin(a))};}
 for(int j=0;j<6;j++)for(int i=0;i<10;i++){int k=(i+1)%10;texture_shade=95+i*5;int u0=i==2?64:i==7?95:(i>=3&&i<=6?96:32),u1=i==7?64:u0+31;f_texquad(r[j][i],r[j][k],r[j+1][i],r[j+1][k],u0,j&1?127:64,u1,j&1?64:127);}
 texture_shade=128;
}
static __attribute__((noinline)) void escort_curved_column(int id){
 int x=escort_col_x[id],z=escort_col_z[id],r=escort_col_radius[id];
 if(!coarse_visible(x,z,r+210))return;
 Pos ring[10][8];
 for(int j=0;j<10;j++){Pos c=escort_col_center(id,j);for(int i=0;i<8;i++){int a=i*512,rr=r*escort_col_taper[j]/100;ring[j][i]=(Pos){c.x+mul(rr,icos(a)),c.y,c.z+mul(rr,isin(a))};}}
 for(int j=0;j<9;j++)for(int i=0;i<8;i++){int k=(i+1)&7;int shade=70+i*6+(j&1)*10;texture_tint=((shade*72/100)<<16)|((shade*92/100)<<8)|(shade*96/100);f_texquad(ring[j][i],ring[j][k],ring[j+1][i],ring[j+1][k],0,64,31,127);}
 texture_tint=0;texture_shade=128;
}
static void escort_column(int x,int z,int base,int height,int r){
 if(!coarse_visible(x,z,r+210))return;
 Pos ring[8][10];static const short taper[]={112,96,81,106,82,104,88,120};
 for(int j=0;j<8;j++)for(int i=0;i<10;i++){int a=i*4096/10,rr=r*taper[j]/100;ring[j][i]=(Pos){x+mul(rr,icos(a)),base-j*height/7,z+mul(rr,isin(a))};}
 for(int j=0;j<7;j++)for(int i=0;i<10;i++){int k=(i+1)%10;texture_shade=70+i*5+(j&1)*10;f_texquad(ring[j][i],ring[j][k],ring[j+1][i],ring[j+1][k],0,64,31,127);}
 texture_shade=128;
}
static void escort_trunk(int x,int z,int h,int r){
 if(!coarse_visible(x,z,r+120))return;
 Pos p[3][8];for(int j=0;j<3;j++)for(int i=0;i<8;i++){int a=i*512,rr=r+(j==0?25:j==2?-15:0);
 p[j][i]=(Pos){x+mul(rr,icos(a))+j*25,-j*h/2,z+mul(rr,isin(a))};}
 for(int j=0;j<2;j++)for(int i=0;i<8;i++){int k=(i+1)&7;texture_shade=43+i*7;escort_quad(p[j][i],p[j][k],p[j+1][i],p[j+1][k],1);}texture_shade=128;
}
/* C1336.5–1338.5 and 1349.5–1350.5: three broad fringed fans
 * are repeatedly visible around the upright purple cup. The older
 * fourth fan was explicitly inferred; remove it from this interpretation.
 * Preserve local world root, bob/flap timing and existing escort logic. */
static void escort_npc_draw(void){
 if(player.z<1250)return;
 int x=escort_npc_x,z=escort_npc_z,h=escort_height(x,z);if(h==9999)h=player.y;
 int y=h-95+mul(10,isin(g_trace.frames*92)),flap=mul(22,isin(g_trace.frames*256));
 // Three small pointed teal sepals between the broad indigo fans.
 static const short sc[3]={2048,2048,-4096},ss[3]={3547,-3547,0};
 for(int i=0;i<3;i++){
  int cs=sc[i],sn=ss[i];
  Pos a={x+mul(7,sn),y+7,z+mul(7,cs)},b={x+mul(60,sn)+mul(13,cs),y+9-flap/2,z+mul(60,cs)-mul(13,sn)},
      c={x+mul(78,sn),y+10-flap,z+mul(78,cs)},d={x+mul(60,sn)-mul(13,cs),y+9-flap/2,z+mul(60,cs)+mul(13,sn)};
  tri(a,b,c,0x245d70);tri(a,c,d,0x184558);
 }
 // Source-local periwinkle in the dark scene, rather than near-white.
 // Actual horizontal axis extent remains at most 93 units, preserving
 // the previously verified 162-center corridor clearance.
 static const short rad[13]={40,63,76,87,83,91,84,91,83,87,76,63,40};
 static const short tan[13]={-20,-30,-38,-34,-24,-14,0,14,24,34,38,30,20};
 static const unsigned petal_col[12]={0x26366c,0x293d91,0x3046a8,0x293a92,0x3046ad,0x2d3f9f,0x334ab4,0x2d419e,0x2b3c97,0x3045a5,0x2b3b91,0x26356e};
 static const short fc[3]={4096,-2048,-2048},fs[3]={0,3547,-3547};
 for(int i=0;i<3;i++){
  int cs=fc[i],sn=fs[i];
  Pos o[13],root={x+mul(10,sn),y+4,z+mul(10,cs)};
  for(int j=0;j<13;j++){
   int u=tan[j],v=rad[j],dx=mul(u,cs)+mul(v,sn),dz=mul(v,cs)-mul(u,sn);
   o[j]=(Pos){x+dx,y+9+(j&1?3:0)-flap*2+(i==1?3:i==2?-3:0),z+dz};
  }
  for(int j=0;j<12;j++)tri(root,o[j],o[j+1],petal_col[j]);
 }
 // Small purple cup/center with pale blue rim; hidden underside inferred.
 static const short ox[6]={20,10,-10,-20,-10,10},oz[6]={0,17,17,0,-17,-17};
 static const short ix[6]={12,6,-6,-12,-6,6},iz[6]={0,10,10,0,-10,-10};
 Pos rim[6],inside[6],bottom={x,y+13,z},well={x,y-3,z};
 for(int i=0;i<6;i++){rim[i]=(Pos){x+ox[i],y-12,z+oz[i]};inside[i]=(Pos){x+ix[i],y-11,z+iz[i]};}
 for(int i=0;i<6;i++){int k=(i+1)%6;tri(bottom,rim[i],rim[k],i&1?0x75539d:0x5664ad);tri(rim[i],inside[i],rim[k],i&1?0xaac7e3:0x90b4dc);tri(rim[k],inside[i],inside[k],0x819bd0);tri(inside[i],well,inside[k],i&1?0x48336f:0x35265f);}
}
static void escort_dialog_draw(void){
 if(!escort_dialog)return;
 if(next+sizeof(TILE)+sizeof(POLY_FT4)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 int w=clamp(((int)((unsigned)VSync(-1)-escort_dialog_start))*5,1,256);
 POLY_FT4*p=(POLY_FT4*)next;setPolyFT4(p);setRGB0(p,128,128,128);
 setXY4(p,22,168,22+w*282/256,168,22,222,22+w*282/256,222);setUV4(p,0,168,w-1,168,0,215,w-1,215);p->tpage=getTPage(2,0,640,0);p->clut=0;addPrim(db[active].ot,p);next+=sizeof(*p);
 TILE*b=(TILE*)next;setTile(b);setRGB0(b,0,0,0);setXY0(b,0,165);setWH(b,320,64);addPrim(db[active].ot,b);next+=sizeof(*b);
}
/* C1357.25/1370.00/1370.50: distinct bright angular
 * form. Faceted flaring shell, indigo/teal foreplate, pale panels
 * and small green-blue lower accents are observed; topology inferred.
 * Preserve the existing simulation root, flash, bob/flap and contacts. */
static void escort_foe_draw(void){
 if(player.z<2440||!escort_foe_stage)return;
 int x=escort_foe_x,z=escort_foe_z,y=-325+mul(22,isin(g_trace.frames*109)),f=mul(34,isin(g_trace.frames*390));
 unsigned hot=escort_foe_flash;
 // Four angular pale panels; asymmetrical-looking facets on either side.
 for(int side=-1;side<=1;side+=2){
  Pos a={x+side*12,y-49,z+10},b={x+side*62,y-108-f,z+14},c={x+side*135,y-125-f*2,z+20},
      d={x+side*104,y-29-f,z+37},e={x+side*59,y-24,z+23};
  tri(a,b,c,0xfff0bc);tri(a,c,d,0xd7cf9f);tri(a,d,e,0xffe6aa);
  Pos q={x+side*53,y-54-f,z-19},r={x+side*113,y-65-f,z-35},t={x+side*80,y-9-f,z-50};
  tri(a,q,r,0xe4d8b5);tri(a,r,t,0xfef5ce);
 }
 // Broad orange/cream lower shell with six-sided tapered shoulder,
 // flaring skirt, narrow dark ochre ridge and bright lower edge.
 Pos r[4][8];static const short ht[4]={-57,-22,27,59},rx[4]={20,47,78,87},rz[4]={16,27,43,51};
 static const short cx[8]={0,2896,4096,2896,0,-2896,-4096,-2896};
 static const short cz[8]={-4096,-2896,0,2896,4096,2896,0,-2896};
 for(int j=0;j<4;j++)for(int i=0;i<8;i++)r[j][i]=(Pos){x+mul(rx[j],cx[i]),y+ht[j],z+mul(rz[j],cz[i])};
 static const unsigned shell[3][2]={{0xab421b,0xf59436},{0xe28b3c,0xffc26a},{0xffdf8d,0xfff2d2}};
 static const unsigned red[3][2]={{0x82181b,0xe42d24},{0xe42d24,0xff5842},{0xec3f28,0xff9980}};
 for(int j=0;j<3;j++)for(int i=0;i<8;i++){
  int k=(i+1)&7;const unsigned *c=hot?red[j]:shell[j];
  Pos a=r[j][i],b=r[j][k],d=r[j+1][i],e=r[j+1][k];
  tri(a,b,d,c[(i+j)&1]);tri(b,e,d,c[(i+j+1)&1]);
 }
 Pos under={x,y+49,z};for(int i=0;i<8;i++)tri(r[3][i],r[3][(i+1)&7],under,hot?0x9e2620:0xc9a05f);
 // Slender deep blue/teal shield plate down the foreground face.
 Pos top={x,y-112,z-24},l={x-43,y-86,z-31},r0={x+43,y-86,z-31},
      ml={x-30,y-12,z-56},mr={x+30,y-12,z-56},tip={x,y+46,z-58},mid={x,y-54,z-56};
 tri(top,l,mid,0x334c77);tri(top,mid,r0,0x587ca0);
 tri(l,ml,mid,0x273b62);tri(mid,mr,r0,0x456080);
 tri(ml,tip,mid,0x354c70);tri(mid,tip,mr,0x2d3f60);
 // Narrow folded indigo raised ribs and small lower emerald plates.
 for(int side=-1;side<=1;side+=2){
  Pos a={x+side*24,y-82,z-40},b={x+side*15,y-42,z-58},c={x+side*8,y+30,z-61},
      d={x+side*4,y-42,z-61};
  tri(a,b,c,0x627f94);tri(a,c,d,0x234769);
  Pos e={x+side*17,y+40,z-58},g={x+side*49,y+43,z-50},h={x+side*39,y+63,z-55},k={x+side*14,y+60,z-66};
  tri(e,g,h,0x187b58);tri(e,h,k,0x135597);
  tri(e,k,(Pos){x+side*8,y+53,z-72},0x3889a9);
 }
 // Very small lower reddish central crest and slate triangular tips.
 tri((Pos){x-12,y+39,z-57},(Pos){x+12,y+39,z-57},(Pos){x,y+69,z-68},hot?0xff5842:0x9b2b21);
 for(int side=-1;side<=1;side+=2)tri((Pos){x+side*12,y+50,z-5},(Pos){x+side*46,y+74,z-30},(Pos){x+side*59,y+28,z-22},0x475a81);
}

// C1391–1395/C1415/C1430: elongated faceted magenta bulb on
// tapered segmented brown stalk with pale blue collars.
static void escort_bloom(int x,int z,int base,int h,int r){
 // Conservative bounding sphere encloses the complete stem and flower.
 // Reject only wholly behind the near plane or outside the horizontal
 // frustum. The previous renderer attempted every distant flower.
 int ymin=h-r*164/100,mid=(base+ymin)/2,bound=(base-ymin)/2+r+24;
 int bd=depth((Pos){x,mid,z});
 int horizontal=((view.m[0][0]*x+view.m[0][1]*mid+view.m[0][2]*z)>>12)+view.t[0];
 if(bd+bound<=104||(abs_i(horizontal)-bound)*camera_focal>(bd+bound)*160)return;

 // The head and stem are closed meshes; do not emit their back faces.
 int old_cull=cull_back;cull_back=1;
 // Four-sided angled stem: blue collars, muted brown lower shaft,
 // narrowing warm pink upper stalk. Keep the existing root and head.
 int top=h+r*6/5,span=base-top;
 int yy[6]={base,base-10,base-20,top+span/3,top+span/3-13,top};
 static const short wr[6]={7,8,7,9,10,3},dx[4]={-1,1,1,-1},dz[4]={-1,-1,1,1};
 Pos stem[6][4];
 for(int j=0;j<6;j++)for(int i=0;i<4;i++){int q=(5-j)*2;stem[j][i]=(Pos){x+q+dx[i]*wr[j],yy[j],z+dz[i]*wr[j]};}
 static const unsigned sc[5][4]={{0x6381ad,0x355d90,0x2a4268,0x507298},{0x8597a8,0x586d8d,0x3e527b,0x7087a9},{0x7d7143,0x5d5037,0x453e2c,0x8a6e53},{0x789bc7,0x507ba9,0x36557e,0x6385b1},{0xcf626e,0xa74856,0x773744,0xe57572}};
 for(int j=0;j<5;j++)for(int i=0;i<4;i++){int k=(i+1)&3;unsigned c=sc[j][i];if(z<4300||z>=8000)c=((c&0xfefefe)>>1)+((c&0xf8f8f8)>>3);quad(stem[j][k],stem[j][i],stem[j+1][k],stem[j+1][i],c);}
 // Broad faceted capsule with tapered end rings, not crossed planes.
 static const short cx[6]={0,3547,3547,0,-3547,-3547},cz[6]={-4096,-2048,2048,4096,2048,-2048};
 static const short hy[4]={-160,-105,86,139},width[4]={30,69,79,33};
 Pos ring[4][6];
 for(int j=0;j<4;j++)for(int i=0;i<6;i++){int v=r*width[j]/100;ring[j][i]=(Pos){x+(j<2?r/10:0)+mul(v,cx[i]),h+r*hy[j]/100,z+mul(v,cz[i])};}
 static const unsigned col[6]={0xff20ad,0xf00694,0xb90374,0x9e075a,0xd80984,0xff38b5};
 Pos cap={x,h-r*164/100,z},bottom={x,h+r*141/100,z};
 for(int i=0;i<6;i++){int k=(i+1)%6;tri(cap,ring[0][k],ring[0][i],col[i]);tri(bottom,ring[3][i],ring[3][k],0xc40a7c);}
 for(int j=0;j<3;j++)for(int i=0;i<6;i++){int k=(i+1)%6;unsigned c=col[i],shade=(j==1)?c:((c&0xfefefe)>>1)+((c&0xfcfcfc)>>2);quad(ring[j][i],ring[j][k],ring[j+1][i],ring[j+1][k],shade);}
 cull_back=old_cull;
 // Tiny warm flecks on near upper faces, visible in the close footage.
 for(int i=0;i<3;i++){int xx=x+(i-1)*r/4,yy=h-r*(80-i*10)/100,zz=z-r*71/100-4;
  tri((Pos){xx-2,yy,zz},(Pos){xx+3,yy-3,zz},(Pos){xx+2,yy+4,zz},i==1?0xffdc55:0xff9a34);
 }
}
/* C1396-1399: low carved blue border alongside the raised
 * threshold. Independent geometry, kept outside the traversable
 * |x|<=260 ledge; no new collision or original topology asserted. */
static void escort_threshold_rib(int side){
 static const short zz[5]={4345,4380,4440,4500,4535};
 static const short inner[5]={295,285,285,285,295};
 static const short outer[5]={330,345,350,345,330};
 static const short top[5]={-225,-251,-259,-251,-225};
 Pos r[5][4];
 for(int j=0;j<5;j++){
  r[j][0]=(Pos){side*inner[j],-75,zz[j]};
  r[j][1]=(Pos){side*(inner[j]+8),top[j],zz[j]};
  r[j][2]=(Pos){side*(outer[j]-8),top[j]+5,zz[j]};
  r[j][3]=(Pos){side*outer[j],-75,zz[j]};
 }
 for(int j=0;j<4;j++){
  texture_shade=91;escort_quad(r[j][0],r[j+1][0],r[j][1],r[j+1][1],5);
  texture_shade=132;escort_quad(r[j][1],r[j+1][1],r[j][2],r[j+1][2],4);
  texture_shade=76;escort_quad(r[j][2],r[j+1][2],r[j][3],r[j+1][3],5);
 }
 texture_shade=88;escort_quad(r[0][0],r[0][1],r[0][3],r[0][2],5);escort_quad(r[4][0],r[4][1],r[4][3],r[4][2],5);
 texture_shade=128;
}
static void escort_late_world(void){
 escort_floor(-560,560,2440,3290,-185,3,1);escort_floor(-420,420,3290,3750,-185,0,2);escort_floor(-470,470,3750,4310,-185,3,2);
 escort_floor(-260,260,4310,5050,-215,4,1);
 // Blue stone wall along first clearing; broken relief panels and nearby trees.
 for(int z=2480;z<3280;z+=160){int zz=clamp(z+160,2480,3280);texture_shade=100;
  for(int y=-185;y>-720;y-=180)escort_quad((Pos){560,y,z},(Pos){560,y,zz},(Pos){590,y-180,z},(Pos){590,y-180,zz},2);}
 escort_trunk(-720,2710,1150,210);escort_trunk(-600,3500,1100,145);escort_trunk(620,3890,1240,185);
 escort_column(385,3390,-60,690,115);escort_column(-440,4130,-45,730,115);
 // Three bright pink faceted blooms on reddish tapered stems (C1391–1395).
 for(int i=0;i<3;i++){int x=260+(i-1)*63,z=3950+(i&1)*38,h=-390-(i%2)*55;
  escort_bloom(x,z,-185,h,38+(i&1)*7);}
 // Low carved blue threshold borders, distinct from opening fluted columns.
 escort_threshold_rib(-1);escort_threshold_rib(1);
 for(int i=0;i<ESCORT_GEMS;i++)if(!(escort_gold_mask&(1u<<i)))moon_gem_draw(escort_gx[i],i==3?-360:-255,escort_gz[i],24,g_trace.frames*22,0xfff883,0xffd322,0xe6a004);
 if(escort_gold_flash)moon_sparks(escort_gx[escort_gold_last],escort_gold_last==3?-360:-255,escort_gz[escort_gold_last],escort_gold_flash);
 escort_foe_draw();texture_shade=128;
}
static unsigned escort_glow(int x,int z){
 int dx=x+150,dz=z-5520,q=clamp(195-(dx*dx+dz*dz)/1600,0,195);
 dx=x-35;dz=z-6550;int b=clamp(195-(dx*dx+dz*dz)/1800,0,195);if(b>q)q=b;
 dx=x-150;dz=z-7330;b=clamp(195-(dx*dx+dz*dz)/1700,0,195);if(b>q)q=b;
 dx=x+70;dz=z-8780;b=clamp(195-(dx*dx+dz*dz)/1800,0,195);if(b>q)q=b;
 if((z>=6050&&z<6220)||(z>=7800&&z<8000))q=q/5;
 return (clamp(50+q*3/4,0,255)<<16)|(clamp(65+q,0,255)<<8)|clamp(45+q/2,0,255);
}
static void escort_glowtri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2){
 if(escort_far(a,b,c,2500))return;
 if(depth(a)<104||depth(b)<104||depth(c)<104){texture_tint=escort_glow((a.x+b.x+c.x)/3,(a.z+b.z+c.z)/3);ttri(a,b,c,u0,v0,u1,v1,u2,v2);texture_tint=0;return;}
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if(next+sizeof(POLY_GT3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_GT3*p=(POLY_GT3*)next;setPolyGT3(p);
 unsigned ca=escort_glow(a.x,a.z),cb=escort_glow(b.x,b.z),cc=escort_glow(c.x,c.z);
 setRGB0(p,ca>>16,(ca>>8)&255,ca&255);setRGB1(p,cb>>16,(cb>>8)&255,cb&255);setRGB2(p,cc>>16,(cc>>8)&255,cc&255);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);setUV3(p,u0,v0,u1,v1,u2,v2);p->tpage=tpage;p->clut=0;
 addPrim(db[active].ot+clamp(z+500,1,OT_LEN-1),p);next+=sizeof(*p);g_trace.polys++;
}
static void escort_glowfloor(int w,int z0,int z1,int h,int front){
 uint16_t old=tpage;tpage=escort_green_page;ground_pass=1;
 for(int z=z0;z<z1;z+=120){int zz=clamp(z+120,z0,z1);
  for(int x=-w;x<w;x+=120){int xx=clamp(x+120,-w,w);if(!coarse_visible((x+xx)/2,(z+zz)/2,150))continue;
   Pos a={x,h,z},b={xx,h,z},c={x,h,zz},d={xx,h,zz};
   escort_glowtri(a,b,c,0,0,63,0,0,63);escort_glowtri(b,d,c,63,0,63,63,0,63);
  }}
 ground_pass=0;tpage=escort_page;texture_shade=70;
 for(int z=z0;z<z1;z+=120){int zz=clamp(z+120,z0,z1);
  escort_quad((Pos){-w,h,z},(Pos){-w,h,zz},(Pos){-w,h+170,z},(Pos){-w,h+170,zz},1);
  escort_quad((Pos){w,h,z},(Pos){w,h,zz},(Pos){w,h+170,z},(Pos){w,h+170,zz},1);}
 if(front)for(int x=-w;x<w;x+=120){int xx=clamp(x+120,-w,w);escort_quad((Pos){x,h,z0},(Pos){xx,h,z0},(Pos){x,h+170,z0},(Pos){xx,h+170,z0},1);}
 texture_shade=128;tpage=old;
}
// C1423–1426.50: tapered angular blue stalk, broad faceted base.
// Hidden top/detail/identity remain reconstruction estimates.
static void escort_blue_stem(int x,int z,int base){
 if(!coarse_visible(x,z,270))return;
 static const short xo[]={-3,-2,-10,-15,22,44,27},yo[]={0,-14,-44,-100,-240,-330,-420},zo[]={0,0,2,6,-5,-9,-10};
 static const short rr[]={18,37,28,12,10,8,5};
 static const unsigned blue[6]={0x7dbcf7,0x437fe0,0x294bb2,0x20357f,0x345eb7,0x6aaaf1};
 Pos ring[7][6];
 for(int j=0;j<7;j++)for(int i=0;i<6;i++){int a=i*683,r=rr[j];ring[j][i]=(Pos){x+xo[j]+mul(r,icos(a)),base+yo[j],z+zo[j]+mul(r,isin(a))};}
 int old=cull_back;cull_back=1;
 for(int j=0;j<6;j++)for(int i=0;i<6;i++){int k=(i+1)%6;unsigned col=blue[i];
  if(j==0)col=(col&0xfefefe)>>1;else if(j<=2)col=((col&0xfefefe)>>1)+((col&0xfcfcfc)>>2);
  quad(ring[j][k],ring[j][i],ring[j+1][k],ring[j+1][i],col);}
 cull_back=old;
}
static void escort_final_green(void){
 escort_floor(-240,240,5050,5280,-260,4,1);
 escort_glowfloor(570,5280,6050,-290,1);
 escort_glowfloor(280,6050,6220,-220,1);
 escort_glowfloor(510,6220,7800,-290,1);
 // Blue carved side walls through opening; dark cavity beyond relief.
 for(int z=4340;z<5050;z+=135){int zz=clamp(z+135,4340,5050);for(int side=-1;side<=1;side+=2){
  if(abs_i(camera_eye.x)>190&&side*camera_eye.x>0&&z<camera_eye.z+250)continue;
  for(int y=-215;y>-690;y-=155){texture_shade=65+(y>-400?30:0);escort_quad((Pos){side*260,y,z},(Pos){side*260,y,zz},(Pos){side*285,y-155,z},(Pos){side*285,y-155,zz},5);}
 }}
 texture_shade=128;
 escort_trunk(-680,5440,1200,205);escort_trunk(680,5760,1270,180);escort_trunk(-620,6600,1200,175);escort_trunk(620,6900,1130,190);
 escort_column(-450,5680,-170,650,95);
 // Repeated visible pink clusters; local placement only, not a counted original map.
 for(int k=0;k<2;k++)for(int i=0;i<3;i++){int x=(k?245:-310)+(i-1)*60,z=(k?6600:5630)+(i&1)*38,h=-495-(i%2)*52;
  escort_bloom(x,z,-290,h,38+(i&1)*7);}
 escort_blue_stem(205,5900,-290);
 texture_shade=128;
}
// C1445–1447: hanging faceted leaf-like shield, forked green
// upper frame and cyan/blue braces. Identity and hidden topology
// unknown. This is a scenic silhouette/material reconstruction only.
static void escort_luminous_lobe(int x,int y,int z,int side,int n){
 // Three irregular paired lobes with real open gaps. The bevelled
 // front ridge follows the tapered central leaf rather than stacked
 // concentric rings; the outer tip bends upward.
 static const short yy[]={-58,-132,-204},span[]={100,142,154},rise[]={48,49,41};
 int by=y+yy[n],w=span[n],up=rise[n];
 Pos a={x+side*13,by+24,z+4},b={x+side*(w-23),by+1,z+4},
     c={x+side*w,by-up,z+14},d={x+side*(w-24),by-up+13,z-2},
     e={x+side*(w-50),by-28,z-11},f={x+side*20,by-38,z+4},
     ridge={x+side*(w/2),by-16,z-19};
 // Bright rounded profile with a darker lower facet and cyan edge.
 tri(a,b,ridge,0x24b74d);tri(b,c,ridge,0x42eb70);
 tri(c,d,ridge,0x89ff9a);tri(d,e,ridge,0x5df68c);
 tri(e,f,ridge,0x26d967);tri(f,a,ridge,0x16a747);
 tri(a,b,e,0x117d3f);tri(b,c,e,0x1aaa51);tri(c,d,e,0x24dd69);
}
// A broad beveled forked prong on the upper green/cyan assembly.
static void escort_luminous_prong(Pos a,Pos b,Pos c,Pos d,unsigned light,unsigned shade){
 Pos ridge={(a.x+b.x+c.x+d.x)/4,(a.y+b.y+c.y+d.y)/4,(a.z+b.z+c.z+d.z)/4-10};
 tri(a,b,ridge,shade);tri(b,c,ridge,light);tri(c,d,ridge,light);tri(d,a,ridge,shade);
}
static void escort_luminous_form(void){
 int x=160,z=7350,base=-290,y=base-30;
 if(!coarse_visible(x,z,330))return;
 // Tapered, subtly angled leaf midrib, thick central bevel. Front
 // and back facets use independent geometry; no captured pixels.
 static const short yy[]={0,-53,-115,-180,-247},xx[]={22,15,4,-7,-13},ww[]={3,29,43,39,24};
 Pos l[5],r[5],m[5],back[5];
 for(int i=0;i<5;i++){
  l[i]=(Pos){x+xx[i]-ww[i],y+yy[i],z};r[i]=(Pos){x+xx[i]+ww[i],y+yy[i],z};
  m[i]=(Pos){x+xx[i],y+yy[i],z-25};back[i]=(Pos){x+xx[i],y+yy[i],z+15};
 }
 for(int i=0;i<4;i++){quad(l[i],m[i],l[i+1],m[i+1],i&1?0x5df47c:0x45ed73);quad(m[i],r[i],m[i+1],r[i+1],0x178d43);quad(l[i],back[i],l[i+1],back[i+1],0x1aba55);quad(back[i],r[i],back[i+1],r[i+1],0x138045);}
 for(int n=0;n<3;n++)for(int side=-1;side<=1;side+=2)
  escort_luminous_lobe(x+xx[n+1],y,z,side,n);
 // Thin dark green suspension struts separate shield from top.
 int top=y-320;
 quad((Pos){x-30,y-245,z},(Pos){x-22,y-245,z},(Pos){x-55,top+22,z+12},(Pos){x-46,top+22,z+12},0x19b14b);
 quad((Pos){x+28,y-245,z+8},(Pos){x+36,y-245,z+8},(Pos){x+68,top+15,z+12},(Pos){x+77,top+15,z+12},0x22db57);
 // Asymmetrical upper angular green ribbon, left triangular frame
 // with open center and right narrow finger-like projections.
 Pos a={x-150,top+1,z+9},b={x-94,top+54,z+4},c={x+4,top-34,z-8};
 Pos aa={x-124,top+12,z+9},bb={x-93,top+26,z+4},cc={x-17,top-20,z-8};
 quad(a,aa,b,bb,0x51f897);quad(b,bb,c,cc,0x22c35c);quad(c,cc,a,aa,0x5aff85);
 escort_luminous_prong((Pos){x-38,top-15,z-6},(Pos){x+126,top+2,z+20},(Pos){x+152,top+28,z+18},(Pos){x-8,top+31,z-6},0x6fff98,0x1dad54);
 for(int i=0;i<4;i++){
  int xx=x+38+i*30,dy=12+(i&1)*10;
  escort_luminous_prong((Pos){xx-13,top+12,z+11},(Pos){xx+7,top+12,z+11},
   (Pos){xx-dy,top-32-(i&1)*12,z+31},(Pos){xx-dy-12,top-37-(i&1)*12,z+31},0x7dffb0,0x25cf66);
 }
 // Longer diagonal green fingers above the left central spine.
 for(int i=0;i<3;i++){
  int xx=x-25+i*18,tip=xx-62+(i*4);
  escort_luminous_prong((Pos){xx-9,top-19,z-5},(Pos){xx+4,top-13,z-5},
   (Pos){tip+10,top-93+i*4,z+12},(Pos){tip,top-99+i*4,z+12},0x70ffae,0x21d45c);
 }
 // Angled cyan/blue braces with forked narrow tips, seen close in C1447.
 for(int side=-1;side<=1;side+=2){
  Pos a={x+side*78,top+4,z+30},b={x+side*103,top+3,z+32},
      c={x+side*148,top+108,z+17},d={x+side*135,top+98,z+4};
  escort_luminous_prong(a,b,c,d,0x368fc7,0x16458b);
  for(int i=0;i<2;i++){
   int u=84+i*12;
   escort_luminous_prong((Pos){x+side*u,top+8,z+29},(Pos){x+side*(u+8),top+9,z+29},
    (Pos){x+side*(u+20),top-24,z+47},(Pos){x+side*(u+12),top-27,z+47},0x65d6e5,0x2587a8);
  }
 }
}
// C1457.5–1462: pale crooked stem with bulbous base, rounded
// violet faceted head. Exact topology/light and hidden rear unknown.
static void escort_last_cap(void){
 int x=170,z=8770,base=-290;
 if(!coarse_visible(x,z,330))return;
 static const short xo[]={0,-5,-22,-26,5,39,45},yo[]={0,-13,-45,-89,-185,-307,-420},zo[]={0,0,9,13,9,2,0};
 static const short rr[]={18,36,29,12,10,8,7};
 static const unsigned cols[6]={0xe3c7b1,0xc3b7d4,0x829edb,0x544d9e,0x6a8cc5,0xc7b7c8};
 Pos ring[7][6];
 for(int j=0;j<7;j++)for(int i=0;i<6;i++){int a=i*683,r=rr[j];ring[j][i]=(Pos){x+xo[j]+mul(r,icos(a)),base+yo[j],z+zo[j]+mul(r,isin(a))};}
 int old=cull_back;cull_back=1;
 for(int j=0;j<6;j++)for(int i=0;i<6;i++){int k=(i+1)%6;unsigned c=cols[i];if(j<=1)c=((c&0xfefefe)>>1)+((c&0xfcfcfc)>>2);
  quad(ring[j][k],ring[j][i],ring[j+1][k],ring[j+1][i],c);}
 // Irregular low-sided rounded violet head (not a pointed umbrella).
 int cy=base-442,cx=x+45;
 static const short yy[]={-58,-29,6,40},rad[]={22,51,70,43};
 static const unsigned violet[8]={0x362092,0x2d1f87,0x4430b4,0x21156b,0x312485,0x412f9d,0x241d74,0x4a38bb};
 Pos head[4][8];for(int j=0;j<4;j++)for(int i=0;i<8;i++){int a=i*512,r=rad[j]+((i+j)%3-1)*3;head[j][i]=(Pos){cx+mul(r,icos(a)),cy+yy[j]+(i%3-1)*3,z+mul(r,isin(a))};}
 Pos top={cx-5,cy-65,z},bottom={cx,cy+47,z};
 // x-axis first ring orientation, y increases for head; preserve
 // facing triangles and reverse the upper closure winding.
 for(int i=0;i<8;i++){int k=(i+1)&7;tri(top,head[0][k],head[0][i],violet[i]);tri(bottom,head[3][i],head[3][k],0x49244e);}
 for(int j=0;j<3;j++)for(int i=0;i<8;i++){int k=(i+1)&7;unsigned c=violet[i];if(j==2)c=((c&0xfefefe)>>1)+((c&0xfcfcfc)>>2);quad(head[j][i],head[j][k],head[j+1][i],head[j+1][k],c);}
 cull_back=old;
 // Three restrained cyan highlights, placed on front-facing facets.
 for(int i=0;i<3;i++){int xx=cx+(i-1)*24,y=cy-8+(i&1)*10,zz=z-62+(i==1?-8:5);tri((Pos){xx-3,y+3,zz},(Pos){xx+3,y-5,zz},(Pos){xx+6,y+2,zz},i==1?0x7288df:0x493aad);}
}
static void escort_last_arch(void){
 static const short xx[]={-640,-420,-220,0,240,450,640},yy[]={50,-200,-355,-415,-365,-205,50},zz[]={8910,8900,8915,8930,8940,8945,8950};
 Pos r[7][8];for(int j=0;j<7;j++)for(int i=0;i<8;i++){int a=i*512,rad=120+(j==0||j==6?40:0);r[j][i]=(Pos){xx[j],-290+yy[j]+mul(rad,icos(a)),zz[j]+mul(rad,isin(a))};}
 uint16_t old=tpage;tpage=escort_green_page;
 for(int j=0;j<6;j++)for(int i=0;i<8;i++){int k=(i+1)&7;
  Pos a=r[j][i],b=r[j][k],c=r[j+1][i],d=r[j+1][k];
  if(escort_far(a,b,c,2500)&&depth(d)>2500)continue;
  static const short shade[]={104,106,116,104,88,74,92,112};
  texture_shade=shade[i]+(j==1||j==2?10:0);
  f_texquad(a,b,c,d,(i%2)*32,128+(j%2)*32,(i%2)*32+31,159+(j%2)*32);}
 tpage=old;
 texture_shade=128;
}
// Local final clearing only: same trunk geometry as escort_trunk,
// with independent green-lit bark from later C1459.5–1461 references.
static void escort_final_trunk(int x,int z,int h,int r){
 if(!coarse_visible(x,z,r+120))return;
 Pos p[3][8];for(int j=0;j<3;j++)for(int i=0;i<8;i++){int a=i*512,rr=r+(j==0?25:j==2?-15:0);
 p[j][i]=(Pos){x+mul(rr,icos(a))+j*25,-j*h/2,z+mul(rr,isin(a))};}
 uint16_t old=tpage;tpage=escort_page;
 static const short shade[]={160,145,100,65,58,70,105,145};
 for(int j=0;j<2;j++)for(int i=0;i<8;i++){int k=(i+1)&7;
  Pos a=p[j][i],b=p[j][k],c=p[j+1][i],d=p[j+1][k];
  if(escort_far(a,b,c,2500)&&depth(d)>2500)continue;
  int f=x<0?i:(i+4)&7;texture_shade=z<8400?shade[f]*3/4:shade[f];
  f_texquad(a,b,c,d,(i%2)*32,128+j*32,(i%2)*32+31,159+j*32);
 }
 tpage=old;texture_shade=128;
}
static void escort_last_world(void){
 escort_glowfloor(280,7800,8000,-230,1);escort_glowfloor(500,8000,ESCORT_END,-290,1);
 if(player.z<7550||camera_eye.z>7480)escort_luminous_form();
 escort_trunk(-635,7410,1280,190);escort_final_trunk(640,8280,1180,175);escort_final_trunk(-635,8650,1120,220);
 for(int i=0;i<3;i++){int x=-250+(i-1)*60,z=8280+(i&1)*38,h=-495-(i%2)*52;
  escort_bloom(x,z,-290,h,38+(i&1)*7);}
 escort_column(300,8350,-290,180,73);escort_last_cap();
 if(player.z<8950||camera_eye.z>9050)escort_last_arch();
 texture_shade=128;
}
static void escort_render(void){
 if(escort_return_state){setRGB0(&db[active].draw,0,0,0);return;}
 setRGB0(&db[active].draw,1,4,4);tpage=escort_page;texture_tint=0;
 escort_floor(-560,560,-250,820,0,0,0);
 escort_floor(-230,230,820,1050,-50,2,1);escort_floor(-205,205,1050,1270,-100,2,1);escort_floor(-190,190,1270,1450,-150,2,1);
 escort_floor(-420,420,1450,2300,-185,3,1);if(player.z>=1800)escort_late_world();if(player.z>=3700)escort_final_green();if(player.z>=6600)escort_last_world();
 // Do not let the near side of the arch hide Alice after crossing it.
 if(player.z<620||camera_eye.z>550){escort_root();escort_left_stone();}
 escort_trunk(-645,730,1050,170);escort_trunk(650,930,1200,195);escort_trunk(-620,1800,1200,145);escort_trunk(650,2100,1180,200);
 escort_curved_column(0);escort_curved_column(1);escort_curved_column(2);
 // Moss-covered upper caps and strands, decoration only.
 for(int i=0;i<7;i++){int x=-350+i*110,z=1470;texture_shade=102;escort_quad((Pos){x,-185,z},(Pos){x+73,-185,z},(Pos){x,-110,z+5},(Pos){x+58,-128,z+5},3);}
 texture_shade=128;
 int sy=escort_height(player.x,player.z)-2;Pos q={player.x,sy,player.z};
 for(int i=0;i<8;i++){int a=i*512,b=a+512;tri(q,(Pos){q.x+mul(35,icos(a)),sy,q.z+mul(23,isin(a))},(Pos){q.x+mul(35,icos(b)),sy,q.z+mul(23,isin(b))},0x09120b);}
 escort_npc_draw();
 // Cool reflected light visible on Alice/Bat in later C1308/1332/1348.
 // Reuse the local green light field; early pillars contribute cool ambient.
 unsigned al=escort_glow(player.x,player.z);
 int ar=clamp(44+((al>>16)&255)/3,0,132),ag=clamp(49+((al>>8)&255)/2,0,145),ab=clamp(108+(al&255)/4,0,151);
 alice_draw_lit((ar<<16)|(ag<<8)|ab);
 day_health_hud();escort_dialog_draw();
}
