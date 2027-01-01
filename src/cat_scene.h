/*
 * C 6/Level1/Area2, first local cat-form patch (293.2s).
 * Ground outline from C; gem bases and trunk extents approximate.
 * Body silhouette from C 292–302 and B 103–129/246s.
 * A bounded local recreation, not full area.
 */
#include "cat_textures.h"
#include "cat_tail_texture.h"
#include "cat_crown_texture.h"
#include "cat_bark_texture.h"
static void pond_reset(void);static void pond_load(void);static int pond_solid(int x,int z);
static void witch_reset(void);static void witch_load(void);static int witch_solid(int x,int z);
static uint16_t catpage,catground2page,catnestpage,catbarkpage;
enum {CAT_NEST_LENGTH=510};
static unsigned cat_gems,cat_pickups,cat_flips;
static int cat_burst,cat_last_gem,cat_cs,cat_sn,cat_cp,cat_sp;
/* Render-only origin flag; never consulted by movement or collision. */
static int cat_raised_pond_air;
enum {CAT_EARLY_CRYSTALS=17,CAT_CRYSTAL_COUNT=20};
static const short cat_crystals[CAT_CRYSTAL_COUNT][2]={{-542,889},{-101,1099},{31,1576},{352,1048},{836,889},{40,2700},{370,3540},{150,4100},{260,4800},{130,5260},{0,5750},{-1740,5950},{-2230,5950},{-3090,5950},{-3500,5950},{-3900,5950},{-4250,5950},
 /* C445.5–450.5: three simultaneously visible floating yellow shapes.
  * Local estimated sites, not recovered coordinates or pickup script. */
 {-5780,6100},{-6200,6350},{-6500,6650}};
static const Trunk cat_trunks[]={{-700,848,96,1420},{1161,1361,220,1480},{-1060,380,195,1470},{1270,-20,230,1570},{-900,1570,135,1450},{-320,2050,180,1560},{500,2140,190,1520},{1330,2020,140,1510},{-1390,1700,170,1490},{-1060,2720,160,1560},{810,2760,135,1500},{-750,3470,210,1650},{1000,3750,200,1650},{-190,4170,180,1580},{740,4430,195,1600}};
enum {CAT_NTRUNKS=sizeof cat_trunks/sizeof cat_trunks[0]};
static Pos cat_trunk_mesh[CAT_NTRUNKS][5][8];
static uint32_t cat_trunk_tint[CAT_NTRUNKS][4][8];
static const short cat_trunk_nx[8]={4096,1697,-1697,-4096,-4096,-1697,1697,4096},
                   cat_trunk_nz[8]={1697,4096,4096,1697,-1697,-4096,-4096,-1697};
static void cat_init(void){
 catpage=getTPage(2,0,896,0);catground2page=getTPage(2,0,896,256);catnestpage=getTPage(2,0,896,0);
 catbarkpage=getTPage(2,0,704,0);
 static const short cs[8]={4096,2896,0,-2896,-4096,-2896,0,2896},sn[8]={0,2896,4096,2896,0,-2896,-4096,-2896};
 static const short heights[5]={0,512,1365,2731,4096},bends[5]={0,256,1024,2458,4096};
 static const short radii[5]={4096,3970,3690,3277,2867};
 static const short green[4]={32,24,11,5};
 for(int n=0;n<CAT_NTRUNKS;n++){Trunk t=cat_trunks[n];
  // The source's trunks flare at their feet and curve away above them.
  // Collision radii stay at the earlier measured center/extent.
  int bx=(t.x<0?-1:1)*t.r*(n==1?3:2)/4,bz=((n&1)?-1:1)*t.r/3;
  for(int j=0;j<5;j++)for(int i=0;i<8;i++){
   int h=mul(heights[j],t.h),v=j==0?t.r+24:mul(t.r,radii[j]);
   int variation=((i*7+n*11)%9)-4;
   v+=v*variation/48;
   if(j==0)v=clamp(v,t.r-4,t.r+35);
   int cx=t.x+mul(bx,bends[j]),cz=t.z+mul(bz,bends[j]);
   cat_trunk_mesh[n][j][i]=(Pos){cx+mul(v,cs[i]),-h,cz+mul(v,sn[i])};
  }
  int dx=70-t.x,dz=940-t.z,den=abs_i(dx)+abs_i(dz);
  int near=clamp((2000-clamp(den-t.r*2,0,2000))*4096/2000,0,4096);
  for(int j=0;j<4;j++)for(int i=0;i<8;i++){
   int facing=den?(cat_trunk_nx[i]*dx+cat_trunk_nz[i]*dz)/den:4096;
   int shadow=clamp(-facing,0,4096);facing=clamp(facing,0,4096);
   int light=mul(near,facing);
   // C293.4: left trunk remains in shade, right inner base receives green light.
   // C296–297: obscured faces retain cold blue bark ridges, not a pure black pole.
   if(n==0)light=light*3/5;
   int rr=2+mul(5,light),gg=4+mul(green[j],light),bb=14+j*2+mul(20,shadow)-mul(7,light);
   if(n==0&&j==0)gg+=6;
   if(n==1)gg+=j==0?18:j==1?14:j==2?5:0;
   cat_trunk_tint[n][j][i]=(rr<<16)|(gg<<8)|bb;
  }
 }
}
static void cat_reset(void){
 cat_gems=cat_pickups=cat_flips=0;cat_nest_tick=cat_nest_seen=cat_nest_returns=0;cat_burst=0;cat_last_gem=0;witch_reset();pond_reset();
 player=(Pos){0,0,-173};vy=0;grounded=1;alice_heading=0;yaw=0;closeup=0;alice_motion=0;jump_age=0;cat_raised_pond_air=0;
}
/* The day scene reuses the same VRAM words. Restore all cat materials
 * on every entry, not only once at system boot. */
static void cat_load_model(void){
 RECT r={896,64,64,64},q={896,128,64,64},t={960,192,64,64},c={960,128,64,32};
 DrawSync(0);LoadImage(&r,(const uint32_t*)cat_body_tex);DrawSync(0);
 LoadImage(&q,(const uint32_t*)cat_face_tex);DrawSync(0);
 dialog_upload(&t,(PackedTexture)PACKED_TEXTURE(cat_tail_tex_rle));
 dialog_upload(&c,(PackedTexture)PACKED_TEXTURE(cat_crown_tex_rle));
}
static void cat_load_ground(void){
 cat_load_model();forest_reload_shared();
 RECT bark={704,64,64,64};dialog_upload(&bark,(PackedTexture)PACKED_TEXTURE(cat_bark_tex_rle));
 RECT r={640,256,256,256},s={896,256,128,256},n={896,192,64,64},c={640,128,256,40};DrawSync(0);LoadImage(&r,(const uint32_t*)cat_ground_tex);DrawSync(0);LoadImage(&s,(const uint32_t*)cat_ground2_tex);DrawSync(0);LoadImage(&n,(const uint32_t*)cat_nest_tex);DrawSync(0);LoadImage(&c,(const uint32_t*)cat_caption_tex);DrawSync(0);witch_load();pond_load();
}
/* Known local rendered floor union:
 * [-1536,1536] x [-768,5376] forest, [-2304,1536] x [5376,7872]
 * witch clearing and [-8064,-2304] x [4032,7872] side route/pond.
 * Retain a supported 112-unit paw square even at the concave join.
 * This is a conservative boundary of the recreated geometry, not an
 * inferred original invisible wall. Applies to movement on ground/air. */
static int cat_floor_supported(int x,int z){
 const int r=112;
 int lx=x-r,hx=x+r,lz=z-r,hz=z+r;
 if(lz<-768||hz>7872||lx<-8064||hx>1536)return 0;
 if(lz>=5376)return 1;
 if(lx>=-1536)return 1;
 return lz>=4032&&hx<=-2304;
}
static int cat_solid(int x,int z){
 if(!cat_floor_supported(x,z))return 1;
 for(int i=0;i<CAT_NTRUNKS;i++){int dx=x-cat_trunks[i].x,dz=z-cat_trunks[i].z,r=cat_trunks[i].r+38;
  if(dx*dx+dz*dz<r*r)return 1;
 }
 return witch_solid(x,z)||pond_solid(x,z);
}
static void cat_collect(void){
 if(cat_burst>0)cat_burst--;
 int hx=player.x+mul(70,isin(alice_heading)),hz=player.z+mul(70,icos(alice_heading));
 for(int i=0;i<CAT_CRYSTAL_COUNT;i++){if(cat_gems&(1u<<i))continue;
  int dx=hx-cat_crystals[i][0],dz=hz-cat_crystals[i][1];
  if(dx*dx+dz*dz<145*145&&player.y>-260){
   cat_gems|=1u<<i;cat_pickups++;cat_burst=18;cat_last_gem=i;
   // C cuts to nest as the cat approaches this next gem (306.5–307s).
   // Collection is a provisional trigger, not a recovered script.
   if(i==5&&!cat_nest_seen){cat_nest_seen=1;cat_nest_tick=1;cat_nest_start=(unsigned)VSync(-1);}
  }
 }
}
/* Reject a ground block only when its whole camera-space square is
 * beyond a vertical viewport plane. Margin accounts for integer GTE
 * rounding; visible triangle order and tessellation are unchanged. */
static int cat_ground_top_bound,cat_ground_bottom_bound;
static int cat_ground_visible(int x,int z){
 int d=depth((Pos){x,0,z});
 int v=((view.m[1][0]*x+view.m[1][2]*z)>>12)+view.t[1];
 if(camera_focal*v+120*d+cat_ground_top_bound < -1024)return 0;
 if(camera_focal*v-120*d-cat_ground_bottom_bound > 1024)return 0;
 return 1;
}
static void cat_ground_draw(void){
 // Axis-aligned 384x384 blocks: exact maximum plane variation at corners.
 cat_ground_top_bound=((abs_i(camera_focal*view.m[1][0]+120*view.m[2][0])+abs_i(camera_focal*view.m[1][2]+120*view.m[2][2]))*192)>>12;
 cat_ground_bottom_bound=((abs_i(camera_focal*view.m[1][0]-120*view.m[2][0])+abs_i(camera_focal*view.m[1][2]-120*view.m[2][2]))*192)>>12;
 // The last old floor corner z5376 is behind the wide camera's
 // near plane; skip both invisible floor grids during this shot.
 if(witch_main_dialog())return;
 uint16_t old=tpage;tpage=groundpage;ground_pass=1;
 for(int iz=0;iz<16;iz+=2)for(int ix=0;ix<16;ix+=2){
  int x=-1536+ix*192,z=-768+iz*192,w=384;
  if(abs_i(z+192-player.z)>1850||abs_i(x+192-player.x)>1850||!coarse_visible(x+192,z+192,384)||!cat_ground_visible(x+192,z+192))continue;
  if(abs_i(x+192-player.x)<760&&abs_i(z+192-player.z)<920){
   for(int a=0;a<2;a++)for(int b=0;b<2;b++){int xx=x+a*192,zz=z+b*192;
    f_texquad((Pos){xx,0,zz},(Pos){xx+192,0,zz},(Pos){xx,0,zz+192},(Pos){xx+192,0,zz+192},(ix+a)*16,(iz+b)*16,(ix+a+1)*16-1,(iz+b+1)*16-1);
   }
  }else f_texquad((Pos){x,0,z},(Pos){x+w,0,z},(Pos){x,0,z+w},(Pos){x+w,0,z+w},ix*16,iz*16,(ix+2)*16-1,(iz+2)*16-1);
 }
 // Adjacent independent local estimates of the two next visible clearings.
 tpage=catground2page;
 if(player.z>1300)for(int iz=0;iz<16;iz+=2)for(int ix=0;ix<16;ix+=2){
  int x=-1536+ix*192,z=2304+iz*192,w=384;
  if(abs_i(z+192-player.z)>1850||abs_i(x+192-player.x)>1850||!coarse_visible(x+192,z+192,384)||!cat_ground_visible(x+192,z+192))continue;
  if(abs_i(x+192-player.x)<760&&abs_i(z+192-player.z)<920){
   for(int a=0;a<2;a++)for(int b=0;b<2;b++){int xx=x+a*192,zz=z+b*192;
    f_texquad((Pos){xx,0,zz},(Pos){xx+192,0,zz},(Pos){xx,0,zz+192},(Pos){xx+192,0,zz+192},(ix+a)*8,(iz+b)*16,(ix+a+1)*8-1,(iz+b+1)*16-1);
   }
  }else f_texquad((Pos){x,0,z},(Pos){x+w,0,z},(Pos){x,0,z+w},(Pos){x+w,0,z+w},ix*8,iz*16,(ix+2)*8-1,(iz+2)*16-1);
 }
 ground_pass=0;tpage=old;
}
static void cat_wood(int n){
 Trunk t=cat_trunks[n];if(abs_i(t.z-player.z)>1900||abs_i(t.x-player.x)>1900||!coarse_visible(t.x,t.z,t.r*2))return;
 Pos (*r)[8]=cat_trunk_mesh[n];uint16_t old=tpage;tpage=catbarkpage;cull_back=1;
 int ex=camera_eye.x-t.x,ez=camera_eye.z-t.z;
 int oldtint=texture_tint;static const short vv[5]={127,112,96,80,64};
 for(int j=0;j<4;j++)for(int i=0;i<8;i++){
  int k=(i+1)&7;
  // A small angular margin keeps bent silhouettes from losing side faces.
  if(ex*cat_trunk_nx[i]+ez*cat_trunk_nz[i]<-(abs_i(ex)+abs_i(ez))*512&&ex*ex+ez*ez>t.r*t.r*3)continue;
  if(depth(r[j][i])<70&&depth(r[j][k])<70)continue;
  texture_tint=cat_trunk_tint[n][j][i];
  f_texquad(r[j+1][i],r[j+1][k],r[j][i],r[j][k],i*8,vv[j+1],i*8+7,vv[j]);
 }
 texture_tint=oldtint;cull_back=0;tpage=old;
 // Low asymmetric buttress leaves the existing collision cylinder intact.
 // Two faces for the two prominent first-clearing trunks, four
 // single broad root faces for the other local trunks.
 for(int i=0;i<4;i++){
  int idx=(i*2+(n&1))&7,a=idx*512;
  int reach=t.r*3/2+((i+n)%3)*12;
  Pos p={t.x+mul(reach,icos(a)),0,t.z+mul(reach,isin(a))};
  Pos ridge={r[0][idx].x,-clamp(t.r/2,32,95),r[0][idx].z};
  unsigned color=cat_trunk_tint[n][0][idx],g=(color>>8)&255;
  unsigned col=0x020006|((g/2+3)<<8);
  tri(p,r[0][(idx+7)&7],ridge,col);
  if(n<2)tri(p,ridge,r[0][(idx+1)&7],col+0x000402);
 }
}
static const short cat_edge[][2]={{-614,1328},{-471,1615},{-170,1656},{191,1656},{469,1394},{611,1125},{594,910},{417,718},{217,606},{25,576},{-158,652},{-360,809},{-495,1000}};
static const short cat_edge2[][2]={{-470,2640},{-230,2490},{85,2450},{450,2540},{620,2820},{470,3010},{170,3100},{-140,3080},{-420,2930}};
static const short cat_edge3[][2]={{90,3370},{300,3290},{540,3320},{700,3480},{640,3650},{390,3730},{120,3650},{-80,3510}};
static void cat_grass_border(const short edge[][2],int count){
 for(int i=0;i<count;i++){int k=(i+1)%count,dx=edge[k][0]-edge[i][0],dz=edge[k][1]-edge[i][1],den=abs_i(dx)+abs_i(dz),n=den/90+1;
  int tx=0,tz=0,nx=0,nz=0;
  if(edge==cat_edge&&den){tx=dx*15/den;tz=dz*15/den;nx=-dz*31/den;nz=dx*31/den;}
  for(int j=0;j<n;j++){int x=edge[i][0]+dx*j/n,z=edge[i][1]+dz*j/n;if(!coarse_visible(x,z,38)||abs_i(z-player.z)>1600)continue;
   if(edge==cat_edge){
    // Retain two triangles per clump, lean out of the measured stone
    // contour with varied leaf heights and light. Later patches unchanged.
    int variation=(i*17+j*11)&15,lean=(j&1)?1:-1;
    unsigned dark=(i+j)%3==0?0x204510:0x19370b;
    unsigned tip=(i+j)%4==0?0x6d7219:0x446813;
    tri((Pos){x-tx,0,z-tz},(Pos){x+tx,0,z+tz},(Pos){x+nx+lean*tx,-21-variation,z+nz+lean*tz},dark);
    tri((Pos){x-tx/2,0,z-tz/2},(Pos){x+tx/2+nx/4,0,z+tz/2+nz/4},(Pos){x+nx+tx,-15-variation/2,z+nz+tz},tip);
   }else{
    tri((Pos){x-12,0,z},(Pos){x+12,0,z+4},(Pos){x-22,-34,z-14},0x344505);
    tri((Pos){x-7,0,z-3},(Pos){x+10,0,z+10},(Pos){x+21,-28,z+18},0x596011);
   }
  }
 }
}
static void cat_grass(void){if(witch_main_dialog())return;cat_grass_border(cat_edge,13);if(player.z>1300){cat_grass_border(cat_edge2,9);cat_grass_border(cat_edge3,8);}}
static int cat_model_fast;
static Pos cat_local(Pos p){
 int dy=p.y+72,z=p.z;
 int yy=mul(cat_cp,dy)-mul(cat_sp,z)-72,zz=mul(cat_sp,dy)+mul(cat_cp,z);
 return (Pos){player.x+mul(cat_cs,p.x)+mul(cat_sn,zz),player.y+yy,player.z-mul(cat_sn,p.x)+mul(cat_cs,zz)};
}
static void cat_tri(Pos a,Pos b,Pos c,unsigned rgb){
 a=cat_local(a);b=cat_local(b);c=cat_local(c);
 if(cat_model_fast)tri_raw(a,b,c,rgb);else tri(a,b,c,rgb);
}
static void cat_ttri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2){
 a=cat_local(a);b=cat_local(b);c=cat_local(c);
 if(cat_model_fast)ttri_raw(a,b,c,u0,v0,u1,v1,u2,v2);else ttri(a,b,c,u0,v0,u1,v1,u2,v2);
}
/* Compact C/J cranial assembly, wider cheeks over a shorter torso.
 * Keep its established relative eye, muzzle and UV geometry intact. */
/* Transform each shared head vertex once per pose. The exact fixed-point
 * arithmetic and triangle submission order are preserved. */
static Pos cat_head_world(Pos p){p.x=p.x*9/8;p.z-=55;return cat_local(p);}
static void cat_head_tri(Pos a,Pos b,Pos c,unsigned rgb){
 if(cat_model_fast)tri_raw(a,b,c,rgb);else tri(a,b,c,rgb);
}
static void cat_head_ttri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2){
 if(cat_model_fast)ttri_raw(a,b,c,u0,v0,u1,v1,u2,v2);else ttri(a,b,c,u0,v0,u1,v1,u2,v2);
}
static void cat_ear_tri(int side,Pos a,Pos b,Pos c,unsigned rgb){
 if(side>0)cat_head_tri(a,b,c,rgb);else cat_head_tri(a,c,b,rgb);
}
/* Only the red outer fold uses the neutral striped material. Preserve
 * the existing per-face red shading and the pale inner-ear geometry. */
static void cat_ear_ttri(int side,Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2,unsigned rgb){
 int saved=texture_tint;texture_tint=rgb;
 if(side>0)cat_head_ttri(a,b,c,u0,v0,u1,v1,u2,v2);
 else cat_head_ttri(a,c,b,u0,v0,u2,v2,u1,v1);
 texture_tint=saved;
}
static void cat_tquad(Pos a,Pos b,Pos c,Pos d,int u0,int v0,int u1,int v1){
 cat_ttri(a,b,c,u0,v0,u1,v0,u0,v1);cat_ttri(b,d,c,u1,v0,u1,v1,u0,v1);
}
/* Visual rig only: player root, collision shape and control state are unchanged.
 * C 375–381/460–470 and F 32/34: separate broad tail from small upright body.
 * Ring centers and hidden cross sections are inferred, not extracted geometry.
 */
static Pos cat_tail_joint(Pos p,int cp,int sp,int cy,int sy){
 int y=p.y+43,z=p.z-30;
 int yy=mul(cp,y)+mul(sp,z),zz=mul(cp,z)-mul(sp,y);
 return (Pos){mul(cy,p.x)+mul(sy,zz),yy-43,mul(cy,zz)-mul(sy,p.x)+30};
}
static void cat_draw(void){
 // All transformed model points are within a conservative 345 units
 // of the flip center; only bypass near clipping well outside that bound.
 cat_model_fast=depth((Pos){player.x,player.y-72,player.z})>=470;
 // Source C conversation uses a rear three-quarter foreground pose;
 // render-only orientation, never changing the held control heading.
 int draw_heading=witch_main_dialog()?(-96+mul(170,isin(g_trace.frames*69))):alice_heading;
 cat_cs=icos(draw_heading);cat_sn=isin(draw_heading);
 // The later C446.9–447.9 pond leap retains the elongated red/black
 // silhouette on a raised-platform leap with modest head-up/settling pitch, rather than a whole
 // revolution at mid-flight. This is a local visual pose calibration,
 // not a change to physics; ordinary forest/water-origin flips remain exact.
 int pond_air=!grounded&&cat_raised_pond_air;
 static const short pond_pitch[32]={
  0,64,128,192,246,288,310,304,285,256,216,174,128,85,40,0,
  -40,-80,-120,-155,-180,-200,-185,-155,-120,-80,-40,0,0,0,0,0};
 int age=clamp(jump_age,0,31);
 int angle=grounded?0:pond_air?pond_pitch[age]:(jump_age*178)&4095;
 cat_cp=icos(angle);cat_sp=isin(angle);
 static const short cs[8]={4096,2896,0,-2896,-4096,-2896,0,2896},sn[8]={0,2896,4096,2896,0,-2896,-4096,-2896};
 // Observed deep brush arch and low blunt end (C/J); angles/hidden profile inferred.
 static const short tz[7]={-240,-219,-174,-118,-56,-8,42};
 static const short tx[7]={20,53,85,79,51,29,17};
 static const short ty[7]={24,42,66,61,35,27,18};
 static const short tc[7]={-36,-63,-119,-137,-110,-59,-43};
 static const short bz[4]={26,48,70,91},bx[4]={23,32,28,17},by[4]={23,31,25,18},bc[4]={-40,-50,-67,-99};
 Pos tail[7][8],body[4][8];
 int idle=mul(45,isin(g_trace.frames*92)),gait=alice_motion?mul(77,isin(steps*190)):idle;
 int lift=cat_startle_timer?mul(780,isin((20-cat_startle_timer)*2048/20)):0;
 int sweep=cat_swipe_timer?mul(730,isin((16-cat_swipe_timer)*4096/16)):gait;
 if(pond_air)lift-=mul(148,isin(clamp(age,0,27)*2048/27));
 else if(!grounded)lift+=mul(112,isin(jump_age*180));
 int cp=icos(lift),sp=isin(lift),cy=icos(sweep),sy=isin(sweep);
 for(int j=0;j<7;j++){
  int flex=mul(gait/2,isin((6-j)*320)),bob=alice_motion?mul(5,isin(steps*230+j*300)):0;
  for(int i=0;i<8;i++){
  Pos p={flex+mul(tx[j],cs[i]),tc[j]+bob+mul(ty[j],sn[i]),tz[j]};
  tail[j][i]=cat_local(cat_tail_joint(p,cp,sp,cy,sy));
  }
 }
 for(int j=0;j<4;j++)for(int i=0;i<8;i++){
  body[j][i]=cat_local((Pos){mul(bx[j],cs[i]),bc[j]+mul(by[j],sn[i]),bz[j]});
 }
 // The fixed conversation is close to the tail, but its actual
 // transformed vertices stay beyond the near plane. Test them once
 // rather than repeating near-depth calculations for each triangle.
 if(witch_main_dialog()&&depth((Pos){player.x,player.y-72,player.z})>=320){
  int safe=1;
  for(int j=0;j<7;j++)for(int i=0;i<8;i++)if(depth(tail[j][i])<108)safe=0;
  for(int j=0;j<4;j++)for(int i=0;i<8;i++)if(depth(body[j][i])<108)safe=0;
  if(depth(cat_local(cat_tail_joint((Pos){0,-36,-246},cp,sp,cy,sy)))<108)safe=0;
  // Head and paws lie within 205 units of the flip center.
  if(safe)cat_model_fast=1;
 }
 #define CAT_MODEL_TTRI(...) do{if(cat_model_fast)ttri_raw(__VA_ARGS__);else ttri(__VA_ARGS__);}while(0)
 uint16_t old=tpage;tpage=catpage;cull_back=1;
 static const short tv[7]={192,198,210,226,240,249,255};
 for(int j=0;j<6;j++)for(int i=0;i<8;i++){
  int k=(i+1)&7,u=64+i*8,v=tv[j],uu=64+(i+1)*8-1,vv=tv[j+1];
  CAT_MODEL_TTRI(tail[j][i],tail[j+1][i],tail[j][k],u,v,u,vv,uu,v);
  CAT_MODEL_TTRI(tail[j][k],tail[j+1][i],tail[j+1][k],uu,v,u,vv,uu,vv);
 }
 for(int j=0;j<3;j++)for(int i=0;i<8;i++){
  int k=(i+1)&7,u=i*8,v=64+j*20,uu=(i+1)*8-1,vv=64+(j+1)*20-1;
  CAT_MODEL_TTRI(body[j][i],body[j+1][i],body[j][k],u,v,u,vv,uu,v);
  CAT_MODEL_TTRI(body[j][k],body[j+1][i],body[j+1][k],uu,v,u,vv,uu,vv);
 }
 // Closed tail tip and root. Body and tail overlap at retained root.
 Pos tip=cat_local(cat_tail_joint((Pos){0,-36,-246},cp,sp,cy,sy));
 // C447.6 rounded orange-red end above a narrow pale ventral edge.
 static const unsigned tip_color[8]={0xc94010,0xe5d6e1,0xdac6d5,0xa8320c,0x97270b,0xc13e10,0xe14a13,0xc83a0e};
 for(int i=0;i<8;i++){int k=(i+1)&7;tri(tip,tail[0][i],tail[0][k],tip_color[i]);}
 #undef CAT_MODEL_TTRI
 cull_back=0;
 // C 375–381/460–470; J 32–39 supplementary: broad cheek mask,
 // narrowed red crown, green eyes and projecting small tapered muzzle.
 // The three octagonal rings reconstruct a closed head rather than
 // a flat face pasted onto a rectangular block. Hidden back is inferred.
 static const short hy[3]={-153,-131,-104},hx[3]={26,39,29},
                    hz[3]={157,161,166},hr[3]={23,29,25};
 static const unsigned rear[4]={0xc63b13,0x76240c,0xa6290c,0xd94714};
 Pos head[3][8],headw[3][8];
 for(int j=0;j<3;j++)for(int i=0;i<8;i++){
  head[j][i]=(Pos){mul(hx[j],cs[i]),hy[j],hz[j]+mul(hr[j],sn[i])};
  headw[j][i]=cat_head_world(head[j][i]);
 }
 cull_back=1;
 for(int j=0;j<2;j++)for(int i=0;i<8;i++){
  int k=(i+1)&7;
  if(i<4){
   int u=63-i*16,uu=i==3?0:63-(i+1)*16,v=128+j*32,vv=j?191:160;
   cat_head_ttri(headw[j][i],headw[j][k],headw[j+1][i],u,v,uu,v,u,vv);
   cat_head_ttri(headw[j][k],headw[j+1][k],headw[j+1][i],uu,v,uu,vv,u,vv);
  }else{
   unsigned shade=rear[i-4];
   Pos a=head[j][i],b=head[j][k],c=head[j+1][i],d=head[j+1][k];
   Pos aw=headw[j][i],bw=headw[j][k],cw=headw[j+1][i],dw=headw[j+1][k];
   if(j==1&&(i==4||i==7)){
    // C460.75/462.00: the pale lateral mask reaches behind the eye.
    // Split the two existing lateral facets; retain the central red rear.
    int n=i==4?2:1;
    Pos p={a.x+(b.x-a.x)*n/3,a.y,a.z+(b.z-a.z)*n/3},
        q={(c.x+d.x)/2,c.y,(c.z+d.z)/2};
    Pos pw=cat_head_world(p),qw=cat_head_world(q);
    cat_head_tri(aw,pw,cw,i==4?0xdbe9e2:shade);
    cat_head_tri(pw,qw,cw,i==4?0xbdcbd4:shade);
    cat_head_tri(pw,bw,qw,i==7?0xdbe9e2:shade);
    cat_head_tri(bw,dw,qw,i==7?0xbdcbd4:shade);
   }else if(j==0&&(i==4||i==7)){
    // C461.00 lateral crown: dark tapered bars, central rear still red.
    // Reuse the same four vertices, winding, order and native geometry.
    int u=i==4?64:80,uu=u+15;
    cat_head_ttri(aw,bw,cw,u,128,uu,128,u,159);
    cat_head_ttri(bw,dw,cw,uu,128,uu,159,u,159);
   }else{
    cat_head_tri(aw,bw,cw,shade);
    cat_head_tri(bw,dw,cw,shade);
   }
  }
 }
 Pos topw=cat_head_world((Pos){0,-156,157}),bottomw=cat_head_world((Pos){0,-101,166});
 for(int i=0;i<8;i++){
  int k=(i+1)&7;
  cat_head_tri(topw,headw[0][k],headw[0][i],i&1?0xbf3210:0xe24316);
  cat_head_tri(bottomw,headw[2][i],headw[2][k],i<4?0xdbe0d5:0x9a3016);
 }
 cull_back=0;
 // C460.75/462.00: the red ear points sweep back in profile;
 // J32/37 still show pale triangular inner ears from the front.
 // Keep the folded rim and bases, lower and sweep only the tips.
 for(int side=-1;side<=1;side+=2){
  Pos a={side*12,-150,176},b={side*36,-143,167},c={side*47,-174,126};
  Pos d={side*13,-148,143},e={side*34,-143,143},f={side*47,-174,118};
  cull_back=1;
  // Partition the front into a red rim and a pale interior. A
  // separate overlapping decal can disappear in the PS1 ordering table.
  Pos i={side*17,-152,173},j={side*35,-148,167},k={side*43,-170,130};
  Pos m={side*26,-150,170};
  a=cat_head_world(a);b=cat_head_world(b);c=cat_head_world(c);
  d=cat_head_world(d);e=cat_head_world(e);f=cat_head_world(f);
  i=cat_head_world(i);j=cat_head_world(j);k=cat_head_world(k);m=cat_head_world(m);
  cat_ear_tri(side,a,b,j,0xd94714);cat_ear_tri(side,a,j,i,0xdc4415);
  cat_ear_tri(side,b,c,k,0xed4e17);cat_ear_tri(side,b,k,j,0xd63c12);
  cat_ear_tri(side,c,a,i,0xc8350f);cat_ear_tri(side,c,i,k,0xe74115);
  cat_ear_tri(side,i,m,k,0xe9efe2);cat_ear_tri(side,m,j,k,0xbec5db);
  // C461/J32/J34: fine dark bars on the red outer folds.
  cat_ear_ttri(side,d,f,e,96,159,112,128,127,159,0xad2e0d);
  cat_ear_ttri(side,a,c,f,96,159,96,128,127,128,0xb32c10);
  cat_ear_ttri(side,a,f,d,96,159,127,128,127,159,0xcb370e);
  cat_ear_ttri(side,b,e,f,96,159,127,159,127,128,0x97270e);
  cat_ear_ttri(side,b,f,c,96,159,127,128,96,128,0xe04414);
  cat_ear_tri(side,a,d,e,0xac2d0d);cat_ear_tri(side,a,e,b,0xc43914);
  cull_back=0;
  // C375.50/381.00/460.75 and J32/37: pale cheek lobes wrap out
  // toward the base of the ear, tapering to the small unchanged snout.
  // Closed faceted lateral volume; upper edge stays outside the iris.
  Pos wing={side*43,-134,145},upper={side*34,-125,181},
      cheek={side*35,-116,186},base={side*29,-105,177},
      back={side*30,-121,150},tip={side*8,-114,207},low={side*9,-103,198};
  wing=cat_head_world(wing);upper=cat_head_world(upper);cheek=cat_head_world(cheek);
  base=cat_head_world(base);back=cat_head_world(back);tip=cat_head_world(tip);low=cat_head_world(low);
  cat_head_tri(wing,upper,cheek,side<0?0xe5f0e2:0xd9e6e5);
  cat_head_tri(upper,tip,cheek,side<0?0xe9f1e8:0xd8e7e5);
  cat_head_tri(cheek,tip,low,side<0?0xebf3e8:0xcddedc);
  cat_head_tri(cheek,low,base,0xb9c2ce);
  cat_head_tri(wing,back,cheek,0xb7c5c9);
  cat_head_tri(cheek,back,base,0xb2bdc7);
  cat_head_tri(base,back,low,0xaab2bc);
  cat_head_tri(tip,cat_head_world((Pos){0,-110,211}),low,0xf4f3e2);
 }
 Pos nl=cat_head_world((Pos){-8,-116,206}),nr=cat_head_world((Pos){8,-116,206});
 cat_head_tri(nl,nr,cat_head_world((Pos){0,-109,212}),0x251916);
 cat_head_tri(nl,cat_head_world((Pos){0,-119,202}),nr,0x483323);
 for(int side=-1;side<=1;side+=2){
  // Short, independently animated forelegs and hind paws.
  for(int j=0;j<2;j++){
   int x=side*(j?18:20),z=j?40:76;
   int stride=alice_motion?mul(10,isin(steps*190+(j^(side>0))*2048)):0;
   Pos a={x-8,-39,z},b={x+8,-39,z},c={x-7,-15,z+stride},d={x+7,-15,z+stride};
   cat_tri(a,b,c,0xc5330c);cat_tri(b,d,c,0xa72708);
   cat_tri(c,d,(Pos){x,-7,z+stride+15},0xe85a1b);
   cat_tri(a,(Pos){x,-38,z-8},c,0x99280c);cat_tri(b,d,(Pos){x,-38,z-8},0xbd2a09);
  }
 }
 tpage=old;
}
static void cat_crystal_draw(int x,int z,int idx){
 int y=-75+mul(12,isin(g_trace.frames*95+idx*500));Pos a[6],b[6],top={x,y-52,z},bot={x,y+45,z};
 int phase=(g_trace.frames*36+idx*381)&4095;
 for(int n=0;n<6;n++){int cs=icos(phase+n*683),sn=isin(phase+n*683);
  a[n]=(Pos){x+mul(34,cs),y-23,z+mul(34,sn)};b[n]=(Pos){x+mul(32,cs),y+22,z+mul(32,sn)};}
 for(int n=0;n<6;n++){int k=(n+1)%6;unsigned col=(n&1)?0xf1bd04:0xffe144;tri(top,a[n],a[k],col);quad(a[n],a[k],b[n],b[k],col);tri(bot,b[n],b[k],(n&1)?0xbf8e02:0xeac029);}
}
/* Late floating crystals use the same local six-sided profile but submit
 * only the convex viewer-facing facets. One phase sin/cos replaces six
 * repeated pairs; this keeps the existing native pond update budget. */
static void pond_crystal_draw(int x,int z,int idx){
 int y=-75+mul(12,isin(g_trace.frames*95+idx*500));
 int phase=(g_trace.frames*36+idx*381)&4095,cs=icos(phase),sn=isin(phase);
 static const short basecs[6]={4096,2048,-2048,-4096,-2048,2048},basesn[6]={0,3547,3547,0,-3547,-3547};
 Pos a[6],b[6],top={x,y-52,z},bot={x,y+45,z};
 int dx=camera_eye.x-x,dz=camera_eye.z-z;
 for(int n=0;n<6;n++){
  int cx=mul(cs,basecs[n])-mul(sn,basesn[n]),sz=mul(sn,basecs[n])+mul(cs,basesn[n]);
  a[n]=(Pos){x+mul(34,cx),y-23,z+mul(34,sz)};b[n]=(Pos){x+mul(32,cx),y+22,z+mul(32,sz)};
 }
 for(int n=0;n<6;n++){
  int k=(n+1)%6;unsigned col=(n&1)?0xf1bd04:0xffe144;
  int nx=a[n].x+a[k].x-2*x,nz=a[n].z+a[k].z-2*z;
  if(camera_eye.y<y)tri(top,a[n],a[k],col);
  if(nx*dx+nz*dz>0)quad(a[n],a[k],b[n],b[k],col);
  if(camera_eye.y>=y)tri(bot,b[n],b[k],(n&1)?0xbf8e02:0xeac029);
 }
}
static void cat_star(Pos center,int size,unsigned c){
 // camera-facing star in world coordinates
 Pos p[8];for(int i=0;i<8;i++){int r=(i&1)?size/3:size,a=i*512;
  int sx=mul(r,icos(a)),sy=mul(r,isin(a));
  p[i]=(Pos){center.x+mul(view.m[0][0],sx),center.y+sy,center.z+mul(view.m[0][2],sx)};
 }
 for(int i=0;i<8;i++)tri(center,p[i],p[(i+1)&7],c);
}
static void cat_particles(void){
 if(alice_motion||!grounded){int sn=isin(alice_heading),cs=icos(alice_heading);
  for(int i=0;i<5;i++){int d=90+i*36;Pos p={player.x-mul(d,sn)+mul(19,isin(g_trace.frames*99+i*444)),player.y-15-i*5,player.z-mul(d,cs)};
   cat_star(p,7+(i&1)*4,(i&1)?0xecb520:0xe7d93c);
  }
 }
 if(cat_burst>0){int x=cat_crystals[cat_last_gem][0],z=cat_crystals[cat_last_gem][1],life=18-cat_burst;
  for(int i=0;i<7;i++){int ang=i*585+life*70,rad=22+life*5;Pos p={x+mul(rad,icos(ang)),-90-life*4+mul(25,isin(ang*2)),z+mul(rad,isin(ang))};
   cat_star(p,36-life,(i&1)?0xffc80a:0xf9ef27);
  }
 }
}
/* Local cinematic reconstruction in camera coordinates. We cannot infer
 * the real world transform of the cutaway from C; leave it independent. */
static void cat_nest_branch(Pos a,Pos b,int ra,int rb,int shade){
 Pos r[2][8];for(int i=0;i<8;i++){int ang=i*512;
  r[0][i]=(Pos){a.x+mul(ra,icos(ang)),a.y,a.z+mul(ra,isin(ang))};
  r[1][i]=(Pos){b.x+mul(rb,icos(ang)),b.y,b.z+mul(rb,isin(ang))};
 }
 uint16_t old=tpage;tpage=barkpage;int os=texture_shade;texture_shade=shade;
 for(int i=0;i<8;i++){int k=(i+1)&7;f_texquad(r[0][i],r[0][k],r[1][i],r[1][k],(i&1)*32,0,(i&1)*32+31,63);}
 texture_shade=os;tpage=old;
}
static void cat_nest_caption(void){
 if(cat_nest_tick<30||cat_nest_tick>=146)return;
 for(int i=0;i<2;i++){int w=clamp((cat_nest_tick-30-i*52)*5,0,i?203:238);if(w<1)continue;
  if(next+sizeof(POLY_FT4)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
  POLY_FT4*p=(POLY_FT4*)next;setPolyFT4(p);setRGB0(p,128,128,128);
  int y=155+i*19;setXY4(p,25,y,25+w,y,25,y+19,25+w,y+19);
  setUV4(p,0,128+i*19,w-1,128+i*19,0,146+i*19,w-1,146+i*19);
  p->tpage=getTPage(2,0,640,0);p->clut=0;addPrim(db[active].ot,p);next+=sizeof(*p);
 }
}
static void cat_nest_render(void){
 // Rim and tapered bowl; dark upper interior and red wicker side.
 int tick=cat_nest_tick,zz=1000-tick/5;
 Pos ring[5][12];static const int rr[]={227,213,187,142,58},yy[]={0,48,135,211,235};
 for(int j=0;j<5;j++)for(int i=0;i<12;i++){
  int ang=i*4096/12;ring[j][i]=(Pos){180+mul(rr[j],icos(ang)),28+yy[j]+(j==0?mul(21,isin(ang)):0),zz+mul(rr[j]*3/4,isin(ang))};
 }
 uint16_t old=tpage;tpage=catnestpage;
 for(int j=0;j<4;j++)for(int i=0;i<12;i++){int k=(i+1)%12;
  f_texquad(ring[j][i],ring[j][k],ring[j+1][i],ring[j+1][k],(i%3)*20,192+j*16,(i%3)*20+19,192+j*16+15);}
 tpage=old;
 for(int i=0;i<12;i++){int k=(i+1)%12;tri((Pos){180,39,zz},ring[0][i],ring[0][k],0x080c03);
  Pos a=ring[0][i],b=ring[0][k];quad(a,b,(Pos){a.x,a.y+8,a.z},(Pos){b.x,b.y+8,b.z},(i&1)?0x55510c:0x282e06);}
 // Tree fork in foreground, left limb and right upright limb from observed silhouette.
 cat_nest_branch((Pos){124,620,zz-80},(Pos){-30,235,zz+50},115,45,65);
 cat_nest_branch((Pos){124,620,zz-80},(Pos){380,90,zz-100},145,70,74);
 // Restrained green foliage flecks at lower/left edges of shot.
 for(int i=0;i<19;i++){int x=-690+(i%5)*100,y=60+i*26,z=1100+(i%3)*85;
  tri((Pos){x,y,z},(Pos){x+75,y+20,z},(Pos){x+28,y+43,z+33},(i&1)?0x052a0e:0x04180b);}
 // A tiny yellow silhouette rises past rim around C 312.5s, then settles.
 if(tick>315){int t=tick-315,arc=t<80?mul(160,isin(t*2048/80)):0;
  Pos p={180+(t<80?t*3-95:130),-8-arc,zz-15};
  int flap=mul(14,isin(tick*380));tri((Pos){p.x-22,p.y+4,p.z},(Pos){p.x+18,p.y-4,p.z},(Pos){p.x,p.y-18,p.z},0xb19420);
  tri(p,(Pos){p.x-40,p.y-6-flap,p.z},(Pos){p.x-16,p.y+10,p.z},0x9a7415);tri(p,(Pos){p.x+36,p.y-5+flap,p.z},(Pos){p.x+13,p.y+9,p.z},0x77600d);
 }
 forest_hud();cat_nest_caption();
}
#include "cat_witch.h"
#include "cat_pond.h"
static void cat_render(void){
 if(cat_nest_tick){cat_nest_render();return;}
 cat_ground_draw();cat_grass();witch_ground();witch_mushroom_draw();if(witch_demo_tick>=240){forest_hud();witch_dialog_draw();return;}witch_architecture();pond_render();
 if(!witch_main_dialog())for(int i=0;i<(player.z>1300?CAT_NTRUNKS:9);i++)cat_wood(i);
 for(int i=0;i<(player.x<-900?17:player.z>3000?11:player.z>1300?7:5);i++)if(!(cat_gems&(1u<<i))&&abs_i(cat_crystals[i][1]-player.z)<1900&&abs_i(cat_crystals[i][0]-player.x)<1900)cat_crystal_draw(cat_crystals[i][0],cat_crystals[i][1],i);
 // Three recorded distant pond crystals, using the existing native model
 // and pickup/burst rules. Keep the existing 17 render paths untouched.
 if(player.x<-3300)for(int i=CAT_EARLY_CRYSTALS;i<CAT_CRYSTAL_COUNT;i++){
  int x=cat_crystals[i][0],z=cat_crystals[i][1];
  if(!(cat_gems&(1u<<i))&&abs_i(x-player.x)<1900&&abs_i(z-player.z)<1900&&coarse_visible(x,z,96))pond_crystal_draw(x,z,i);
 }

 if(grounded&&player.y<0){for(int i=0;i<8;i++){int a=i*512,b=(i+1)*512;tri((Pos){player.x,player.y-2,player.z},(Pos){player.x+mul(37,icos(a)),player.y-2,player.z+mul(25,isin(a))},(Pos){player.x+mul(37,icos(b)),player.y-2,player.z+mul(25,isin(b))},0x100b23);}}else forest_shadow();cat_draw();cat_particles();forest_hud();witch_dialog_draw();
}
