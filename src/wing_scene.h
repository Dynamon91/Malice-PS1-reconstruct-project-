/* C 6/1/1, 174–218s: tutorial and first local tethered forest run.
 * The silhouette, tether, orb and captions are observed; identity, placement,
 * physical model and continuation are estimated. No earlier A/B map reused. */
#include "wing_textures.h"
#include "wing_dialog_font.h"
#include "wing_late_textures.h"
#include "wing_gold_floor.h"
#include "wing_stump_texture.h"
#include "wing_warm_bark.h"
#include "wing_head_texture.h"
#include "wing_trail_texture.h"
#include "wing_smoke_texture.h"
static uint16_t wing_page,wing_late_page,wing_dust_page,wing_gold_floor_page;
static unsigned wing_late_seen,wing_gems,wing_gem_flash,wing_gem_last,wing_heart_seen,wing_tunnel_seen,wing_tunnel_exit,wing_end_tick;
enum {WING_END_Z=7900,WING_GEMS=6,WING_HAZARDS=7};
static const short wing_gx[]={0,0,180,-180,0,0},wing_gz[]={3510,4210,4820,5650,6610,7570};
static unsigned wing_page_start,wing_pages_seen,wing_run,wing_hits,wing_recoveries,wing_contact_mask,wing_jump_count,wing_finish,wing_tap,wing_flap;
static int wing_lead_x;
typedef struct {short x,z,r,h;} WingTree;
static const WingTree wing_trees[]={
 {-540,-120,140,1100},{510,120,115,1250},{-420,430,105,1170},{500,540,125,1330},
 {-470,880,150,1190},{455,1020,115,1200},{180,1500,105,1270},{-500,1380,130,1320},
 {540,1690,150,1200},{-465,1950,130,1160},{-180,2350,100,1220},{540,2180,125,1350},
 {-550,2700,145,1160},{475,2860,120,1300},{-420,3250,110,1150},{525,3480,140,1250},{-500,3600,150,1170},{500,3900,110,1200},{-440,4300,150,1230},
 {500,4690,145,1270},{-420,4850,110,1260},{480,5340,100,1240},{-525,5500,155,1300},
 {550,5880,110,1250},{-450,6200,160,1190},{495,6470,130,1280},{-430,6750,120,1280},
 {530,7490,145,1250},{-500,7700,155,1200},{505,8050,100,1250}
};
/* Shared rendered trunk rings. The side-lane support follows the actual
 * low stem and buttress silhouette rather than the old hazard markers.
 * The clearance is a local reconstructed rider-footprint envelope, not
 * an assertion about the unreleased prototype's original collision code. */
static inline Pos wing_tree_ring_point(WingTree t,int j,int i){
 static const short rim[]={107,94,112,97,102,92,109,96};
 int seed=(abs_i(t.x)+t.z/13)&7,a=i*512;
 int rr=(t.r+(j==0?25:0)-j*12)*rim[(i+seed+j)&7]/100;
 int yy=j==0?0:j==1?-t.h/7:j==2?-t.h*2/5:-t.h;
 return (Pos){t.x+mul(rr,icos(a))+j*(4+(seed&3)),yy,t.z+mul(rr,isin(a))+j*((seed&3)-1)*6};
}
static inline Pos wing_tree_root_tip(WingTree t,int k){
 int a=k*512+256;
 return (Pos){t.x+mul(t.r+60,icos(a)),0,t.z+mul(t.r+60,isin(a))};
}
enum {WING_SIDE_X_MARGIN=32,WING_SIDE_Z_MARGIN=28,WING_SIDE_LOOKAHEAD=128};
static inline int wing_max(int a,int b){return a>b?a:b;}
/* Anticipate the upcoming low trunk profile with a gently tapered
 * forward envelope. Without this, a short diagonal buttress could push
 * the rider sideways by several ordinary steering steps at once. */
static inline int wing_side_sample(Pos a,Pos b,int u,int d,int hi,int sign){
 int x=a.x*sign+(b.x-a.x)*sign*u/d;
 int future=wing_max(0,a.z+u-hi);
 return x+1-future*5/4;
}
static inline int wing_side_extent(Pos a,Pos b,int lo,int hi,int sign,int high){
 if(a.z>b.z){Pos q=a;a=b;b=q;}
 if(b.z<lo||a.z>hi+WING_SIDE_LOOKAHEAD)return high;
 int x0=a.x*sign,x1=b.x*sign,d=b.z-a.z;
 if(!d)return wing_max(high,wing_max(x0,x1)-wing_max(0,a.z-hi)*5/4);
 int u=clamp(lo-a.z,0,d),v=clamp(hi+WING_SIDE_LOOKAHEAD-a.z,0,d),w=clamp(hi-a.z,u,v);
 high=wing_max(high,wing_side_sample(a,b,u,d,hi,sign));
 high=wing_max(high,wing_side_sample(a,b,v,d,hi,sign));
 return wing_max(high,wing_side_sample(a,b,w,d,hi,sign));
}
static __attribute__((noinline)) int wing_side_clear(int x,int z){
 // Central route and its documented interior knockdown objects are untouched.
 if(abs_i(x)<170)return x;
 int sign=x<0?1:-1,limit=x*sign;
 for(unsigned i=0;i<sizeof wing_trees/sizeof wing_trees[0];i++){
  WingTree t=wing_trees[i];
  if(t.x*sign>=-370||z-t.z>t.r+60+WING_SIDE_Z_MARGIN||t.z-z>t.r+60+WING_SIDE_Z_MARGIN+WING_SIDE_LOOKAHEAD)continue;
  if(t.x*sign+t.r+60+WING_SIDE_X_MARGIN<limit)continue;
  Pos p[8],q[8];int seed=(abs_i(t.x)+t.z/13)&7;
  int lo=z-WING_SIDE_Z_MARGIN,hi=z+WING_SIDE_Z_MARGIN,high=-32768;
  for(int j=0;j<8;j++){p[j]=wing_tree_ring_point(t,0,j);q[j]=wing_tree_ring_point(t,1,j);}
  for(int j=0;j<8;j++){
   int n=(j+1)&7;
   high=wing_side_extent(p[j],p[n],lo,hi,sign,high);
   high=wing_side_extent(q[j],q[n],lo,hi,sign,high);
   high=wing_side_extent(p[j],q[j],lo,hi,sign,high);
  }
  for(int j=0;j<5;j++){
   int k=(j*8/5+seed)&7,n=(k+1)&7;
   Pos tip=wing_tree_root_tip(t,k);
   Pos ridge={(q[k].x+q[n].x)/2,-t.h/9,(q[k].z+q[n].z)/2};
   high=wing_side_extent(p[k],tip,lo,hi,sign,high);
   high=wing_side_extent(tip,p[n],lo,hi,sign,high);
   high=wing_side_extent(tip,ridge,lo,hi,sign,high);
   high=wing_side_extent(p[k],ridge,lo,hi,sign,high);
   high=wing_side_extent(p[n],ridge,lo,hi,sign,high);
  }
  if(high!=-32768)limit=wing_max(limit,high+WING_SIDE_X_MARGIN);
 }
 return clamp(limit*sign,-370,370);
}
static const short wing_ox[]={0,180,-180,-180,0,180,-170},wing_oz[]={800,1500,2350,3800,4400,5200,6000},wing_or[]={85,133,126,126,95,126,95};
static void wing_dialog_load(void){
 static const PackedTexture pages[]={PACKED_TEXTURE(wing_handwritten_1_tex),PACKED_TEXTURE(wing_handwritten_2_tex),PACKED_TEXTURE(wing_handwritten_3_tex),PACKED_TEXTURE(wing_handwritten_4_tex),PACKED_TEXTURE(wing_handwritten_5_tex),PACKED_TEXTURE(wing_handwritten_6_tex)};
 RECT r={640,168,256,48};dialog_upload(&r,pages[wing_tutorial-1]);wing_page_start=(unsigned)VSync(-1);wing_pages_seen|=1u<<(wing_tutorial-1);
}
static void wing_reset(void){
 player=(Pos){0,0,0};grounded=1;vy=0;yaw=0;alice_heading=0;alice_motion=0;steps=0;closeup=0;peak=jump_age=0;
 day_hp=5;day_damage=day_invuln=day_hurt_timer=0;day_slash_timer=day_quake_timer=day_riding=0;
 wing_tutorial=1;wing_pages_seen=wing_run=wing_hits=wing_recoveries=wing_contact_mask=wing_jump_count=wing_finish=wing_tap=wing_flap=0;
 wing_down=wing_crouch=wing_lead_x=0;wing_late_seen=wing_gems=wing_gem_flash=wing_gem_last=wing_heart_seen=wing_tunnel_seen=wing_tunnel_exit=wing_end_tick=0;wing_dialog_load();
}
static void wing_load(void){
 RECT r={640,256,128,64},l={640,320,128,64};dialog_upload_indexed(&r,(IndexedTexture)INDEXED_TEXTURE(wing_atlas_upper));dialog_upload_indexed(&l,(IndexedTexture)INDEXED_TEXTURE(wing_atlas_lower));wing_page=getTPage(2,0,640,256);RECT q={768,256,128,64};dialog_upload(&q,(PackedTexture)PACKED_TEXTURE(wing_late_tex_rle));wing_late_page=getTPage(2,0,768,256);RECT dust={896,256,64,64};dialog_upload(&dust,(PackedTexture)PACKED_TEXTURE(wing_dust_tex_rle));wing_dust_page=getTPage(2,0,896,256);
 RECT gold={960,256,64,64};dialog_upload(&gold,(PackedTexture)PACKED_TEXTURE(wing_gold_floor_tex));wing_gold_floor_page=getTPage(2,0,960,256);
 RECT stump={768,320,64,64};dialog_upload(&stump,(PackedTexture)PACKED_TEXTURE(wing_stump_tex));
 RECT warm={832,320,64,64};dialog_upload_indexed(&warm,(IndexedTexture)INDEXED_TEXTURE(wing_warm_bark_tex));
 // Reserved local slot between dust and blink; keep the observed
 // saturated red airborne study unchanged while refining the ground material.
 RECT air={896,320,64,64};dialog_upload_indexed(&air,(IndexedTexture)INDEXED_TEXTURE(wing_fold_air_tex));
 RECT hair={960,384,64,64};dialog_upload_indexed(&hair,(IndexedTexture)INDEXED_TEXTURE(wing_head_hair));
 RECT trail={640,384,128,64},trail_entry={768,384,128,64};
 dialog_upload_indexed(&trail,(IndexedTexture)INDEXED_TEXTURE(wing_trail));
 dialog_upload_indexed(&trail_entry,(IndexedTexture)INDEXED_TEXTURE(wing_trail_entry));
 RECT smoke={896,384,64,64};dialog_upload_indexed(&smoke,(IndexedTexture)INDEXED_TEXTURE(wing_smoke));
 day_alice_load();day_combat_load();wing_reset();
}
static void wing_step(unsigned keys,unsigned pressed){
 if(pressed&PAD_START){wing_reset();return;}
 wing_flap++;
 if(wing_tutorial){
  if((pressed&PAD_CROSS)&&(unsigned)VSync(-1)-wing_page_start>=60){
   if(wing_tutorial==6){wing_tutorial=0;wing_run=1;return;}
   wing_tutorial++;wing_dialog_load();
  }return;
 }
 if(wing_finish){if(wing_finish==1&&++wing_end_tick>=52)wing_finish=2;return;}
 if(!day_hp){wing_finish=1;wing_end_tick=0;return;}
 if(wing_gem_flash)wing_gem_flash--;
 if(day_invuln)day_invuln--;if(day_hurt_timer)day_hurt_timer--;
 if(wing_tap)wing_tap--;
 int dx=!!(keys&PAD_RIGHT)-!!(keys&PAD_LEFT);
 int steer=dx*(wing_down?6:13);
 if(!dx&&abs_i(wing_analog)>28){dx=wing_analog>0?1:-1;steer=wing_analog*(wing_down?6:13)/127;} // digital fallback plus DualShock left X
 int speed=wing_down?8:14;
 player.x=clamp(player.x+steer,-370,370);
 int prevz=player.z;player.z+=speed;if(prevz<3300&&player.z>=3300)player.z=3300;player.x=wing_side_clear(player.x,player.z);wing_run++;steps++;alice_motion=1;
 alice_heading=dx*100;wing_lead_x+=clamp(player.x-wing_lead_x,-8,8);
 if(wing_down){
  if(pressed&PAD_CROSS){if(wing_tap){wing_down=0;wing_tap=0;wing_recoveries++;}else wing_tap=24;}
 }else{
  if((pressed&PAD_CROSS)&&grounded&&!wing_crouch)wing_crouch=8;
  if(wing_crouch&&!--wing_crouch){grounded=0;vy=-27;wing_jump_count++;g_trace.jumps++;}
 }
 if(!grounded){player.y+=vy;vy+=2;jump_age++;if(-player.y>peak)peak=-player.y;if(player.y>=0&&vy>0){player.y=0;vy=0;grounded=1;g_trace.landings++;}}
 for(int i=0;i<WING_HAZARDS;i++)if(!(wing_contact_mask&(1u<<i))&&abs_i(player.z-wing_oz[i])<58&&abs_i(player.x-wing_ox[i])<wing_or[i]&&player.y>-105){
  wing_contact_mask|=1u<<i;g_trace.collisions++;
  if(!day_invuln&&day_hp){day_hp--;day_damage++;wing_hits++;wing_down=1;wing_crouch=0;wing_tap=0;day_invuln=48;day_hurt_timer=28;player.y=0;vy=0;grounded=1;}
 }
 if(player.z>=3300)wing_late_seen=1;
 for(int i=0;i<WING_GEMS;i++)if(!(wing_gems&(1u<<i))&&abs_i(player.z-wing_gz[i])<60&&abs_i(player.x-wing_gx[i])<60&&player.y>-110){wing_gems|=1u<<i;wing_gem_last=i;wing_gem_flash=20;}
 if(abs_i(player.z-6510)<90&&abs_i(player.x)<160)wing_heart_seen=1; // visible red heart, no inferred effect
 if(player.z>=6800&&player.z<7410)wing_tunnel_seen=1;
 if(player.z>=7410&&wing_tunnel_seen)wing_tunnel_exit=1;
 if(player.z>=WING_END_Z){player.z=WING_END_Z;wing_finish=1;wing_end_tick=0;alice_motion=0;}
}
/* C174--218/230: deep green shade, localized illumination near the
 * moving white/gold orb and a cooler cyan strip during the run.
 * Independent approximate native light field; no gameplay or source map. */
static unsigned wing_local_light(int x,int y,int z,int bark){
 int ox=wing_lead_x-(wing_tutorial?180:125),oz=player.z+(wing_tutorial?340:480);
 int zone=clamp(680-abs_i(player.z-1500),0,680);
 int dist=abs_i(x-ox)+((bark||zone)?abs_i(z-oz)/2:abs_i(z-oz))+abs_i(y+117)/3;
 int lamp=clamp(620-dist,0,620)*100/620;
 int cyan=clamp(780-abs_i(z-(player.z-160))-abs_i(x-player.x)/2,0,780)*zone*145/(780*680);
 if(bark)cyan/=3;
 int green=clamp(380-abs_i(x),0,380)*12/380;
 int r=(bark?33:10)+lamp/2+cyan/8;
 int g=(bark?49:11)+lamp+cyan+green;
 int b=(bark?19:7)+lamp/4+cyan*5/4;
 // C239--241: localized rich green floor around the moving orb;
 // approximate late exterior light only, with a fade before the tunnel.
 if(!bark&&player.z>3300&&player.z<6600){
  int phase=clamp(player.z-3300,0,500)*clamp(6600-player.z,0,500)/500;
  int pool=clamp(900-abs_i(x-ox)/2-abs_i(z-(player.z+100)),0,900);
  int late=phase*pool/4500;
  g+=late*2; r+=late/12; b=clamp(b-late/2,2,190);
 }

 return (clamp(r,2,190)<<16)|(clamp(g,2,210)<<8)|clamp(b,2,190);
}
/* Retain legacy depth order, UV and projection; interpolate only the
 * local RGB light on actual native textured polygons. */
static void wing_lit_tri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2,unsigned ca,unsigned cb,unsigned cc){
 if(ca==cb&&cb==cc){int ot=texture_tint;texture_tint=ca;ttri(a,b,c,u0,v0,u1,v1,u2,v2);texture_tint=ot;return;}
 if(forest_mode==1&&(depth(a)<104||depth(b)<104||depth(c)<104)){
  int ot=texture_tint;texture_tint=ca;ttri(a,b,c,u0,v0,u1,v1,u2,v2);texture_tint=ot;return;
 }
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if(cull_back&&((xy[2]-xy[0])*(xy[5]-xy[1])-(xy[3]-xy[1])*(xy[4]-xy[0]))<=0)return;
 if(next+sizeof(POLY_GT3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_GT3*p=(POLY_GT3*)next;setPolyGT3(p);
 setRGB0(p,ca>>16,(ca>>8)&255,ca&255);setRGB1(p,cb>>16,(cb>>8)&255,cb&255);setRGB2(p,cc>>16,(cc>>8)&255,cc&255);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);setUV3(p,u0,v0,u1,v1,u2,v2);p->tpage=tpage;p->clut=0;
 addPrim(db[active].ot+clamp(z+(ground_pass==2?450:ground_pass?500:0),1,OT_LEN-1),p);next+=sizeof(*p);g_trace.polys++;
}
static void wing_lit_quad(Pos a,Pos b,Pos c,Pos d,int u0,int v0,int u1,int v1,unsigned ca,unsigned cb,unsigned cc,unsigned cd){
 wing_lit_tri(a,b,c,u0,v0,u1,v0,u0,v1,ca,cb,cc);
 wing_lit_tri(b,d,c,u1,v0,u1,v1,u0,v1,cb,cd,cc);
}
/* C207.5--208.5 and C212 show a warm, rutted woodland strip
 * through the green banks. Its exact original map/coordinates are
 * unknown. A local material study uses the existing floor quads,
 * retaining the solid planar floor and the cyan lighting elsewhere. */
static unsigned wing_trail_light(unsigned c,int weight,int z){
 int r=(c>>16)&255,g=(c>>8)&255,b=c&255;
 int mature=clamp(z-1050,0,850);
 int nr=clamp((r+g*2/5+12)*(184+mature*72/850)/256,0,170),ng=clamp(g*(170+mature*86/850)/256+mature*24/850,0,180),nb=b/3;
 return ((r+(nr-r)*weight/256)<<16)|((g+(ng-g)*weight/256)<<8)|(b+(nb-b)*weight/256);
}
static __attribute__((noinline)) void wing_floor_draw_path(void){
 uint16_t old=tpage;tpage=wing_page;ground_pass=1;
 int start=clamp(player.z-600,-480,WING_END_Z)/160*160;
 unsigned last[7],nextrow[7];
 for(int i=0;i<7;i++)last[i]=wing_local_light(-720+i*240,0,start,0);
 for(int z=start;z<player.z+1650&&z<8300;z+=160){
  for(int i=0;i<7;i++)nextrow[i]=wing_local_light(-720+i*240,0,z+160,0);
  for(int i=0;i<6;i++){int x=-720+i*240;
   if(!coarse_visible(x+120,z+80,160)||z>=6720&&z<7520)continue;
   if(z>=640&&z<2400&&(i==2||i==3)){
    int entry=z==640,exit=z==2240,v0=exit?191:128,v1=exit?128:191;
    int a=entry?0:256,b=exit?0:256;
    unsigned ca=last[i],cb=last[i+1],cc=nextrow[i],cd=nextrow[i+1];
    if(i==2){cb=wing_trail_light(cb,a,z);cd=wing_trail_light(cd,b,z+160);}
    else{ca=wing_trail_light(ca,a,z);cc=wing_trail_light(cc,b,z+160);}
    tpage=entry||exit?wing_late_page:wing_page;
    int u=(i-2)*64;
    wing_lit_quad((Pos){x,0,z},(Pos){x+240,0,z},(Pos){x,0,z+160},(Pos){x+240,0,z+160},u,v0,u+63,v1,ca,cb,cc,cd);
    tpage=wing_page;
   }else
    wing_lit_quad((Pos){x,0,z},(Pos){x+240,0,z},(Pos){x,0,z+160},(Pos){x+240,0,z+160},0,0,63,63,last[i],last[i+1],nextrow[i],nextrow[i+1]);
  }
  for(int i=0;i<7;i++)last[i]=nextrow[i];
 }
 texture_tint=0;ground_pass=0;tpage=old;
}
static void wing_floor_draw(void){
 if(!wing_tutorial&&player.z<3000){wing_floor_draw_path();return;}
 uint16_t old=tpage;tpage=wing_page;ground_pass=1;
 int start=clamp(player.z-600,-480,WING_END_Z)/160*160;
 unsigned last[7],nextrow[7];
 for(int i=0;i<7;i++)last[i]=wing_local_light(-720+i*240,0,start,0);
 for(int z=start;z<player.z+1650&&z<8300;z+=160){
  for(int i=0;i<7;i++)nextrow[i]=wing_local_light(-720+i*240,0,z+160,0);
  for(int i=0;i<6;i++){int x=-720+i*240;
   if(!coarse_visible(x+120,z+80,160)||z>=6720&&z<7520)continue;
   wing_lit_quad((Pos){x,0,z},(Pos){x+240,0,z},(Pos){x,0,z+160},(Pos){x+240,0,z+160},0,0,63,63,last[i],last[i+1],nextrow[i],nextrow[i+1]);
  }
  for(int i=0;i<7;i++)last[i]=nextrow[i];
 }
 texture_tint=0;ground_pass=0;tpage=old;
}
static void wing_tree_draw(WingTree t){
 if(abs_i(t.z-player.z)>1700||!coarse_visible(t.x,t.z,t.r+160))return;
 // Keep the rider visible at local tree contact and from the chase camera.
 if(!wing_tutorial&&t.z>player.z-500&&t.z<player.z+150&&abs_i(t.x-player.x)<t.r+75)return;
 // Irregular flared stem/shoulder profile, preserving the existing
 // tree center, gameplay hazard radius and supported local path.
 Pos r[4][8];int seed=(abs_i(t.x)+t.z/13)&7;
 for(int j=0;j<4;j++)for(int i=0;i<8;i++)r[j][i]=wing_tree_ring_point(t,j,i);
 int warm=t.x>0&&t.z==4690;
 uint16_t old=tpage;tpage=warm?wing_late_page:wing_page;unsigned light[4][8];
 int v0=warm?64:0,v1=warm?127:63;
 if(warm){
  int phase=clamp(850-abs_i(t.z-player.z-260)/2-abs_i(t.x-player.x)/3,0,850);
  unsigned col=((58+phase*180/850)<<16)|((48+phase*147/850)<<8)|(15+phase*35/850);
  static const short shades[]={148,170,194,225,249,240,217,178};
  for(int j=0;j<4;j++)for(int i=0;i<8;i++)light[j][i]=tint(col,shades[i]-(j==3?10:0));
 }else for(int j=0;j<4;j++)for(int i=0;i<8;i++)light[j][i]=wing_local_light(r[j][i].x,r[j][i].y,r[j][i].z,1);
 for(int j=0;j<3;j++)for(int i=0;i<8;i++){
  int n=(i+1)&7;wing_lit_quad(r[j+1][i],r[j+1][n],r[j][i],r[j][n],64,v0,127,v1,light[j+1][i],light[j+1][n],light[j][i],light[j][n]);
 }
 // Five raised angular buttresses replace the thin flat triangular
 // root panels, with a textured dark side and taper into the floor.
 for(int i=0;i<5;i++){
  int k=(i*8/5+seed)&7,n=(k+1)&7,a=k*512+256;
  Pos tip=wing_tree_root_tip(t,k);
  Pos ridge={(r[1][k].x+r[1][n].x)/2,-t.h/9,(r[1][k].z+r[1][n].z)/2};
  unsigned tl=wing_local_light(tip.x,tip.y,tip.z,1);
  unsigned rl=wing_local_light(ridge.x,ridge.y,ridge.z,1);
  wing_lit_tri(r[0][k],tip,ridge,64,v1,96,v1,64,v0+10,light[0][k],warm?light[0][k]:tl,warm?light[1][k]:rl);
  wing_lit_tri(tip,r[0][n],ridge,96,v1,127,v1,127,v0+10,warm?light[0][n]:tl,light[0][n],warm?light[1][n]:rl);
 }
 // C240: irregular side branch with upturned tip, independent
 // approximation on the existing warm trunk. Keep its silhouette
 // outside the traversed lane and never change collision geometry.
 if(warm&&coarse_visible(t.x-160,t.z,240)){
  Pos a={t.x-20,-235,t.z-69},b={t.x-190,-258,t.z-51},c={t.x-308,-348,t.z-26};
  Pos d={t.x-17,-115,t.z-63},e={t.x-190,-180,t.z-47},f={t.x-288,-295,t.z-23};
  texture_tint=light[2][4];f_texquad(a,b,d,e,64,64,105,127);
  texture_tint=light[2][5];f_texquad(b,c,e,f,105,64,127,127);
  texture_tint=light[1][2];ttri(a,d,(Pos){t.x-20,-174,t.z+48},64,64,64,127,96,96);
  texture_tint=light[2][3];ttri(b,c,(Pos){t.x-285,-305,t.z+24},105,64,127,64,122,127);
 }
 texture_tint=0;tpage=old;
 for(int i=0;i<8;i++){int a=i*512;Pos top={t.x+mul(t.r*2,icos(a)),-t.h+80,t.z+mul(t.r*2,isin(a))};tri((Pos){t.x,-t.h-100,t.z},top,(Pos){t.x+mul(t.r*3,icos(a+390)),-t.h+150,t.z+mul(t.r*3,isin(a+390))},0x21461b);}
}
/* C174--205: broad red-gold swept appendages on the rear silhouette.
 * Their exact identity and rig are unresolved. Keep the existing root,
 * human face and tether/controls, and approximate visible articulation. */
/* Project the closed folded shell's 24 shared vertices once. The
 * ordinary native triangle path remains the fallback at the near plane.
 * Local projected winding, UVs and ordering buckets are kept intact. */
typedef struct{Pos pos;int z;short x,y;} WingFoldVert;
static WingFoldVert wing_fold_vert(Pos p){
 WingFoldVert v;v.pos=alice_local(p.x,p.y,p.z);v.z=depth(v.pos);
 SVECTOR vv={v.pos.x,v.pos.y,v.pos.z,0};uint32_t xy;
 gte_ldv0(&vv);gte_rtps();gte_stsxy(&xy);
 v.x=(short)xy;v.y=(short)(xy>>16);return v;
}
static void wing_fold_tri(const WingFoldVert*a,const WingFoldVert*b,const WingFoldVert*c,int u0,int v0,int u1,int v1,int u2,int v2,unsigned col,int tex){
 if(a->z<104||b->z<104||c->z<104){
  if(tex)ttri(a->pos,b->pos,c->pos,u0,v0,u1,v1,u2,v2);
  else tri(a->pos,b->pos,c->pos,col);
  return;
 }
 int ax=a->x,ay=a->y,bx=b->x,by=b->y,cx=c->x,cy=c->y;
 if((ax<0&&bx<0&&cx<0)||(ax>=320&&bx>=320&&cx>=320)||(ay<0&&by<0&&cy<0)||(ay>=240&&by>=240&&cy>=240))return;
 if((bx-ax)*(cy-ay)-(cx-ax)*(by-ay)<=0)return;
 int z=(a->z+b->z+c->z)/24;if(z<=0||z>=OT_LEN)return;
 if(tex){
  if(next+sizeof(POLY_FT3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
  POLY_FT3*p=(POLY_FT3*)next;setPolyFT3(p);
  setRGB0(p,texture_tint>>16,(texture_tint>>8)&255,texture_tint&255);
  setXY3(p,ax,ay,bx,by,cx,cy);setUV3(p,u0,v0,u1,v1,u2,v2);p->tpage=tpage;p->clut=0;
  addPrim(db[active].ot+z,p);next+=sizeof(*p);
 }else{
  if(next+sizeof(POLY_F3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
  POLY_F3*p=(POLY_F3*)next;setPolyF3(p);setRGB0(p,col>>16,(col>>8)&255,col&255);
  setXY3(p,ax,ay,bx,by,cx,cy);addPrim(db[active].ot+z,p);next+=sizeof(*p);
 }
 g_trace.polys++;
}
static void wing_fold_panel(const WingFoldVert*a,const WingFoldVert*b,const WingFoldVert*c,const WingFoldVert*d,int u,int v,int u1,int v1,int reverse){
 if(reverse){wing_fold_tri(a,c,b,u,v,u,v1,u1,v,0,1);wing_fold_tri(b,c,d,u1,v,u,v1,u1,v1,0,1);}
 else{wing_fold_tri(a,b,c,u,v,u1,v,u,v1,0,1);wing_fold_tri(b,d,c,u1,v,u1,v1,u,v1,0,1);}
}
static void wing_fold_edge(const WingFoldVert*a,const WingFoldVert*b,const WingFoldVert*c,const WingFoldVert*d,unsigned col,int reverse){
 if(day_hurt_timer&&(day_hurt_timer&4))col=((128+((col>>16)&255)/2)<<16)|((((col>>8)&255)/5)<<8)|((col&255)/5);
 if(reverse){wing_fold_tri(a,c,b,0,0,0,0,0,0,col,0);wing_fold_tri(b,c,d,0,0,0,0,0,0,col,0);}
 else{wing_fold_tri(a,b,c,0,0,0,0,0,0,col,0);wing_fold_tri(b,d,c,0,0,0,0,0,0,col,0);}
}
static void wing_appendage_draw(int side,int bob){
 int f=mul(68,isin(wing_flap*150+side*430));
 int bend=mul(27,isin(wing_flap*150+side*430-500));
 int fold=abs_i(f)/3;
 Pos edge[4][2]={
  {{side*23,-167-bob,-3},{side*27,-151-bob,-19}},
  {{side*54,-187-bob+f/3,-27},{side*48,-145-bob+f/5,-65}},
  {{side*(104-fold/2),-179-bob+f,-54},{side*96,-146-bob+f+bend/3,-88}},
  {{side*(151-fold),-157-bob+f+bend,-88},{side*(145-fold),-146-bob+f+bend,-105}}
 };
 // C238.75, C239.75--240 and C242.25 show the two red
 // appendages raised high during airborne-looking poses, then swept
 // laterally. Blend the current native flight pose only with jump
 // height; exact original animation and appendage identity unknown.
 int rise=0;
 if(!wing_tutorial&&!grounded){
  rise=clamp(-player.y*256/140,0,256);
  Pos up[4][2]={
   {{side*23,-167-bob,-3},{side*27,-151-bob,-19}},
   {{side*86,-207-bob+f/10,-12},{side*18,-204-bob+f/10,-32}},
   {{side*70,-251-bob+f/8,-24},{side*33,-245-bob+f/8,-44}},
   {{side*51,-295-bob+f/12,-49},{side*46,-286-bob+f/12,-55}}
  };
  for(int j=1;j<4;j++)for(int k=0;k<2;k++){
   edge[j][k].x+=(up[j][k].x-edge[j][k].x)*rise/256;
   edge[j][k].y+=(up[j][k].y-edge[j][k].y)*rise/256;
   edge[j][k].z+=(up[j][k].z-edge[j][k].z)*rise/256;
  }
 }
 // The PS1 tutorial views C180, C185 and C195 show a deep folded
 // red-gold blade: a wide curved shoulder, a central crease and a
 // hanging tapered tip. Preserve the animated root and airborne
 // blend while independently approximating the visible cross-section.
 int rest=256-rise;
 edge[1][0].x+=side*8*rest/256;
 edge[1][0].y-=7*rest/256;
 edge[1][1].y+=5*rest/256;
 edge[2][0].y-=5*rest/256;
 edge[2][1].y+=12*rest/256;
 edge[2][1].x-=side*9*rest/256;
 edge[3][0].y+=19*rest/256;
 edge[3][1].y+=27*rest/256;
 edge[3][1].x-=side*5*rest/256;
 // C180--185 and independent C195--199 close-ups: the red
 // appendages alternate broad raised sweeps with narrow, steeply
 // folded down poses. The dense source sequence repeats near 1.6 Hz
 // in the tutorial; preserve the separately observed raised jump rig.
 int mix=wing_tutorial?256:clamp(16-(int)wing_run,0,16)*16;
 if(mix){
  int phase=wing_flap*328+side*540;
  int wave=isin(phase);
  int sw=mul(wave<0?(side<0?58:60):(side<0?48:114),wave);
  int midwave=isin(phase-510),ms=mul(midwave<0?(side<0?48:52):(side<0?35:103),midwave);
  int bk=mul(24,isin(phase-500));
  int up=clamp(-sw,0,60),dn=clamp(sw,0,114);
  int mid=(side<0?91:82)+up/16-dn/8;
  int tip=(side<0?132:122)+(side<0?up/3:up/18)-dn*3/5;
  int lift=side>0?-23:-5;
  Pos study[4][2]={
   {{side*23,-167-bob,-3},{side*27,-151-bob,-19}},
   {{side*57,-196-bob+ms/4+lift,-22},{side*50,-163-bob+ms/4+lift,-44}},
   {{side*mid,-194-bob+ms*2/3+bk/4+lift,-30+dn/10},{side*(mid-10),(side<0?-163:-148)-bob+ms*2/3+bk/3+lift,(side<0?-54:-64)+dn/10}},
   {{side*tip,-184-bob+sw+bk/2+lift,-48+dn/5-up/12},{side*(tip-5),-175-bob+sw+bk/2+lift,-60+dn/5-up/12}}
  };
  for(int j=1;j<4;j++)for(int k=0;k<2;k++){
   edge[j][k].x+=(study[j][k].x-edge[j][k].x)*mix/256;
   edge[j][k].y+=(study[j][k].y-edge[j][k].y)*mix/256;
   edge[j][k].z+=(study[j][k].z-edge[j][k].z)*mix/256;
  }
 }
 Pos face[4][3],back[4][3];
 static const short ridge[]={2,15,20,2};
 static const short droop[]={0,-4,5,0};
 for(int j=0;j<4;j++){
  face[j][0]=edge[j][0];face[j][2]=edge[j][1];
  face[j][1]=(Pos){(edge[j][0].x+edge[j][1].x)/2,
      (edge[j][0].y+edge[j][1].y)/2+droop[j],
      (edge[j][0].z+edge[j][1].z)/2+ridge[j]};
  for(int k=0;k<3;k++){
   back[j][k]=face[j][k];
   back[j][k].z-=k==1?2*ridge[j]+5:j==0?4:j==3?3:6;
  }
 }
 uint16_t old=tpage;int ot=texture_tint;tpage=wing_page;
 int oc=cull_back;cull_back=1;
 WingFoldVert xf[4][3],xb[4][3];
 for(int j=0;j<4;j++)for(int k=0;k<3;k++){
  xf[j][k]=wing_fold_vert(face[j][k]);xb[j][k]=wing_fold_vert(back[j][k]);
 }
 static const short uv[]={0,17,42,63},vv[]={64,94,127};
 int red=player.z>3300&&player.z<6600?rise:0;
 if(red)tpage=wing_dust_page;
 unsigned front=((162+red*77/256)<<16)|((162-red*94/256)<<8)|(139-red*106/256);
 unsigned rear=((139+red*80/256)<<16)|((120-red*84/256)<<8)|(100-red*74/256);
 unsigned edge0=((116+red*82/256)<<16)|((35-red*26/256)<<8)|(24-red*18/256);
 unsigned edge1=((182+red*48/256)<<16)|((64-red*49/256)<<8)|(20-red*15/256);
 for(int j=0;j<3;j++){
  for(int k=0;k<2;k++){
   int u=uv[j],v=uv[j+1];
   texture_tint=k?front:((front&0xfefefe)>>1)+((front&0xfcfcfc)>>2);
   wing_fold_panel(&xf[j][k],&xf[j+1][k],&xf[j][k+1],&xf[j+1][k+1],u,vv[k],v,vv[k+1],side>0);
   texture_tint=k?((rear&0xfefefe)>>1)+((rear&0xfcfcfc)>>2):rear;
   wing_fold_panel(&xb[j][k],&xb[j+1][k],&xb[j][k+1],&xb[j+1][k+1],u,vv[k],v,vv[k+1],side<0);
  }
  wing_fold_edge(&xf[j][0],&xf[j+1][0],&xb[j][0],&xb[j+1][0],edge0,side<0);
  wing_fold_edge(&xf[j][2],&xf[j+1][2],&xb[j][2],&xb[j+1][2],edge1,side>0);
 }
 for(int j=0;j<4;j+=3)for(int k=0;k<2;k++)
  wing_fold_edge(&xf[j][k],&xf[j][k+1],&xb[j][k],&xb[j][k+1],edge0,(j==0)==(side>0));
 cull_back=oc;
 tpage=old;texture_tint=ot;
 // Small pale binding at the head and a deeper red inner joint.
 if(red||(day_hurt_timer&&(day_hurt_timer&4)))a_ell(side*28,-158-bob,-11,7,12,10,0xa9904c);
 else a_ell(side*30,-179-bob,-23,8,11,8,0xb6a75e);
}
/* Narrower lower rear head silhouette from C178/C185. The generic
 * day human head is left unchanged for all other playable areas. */
static void wing_head_tex(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2,int shade){
 uint16_t old=tpage;int os=texture_shade,ot=texture_tint;
 tpage=alice_blink?day_alice_blinkpage:day_alice_facepage;texture_shade=shade;
 texture_tint=day_hurt_timer&&(day_hurt_timer&4)?0xff5555:0;
 ttri(alice_local(a.x,a.y,a.z),alice_local(b.x,b.y,b.z),alice_local(c.x,c.y,c.z),u0,192+v0,u1,192+v1,u2,192+v2);
 tpage=old;texture_shade=os;texture_tint=ot;
}
/* C242.25: warm red cast on the rear hair and shoes during
 * the raised pose. Keep skin, clothing, band and normal lighting. */
static int wing_rider_red(void){
 return !wing_tutorial&&!grounded&&player.z>3300&&player.z<6600?clamp(-player.y*256/140,0,256):0;
}
static void wing_hair_tri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2,int shade,unsigned color){
 uint16_t old=tpage;int os=texture_shade,ot=texture_tint;
 tpage=day_alice_hairpage;texture_shade=shade;
 texture_tint=day_hurt_timer&&(day_hurt_timer&4)?0xff5555:color;
 ttri(alice_local(a.x,a.y,a.z),alice_local(b.x,b.y,b.z),alice_local(c.x,c.y,c.z),u0,192+v0,u1,192+v1,u2,192+v2);
 tpage=old;texture_shade=os;texture_tint=ot;
}
static void wing_hair_quad(Pos a,Pos b,Pos c,Pos d,int u0,int u1,int v0,int v1,int shade,unsigned color){
 wing_hair_tri(a,b,c,u0,v0,u1,v0,u0,v1,shade,color);
 wing_hair_tri(b,d,c,u1,v0,u1,v1,u0,v1,shade,color);
}
static void wing_rider_head_legacy(int bob,int red){
 enum{N=12,R=6};const short rx[]={15,25,30,31,26,18},rz[]={15,23,27,29,25,18},ys[]={-172,-166,-156,-141,-124,-113};
 Pos ring[R][N],top={0,-179-bob,-3},chin={0,-109-bob,8};
 for(int j=0;j<R;j++)for(int i=0;i<N;i++){int a=i*4096/N;ring[j][i]=(Pos){mul(rx[j],icos(a)),ys[j]-bob,mul(rz[j],isin(a))+3};}
 for(int i=0;i<N;i++){
  int n=(i+1)%N,face=i==11||i<7,shade=70+mul(20,icos(i*4096/N-1024));
  unsigned color=red?((shade+red*(240-shade)/256)<<16)|((shade-red*(shade-23)/256)<<8)|(shade-red*(shade-12)/256):0;
  int u0=(i%6)*63/6,u1=(i%6+1)*63/6;
  int f0=63-clamp((i+1)%N,0,8)*63/8,f1=63-clamp((n+1)%N,0,8)*63/8;
  wing_hair_tri(top,ring[0][i],ring[0][n],(u0+u1)/2,0,u0,10,u1,10,shade,color);
  for(int j=0;j<R-1;j++){
   if(j==1){
    a_quad(ring[j][i],ring[j][n],ring[j+1][i],ring[j+1][n],tint(0x263344,190+mul(28,isin(i*4096/N))));
   }else if(face&&j>=2){
    int v0=(j-2)*63/3,v1=(j-1)*63/3;
    wing_head_tex(ring[j][i],ring[j][n],ring[j+1][i],f0,v0,f1,v0,f0,v1,94);
    wing_head_tex(ring[j][n],ring[j+1][n],ring[j+1][i],f1,v0,f1,v1,f0,v1,94);
   }else wing_hair_quad(ring[j][i],ring[j][n],ring[j+1][i],ring[j+1][n],u0,u1,j*63/(R-1),(j+1)*63/(R-1),shade,color);
  }
  if(face)wing_head_tex(chin,ring[R-1][n],ring[R-1][i],(f0+f1)/2,63,f1,59,f0,59,94);
  else wing_hair_tri(chin,ring[R-1][n],ring[R-1][i],(u0+u1)/2,63,u1,61,u0,61,shade,color);
 }
}
/* C178/C185/C195: deep crimson rear hair, near-black narrow band,
 * a brighter peaked crown and broad pale olive-gold lower crescent.
 * Front face UVs, tether and existing red-airborne/flash appearance stay intact. */
/* Keep the same native ordering and two-sided coverage, caching each
 * shared projected head vertex rather than retransforming it per triangle. */
static void wing_head_emit(const WingFoldVert*a,const WingFoldVert*b,const WingFoldVert*c,int u0,int v0,int u1,int v1,int u2,int v2,int page,int shade,unsigned col){
 uint16_t old=tpage;int os=texture_shade,ot=texture_tint;
 if(a->z<104||b->z<104||c->z<104){
  if(page>=0){tpage=page;texture_shade=shade;texture_tint=0;ttri(a->pos,b->pos,c->pos,u0,v0,u1,v1,u2,v2);}
  else tri(a->pos,b->pos,c->pos,col);
  tpage=old;texture_shade=os;texture_tint=ot;return;
 }
 int ax=a->x,ay=a->y,bx=b->x,by=b->y,cx=c->x,cy=c->y;
 if((ax<0&&bx<0&&cx<0)||(ax>=320&&bx>=320&&cx>=320)||(ay<0&&by<0&&cy<0)||(ay>=240&&by>=240&&cy>=240))return;
 int z=(a->z+b->z+c->z)/24;if(z<=0||z>=OT_LEN)return;
 if(page>=0){
  if(next+sizeof(POLY_FT3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
  POLY_FT3*p=(POLY_FT3*)next;setPolyFT3(p);setRGB0(p,shade,shade,shade);
  setXY3(p,ax,ay,bx,by,cx,cy);setUV3(p,u0,v0,u1,v1,u2,v2);p->tpage=page;p->clut=0;
  addPrim(db[active].ot+z,p);next+=sizeof(*p);
 }else{
  if(next+sizeof(POLY_F3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
  POLY_F3*p=(POLY_F3*)next;setPolyF3(p);setRGB0(p,col>>16,(col>>8)&255,col&255);
  setXY3(p,ax,ay,bx,by,cx,cy);addPrim(db[active].ot+z,p);next+=sizeof(*p);
 }
 g_trace.polys++;
}
static __attribute__((noinline)) void wing_rider_head_normal(int bob){
 enum{N=12,R=6};const short rx[]={18,25,30,31,27,19},rz[]={17,23,27,29,25,18},ys[]={-172,-166,-156,-141,-124,-113};
 WingFoldVert ring[R][N],top=wing_fold_vert((Pos){0,-179-bob,-3}),chin=wing_fold_vert((Pos){0,-109-bob,8});
 int hair=getTPage(2,0,960,256),facepage=alice_blink?day_alice_blinkpage:day_alice_facepage;
 for(int j=0;j<R;j++)for(int i=0;i<N;i++){
  int a=i*4096/N,back=i>=7&&i<=11;
  int yy=ys[j]-(back&&j==4?abs_i(i-9)*5:0)-bob;
  ring[j][i]=wing_fold_vert((Pos){mul(rx[j],icos(a)),yy,mul(rz[j],isin(a))+3});
 }
 #define HEAD_T(a,b,c,u0,v0,u1,v1,u2,v2,pg,sh) wing_head_emit(a,b,c,u0,v0,u1,v1,u2,v2,pg,sh,0)
 #define HEAD_F(a,b,c,col) wing_head_emit(a,b,c,0,0,0,0,0,0,-1,0,col)
 for(int i=0;i<N;i++){
  int n=(i+1)%N,face=i==11||i<7,shade=116+mul(18,icos(i*4096/N-1024));
  int u0=(i%6)*63/6,u1=(i%6+1)*63/6;
  int f0=63-clamp((i+1)%N,0,8)*63/8,f1=63-clamp((n+1)%N,0,8)*63/8;
  HEAD_T(&top,&ring[0][i],&ring[0][n],(u0+u1)/2,128,u0,138,u1,138,hair,shade);
  unsigned skin=tint(0x75622f,220+mul(28,icos(i*4096/N-1024)));
  for(int j=0;j<R-1;j++){
   WingFoldVert *a=&ring[j][i],*b=&ring[j][n],*c=&ring[j+1][i],*d=&ring[j+1][n];
   if(j==1){
    unsigned band=tint(0x180706,180+mul(32,isin(i*4096/N)));
    HEAD_F(a,b,c,band);HEAD_F(b,d,c,band);
   }else if(face&&j>=2){
    int v0=192+(j-2)*63/3,v1=192+(j-1)*63/3;
    HEAD_T(a,b,c,f0,v0,f1,v0,f0,v1,facepage,94);
    HEAD_T(b,d,c,f1,v0,f1,v1,f0,v1,facepage,94);
   }else if(!face&&j==4){HEAD_F(a,b,c,skin);HEAD_F(b,d,c,skin);}
   else{
    int v0=128+j*63/(R-1),v1=128+(j+1)*63/(R-1);
    HEAD_T(a,b,c,u0,v0,u1,v0,u0,v1,hair,shade);
    HEAD_T(b,d,c,u1,v0,u1,v1,u0,v1,hair,shade);
   }
  }
  if(face)HEAD_T(&chin,&ring[R-1][n],&ring[R-1][i],(f0+f1)/2,255,f1,251,f0,251,facepage,94);
  else HEAD_F(&chin,&ring[R-1][n],&ring[R-1][i],tint(skin,176));
 }
 for(int side=-1;side<=1;side+=2)for(int j=0;j<3;j++){
  int yy=-154+j*7-bob,xx=side*(27-j),zz=-14-j*3;
  WingFoldVert a=wing_fold_vert((Pos){xx,yy,zz}),b=wing_fold_vert((Pos){xx,yy+5,zz-7}),c=wing_fold_vert((Pos){xx-side*4,yy+4,zz+2});
  WingFoldVert d=wing_fold_vert((Pos){side*(39-j*3),yy+12+(side>0?2:0),zz-7});
  HEAD_F(&a,&b,&d,0x651006);HEAD_F(&b,&c,&d,0x3e0704);HEAD_F(&c,&a,&d,0x960d06);HEAD_F(&a,&c,&b,0x320403);
 }
 #undef HEAD_T
 #undef HEAD_F
}
static void wing_rider_head(int bob,int red){
 if(red||(day_hurt_timer&&(day_hurt_timer&4)))wing_rider_head_legacy(bob,red);
 else wing_rider_head_normal(bob);
}
// C204, C238 and C248 show long dark red-brown boot shafts,
// narrowed ankles and broad angular toes, not short round shoes.
// Keep the original sole plane, forward stride phase and damage/red cast.
static unsigned wing_boot_tint(unsigned c,int light){
 c=tint(c,light);
 if(day_hurt_timer&&(day_hurt_timer&4))c=((128+((c>>16)&255)/2)<<16)|((((c>>8)&255)/5)<<8)|((c&255)/5);
 return c;
}
static __attribute__((noinline)) void wing_boot_draw(int side,int k,unsigned color){
 enum{R=4,N=6};
 static const short yy[]={0,-5,-13,-31};
 static const short rx[]={18,22,14,15},rz[]={25,31,20,16},zc[]={7,8,3,-1};
 WingFoldVert r[R][N],bottom=wing_fold_vert((Pos){side*30,0,k+7}),top=wing_fold_vert((Pos){side*30,-31,k-1});
 int cs[N],sn[N];
 for(int i=0;i<N;i++){cs[i]=icos(i*4096/N);sn[i]=isin(i*4096/N);}
 for(int j=0;j<R;j++)for(int i=0;i<N;i++){
  int splay=j<2?mul(11,sn[i]>0?sn[i]:0):0;
  Pos p={side*(30+splay)+mul(rx[j],cs[i]),yy[j],k+zc[j]+mul(rz[j],sn[i])};
  r[j][i]=wing_fold_vert(p);
 }
 int oc=cull_back;cull_back=1;
 for(int i=0;i<N;i++){
  int n=(i+1)%N,l=215+mul(37,isin(i*4096/N-1024));
  unsigned sole=wing_boot_tint(color,116),toe=wing_boot_tint(color,l),ankle=wing_boot_tint(color,l-22),cuff=wing_boot_tint(color,l+12);
  wing_fold_tri(&bottom,&r[0][i],&r[0][n],0,0,0,0,0,0,sole,0);
  for(int j=0;j<R-1;j++){
   unsigned c=j==0?sole:j==1?toe:ankle;
   wing_fold_tri(&r[j][n],&r[j][i],&r[j+1][n],0,0,0,0,0,0,c,0);
   wing_fold_tri(&r[j][i],&r[j+1][i],&r[j+1][n],0,0,0,0,0,0,c,0);
  }
  wing_fold_tri(&r[R-1][n],&r[R-1][i],&top,0,0,0,0,0,0,cuff,0);
 }
 cull_back=oc;
}
// C204 and C248: fitted dark green sleeveless top, narrow pale
// midriff and asymmetric slim arms with red gloves. The source
// left hand stays at the established tether anchor.
static __attribute__((noinline)) void wing_vest_draw(void){
 enum{R=5,N=6};
 static const short yy[]={-70,-75,-82,-94,-108};
 static const short rx[]={10,12,14,19,16},rz[]={8,10,12,15,12};
 WingFoldVert r[R][N],bottom=wing_fold_vert((Pos){0,-70,0}),top=wing_fold_vert((Pos){0,-108,0});
 for(int j=0;j<R;j++)for(int i=0;i<N;i++){int a=i*4096/N;r[j][i]=wing_fold_vert((Pos){mul(rx[j],icos(a)),yy[j],mul(rz[j],isin(a))});}
 int oc=cull_back;cull_back=1;
 int gold=clamp(170-abs_i(player.z-6650),0,170);
 unsigned cloth=((12+gold*55/170)<<16)|((56+gold*55/170)<<8)|(12+gold*8/170);
 for(int i=0;i<N;i++){
  int n=(i+1)%N,l=209+mul(39,isin(i*4096/N-1024));
  unsigned skin=wing_boot_tint(0xa6a27d,l),vest=wing_boot_tint(cloth,l),edge=wing_boot_tint(0x306139,l);
  wing_fold_tri(&bottom,&r[0][i],&r[0][n],0,0,0,0,0,0,skin,0);
  for(int j=0;j<R-1;j++){
   unsigned c=j<2?skin:vest;
   wing_fold_tri(&r[j][n],&r[j][i],&r[j+1][n],0,0,0,0,0,0,c,0);
   wing_fold_tri(&r[j][i],&r[j+1][i],&r[j+1][n],0,0,0,0,0,0,c,0);
  }
  wing_fold_tri(&r[R-1][n],&r[R-1][i],&top,0,0,0,0,0,0,edge,0);
 }
 cull_back=oc;
}
static __attribute__((noinline)) void wing_upper_arm_draw(int side,int red){
 Pos shoulder={side*17,-105,0},elbow,hand;
 if(side<0){elbow=(Pos){-30,-77,4};hand=(Pos){-44,-86,10};}
 else{
  int swing=wing_tutorial?0:mul(5,isin(wing_flap*120+1024));
  elbow=(Pos){31,-83,swing};hand=(Pos){37,-61,5+swing};
 }
 // A continuous narrow bent loft rather than two capped cylinders.
 // The glove centre on the held side remains the exact tether anchor.
 Pos wrist={elbow.x+(hand.x-elbow.x)*3/4,elbow.y+(hand.y-elbow.y)*3/4,elbow.z+(hand.z-elbow.z)*3/4};
 Pos center[]={shoulder,elbow,wrist,hand};
 Pos tip={hand.x+(hand.x-elbow.x)/4,hand.y+(hand.y-elbow.y)/4,hand.z+(hand.z-elbow.z)/4};
 static const short widths[]={6,4,3,5};
 WingFoldVert r[4][6],start=wing_fold_vert(shoulder),end=wing_fold_vert(tip);
 for(int j=0;j<4;j++){
  Pos p=j?center[j-1]:center[0],q=j<3?center[j+1]:tip,rr[6];
  tail_ring(rr,center[j],q.x-p.x,q.y-p.y,widths[j],widths[j]);
  for(int i=0;i<6;i++)r[j][i]=wing_fold_vert(rr[i]);
 }
 unsigned sleeve=0x797e70,skin=0xa7a98c;
 unsigned glove=((132+red*100/256)<<16)|((39-red*25/256)<<8)|(25-red*18/256);
 int oc=cull_back;cull_back=1;
 for(int i=0;i<6;i++){
  int n=(i+1)%6,l=220+mul(28,icos(i*4096/6-1024));
  unsigned cl=wing_boot_tint(sleeve,l),cs=wing_boot_tint(skin,l),cg=wing_boot_tint(glove,l);
  wing_fold_tri(&start,&r[0][i],&r[0][n],0,0,0,0,0,0,cl,0);
  for(int j=0;j<3;j++){
   unsigned c=j==0?cl:j==1?cs:cg;
   wing_fold_tri(&r[j][n],&r[j][i],&r[j+1][n],0,0,0,0,0,0,c,0);
   wing_fold_tri(&r[j][i],&r[j+1][i],&r[j+1][n],0,0,0,0,0,0,c,0);
  }
  wing_fold_tri(&r[3][n],&r[3][i],&end,0,0,0,0,0,0,cg,0);
 }
 cull_back=oc;
}
static void wing_rider_draw(void){
 alice_cs=icos(alice_heading);alice_sn=isin(alice_heading);alice_blink=g_trace.frames%115>=109?64:0;
 cull_back=0;
 int bob=(wing_tutorial?mul(3,isin(wing_flap*128)):0)-7;
 int red=wing_rider_red();unsigned boot=((150+red*102/256)<<16)|((33-red*21/256)<<8)|(18-red*12/256);// C204 dark forest boots versus C248 gold-lit ground. A local
 // native light scale, not a copied material; retain red flash/cast.
 if(!red&&!(day_hurt_timer&&(day_hurt_timer&4))){
  int gold=clamp(170-abs_i(player.z-6650),0,170);
  int light=112+gold*68/170;
  if(player.z>=6800&&player.z<7410)light=200;
  boot=tint(boot,light);
  int g=((boot>>8)&255)+gold*14/170;
  boot=(boot&0xff00ff)|(g<<8);
 }
 wing_rider_head(bob,red);
 a_ell(0,-109-bob,2,24,9,23,0xa9a277);
 wing_vest_draw();a_ell(0,-61,0,17,11,15,0x152744);
 for(int side=-1;side<=1;side+=2){
  wing_upper_arm_draw(side,red);
  int k=wing_tutorial?0:mul(11,isin(wing_flap*120+side*1024));
  a_limb((Pos){side*11,-57,0},(Pos){side*30,-15,k},8,6,0x142444);
  wing_boot_draw(side,k,boot);
  wing_appendage_draw(side,bob-14);
 }
 cull_back=0;
}
/* C174--218: observed luminous near-white round form with irregular
 * yellow/orange corona. Independently authored native faceted effect,
 * identity and exact original material unresolved. */
static Pos wing_orb_point(Pos c,int r,int ang){
 int u=mul(r,icos(ang)),v=mul(r,isin(ang));
 return (Pos){c.x+mul(u,view.m[0][0])+mul(v,view.m[1][0]),
              c.y+mul(u,view.m[0][1])+mul(v,view.m[1][1]),
              c.z+mul(u,view.m[0][2])+mul(v,view.m[1][2])};
}
static void wing_glow_orb(int x,int y,int z){
 Pos c={x,y,z},outer[12],rim[12],inner[12];
 int p=mul(5,isin(wing_flap*91));
 for(int i=0;i<12;i++){
  int a=i*4096/12,ir=(i%3)*3;
  outer[i]=wing_orb_point(c,105+p+ir,a);
  rim[i]=wing_orb_point(c,91+p,a);
  inner[i]=wing_orb_point(c,72+p,a);
 }
 for(int i=0;i<12;i++){
  int j=(i+1)%12;
  unsigned col=i<6?0xe1a32b:0xb86410;
  quad(outer[i],outer[j],rim[i],rim[j],col);
  wa_gtri(rim[i],rim[j],inner[i],0xffd34b,0xffd34b,0xffffb1);
  wa_gtri(rim[j],inner[j],inner[i],0xffd34b,0xffffb1,0xffffb1);
  wa_gtri(c,inner[i],inner[j],0xffffff,0xffffc9,0xffffcf);
 }
}
/* C174/C205/C215/C230: dark, elongated leading silhouette with
 * irregular warm segmented volumes and a few small cream highlights.
 * Independent approximate mesh, anatomy/identity not established.
 * The existing lead root, orb and tether attachment remain unchanged. */
static void wing_lead_loft(int x,int y,int z,int count,const short *xs,const short *ys,const short *zs,const short *rx,const short *ry,const unsigned *cols){
 Pos ring[8][8];
 for(int j=0;j<count;j++)for(int i=0;i<8;i++){
  int a=i*512;ring[j][i]=(Pos){x+xs[j]+mul(rx[j],icos(a)),y+ys[j]+mul(ry[j],isin(a)),z+zs[j]};
 }
 for(int j=0;j<count-1;j++)for(int i=0;i<8;i++){
  int n=(i+1)&7,l=100+mul(42,isin(i*512-1024)),ln=100+mul(42,isin(n*512-1024));
  wa_gtri(ring[j][i],ring[j][n],ring[j+1][i],tint(cols[j],l),tint(cols[j],ln),tint(cols[j+1],l));
  wa_gtri(ring[j][n],ring[j+1][n],ring[j+1][i],tint(cols[j],ln),tint(cols[j+1],ln),tint(cols[j+1],l));
 }
}
// Cache the local world-space crest projections without changing the
// existing rider-local path or native near-plane fallback.
static WingFoldVert wing_crest_vert(Pos p){
 WingFoldVert v;v.pos=p;v.z=depth(p);
 SVECTOR vv={p.x,p.y,p.z,0};uint32_t xy;
 gte_ldv0(&vv);gte_rtps();gte_stsxy(&xy);
 v.x=(short)xy;v.y=(short)(xy>>16);return v;
}
static void wing_crest_tri(const WingFoldVert*a,const WingFoldVert*b,const WingFoldVert*c,unsigned col){
 wing_fold_tri(a,b,c,0,0,0,0,0,0,col,0);
}
static void wing_leading_form(int x,int z,int lift,int lateral){
 // Irregular tapered, low torso and raised warm head/neck.
 static const short bx[]={0,0,-3,-9,-8,-2,9,13},by[]={-57,-32,-3,3,7,9,6,3},bz[]={-57,-40,-16,11,37,62,93,110},brx[]={0,26,50,53,45,38,21,0},bry[]={0,29,44,41,38,33,22,0};
 static const unsigned bc[]={0x2a1812,0x382012,0x9b601d,0x6a3712,0x8b5018,0x57301a,0x442018,0x21100a};
 wing_lead_loft(x-30,-86,z,8,bx,by,bz,brx,bry,bc);
 static const short hx[]={0,-1,-2,0,1,1},hy[]={-9,-6,-2,6,7,13},hz[]={-38,-31,-15,3,17,28},hrx[]={0,17,26,28,21,0},hry[]={0,18,31,33,25,0};
 static const unsigned hc[]={0x1e1013,0x60370f,0x442610,0x301c09,0x3b1b10,0x210d0c};
 wing_lead_loft(x-26+lateral,-151-lift,z-11,6,hx,hy,hz,hrx,hry,hc);
 // The source leading silhouette is dark between its warm crest
 // and the orb. A closed narrow, bent connector joins the retained
 // lower body to the raised head without inventing a named anatomy.
 {
  enum {NR=4,NN=6};
  static const short yy[]={-94,-132,-178,-217},zz[]={-12,-28,-30,-20};
  static const short rx[]={18,17,13,11},rz[]={15,15,12,10};
  static const short sx[]={0,9,22,32};
  static const unsigned cols[]={0x2d1b11,0x21150e,0x26170b,0x392611};
  WingFoldVert rr[NR][NN],lower=wing_crest_vert((Pos){x-30,-94,z-12}),upper=wing_crest_vert((Pos){x+2,-217,z-20});
  for(int j=0;j<NR;j++)for(int i=0;i<NN;i++){
   int a=i*4096/NN;
   rr[j][i]=wing_crest_vert((Pos){x-30+sx[j]+mul(rx[j],icos(a)),yy[j],z+zz[j]+mul(rz[j],isin(a))});
  }
  int oc=cull_back;cull_back=1;
  for(int i=0;i<NN;i++){
   int n=(i+1)%NN,l=208+mul(33,isin(i*4096/NN-1024));
   wing_crest_tri(&lower,&rr[0][i],&rr[0][n],0x21120a);
   for(int j=0;j<NR-1;j++){
    unsigned col=tint(cols[j],l);
    wing_crest_tri(&rr[j][n],&rr[j][i],&rr[j+1][n],col);
    wing_crest_tri(&rr[j][i],&rr[j+1][i],&rr[j+1][n],col);
   }
   wing_crest_tri(&rr[NR-1][n],&rr[NR-1][i],&upper,0x382611);
  }
  cull_back=oc;
 }
 // C174--198.5 shows a repeating warm stacked form: two broad
 // amber lobes with a narrow dark separation and a rounded top that
 // alternates gold and reddish brown. Its exact identity and rig are
 // unresolved. Approximate the observed cycle, retaining the tether root.
 {
  enum{R=10,N=6};
  static const short yy[]={-143,-166,-181,-191,-201,-212,-221,-235,-252,-268};
  static const short rx[]={12,16,28,32,27,34,27,29,21,0};
  static const short rz[]={16,18,24,28,23,29,24,26,19,0};
  static const unsigned tall[]={0x2a1908,0x67450a,0x9c6d14,0x502e08,0xbf8319,0x966216,0x5c3610,0x6b2e0e,0x53240c};
  static const unsigned broad[]={0x2a1908,0x78500a,0xb07c18,0x64440b,0xd38f1a,0xb88114,0xc98a16,0xba7b12,0x925c0c};
  int phase=(isin(wing_flap*468)+4096)/32; // about 0.44 s at tested idle rate
  WingFoldVert r[R][N],bottom=wing_crest_vert((Pos){x-26+lateral,-156-lift,z-20});
  int cs[N],sn[N],light[N];
  for(int i=0;i<N;i++){int a=i*4096/N;cs[i]=icos(a);sn[i]=isin(a);light[i]=202+mul(38,isin(a-1024));}
  for(int j=0;j<R;j++){
   int wide=256+phase*j/48,h=yy[j]+(166+yy[j])*(-phase)/1390;if(j<2)h=yy[j];
   int wx=rx[j]*wide*4/(256*5),wz=rz[j]*wide*4/(256*5);
   h=-205+(h+205)*4/5;
   for(int i=0;i<N;i++){
    r[j][i]=wing_crest_vert((Pos){x-26+lateral+mul(wx,cs[i])+(j>5?3:0),h-lift,z-20+mul(wz,sn[i])-j});
   }
  }
  int oc=cull_back;cull_back=1;
  for(int i=0;i<N;i++){int n=(i+1)%N;wing_crest_tri(&bottom,&r[0][i],&r[0][n],0x2a1908);}
  for(int j=0;j<R-1;j++){
   unsigned a=tall[j],b=broad[j],base=((((a>>16)&255)*(256-phase)+((b>>16)&255)*phase)/256<<16)|((((a>>8)&255)*(256-phase)+((b>>8)&255)*phase)/256<<8)|(((a&255)*(256-phase)+(b&255)*phase)/256);
   for(int i=0;i<N;i++){int n=(i+1)%N;unsigned col=tint(base,light[i]);
    if(j==R-2)wing_crest_tri(&r[j][n],&r[j][i],&r[j+1][i],col);
    else{wing_crest_tri(&r[j][n],&r[j][i],&r[j+1][n],col);wing_crest_tri(&r[j][i],&r[j+1][i],&r[j+1][n],col);}
   }
  }
  cull_back=oc;
 }
 // Small pale angular surface highlights, not an asserted eye/claw identity.
 for(int side=-1;side<=1;side+=2){
  int phase=mul(9,isin(wing_flap*133+side*1024));
  for(int j=0;j<2;j++){
   int xx=x-30+side*(j?36:43),zz=z+(j?48:-15),yy=-72+phase*(j?1:-1);
   Pos a={xx,yy,zz},b={xx+side*10,-41,zz-8},c={xx+side*14,-28,zz-15},q={xx+side*7,-31,zz+3};
   tri(a,b,q,0x281a11);tri(b,c,q,0x5b3820);
   tri(c,(Pos){c.x+side*2,c.y+11,c.z-7},q,0xcac299);
  }
  Pos eye={x-26+lateral+side*16,-158-lift,z-41};
  tri(eye,(Pos){eye.x+side*6,eye.y+6,eye.z+3},(Pos){eye.x-side*3,eye.y+9,eye.z+2},0xe2d6aa);
 }
}
// Two-sided, narrow native Gouraud ribbon: project each shared
// world vertex once. Keep the usual flat clipping fallback.
static void wing_tether_quad(const WingFoldVert*a,const WingFoldVert*b,const WingFoldVert*c,const WingFoldVert*d){
 if(a->z<104||b->z<104||c->z<104||d->z<104){
  tri(a->pos,b->pos,c->pos,0x927c17);tri(b->pos,d->pos,c->pos,0x927c17);return;
 }
 int ax=a->x,ay=a->y,bx=b->x,by=b->y,cx=c->x,cy=c->y,dx=d->x,dy=d->y;
 if((ax<0&&bx<0&&cx<0&&dx<0)||(ax>=320&&bx>=320&&cx>=320&&dx>=320)||(ay<0&&by<0&&cy<0&&dy<0)||(ay>=240&&by>=240&&cy>=240&&dy>=240))return;
 int z=(a->z+b->z+c->z+d->z)/32;if(z<=0||z>=OT_LEN)return;
 if(next+sizeof(POLY_G4)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_G4*p=(POLY_G4*)next;setPolyG4(p);
 setRGB0(p,126,104,12);setRGB1(p,220,201,49);setRGB2(p,126,104,12);setRGB3(p,220,201,49);
 setXY4(p,ax,ay,bx,by,cx,cy,dx,dy);addPrim(db[active].ot+z,p);next+=sizeof(*p);g_trace.polys++;
}
static __attribute__((noinline)) void wing_tether_draw(Pos a,Pos b){
 enum{SEG=4};
 WingFoldVert left[SEG+1],right[SEG+1];
 int swing=mul(10,isin(wing_flap*768+280))+mul(4,isin(wing_flap*468+820)),bend=(wing_tutorial?16:-19)+swing;
 for(int i=0;i<=SEG;i++){
  int t=i*256/SEG,w=4*t*(256-t)/256;
  Pos p={a.x+(b.x-a.x)*t/256+bend*w/256,
      a.y+(b.y-a.y)*t/256-50*w/256,
      a.z+(b.z-a.z)*t/256};
  left[i]=wing_crest_vert(p);
  right[i]=wing_crest_vert((Pos){p.x+5,p.y,p.z});
 }
 for(int i=0;i<SEG;i++){
  wing_tether_quad(&left[i],&right[i],&left[i+1],&right[i+1]);
 }

}
static void wing_lead_draw(void){
 int x=wing_lead_x,z=player.z+(wing_tutorial?340:480),y=-117+mul(10,isin(wing_flap*166));
 int ox=x-(wing_tutorial?180:125);
 // Bright white/yellow orb with warm shaded edge and adjacent dark silhouette.
 wing_glow_orb(ox,y,z);
 // C178/C185/C195 show the golden crest well above the rider and
 // the bright orb, C204 confirms the same visible vertical separation.
 // Raise the head and its tether endpoint only; movement, orb and light stay fixed.
 int lift=90,lateral=34;
 wing_leading_form(x,z,lift,lateral);
 // The PS1 tutorial close-ups show a narrow bright golden line
 // with a moving lateral bend between the same two anchor regions.
 // Approximate the curve in native world space; no collision or
 // leading-object position changes. Exact original attachment is unknown.
 Pos a=alice_local(-44,-86,10),b={x-29+lateral,-187-lift,z-38};
 wing_tether_draw(a,b);
}
static void wing_obstacle_draw(void){
 if(abs_i(player.z-800)>1400||!coarse_visible(0,800,110))return;
 moon_polyball(0,-42,800,63,0x211c11,0x42321d);
 for(int side=-1;side<=1;side+=2){
  moon_polyball(side*24,-64,773,12,0xffd268,0x885a1d);
  tri((Pos){side*24,-59,808},(Pos){side*65,-35,815},(Pos){side*50,-17,780},0x38231b);
 }
}
static void wing_tutorial_draw(void){
 if(!wing_tutorial)return;
 if(next+2*sizeof(TILE)+sizeof(DR_TPAGE)+3*sizeof(POLY_FT4)+2*sizeof(POLY_F4)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 unsigned tick=(unsigned)VSync(-1)-wing_page_start;
 // Keep the existing 60-VBlank acceptance rule. The independent
 // sequential reveal completes within that interval for every page.
 int remaining=(int)tick*12,page=wing_tutorial-1;
 for(int row=0;row<3;row++){
  int width=wing_text_widths[page][row],w=clamp(remaining,0,width);remaining-=width;
  if(w<=0)continue;
  POLY_FT4*p=(POLY_FT4*)next;setPolyFT4(p);setRGB0(p,128,128,128);
  int y=157+row*16,v=168+row*16;
  setXY4(p,25,y,25+w,y,25,y+16,25+w,y+16);setUV4(p,0,v,w-1,v,0,v+15,w-1,v+15);
  p->tpage=getTPage(2,0,640,0);p->clut=0;addPrim(db[active].ot,p);next+=sizeof(*p);
 }
 if(tick>=60)for(int i=0;i<2;i++){POLY_F4*q=(POLY_F4*)next;setPolyF4(q);setRGB0(q,120,143,209);if(!i)setXY4(q,299,211,301,211,306,218,308,218);else setXY4(q,306,211,308,211,299,218,301,218);addPrim(db[active].ot,q);next+=sizeof(*q);}
 for(int i=0;i<2;i++){
  TILE*b=(TILE*)next;setTile(b);setRGB0(b,0,0,0);setXY0(b,0,150);setWH(b,320,75);setSemiTrans(b,1);addPrim(db[active].ot,b);next+=sizeof(*b);
 }
 DR_TPAGE*m=(DR_TPAGE*)next;setDrawTPage(m,0,1,getTPage(0,0,0,0));addPrim(db[active].ot,m);next+=sizeof(*m);
}
/* C232: irregular red/orange flame hoops with a narrow hot yellow
 * streak and dark opening. Independent native polygon ribbons;
 * preserve the approximate centers and gameplay hazard state. */
static void wing_fire_arch(int x,int z){
 if(abs_i(player.z-z)>1300||!coarse_visible(x,z,230))return;
 Pos in[13],out[13],hot0[13],hot1[13];
 for(int i=0;i<=12;i++){
  int a=i*2048/12;
  int r=143+mul(12,isin(wing_flap*170+i*650))+mul(5,isin(wing_flap*260+i*1240));
  int inner=r-8-(i&1)*2,outer=r+13+mul(7,isin(wing_flap*250+i*1080));
  in[i]=(Pos){x+mul(inner,icos(a)),-mul(inner*2,isin(a)),z};
  out[i]=(Pos){x+mul(outer,icos(a)),-mul(outer*2,isin(a)),z+5};
  hot0[i]=(Pos){x+mul(r-2,icos(a)),-mul((r-2)*2,isin(a)),z-4};
  hot1[i]=(Pos){x+mul(r+3,icos(a)),-mul((r+3)*2,isin(a)),z-4};
 }
 uint16_t old=tpage;tpage=wing_page;int ot=texture_tint;
 for(int i=0;i<12;i++){
  int j=i+1;
  texture_tint=(i&1)?0xb16660:0xc16e68;
  f_texquad(in[i],in[j],out[i],out[j],64,127,127,64);
  quad(hot0[i],hot0[j],hot1[i],hot1[j],(i&1)?0xffb521:0xffe643);
 }
 texture_tint=ot;tpage=old;
}
/* C242: irregular warm bark and dark olive cut surface; hidden
 * geometry and original stump positions remain estimates. */
static void wing_stump(int x,int z){
 if(abs_i(z-player.z)>1300||!coarse_visible(x,z,160))return;
 Pos r[8],b[8],m[8];uint16_t old=tpage;tpage=wing_late_page;int ot=texture_tint;
 static const short radial[]={101,92,107,96,109,91,104,97};
 static const short height[]={92,91,89,95,96,90,94,92};
 static const unsigned upper[]={0x6b5146,0x44332b,0x332820,0x534135,0x4d3023,0x704d36,0x965e3b,0x8c6b50};
 static const unsigned lower[]={0x4c3b30,0x32271f,0x241d18,0x3c2b21,0x32231b,0x4e3527,0x63442e,0x68513b};
 for(int i=0;i<8;i++){int a=i*512;r[i]=(Pos){x+mul(96*radial[i]/100,icos(a)),-height[i],z+mul(96*radial[i]/100,isin(a))};b[i]=(Pos){x+mul(125*radial[(i+2)&7]/100,icos(a)),0,z+mul(125*radial[(i+2)&7]/100,isin(a))};m[i]=(Pos){x+mul(105*radial[(i+1)&7]/100,icos(a)),-31,z+mul(105*radial[(i+1)&7]/100,isin(a))};}
 for(int i=0;i<8;i++){
  int j=(i+1)&7;
  texture_tint=upper[i];
  f_texquad(r[i],r[j],m[i],m[j],0,64,31,101);
  texture_tint=lower[i];
  f_texquad(m[i],m[j],b[i],b[j],0,101,31,127);
  // UVs sample a native overhead cut surface rather than a flat tan ring.
  int a=i*512,c=j*512;texture_tint=(i&1)?0x82826c:0x9a9677;
  wing_lit_tri((Pos){x,-92,z},r[i],r[j],47,95,47+mul(15,icos(a)),95+mul(30,isin(a)),47+mul(15,icos(c)),95+mul(30,isin(c)),texture_tint,texture_tint,texture_tint);
 }
 texture_tint=ot;tpage=old;
}
/* C240: irregular lime-yellow warning plank, red uneven letters
 * and narrow leaning tan post. Existing placements are estimates. */
static void wing_danger(int x,int z){
 if(abs_i(player.z-z)>800||!coarse_visible(x,z,135))return;
 Pos a={x-8,0,z-7},b={x+8,0,z-7},c={x-8,0,z+7},d={x+8,0,z+7};
 Pos e={x-23,-145,z-6},f={x-7,-145,z-6},g={x-23,-145,z+7},h={x-7,-145,z+7};
 quad(a,b,e,f,0x927039);quad(a,c,e,g,0x6f5025);quad(b,d,f,h,0x5c421e);
 uint16_t old=tpage;tpage=wing_late_page;int ot=texture_tint;
 texture_tint=0x9b9b80;
 f_texquad((Pos){x-99,-203,z-8},(Pos){x+89,-226,z-9},(Pos){x-94,-111,z-8},(Pos){x+94,-136,z-9},64,0,127,63);
 texture_tint=ot;tpage=old;
}
/* C247: bright angular red heart above a small lime-green leafy
 * base to the rider's right. Position and hidden thickness are
 * estimates from footage, not recovered map or pickup semantics. */
static void wing_heart_draw(void){
 int x=294,z=6510,y=-100+mul(5,isin(wing_flap*120));
 // Source C248 no longer shows the heart after the passing shot;
 // suppress the visual after passing, without changing seen state or HP.
 if(player.z>z+120||player.z<z-920||!coarse_visible(x,z,110))return;
 static const short xx[]={0,-12,-30,-49,-55,-44,-23,0,24,46,54,46,27,10};
 static const short yy[]={-13,-34,-36,-24,-4,17,38,57,40,18,0,-22,-27,-20};
 Pos front[14],back[14];
 for(int i=0;i<14;i++){
  front[i]=(Pos){x+xx[i],y+yy[i],z-12};
  back[i]=(Pos){x+xx[i]*9/10,y+yy[i]*9/10,z+16};
 }
 for(int i=0;i<14;i++){
  int j=(i+1)%14;
  unsigned col=yy[i]<-10?0xff241c:0xed1010;
  tri((Pos){x,y+8,z-25},front[i],front[j],col);
  // The recorded chase view sees the front and left bevel, not
  // hidden back polygons. Retain the bevel only on the visible half.
  if(i<7)quad(front[i],front[j],back[i],back[j],0xc30e10);
 }
 // Independent low-poly bright green leaves below the red form.
 for(int i=0;i<5;i++){
  int a=i*819+160,b=a+380,c=a-380,r=62+(i&1)*10;
  Pos root={x,-5,z},left={x+mul(29,icos(b)),-13,z+mul(29,isin(b))};
  Pos right={x+mul(30,icos(c)),-11,z+mul(30,isin(c))},tip={x+mul(r,icos(a)),-5,z+mul(r,isin(a))};
  wa_gtri(root,left,tip,0x597c0e,0x99cc23,0xb7d831);
  wa_gtri(root,tip,right,0x6a8e14,0xa9d02b,0x6e9a1b);
 }
}
/* C249--251: deep red longitudinal ridges and changing orange/gold
 * cast near the fire opening. The phase and original lighting are
 * estimates; preserve all existing tunnel geometry and gameplay. */
/* Native FT4 for a planar interior floor segment, falling back to
 * the established clipped triangles at the near plane. */
static void wing_tunnel_floor_quad(Pos a,Pos b,Pos c,Pos d,int u0,int u1){
 int z0=depth(a),z1=depth(b),z2=depth(c),z3=depth(d);
 if(z0<104||z1<104||z2<104||z3<104){f_texquad(a,b,c,d,u0,0,u1,63);return;}
 short xy[8] __attribute__((aligned(4)));
 SVECTOR aa={a.x,a.y,a.z,0},bb={b.x,b.y,b.z,0},cc={c.x,c.y,c.z,0},dd={d.x,d.y,d.z,0};
 gte_ldv3(&aa,&bb,&cc);gte_rtpt();
 gte_stsxy0((uint32_t*)(xy+0));gte_stsxy1((uint32_t*)(xy+2));gte_stsxy2((uint32_t*)(xy+4));
 gte_ldv0(&dd);gte_rtps();gte_stsxy((uint32_t*)(xy+6));
 if((xy[0]<0&&xy[2]<0&&xy[4]<0&&xy[6]<0)||(xy[0]>=320&&xy[2]>=320&&xy[4]>=320&&xy[6]>=320)||(xy[1]<0&&xy[3]<0&&xy[5]<0&&xy[7]<0)||(xy[1]>=240&&xy[3]>=240&&xy[5]>=240&&xy[7]>=240))return;
 int z=(z0+z1+z2+z3)/32;if(z<=0||z>=OT_LEN)return;
 if(next+sizeof(POLY_FT4)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_FT4*p=(POLY_FT4*)next;setPolyFT4(p);setRGB0(p,texture_tint>>16,(texture_tint>>8)&255,texture_tint&255);
 setXY4(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5],xy[6],xy[7]);setUV4(p,u0,0,u1,0,u0,63,u1,63);
 p->tpage=tpage;p->clut=0;addPrim(db[active].ot+clamp(z+500,1,OT_LEN-1),p);next+=sizeof(*p);g_trace.polys++;
}
/* C249--251: irregular red/orange flame curtains around a dark
 * opening, with vertical yellow cores. Independent native cutout
 * texture and phase-estimated sway; no new collision or trigger. */
static void wing_tunnel_flame(int x,int z){
 if(abs_i(player.z-z)>1300||!coarse_visible(x,z,230))return;
 // Source exit cut shows no persistent curtain across the rider.
 // This visual taper is an estimate, not an original trigger.
 int after=clamp(player.z-z-40,0,200),rise=200-after;
 if(!rise)return;
 uint16_t old=tpage;tpage=wing_page;int ot=texture_tint;
 // Two thick, vertically rising, asymmetric side curtains.
 for(int side=-1;side<=1;side+=2){
  int phase=mul(16,isin(wing_flap*170+side*622));
  int inner=x+side*(76+phase/4+after/5),outer=x+side*(174+after/8);
  int off=mul(8,isin(wing_flap*270+side*991));
  texture_tint=0xb6a190;
  f_texquad((Pos){inner+off,(-283-phase)*rise/200,z},(Pos){outer+off,(-314+phase)*rise/200,z},(Pos){inner,0,z},(Pos){outer,0,z},64,64,127,127);
  texture_tint=0xbe9b82;
  int mid=x+side*(126+after/6);
  f_texquad((Pos){inner-4,(-240+phase)*rise/200,z-9},(Pos){mid+off,(-278-phase)*rise/200,z-9},(Pos){inner+4,-4,z-9},(Pos){mid,-4,z-9},64,64,127,127);
 }
 // Rounded irregular upper opening. Use the same vertical tongues
 // but omit the bright last rows so no straight solid yellow crossbar.
 static const short xx[]={-174,-112,0,110,174},yy[]={-219,-285,-311,-278,-219};
 texture_tint=0xb69b87;
 int h=mul(10,isin(wing_flap*220));
 if(after<70)for(int i=0;i<4;i++){
  int x0=x+xx[i],x1=x+xx[i+1],y0=yy[i],y1=yy[i+1];
  f_texquad((Pos){x0,-45+y0+h,z+5},(Pos){x1,-57+y1-h,z+5},(Pos){x0,y0,z+5},(Pos){x1,y1,z+5},64,64,127,117);
 }
 texture_tint=0xb49b7e;
 if(after<70){
  // The bright lower strip represents light/fire on the floor, not a
  // second occluding wall across the actor's boots.
  ground_pass=1;
  f_texquad((Pos){x-154,-2,z-28},(Pos){x+154,-2,z-28},(Pos){x-154,-2,z+35},(Pos){x+154,-2,z+35},64,100,127,127);
  ground_pass=0;
 }
 texture_tint=ot;tpage=old;
}
static void wing_tunnel_draw(void){
 if(player.z<6100||player.z>7850)return;
 uint16_t old=tpage;tpage=wing_late_page;
 // Cache three local tints per longitudinal strip. The baked texture
 // carries most of the fine shading; no per-facet light calculation.
 // Source C249 is very dark, C250 red, and C251 has a broad
 // amber/gold cast from the visible flame. Approximate a local native
 // light transition while keeping the route and geometry unchanged.
 int entry=clamp(player.z-6860,0,230),warm=clamp(player.z-7150,0,180);
 int warm_add=clamp(player.z-7080,0,70)*13/70+warm*115/180;
 static const unsigned char glowR[]={68,91,110,94,77},glowG[]={13,22,29,25,17},glowB[]={31,38,47,39,33};
 for(int z=6750,strip=0;z<7450;z+=140,strip++){
  int near=clamp(380-abs_i(player.z-z-70),0,380);
  int rr=clamp(((glowR[strip]+((near*94)>>9))*(48+entry*76/230))/128-warm/10,1,230);
  int gg=clamp(glowG[strip]+warm_add,1,225),bb=glowB[strip];
  unsigned low=(rr<<16)|(gg<<8)|bb;
  unsigned top=(rr<<16)|(clamp(gg+22,1,250)<<8)|bb;
  unsigned right=(((rr*3)>>2)<<16)|(((gg*3)>>2)<<8)|bb;
  // C249--251: enclosed irregular trunk-like cross section. Adjacent
  // strips/facets share identical vertices (no gaps between radii).
  // Lowered roof and tessellated floor are visual approximations only.
  static const short rx[]={440,386,220,0,-224,-384,-448,-390,-230,-7,223,389};
  static const short ry[]={-239,-115,-12,12,-10,-109,-235,-322,-366,-399,-374,-320};
  // Wing camera always uses zero yaw and default focal length.
  // Compute the exact old coarse_visible depth and bound once per strip.
  int dd=depth((Pos){0,0,z+70}),bound=(dd+260)*3/4+260;
  for(int i=0;i<12;i++){
   int j=(i+1)%12;
   Pos p={rx[i],ry[i],z},q={rx[j],ry[j],z};
   Pos u={p.x,p.y,z+140},v={q.x,q.y,z+140};
   // Dedicated floor already covers the two bottom facets. Avoid
   // drawing non-ground surface triangles over the rider boots.
   if((p.y>-20&&q.y>-20)||dd+260<=104||abs_i((p.x+q.x)/2+view.t[0])>=bound)continue;
   texture_tint=(i>=6)?top:(i<3?right:low);
   f_texquad(p,q,u,v,0,0,63,63);
  }
  {ground_pass=1;
   // The later source has an uneven warm pool across the floor.
   // Preserve the earlier red phase and tint only the two existing halves.
   unsigned fl=(clamp(rr*(256-warm/2)/256,1,255)<<16)|(clamp(gg*(256-warm/2)/256,1,255)<<8)|bb;
   unsigned fr=(clamp(rr*(256+warm/2)/256,1,255)<<16)|(clamp(gg*(256+warm)/256,1,255)<<8)|bb;
   for(int c=0;c<2;c++){
    texture_tint=c?fr:fl;
    int x=-440+c*440,u=c*32;
    wing_tunnel_floor_quad((Pos){x,-1,z},(Pos){x+440,-1,z},(Pos){x,-1,z+140},(Pos){x+440,-1,z+140},u,u+31);
   }
   ground_pass=0;}
 }
 texture_tint=0;tpage=old;
 wing_tunnel_flame(0,7160);
}
/* C208: billowing warm dust over the brown woodland strip;
 * C211: the plume takes a green cast. Independently authored soft
 * STP cutout puffs with native average semitransparency. These
 * are visual effects only, not recovered particles or emit logic. */
static void wing_smoke_quad(Pos a,Pos b,Pos c,Pos d,unsigned col,int page,int flip){
 int z0=depth(a),z1=depth(b),z2=depth(c),z3=depth(d);
 if(z0<104||z1<104||z2<104||z3<104)return;
 short xy[8] __attribute__((aligned(4)));
 SVECTOR aa={a.x,a.y,a.z,0},bb={b.x,b.y,b.z,0},cc={c.x,c.y,c.z,0},dd={d.x,d.y,d.z,0};
 gte_ldv3(&aa,&bb,&cc);gte_rtpt();
 gte_stsxy0((uint32_t*)(xy+0));gte_stsxy1((uint32_t*)(xy+2));gte_stsxy2((uint32_t*)(xy+4));
 gte_ldv0(&dd);gte_rtps();gte_stsxy((uint32_t*)(xy+6));
 if((xy[0]<0&&xy[2]<0&&xy[4]<0&&xy[6]<0)||(xy[0]>=320&&xy[2]>=320&&xy[4]>=320&&xy[6]>=320)||(xy[1]<0&&xy[3]<0&&xy[5]<0&&xy[7]<0)||(xy[1]>=240&&xy[3]>=240&&xy[5]>=240&&xy[7]>=240))return;
 int z=(z0+z1+z2+z3)/32;if(z<=0||z>=OT_LEN)return;
 if(next+sizeof(POLY_FT4)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_FT4*p=(POLY_FT4*)next;setPolyFT4(p);setSemiTrans(p,1);
 setRGB0(p,col>>16,(col>>8)&255,col&255);
 setXY4(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5],xy[6],xy[7]);int u0=(flip&1)?63:0,u1=63-u0,v0=(flip&2)?191:128,v1=319-v0;
 setUV4(p,u0,v0,u1,v0,u0,v1,u1,v1);
 p->tpage=page;p->clut=0;addPrim(db[active].ot+z,p);next+=sizeof(*p);g_trace.polys++;
}
static __attribute__((noinline)) void wing_smoke_draw(void){
 int page=getTPage(2,0,896,256),phase=wing_flap%9;
 int blend=clamp(player.z-640,0,140)*clamp(2640-player.z,0,140)/140;
 for(int i=0;i<6;i++){
  int age=i*7+phase,z=player.z-50-age*7;
  int x=player.x+((i&1)?1:-1)*(8+age/3)+mul(24+age/2,isin(wing_flap*90+i*800));
  int green=clamp(z-1150,0,500)*clamp(2130-z,0,260)/260;
  int r=(29+age*8/5)*(84+green*10/500)/100,h=(45+age*7/5)*(80+green*5/500)/100;
  r=22+(r-22)*blend/140;h=35+(h-35)*blend/140;
  int rr=138-green*108/500,gg=126-green*19/500,bb=51-green*23/500;
  int fade=clamp(250-age*2,110,250)*(75+blend)/215;
  unsigned col=tint((rr<<16)|(gg<<8)|bb,fade);
  wing_smoke_quad((Pos){x-r,-h*2,z},(Pos){x+r,-h*2,z},(Pos){x-r,-5,z},(Pos){x+r,-5,z},col,page,i&3);
 }
}
static void wing_dust_draw(void){
 if(wing_tutorial||wing_finish||player.z<250)return;
 if(player.z>=640&&player.z<2640){wing_smoke_draw();return;}
 uint16_t old=tpage;tpage=wing_dust_page;texture_tint=0x75b1a1;
 for(int i=0;i<4;i++){int z=player.z-55-i*65-((int)wing_flap%9)*6,x=player.x+mul(22,isin(wing_flap*90+i*800)),r=30+i*9,h=30+i*7;
  f_texquad((Pos){x-r,-h*2,z},(Pos){x+r,-h*2,z},(Pos){x-r,-5,z},(Pos){x+r,-5,z},0,0,63,63);}
 texture_tint=0;tpage=old;
}
/* C248: broad golden circular ground motif just before the tunnel.
 * Its exact geometry/lighting and identity are unknown. Render a
 * source-guided floor patch, not a new collision height or trigger. */
static void wing_gold_floor_draw(void){
 if(player.z<6480||player.z>=6820||!coarse_visible(0,6490,560))return;
 int phase=clamp(170-abs_i(player.z-6650),0,170),light=phase*145/170;
 if(light<=0)return;
 uint16_t old=tpage;tpage=wing_gold_floor_page;int ot=texture_tint;
 texture_tint=(clamp(light,1,160)<<16)|(clamp(light,1,160)<<8)|clamp(light*3/4,1,128);
 // Four flat quadrants with cutout corners: preserve the actual ground
 // and avoid a high-cost fan or an invented raised collision surface.
 ground_pass=2;
 for(int j=0;j<2;j++)for(int i=0;i<2;i++){
  int x=-560+i*560,z=6200+j*290,u=i*32,v=j*32;
  f_texquad((Pos){x,-2,z},(Pos){x+560,-2,z},(Pos){x,-2,z+290},(Pos){x+560,-2,z+290},u,v,u+31,v+31);
 }
 ground_pass=0;texture_tint=ot;tpage=old;
}
/* C242/C242.25: small bent orange stalk with a broad flat green
 * crown to the rider's right. Position and hidden geometry are
 * estimates; no independent collision or pickup semantics assigned. */
static void wing_sapling_draw(void){
 int x=415,z=6150;
 if(player.z<z-700||player.z>z+80||!coarse_visible(x,z,150))return;
 Pos a={x-27,0,z-15},b={x+27,0,z+10},c={x+16,-156,z+2},d={x+54,-156,z+24};
 Pos e={x+14,-286,z+9},f={x+40,-286,z+24};
 quad(a,b,c,d,0xc95713);quad(c,d,e,f,0xb94a14);
 tri((Pos){x+26,-143,z},(Pos){x+100,-205,z+8},(Pos){x+62,-127,z+12},0xa84b19);
 Pos rim[6];for(int i=0;i<6;i++){int a=i*4096/6;rim[i]=(Pos){x+25+mul(108+(i&1)*7,icos(a)),-286-mul(65,isin(a)),z+20+mul(79,isin(a))};}
 uint16_t old=tpage;tpage=wing_page;int ot=texture_tint;
 texture_tint=0x49b04c;
 for(int k=0;k<6;k++){int n=(k+1)%6,a=k*4096/6,b=n*4096/6;ttri((Pos){x+25,-306,z+20},rim[k],rim[n],31,31,31+mul(30,icos(a)),31+mul(30,isin(a)),31+mul(30,icos(b)),31+mul(30,isin(b)));}
 texture_tint=ot;tpage=old;
}
/* C237--243: broad faceted gold forms with bright shoulder
 * and amber core, tapering to a low point. Existing pickup centers
 * and interaction radii remain untouched; exact source size unknown. */
static void wing_crystal_draw(int x,int y,int z,int ang){
 Pos p[5],q[5],top={x,y-52,z},tip={x,y+62,z};
 for(int i=0;i<5;i++){int a=ang+i*4096/5;p[i]=(Pos){x+mul(42,icos(a)),y-29,z+mul(42,isin(a))};q[i]=(Pos){x+mul(29,icos(a+125)),y+15,z+mul(29,isin(a+125))};}
 for(int i=0;i<5;i++){
  int j=(i+1)%5;int l=175+mul(60,icos(ang+i*4096/5-450));
  tri(top,p[i],p[j],tint(0xffdf39,220+i*6));
  wa_gtri(p[i],p[j],q[i],0xffda28,0xffed56,tint(0xd58e11,l));
  wa_gtri(p[j],q[j],q[i],0xffed56,tint(0xf6bf22,l),tint(0xd58e11,l));
  tri(tip,q[j],q[i],tint(0xe4ad19,190+i*11));
 }
}
static void wing_late_draw(void){
 if(player.z<2650)return;
 wing_gold_floor_draw();
 wing_fire_arch(-180,3800);wing_fire_arch(180,5200);wing_stump(0,4400);wing_stump(-170,6000);wing_sapling_draw();
 wing_danger(325,4050);wing_danger(-330,6390);wing_heart_draw();
 for(int i=0;i<WING_GEMS;i++)if(!(wing_gems&(1u<<i))&&abs_i(player.z-wing_gz[i])<1400&&coarse_visible(wing_gx[i],wing_gz[i],90))
  wing_crystal_draw(wing_gx[i],-100+mul(7,isin(wing_flap*103+i*300)),wing_gz[i],wing_flap*60+i*400);
 if(wing_gem_flash)moon_sparks(wing_gx[wing_gem_last],-100,wing_gz[wing_gem_last],wing_gem_flash);
 wing_tunnel_draw();
}
static void wing_fade_draw(void){
 int n=clamp(1+((int)wing_end_tick-12)/7,1,3);
 if(next+n*sizeof(TILE)+sizeof(DR_TPAGE)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 for(int i=0;i<n;i++){TILE*p=(TILE*)next;setTile(p);setRGB0(p,0,0,0);setXY0(p,0,0);setWH(p,320,240);setSemiTrans(p,1);addPrim(db[active].ot,p);next+=sizeof(*p);}
 DR_TPAGE*m=(DR_TPAGE*)next;setDrawTPage(m,0,1,getTPage(0,0,0,0));addPrim(db[active].ot,m);next+=sizeof(*m);
}
static void wing_render(void){
 setRGB0(&db[active].draw,0,0,0);if(wing_finish&&wing_end_tick>=34)return;if(wing_finish&&wing_end_tick>=12)wing_fade_draw();wing_floor_draw();
 for(int i=0;i<(int)(sizeof wing_trees/sizeof wing_trees[0]);i++)wing_tree_draw(wing_trees[i]);
 wing_obstacle_draw();wing_late_draw();wing_dust_draw();wing_rider_draw();wing_lead_draw();
 if(wing_hits&&day_hurt_timer)moon_sparks(player.x,-100,player.z,clamp(day_hurt_timer,1,24));
 day_health_hud();wing_tutorial_draw();
}
