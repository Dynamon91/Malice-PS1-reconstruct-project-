/* C 6/1/7, 810–862s: dark flank, ochre clearing, mossy rocks,
 * gold objects, violet tree ramp, orange-green plant.
 * Local walkable geometry and mechanics are independent estimates. */
#include "sand_textures.h"
#include "sand_late_textures.h"
#include "sand_early_light.h"
#include "sand_rock_texture.h"
#include "sand_trunk_texture.h"
#include "sand_late_light.h"
static uint16_t sand_page,sand_late_page;
static unsigned sand_late_seen,sand_lamp_seen,sand_pale_seen,sand_shelf_seen,sand_late_lands,sand_foot_count,sand_foot_head,sand_step_tick;
typedef struct {short x,z;unsigned age;} SandPrint;
static SandPrint sand_prints[16];
enum {SAND_GEMS=8,SAND_END=5200,SAND_LAMP_X=370,SAND_LAMP_Z=4360};
static const short late_rx[]={-340,0,350},late_rz[]={3650,4000,4130},late_rh[]={-78,-82,-42};
static unsigned sand_mask,sand_flash,sand_last,sand_ramp,sand_rocks,sand_plant,sand_walls,sand_lands;
static const short sand_rx[]={-220,0,240},sand_rz[]={980,1200,1010};
static const short sand_gh[]={-78,-115,-90,-205,-270,-143,-142,-55};
static const short sand_gx[]={0,-220,0,0,0,-340,0,0},sand_gz[]={650,980,1200,1860,2160,3650,4000,3490};
/* Keep the exact existing trunk sites and flared base shape shared by
 * rendering and native movement. Collision covers the visible solid base
 * with a conservative 35-unit avatar-square margin. No original data claim. */
#define SAND_TRUNKS_EARLY(M) M(-730,260,150,970);M(900,510,190,1100);M(-1000,1200,225,1290);M(820,1450,190,1170);M(-500,2190,210,1440);M(500,2560,240,1360);M(930,2420,170,1150)
#define SAND_TRUNKS_LATE(M) M(690,3400,200,1120);M(-850,3460,160,1030);M(825,4600,225,1290);M(-320,5170,180,1180);M(315,5180,175,1240)
static const short sand_trunk_shape[]={0,-18,-27,-12,-30,-7,-22,-9};
#define SAND_TRUNK_RR(x,r,j,i) ((r)+((j)==0?55:(j)==2?-18:0)+(sand_trunk_shape[((i)+((x)<0?2:0))&7]>>((j)!=0)))
static int sand_trunk_block(int x,int z,int tx,int tz,int r){
 if(abs_i(x-tx)>r+110||abs_i(z-tz)>r+110)return 0;
 int px[8],pz[8];
 for(int i=0;i<8;i++){int rr=SAND_TRUNK_RR(tx,r,0,i);px[i]=tx+mul(rr,icos(i*512));pz[i]=tz+mul(rr,isin(i*512));}
 for(int i=0;i<8;i++){int j=(i+1)&7,ex=px[j]-px[i],ez=pz[j]-pz[i];
  int cross=ex*(z-pz[i])-ez*(x-px[i]);
  if(cross < -35*(abs_i(ex)+abs_i(ez)))return 0;
 }
 return 1;
}
static int sand_trunk_solid(int x,int z){
 #define BLOCK(tx,tz,r,h) if(sand_trunk_block(x,z,tx,tz,r))return 1
 SAND_TRUNKS_EARLY(BLOCK);SAND_TRUNKS_LATE(BLOCK);
 #undef BLOCK
 return 0;
}
static int sand_height(int x,int z){
 if(abs_i(x)>(z<400?480:z>3220?940:900)||z< -220||z>SAND_END) return 9999;
 if(z>=3250&&x< -690&&z>=3800&&z<=4850)return 9999;
 if(z>=5000&&abs_i(x)>145)return 9999;
 if(z>=4960&&abs_i(x)<=145)return -75;
 if(z>3220){for(int i=0;i<3;i++)if(abs_i(x-late_rx[i])<=105&&abs_i(z-late_rz[i])<=100)return late_rh[i];return 0;}
 if(z>2560&&abs_i(x)<=125)return -clamp(220-(z-2560)/3,0,220);
 if(z<400)return (400-z)/3;
 if(z>=1520&&abs_i(x)<=125)return -clamp((z-1520)/3,0,220);
 for(int i=0;i<3;i++)if(abs_i(x-sand_rx[i])<=105&&abs_i(z-sand_rz[i])<=100)return i==1?-65:-42;
 return 0;
}
static void sand_reset(void){
 player=(Pos){0,133,0};grounded=1;vy=0;yaw=0;alice_heading=0;alice_motion=0;steps=0;closeup=0;
 jump_age=peak=0;day_slash_timer=day_quake_timer=day_hurt_timer=day_riding=0;day_hp=5;day_damage=day_invuln=0;
 sand_mask=sand_flash=sand_last=sand_ramp=sand_rocks=sand_plant=sand_walls=sand_lands=0;
 sand_late_seen=sand_lamp_seen=sand_pale_seen=sand_shelf_seen=sand_late_lands=sand_foot_count=sand_foot_head=sand_step_tick=0;
 for(int i=0;i<16;i++)sand_prints[i].age=0;
}
static void sand_load(void){
 RECT r={768,256,128,64};dialog_upload_indexed(&r,(IndexedTexture)INDEXED_TEXTURE(sand_tex));sand_page=getTPage(2,0,768,256);
 RECT q={896,256,128,64};dialog_upload_indexed(&q,(IndexedTexture)INDEXED_TEXTURE(sand_late_tex));sand_late_page=getTPage(2,0,896,256);
 RECT rock={768,384,96,64};dialog_upload_indexed(&rock,(IndexedTexture)INDEXED_TEXTURE(sand_rock_tex));
 RECT bark={864,384,64,64};dialog_upload_indexed(&bark,(IndexedTexture)INDEXED_TEXTURE(sand_trunk_tex));
 day_alice_load();day_combat_load();sand_reset();
}
static void sand_step(unsigned keys,unsigned pressed){
 if(pressed&PAD_START){sand_reset();return;}
 if(sand_flash)sand_flash--;
 if(pressed&PAD_SELECT)closeup^=1;
 if(keys&PAD_L1)yaw=(yaw-32)&4095;if(keys&PAD_R1)yaw=(yaw+32)&4095;
 int dx=!!(keys&PAD_RIGHT)-!!(keys&PAD_LEFT),dz=!!(keys&PAD_UP)-!!(keys&PAD_DOWN);
 if((pressed&PAD_CROSS)&&grounded){grounded=0;vy=-21;jump_age=0;g_trace.jumps++;}
 int oldx=player.x,oldz=player.z;
 int nx=player.x+mul(icos(yaw),dx*10)+mul(isin(yaw),dz*10),nz=player.z-mul(isin(yaw),dx*10)+mul(icos(yaw),dz*10);
 int h=sand_height(nx,nz);
 if(h!=9999&&!sand_trunk_solid(nx,nz)&&((grounded&&abs_i(h-player.y)<=7)||(!grounded&&player.y<=h+1))){
  player.x=nx;player.z=nz;if(grounded)player.y=h;
 }else if(dx||dz){sand_walls++;g_trace.collisions++;}
 /* Blocked grounded input still turns Alice toward the intended heading,
  * but a stationary root cannot advance gait or stamp a footprint. */
 int moved=(player.x!=oldx||player.z!=oldz);
 alice_motion=!!(dx||dz)&&(!grounded||moved);
 if(dx||dz){if(alice_motion)steps++;int a=dz>0?(dx>0?512:dx<0?3584:0):dz<0?(dx>0?1536:dx<0?2560:2048):dx>0?1024:3072;alice_heading=(a+yaw)&4095;}
 if(!grounded){player.y+=vy;vy+=2;jump_age++;if(-player.y>peak)peak=-player.y;
  h=sand_height(player.x,player.z);
  if(player.y>=h&&vy>0){player.y=h;vy=0;grounded=1;sand_lands++;g_trace.landings++;if(player.z<3220&&(h==-42||h==-65))sand_rocks++;if(player.z>3220&&h<0)sand_late_lands++;}
 }
 if(player.z>1720&&abs_i(player.x)<=125)sand_ramp=1;
 if(player.z>2130&&player.z<2560&&abs_i(player.x)<=125)sand_plant=1;
 if(player.z>3220)sand_late_seen=1;
 if(abs_i(player.x-SAND_LAMP_X)<250&&abs_i(player.z-SAND_LAMP_Z)<240)sand_lamp_seen=1;
 if(player.x<-430&&player.z>=3850&&player.z<=4800)sand_pale_seen=1;
 if(player.z>=4960&&player.y<=-75&&abs_i(player.x)<=145)sand_shelf_seen=1;
 for(int i=0;i<16;i++)if(sand_prints[i].age)sand_prints[i].age--;
 if(player.z>3220&&grounded&&!player.y&&moved&&alice_motion&&++sand_step_tick%7==0){
  SandPrint *q=&sand_prints[sand_foot_head++&15];int off=(sand_foot_count&1)?12:-12;
  q->x=player.x+mul(icos(alice_heading),off);q->z=player.z-mul(isin(alice_heading),off);q->age=100;sand_foot_count++;
 }
 for(int i=0;i<SAND_GEMS;i++)if(!(sand_mask&(1u<<i))){
  int gx=player.x-sand_gx[i],gz=player.z-sand_gz[i];
  if(gx*gx+gz*gz<65*65&&abs_i(player.y-45-sand_gh[i])<75){sand_mask|=1u<<i;sand_last=i;sand_flash=24;}
 }
}
static void sand_quad(Pos a,Pos b,Pos c,Pos d,int mat){f_texquad(a,b,c,d,mat*32,0,mat*32+31,63);}
// Local raised rock geometry, visible pale slate early and dark moss
// later. Top covers the existing rectangular gameplay footprint.
static void sand_rock(int x,int z,int h,int r){
 if(!coarse_visible(x,z,190))return;
 static const short cx[]={132,105,4,-105,-140,-105,-7,105};
 static const short cz[]={1,100,132,100,-6,-100,-126,-100};
 static const short irregular[]={7,-11,5,14,-3,8,-9,3};
 Pos base[8],mid[8],cap[8];
 for(int i=0;i<8;i++){
  int rr=r+irregular[i],a=i*512;
  base[i]=(Pos){x+mul(rr,icos(a)),0,z+mul(rr,isin(a))};
  cap[i]=(Pos){x+cx[i],h,z+cz[i]};
  mid[i]=(Pos){(base[i].x+cap[i].x)/2+irregular[i]/2,h*2/5,(base[i].z+cap[i].z)/2};
 }
 uint16_t old=tpage;tpage=sand_page;int old_cull=cull_back;cull_back=1;
 for(int i=0;i<8;i++){int j=(i+1)&7;texture_shade=76+i*6;
  ttri(base[i],mid[i],base[j],0,160,0,191,31,160);
  ttri(base[j],mid[i],mid[j],31,160,0,191,31,191);
  texture_shade=91+i*5;ttri(mid[i],cap[i],mid[j],0,128,0,159,31,128);
  ttri(mid[j],cap[i],cap[j],31,128,0,159,31,159);
 }
 int u=z>3220?64:32;
 for(int i=0;i<8;i++){int j=(i+1)&7;static const short shade[]={106,125,148,136,100,80,91,119};texture_shade=z>3220?shade[i]*3/4:shade[i];
  int u0=u+clamp(16+cx[i]*15/140,0,31),u1=u+clamp(16+cx[j]*15/140,0,31);
  int v0=128+clamp(32+cz[i]*30/132,0,63),v1=128+clamp(32+cz[j]*30/132,0,63);
  ttri((Pos){x,h,z},cap[j],cap[i],u+16,160,u1,v1,u0,v0);
 }
 tpage=old;cull_back=old_cull;texture_shade=128;
}
// C835: flared angular blue base, crooked broad bark; C898/C905 dark
// green silhouettes later. Exact original tree identity/topology unknown.
static void sand_trunk(int x,int z,int r,int height){
 if(!coarse_visible(x,z,r+160))return;
 Pos p[3][8];for(int j=0;j<3;j++)for(int i=0;i<8;i++){
  int a=i*512,rr=SAND_TRUNK_RR(x,r,j,i);
  p[j][i]=(Pos){x+mul(rr,icos(a))+j*25,-j*height/2,z+mul(rr,isin(a))};
 }
 uint16_t old=tpage;tpage=sand_page;int old_cull=cull_back;cull_back=1;
 int u=z>3220?128:96;static const short shading[]={91,111,139,145,116,76,61,83};
 for(int j=0;j<2;j++)for(int i=0;i<8;i++){int k=(i+1)&7;
  int u0=u+(i&1?31:0),u1=u+(i&1?0:31),v0=191-j*31,v1=v0-31;
  texture_shade=shading[i]-(j==0?12:0);
  ttri(p[j][i],p[j+1][i],p[j][k],u0,v0,u0,v1,u1,v0);
  ttri(p[j][k],p[j+1][i],p[j+1][k],u1,v0,u0,v1,u1,v1);
 }
 cull_back=old_cull;tpage=old;texture_shade=128;
}
// Local native Gouraud plant facets; clipped planes retain flat fallback
// rather than submitting unsafe near-plane coordinates.
static void sand_plant_gtri(Pos a,Pos b,Pos c,unsigned ca,unsigned cb,unsigned cc){
 if(depth(a)<104||depth(b)<104||depth(c)<104){tri(a,b,c,ca);return;}
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if(next+sizeof(POLY_G3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_G3*p=(POLY_G3*)next;setPolyG3(p);
 setRGB0(p,ca>>16,(ca>>8)&255,ca&255);setRGB1(p,cb>>16,(cb>>8)&255,cb&255);setRGB2(p,cc>>16,(cc>>8)&255,cc&255);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);
 addPrim(db[active].ot+clamp(z+(ground_pass==2?450:ground_pass?500:0),1,OT_LEN-1),p);next+=sizeof(*p);g_trace.polys++;
}
// Later C858–861: tall faceted orange upper form, striped green
// lower bulb and broad folded leaves. Identity/hidden mesh unknown.
static void sand_plant_draw(void){
 int x=65,z=2250,y=-220;
 int mid=y-205,bound=430;
 int bd=depth((Pos){x,mid,z}),horizontal=((view.m[0][0]*x+view.m[0][1]*mid+view.m[0][2]*z)>>12)+view.t[0];
 if(bd+bound<=104||(abs_i(horizontal)-bound)*camera_focal>(bd+bound)*160)return;
 // Broad curved sculpted leaves; retain local sway timing.
 for(int i=0;i<6;i++){
  int ang=i*683+mul(44,isin(g_trace.frames*27+i*340));
  static const short radial[]={10,104,224},rise[]={-151,-157,-45},width[]={9,55,2};
  Pos l[3],r[3],m[3];int length=(i%3)*12;
  for(int j=0;j<3;j++){int rr=radial[j]+(j?length:0),cx=x+mul(rr,icos(ang)),cz=z+mul(rr,isin(ang)),yy=y+rise[j]+(i&1?-(j*11):j*5);if(j==2)yy-=i%3==0?90:i%3==1?32:0;
   l[j]=(Pos){cx+mul(width[j],isin(ang)),yy+11,cz-mul(width[j],icos(ang))};
   r[j]=(Pos){cx-mul(width[j],isin(ang)),yy+11,cz+mul(width[j],icos(ang))};
   m[j]=(Pos){cx,yy-9,cz};
  }
  static const unsigned edge1[]={0x154b08,0x236e0b,0x2d920b},edge2[]={0x092a05,0x125609,0x206b0a},ridge[]={0x47b91b,0x70d928,0x35a412};
  for(int j=0;j<2;j++){int k=j+1;
   sand_plant_gtri(l[j],m[j],l[k],edge1[j],ridge[j],edge1[k]);sand_plant_gtri(m[j],m[k],l[k],ridge[j],ridge[k],edge1[k]);
   sand_plant_gtri(m[j],r[j],m[k],ridge[j],edge2[j],ridge[k]);sand_plant_gtri(r[j],r[k],m[k],edge2[j],edge2[k],ridge[k]);}
 }
 // Thick angular green/yellow lower bulb. Alternate facets and narrow
 // green grooves, suggest observed stripes without semantic assumptions.
 static const short by[]={-137,-184,-244,-274},br[]={29,78,72,39};
 Pos bulb[4][12];for(int j=0;j<4;j++)for(int i=0;i<12;i++){
  int a=i*4096/12+(j&1?58:0),rr=br[j]+((i%3)-1)*5;
  bulb[j][i]=(Pos){x+mul(rr,icos(a)),y+by[j],z+mul(rr,isin(a))};
 }
 int old=cull_back;cull_back=1;
 for(int j=0;j<3;j++)for(int i=0;i<12;i++){int k=(i+1)%12;unsigned c=(i&1)?0x2d9311:0xd9bf27;quad(bulb[j][k],bulb[j][i],bulb[j+1][k],bulb[j+1][i],c);}
 // Orange folded crown with broader bottom, tapered long upper cap.
 static const short hy[]={-247,-282,-321,-389,-414},hr[]={48,93,78,27,17};
 Pos head[5][8];for(int j=0;j<5;j++)for(int i=0;i<8;i++){int a=i*512,rr=hr[j]+((i%3)-1)*4;
 head[j][i]=(Pos){x+mul(rr,icos(a))+j*3,y+hy[j]+(i%3-1)*3,z+mul(rr,isin(a))};
 }
 static const unsigned orng[]={0xffa126,0xff8a0d,0xc45c02,0xf0780b,0xffac20,0xff8410,0xffb837,0xf08d0d};
 for(int j=0;j<4;j++)for(int i=0;i<8;i++){int k=(i+1)&7;quad(head[j][k],head[j][i],head[j+1][k],head[j+1][i],orng[i]);}
 Pos top={x+16,y-418,z};for(int i=0;i<8;i++)tri(top,head[4][(i+1)&7],head[4][i],0xffb13b);
 cull_back=old;
 // Side orange folded petal and small green collar strands.
 tri((Pos){x-61,y-284,z-17},(Pos){x-86,y-330,z-18},(Pos){x-41,y-352,z-34},0xff9a18);
 tri((Pos){x-61,y-284,z-17},(Pos){x-41,y-352,z-34},(Pos){x-27,y-296,z-64},0xd56805);
 for(int i=0;i<6;i++){int a=i*683,dx=mul(53,icos(a)),dz=mul(53,isin(a));tri((Pos){x+dx,y-255,z+dz},(Pos){x+mul(dx,4800),y-209,z+mul(dz,4800)},(Pos){x+dx+mul(6,isin(a)),y-242,z+dz-mul(6,icos(a))},0xb3d929);}
}
// Observed ochre clearing, pools of yellow light, pale mottled wall and purple shelf.
// Use the same native flat/Gouraud textured primitive as the early floor.
static void sand_early_tri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2,unsigned ca,unsigned cb,unsigned cc);
static void sand_late_world(void){
 uint16_t old=tpage;tpage=sand_late_page;ground_pass=1;
 for(int z=2560,zi=0;z<SAND_END;zi++){int zz=clamp(z+110,2560,SAND_END);
  if(z<3220&&zz>3220)zz=3220;if(z<3800&&zz>3800)zz=3800;if(z<4850&&zz>4850)zz=4850;if(z<4960&&zz>4960)zz=4960;if(z<5000&&zz>5000)zz=5000;
  static const short e[]={-940,-690,-500,-300,-145,-125,0,125,145,300,500,680,940};
  for(int i=0;i<12;i++){
   int x=e[i],xx=e[i+1];if(z<3220&&x>=-125&&xx<=125)continue;
   if(z>=3800&&z<=4850&&xx<=-690)continue;
   if(z>=5000&&(x< -145||xx>145))continue;
   if(z>=4960&&x>=-145&&xx<=145)continue;
   if(!coarse_visible((x+xx)/2,(z+zz)/2,150))continue;
   unsigned ca=sand_late_tint[zi][i],cb=sand_late_tint[zi][i+1],cc=sand_late_tint[zi+1][i],cd=sand_late_tint[zi+1][i+1];
   Pos a={x,0,z},b={xx,0,z},c={x,0,zz},d={xx,0,zz};
   int u=(i&1)?31:0,ur=31-u,v=(zi&1)?63:0,vr=63-v;
   sand_early_tri(a,b,c,u,v,ur,v,u,vr,ca,cb,cc);sand_early_tri(b,d,c,ur,v,ur,vr,u,vr,cb,cd,cc);
  }z=zz;
 }
 texture_tint=0;texture_shade=128;
 // Native purple cap: horizontal playable center with faceted sloping skirt.
 // The screenshot shows a rounded bright cap against an unidentified dark cavity.
 Pos top[8],rim[8],bottom[8];int cx=0,cz=5080;
 for(int i=0;i<8;i++){int a=i*512;top[i]=(Pos){mul(207,icos(a)),-75,cz+mul(170,isin(a))};rim[i]=(Pos){mul(240,icos(a)),-25,cz+mul(200,isin(a))};bottom[i]=(Pos){mul(185,icos(a)),0,cz+mul(160,isin(a))};}
 texture_shade=170;
 for(int i=0;i<8;i++){int j=(i+1)&7;ttri((Pos){cx,-75,cz},top[i],top[j],112,32,112+mul(15,icos(i*512)),32+mul(30,isin(i*512)),112+mul(15,icos(j*512)),32+mul(30,isin(j*512)));}
 ground_pass=0;
 for(int i=0;i<8;i++){int j=(i+1)&7;texture_shade=155;sand_quad(top[i],top[j],rim[i],rim[j],3);texture_shade=65;sand_quad(rim[i],rim[j],bottom[i],bottom[j],3);}
 // Dark oval in a striated blue flank; purely scenic, not an asserted doorway.
 if(coarse_visible(0,5400,500)){
  Pos center={0,-380,5435},p[10],outer[10];
  for(int i=0;i<10;i++){int a=i*4096/10;p[i]=(Pos){mul(245,icos(a)),-380+mul(275,isin(a)),5430};outer[i]=(Pos){mul(425,icos(a)),-380+mul(390,isin(a)),5450};}
  for(int i=0;i<10;i++){int j=(i+1)%10;tri(center,p[i],p[j],0x08070b);texture_shade=44+i*3;sand_quad(p[i],p[j],outer[i],outer[j],3);}
 }
 // C876/C880: pale cool mottled flank and dark moss at base.
 // Wall placement is a local scenic estimate; visual base matches
 // the existing inner walk boundary and never protrudes into it.
 static const short pale_shift[5][8]={
  {0,0,0,0,0,0,0,0},{16,7,24,39,12,18,31,9},
  {38,21,49,66,34,43,59,25},{74,42,84,108,58,77,99,51},
  {110,65,112,132,90,116,124,72}};
 for(int zi=0,z=3800;z<4850;zi++,z+=150){int zz=clamp(z+150,3800,4850);
  if(!coarse_visible(-690,(z+zz)/2,300))continue;
  int u0=64+(zi%4)*8,u1=u0+7;
  for(int yi=0,y=0;y>-680;yi++,y-=170){
   int b=-690-pale_shift[yi][zi],c=-690-pale_shift[yi][zi+1];
   int d=-690-pale_shift[yi+1][zi],e=-690-pale_shift[yi+1][zi+1];
   static const short shade[]={106,119,132,145};texture_shade=shade[yi];
   f_texquad((Pos){b,y,z},(Pos){c,y,zz},(Pos){d,y-170,z},(Pos){e,y-170,zz},u0,63-yi*16,u1,clamp(47-yi*16,0,63));
  }
 }
 texture_shade=128;tpage=sand_page;
 for(int i=0;i<3;i++)if(coarse_visible(late_rx[i],late_rz[i],170))sand_rock(late_rx[i],late_rz[i],late_rh[i],142);
 SAND_TRUNKS_LATE(sand_trunk);
 // Thin curved stem and small white bulb, observed source C 898s.
 if(coarse_visible(SAND_LAMP_X,SAND_LAMP_Z,180)){
  int x=SAND_LAMP_X,z=SAND_LAMP_Z;box(x,0,z,9,130,9,0x35621d);
  box(x+8,-120,z,8,50,8,0x4c7924);box(x+17,-160,z,7,40,7,0x43781f);
  moon_polyball(x+20,-210,z,18,0xffffce,0xffe953);
 }
 // Short-lived dark marks, local trail spacing/decay estimated.
 for(int i=0;i<16;i++)if(sand_prints[i].age){
  int x=sand_prints[i].x,z=sand_prints[i].z;unsigned col=sand_prints[i].age>35?0x53311c:0x735025;
  Pos q={x,-3,z};
  for(int j=0;j<6;j++){int a=j*683,b=(j+1)*683;tri(q,(Pos){x+mul(8,icos(a)),-3,z+mul(14,isin(a))},(Pos){x+mul(8,icos(b)),-3,z+mul(14,isin(b))},col);}
 }
 tpage=old;texture_shade=128;texture_tint=0;ground_pass=0;
}
// Local static shadow field, smooth per-vertex where necessary; the
// unshadowed tile remains a native flat textured primitive.
static void sand_early_tri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2,unsigned ca,unsigned cb,unsigned cc){
 if(ca==cb&&cb==cc){texture_tint=ca;ttri(a,b,c,u0,v0,u1,v1,u2,v2);texture_tint=0;return;}
 if(depth(a)<104||depth(b)<104||depth(c)<104){texture_tint=ca;ttri(a,b,c,u0,v0,u1,v1,u2,v2);texture_tint=0;return;}
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if(next+sizeof(POLY_GT3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_GT3*p=(POLY_GT3*)next;setPolyGT3(p);
 setRGB0(p,ca>>16,(ca>>8)&255,ca&255);setRGB1(p,cb>>16,(cb>>8)&255,cb&255);setRGB2(p,cc>>16,(cc>>8)&255,cc&255);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);setUV3(p,u0,v0,u1,v1,u2,v2);p->tpage=tpage;p->clut=0;
 addPrim(db[active].ot+clamp(z+500,1,OT_LEN-1),p);next+=sizeof(*p);g_trace.polys++;
}
static void sand_render(void){
 setRGB0(&db[active].draw,19,12,100);tpage=sand_page;ground_pass=1;
 // Grid strips use exact walk surface heights. Violet ramp and brown floor separate.
 for(int z=-220,zi=0;z<2560;zi++){int zz=clamp(z+160,-220,2560);if(z<400&&zz>400)zz=400;if(z<1520&&zz>1520)zz=1520;
  static const short edges[]={-900,-720,-480,-300,-125,0,125,300,480,720,900};
  for(int i=0;i<10;i++){int x=edges[i],xx=edges[i+1];if(z<400&&(x< -480||xx>480))continue;if(z>=1520&&x>=-125&&xx<=125)continue;if(!coarse_visible((x+xx)/2,(z+zz)/2,150))continue;
   int h=z<400?(400-z)/3:0,hh=zz<400?(400-zz)/3:0;
   unsigned ca=sand_early_tint[zi][i],cb=sand_early_tint[zi][i+1],cc=sand_early_tint[zi+1][i],cd=sand_early_tint[zi+1][i+1];
   Pos a={x,h,z},b={xx,h,z},c={x,hh,zz},d={xx,hh,zz};
   int u=(i&1)?31:0,ur=31-u,v=(zi&1)?63:0,vr=63-v;
   sand_early_tri(a,b,c,u,v,ur,v,u,vr,ca,cb,cc);
   sand_early_tri(b,d,c,ur,v,ur,vr,u,vr,cb,cd,cc);
  }z=zz;
 }
 // Solid ramp, same slope as collision, over the ground.
 for(int z=1520;z<3220;){int zz=clamp(z+130,1520,3220);if(z<2560&&zz>2560)zz=2560;
  int h=sand_height(0,z),hh=sand_height(0,zz);
  texture_shade=120;sand_quad((Pos){-125,h-1,z},(Pos){125,h-1,z},(Pos){-125,hh-1,zz},(Pos){125,hh-1,zz},3);
  texture_shade=60;sand_quad((Pos){-125,0,z},(Pos){-125,0,zz},(Pos){-125,h,z},(Pos){-125,hh,zz},3);
  sand_quad((Pos){125,0,z},(Pos){125,0,zz},(Pos){125,h,z},(Pos){125,hh,zz},3);z=zz;
 }
 ground_pass=0;texture_shade=128;
 // Exposed dark cliff sides and irregular tree silhouettes, not a regular corridor.
 for(int z=-220;z<400;z+=155){int zz=clamp(z+155,-220,400),h=(400-z)/3,hh=(400-zz)/3;
  texture_shade=49;sand_quad((Pos){-480,h,z},(Pos){-480,hh,zz},(Pos){-550,h+280,z},(Pos){-550,hh+280,zz},2);
  sand_quad((Pos){480,h,z},(Pos){480,hh,zz},(Pos){550,h+280,z},(Pos){550,hh+280,zz},2);
 }
 SAND_TRUNKS_EARLY(sand_trunk);
 for(int i=0;i<3;i++)sand_rock(sand_rx[i],sand_rz[i],i==1?-65:-42,135);
 // Purple rounded protuberances on the sides of the dark ramp.
 for(int i=0;i<4;i++){int x=i&1?210:-210,z=1700+i*195;moon_polyball(x,-135-i*22,z,62,0x532fac,0x30216c);moon_polyball(x+18,-157-i*22,z+12,42,0x6935bd,0x38277d);}
 sand_plant_draw();
 if(player.z>1850)sand_late_world();
 for(int i=0;i<SAND_GEMS;i++)if(!(sand_mask&(1u<<i)))moon_gem_draw(sand_gx[i],sand_gh[i],sand_gz[i],24,g_trace.frames*22,0xfff883,0xffd322,0xe6a004);
 if(sand_flash)moon_sparks(sand_gx[sand_last],sand_gh[sand_last],sand_gz[sand_last],sand_flash);
 // Ground shadow at actual local height.
 int sy=sand_height(player.x,player.z)-2;Pos q={player.x,sy,player.z};
 for(int i=0;i<8;i++){int a=i*512,b=a+512;tri(q,(Pos){q.x+mul(35,icos(a)),sy,q.z+mul(23,isin(a))},(Pos){q.x+mul(35,icos(b)),sy,q.z+mul(23,isin(b))},0x39271a);}
 alice_draw();day_health_hud();
}
