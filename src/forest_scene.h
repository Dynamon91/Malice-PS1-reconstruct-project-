/*
 * Local independent reconstruction of the blue forest path, reference A.
 * Ground patch from manually marked contour at 108.75s and approximate
 * pinhole back-projection. Elevated meshes and all collisions are estimates.
 * It is NOT the whole source level; the source montage cuts at 118.95s.
 */
typedef struct {short x,z,r,h;} Trunk;
static const Trunk trunks[]={
 {-920,932,105,1240},{590,350,195,1320},{-750,1350,120,1330},{-280,1520,125,1330},
 {420,1430,105,1270},{795,1550,115,1370},{1150,1720,110,1250},{-1120,-105,160,1190},
 {-1170,570,120,1200},{1240,880,155,1200},{-620,-330,110,1250},{900,-280,125,1200}
};
static uint16_t groundpage,barkpage,podpage,hudpage;

static void f_texquad(Pos a,Pos b,Pos c,Pos d,int u0,int v0,int u1,int v1) {
 ttri(a,b,c,u0,v0,u1,v0,u0,v1);
 ttri(b,d,c,u1,v0,u1,v1,u0,v1);
}
static int coarse_visible(int x,int z,int r){
 int d=depth((Pos){x,0,z});
 int h=((view.m[0][0]*x+view.m[0][2]*z)>>12)+view.t[0];
 // Keep exact old culling at the default lens. The scripted wide
 // conversation must not discard a visible horizontal tile.
 if(d+r<=104)return 0;
 if(camera_focal==210)return abs_i(h)<(d+r)*3/4+r;
 // Algebraically identical integer bound without per-tile MIPS division.
 return (abs_i(h)-r+1)*camera_focal<=(d+r)*160;
}
static void forest_ground_tile(int ix,int iz,int step){
 int x=-1280+ix*160,z=-768+iz*160,w=step*160;
 if(!coarse_visible(x+w/2,z+w/2,w))return;
 f_texquad((Pos){x,0,z},(Pos){x+w,0,z},(Pos){x,0,z+w},(Pos){x+w,0,z+w},ix*16,iz*16,(ix+step)*16-1,(iz+step)*16-1);
}
static void forest_ground(void){
 uint16_t save=tpage;tpage=groundpage;ground_pass=1;
 // Adaptive tessellation: near tiles and path detailed; distant tiles coarser.
 for(int iz=0;iz<16;iz+=2)for(int ix=0;ix<16;ix+=2){
  int x=-1280+ix*160,z=-768+iz*160;
  if(abs_i(x+160-player.x)<650&&abs_i(z+160-player.z)<850){
   for(int a=0;a<2;a++)for(int b=0;b<2;b++)forest_ground_tile(ix+a,iz+b,1);
  }else forest_ground_tile(ix,iz,2);
 }
 tpage=save;ground_pass=0;
}
enum{TRUNK_RINGS=7,TRUNK_COUNT=sizeof trunks/sizeof trunks[0]};
static Pos trunk_mesh[TRUNK_COUNT][TRUNK_RINGS][8];
/* The day horizon reuses the upper VRAM pages occupied by the
 * forest bark and pod. Re-upload on scene entry. */
static void forest_reload_shared(void){
 RECT b={768,0,64,64},p={832,0,64,64},h={896,0,64,32};
 DrawSync(0);LoadImage(&b,(const uint32_t*)forest_bark_tex);DrawSync(0);
 LoadImage(&p,(const uint32_t*)forest_pod_tex);DrawSync(0);
 LoadImage(&h,(const uint32_t*)forest_hud_tex);DrawSync(0);
}
/* Restore only overwritten normal Alice face tiles when returning
 * to the A study. The day horizon/fade pages share both slots; cat
 * bark shares the blinking tile. Never reload while cat/day is active. */
static __attribute__((noinline)) void forest_restore_face(void){
 if(!forest_face_dirty)return;
 RECT open={704,0,64,64},blink={704,64,64,64};
 if(forest_face_dirty&1){DrawSync(0);LoadImage(&open,(const uint32_t*)alice_face_tex);DrawSync(0);}
 if(forest_face_dirty&2){DrawSync(0);LoadImage(&blink,(const uint32_t*)alice_blink_tex);DrawSync(0);}
 forest_face_dirty=0;
}
static void forest_mesh_init(void){
 static const short cs[8]={4096,2896,0,-2896,-4096,-2896,0,2896},sn[8]={0,2896,4096,2896,0,-2896,-4096,-2896};
 for(int k=0;k<TRUNK_COUNT;k++){
  Trunk t=trunks[k];
  for(int j=0;j<TRUNK_RINGS;j++)for(int i=0;i<8;i++){
   int h=j==0?0:j==1?100:100+(t.h-100)*(j-1)/(TRUNK_RINGS-2);
   int radius=j==0?t.r*6/5:t.r-(t.r/3)*(j-1)/(TRUNK_RINGS-2);
   trunk_mesh[k][j][i]=(Pos){t.x+mul(radius,cs[i])+(j>1?12:0),-h,t.z+mul(radius,sn[i])};
  }
 }
}
static void forest_trunk(int idx){
 Trunk t=trunks[idx];uint16_t save=tpage;tpage=barkpage;
 Pos (*r)[8]=trunk_mesh[idx];
 enum{RINGS=TRUNK_RINGS};
 // Subdivide vertical planes to reduce depth sorting and clip artifacts
 // during close camera movement.
 cull_back=1;
 static const short nx[8]={4096,1697,-1697,-4096,-4096,-1697,1697,4096},nz[8]={1697,4096,4096,1697,-1697,-4096,-4096,-1697};
 int ex=camera_eye.x-t.x,ez=camera_eye.z-t.z,near=ex*ex+ez*ez<(t.r*2)*(t.r*2),stride=abs_i(ex)+abs_i(ez)>1350?2:1;
 for(int j=0;j<RINGS-1;j+=stride)for(int i=0;i<8;i++){
  int k=(i+1)&7,jj=j+stride;
  if(!near&&ex*nx[i]+ez*nz[i]<0)continue;
  if(depth(r[j][i])<70&&depth(r[j][k])<70)continue;
  f_texquad(r[jj][i],r[jj][k],r[j][i],r[j][k],(i&1)*32,0,(i&1)*32+31,63);
 }
 cull_back=0;tpage=save;
 // Small flared dark roots, not large triangles crossing the floor.
 for(int i=0;i<5;i++){
  int a=i*819;
  Pos p={t.x+mul(t.r*3/2,icos(a)),0,t.z+mul(t.r*3/2,isin(a))};
  tri(p,r[0][i],r[1][i],0x293535);tri(p,r[1][i],r[0][(i+1)&7],0x303b37);
 }
}
static void forest_pod(void){
 // Approximate hanging vessel with its decorated band; no ground-plane
 // correspondence is used for height. Center/height are interpreted.
 const int x=30,z=869;const int h[]={-785,-640,-440,-280,-130,-65};
 const int r[]={32,90,166,180,125,30};Pos a[6][8];
 uint16_t save=tpage;
 for(int j=0;j<6;j++)for(int i=0;i<8;i++){int v=i*512;a[j][i]=(Pos){x+mul(r[j],icos(v)),h[j],z+mul(r[j],isin(v))};}
 cull_back=1;
 for(int j=0;j<5;j++)for(int i=0;i<8;i++){
  int k=(i+1)&7;unsigned c=tint(j==0?0x566571:j==4?0x34354c:0x435169,200+mul(48,icos(i*512)));
  if(j==2){tpage=podpage;f_texquad(a[j][i],a[j][k],a[j+1][i],a[j+1][k],(i&1)*32,0,(i&1)*32+31,63);}
  else quad(a[j][i],a[j][k],a[j+1][i],a[j+1][k],c);
 }
 cull_back=0;tpage=save;
}
static void forest_barrier(void){
 // Observable red/white striped warning sign, two light angled legs.
 int x=1060,z=1380;
 for(int i=0;i<9;i++){
  int l=x-245+i*54,r=l+54;
  quad((Pos){l,-235,z},(Pos){r,-235,z},(Pos){l-25,-145,z},(Pos){r-25,-145,z},(i&1)?0xa52d35:0xc2c5cb);
 }
 for(int s=-1;s<=1;s+=2){
  int a=x+s*155;
  quad((Pos){a-11,-149,z},(Pos){a+11,-149,z},(Pos){a-23,0,z+30},(Pos){a+2,0,z+30},0x9ca5c3);
 }
}
static void forest_bat(int i,int ticks){
 int ph=(ticks*50+i*1370)&4095;int x=180+i*280+mul(105,isin(ph)),z=1000+i*110+mul(90,icos(ph));
 int y=-205+mul(45,isin(ph*2)),w=mul(68,isin(ph*3));
 Pos p={x,y,z},q={x,y+40,z+5},a={x-85,y+w-20,z+12},b={x-52,y+32,z+4},c={x+85,y+w-20,z+12},d={x+52,y+32,z+4};
 tri(p,a,b,0x5389b5);tri(q,p,b,0x386f99);tri(p,c,d,0x6bb2d4);tri(p,q,d,0x3c7ba9);
 tri((Pos){x-12,y-17,z},(Pos){x+12,y-17,z},q,0x9bc7dc);
}
static int forest_solid(int x,int z){
 for(int i=0;i<(int)(sizeof trunks/sizeof trunks[0]);i++){
  int dx=x-trunks[i].x,dz=z-trunks[i].z,r=trunks[i].r;
  if(dx*dx+dz*dz<(r+25)*(r+25))return 1;
 }
 if(abs_i(x-1060)<265&&abs_i(z-1380)<45)return 1;
 return 0;
}
static const short grass_edge[][2]={{-436,736},{-296,954},{-24,1000},{331,1073},{715,1266},{1001,1236},{851,889},{601,591},{413,444},{203,312},{20,283},{-147,322},{-301,432},{-384,534}};
static void forest_grass(void){
 for(int i=0;i<14;i++){
  int k=(i+1)%14,dx=grass_edge[k][0]-grass_edge[i][0],dz=grass_edge[k][1]-grass_edge[i][1];
  int n=(abs_i(dx)+abs_i(dz))/110+1;
  for(int j=0;j<n;j++){
   int x=grass_edge[i][0]+dx*j/n,z=grass_edge[i][1]+dz*j/n;
   if(!coarse_visible(x,z,46)||abs_i(x-player.x)>1000||abs_i(z-player.z)>1300)continue;
   Pos a={x-12,0,z},b={x+10,0,z+4},c={x-18,-43,z-9},d={x+22,-32,z+10};
   tri(a,b,c,0x285e70);tri(a,b,d,0x30798b);tri((Pos){x,0,z-9},(Pos){x,0,z+13},(Pos){x+8,-38,z+22},0x214f65);
  }
 }
}
static void forest_render(void){
 forest_ground();forest_grass();
 for(int i=0;i<(int)(sizeof trunks/sizeof trunks[0]);i++){
  if(abs_i(trunks[i].x-player.x)<1550&&abs_i(trunks[i].z-player.z)<1700)if(coarse_visible(trunks[i].x,trunks[i].z,trunks[i].r*2))forest_trunk(i);
 }
 forest_pod();forest_barrier();
 for(int i=0;i<3;i++)forest_bat(i,g_trace.frames);
}

static void forest_shadow(void){
 // Grounded contact ellipse, offset height is deliberate to avoid a coplanar surface.
 int x=player.x,z=player.z;
 for(int i=0;i<10;i++){
  int a=i*4096/10,b=(i+1)*4096/10;
  tri((Pos){x,-2,z},(Pos){x+mul(37,icos(a)),-2,z+mul(25,isin(a))},(Pos){x+mul(37,icos(b)),-2,z+mul(25,isin(b))},0x122839);
 }
}
static void forest_hud(void){
 if(forest_sign&&next+sizeof(TILE)<db[active].packets+PACKET_LEN){
  TILE*b=(TILE*)next;setTile(b);setRGB0(b,18,26,44);setXY0(b,18,151);setWH(b,286,40);addPrim(db[active].ot,b);next+=sizeof(*b);
 }

 if(next+sizeof(POLY_FT4)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_FT4*p=(POLY_FT4*)next;setPolyFT4(p);setRGB0(p,128,128,128);
 setXY4(p,18,11,82,11,18,43,82,43);setUV4(p,0,0,63,0,0,31,63,31);
 p->tpage=hudpage;p->clut=0;addPrim(db[active].ot,p);next+=sizeof(*p);
}
