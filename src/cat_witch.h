/* C 319–354s: estimated local stone approach and facade, supported by
 * user-01 still. Independent geometry/materials; not a recovered map. */
enum {WITCH_Z=6820,WITCH_PAGES=12,WITCH_MAIN_END=11};
/* Shared existing facade ring dimensions. Low three rings supply a
 * conservative root-clearance envelope, not recovered collision data. */
static const short witch_house_y[]={0,-210,-430,-625,-805},
 witch_house_w[]={235,275,315,470,580},witch_house_depth[]={300,320,350,380,390};

static unsigned witch_spores,witch_mushrooms,witch_repeat,witch_repeat_armed;
static const PackedTexture witch_text[WITCH_PAGES]={
 PACKED_TEXTURE(cat_witch_dialog0_tex),PACKED_TEXTURE(cat_witch_dialog1_tex),PACKED_TEXTURE(cat_witch_dialog2_tex),PACKED_TEXTURE(cat_witch_dialog3_tex),
 PACKED_TEXTURE(cat_witch_dialog4_tex),PACKED_TEXTURE(cat_witch_dialog5_tex),PACKED_TEXTURE(cat_witch_dialog6_tex),PACKED_TEXTURE(cat_witch_dialog7_tex),
 PACKED_TEXTURE(cat_witch_dialog8_tex),PACKED_TEXTURE(cat_witch_dialog9_tex),PACKED_TEXTURE(cat_witch_dialog10_tex),PACKED_TEXTURE(cat_witch_dialog11_tex)};
static void witch_reset(void){
 witch_page=witch_seen=witch_done=witch_spores=witch_start=witch_demo_tick=witch_demo_start=witch_mushrooms=witch_repeat=witch_repeat_armed=0;
 cat_startle_timer=cat_swipe_timer=cat_startles=cat_swipes=mushroom_landings=0;
}
static void witch_leaf_init(void);
static void witch_root_init(void);
static void witch_actor_init(void);
static void witch_load(void){
 RECT a={640,64,64,64},b={768,64,64,64},c={832,64,64,64},d={640,32,64,32};
 DrawSync(0);LoadImage(&a,(const uint32_t*)cat_flagstone_tex);DrawSync(0);
 LoadImage(&b,(const uint32_t*)cat_house_grass_tex);DrawSync(0);LoadImage(&c,(const uint32_t*)cat_house_wall_tex);DrawSync(0);
 LoadImage(&d,(const uint32_t*)cat_house_roof_tex);DrawSync(0);witch_leaf_init();witch_root_init();witch_actor_init();
}
static void witch_show(unsigned page){
 RECT r={640,168,256,56};dialog_upload(&r,witch_text[page-1]);
 witch_page=page;witch_start=(unsigned)VSync(-1);
}
static int witch_update(unsigned pressed){
 // The two observed cutaways run on VBlank time, not variable renderer updates.
 if(witch_demo_tick){
  if(pressed&PAD_START)return 2;
  witch_demo_tick=1+(unsigned)VSync(-1)-witch_demo_start;
  if(witch_demo_tick>=240&&!witch_mushrooms){witch_mushrooms=1;witch_show(8);}
  if(witch_demo_tick>=540){witch_demo_tick=0;witch_spores=0;witch_show(9);}
  else if(witch_demo_tick<240)witch_spores=clamp(240-witch_demo_tick,1,100);
  return 1;
 }
 if(witch_spores)witch_spores--;
 if(witch_page){
  if(pressed&PAD_START)return 2;
  if((pressed&PAD_CROSS)&&((unsigned)VSync(-1)-witch_start>=90)){
   if(witch_page==7){witch_page=0;witch_demo_tick=1;witch_demo_start=(unsigned)VSync(-1);witch_spores=100;}
   else if(witch_page==WITCH_MAIN_END){witch_page=0;witch_done=1;}
   else if(witch_page==12){witch_page=0;witch_repeat++;witch_repeat_armed=0;}
   else witch_show(witch_page+1);
  }
  return 1;
 }
 if(!witch_seen&&player.z>=6100&&abs_i(player.x)<330&&grounded){
  witch_seen=1;witch_show(1);alice_motion=0;alice_heading=1024;return 1;
 }
 // Original C revisit gives missing ingredients line. Exact proximity inferred.
 if(witch_done){
  int dx=player.x-475,dz=player.z-6665,d=dx*dx+dz*dz;
  if(d>600*600)witch_repeat_armed=1;
  if(witch_repeat_armed&&d<240*240&&grounded){witch_show(12);alice_motion=0;return 1;}
 }
 return 0;
}
typedef struct {short x,z,r,h;} Mushroom;
static const Mushroom witch_caps[]={{-825,6070,128,80},{-1055,6135,123,155},{-1240,6240,128,225},{-1220,5850,70,55}};
enum {WITCH_CAPS=sizeof witch_caps/sizeof witch_caps[0]};
static int witch_floor(int x,int z,int y){
 if(!witch_mushrooms||witch_demo_tick)return 0;
 int floor=0;
 for(int i=0;i<WITCH_CAPS;i++){Mushroom m=witch_caps[i];int dx=x-m.x,dz=z-m.z;
  if(dx*dx+dz*dz<(m.r-12)*(m.r-12)&&y<=-m.h&&-m.h<floor)floor=-m.h;
 }
 return floor;
}
static void witch_mushroom_draw(void){
 if(!witch_mushrooms||player.z<4350||player.x<-3000)return;
 int grow=witch_demo_tick?clamp((int)(witch_demo_tick-240)*4096/215,0,4096):4096;
 if(!grow)return;
 for(int i=0;i<WITCH_CAPS;i++){
  Mushroom m=witch_caps[i];int r=mul(m.r,grow),h=mul(m.h,grow),stem=r/5;
  if(!coarse_visible(m.x,m.z,r))continue;
  // Dark teal vegetation fringe around the observed growing patch.
  for(int j=0;j<20;j++){int a=j*4096/20,d=m.r+35+(j%3)*15;
   int x=m.x+mul(d,icos(a)),z=m.z+mul(d,isin(a));
   tri((Pos){x-13,0,z},(Pos){x+17,0,z+8},(Pos){x+mul(28,icos(a)),-33,z+mul(25,isin(a))},(j&1)?0x0b302d:0x123e37);
  }
  Pos cap[3][10],st[2][8];
  for(int j=0;j<2;j++)for(int k=0;k<8;k++){int a=k*512;st[j][k]=(Pos){m.x+mul(stem,icos(a)),j?-h+13:0,m.z+mul(stem,isin(a))};}
  for(int k=0;k<8;k++){int l=(k+1)%8;quad(st[0][k],st[0][l],st[1][k],st[1][l],(k&1)?0x160b5b:0x101245);}
  for(int k=0;k<10;k++){int a=k*4096/10,rr=r-mul(r/9,isin(a*3+i*273));
   cap[0][k]=(Pos){m.x+mul(rr*3/4,icos(a)),-h,m.z+mul(rr*3/4,isin(a))};
   cap[1][k]=(Pos){m.x+mul(rr,icos(a)),-h+14,m.z+mul(rr,isin(a))};
   cap[2][k]=(Pos){m.x+mul(rr*4/5,icos(a)),-h+25,m.z+mul(rr*4/5,isin(a))};
  }
  for(int k=0;k<10;k++){int l=(k+1)%10;
   tri((Pos){m.x,-h-3,m.z},cap[0][k],cap[0][l],(k&1)?0x100b4e:0x120d56);
   quad(cap[0][k],cap[0][l],cap[1][k],cap[1][l],(k&1)?0x171156:0x1b135b);
   quad(cap[1][k],cap[1][l],cap[2][k],cap[2][l],0x100a4e);
  }
 }
}
static int witch_solid(int x,int z){
 if(z>WITCH_Z-140&&abs_i(x)<270)return 1;
 // Preserve the established doorway guard. Expand the low facade's
 // tapered trapezoids along their planes by the feline root clearance:
 // 112 front/back; 115 horizontal covers the shallow sloped side.
 int dz=z-WITCH_Z;
 if(dz>=-112&&dz<=witch_house_depth[2]+112){
  for(int j=0;j<3;j++){
   int w=witch_house_w[j],d=witch_house_depth[j];
   if(dz<=d+112&&4*d*abs_i(x)+w*dz<4*d*(w+115))return 1;
  }
 }
 int a=x+510,b=z-(WITCH_Z-180);if(a*a+b*b<265*265)return 1;
 a=x-710;b=z-(WITCH_Z-50);if(a*a+b*b<195*195)return 1;
 return 0;
}
static int witch_path_center(int z){return z<5900?130-(z-5376)/4:0;}
/* Low folded teal leaf blades around the observed witch path (C 330–400).
 * Only render geometry; path/collision/mushroom supports are unchanged. */
typedef struct {Pos root,l,r,ridge,tip;unsigned hi;} WitchLeaf;
static WitchLeaf witch_leafs[24][4];
static Pos witch_leaf_center[24];
static void witch_leaf_init(void){
 int n=0;
 for(int z=5470;z<6600;z+=95)for(int side=-1;side<=1;side+=2,n++){
  int x=witch_path_center(z)+side*(z>5900?475:330);
  witch_leaf_center[n]=(Pos){x,0,z};
  static const short fan[4]={-670,-180,505,1490};
  int inward=side<0?0:2048;
  for(int j=0;j<4;j++){
   WitchLeaf*f=&witch_leafs[n][j];int a=inward+fan[j]+((n*113+j*71)%251)-125;
   int cs=icos(a),sn=isin(a),len=132+((n*31+j*19)%64),w=9+((n+j*3)%7),mid=len*9/20;
   int rise=18+((n*7+j*11)%15),tipy=-5-((n+j)%3)*3;
   f->root=(Pos){x,-3,z};
   f->tip=(Pos){x+mul(len,cs),tipy,z+mul(len,sn)};
   f->ridge=(Pos){x+mul(mid,cs),-rise,z+mul(mid,sn)};
   f->l=(Pos){f->ridge.x-mul(w,sn),-9,f->ridge.z+mul(w,cs)};
   f->r=(Pos){f->ridge.x+mul(w,sn),-9,f->ridge.z-mul(w,cs)};
   f->hi=(n+j)%3==0?0x1b8c63:0x126e51;
  }
 }
}
static void witch_leaf_tri(Pos a,Pos b,Pos c,unsigned ca,unsigned cb,unsigned cc){
 // Same near-plane fallback as other native forest geometry.
 if(depth(a)<104||depth(b)<104||depth(c)<104){tri(a,b,c,cb);return;}
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if(next+sizeof(POLY_G3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_G3*p=(POLY_G3*)next;setPolyG3(p);
 setRGB0(p,ca>>16,(ca>>8)&255,ca&255);setRGB1(p,cb>>16,(cb>>8)&255,cb&255);setRGB2(p,cc>>16,(cc>>8)&255,cc&255);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);
 addPrim(db[active].ot+clamp(z-3,1,OT_LEN-1),p);next+=sizeof(*p);g_trace.polys++;
}
static void witch_path_leaves(void){
 for(int i=0;i<24;i++){
  Pos p=witch_leaf_center[i];int d=depth(p);
  if(d<-200||!coarse_visible(p.x,p.z,200))continue;
  int count=d<850?4:d<1150?3:d<1650?2:1;
  for(int j=0;j<count;j++){
   WitchLeaf*f=&witch_leafs[i][j];unsigned hi=f->hi;
   if(d<1150){
    witch_leaf_tri(f->root,f->l,f->ridge,0x021912,0x063e2c,hi);
    witch_leaf_tri(f->l,f->tip,f->ridge,0x063e2c,0x07503a,hi);
    witch_leaf_tri(f->root,f->r,f->ridge,0x021912,0x032b1f,0x0e4934);
    witch_leaf_tri(f->r,f->tip,f->ridge,0x032b1f,0x07503a,0x0e4934);
   }else{
    witch_leaf_tri(f->root,f->l,f->tip,0x021912,hi,0x07503a);
    witch_leaf_tri(f->root,f->tip,f->r,0x021912,0x07503a,0x062f20);
   }
  }
 }
}
/* The conversation freezes the actor root and camera. Cache the exact
 * 20x13 tile selection, tint and ordering for that locked shot only. */
typedef struct {short x,z;uint16_t page;uint32_t tint;} WitchDialogTile;
static WitchDialogTile witch_dialog_tiles[260];
static int witch_dialog_tile_count,witch_dialog_cache_valid,witch_dialog_cache_x,witch_dialog_cache_z;
static void witch_dialog_ground(void){
 if(!witch_dialog_cache_valid||witch_dialog_cache_x!=player.x||witch_dialog_cache_z!=player.z){
  witch_dialog_tile_count=0;witch_dialog_cache_x=player.x;witch_dialog_cache_z=player.z;witch_dialog_cache_valid=1;
  for(int z=5376;z<7872;z+=192)for(int x=-2304;x<1536;x+=192){
   if(abs_i(x+96-player.x)>1450||abs_i(z+96-player.z)>1750||!coarse_visible(x+96,z+96,96)||!cat_ground_visible(x+96,z+96))continue;
   int edge=abs_i(x+96-witch_path_center(z)),path=edge<((z>5900)?475:330);
   unsigned tint=0;
   if(path){
    int lamp=clamp((z+96-6100)*4096/650,0,4096);
    lamp=mul(lamp,clamp((780-edge)*4096/780,0,4096));
    int rr=80+mul(110,lamp),gg=112+mul(48,lamp),bb=96+mul(52,lamp);
    tint=(rr<<16)|(gg<<8)|bb;
   }else if(x<-700)tint=0x456b65;
   if(z+96<6180)tint=((tint?tint:0x808080)&0xfefefe)>>1;
   WitchDialogTile*t=&witch_dialog_tiles[witch_dialog_tile_count++];
   *t=(WitchDialogTile){x,z,getTPage(2,0,path?640:768,0),tint};
  }
 }
 for(int i=0;i<witch_dialog_tile_count;i++){
  const WitchDialogTile*t=&witch_dialog_tiles[i];int x=t->x,z=t->z;tpage=t->page;texture_tint=t->tint;
  f_texquad((Pos){x,0,z},(Pos){x+192,0,z},(Pos){x,0,z+192},(Pos){x+192,0,z+192},0,64,63,127);
 }
 texture_tint=0;
}
static void witch_ground(void){
 if(player.z<4300)return;
 uint16_t old=tpage;ground_pass=1;
 if(witch_main_dialog()){witch_dialog_ground();ground_pass=0;tpage=old;witch_path_leaves();return;}
 witch_dialog_cache_valid=0;
 for(int z=5376;z<7872;z+=192)for(int x=-2304;x<1536;x+=192){
  int focus=witch_demo_tick>=240?camera_eye.x:player.x;
  if(abs_i(x+96-focus)>1450||abs_i(z+96-player.z)>1750||!coarse_visible(x+96,z+96,192))continue;
  int path=abs_i(x+96-witch_path_center(z))<((z>5900)?475:330);
  tpage=getTPage(2,0,path?640:768,0);
  if(path){
   int lamp=clamp((z+96-6100)*4096/650,0,4096);
   lamp=mul(lamp,clamp((780-abs_i(x+96-witch_path_center(z)))*4096/780,0,4096));
   int rr=80+mul(110,lamp),gg=112+mul(48,lamp),bb=96+mul(52,lamp);
   texture_tint=(rr<<16)|(gg<<8)|bb;
  }else if(x<-700)texture_tint=0x456b65;
  f_texquad((Pos){x,0,z},(Pos){x+192,0,z},(Pos){x,0,z+192},(Pos){x+192,0,z+192},0,64,63,127);texture_tint=0;
 }
 ground_pass=0;tpage=old;
 witch_path_leaves();
}
static void witch_stonequad(Pos a,Pos b,Pos c,Pos d,int u0,int v0,int u1,int v1){
 uint16_t old=tpage;tpage=getTPage(2,0,832,0);
 int x=abs_i((a.x+b.x+c.x+d.x)/4),y=(a.y+b.y+c.y+d.y)/4;
 int lamp=clamp(4096-abs_i(x-65)*8-abs_i(y+560)*6,0,4096);
 int rr=54+mul(107,lamp),gg=57+mul(70,lamp),bb=83+mul(22,lamp);
 texture_tint=(rr<<16)|(gg<<8)|bb;
 f_texquad(a,b,c,d,u0,64+v0,u1,64+v1);texture_tint=0;tpage=old;
}
static void witch_window(int x,int y,int z,int skew,int w,int h){
 // dark frame, glowing cyan, violet and magenta leaded panes
 Pos a={x-w,y-h,z},b={x+w,y-h,z},c={x-w+skew,y+h,z},d={x+w+skew,y+h,z};
 quad(a,b,c,d,0x151327);
 static const unsigned cols[9]={0x15c9b9,0xc529cc,0x22b4d8,0x8127b0,0x16e9d3,0xdd4dd5,0x1ba0a2,0xb51ec0,0x48dadd};
 for(int j=0;j<3;j++)for(int i=0;i<3;i++){
  int yy=y-h+9+j*(2*h-12)/3,xx=x-w+9+i*(2*w-12)/3+skew*j/3;
  int ww=(2*w-12)/3-6,hh=(2*h-12)/3-6;
  quad((Pos){xx,yy,z-3},(Pos){xx+ww,yy,z-3},(Pos){xx+skew/3,yy+hh,z-3},(Pos){xx+ww+skew/3,yy+hh,z-3},cols[j*3+i]);
 }
}
/* Closed tapered lantern cages, native flat-shaded brass and yellow glass. */
static void witch_lantern(int x,int y,int z,int size){
 int w=size/2,h=size*3/4;Pos top[4],bot[4];
 static const short xn[]={-1,1,1,-1},zn[]={-1,-1,1,1};
 for(int i=0;i<4;i++){top[i]=(Pos){x+xn[i]*w,y-h,z+zn[i]*w/2};bot[i]=(Pos){x+xn[i]*w*3/4,y+h,z+zn[i]*w/3};}
 static const unsigned glass[]={0xdcd63e,0xbfb737,0xaaa12c,0xcac53b};
 int ex=camera_eye.x-x,ez=camera_eye.z-z;
 // Submit only camera-facing planes for the tiny cage. One adjacent
 // side can show depth; hidden glass and pyramid faces cost no packets.
 for(int i=0;i<4;i++){
  int j=(i+1)&3;
  int dx=xn[i]+xn[j],dz=zn[i]+zn[j];
  if(dx*ex+dz*ez<=0)continue;
  quad(top[i],top[j],bot[i],bot[j],glass[i]);
  tri((Pos){x,y-h-23,z},top[j],top[i],0x625a1e);
  tri(bot[i],bot[j],(Pos){x,y+h+12,z},0x736819);
 }
 // Front central spine and suspended chain.
 quad((Pos){x-3,y-h,z-w/2-3},(Pos){x+3,y-h,z-w/2-3},(Pos){x-2,y+h,z-w/3-3},(Pos){x+2,y+h,z-w/3-3},0x61591f);
 quad((Pos){x-3,y-h-130,z},(Pos){x+3,y-h-130,z},(Pos){x-3,y-h-20,z},(Pos){x+3,y-h-20,z},0x595435);
}
typedef struct {short x,y,z,r;} WitchRootRing;
static const WitchRootRing witch_root_a[]={
 {-510,0,-180,244},{-474,-95,-180,222},{-452,-320,-176,173},
 {-516,-515,-155,160},{-682,-720,-120,146},{-875,-940,-85,123},{-1100,-1230,-50,80}
};
static const WitchRootRing witch_root_b[]={
 {710,0,-50,187},{680,-110,-50,159},{653,-345,-46,128},
 {706,-530,-33,115},{855,-690,-15,100},{1030,-870,0,85}
};
static Pos witch_root_mesh[2][7][8];
static void witch_root_init(void){
 for(int n=0;n<2;n++){
  const WitchRootRing*r=n?witch_root_b:witch_root_a;
  int rings=n?6:7;
  for(int j=0;j<rings;j++)for(int i=0;i<8;i++){
   int a=i*512,rr=r[j].r;
   // Low flare is widest along the ground, inside previous camera clearance.
   if(j==0)rr+=((i*3+n*5)%4)*8;
   witch_root_mesh[n][j][i]=(Pos){r[j].x+mul(rr,icos(a)),r[j].y,WITCH_Z+r[j].z+mul(rr,isin(a))};
  }
 }
}
static void witch_root_draw(void){
 uint16_t old=tpage;tpage=catbarkpage;cull_back=1;
 for(int n=0;n<2;n++){
  int rings=n?6:7;
  Pos(*r)[8]=witch_root_mesh[n];
  for(int j=0;j<rings-1;j++)for(int i=0;i<8;i++){
   int k=(i+1)&7;
   int ex=camera_eye.x-(r[j][i].x+r[j][k].x)/2,ez=camera_eye.z-(r[j][i].z+r[j][k].z)/2;
   if(ex*cat_trunk_nx[i]+ez*cat_trunk_nz[i]<-(abs_i(ex)+abs_i(ez))*700)continue;
   if(depth(r[j][i])<70&&depth(r[j][k])<70)continue;
   int light=(i==4||i==5||i==6)?17:0;
   int rr=22+light+(j==0?3:0),gg=43+light+(j==0?14:0),bb=13+light/4+(j==0?6:0);
   texture_tint=(rr<<16)|(gg<<8)|bb;
   f_texquad(r[j+1][i],r[j+1][k],r[j][i],r[j][k],i*8,64,i*8+7,127);
  }
  cull_back=0;
  // Three low tapered root buttresses reach into the ground without moving collision.
  const WitchRootRing*t=n?witch_root_b:witch_root_a;
  int cx=t[0].x,cz=WITCH_Z+t[0].z;
  for(int q=0;q<3;q++){
   int a=(n?2048:0)+q*760-760;
   int rr=t[0].r+36;
   Pos tip={cx+mul(rr,icos(a)),0,cz+mul(rr,isin(a))};
   Pos l={cx+mul(t[0].r/2,icos(a-360)),0,cz+mul(t[0].r/2,isin(a-360))};
   Pos b={cx+mul(t[0].r/2,icos(a+360)),0,cz+mul(t[0].r/2,isin(a+360))};
   Pos peak={cx+mul(t[0].r/2,icos(a)),-105,cz+mul(t[0].r/2,isin(a))};
   witch_leaf_tri(l,tip,peak,0x071709,0x061b0b,0x243411);
   witch_leaf_tri(tip,b,peak,0x061b0b,0x061309,0x182b10);
  }
  cull_back=1;
 }
 cull_back=0;texture_tint=0;tpage=old;
}
static void witch_round(int x,int y,int z,int rx,int ry,int rz,unsigned c){
 Pos r[5][8];static const int radii[5]={900,3500,4096,3500,900},ys[5]={-4096,-2300,0,2300,4096};
 for(int j=0;j<5;j++)for(int i=0;i<8;i++){int a=i*512;r[j][i]=(Pos){x+mul(mul(rx,radii[j]),icos(a)),y+mul(ry,ys[j]),z+mul(mul(rz,radii[j]),isin(a))};}
 for(int j=0;j<4;j++)for(int i=0;i<8;i++){int k=(i+1)&7;unsigned col=i<4?c:((c&0xfefefe)>>1)+((c&0xfcfcfc)>>2);quad(r[j][i],r[j][k],r[j+1][i],r[j+1][k],col);}
}
#include "cat_witch_actor.h"
static void witch_architecture(void){
 if(player.z<4830||player.z>7600||player.x<-2500)return;
 int z=WITCH_Z;
 // Curving tapered front: broader at eaves, smaller at base.
 // Front ring dimensions follow high-resolution user still; unseen sides approximate.
 for(int j=0;j<4;j++){
  int y0=witch_house_y[j],y1=witch_house_y[j+1],w0=witch_house_w[j],w1=witch_house_w[j+1],d0=witch_house_depth[j],d1=witch_house_depth[j+1];
  // vertical dark doorway cut from lower front centre; opening rendered as black recess.
  if(j==0){
   witch_stonequad((Pos){-w0,y0,z},(Pos){-128,y0,z},(Pos){-w1,y1,z},(Pos){-137,y1,z},0,32,30,63);
   witch_stonequad((Pos){128,y0,z},(Pos){w0,y0,z},(Pos){137,y1,z},(Pos){w1,y1,z},30,32,63,63);
  }else if(j==1){
   witch_stonequad((Pos){-w0,y0,z},(Pos){-137,y0,z},(Pos){-w1,y1,z},(Pos){-137,y1,z},0,0,31,31);
   witch_stonequad((Pos){137,y0,z},(Pos){w0,y0,z},(Pos){137,y1,z},(Pos){w1,y1,z},32,0,63,31);
   witch_stonequad((Pos){-137,y0-95,z},(Pos){137,y0-95,z},(Pos){-137,y1,z},(Pos){137,y1,z},0,0,63,35);
  }else{
   witch_stonequad((Pos){-w0,y0,z},(Pos){w0,y0,z},(Pos){-w1,y1,z},(Pos){w1,y1,z},0,0,63,63);
  }
  // Camera centred in the front opening hides back wall; keep both
  // side surfaces when the approach was from an extreme lateral root.
  if(!witch_main_dialog()||abs_i(player.x)>180){
  witch_stonequad((Pos){-w0,y0,z},(Pos){-w0*3/4,y0,z+d0},(Pos){-w1,y1,z},(Pos){-w1*3/4,y1,z+d1},0,0,63,63);
  witch_stonequad((Pos){w0,y0,z},(Pos){w0*3/4,y0,z+d0},(Pos){w1,y1,z},(Pos){w1*3/4,y1,z+d1},0,0,63,63);
  witch_stonequad((Pos){-w0*3/4,y0,z+d0},(Pos){w0*3/4,y0,z+d0},(Pos){-w1*3/4,y1,z+d1},(Pos){w1*3/4,y1,z+d1},0,0,63,63);
  }

 }
 quad((Pos){-130,0,z+8},(Pos){130,0,z+8},(Pos){-137,-305,z+8},(Pos){137,-305,z+8},0x030605);
 // Pointed over-door canopy and slender glowing jamb at left.
 // Separate overhanging pitched lintel with two blue-violet shaded edges.
 tri((Pos){-165,-305,z-22},(Pos){165,-305,z-22},(Pos){0,-405,z-35},0xa15a2d);
 quad((Pos){-177,-307,z-37},(Pos){0,-421,z-41},(Pos){-165,-289,z-37},(Pos){0,-397,z-41},0x4c3153);
 quad((Pos){0,-421,z-41},(Pos){177,-307,z-37},(Pos){0,-397,z-41},(Pos){165,-289,z-37},0x382749);
 quad((Pos){-94,-225,z-8},(Pos){-82,-225,z-8},(Pos){-94,0,z-8},(Pos){-82,0,z-8},0xc5c16a);
 witch_window(-205,-620,z-35,-42,102,97);witch_window(245,-630,z-37,-68,112,94);
 witch_lantern(85,-445,z-65,87);
 // sweeping bent blue roof. Each eave climbs again at the tips.
 uint16_t old=tpage;tpage=getTPage(2,0,640,0);
 static const short rx[]={-730,-550,-340,-120,100,340,560,730,810,835},ry[]={-930,-880,-855,-862,-880,-871,-838,-836,-865,-901};
 for(int i=0;i<9;i++){
  Pos a={rx[i],ry[i],z-110},b={rx[i+1],ry[i+1],z-110};
  Pos c={rx[i]*3/5,-1110+abs_i(rx[i])/5,z+230},d={rx[i+1]*3/5,-1110+abs_i(rx[i+1])/5,z+230};
  f_texquad(a,b,c,d,0,32,63,63);
  Pos e={rx[i],ry[i]+20,z-110},f={rx[i+1],ry[i+1]+20,z-110};quad(a,b,e,f,0x13245e);
 }
 tpage=old;witch_window(80,-975,z-4,0,53,52);
 // Native curved rings and low spreading roots, preserving both old collision centers.
 witch_root_draw();
 texture_tint=0x46562c;
 cat_nest_branch((Pos){-516,-515,z-155},(Pos){-890,-610,z-40},140,80,66);
 texture_tint=0;
 witch_lantern(-845,-660,z-195,101);witch_lantern(-590,-355,z-210,96);witch_lantern(-905,-290,z-145,64);witch_lantern(820,-365,z-110,93);
 // Local independent articulated witch. Root and all gameplay remain unchanged.
 int x=475,zz=z-155;
 witch_actor_draw();
 if(witch_spores&&witch_demo_tick>=100)for(int i=0;i<24;i++){
  int t=(int)witch_demo_tick-100,ang=i*373+t*50;Pos p={x+mul(20+t*3,icos(ang)),-150-mul(120,isin(ang))-t/2,zz-100+mul(20+t*2,isin(ang))};
  cat_star(p,13+(i&3),0xdf32c9);
 }
}
static void witch_dialog_draw(void){
 if(!witch_page)return;
 // subtitle band, blue text revealed horizontally, cross prompt after reveal.
 if(next+sizeof(TILE)+sizeof(DR_TPAGE)+sizeof(POLY_FT4)+2*sizeof(POLY_F4)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 unsigned tick=(unsigned)VSync(-1)-witch_start;int width=clamp((int)tick*4,1,256);
 POLY_FT4*p=(POLY_FT4*)next;setPolyFT4(p);setRGB0(p,128,128,128);
 setXY4(p,25,160,25+width,160,25,216,25+width,216);setUV4(p,0,168,width-1,168,0,223,width-1,223);p->tpage=getTPage(2,0,640,0);p->clut=0;addPrim(db[active].ot,p);next+=sizeof(*p);
 if(tick>=90&&witch_page!=8){
  // blue X made of two screen-space triangles.
  for(int i=0;i<2;i++){POLY_F4*q=(POLY_F4*)next;setPolyF4(q);setRGB0(q,114,142,207);if(!i)setXY4(q,299,211,301,211,306,218,308,218);else setXY4(q,306,211,308,211,299,218,301,218);addPrim(db[active].ot,q);next+=sizeof(*q);}
 }
 TILE*b=(TILE*)next;setTile(b);setRGB0(b,0,0,0);setXY0(b,0,150);setWH(b,320,75);
 if(witch_main_dialog())setSemiTrans(b,1);
 addPrim(db[active].ot,b);next+=sizeof(*b);
 if(witch_main_dialog()){
  DR_TPAGE*m=(DR_TPAGE*)next;setDrawTPage(m,0,1,getTPage(0,0,0,0));addPrim(db[active].ot,m);next+=sizeof(*m);
 }
}
