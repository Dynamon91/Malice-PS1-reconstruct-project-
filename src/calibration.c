#include <stdint.h>
#include <stdio.h>
#include <psxgpu.h>
#include <psxgte.h>
#include <psxpad.h>
#include <psxapi.h>
#include <psxetc.h>
#include <inline_c.h>
#define OT_LEN 1024
#define PACKET_LEN (112*1024)
typedef struct {DISPENV disp; DRAWENV draw; uint32_t ot[OT_LEN]; unsigned char packets[PACKET_LEN] __attribute__((aligned(4)));} Buff;
static Buff db[2];static int active;static unsigned char *next;
static unsigned char pad[2][34] __attribute__((aligned(4)));static short tex[64*32] __attribute__((aligned(4)));
static uint16_t tpage,facepage;
/* Upper VRAM face tiles are reused by the cat and day scenes. */
static unsigned forest_face_dirty;
static unsigned calibration_tile_dirty;
static unsigned debug_font_dirty;
/* PSn00bSDK 0.24's existing font TIM (FntLoad would free/reopen all
 * streams). Restore its glyph and CLUT rectangles without changing
 * stream IDs, only before actual non-health debug text is drawn. */
extern const uint32_t _gpu_debug_font[];
static __attribute__((noinline)) void restore_debug_font(void){
 if(!debug_font_dirty)return;
 TIM_IMAGE font;
 GetTimInfo(_gpu_debug_font,&font);
 RECT glyph=*font.prect,clut=*font.crect;
 glyph.x=960;glyph.y=0;clut.x=960;clut.y=glyph.h;
 DrawSync(0);LoadImage(&glyph,font.paddr);DrawSync(0);
 LoadImage(&clut,font.caddr);DrawSync(0);
 debug_font_dirty=0;
}

#include "alice_face_texture.h"
static MATRIX view;
typedef struct {int x,y,z;} Pos;
static Pos camera_eye;
typedef struct {uint32_t magic,frames;int x,y,z,vy,yaw;uint32_t polys,jumps,landings,collisions,pad,overflow,scene,warning,clipped,bmode,doublejumps,kicks,look,zoom,heading,first_age,peak,menustate,menurow,menusub,menulevel,menuarea,menuchoice,catmask,catpickups,catflips,nesttick,nestseen,nestreturns,witchpage,witchseen,witchdone,witchdemo,mushrooms,mushroomlandings,catstartles,catswipes,witchrepeat,pondseen,pondwet,watercontacts,lilylandings,daypage,daygems,dayhits,dayslashes,dayquakes,daymushlands,dayfalls,dayenemy,titlephase,titleelapsed,titlelabel,titleroute,dayinvited,dayriding,dayridetick,dayrides,dayislandlands,dayboosts,daykeys,daykeypickups,dayisland,dayneststate,daynesttick,daynestlands,daynestclears,dayhillseen,daykeymask,daybonelands,dayskullseen,dayintrotick,dayintroseen,dayclifflands,daycliffmask,daycliffseen,daybirdlands,daybirdseen,daybirdlower,dayexitseen,dayexitentered,dayexitland,dayhp,daydamage,dayinvuln,dayfoehp,dayfoehits,dayfoestate,dayfoephase,moonphase,moontick,moonzone,moonreached,moonwalls,moonlands,moonorbstate,moonorbhits,moonflash,moongold,moongoldflash,moonside,moonplatformmask,moonplatformlands,moonvoidreturns,moonlater,moonfinal,moongemmask,moongemflash,moonpurple,moonpurplejumps,moonsweep,moonend,moonendtick,wingpage,wingpages,wingrun,winghits,wingdown,wingcrouch,wingjumps,wingrecoveries,wingfinish,wingmask,winglate,winggems,winggemflash,wingheart,wingtunnel,wingtunnelexit,wingendtick,sandmask,sandflash,sandramp,sandrocks,sandplant,sandwalls,sandlands,sandlate,sandlamp,sandpale,sandshelf,sandlatelands,sandfeet,firemask,fireflash,firering,fireroom,fireshelf,firelands,firewalls,firedamage,firelate,firelatedamage,firepuff,firezeromoves,firezerojumps,fireleaf,firelateshelf,firelatering,firerecover,firereturnring,fireportal,fireportaltick,firereturns,firereturnhit,firebranch,escortroot,escortpillar,escorttiers,escortlands,escortwalls,escortdialog,escortseen,escortactive,escortmoves,escortnpcx,escortnpcz,escortlate,escortvoids,escortgold,escortgoldflash,escortfoestage,escortfoecontacts,escortfoehits,escortfoeflash,escortfoex,escortfoez,escortflowers,escortstone,escortinner,escortgreen,escortstem,escortlower,escortupper,escortnewlands,escortleafseen,escortlastlower,escortlastupper,escortlaststem,escortreturn,escortreturntick;int camx,camy,camz,camangle,camblocked,modelhair,modelblink;uint32_t dayclip,daylandclip,dayclipemit,dayscreenclip,dayhorizon,dayhorizonpackets,waterfadehash[4],waterfadestrips,islandsidehash,islandsupport,hazelevel,hazecutoff,hazecolumns,hazetiles,columnhash,flyhash,flypolys,flywings;int flyphase,flytip,flyspan,flygrip;uint32_t fernmask,fernpolys,farislets,packetbytes,packetpolys,packetdrops;} Trace;
volatile Trace g_trace;
static Pos player={0,0,-115};static int vy,grounded=1,heading=0,yaw=0,steps,closeup;
static int forest_mode=1,forest_sign,forest_compare,forest_dialog_id,cal_font_id,menu_notice_id,cat_mode,cat_compare;
static int texture_shade=128,texture_tint=0;
static int moon_mode,moon_zone,sand_mode,fire_mode,escort_mode;
static int wing_mode,wing_tutorial,wing_down,wing_crouch,wing_analog;
static int day_mode,day_slash_timer,day_quake_timer,day_hurt_timer;
static unsigned day_intro_tick,day_intro_seen;
static unsigned day_riding;static int day_flycam;
static unsigned witch_page,witch_seen,witch_done,witch_start,witch_demo_tick,witch_demo_start;
static int witch_main_dialog(void){return cat_mode&&witch_page&&witch_page!=8&&witch_page!=12&&!witch_demo_tick;}
static int camera_focal=210;
static unsigned cat_startle_timer,cat_swipe_timer,cat_startles,cat_swipes,mushroom_landings;
static unsigned cat_nest_tick,cat_nest_seen,cat_nest_returns,cat_nest_start;
static int b_controls,b_unarmed,kick_timer,lookaround,look_pitch,jump_age,double_used,peak;
static int clamp(int x,int a,int b){return x<a?a:x>b?b:x;}
static int abs_i(int a){return a<0?-a:a;}
static int mul(int a,int b){return (a*b)>>12;}
enum {DAY_TREE_X=-490,DAY_TREE_Z=570};
static int day_camera_live,day_camera_angle,day_camera_blocked;
static int camera_angle_diff(int a,int b){return ((a-b+2048)&4095)-2048;}
/* Protect the line of sight to the character, including a margin for the
 * visible trunk, shoulder and carried Bat. This is reconstruction camera
 * logic, not the original game's recovered implementation. */
static int day_camera_clear(int angle,int dist){
 int sn=isin(angle),cs=icos(angle),dx=player.x-DAY_TREE_X,dz=player.z-DAY_TREE_Z;
 // Closest point on the fixed-point horizontal sight segment, excluding
 // the last 135 world units at the character. The 430-unit margin covers
 // projected body and root edges, not just the central ray.
 int radial=dx*dx+dz*dz,along=mul(dx,sn)+mul(dz,cs);
 // Close to the trunk, favor the outward half of the viewing orbit.
 // A stricter angle near its collision radius protects the whole body.
 if(radial<440*440){
  int limit=clamp((440*440-radial)*95/(440*440-308*308),0,95);
  if(along>0||along*along*100<radial*limit)return 0;
 }
 int r=clamp(along,135,dist);
 dx-=mul(sn,r);dz-=mul(cs,r);
 return dx*dx+dz*dz>=430*430;
}
static int day_camera_adjust(int requested,int dist){
 int dx=player.x-DAY_TREE_X,dz=player.z-DAY_TREE_Z;
 if(!day_camera_live&&dx*dx+dz*dz>(dist+430)*(dist+430)){day_camera_blocked=0;return requested;}
 day_camera_blocked=!day_camera_clear(requested,dist);
 int desired=requested;
 if(day_camera_blocked){
  int best=100000;
  // First clear candidate per direction is nearest; the continuity
  // penalty prefers the previous side when the two candidates are close.
  for(int sign=-1;sign<=1;sign+=2)for(int off=32;off<=2048;off+=32){
   int a=(requested+sign*off)&4095;
   if(!day_camera_clear(a,dist))continue;
   int cost=off*4+(day_camera_live?abs_i(camera_angle_diff(a,day_camera_angle)):0);
   if(cost<best){best=cost;desired=a;}
   break;
  }
 }
 if(!day_camera_live&&!day_camera_blocked){day_camera_angle=requested;return requested;}
 if(!day_camera_live||!day_camera_clear(day_camera_angle,dist)){
  day_camera_angle=desired;
 }else{
  int delta=camera_angle_diff(desired,day_camera_angle);
  int dir=delta<0?-1:1;
  int n=abs_i(delta);
  /* Take the other arc if the short arc goes through the tree. */
  for(int i=32;i<n;i+=32)if(!day_camera_clear((day_camera_angle+dir*i)&4095,dist)){dir=-dir;n=4096-n;break;}
  int step=clamp(n,0,96),next=(day_camera_angle+dir*step)&4095;
  if(day_camera_clear(next,dist))day_camera_angle=next;
 }
 day_camera_live=day_camera_angle!=requested;
 return day_camera_angle;
}
/* Local witch doorway camera obstruction correction. Control yaw remains
 * the requested angle; only the view yaw slides around the two visible
 * support trunks and the solid front of the reconstructed dwelling. */
static int witch_camera_live,witch_camera_angle,witch_camera_blocked;
static int witch_camera_clear(int angle,int dist){
 int sn=isin(angle),cs=icos(angle);
 static const short cx[2]={-510,710},cz[2]={6640,6770},radius[2]={315,235};
 for(int i=0;i<2;i++){
  int dx=player.x-cx[i],dz=player.z-cz[i],along=mul(dx,sn)+mul(dz,cs);
  int r=clamp(along,90,dist);dx-=mul(sn,r);dz-=mul(cs,r);
  if(dx*dx+dz*dz<radius[i]*radius[i])return 0;
 }
 int ex=player.x-mul(sn,dist),ez=player.z-mul(cs,dist);
 return !(ez>=6740&&abs_i(ex)<850);
}
static int witch_camera_adjust(int requested,int dist){
 witch_camera_blocked=!witch_camera_clear(requested,dist);
 int desired=requested;
 if(witch_camera_blocked){
  int best=100000;
  for(int sign=-1;sign<=1;sign+=2)for(int off=32;off<=2048;off+=32){
   int a=(requested+sign*off)&4095;
   if(!witch_camera_clear(a,dist))continue;
   int cost=off*4+(witch_camera_live?abs_i(camera_angle_diff(a,witch_camera_angle)):0);
   if(cost<best){best=cost;desired=a;}break;
  }
 }
 if(!witch_camera_live&&!witch_camera_blocked){witch_camera_angle=requested;return requested;}
 if(!witch_camera_live||!witch_camera_clear(witch_camera_angle,dist))witch_camera_angle=desired;
 else{
  int delta=camera_angle_diff(desired,witch_camera_angle),dir=delta<0?-1:1,n=abs_i(delta);
  for(int i=32;i<n;i+=32)if(!witch_camera_clear((witch_camera_angle+dir*i)&4095,dist)){dir=-dir;n=4096-n;break;}
  int step=clamp(n,0,96),next=(witch_camera_angle+dir*step)&4095;
  if(witch_camera_clear(next,dist))witch_camera_angle=next;
 }
 witch_camera_live=witch_camera_angle!=requested;
 return witch_camera_angle;
}
/* Camera sight line against the actual 6/1/15 wall segments.
 * The controller yaw remains untouched; only the horizontal camera
 * radius and pitch respond to the first expanded wall contact. */
static int moon_camera_blocked;
static unsigned moon_phase; /* state is defined in moon_scene.h */
typedef struct {short x0,z0,x1,z1;unsigned char guard;} MoonCamWall;
static const MoonCamWall moon_cam_walls[]={
 {240,-600,240,960,0},{-240,-600,-240,480,0},{-240,-600,240,-600,0},
 {-1120,960,240,960,0},{-1120,480,-240,480,0},
 {-1480,360,-1120,360,0},{-1480,1080,-1450,1080,0},{-1110,1080,-1120,1080,0},{-1480,360,-1480,1080,0},
 {-1450,1080,-1450,2070,0},{-1450,2070,-1450,2420,1},{-1450,2420,-1110,2420,1},{-1110,1080,-1110,2070,0},
 {-1120,360,-1120,480,0},{-1120,960,-1120,1080,0},
 {430,2110,1020,2110,2},{430,2410,1020,2410,2},{1020,2110,1020,2150,2},{1020,2290,1020,2410,2},
 {1020,2150,1100,2150,3},{1020,2290,1100,2290,3},
 {1100,1910,1760,1910,3},{1100,2600,1760,2600,3},{1760,1910,1760,2600,3},
 {1100,1910,1100,2150,4},{1100,2290,1100,2600,4}
};
static int moon_cam_axis(int root,int dir,int lo,int hi,int *enter,int *leave){
 if(!dir)return root>=lo&&root<=hi;
 int a=(lo-root)*4096/dir,b=(hi-root)*4096/dir;
 if(a>b){int t=a;a=b;b=t;}
 if(a>*enter)*enter=a;if(b<*leave)*leave=b;
 return *enter<=*leave;
}
static int moon_cam_radius(int sn,int cs,int d){
 int dx=-sn,dz=-cs,limit=d;
 for(unsigned i=0;i<sizeof(moon_cam_walls)/sizeof(moon_cam_walls[0]);i++){
  MoonCamWall w=moon_cam_walls[i];
  if((w.guard==1&&moon_zone==4)||(w.guard==2&&(moon_zone==5||player.z<1470))||
     (w.guard==3&&player.x<400)||(w.guard==4&&(player.x<400||moon_zone==5)))continue;
  int lx=(w.x0<w.x1?w.x0:w.x1)-32,hx=(w.x0>w.x1?w.x0:w.x1)+32;
  int lz=(w.z0<w.z1?w.z0:w.z1)-32,hz=(w.z0>w.z1?w.z0:w.z1)+32;
  int ex=player.x+mul(dx,limit),ez=player.z+mul(dz,limit);
  if((player.x<lx&&ex<lx)||(player.x>hx&&ex>hx)||(player.z<lz&&ez<lz)||(player.z>hz&&ez>hz))continue;
  int en=0,lv=limit;
  if(moon_cam_axis(player.x,dx,lx,hx,&en,&lv)&&moon_cam_axis(player.z,dz,lz,hz,&en,&lv)&&en<limit)limit=clamp(en-3,0,limit);
 }
 return limit;
}
static int moon_cam_sqrt(int n){
 unsigned x=(unsigned)n,b=1u<<30,r=0;
 while(b>x)b>>=2;while(b){if(x>=r+b){x-=r+b;r=(r>>1)+b;}else r>>=1;b>>=2;}return (int)r;
}
/* Local reconstructed escort corridor: conservative horizontal ray against
 * both solid blue side panels, including the upper sloping 25-unit edge.
 * Keep the controller yaw unchanged. A 12-unit margin fits the narrow ledge. */
static int escort_camera_blocked;
static int escort_cam_radius(int sn,int cs,int d){
 if(player.z+d<4328||player.z-d>5062)return d;
 int limit=d,dx=-sn,dz=-cs;
 for(int side=-1;side<=1;side+=2){
  int lx=side<0?-297:248,hx=side<0?-248:297;
  int en=0,lv=limit;
  if(moon_cam_axis(player.x,dx,lx,hx,&en,&lv)&&moon_cam_axis(player.z,dz,4328,5062,&en,&lv)&&en<limit)limit=clamp(en-3,0,limit);
 }
 return limit;
}
/* Local nest-ledge camera line of sight against the reconstructed
 * vertical cliff panels. Evaluate the ray to Alice's torso, keeping the
 * control yaw untouched. Slide the eye along the near side of a panel
 * rather than letting an exterior view render its solid back face. */
static int day_ledge_cam_cross(Pos e,int plane,int xmin,int xmax,int ymin,int ymax){
 int z=player.z,sy=player.y-120;
 if(z>=plane||e.z<=plane)return 0;
 int d=e.z-z,t=plane-z;
 int x=player.x+(e.x-player.x)*t/d,y=sy+(e.y-sy)*t/d;
 return x>=xmin-30&&x<=xmax+30&&y>=ymin-24&&y<=ymax+24;
}
static __attribute__((noinline)) int day_ledge_cam_adjust(Pos*e,int*cs,int*sn,int*cp,int*sp,int*focal){
 if(player.x<1410||player.x>2660||player.z<5300||player.z>=6020||player.y>-235)return 0;
 int old=e->z;
 /* Continuous safe envelope instead of releasing the camera as soon
  * as the requested ray passes a wall corner. Across the documented
  * ledge, the back plane remains a constraint; the shorter left
  * panel blends out over a 240-unit horizontal margin. */
 int limit=6018;
 int left=5798+clamp((e->x-1510)*220/240,0,220);
 if(left<limit)limit=left;
 if(player.z<5750&&player.y-120>-624){
  int outside=player.x<1450?1450-player.x:player.x>1840?player.x-1840:0;
  int lip=player.z-32+outside*2;
  if(lip<limit)limit=lip;
 }
 if(e->z>limit)e->z=limit;
 /* Fallback exact bounded ray in any edge case outside the envelope. */
 if(day_ledge_cam_cross(*e,6050,710,2630,-1340,-310))e->z=6018;
 if(day_ledge_cam_cross(*e,5830,710,1470,-910,-310))e->z=5798;
 if(player.z<5750&&day_ledge_cam_cross(*e,5750,1450,1840,-600,-310))e->z=player.z-32;
 if(e->z==old)return 0;
 int dx=player.x-e->x,dz=player.z-e->z,d=moon_cam_sqrt(dx*dx+dz*dz);
 if(d){*sn=dx*4096/d;*cs=dz*4096/d;}
 int dy=player.y-120-e->y;if(dy<120)dy=120;
 int len=moon_cam_sqrt(d*d+dy*dy);if(!len)len=1;
 *cp=d*4096/len;*sp=dy*4096/len;
 int lens=clamp(105+d/5,105,185);if(lens<*focal)*focal=lens;
 return 1;
}
/* Skull at the grass bank: keep the actual eye and torso sightline on
 * the accessible side of the giant stone shell. Native camera orbits
 * used to pass through the reconstructed closed rear and eye recesses.
 * Preserve the requested controller/character heading, route and mesh.
 * This is a conservative camera envelope, not recovered source logic. */
static __attribute__((noinline)) int day_skull_cam_adjust(Pos*e,int*cs,int*sn,int*cp,int*sp,int*focal){
 if(player.z<2720||player.z>4920||player.x<-940||player.x>1640)return 0;
 int dx=e->x-player.x,dz=e->z-player.z,sy=player.y-120,dy=e->y-sy;
 if(player.y<-850||sy>20)return 0;
 /* Expanded closed silhouette; includes the 430-unit rear cap. */
 int en=0,lv=4096;
 int crosses=moon_cam_axis(player.x,dx,-132,832,&en,&lv)&&
    moon_cam_axis(player.z,dz,3628,4108,&en,&lv)&&
    moon_cam_axis(sy,dy,-857,40,&en,&lv);
 int ox=e->x,oz=e->z;
 /* Pick a separating face of the solid, favoring the largest margin
  * at a corner. The root is never moved. Preserve lateral eye offset;
  * slide away from the face instead of entering it or reversing yaw. */
 int front=3642-player.z,back=player.z-4071,left=-95-player.x,right=player.x-795;
 int side=0,best=front;
 if(back>best){best=back;side=1;}
 if(left>best){best=left;side=2;}
 if(right>best){best=right;side=3;}
 if(best<0)return 0; /* root above/in collision edge: don't invent a path */
 /* At the front, slide along a continuous plane even before the
  * sight segment hits a corner. Retract toward the player gradually
  * as Alice approaches the wall; do not jump at the first contact. */
 if(side==0){
  int lim=3596-clamp((player.z-3500)*140/136,0,140);
  int outside=clamp(abs_i(player.x-350)-480,0,300);
  lim+=outside*2;
  if(e->z>lim)e->z=lim;
  if(crosses&&e->z>3596)e->z=3596;
 }
 if(side==1){
  int lim=4122+clamp((4250-player.z)*130/160,0,130);
  int outside=clamp(abs_i(player.x-350)-480,0,300);
  lim-=outside*2;
  if(e->z<lim)e->z=lim;
  if(crosses&&e->z<4122)e->z=4122;
 }
 if(side==2||side==3){
  int sign=side==2?-1:1,root=sign*(player.x-350);
  /* Keep the same continuous side plane on the key route. Blend it
   * out on distant end-corners of the meadow, where the normal view
   * does not face the skull. Actual intersecting rays retain a margin. */
  int outside=clamp(player.z<3580?3580-player.z:player.z>4090?player.z-4090:0,0,600);
  int fade=clamp((root>750?root-750:0)*outside/12,0,600);
  int lim=514+clamp((620-root)*140/175,0,140)-fade;
  int p=sign*(e->x-350);
  if(p<lim)p=lim;
  if(crosses&&p<514)p=514;
  e->x=350+sign*p;
 }
 if(e->x==ox&&e->z==oz)return 0;
 dx=player.x-e->x;dz=player.z-e->z;
 int d=moon_cam_sqrt(dx*dx+dz*dz),h=player.y-120-e->y;
 if(d){*sn=dx*4096/d;*cs=dz*4096/d;}
 if(h<120)h=120;
 int len=moon_cam_sqrt(d*d+h*h);if(!len)len=1;
 int w=clamp((abs_i(e->x-ox)+abs_i(e->z-oz))*4096/100,0,4096);
 *cp+=mul(d*4096/len-*cp,w);*sp+=mul(h*4096/len-*sp,w);
 int lens=clamp(115+d/5,115,200);if(lens<*focal)*focal+=mul(lens-*focal,w);
 return 1;
}
static int day_haze_level(void);
static int day_cap_camera_weight(void);
static int day_bird_camera_weight(void);
static void camera(void){
 int cs=icos(yaw),sn=isin(yaw),cp=forest_mode?3473:3790,sp=forest_mode?2171:1550;
 if(forest_mode&&b_controls){cp=icos(364+look_pitch);sp=isin(364+look_pitch);}
 int rad=forest_mode?(closeup?350:505):(closeup?400:760),high=forest_mode?(closeup?405:570):(closeup?270:360);
 // The long brush-tail is taller and closer to the lens than the
 // humanoid. The old shallow pitch cropped both ends during orbit.
 // Keep the requested yaw (and therefore control basis) untouched.
 // Scripted C comparison, nest and witch cameras below still override.
 witch_camera_blocked=0;
 if(cat_mode){rad=closeup?405:447;high=closeup?515:570;cp=2720;sp=3062;
  if(player.z>=6200&&player.z<=6850&&abs_i(player.x)<450&&!cat_compare&&!cat_nest_tick&&!witch_page&&!witch_demo_tick){
   int a=witch_camera_adjust(yaw,rad);cs=icos(a);sn=isin(a);
  }else witch_camera_live=0;
 }else witch_camera_live=0;
 Pos e={player.x-mul(sn,rad),player.y-high,player.z-mul(cs,rad)};
 if(day_mode){
  cp=3513;sp=2105;int d=closeup?380:530;
  if(!day_intro_tick&&!day_riding&&!day_flycam&&player.z<2000&&player.y<120){
   int ca=day_camera_adjust(yaw,d);cs=icos(ca);sn=isin(ca);
  }else day_camera_live=day_camera_blocked=0;
  e=(Pos){player.x-mul(sn,d),player.y-(closeup?360:490),player.z-mul(cs,d)};
 }else day_camera_live=day_camera_blocked=0;
 if(day_mode&&player.z>=3050&&player.z<3650&&player.x<850&&!day_riding){cp=3800;sp=1530;int d=player.z<3450?820:650;e=(Pos){player.x-mul(sn,d),player.y-(player.z<3450?620:490),player.z-mul(cs,d)};}
 if(day_mode&&day_intro_tick){
  int t=day_intro_tick;
  if(t<840){
   int u=clamp(t-325,0,240),a=clamp(t-500,0,340)*950/340;
   cs=icos(a);sn=isin(a);cp=icos(u*310/240);sp=isin(u*310/240);
   int r=480+u*1000/240;
   e=(Pos){-mul(sn,r),-52-u*315/240,80-mul(cs,r)};
  }else{
   int u=clamp(t-840,0,180);
   cs=4096;sn=0;cp=icos(180+u*180/180);sp=isin(180+u*180/180);
   e=(Pos){player.x,player.y-680+u*190/180,player.z-1000+u*470/180};
  }
 }
 if(day_mode&&player.x>1480&&player.z>5300){cp=3800;sp=1530;int d=closeup?500:760;e=(Pos){player.x-mul(sn,d),player.y-(closeup?410:560),player.z-mul(cs,d)};}
 if(day_mode&&player.z>=5850&&player.y<=-590&&player.x>=1450&&player.x<=1840){cp=3930;sp=1152;int d=closeup?320:450;e=(Pos){player.x-mul(sn,d),player.y-(closeup?260:360),player.z-mul(cs,d)};}
 if(day_mode&&(day_riding||day_flycam)){cp=3800;sp=1530;int d=850;e=(Pos){player.x-mul(sn,d),player.y-600,player.z-mul(cs,d)};}
 // The later C flight and local islands are viewed increasingly from
 // above, with the distant landscape sliding toward the top edge.
 if(day_mode){
  int f=day_haze_level();
  if(f){
   int ride=day_riding||day_flycam;
   int d=ride?850:closeup?380:530,h=ride?600:closeup?360:490;
   d+=mul((ride?750:closeup?350:395)-d,f);
   h+=mul((ride?800:closeup?460:500)-h,f);
   cp+=mul((ride?3100:3030)-cp,f);sp+=mul((ride?2684:2756)-sp,f);
   e=(Pos){player.x-mul(sn,d),player.y-h,player.z-mul(cs,d)};
  }
 }
 // C602–606: low cap invitation framing, easing into the existing
 // high flight camera. Visual interpolation only: movement, jump and
 // ride-state timing are deliberately untouched.
 if(day_mode){
  int w=day_cap_camera_weight();
  if(w){
   cp+=mul(4076-cp,w);sp+=mul(-400-sp,w);
   int loweye=day_riding?player.y-290:-308;
   if(loweye>-308)loweye=-308;
   e.y+=mul(loweye-e.y,w);
  }
 }
 int moon_camera_focal=210;moon_camera_blocked=0;
 if(moon_mode){cp=3870;sp=1340;int d=closeup?270:340,h=closeup?250:310;if((moon_zone==2||moon_zone==4)&&!closeup){cp=3760;sp=1624;d=475;h=360;}if(moon_zone==5&&!closeup){cp=2680;sp=3100;d=360;h=460;}
  int safe=moon_cam_radius(sn,cs,d);
  if(safe<d){
   moon_camera_blocked=1;d=safe;
   // Aim at the torso from the constrained radius, so the complete
   // character does not disappear below the screen as the camera nears.
   // Tight horizontal clearances use a higher, wider view rather
   // than cropping the head at the normal lens. The chamber ceiling
   // remains above the camera when the player jumps.
   if(h<340)h=340;
   if(player.x>=-1480&&player.x<=-1120&&player.z>=360&&player.z<=1080&&h>365+player.y)h=365+player.y;
   moon_camera_focal=clamp(95+d/5,105,155);
   int dy=h-120,len=moon_cam_sqrt(d*d+dy*dy);if(!len)len=1;
   cp=d*4096/len;sp=dy*4096/len;
  }
  // C1504--1548: the normal corridor framing is wider, and the
  // chamber/side passage show a smaller actor against the stone walls.
  // Retain the requested horizontal eye, pitch, and wall-clearance ray.
  if(!closeup&&!moon_phase&&moon_zone<=4){
   if(!moon_camera_blocked){
    moon_camera_focal=(moon_zone>=1&&moon_zone<=4)?145:174;
    if(moon_zone<=4){cp=moon_zone?3584:3741;sp=moon_zone?1980:1667;}
   }
   else if(moon_zone>=1&&moon_zone<=4)moon_camera_focal=clamp(moon_camera_focal-15,95,140);
  }
  e=(Pos){player.x-mul(sn,d),player.y-h,player.z-mul(cs,d)};
 }
 escort_camera_blocked=0;
 if(escort_mode){cp=3590;sp=1970;int d=closeup?320:player.z>=5280?780:player.z>=2440?660:player.z>=820?450:580,h=closeup?300:player.z>=5280?630:player.z>=2440?540:player.z>=820?400:480;
  int ex=player.x-mul(sn,d),ez=player.z-mul(cs,d),want=d;
  // Project the requested orbit into the safe inner corridor. Sliding
  // along its sides preserves continuous eye motion instead of snapping
  // the radial distance on first contact with a nearby panel.
  if(abs_i(player.x)<=240&&player.z>=4110&&player.z<=5250){
   int w=clamp((player.z-4110)*4096/200,0,4096);
   int out=clamp((5250-player.z)*4096/200,0,4096);
   if(out<w)w=out;
   int inside=clamp(ex,-245,245);
   ex+=mul(inside-ex,w);
  }
  int dx=player.x-ex,dz=player.z-ez;
  if(player.z+want>=4328&&player.z-want<=5062){
  d=moon_cam_sqrt(dx*dx+dz*dz);
  if(d){
   int a=dx*4096/d,b=dz*4096/d;
   int safe=escort_cam_radius(a,b,d);
   if(safe<d){ex=player.x-mul(a,safe);ez=player.z-mul(b,safe);dx=player.x-ex;dz=player.z-ez;d=moon_cam_sqrt(dx*dx+dz*dz);}
  }
  if(ex!=player.x-mul(sn,want)||ez!=player.z-mul(cs,want)){
   escort_camera_blocked=1;
   // Ease the apparent yaw back to the requested angle as the eye
   // gets almost overhead; controller yaw is still untouched.
   if(d){
    int w=clamp(d*4096/140,0,4096),a=dx*4096/d,b=dz*4096/d;
    int x=sn+mul(a-sn,w),z=cs+mul(b-cs,w);
    int len=moon_cam_sqrt(x*x+z*z);if(len){sn=x*4096/len;cs=z*4096/len;}
   }
   int w=clamp((want-d)*4096/300,0,4096);
   int high=closeup?clamp(475-d/5,410,475):clamp(590-d/6,490,590);
   h+=mul(high-h,w);
   int dy=h-110,len=moon_cam_sqrt(d*d+dy*dy);if(!len)len=1;
   cp+=mul(d*4096/len-cp,w);sp+=mul(dy*4096/len-sp,w);
   int lens=closeup?clamp(130+d/6,130,175):clamp(115+d/5,115,185);
   moon_camera_focal=210+mul(lens-210,w);
  }
  }
  e=(Pos){ex,player.y-h,ez};
 }
 if(fire_mode){cp=3660;sp=1830;if(player.x>520&&player.z>=3370&&player.z<=3730){cs=0;sn=4096;}int d=closeup?320:player.z>2080?620:485,h=closeup?300:player.z>2080?515:410;e=(Pos){player.x-mul(sn,d),player.y-h,player.z-mul(cs,d)};}
 if(sand_mode){cp=3500;sp=2120;if(player.z>=3800&&player.z<=4850&&player.x<-480){cs=icos(3600);sn=isin(3600);}int d=closeup?350:player.z<400?620:player.z>3220?810:player.z>2050?500:760;int h=closeup?320:player.z<400?505:player.z>3220?650:player.z>2050?415:640;e=(Pos){player.x-mul(sn,d),player.y-h,player.z-mul(cs,d)};}
 if(wing_mode){cp=wing_tutorial?3995:3720;sp=wing_tutorial?900:1710;int d=wing_tutorial?365:560,h=wing_tutorial?245:405;if(!wing_tutorial&&player.z>=6800&&player.z<7410){cp=3910;sp=1220;d=285;h=250;}e=(Pos){player.x,player.y-h,player.z-d};}
 if(cat_mode&&cat_compare){cs=4080;sn=-362;cp=3513;sp=2105;e=(Pos){-16,-575,-589};}
 if(cat_mode&&cat_nest_tick){cs=4096;sn=0;cp=4096;sp=0;e=(Pos){0,0,0};}
 if(cat_mode&&(witch_page&&witch_page!=12||witch_demo_tick)){cs=4096;sn=0;cp=4038;sp=687;e=(Pos){0,-330,4900};}
 if(cat_mode&&witch_demo_tick>=240){cs=4096;sn=0;cp=3430;sp=2240;int t=clamp((int)witch_demo_tick-240,0,270);e=(Pos){-1000-t*200/270,-560+t*200/270,5480+t*420/270};}
 if(forest_mode&&forest_compare){cs=3951;sn=1080;cp=3450;sp=2204;e=(Pos){-24,-620,-472};}
 // C330–370 main conversation: an independently calibrated wider
 // lens and near foreground feline; unaffected cutaways retain their camera.
 int focal=moon_camera_focal;
 if(day_mode&&!day_intro_tick&&!day_riding&&!day_flycam){int w=day_bird_camera_weight();if(w){cp+=mul(4040-cp,w);sp+=mul(675-sp,w);focal-=mul(55,w);}}
 if(day_mode&&!day_intro_tick&&!day_riding&&!day_flycam&&day_ledge_cam_adjust(&e,&cs,&sn,&cp,&sp,&focal))day_camera_blocked=1;
 if(day_mode&&!day_intro_tick&&!day_riding&&!day_flycam&&day_skull_cam_adjust(&e,&cs,&sn,&cp,&sp,&focal))day_camera_blocked=1;
 if(witch_main_dialog()){cs=4096;sn=0;cp=3908;sp=1228;e=(Pos){player.x+15,-330,player.z-410};focal=112;}
 if(focal!=camera_focal){gte_SetGeomScreen(focal);camera_focal=focal;}
 camera_eye=e;
 view.m[0][0]=cs;view.m[0][1]=0;view.m[0][2]=-sn;
 view.m[1][0]=-mul(sp,sn);view.m[1][1]=cp;view.m[1][2]=-mul(sp,cs);
 view.m[2][0]=mul(cp,sn);view.m[2][1]=sp;view.m[2][2]=mul(cp,cs);
 for(int j=0;j<3;j++)view.t[j]=-((view.m[j][0]*e.x+view.m[j][1]*e.y+view.m[j][2]*e.z)>>12);
 gte_SetRotMatrix(&view);gte_SetTransMatrix(&view);
}
static int depth(Pos p){return ((view.m[2][0]*p.x+view.m[2][1]*p.y+view.m[2][2]*p.z)>>12)+view.t[2];}
static int project(Pos a,Pos b,Pos c,short *xy,int *ot){
 int z0=depth(a),z1=depth(b),z2=depth(c);
 if(z0<90||z1<90||z2<90)return 0;
 SVECTOR aa={a.x,a.y,a.z,0},bb={b.x,b.y,b.z,0},cc={c.x,c.y,c.z,0};
 gte_ldv3(&aa,&bb,&cc);gte_rtpt();
 gte_stsxy0((uint32_t*)(xy+0));gte_stsxy1((uint32_t*)(xy+2));gte_stsxy2((uint32_t*)(xy+4));
 if((xy[0]<0&&xy[2]<0&&xy[4]<0)||(xy[0]>=320&&xy[2]>=320&&xy[4]>=320)||(xy[1]<0&&xy[3]<0&&xy[5]<0)||(xy[1]>=240&&xy[3]>=240&&xy[5]>=240))return 0;
 *ot=(z0+z1+z2)/24;return *ot>0&&*ot<OT_LEN;
}
static int cull_back,ground_pass;
static void tri_raw(Pos a,Pos b,Pos c,uint32_t color){
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if(cull_back&&((xy[2]-xy[0])*(xy[5]-xy[1])-(xy[3]-xy[1])*(xy[4]-xy[0]))<=0)return;
 if(next+sizeof(POLY_F3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_F3*p=(POLY_F3*)next;setPolyF3(p);setRGB0(p,color>>16,(color>>8)&255,color&255);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);addPrim(db[active].ot+clamp(z+(ground_pass==2?450:ground_pass?500:0),1,OT_LEN-1),p);next+=sizeof(*p);g_trace.polys++;
}
typedef struct{Pos p;int u,v;} ClipVert;
static unsigned clip_count;
static int nearclip(ClipVert *in,ClipVert *out){
 int n=0;
 for(int i=0;i<3;i++){
  ClipVert a=in[i],b=in[(i+1)%3];int da=depth(a.p)-104,dbb=depth(b.p)-104;
  if(da>=0)out[n++]=a;
  if((da<0)!=(dbb<0)){
   int t=(da*4096)/(da-dbb);
   ClipVert c={{a.p.x+mul(b.p.x-a.p.x,t),a.p.y+mul(b.p.y-a.p.y,t),a.p.z+mul(b.p.z-a.p.z,t)},a.u+mul(b.u-a.u,t),a.v+mul(b.v-a.v,t)};
   out[n++]=c;
  }
 }
 if(n>0&&n!=3)clip_count++;
 return n;
}
static void tri(Pos a,Pos b,Pos c,uint32_t color){
 if(forest_mode!=1|| (depth(a)>=104&&depth(b)>=104&&depth(c)>=104)){tri_raw(a,b,c,color);return;}
 ClipVert in[3]={{a,0,0},{b,0,0},{c,0,0}},out[4];int n=nearclip(in,out);
 for(int i=1;i<n-1;i++)tri_raw(out[0].p,out[i].p,out[i+1].p,color);
}
static void quad(Pos a,Pos b,Pos c,Pos d,uint32_t color){tri(a,b,c,color);tri(b,d,c,color);}
static void ttri_raw(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2){
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if(cull_back&&((xy[2]-xy[0])*(xy[5]-xy[1])-(xy[3]-xy[1])*(xy[4]-xy[0]))<=0)return;
 if(next+sizeof(POLY_FT3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_FT3*p=(POLY_FT3*)next;setPolyFT3(p);if(texture_tint)setRGB0(p,texture_tint>>16,(texture_tint>>8)&255,texture_tint&255);else setRGB0(p,texture_shade,texture_shade,texture_shade);setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);
 setUV3(p,u0,v0,u1,v1,u2,v2);p->tpage=tpage;p->clut=0;addPrim(db[active].ot+clamp(z+(ground_pass==2?450:ground_pass?500:0),1,OT_LEN-1),p);next+=sizeof(*p);g_trace.polys++;
}
static void ttri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2){
 if(forest_mode!=1|| (depth(a)>=104&&depth(b)>=104&&depth(c)>=104)){ttri_raw(a,b,c,u0,v0,u1,v1,u2,v2);return;}
 ClipVert in[3]={{a,u0,v0},{b,u1,v1},{c,u2,v2}},out[4];int n=nearclip(in,out);
 for(int i=1;i<n-1;i++)ttri_raw(out[0].p,out[i].p,out[i+1].p,out[0].u,out[0].v,out[i].u,out[i].v,out[i+1].u,out[i+1].v);
}
static void tile(int x,int z,int path){
 int u=path?32:0;Pos a={x,0,z},b={x+192,0,z},c={x,0,z+192},d={x+192,0,z+192};
 ttri(a,b,c,u,0,u+31,0,u,31);ttri(b,d,c,u+31,0,u+31,31,u,31);
}
static void box(int x,int y,int z,int w,int h,int d,unsigned c){
 Pos a={x-w,y,z-d},b={x+w,y,z-d},cc={x-w,y,z+d},dd={x+w,y,z+d},e={x-w,y-h,z-d},f={x+w,y-h,z-d},g={x-w,y-h,z+d},j={x+w,y-h,z+d};
 unsigned dark=((c&0xfefefe)>>1),mid=dark+((c&0xfcfcfc)>>2);
 quad(a,b,e,f,c);quad(b,dd,f,j,mid);quad(dd,cc,j,g,dark);quad(cc,a,g,e,mid);quad(e,f,g,j,c);
}
static void tree(int x,int z){
 box(x,0,z,24,176,24,0x76513a);
 Pos n={x,-340,z},a={x-115,-146,z-95},b={x+102,-160,z-90},c={x-105,-135,z+105},d={x+110,-150,z+110};
 tri(n,a,b,0x318e38);tri(n,b,d,0x21762d);tri(n,d,c,0x1b5b28);tri(n,c,a,0x287732);quad(a,b,c,d,0x1b4924);
}
#include "alice_model.h"
#include "forest_textures.h"
#include "forest_scene.h"
#include "dialog_upload.h"
#include "cat_scene.h"
#include "day_scene.h"
#include "moon_scene.h"
#include "wing_scene.h"
#include "sand_scene.h"
#include "fire_scene.h"
#include "escort_scene.h"
#include "menu_scene.h"
static int solid(int x,int z){return cat_mode?cat_solid(x,z):forest_mode?forest_solid(x,z):abs_i(x-320)<100&&abs_i(z-900)<100;}
static void step(unsigned keys){
 unsigned pressed=keys&~game_last;game_last=keys;
 if(escort_mode){escort_step(keys,pressed);return;}
 if(fire_mode){fire_step(keys,pressed);return;}
 if(sand_mode){sand_step(keys,pressed);return;}
 if(wing_mode){wing_step(keys,pressed);return;}
 if(moon_mode){moon_step(keys,pressed);return;}
 if(day_mode){day_step(keys,pressed);return;}
 if(cat_mode&&cat_nest_tick){
  if(pressed&PAD_START){cat_reset();return;}
  cat_nest_tick=1+(unsigned)VSync(-1)-cat_nest_start;
  if(cat_nest_tick>=CAT_NEST_LENGTH){cat_nest_tick=0;cat_nest_returns++;}
  return; // Freeze player input while camera cutaway plays.
 }
 if(cat_mode){int w=witch_update(pressed);if(w==2){cat_reset();return;}if(w)return;}
 if(forest_mode&&!cat_mode&&(pressed&PAD_L2)){b_controls^=1;b_unarmed=b_controls;lookaround=0;look_pitch=0;kick_timer=0;double_used=0;}
 int cam_mod=forest_mode&&b_controls&&(keys&PAD_R2);
 int dx=!!(keys&PAD_RIGHT)-!!(keys&PAD_LEFT),dz=!!(keys&PAD_UP)-!!(keys&PAD_DOWN);
 if(forest_mode&&b_controls){
  // Reference B tutorial semantics. Rates and exact damping are estimates.
  if(pressed&PAD_L1)yaw=alice_heading;
  if(cam_mod){
   if(keys&PAD_SQUARE)yaw=(yaw-32)&4095;
   if(keys&PAD_CIRCLE)yaw=(yaw+32)&4095;
   if(pressed&PAD_CROSS)closeup^=1;
   if(pressed&PAD_TRIANGLE)lookaround^=1;
   if(lookaround){yaw=(yaw+dx*32)&4095;look_pitch=clamp(look_pitch-dz*8,-180,180);dx=dz=0;}
  }else if(pressed&PAD_SQUARE){kick_timer=12;g_trace.kicks++;}
 }else{
  if(keys&PAD_L1)yaw=(yaw-32)&4095;if(keys&PAD_R1)yaw=(yaw+32)&4095;
 }
 if(kick_timer>0)kick_timer--;
 if(cat_mode){
  if(cat_startle_timer)cat_startle_timer--;if(cat_swipe_timer)cat_swipe_timer--;
  if(pressed&PAD_CIRCLE){cat_startle_timer=20;cat_swipe_timer=0;cat_startles++;}
  if(pressed&PAD_SQUARE){cat_swipe_timer=16;cat_startle_timer=0;cat_swipes++;}
 }
 int oldx=player.x,oldz=player.z;
 int cs=icos(yaw),sn=isin(yaw);
 int nx=player.x+mul(cs,dx*11)+mul(sn,dz*11),nz=player.z-mul(sn,dx*11)+mul(cs,dz*11);
 nx=clamp(nx,cat_mode?-7650:forest_mode?-1170:-1000,cat_mode?1420:forest_mode?1170:1000);nz=clamp(nz,forest_mode?-650:-120,cat_mode?7250:forest_mode?1580:2000);
 if(!solid(nx,nz)||(!forest_mode&&player.y<-100)){player.x=nx;player.z=nz;}else g_trace.collisions++;
 // In feline areas, a stationary grounded root must not advance running
 // poses; retain intended facing and the normal airborne animation.
 int moved=player.x!=oldx||player.z!=oldz;
 alice_motion=!!(dx||dz)&&(!cat_mode||!grounded||moved||(pressed&PAD_CROSS&&!cam_mod));
 if(dx||dz){if(alice_motion)steps++;int target=dz>0?(dx>0?512:dx<0?-512:0):dz<0?(dx>0?1536:dx<0?2560:2048):dx>0?1024:3072;alice_heading=(target+yaw)&4095;}
 if(cat_mode&&grounded&&(witch_floor(player.x,player.z,player.y)<pond_floor(player.x,player.z,player.y)?witch_floor(player.x,player.z,player.y):pond_floor(player.x,player.z,player.y))>player.y){cat_raised_pond_air=player.x<-4300&&player.y<0;grounded=0;vy=0;jump_age=0;}
 if(pressed&PAD_SELECT)closeup^=1;
 if(!cam_mod&&(pressed&PAD_CROSS)){
  if(grounded){if(cat_mode)cat_raised_pond_air=player.x<-4300&&player.y<0;vy=-22;grounded=0;if(cat_mode)cat_flips++;g_trace.jumps++;jump_age=0;double_used=0;peak=0;}
  else if(forest_mode&&b_controls&&!double_used){
   // A faster second press produces a higher apex, as described in B.
   vy=-34+clamp(jump_age*2,0,18);double_used=1;g_trace.doublejumps++;
  }
 }
 if(!grounded){
  int floor=cat_mode&&vy>=0?witch_floor(player.x,player.z,player.y):0;
  int pf=cat_mode&&vy>=0?pond_floor(player.x,player.z,player.y):0;if(pf<floor)floor=pf;
  player.y+=vy;vy+=2;jump_age++;
  if(-player.y>peak)peak=-player.y;
  if(vy>=0&&player.y>=floor){player.y=floor;vy=0;grounded=1;g_trace.landings++;if(cat_mode&&floor<0){if(player.x<-4300)pond_lily_landings++;else mushroom_landings++;}double_used=0;}
 }
 if(!cat_mode&&!cam_mod&&(pressed&PAD_TRIANGLE)){forest_mode^=1;
  if(!forest_mode&&calibration_tile_dirty){
   RECT a={640,0,64,32};DrawSync(0);LoadImage(&a,(const uint32_t*)tex);DrawSync(0);
   tpage=getTPage(2,0,640,0);calibration_tile_dirty=0;
  }
  pressed|=PAD_START;b_controls=0;b_unarmed=0;lookaround=0;look_pitch=0;}
 if(pressed&PAD_START&&cat_mode){cat_reset();}
 else if(pressed&PAD_START){player=(Pos){0,0,forest_mode?-115:240};vy=0;grounded=1;yaw=0;alice_heading=forest_mode?1024:0;closeup=0;lookaround=0;look_pitch=0;kick_timer=0;jump_age=0;double_used=0;peak=0;}
 cat_compare=cat_mode&&!!(keys&PAD_R2);
 forest_compare=forest_mode&&!cat_mode&&!b_controls&&!!(keys&PAD_R2);
 forest_sign=forest_mode&&!cat_mode&&abs_i(player.x-1060)<400&&abs_i(player.z-1380)<380;
 if(cat_mode){cat_collect();pond_step();}
}

static void init(void){
 ResetGraph(0);
 SetDefDispEnv(&db[0].disp,0,0,320,240);SetDefDrawEnv(&db[0].draw,320,0,320,240);
 SetDefDispEnv(&db[1].disp,320,0,320,240);SetDefDrawEnv(&db[1].draw,0,0,320,240);
 for(int i=0;i<2;i++){db[i].draw.isbg=1;db[i].draw.dtd=1;setRGB0(&db[i].draw,37,42,76);ClearOTagR(db[i].ot,OT_LEN);}
 PutDrawEnv(&db[0].draw);PutDispEnv(&db[0].disp);SetDispMask(1);
 InitGeom();gte_SetGeomOffset(160,120);gte_SetGeomScreen(210);
 uint32_t r=0x5e07u;
 for(int y=0;y<32;y++)for(int x=0;x<64;x++){
  r=r*1664525u+1013904223u;int n=(r>>28)&7;
  int red=x<32?4+n/2:13+n,green=x<32?12+n:12+n,blue=x<32?4+n/3:8+n/2;
  tex[y*64+x]=red|(green<<5)|(blue<<10);
 }
 RECT a={640,0,64,32};LoadImage(&a,(uint32_t*)tex);DrawSync(0);tpage=getTPage(2,0,640,0);
 RECT f={704,0,64,64},fb={704,64,64,64};LoadImage(&f,(const uint32_t*)alice_face_tex);DrawSync(0);LoadImage(&fb,(const uint32_t*)alice_blink_tex);DrawSync(0);facepage=getTPage(2,0,704,0);
 RECT g={640,256,256,256},b={768,0,64,64},p={832,0,64,64},hud={896,0,64,32};dialog_upload_indexed_strips(&g,(IndexedTexture)INDEXED_TEXTURE(forest_ground_tex));LoadImage(&b,(const uint32_t*)forest_bark_tex);DrawSync(0);LoadImage(&p,(const uint32_t*)forest_pod_tex);DrawSync(0);LoadImage(&hud,(const uint32_t*)forest_hud_tex);DrawSync(0);
 groundpage=getTPage(2,0,640,256);barkpage=getTPage(2,0,768,0);podpage=getTPage(2,0,832,0);hudpage=getTPage(2,0,896,0);
 forest_mesh_init();cat_init();FntLoad(960,0);cal_font_id=FntOpen(8,8,304,36,0,168);forest_dialog_id=FntOpen(33,162,254,18,0,72);menu_notice_id=FntOpen(38,99,244,30,0,72);
 for(int i=0;i<2;i++)for(int j=0;j<34;j++)pad[i][j]=255;
 InitPAD((char*)pad[0],34,(char*)pad[1],34);StartPAD();ChangeClearPAD(0);
}
int main(void){
 init();menu_atlas_load(1);title_begin();alice_heading=1024;g_trace.magic=0x4d414c31;
 while(1){
  wing_analog=0;if(!pad[0][0]&&(pad[0][1]>>4)==7)wing_analog=(int)pad[0][6]-128;
  unsigned keys=0;if(!pad[0][0]&&((pad[0][1]>>4)==4||(pad[0][1]>>4)==7))keys=(~((unsigned)pad[0][2]|((unsigned)pad[0][3]<<8)))&65535;
  if(menu_state)menu_step(keys);
  else if((keys&(PAD_SELECT|PAD_START))==(PAD_SELECT|PAD_START)){
   if(escort_mode&&player.z>=9000&&!escort_return_state){escort_return_state=1;escort_return_tick=0;alice_motion=0;}
   else if(!(escort_mode&&escort_return_state))menu_open(keys);
   else step(keys);
  }
  else step(keys);
  if(!menu_state&&wing_mode&&wing_finish==2)menu_wing_continue(keys);
  if(!menu_state&&escort_mode&&escort_return_state==2)menu_escort_return(keys);
  camera();g_trace.polys=0;unsigned packet_before=g_trace.overflow;
  next=db[active].packets;ClearOTagR(db[active].ot,OT_LEN);
  if(menu_state){menu_render();}else if(escort_mode){escort_render();}else if(fire_mode){fire_render();}else if(sand_mode){sand_render();}else if(wing_mode){wing_render();}else if(moon_mode){moon_render();}else if(day_mode){int f=day_haze_level();setRGB0(&db[active].draw,8-mul(8,f),66+mul(22,f),182+mul(10,f));day_render();}else if(cat_mode){setRGB0(&db[active].draw,0,0,1);cat_render();}else{
  if(forest_mode){setRGB0(&db[active].draw,10,19,32);forest_render();}else{setRGB0(&db[active].draw,37,42,76);
  for(int z=-384;z<2304;z+=384)for(int x=-1152;x<1152;x+=384){if(x==-384){tile(x,z,0);tile(x+192,z,1);tile(x,z+192,0);tile(x+192,z+192,1);}else if(x==0){tile(x,z,1);tile(x+192,z,0);tile(x,z+192,1);tile(x+192,z+192,0);}else{Pos a={x,0,z},b={x+384,0,z},c={x,0,z+384},d={x+384,0,z+384};ttri(a,b,c,0,0,31,0,0,31);ttri(b,d,c,31,0,31,31,0,31);}}
  for(int z=0;z<2200;z+=540){tree(-490,z+80);tree(520,z+180);}
  box(320,0,900,85,110,85,0x766058);}
  if(forest_mode)forest_shadow();
  alice_draw();if(forest_mode)forest_hud();}
  g_trace.packetbytes=(unsigned)(next-db[active].packets);g_trace.packetpolys=g_trace.polys;g_trace.packetdrops=g_trace.overflow-packet_before;
  DrawSync(0);VSync(0);
  active^=1;PutDrawEnv(&db[active].draw);PutDispEnv(&db[active].disp);SetDispMask(1);DrawOTag(db[1-active].ot+OT_LEN-1);
  if(menu_state==MENU_UNAVAILABLE){restore_debug_font();FntPrint(menu_notice_id,"C AREA NOT YET REBUILT\nTRIANGLE: A FOREST STUDY");FntFlush(menu_notice_id);}
  else if(!menu_state&&(day_mode||moon_mode||wing_mode||sand_mode||fire_mode||escort_mode)){}
  else if(!menu_state&&forest_mode){if(forest_sign){restore_debug_font();FntPrint(forest_dialog_id,"FIRE HAZARD! DANGER OF DEATH");FntFlush(forest_dialog_id);}}
  else if(!menu_state){restore_debug_font();FntPrint(cal_font_id,"MALICE PS1 - ALICE MODEL STUDY\nINTERPRETIVE MESH / TEST SCENE\nD-PAD MOVE  X JUMP  SELECT ZOOM\n");FntFlush(cal_font_id);}
  g_trace.x=player.x;g_trace.y=player.y;g_trace.z=player.z;g_trace.vy=vy;g_trace.yaw=yaw;g_trace.pad=keys;g_trace.scene=escort_mode?8:fire_mode?7:sand_mode?6:wing_mode?5:moon_mode?4:day_mode?3:cat_mode?2:forest_mode;g_trace.warning=forest_sign;g_trace.clipped=clip_count;g_trace.bmode=b_controls;g_trace.look=lookaround;g_trace.zoom=closeup;g_trace.heading=alice_heading;g_trace.first_age=jump_age;g_trace.peak=peak;g_trace.menustate=menu_state;g_trace.menurow=menu_row;g_trace.menusub=subs[menu_sub];g_trace.menulevel=menu_level;g_trace.menuarea=areas[menu_area];g_trace.menuchoice=menu_choice;g_trace.catmask=cat_gems;g_trace.catpickups=cat_pickups;g_trace.catflips=cat_flips;g_trace.nesttick=cat_nest_tick;g_trace.nestseen=cat_nest_seen;g_trace.nestreturns=cat_nest_returns;g_trace.witchpage=witch_page;g_trace.witchseen=witch_seen;g_trace.witchdone=witch_done;g_trace.witchdemo=witch_demo_tick;g_trace.mushrooms=witch_mushrooms;g_trace.mushroomlandings=mushroom_landings;g_trace.catstartles=cat_startles;g_trace.catswipes=cat_swipes;g_trace.witchrepeat=witch_repeat;g_trace.pondseen=pond_seen;g_trace.pondwet=pond_wet;g_trace.watercontacts=pond_water_contacts;g_trace.lilylandings=pond_lily_landings;g_trace.daypage=day_page;g_trace.daygems=day_gems;g_trace.dayhits=day_hit;g_trace.dayslashes=day_slashes;g_trace.dayquakes=day_quakes;g_trace.daymushlands=day_mushlands;g_trace.dayfalls=day_falls;g_trace.dayenemy=day_enemy;g_trace.titlephase=title_phase;g_trace.titleelapsed=title_elapsed;g_trace.titlelabel=title_label;g_trace.titleroute=title_route;g_trace.dayinvited=day_invited;g_trace.dayriding=day_riding;g_trace.dayridetick=day_ride_tick;g_trace.dayrides=day_rides;g_trace.dayislandlands=day_island_lands;g_trace.dayboosts=day_boosts;g_trace.daykeys=day_keys;g_trace.daykeypickups=day_keypickups;g_trace.dayisland=day_island_at(player.x,player.z)+1;g_trace.dayneststate=day_nest_state;g_trace.daynesttick=day_nest_tick;g_trace.daynestlands=day_nest_lands;g_trace.daynestclears=day_nest_clears;g_trace.dayhillseen=day_hill_seen;g_trace.daykeymask=day_keymask;g_trace.daybonelands=day_bone_lands;g_trace.dayskullseen=day_skull_seen;g_trace.dayintrotick=day_intro_tick;g_trace.dayintroseen=day_intro_seen;g_trace.dayclifflands=day_cliff_lands;g_trace.daycliffmask=day_cliff_mask;g_trace.daycliffseen=day_cliff_seen;g_trace.daybirdlands=day_bird_lands;g_trace.daybirdseen=day_bird_seen;g_trace.daybirdlower=(day_bird_lower[0]>=60)|((day_bird_lower[1]>=60)<<1)|((day_bird_lower[2]>=60)<<2);g_trace.dayexitseen=day_exit_seen;g_trace.dayexitentered=day_exit_entered;g_trace.dayexitland=day_exit_land;g_trace.dayhp=day_hp;g_trace.daydamage=day_damage;g_trace.dayinvuln=day_invuln;g_trace.dayfoehp=day_foe_hp;g_trace.dayfoehits=day_foe_hits;g_trace.dayfoestate=day_foe_state;g_trace.dayfoephase=day_foe_phase;g_trace.moonphase=moon_phase;g_trace.moontick=moon_tick;g_trace.moonzone=moon_zone;g_trace.moonreached=moon_reached;g_trace.moonwalls=moon_walls;g_trace.moonlands=moon_lands;g_trace.moonorbstate=moon_orb_state;g_trace.moonorbhits=moon_orb_hits;g_trace.moonflash=moon_flash;g_trace.moongold=moon_gold_seen;g_trace.moongoldflash=moon_gold_flash;g_trace.moonside=moon_side_seen;g_trace.moonplatformmask=moon_platform_mask;g_trace.moonplatformlands=moon_platform_lands;g_trace.moonvoidreturns=moon_void_returns;g_trace.moonlater=moon_later_seen;g_trace.moonfinal=moon_final_seen;g_trace.moongemmask=moon_gem_mask;g_trace.moongemflash=moon_gem_flash;g_trace.moonpurple=moon_purple_seen;g_trace.moonpurplejumps=moon_purple_jumps;g_trace.moonsweep=moon_sweep_tick;g_trace.moonend=moon_end_state;g_trace.moonendtick=moon_end_tick;g_trace.wingpage=wing_tutorial;g_trace.wingpages=wing_pages_seen;g_trace.wingrun=wing_run;g_trace.winghits=wing_hits;g_trace.wingdown=wing_down;g_trace.wingcrouch=wing_crouch;g_trace.wingjumps=wing_jump_count;g_trace.wingrecoveries=wing_recoveries;g_trace.wingfinish=wing_finish;g_trace.wingmask=wing_contact_mask;g_trace.winglate=wing_late_seen;g_trace.winggems=wing_gems;g_trace.winggemflash=wing_gem_flash;g_trace.wingheart=wing_heart_seen;g_trace.wingtunnel=wing_tunnel_seen;g_trace.wingtunnelexit=wing_tunnel_exit;g_trace.wingendtick=wing_end_tick;g_trace.sandmask=sand_mask;g_trace.sandflash=sand_flash;g_trace.sandramp=sand_ramp;g_trace.sandrocks=sand_rocks;g_trace.sandplant=sand_plant;g_trace.sandwalls=sand_walls;g_trace.sandlands=sand_lands;g_trace.sandlate=sand_late_seen;g_trace.sandlamp=sand_lamp_seen;g_trace.sandpale=sand_pale_seen;g_trace.sandshelf=sand_shelf_seen;g_trace.sandlatelands=sand_late_lands;g_trace.sandfeet=sand_foot_count;g_trace.firemask=fire_mask;g_trace.fireflash=fire_flash;g_trace.firering=fire_ring_seen;g_trace.fireroom=fire_room_seen;g_trace.fireshelf=fire_shelf_seen;g_trace.firelands=fire_lands;g_trace.firewalls=fire_walls;g_trace.firedamage=fire_damage_seen;g_trace.firelate=fire_late_seen;g_trace.firelatedamage=fire_late_damage;g_trace.firepuff=fire_puff;g_trace.firezeromoves=fire_zero_moves;g_trace.firezerojumps=fire_zero_jumps;g_trace.fireleaf=fire_leaf_seen;g_trace.firelateshelf=fire_late_shelf;g_trace.firelatering=fire_late_ring;g_trace.firerecover=fire_recover;g_trace.firereturnring=fire_return_ring;g_trace.fireportal=fire_portal;g_trace.fireportaltick=fire_portal_tick;g_trace.firereturns=fire_returns;g_trace.firereturnhit=fire_return_hit;g_trace.firebranch=fire_final_branch;g_trace.escortroot=escort_root_seen;g_trace.escortpillar=escort_pillar_seen;g_trace.escorttiers=escort_tiers;g_trace.escortlands=escort_lands;g_trace.escortwalls=escort_walls;g_trace.escortdialog=escort_dialog;g_trace.escortseen=escort_seen;g_trace.escortactive=escort_active;g_trace.escortmoves=escort_moves;g_trace.escortnpcx=escort_npc_x;g_trace.escortnpcz=escort_npc_z;g_trace.escortlate=escort_late;g_trace.escortvoids=escort_voids;g_trace.escortgold=escort_gold_mask;g_trace.escortgoldflash=escort_gold_flash;g_trace.escortfoestage=escort_foe_stage;g_trace.escortfoecontacts=escort_foe_contacts;g_trace.escortfoehits=escort_foe_hits;g_trace.escortfoeflash=escort_foe_flash;g_trace.escortfoex=escort_foe_x;g_trace.escortfoez=escort_foe_z;g_trace.escortflowers=escort_flowers;g_trace.escortstone=escort_stone;g_trace.escortinner=escort_inner;g_trace.escortgreen=escort_green;g_trace.escortstem=escort_stem;g_trace.escortlower=escort_lower;g_trace.escortupper=escort_upper;g_trace.escortnewlands=escort_newlands;g_trace.escortleafseen=escort_leaf_seen;g_trace.escortlastlower=escort_lastlower;g_trace.escortlastupper=escort_lastupper;g_trace.escortlaststem=escort_laststem;g_trace.escortreturn=escort_return_state;g_trace.escortreturntick=escort_return_tick;g_trace.camx=camera_eye.x;g_trace.camy=camera_eye.y;g_trace.camz=camera_eye.z;g_trace.camangle=day_camera_live?day_camera_angle:witch_camera_live?witch_camera_angle:yaw;g_trace.camblocked=day_camera_blocked||witch_camera_blocked||moon_camera_blocked||escort_camera_blocked;g_trace.modelhair=mul(13,isin(g_trace.frames*154));g_trace.modelblink=g_trace.frames%115>=109;g_trace.dayclip=day_mode?day_clip_count:0;g_trace.daylandclip=day_mode?day_clip_ground:0;g_trace.dayclipemit=day_mode?day_clip_emit:0;g_trace.dayscreenclip=day_mode?day_screen_clip:0;g_trace.dayhorizon=day_mode?day_horizon_offset:0;g_trace.dayhorizonpackets=day_mode?day_horizon_packets:0;for(int i=0;i<4;i++)g_trace.waterfadehash[i]=day_mode?day_water_fade_hash[i]:0;g_trace.waterfadestrips=day_mode?day_water_fade_strips:0;g_trace.islandsidehash=day_mode?day_island_sidehash:0;g_trace.islandsupport=day_mode?day_island_support_mask:0;g_trace.hazelevel=day_mode?day_haze:0;g_trace.hazecutoff=day_mode?day_haze_cutoff:0;g_trace.hazecolumns=day_mode?day_haze_columns:0;g_trace.hazetiles=day_mode?day_haze_tiles:0;g_trace.columnhash=day_mode?day_column_hash:0;g_trace.flyhash=day_mode?day_fly_hash:0;g_trace.flypolys=day_mode?day_fly_polys:0;g_trace.flywings=day_mode?day_fly_wings:0;g_trace.flyphase=day_mode?day_fly_phase:0;g_trace.flytip=day_mode?day_fly_tip_y:0;g_trace.flyspan=day_mode?day_fly_span:0;g_trace.flygrip=day_mode?day_fly_grip_error:0;g_trace.fernmask=day_mode?day_fern_mask:0;g_trace.fernpolys=day_mode?day_fern_polys:0;g_trace.farislets=day_mode?day_far_islets:0;g_trace.frames++;
 }
}
