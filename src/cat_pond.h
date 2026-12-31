/* C side route 383–425 and local pond 425–450. Separate local estimates,
 * no original world transform. Water locomotion/unknown fall behavior provisional. */
typedef struct {short x,z,r,h;} Lily;
static const Lily pond_lilies[]={{-4580,5950,172,18},{-5010,5950,208,18},{-5230,5750,220,18},{-5230,6140,210,18},{-5480,5940,212,18}};
enum {POND_LILIES=sizeof pond_lilies/sizeof pond_lilies[0],POND_X=-5950,POND_Z=5950,POND_RX=1650,POND_RZ=1450};
static const Trunk pond_trees[]={{-1630,5580,155,1450},{-1740,6400,190,1540},{-2200,5510,220,1560},{-2300,6460,200,1460},{-2850,5460,250,1690},{-2800,6480,210,1490},{-3450,5550,185,1580},{-3690,6520,220,1560},{-4160,5480,135,1400},{-4140,6520,180,1450},{-5900,5050,180,1550},{-6300,6870,160,1460}};
enum {POND_TREES=sizeof pond_trees/sizeof pond_trees[0]};
static unsigned pond_lily_landings,pond_water_contacts,pond_seen,pond_wet;
static void pond_reset(void){pond_lily_landings=pond_water_contacts=pond_seen=pond_wet=0;}
static void pond_init_lilies(void);
static void pond_init_shore(void);
static void pond_init_cap(void);
static void pond_load(void){pond_init_lilies();pond_init_shore();pond_init_cap();RECT r={640,224,64,32},s={704,224,64,32};DrawSync(0);LoadImage(&r,(const uint32_t*)cat_water_tex);DrawSync(0);LoadImage(&s,(const uint32_t*)cat_lily_tex);DrawSync(0);}
static int pond_inside(int x,int z){
 // fixed-point elliptical membership with 32-bit intermediates.
 int a=(x-POND_X)*256/POND_RX,b=(z-POND_Z)*256/POND_RZ;
 return a*a+b*b<256*256;
}
static int pond_solid(int x,int z){
 if(x>-1400)return 0;
 for(int i=0;i<POND_TREES;i++){Trunk t=pond_trees[i];int dx=x-t.x,dz=z-t.z,r=t.r+38;if(dx*dx+dz*dz<r*r)return 1;}
 return 0;
}
static int pond_floor(int x,int z,int y){
 int floor=0;
 for(int i=0;i<POND_LILIES;i++){Lily m=pond_lilies[i];int dx=x-m.x,dz=z-m.z;
  if(dx*dx+dz*dz<(m.r-16)*(m.r-16)&&y<=-m.h&&-m.h<floor)floor=-m.h;}
 if(witch_mushrooms){int dx=x+5410,dz=z-5940;if(dx*dx+dz*dz<120*120&&y<=-108)floor=-108;}
 return floor;
}
static void pond_step(void){
 if(player.x<-4300)pond_seen=1;
 int wet=pond_inside(player.x,player.z)&&player.y>=0&&grounded;
 if(wet&&!pond_wet)pond_water_contacts++;
 pond_wet=wet;
}
static void pond_ground(void){
 if(player.x>-900)return;
 uint16_t old=tpage;tpage=getTPage(2,0,768,0);ground_pass=1;
 for(int z=4032;z<7872;z+=192)for(int x=-8064;x<-2304;x+=192){
  if(abs_i(x+96-player.x)>1650||abs_i(z+96-player.z)>1700||!coarse_visible(x+96,z+96,192))continue;
  // Muted forest ground under the route; scattered brighter moss by the arch.
  int light=abs_i(x+96+2870)<400&&abs_i(z+96-5950)<470;
  texture_tint=light?0x60984d:0x355d59;
  f_texquad((Pos){x,0,z},(Pos){x+192,0,z},(Pos){x,0,z+192},(Pos){x+192,0,z+192},0,64,63,127);
 }
 texture_tint=0;ground_pass=0;tpage=old;
}
static void pond_root_arch(void){
 if(abs_i(player.x+2800)>1400)return;
 // Ivy-covered bent root arch across observed path, open center.
 texture_tint=0x45672e;
 cat_nest_branch((Pos){-2830,0,5520},(Pos){-2800,-320,5640},240,145,67);
 cat_nest_branch((Pos){-2800,-320,5640},(Pos){-2740,-380,5940},145,125,70);
 cat_nest_branch((Pos){-2740,-380,5940},(Pos){-2790,-260,6230},125,110,65);
 cat_nest_branch((Pos){-2790,-260,6230},(Pos){-2830,0,6400},110,175,59);
 texture_tint=0;
 for(int i=0;i<17;i++){int y=-60-i*18,z=5580+i*13,x=-2820+(i&1)*60;
  Pos p={x,y,z};tri(p,(Pos){x-38,y-20,z+18},(Pos){x-8,y+30,z+35},(i&1)?0x216c2a:0x123b20);}
}
#include "pond_water_mesh.h"
/* Cache the same existing 40-edge decorative shore outline at load.
 * It remains separate from the provisional elliptical wet-contact rule. */
typedef struct{Pos inner,outer;} PondShore;
static PondShore pond_shore[40];
static int pond_shore_ready;
static void pond_init_shore(void){
 if(pond_shore_ready)return;
 for(int i=0;i<40;i++){
  int a=i*4096/40,k=4096+mul(143,isin(a*3))+mul(82,isin(a*5));
  // Cover the small rounding difference between the offline clipped water mesh
  // and the SDK fixed-point decorative ring. Only the visible inner rim moves.
  pond_shore[i].inner=(Pos){POND_X+mul(mul(POND_RX,k-24),icos(a)),-1,POND_Z+mul(mul(POND_RZ,k-24),isin(a))};
  pond_shore[i].outer=(Pos){POND_X+mul(mul(POND_RX,k+240),icos(a)),0,POND_Z+mul(mul(POND_RZ,k+240),isin(a))};
 }
 pond_shore_ready=1;
}
static void pond_shore_raw(ClipVert a,ClipVert b,ClipVert c){
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a.p,b.p,c.p,xy,&z))return;
 if(cull_back&&((xy[2]-xy[0])*(xy[5]-xy[1])-(xy[3]-xy[1])*(xy[4]-xy[0]))<=0)return;
 if(next+sizeof(POLY_G3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_G3*p=(POLY_G3*)next;setPolyG3(p);
 setRGB0(p,0,a.u,a.v);setRGB1(p,0,b.u,b.v);setRGB2(p,0,c.u,c.v);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);
 addPrim(db[active].ot+clamp(z+450,1,OT_LEN-1),p);next+=sizeof(*p);g_trace.polys++;
}
static void pond_shore_tri(ClipVert a,ClipVert b,ClipVert c){
 // Reuse existing near clip with green/blue as the two interpolated attributes.
 if(forest_mode!=1||(depth(a.p)>=104&&depth(b.p)>=104&&depth(c.p)>=104)){pond_shore_raw(a,b,c);return;}
 ClipVert in[3]={a,b,c},out[4];int n=nearclip(in,out);
 for(int i=1;i<n-1;i++)pond_shore_raw(out[0],out[i],out[i+1]);
}
static void pond_water(void){
 if(player.x>-3100)return;
 uint16_t old=tpage;tpage=getTPage(2,0,640,0);ground_pass=2;
 // Mesh grids are clipped against the irregular shore outline offline.
 for(int i=0;i<sizeof pond_water_mesh/sizeof pond_water_mesh[0];i++){
  const short *p=pond_water_mesh[i];int x=(p[0]+p[4]+p[8])/3,z=(p[1]+p[5]+p[9])/3;
  if(abs_i(x-player.x)>3500||abs_i(z-player.z)>2400||!coarse_visible(x,z,192))continue;
  ttri((Pos){p[0],-1,p[1]},(Pos){p[4],-1,p[5]},(Pos){p[8],-1,p[9]},p[2],p[3],p[6],p[7],p[10],p[11]);
 }
 // Native Gouraud transition inside the previous decorative ring footprint.
 for(int i=0;i<40;i++){
  int j=(i+1)%40;const PondShore*a=&pond_shore[i],*b=&pond_shore[j];
  if(!coarse_visible(a->inner.x,a->inner.z,250))continue;
  ClipVert p={a->inner,105,101},q={b->inner,105,101};
  ClipVert r={a->outer,43,38},t={b->outer,43,38};
  pond_shore_tri(p,q,r);pond_shore_tri(q,t,r);
 }
 ground_pass=0;tpage=old;
}
/* Textured green pads with broad curved radial lobes. The 16-point
 * outer ring encloses the same conservative support disc (r-16).
 * Small relief variations are visual only; all gameplay heights remain. */
static const signed char lily_rim_offset[16]={-7,-3,6,9,3,-2,7,10,4,-3,6,9,4,-1,7,3};
static const signed char lily_rim_height[16]={1,-1,-5,-3,0,-2,-5,-3,0,-2,-5,-3,0,-2,-4,-1};
typedef struct{Pos a,b,c;unsigned color;} PondPetal;
typedef struct{
 Pos center,rim[16],lower[16];
 unsigned char u[16],v[16];
 PondPetal flower[36];unsigned flowers;
} PondLeaf;
static PondLeaf pond_leaf[POND_LILIES];
static int pond_leaf_ready;
static void pond_add_petal(PondLeaf*l,Pos a,Pos b,Pos c,unsigned color){
 l->flower[l->flowers++]=(PondPetal){a,b,c,color};
}
static void pond_flower_init(PondLeaf*l,int x,int y,int z,int big){
 int h=big?105:64,w=big?63:43,stem=big?22:14;
 for(int i=0;i<6;i++){
  int a=i*683,b=(i+1)*683;
  Pos p={x+mul(5,icos(a)),y,z+mul(5,isin(a))},q={x+mul(5,icos(b)),y,z+mul(5,isin(b))};
  Pos r={x+mul(w/5,icos(a)),y-stem,z+mul(w/5,isin(a))},t={x+mul(w/5,icos(b)),y-stem,z+mul(w/5,isin(b))};
  unsigned color=(i&1)?0x15511c:0x237a2b;
  pond_add_petal(l,p,q,r,color);pond_add_petal(l,q,t,r,color);
 }
 for(int k=0;k<6;k++){
  int a=k*683+130,hh=h+(k%3-1)*(h/7);
  Pos base={x+mul(w/6,icos(a)),y-stem,z+mul(w/6,isin(a))};
  Pos left={x+mul(w,icos(a-250)),y-hh*3/5,z+mul(w,isin(a-250))};
  Pos right={x+mul(w,icos(a+250)),y-hh*3/5,z+mul(w,isin(a+250))};
  Pos fold={x+mul(w*4/5,icos(a)),y-hh/2,z+mul(w*4/5,isin(a))};
  Pos tip={x+mul(w*3/4,icos(a)),y-hh,z+mul(w*3/4,isin(a))};
  pond_add_petal(l,base,left,fold,0x102875);pond_add_petal(l,base,fold,right,0x17224f);
  pond_add_petal(l,left,tip,fold,(k&1)?0x397bc5:0x2858a8);pond_add_petal(l,fold,tip,right,(k&1)?0x1e3896:0x253cac);
 }
}
/* Static geometry/UV cache: compute once, not every rendered frame. */
static void pond_init_lilies(void){
 if(pond_leaf_ready)return;
 for(int i=0;i<POND_LILIES;i++){
  Lily m=pond_lilies[i];PondLeaf*l=&pond_leaf[i];
  l->center=(Pos){m.x,-m.h,m.z};l->flowers=0;
  for(int k=0;k<16;k++){
   int a=k*256+i*331,rr=m.r+lily_rim_offset[k];
   l->rim[k]=(Pos){m.x+mul(rr,icos(a)),-m.h+lily_rim_height[(k+i)%16],m.z+mul(rr,isin(a))};
   l->lower[k]=l->rim[k];l->lower[k].y+=10;
   int b=a+i*733;
   l->u[k]=31+mul(28,icos(b));l->v[k]=240+mul(14,isin(b));
  }
  if(i==0||i==2||i==3)pond_flower_init(l,m.x,-m.h,m.z,i==2);
 }
 pond_leaf_ready=1;
}
/* Raised blue mushroom, independently sculpted from C426/438/440/444/446.
 * The visual cap is elongated with a lowered rim and cyan tapered stalk.
 * Existing support centre/radius/height in pond_floor remain unchanged. */
typedef struct{Pos center,rim[16],side[16],lower[16],under,stem[3][8];} PondCap;
static PondCap pond_cap;
static int pond_cap_ready;
static const signed char cap_radius_offset[16]={2,6,3,-2,-4,2,6,4,-3,-5,1,7,3,-3,-2,4};
static const signed char cap_y_offset[16]={0,1,2,3,2,1,0,1,2,3,2,0,1,2,1,0};
static void pond_init_cap(void){
 if(pond_cap_ready)return;
 int x=-5410,z=5940;
 pond_cap.center=(Pos){x,-108,z};pond_cap.under=(Pos){x,-84,z};
 for(int k=0;k<16;k++){
  int a=k*256+96,rx=157+cap_radius_offset[k],rz=143+cap_radius_offset[(k+5)%16];
  int dx=mul(rx,icos(a)),dz=mul(rz,isin(a)),y=-106+cap_y_offset[k];
  pond_cap.rim[k]=(Pos){x+dx,y,z+dz};
  pond_cap.side[k]=(Pos){x+dx,-93+cap_y_offset[k],z+dz};
  pond_cap.lower[k]=(Pos){x+dx*3/4,-86+cap_y_offset[k]/2,z+dz*3/4};
 }
 const int radius[3]={12,9,22},height[3]={-18,-53,-85},offset[3]={8,3,0};
 for(int r=0;r<3;r++)for(int k=0;k<8;k++){
  int a=k*512;pond_cap.stem[r][k]=(Pos){x+offset[r]+mul(radius[r],icos(a)),height[r],z+mul(radius[r],isin(a))};
 }
 pond_cap_ready=1;
}
static unsigned cap_mix(unsigned a,unsigned b,int t){
 unsigned r=(((a>>16)&255)*(256-t)+((b>>16)&255)*t)>>8;
 unsigned g=(((a>>8)&255)*(256-t)+((b>>8)&255)*t)>>8;
 unsigned blue=((a&255)*(256-t)+(b&255)*t)>>8;
 return (r<<16)|(g<<8)|blue;
}
static int pond_cap_bias;
static void pond_cap_tri(Pos a,Pos b,Pos c,unsigned ca,unsigned cb,unsigned cc){
 // Match the native object ordering/near plane; no water ground bias.
 if(depth(a)<104||depth(b)<104||depth(c)<104){tri(a,b,c,cap_mix(cap_mix(ca,cb,128),cc,85));return;}
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if(next+sizeof(POLY_G3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_G3*p=(POLY_G3*)next;setPolyG3(p);
 setRGB0(p,ca>>16,(ca>>8)&255,ca&255);setRGB1(p,cb>>16,(cb>>8)&255,cb&255);setRGB2(p,cc>>16,(cc>>8)&255,cc&255);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);
 addPrim(db[active].ot+clamp(z+pond_cap_bias,1,OT_LEN-1),p);next+=sizeof(*p);g_trace.polys++;
}
static void pond_cap_quad(Pos a,Pos b,Pos c,Pos d,unsigned ca,unsigned cb,unsigned cc,unsigned cd){
 pond_cap_tri(a,b,c,ca,cb,cc);pond_cap_tri(b,d,c,cb,cd,cc);
}
static void pond_cap_draw(void){
 if(!coarse_visible(-5410,5940,170))return;
 const PondCap*p=&pond_cap;
 int dx=camera_eye.x+5410,dz=camera_eye.z-5940;
 // An elevated, spatially separated aerial view exposed the underlying
 // leaf in the cap centre. Keep the established normal/standing cap
 // ordering; use a local nearer bucket only in the separated aerial view.
 int px=player.x+5410,pz=player.z-5940;
 int top_bias=(!grounded&&player.y<-108&&px*px+pz*pz>200*200)?-7:0;
 // Dark indigo rim and violet centre, cool lower bevel.
 // C438/440/444 show deep indigo from the approach; C446 is a close
 // saturated violet top. A continuous view-scale color interpolation is
 // a provisional visual calibration, not an inferred gameplay light trigger.
 int shade=clamp(950-depth(p->center),0,320)*256/320;
 unsigned top=cap_mix(0x10005a,0x6003ed,shade),edge=cap_mix(0x02002c,0x20009c,shade);
 unsigned side=0x08004d,lower=camera_eye.y>p->under.y?0x034e9e:0x09184f,under=0x0b9ed2;
 for(int k=0;k<16;k++){
  int j=(k+1)%16;
  unsigned ca=edge+(k%4==0?8:0),cb=edge+(j%4==0?8:0);
  pond_cap_bias=top_bias;pond_cap_tri(p->center,p->rim[k],p->rim[j],top,ca,cb);
  int nx=p->rim[k].x+p->rim[j].x+10820,nz=p->rim[k].z+p->rim[j].z-11880;
  if(nx*dx+nz*dz>0){
   // The elevated top occludes its own curved side. Bias only the
   // local side faces back by three OT buckets to avoid triangular bleed.
   pond_cap_bias=3;pond_cap_quad(p->rim[k],p->rim[j],p->side[k],p->side[j],ca,cb,side,side);
   pond_cap_quad(p->side[k],p->side[j],p->lower[k],p->lower[j],side,side,lower,lower);
  }
  pond_cap_bias=3;if(camera_eye.y>p->under.y)pond_cap_tri(p->under,p->lower[j],p->lower[k],under,lower,lower);
 }
 pond_cap_bias=0;
 const unsigned stemcol[3]={0x115e84,0x24b1d5,0x0e83bd};
 for(int k=0;k<8;k++){
  int j=(k+1)%8,nx=p->stem[1][k].x+p->stem[1][j].x+10814,nz=p->stem[1][k].z+p->stem[1][j].z-11880;
  if(nx*dx+nz*dz>0)for(int r=0;r<2;r++)pond_cap_quad(p->stem[r][k],p->stem[r][j],p->stem[r+1][k],p->stem[r+1][j],stemcol[r],stemcol[r],stemcol[r+1],stemcol[r+1]);
 }
}
static void pond_lily_draw(void){
 if(player.x>-3300)return;
 uint16_t old=tpage;tpage=getTPage(2,0,704,0);
 for(int i=0;i<POND_LILIES;i++){
  Lily m=pond_lilies[i];if(!coarse_visible(m.x,m.z,m.r+10))continue;
  const PondLeaf*l=&pond_leaf[i];
  int dx=camera_eye.x-m.x,dz=camera_eye.z-m.z;
  for(int k=0;k<16;k++){
   int j=(k+1)%16;Pos p=l->rim[k],q=l->rim[j];
   ttri(l->center,p,q,31,240,l->u[k],l->v[k],l->u[j],l->v[j]);
   int nx=p.x+q.x-2*m.x,nz=p.z+q.z-2*m.z;
   if(nx*dx+nz*dz>0)
    quad(p,q,l->lower[k],l->lower[j],(k%4==0)?0x18471f:0x10361b);
  }
  for(unsigned k=0;k<l->flowers;k++){
   const PondPetal*f=&l->flower[k];tri(f->a,f->b,f->c,f->color);
  }
 }
 tpage=old;
 if(witch_mushrooms)pond_cap_draw();
}
static void pond_green_shape(void){
 if(player.x>-3800)return;
 int t=g_trace.frames%180,arc=t<50?mul(100,isin(t*2048/50)):0;
 int x=-4780-(t<50?t:50),y=-23-arc,z=5710+mul(45,isin(g_trace.frames*18));
 if(!coarse_visible(x,z,45))return;
 Pos a={x-24,y,z},b={x+25,y,z},c={x,y-44,z-10},d={x,y+12,z+11},e={x,y-8,z+35};
 tri(a,b,c,0x15591e);tri(a,c,e,0x1d7a29);tri(b,c,e,0x246315);tri(a,d,e,0x16482a);tri(b,d,e,0x2d9532);
}
static void pond_render(void){
 if(player.x>-1000)return;
 pond_ground();pond_water();pond_lily_draw();pond_green_shape();pond_root_arch();
 if(player.x<-1700&&player.x>-4450)for(int x=-2400;x>-4350;x-=84)for(int side=-1;side<=1;side+=2){
  int z=5950+side*(230+mul(80,isin(x*3)));
  if(abs_i(x-player.x)>1350||!coarse_visible(x,z,46))continue;
  tri((Pos){x-19,0,z},(Pos){x+17,0,z+8},(Pos){x+25,-40,z+side*25},0x16412d);
 }
 for(int i=0;i<POND_TREES;i++){Trunk t=pond_trees[i];
  if(abs_i(t.x-player.x)>1250||abs_i(t.z-player.z)>1400||!coarse_visible(t.x,t.z,t.r))continue;
  texture_tint=0x243b35;cat_nest_branch((Pos){t.x,0,t.z},(Pos){t.x,-t.h,t.z},t.r,t.r*3/4,42);texture_tint=0;
 }
 if(pond_wet&&alice_motion)for(int i=0;i<5;i++){
  int a=g_trace.frames*124+i*819;Pos p={player.x+mul(75,icos(a)),player.y-8-(i&1)*6,player.z+mul(75,isin(a))};cat_star(p,9,0x8dd3d5);}
}
