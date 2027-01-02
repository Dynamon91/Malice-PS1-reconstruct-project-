/* C 6/1/5 normal Alice and shoulder-carried Bat visual study.
 * Independently authored local geometry; no original mesh or texture data.
 * Build-specific: older A/B forest study retains its original model.
 */
#include "day_alice_textures.h"
#include "day_alice_half_lid_texture.h"
#include "day_alice_hair_texture.h"
#include "day_alice_clothing_texture.h"
#include "day_alice_boot_texture.h"
static uint16_t day_alice_facepage,day_alice_blinkpage,day_bat_woodpage,day_bat_metalpage,day_alice_hairpage,day_alice_clothingpage;
/* Independent early daylight palette changes, at the same original
 * hair VRAM coordinates. The later route and all other forms retain
 * their original texture and local shade. */
static unsigned day_hair_material_level;
/* Local directional head light, set only while rendering the lunar corridor. */
static int moon_head_light_x,moon_head_light_z;
/* Reuse the reconstructed local light direction over the existing body
 * facet rings. Cache only when the world-derived direction changes. */
static int moon_cloth6[6],moon_cloth8[8],moon_cloth_front;
static int moon_cloth_last_x=32767,moon_cloth_last_z=32767;
static __attribute__((noinline)) void moon_cloth_light_update(void){
 int x=moon_head_light_x,z=moon_head_light_z;
 if(x==moon_cloth_last_x&&z==moon_cloth_last_z)return;
 moon_cloth_last_x=x;moon_cloth_last_z=z;
 for(int i=0;i<6;i++){int a=(i*4096+2048)/6;moon_cloth6[i]=clamp((mul(x,icos(a))+mul(z,isin(a)))*3/4,-16,16);}
 for(int i=0;i<8;i++){int a=i*512+256;moon_cloth8[i]=clamp((mul(x,icos(a))+mul(z,isin(a)))*3/4,-16,16);}
 moon_cloth_front=clamp(z*3/4,-16,16);
}

static uint16_t day_alice_half_lid_page;
static void day_alice_half_lid_load(void){
 RECT r={896,32,64,32};DrawSync(0);LoadImage(&r,(const uint32_t*)day_alice_half_lid);DrawSync(0);
 day_alice_half_lid_page=getTPage(2,0,896,0);
}
static __attribute__((noinline)) void day_early_hair_update(int allowed){
 unsigned level=0;
 if(allowed&&day_mode&&!day_riding&&!day_hurt_timer){
  level=player.z<1560?2:player.z<1800?1:0;
 }
 if(level==day_hair_material_level)return;
 RECT r={960,448,64,64};
 const uint16_t *src=level==2?day_alice_hair_warm:level==1?day_alice_hair_half:day_alice_hair;
 DrawSync(0);LoadImage(&r,(const uint32_t*)src);DrawSync(0);day_hair_material_level=level;
}
static void day_alice_load(void){
 day_hair_material_level=0;
 RECT f={832,448,64,64},b={896,448,64,64},w={640,448,64,64},m={704,448,64,64},h={960,448,64,64},c={960,320,64,64};
 DrawSync(0);LoadImage(&f,(const uint32_t*)day_alice_face);DrawSync(0);
 LoadImage(&b,(const uint32_t*)day_alice_blink);DrawSync(0);
 LoadImage(&w,(const uint32_t*)day_bat_wood);DrawSync(0);
 LoadImage(&m,(const uint32_t*)day_bat_metal);DrawSync(0);
 LoadImage(&h,(const uint32_t*)day_alice_hair);DrawSync(0);
 LoadImage(&c,(const uint32_t*)day_alice_clothing);DrawSync(0);
 RECT shoe={704,136,32,32};LoadImage(&shoe,(const uint32_t*)day_alice_boot);DrawSync(0);
 day_alice_facepage=getTPage(2,0,832,256);day_alice_blinkpage=getTPage(2,0,896,256);
 day_bat_woodpage=getTPage(2,0,640,256);day_bat_metalpage=getTPage(2,0,704,256);day_alice_hairpage=getTPage(2,0,960,256);day_alice_clothingpage=getTPage(2,0,960,256);
}
// Angular UVs are attached to the head vertices. The old planar x mapping
// compressed the outer eye toward the side and made it disappear in profile.
static void day_a_face_tri(Pos a,Pos b,Pos c,int ua,int ub,int uc,int bob,int shade){
 uint16_t saved=tpage;int os=texture_shade,ot=texture_tint;
 tpage=alice_blink?day_alice_blinkpage:day_alice_facepage;texture_shade=shade;
 texture_tint=day_hurt_timer&&(day_hurt_timer&4)?0xff5555:0;
 ttri(alice_local(a.x,a.y,a.z),alice_local(b.x,b.y,b.z),alice_local(c.x,c.y,c.z),
 ua,192+clamp((a.y+194+bob)*63/78,0,63),
 ub,192+clamp((b.y+194+bob)*63/78,0,63),
 uc,192+clamp((c.y+194+bob)*63/78,0,63));
 tpage=saved;texture_shade=os;texture_tint=ot;
}
/* Only the two face rows covering the eyes switch to the intermediate lid.
 * All other face rows keep their existing texture. */ 
static __attribute__((noinline)) void day_a_half_tri(Pos a,Pos b,Pos c,int ua,int ub,int uc,int bob,int shade){
 uint16_t saved=tpage;int os=texture_shade,ot=texture_tint;
 tpage=day_alice_half_lid_page;texture_shade=shade;texture_tint=0;
 ttri(alice_local(a.x,a.y,a.z),alice_local(b.x,b.y,b.z),alice_local(c.x,c.y,c.z),
 ua,32+clamp((a.y+194+bob)*63/78-23,0,31),
 ub,32+clamp((b.y+194+bob)*63/78-23,0,31),
 uc,32+clamp((c.y+194+bob)*63/78-23,0,31));
 tpage=saved;texture_shade=os;texture_tint=ot;
}
static int day_face_u(int i){
 // Facial arc 337.5° -> 202.5° wraps around both temples; the front is U31.
 int k=(i+1)&15;return 63-clamp(k,0,10)*63/10;
}
static void day_a_hair_tri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2,int shade){
 uint16_t saved=tpage;int os=texture_shade,ot=texture_tint;
 tpage=day_alice_hairpage;texture_shade=shade;
 texture_tint=day_hurt_timer&&(day_hurt_timer&4)?0xff5555:0;
 ttri(alice_local(a.x,a.y,a.z),alice_local(b.x,b.y,b.z),alice_local(c.x,c.y,c.z),u0,192+v0,u1,192+v1,u2,192+v2);
 tpage=saved;texture_shade=os;texture_tint=ot;
}
static void day_a_hair_quad(Pos a,Pos b,Pos c,Pos d,int u0,int u1,int v0,int v1,int shade){
 day_a_hair_tri(a,b,c,u0,v0,u1,v0,u0,v1,shade);
 day_a_hair_tri(b,d,c,u1,v0,u1,v1,u0,v1,shade);
}
static void day_a_head_pose(int bob,int lean){
 // Profile study C730 + user-10/11: wider cheek arc and a small forward
 // muzzle/nose plane; angular face UVs extend one facet behind each temple.
 // Band remains integrated. The head is a closed native low-poly shell.
 enum {R=8,N=16};
 const int rx[R]={14,22,26,28,32,32,30,22},rz[R]={16,22,25,27,29,30,27,20};
 const int yy[R]={-199,-194,-192,-184,-165,-148,-132,-122},zc[R]={-2,-2,-1,-1,3,6,10,10};
 int half_lid=day_mode&&!day_riding&&!day_hurt_timer&&alice_blink&&(g_trace.frames%115<111||g_trace.frames%115==114);
 int savedblink=alice_blink;if(half_lid)alice_blink=0;
 Pos ring[R][N],top={0,-207-bob,-3+lean},chin={0,-119-bob,12+lean};
 for(int j=0;j<R;j++)for(int i=0;i<N;i++){
  int ang=i*4096/N,front=isin(ang),zp=mul(rz[j],front)+zc[j];
  // C729.8–730.2: slightly stronger central bridge and tip, gently
  // projecting the nearby brow and cheek planes without a separate nose
  // primitive. Keep the existing closed 16-sided low-poly shell and UVs.
  if(j==4&&i==4)zp+=2;
  if(j==4&&(i==3||i==5))zp+=1;
  if(j==5&&i==4)zp+=11;
  if(j==5&&(i==3||i==5))zp+=3;
  if(j==6&&(i==3||i==4||i==5))zp+=6;
  int xx=mul(rx[j],icos(ang));
  // Volume beneath the integrated temple lock: broad upper root,
  // taper at the cheek. Keep the existing closed head shell.
  if(j>=3&&j<=6){
   int bulge=j==3?2:j==4?5:j==5?4:2;
   if(i==0||i==8)xx+=i==0?bulge:-bulge;
   else if(i==1||i==15)xx+=bulge/2;
   else if(i==7||i==9)xx-=bulge/2;
  }
  ring[j][i]=(Pos){xx,yy[j]-bob,zp+lean};
 }
 for(int i=0;i<N;i++){
  int n=(i+1)%N,face=i==15||i<9,shade=100+mul(24,icos(i*256-1024));
  int u0=(i%8)*63/8,u1=(i%8+1)*63/8,fu0=day_face_u(i),fu1=day_face_u(n);
  int fshade=118+mul(10,isin(i*256+128));
  if(moon_mode){int d=clamp(mul(moon_head_light_x,icos(i*256+128))+mul(moon_head_light_z,isin(i*256+128)),-22,22);
   fshade=clamp(fshade+d,55,155);shade=clamp(shade+d*3/4,50,145);
  }
  int old=cull_back;cull_back=0;
  day_a_hair_tri(top,ring[0][i],ring[0][n],(u0+u1)/2,0,u0,11,u1,11,shade);
  cull_back=old;
  for(int j=0;j<R-1;j++){
   if(j==2){
    // Source C730 and user still 10: narrow cyan highlight over a
    // vivid blue forehead band. Use the otherwise unaddressed first
    // eight rows of the existing face atlas; same two closed facets.
    // Keep the existing red damage-flash response; multiplying the
    // new blue texture by red alone would leave a dark blue band.
    if(day_hurt_timer&&(day_hurt_timer&4)){
     unsigned col=tint(0x3976d8,213+mul(36,isin(i*256)));
     a_quad(ring[j][i],ring[j][n],ring[j+1][i],ring[j+1][n],col);
     continue;
    }
    uint16_t save=tpage;int os=texture_shade,ot=texture_tint;
    tpage=day_alice_facepage;texture_shade=fshade;texture_tint=0;
    Pos a=ring[j][i],b=ring[j][n],c=ring[j+1][i],d=ring[j+1][n];
    ttri(alice_local(a.x,a.y,a.z),alice_local(b.x,b.y,b.z),alice_local(c.x,c.y,c.z),0,192,63,192,0,199);
    ttri(alice_local(b.x,b.y,b.z),alice_local(d.x,d.y,d.z),alice_local(c.x,c.y,c.z),63,192,63,199,0,199);
    tpage=save;texture_shade=os;texture_tint=ot;
   }else if(face&&j>=3){
    if(half_lid&&(j==4||j==5)){
     day_a_half_tri(ring[j][i],ring[j][n],ring[j+1][i],fu0,fu1,fu0,bob,fshade);
     day_a_half_tri(ring[j][n],ring[j+1][n],ring[j+1][i],fu1,fu1,fu0,bob,fshade);
     continue;
    }
    day_a_face_tri(ring[j][i],ring[j][n],ring[j+1][i],fu0,fu1,fu0,bob,fshade);
    day_a_face_tri(ring[j][n],ring[j+1][n],ring[j+1][i],fu1,fu1,fu0,bob,fshade);
   }else day_a_hair_quad(ring[j][i],ring[j][n],ring[j+1][i],ring[j+1][n],u0,u1,j*63/(R-1),(j+1)*63/(R-1),shade);
  }
  if(face)day_a_face_tri(chin,ring[R-1][n],ring[R-1][i],(fu0+fu1)/2,fu1,fu0,bob,fshade);
  else day_a_hair_tri(chin,ring[R-1][n],ring[R-1][i],(u0+u1)/2,63,u1,61,u0,61,shade);
 }
 // The temple lock now wraps the closed textured shell instead of
 // drawing three intersecting, detached side triangles.
 alice_blink=savedblink;
}
static void day_a_head(int bob){day_a_head_pose(bob,0);}
// Small exact integer square root for a local fixed-point tangent frame.
static int day_hair_sqrt(int n){
 unsigned x=(unsigned)n,b=1u<<30,r=0;
 while(b>x)b>>=2;
 while(b){if(x>=r+b){x-=r+b;r=(r>>1)+b;}else r>>=1;b>>=2;}return (int)r;
}
static void day_a_tail(int side,int bob,int sway,int lean){
 // C and user-10/11: a narrow tied root, high broad angular crown,
 // then a compact thick lobe swept behind the head. Cross sections
 // are normal to the 3D tangent, not planes slanted only in XY.
 enum {R=7,N=8};
 Pos c[R]={
  {side*23,-186-bob,-5},
  {side*29,-199-bob+sway,-9},
  {side*36,-219-bob+sway,-14},
  {side*42,-211-bob+sway*2,-23-sway/2},
  {side*45,-196-bob+sway*2,-32-sway},
  {side*45,-185-bob+sway*3,-40-sway},
  {side*43,-178-bob+sway*3,-45-sway}};
 // The visible distal lobe sweeps backward/outward and tapers to a
 // compact angular end rather than the earlier rounded vertical tip.
 int w[R]={5,7,10,14,14,11,7},dep[R]={6,8,12,15,14,11,7};Pos r[R][N];
 for(int j=0;j<R;j++)c[j].z+=lean;
 for(int j=0;j<R;j++){
  int a=j?j-1:j,b=j==R-1?j:j+1,tx=c[b].x-c[a].x,ty=c[b].y-c[a].y,tz=c[b].z-c[a].z;
  int p=day_hair_sqrt(tx*tx+ty*ty),l=day_hair_sqrt(tx*tx+ty*ty+tz*tz);
  if(!p)p=1;if(!l)l=1;
  int ux=-ty*4096/p,uy=tx*4096/p;
  int vx=-tz*tx*4096/(l*p),vy=-tz*ty*4096/(l*p),vz=p*4096/l;
  for(int k=0;k<N;k++){
   int ang=k*4096/N,m=mul(w[j],icos(ang)),n=mul(dep[j],isin(ang));
   // Sharper folded cross section for the angular hair reference.
   if(k&1){m=m*141/100;n=n*141/100;}
   r[j][k]=(Pos){c[j].x+mul(m,ux)+mul(n,vx),c[j].y+mul(m,uy)+mul(n,vy),c[j].z+mul(n,vz)};
  }
 }
 int old=cull_back;cull_back=0;
 // Narrow gold strip on the binding, not a long yellow lock.
 Pos gold[N];
 for(int k=0;k<N;k++)gold[k]=(Pos){(r[0][k].x+r[1][k].x*2)/3,(r[0][k].y+r[1][k].y*2)/3,(r[0][k].z+r[1][k].z*2)/3};
 for(int k=0;k<N;k++){
  int n=(k+1)%N,light=207+mul(37,isin(k*512));
  day_a_hair_quad(r[0][k],r[0][n],gold[k],gold[n],k*63/N,(k+1)*63/N,0,8,105);
  a_quad(gold[k],gold[n],r[1][k],r[1][n],tint(0xe4b52c,light));
 }
 for(int j=1;j<R-1;j++)for(int k=0;k<N;k++){
  int n=(k+1)%N,shade=110+mul(25,icos(k*4096/N-1024));
  day_a_hair_quad(r[j][k],r[j][n],r[j+1][k],r[j+1][n],k*63/N,(k+1)*63/N,(j-1)*63/(R-2),j*63/(R-2),shade);
 }
 for(int k=0;k<N;k++)day_a_hair_tri(c[R-1],r[R-1][(k+1)%N],r[R-1][k],(k*2+1)*63/(N*2),63,(k+1)*63/N,61,k*63/N,61,100);
 cull_back=old;
}
static Pos day_bat_point(Pos grip,int len,int x,int y,int ang,int drop){
 int cs=icos(ang),sn=isin(ang),cd=icos(drop),sd=isin(drop);
 int a=mul(len,cd)-mul(y,sd);
 return (Pos){grip.x+mul(a,sn)+mul(x,cs),grip.y+mul(len,sd)+mul(y,cd),grip.z-mul(a,cs)+mul(x,sn)};
}
static void day_bat_texquad(Pos a,Pos b,Pos c,Pos d,uint16_t page,int shade){
 uint16_t old=tpage;int os=texture_shade,ot=texture_tint;tpage=page;texture_shade=shade;texture_tint=0;
 ttri(alice_local(a.x,a.y,a.z),alice_local(b.x,b.y,b.z),alice_local(c.x,c.y,c.z),0,192,63,192,0,255);
 ttri(alice_local(b.x,b.y,b.z),alice_local(d.x,d.y,d.z),alice_local(c.x,c.y,c.z),63,192,63,255,0,255);
 tpage=old;texture_shade=os;texture_tint=ot;
}
static void day_bat_endtri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2,int shade){
 uint16_t old=tpage;int os=texture_shade,ot=texture_tint;
 tpage=day_bat_woodpage;texture_shade=shade;texture_tint=0;
 ttri(alice_local(a.x,a.y,a.z),alice_local(b.x,b.y,b.z),alice_local(c.x,c.y,c.z),u0,192+v0,u1,192+v1,u2,192+v2);
 tpage=old;texture_shade=os;texture_tint=ot;
}
static void day_bat_shaft(Pos a,Pos b,Pos c,Pos d,int v0,int v1,int shade){
 // The reserve atlas tile is independent art, not copied footage.
 uint16_t old=tpage;int os=texture_shade,ot=texture_tint;
 tpage=day_alice_clothingpage;texture_shade=shade;texture_tint=0;
 ttri(alice_local(a.x,a.y,a.z),alice_local(b.x,b.y,b.z),alice_local(c.x,c.y,c.z),48,96+v0,63,96+v0,48,96+v1);
 ttri(alice_local(b.x,b.y,b.z),alice_local(d.x,d.y,d.z),alice_local(c.x,c.y,c.z),63,96+v0,63,96+v1,48,96+v1);
 tpage=old;texture_shade=os;texture_tint=ot;
}
/* Local visual-only contact limit for the independently reconstructed
 * blue escort corridor. Never change attack timers, grip or hit logic.
 * Bound actual transformed shaft/collar/tip vertices in world-space
 * and adjust the visual pitch only when they would cross a panel. */
/* Exact integer transform, with the fixed ring coordinates pre-expanded
 * and the four trigonometric values cached once per candidate pitch. */
static const signed char escort_bat_points[52][3]={
 {-12,-2,-5},
 {-12,2,-5},
 {-12,4,-2},
 {-12,5,2},
 {-12,2,5},
 {-12,-2,5},
 {-12,-5,2},
 {-12,-4,-2},
 {9,-3,-7},
 {9,3,-7},
 {9,6,-3},
 {9,7,3},
 {9,3,7},
 {9,-3,7},
 {9,-7,3},
 {9,-6,-3},
 {24,-4,-10},
 {24,4,-10},
 {24,9,-4},
 {24,10,4},
 {24,4,10},
 {24,-4,10},
 {24,-10,4},
 {24,-9,-4},
 {54,-11,-26},
 {54,11,-26},
 {54,24,-12},
 {54,26,12},
 {54,11,26},
 {54,-11,26},
 {54,-26,12},
 {54,-24,-12},
 {77,-14,-34},
 {77,14,-34},
 {77,31,-15},
 {77,34,15},
 {77,14,34},
 {77,-14,34},
 {77,-34,15},
 {77,-31,-15},
 {86,-13,-32},
 {86,13,-32},
 {86,29,-14},
 {86,32,14},
 {86,13,32},
 {86,-13,32},
 {86,-32,14},
 {86,-29,-14},
 {72,0,-41},
 {72,0,41},
 {-12,0,0},
 {86,0,0}
};
static int escort_bat_clear(Pos grip,int angle,int drop){
 int xmin=32767,xmax=-32767,zmin=32767,zmax=-32767;
 int cs=icos(angle),sn=isin(angle),cd=icos(drop),sd=isin(drop);
 int ac=alice_cs,as=alice_sn;
 for(int k=0;k<52;k++){
  int len=escort_bat_points[k][0],x0=escort_bat_points[k][1],y0=escort_bat_points[k][2];
  int a=mul(len,cd)-mul(y0,sd);
  int x=grip.x+mul(a,sn)+mul(x0,cs),z=grip.z-mul(a,cs)+mul(x0,sn);
  if(forest_mode){x=x*5/4;z=z*5/4;}
  int wx=player.x+mul(ac,x)+mul(as,z),wz=player.z-mul(as,x)+mul(ac,z);
  if(wx<xmin)xmin=wx;if(wx>xmax)xmax=wx;if(wz<zmin)zmin=wz;if(wz>zmax)zmax=wz;
 }
 if(zmax<4340||zmin>5050)return 1;
 return xmin>=-258&&xmax<=258;
}
static __attribute__((noinline)) int escort_bat_contact_drop(Pos grip,int angle,int drop){
 if(escort_bat_clear(grip,angle,drop))return drop;
 int sign=drop>0?1:-1,target=sign*1024;
 for(int k=1;k<=8;k++){int trial=drop+(target-drop)*k/8;if(escort_bat_clear(grip,angle,trial))return trial;}
 return target;
}
static void day_a_bat(Pos grip,int angle,int drop){
 // Later C1308/1332/1348 plus user-11 side view: tapered olive timber
 // from the grip, silver embossed head collar and faceted cut end.
 // The physical extent and grip/attack logic are unchanged.
 if(escort_mode&&(day_slash_timer||day_quake_timer)&&player.z>=4160&&player.z<=5230&&abs_i(player.x)>70)drop=escort_bat_contact_drop(grip,angle,drop);
 enum {N=8,R=6};
 const int dist[R]={-12,9,24,54,77,86},rad[R]={5,7,10,26,34,32};
 const int px[N]={-13,13,28,30,13,-13,-30,-28},py[N]={-30,-30,-14,14,30,30,14,-14};
 Pos r[R][N];
 for(int j=0;j<R;j++)for(int k=0;k<N;k++)
  r[j][k]=day_bat_point(grip,dist[j],px[k]*rad[j]/30,py[k]*rad[j]/30,angle,drop);
 int old=cull_back;cull_back=0;
 for(int j=0;j<R-1;j++)for(int k=0;k<N;k++){
  int n=(k+1)%N,shade=112+mul(18,isin(k*512));
  if(j==0){
   a_quad(r[j][k],r[j][n],r[j+1][k],r[j+1][n],tint(0x92602a,215+mul(38,isin(k*512))));
  }else if(j<=2){
   day_bat_shaft(r[j][k],r[j][n],r[j+1][k],r[j+1][n],(j-1)*31/2,j*31/2,shade);
  }else if(j==3){
   day_bat_texquad(r[j][k],r[j][n],r[j+1][k],r[j+1][n],day_bat_metalpage,shade);
  }else{
   a_quad(r[j][k],r[j][n],r[j+1][k],r[j+1][n],tint(0x73818b,215+mul(38,isin(k*512))));
  }
 }
 // Small restrained collar lugs from the visible user-11 metal silhouette.
 // Rear/hidden details are provisional; maintain the axial extent.
 for(int k=0;k<N;k+=4){
  int n=(k+1)%N,ax=(px[k]+px[n])/2,ay=(py[k]+py[n])/2;
  Pos tip=day_bat_point(grip,72,ax*41/30,ay*41/30,angle,drop);
  a_tri(r[3][k],r[4][k],tip,0x899ca1);a_tri(r[4][k],r[4][n],tip,0xb6c4c6);a_tri(r[4][n],r[3][n],tip,0x687d81);
 }
 Pos end=day_bat_point(grip,86,0,0,angle,drop);
 for(int k=0;k<N;k++){
  int n=(k+1)%N;
  day_bat_endtri(end,r[R-1][k],r[R-1][n],31,31,(px[k]+30)*63/60,(py[k]+30)*63/60,(px[n]+30)*63/60,(py[n]+30)*63/60,116);
 }
 Pos start=day_bat_point(grip,-12,0,0,angle,drop);
 for(int k=0;k<N;k++)a_tri(start,r[0][k],r[0][(k+1)%N],0x8f6030);
 cull_back=old;
}
// Cloth and boot materials use the same local coordinates and joints as
// the previous sculpt. Atlas coordinates are clamped to each tile.
static void day_a_cloth_tri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2,int shade){
 uint16_t saved=tpage;int os=texture_shade,ot=texture_tint;
 tpage=day_alice_clothingpage;texture_shade=shade;
 texture_tint=day_hurt_timer&&(day_hurt_timer&4)?0xff5555:0;
 ttri(alice_local(a.x,a.y,a.z),alice_local(b.x,b.y,b.z),alice_local(c.x,c.y,c.z),u0,64+v0,u1,64+v1,u2,64+v2);
 tpage=saved;texture_shade=os;texture_tint=ot;
}
static void day_a_cloth_quad(Pos a,Pos b,Pos c,Pos d,int u0,int u1,int v0,int v1,int shade){
 day_a_cloth_tri(a,b,c,u0,v0,u1,v0,u0,v1,shade);
 day_a_cloth_tri(b,d,c,u1,v0,u1,v1,u0,v1,shade);
}
static void day_a_cloth_limb(Pos p,Pos q,int r0,int r1){
 enum {N=6};Pos a[N],b[N];
 for(int i=0;i<N;i++){
  int ang=i*4096/N;
  a[i]=(Pos){p.x+mul(r0,icos(ang)),p.y,p.z+mul(r0,isin(ang))};
  b[i]=(Pos){q.x+mul(r1,icos(ang)),q.y,q.z+mul(r1,isin(ang))};
 }
 for(int i=0;i<N;i++){
  int k=(i+1)%N,shade=112+mul(22,icos(i*683-1024));
  if(moon_mode)shade+=moon_cloth6[i];
  int u0=(i%3)*31/3,u1=(i%3+1)*31/3;
  day_a_cloth_quad(a[i],a[k],b[i],b[k],u0,u1,0,31,shade);
  day_a_cloth_tri(p,a[k],a[i],(u0+u1)/2,15,u1,0,u0,0,shade);
  day_a_cloth_tri(q,b[i],b[k],(u0+u1)/2,15,u0,31,u1,31,shade);
 }
}
// Pale short sleeve with a flared lower edge, rather than a tiny
// untextured sphere. The shoulder/arm joint positions are unchanged.
static void day_a_sleeve(Pos shoulder){
 enum {N=8,R=3};
 // Stills 10/11: the pale sleeve is a broad, angular puff with a
 // small tapered lower edge (shoulder and elbow joints remain fixed).
 const int rr[R]={10,16,12},yy[R]={-9,1,13};
 Pos r[R][N],top={shoulder.x,shoulder.y-15,shoulder.z},end={shoulder.x,shoulder.y+15,shoulder.z};
 for(int j=0;j<R;j++)for(int k=0;k<N;k++){
  int ang=k*512;
  r[j][k]=(Pos){shoulder.x+mul(rr[j],icos(ang)),shoulder.y+yy[j],shoulder.z+mul(rr[j],isin(ang))};
 }
 for(int k=0;k<N;k++){
  int n=(k+1)%N,shade=118+mul(12,isin(k*512)),u0=32+(k%4)*31/4,u1=32+(k%4+1)*31/4;
  if(moon_mode)shade+=moon_cloth8[k];
  day_a_cloth_tri(top,r[0][k],r[0][n],(u0+u1)/2,0,u0,7,u1,7,shade);
  for(int j=0;j<R-1;j++)day_a_cloth_quad(r[j][k],r[j][n],r[j+1][k],r[j+1][n],u0,u1,7+j*10,17+j*10,shade);
  day_a_cloth_tri(end,r[R-1][n],r[R-1][k],(u0+u1)/2,31,u1,27,u0,27,shade);
 }
}
// C 730/715 clothing silhouette: tailored overall bib over pale short
// upper shirt; original seam layout is unresolved, so keep details simple.
static void day_a_overalls(int bob,int lean){
 enum {N=8,R=5};
 const int y[R]={-116,-106,-91,-77,-54};
 const int rx[R]={16,20,16,15,22},rz[R]={11,14,13,13,16};
 Pos ring[R][N];
 for(int j=0;j<R;j++)for(int k=0;k<N;k++){
  int ang=k*512;
  ring[j][k]=(Pos){mul(rx[j],icos(ang)),y[j]-bob,mul(rz[j],isin(ang))+lean*(R-1-j)/(R-1)};
 }
 for(int j=0;j<R-1;j++)for(int k=0;k<N;k++){
  int n=(k+1)%N,shade=116+mul(15,isin(k*512+256));
  if(moon_mode)shade+=moon_cloth8[k];
  int u0=(k%4)*31/4,u1=(k%4+1)*31/4,origin=j==0?32:0;
  int v0=j==0?0:(j-1)*31/3,v1=j==0?31:j*31/3;
  day_a_cloth_quad(ring[j][k],ring[j][n],ring[j+1][k],ring[j+1][n],origin+u0,origin+u1,v0,v1,shade);
 }
 // Simple front bib and two blue straps. Slightly forward of the base mesh.
 day_a_cloth_quad((Pos){12,-106-bob,12+lean*3/4},(Pos){-12,-106-bob,12+lean*3/4},(Pos){12,-89-bob,14+lean/2},(Pos){-12,-89-bob,14+lean/2},2,29,1,25,132+(moon_mode?moon_cloth_front:0));
 for(int side=-1;side<=1;side+=2){
  int left=side>0?5:12,right=side>0?12:5;
  day_a_cloth_quad((Pos){side*right,-115-bob,9+lean},(Pos){side*left,-115-bob,10+lean},(Pos){side*right,-106-bob,13+lean*3/4},(Pos){side*left,-106-bob,14+lean*3/4},8,22,0,16,130+(moon_mode?moon_cloth_front:0));
 }
}
// Compact chunky C shoe: pale sole, deep blue toe/body and cyan
// ankle rim, corroborated by the closer user-10/11 stills.
static __attribute__((noinline)) void day_a_boot_front(Pos a,Pos b,Pos c,Pos d,int shade){
 uint16_t saved=tpage;int os=texture_shade,ot=texture_tint;
 tpage=getTPage(2,0,704,0);texture_shade=shade;texture_tint=day_hurt_timer&&(day_hurt_timer&4)?0xff5555:0;
 ttri(alice_local(a.x,a.y,a.z),alice_local(b.x,b.y,b.z),alice_local(c.x,c.y,c.z),20,136,20,167,0,136);
 ttri(alice_local(b.x,b.y,b.z),alice_local(d.x,d.y,d.z),alice_local(c.x,c.y,c.z),20,167,0,167,0,136);
 tpage=saved;texture_shade=os;texture_tint=ot;
}
static void day_a_shoe(Pos ankle,int side){
 enum {N=8,R=5};
 const int xx[N]={-10,10,17,18,11,-11,-18,-17};
 const int zz[N]={-13,-13,-5,28,40,40,28,-5};
 // User still 10: a substantially thicker pale side sole beneath
 // the blue toe; retain the existing upper and ground-contact rings.
 // User stills 10/11 show a high, broad cyan ankle rim. Lift only
 // the upper ring and center it nearer the ankle; the outer sole
 // and blue toe extent stay unchanged.
 const int yy[R]={10,2,-1,-8,-21};
 const int sx[R]={100,100,100,96,83},sz[R]={100,100,98,87,58};
 int turn=side*(day_riding==1?80:150),cs=icos(turn),sn=isin(turn);
 Pos r[R][N];
 for(int j=0;j<R;j++)for(int k=0;k<N;k++){
  int dx=xx[k]*sx[j]/100,dz=(j==R-1?5:11)+(zz[k]-11)*sz[j]/100;
  r[j][k]=(Pos){ankle.x+mul(dx,cs)+mul(dz,sn),ankle.y+yy[j],ankle.z+mul(dz,cs)-mul(dx,sn)};
 }
 for(int j=0;j<R-1;j++)for(int k=0;k<N;k++){
  int n=(k+1)%N,front=k>=3&&k<=5;
  int tile=j==0?0:j<=1?1:j==2?(front?1:2):2;
  int u0=tile*16,u1=u0+15,shade=119+mul(13,icos(k*512-1024));
  if(j==3&&k==4){
   // The separate texture preserves both original facets and all contact vertices.
   day_a_boot_front(r[j+1][k],r[j+1][n],r[j][k],r[j][n],shade);
  }else if(j==3&&front){
   // Keep the deep blue front toe visible below the raised cyan cuff.
   // Shared atlas edge, same two facets, no new texture or geometry.
   day_a_cloth_tri(r[j+1][k],r[j+1][n],r[j][k],40,32,40,63,20,32,shade);
   day_a_cloth_tri(r[j+1][n],r[j][n],r[j][k],40,63,20,63,20,32,shade);
  }else day_a_cloth_quad(r[j+1][k],r[j+1][n],r[j][k],r[j][n],u0,u1,32,63,shade);
 }
 Pos top={ankle.x+mul(5,sn),ankle.y-21,ankle.z+mul(5,cs)},bottom={ankle.x+mul(11,sn),ankle.y+10,ankle.z+mul(11,cs)};
 for(int k=0;k<N;k++){
  int n=(k+1)%N;
  int origin=k>=3&&k<=5?16:32;
  day_a_cloth_tri(top,r[R-1][k],r[R-1][n],origin+7,47,origin,32,origin+15,32,132);
  a_tri(bottom,r[0][n],r[0][k],0xd4d8c2);
 }
}
/* C730 and user-10/11: small pale angular hand with distinct
 * finger silhouettes; exact glove/skin material differs by lighting.
 * Retain the native wrist and Bat grip positions. */
/* User still 10 shows a wider angular free ivory glove, with a
 * compact palm and three flattened, staggered fingertips. Keep the
 * wrist, free thumb envelope and the carried Bat grip unchanged. */
static __attribute__((noinline)) void day_a_free_hand(Pos w,int side){
 Pos p[4]={{w.x-8,w.y-5,w.z-6},{w.x+8,w.y-5,w.z-6},{w.x+8,w.y-5,w.z+6},{w.x-8,w.y-5,w.z+6}};
 Pos q[4]={{w.x-13,w.y+10,w.z-7},{w.x+13,w.y+10,w.z-7},{w.x+13,w.y+10,w.z+7},{w.x-13,w.y+10,w.z+7}};
 for(int k=0;k<4;k++){int n=(k+1)%4;unsigned col=k&1?0xd4ded1:0xf9f4dc;a_quad(p[k],p[n],q[k],q[n],col);}
 a_quad(p[0],p[1],p[3],p[2],0xfff8e6);a_quad(q[0],q[1],q[3],q[2],0xe9ebd4);
 // Closed tapered wedges, flat ends rather than three pointed spikes.
 for(int i=-1;i<=1;i++){
  int x=w.x+i*8,y=w.y+9,z=w.z+2,h=i==0?11:8;
  Pos a={x-4,y,z-4},b={x+4,y,z+4};
  Pos e={x-3,y+h,z},f={x+3,y+h,z};
  // Four closed triangular faces, broad terminal edge; no extra
  // primitive cost over the former pointed fingertip.
  a_tri(a,b,e,0xfff8e6);a_tri(b,f,e,0xd3dccd);
  a_tri(a,e,f,0xe3e9d8);a_tri(a,f,b,0xc3cdbf);
 }
 a_tri((Pos){w.x-side*11,w.y,w.z},(Pos){w.x-side*16,w.y+9,w.z+2},(Pos){w.x-side*9,w.y+11,w.z+5},0xf3efda);
}
static void day_a_hand(Pos w,int side,int gripping){
 if(!gripping){day_a_free_hand(w,side);return;}
 int r=gripping?8:10,depth=7,top=gripping?8:7,end=gripping?6:11;
 Pos p[4]={{w.x-top,w.y-5,w.z-depth},{w.x+top,w.y-5,w.z-depth},{w.x+top,w.y-5,w.z+depth},{w.x-top,w.y-5,w.z+depth}};
 Pos q[4]={{w.x-r+1,w.y+end,w.z-depth},{w.x+r-1,w.y+end,w.z-depth},{w.x+r-1,w.y+end,w.z+depth},{w.x-r+1,w.y+end,w.z+depth}};
 for(int i=0;i<4;i++){int j=(i+1)&3;a_quad(p[i],p[j],q[i],q[j],i&1?0xc8ceb6:0xf9f4dc);}
 a_quad(p[0],p[1],p[3],p[2],0xfff8e6);
 a_quad(q[0],q[1],q[3],q[2],0xe9ebd4);
 // Three short angular lobes, bent around the retained grip on the
 // carried-object side, with a small opposing thumb on the free side.
 for(int i=-1;i<=1;i++){
  int x=w.x+i*5,z=w.z+(gripping?5:3),len=gripping?4:(i==0?10:8);
  Pos a={x-2,w.y+end-1,z-3},b={x+2,w.y+end-1,z-3},c={x,w.y+end-1+len,z+1};
  a_tri(a,b,c,0xf9f5dc);a_tri(b,(Pos){x+2,w.y+end-1,z+4},c,0xb8c3b4);
  a_tri((Pos){x+2,w.y+end-1,z+4},(Pos){x-2,w.y+end-1,z+4},c,0xd3dccd);
  a_tri((Pos){x-2,w.y+end-1,z+4},a,c,0xe3e9d8);
 }
 a_tri((Pos){w.x-side*r,w.y,w.z},(Pos){w.x-side*(r+5),w.y+(gripping?6:9),w.z+2},(Pos){w.x-side*(r-3),w.y+end,w.z+5},0xf3efda);
}
/* C730 and user-10/11 show ivory glove material extending from
 * the hand onto the lower forearm. Keep the existing actual joints,
 * two six-sided bands at the same primitive budget as the old capped
 * cylinder; endpoints overlap the adjacent upper arm and hand. */
static void day_a_forearm(Pos p,Pos q){
 enum{N=6};Pos mid={(p.x*3+q.x*2)/5,(p.y*3+q.y*2)/5,(p.z*3+q.z*2)/5};
 Pos center[3]={p,mid,q},r[3][N];const int radius[3]={6,7,8};
 for(int j=0;j<3;j++)for(int i=0;i<N;i++){int ang=i*4096/N;
  r[j][i]=(Pos){center[j].x+mul(radius[j],icos(ang)),center[j].y,center[j].z+mul(radius[j],isin(ang))};}
 for(int i=0;i<N;i++){int n=(i+1)%N,light=190+mul(55,icos(i*683-1024));
  if(moon_mode&&!(day_hurt_timer&&(day_hurt_timer&4)))light=clamp(light+2*moon_cloth6[i],80,238); // glove uses light+18; avoid RGB overflow
  a_quad(r[0][i],r[0][n],r[1][i],r[1][n],tint(0xebaa72,light));
  a_quad(r[1][i],r[1][n],r[2][i],r[2][n],tint(0xfff5dc,light+18));
 }
}
static void day_a_body(int walk,int bob,int hair){
 // Source C724--731 and C1307--1313 show a wider moving stride,
 // alternating lifted foot and bent airborne legs. This is a local
 // visual cycle on existing steps/player state, not recovered timing.
 int active_walk=grounded&&alice_motion&&day_riding!=1;
 int phase=steps*140;
 int stride=active_walk?mul(20,isin(phase)):walk;
 // Narrow passage at the second twisted lunar pillar: shorten the
 // visual stride as the body approaches its existing contact envelope.
 // Movement speed, step count, airborne animation and collision stay intact.
 if(active_walk&&moon_mode&&player.x>1100&&player.z>1950){
  int dx=player.x-1550,dz=player.z-2520,d2=dx*dx+dz*dz;
  if(d2<180*180){int lim=d2<165*165?10:15;stride=clamp(stride,-lim,lim);}
 }
 int swing=active_walk?mul(13,icos(phase)):0;
 int lean=active_walk?12:(!grounded&&day_riding!=1?8:0);
 day_a_head_pose(bob,lean);
 for(int side=-1;side<=1;side+=2)day_a_tail(side,bob,hair*side/2,lean);
 // A blue fitted overall tunic with ivory collar and short sleeves, not a solid cylinder.
 a_limb((Pos){0,-124-bob,lean},(Pos){0,-110-bob,lean*3/4},8,10,0xe9a46c);
 day_a_overalls(bob,lean);
 Pos grip={27,-104-bob,17};int angle=260,drop=-45;
 if(day_slash_timer){int f=isin(day_slash_timer*2048/16);angle=260+mul(2050,f);grip.y=-89-bob;grip.z=19+mul(23,f);}
 if(day_quake_timer){int f=isin(day_quake_timer*2048/22);drop=mul(890,f);angle=260+mul(750,f);grip.y=-104-bob+mul(25,f);}
 if(day_riding==1){grip=(Pos){24,-66,17};angle=365;drop=1040;}
 else grip.z+=lean*3/4;
 for(int side=-1;side<=1;side+=2){
  int stance=alice_motion?14:21,w=stride*side,lift=active_walk?clamp(swing*side,0,13):0;
  Pos shoulder={side*18,-106-bob,lean*3/4};
  Pos elbow={side*26,-85-bob-(active_walk?abs_i(w)/5:0),-w/2+lean*3/4},wrist={side*28,-69-bob-(active_walk?abs_i(w)/3:0),5-w+lean*3/4};
  if(side>0&&!sand_mode&&!fire_mode){elbow=(Pos){30,-96-bob,lean*3/4};wrist=grip;}
  if(day_riding==1){
   if(side<0){elbow=(Pos){-26,-145,8};wrist=(Pos){-18,-184,12};}
   else {elbow=(Pos){30,-86,4};wrist=grip;}
  }
  day_a_sleeve(shoulder);
  day_a_forearm(elbow,wrist);a_limb(shoulder,elbow,7,6,0xe2a36d);
  day_a_hand(wrist,side,side>0&&!sand_mode&&!fire_mode);
  Pos hip={side*10,-57-bob,0},knee={side*(stance-3),-30-bob-lift/2,w},ankle={side*stance,-11-lift,w*2};
  if(!grounded&&day_riding!=1){
   int tuck=clamp(12-abs_i(vy)/2,4,12);
   knee.y-=tuck/2;ankle.y-=tuck;knee.z+=side*5;ankle.z+=side*8;
  }
  if(day_riding==1){knee.y=-49;knee.z=41;ankle.y=-27;ankle.z=68+(side>0?6:0);}
  day_a_cloth_limb(hip,knee,12,9);day_a_cloth_limb(knee,ankle,9,15);
  // Broad deep-blue footwear, cyan toe stripe, thick off-white sole.
  day_a_shoe(ankle,side);
  a_limb((Pos){ankle.x,ankle.y-8,ankle.z},(Pos){ankle.x,ankle.y-5,ankle.z},10,12,0xf0e9ce);
 }
 if(!sand_mode&&!fire_mode)day_a_bat(grip,angle,drop);
}
