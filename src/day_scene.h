#include "day_trunk_bark_texture.h"
/* C 6/1/5: first playable grassy tree/island edge study.
 * 559–600s later PS1 recording; intro cinematic and onward islands pending.
 * Local world coordinates and enemy response estimated from footage.
 */
#include "day_textures.h"
#include "day_skull_mesh.h"
#include "day_skull_bank_texture.h"
#include "day_later_meadow_texture.h"
#include "day_intro_hut_texture.h"
#include "day_intro_cone_texture.h"
#include "day_riddle_font.h"
#include "day_intro_cliff_texture.h"
#include "day_intro_scene_atlas.h"
static unsigned day_intro_start;
static unsigned day_page,day_page_start,day_gems,day_hit,day_slashes,day_quakes,day_mushlands,day_falls,day_enemy;
static int day_burst,day_enemy_timer,day_cap_pulse,day_launch;
static int day_enemy_visual_dir;
static unsigned day_invited,day_ride_start,day_ride_tick,day_rides,day_island_lands,day_boosts;
static Pos day_ride_origin;
static unsigned day_keys,day_keypickups,day_keymask,day_bone_lands,day_skull_seen;
static uint16_t day_skull_page,day_cliff_page,day_cliff_red_page,day_cliff_pulse_page,day_bird_body_page,day_bird_head_page,day_bird_nest_page,day_exit_metal_page;
static unsigned day_cliff_lands,day_cliff_mask,day_cliff_seen;
static unsigned day_cliff_flash[3];
typedef struct {short x,z,y,r;} DayCliffCap;
static const DayCliffCap day_cliff_caps[]={{1000,4650,-60,145},{1000,4890,-145,145},{1000,5130,-235,145}};
enum {DAY_CLIFF_Y=-310,DAY_CLIFF_KEY_X=1000,DAY_CLIFF_KEY_Z=5490};
static int day_cliff_lower(int x,int z){return z>4460&&z<5320&&x>=710&&x<=1470;}
static int day_cliff_upper(int x,int z){return z>=5320&&z<=5830&&x>=710&&x<=1470;}
/* Local reconstructed collision around the visible leaning support and bowl.
 * Solid contact is estimated, not a recovered prototype collision map.
 * Keep the observed route across z=5583 open and leave the key reachable. */
static int day_marker_solid(int x,int z,int y){
 if(y<-524||y>DAY_CLIFF_Y+210||z<5370||z>5600||x<1130||x>1410)return 0;
 int dx=x-1270,dz=z-5500;
 if(y>=-498&&dx*dx*80*80+dz*dz*88*88<88*88*80*80)return 1;
 dx=x-1301;dz=z-5482;
 return dx*dx+dz*dz<96*96;
}
static const short day_bird_sites[]={1630,1940,2250};
enum {DAY_BIRD_Z=5580};
static unsigned day_bird_lower[3],day_bird_lands,day_bird_seen;
static int day_bird_ground(int x,int z){return x>1470&&x<=2610&&z>=5430&&z<=5750;}
static int day_bird_head_at_phase(int i,int lower){
 int from=DAY_CLIFF_Y-740,to=DAY_CLIFF_Y-(90+(2-i)*64);
 return from+(to-from)*lower/60;
}
static int day_bird_head(int i){return day_bird_head_at_phase(i,day_bird_lower[i]);}
/* Standing proportions estimated from C747–759: long legs leave
 * room for Alice beneath the red pear-like body. Blend to the existing
 * folded sizes, preserving all three established support elevations. */
static int day_bird_profile(int lower,int v,int standing_extra){return v+standing_extra*(60-lower)/60;}
/* Independent local contact estimate. The surviving footage shows keys,
 * then lowered heads, but not the exact lowering trigger or collision map.
 * Pause before descending through the actor; leave normal input available.
 * The fully lowered upper support plane/footprint stays unchanged. */
static int day_bird_head_actor_hits(int i,int lower,int x,int y,int z){
 int dx=x-day_bird_sites[i],dz=z-DAY_BIRD_Z;
 if(abs_i(dx)>245||abs_i(dz)>205)return 0;
 int top=day_bird_head_at_phase(i,lower),scale=clamp((DAY_CLIFF_Y-top)*4096/300,1100,4096);
 int tilt=abs_i((i==0?-38:i==1?3:19)*(60-lower)/60);
 int hi=top-tilt-5,lo=top+clamp(mul(99,scale)-10,20,62)+tilt+8;
 if(y<=(lower>=60?top+8:hi)||y-310>=lo)return 0;
 /* Upper hair has a larger envelope than legs/torso; use generous
  * section bounds and a widened elliptical head footprint. */
 int r=hi-y<-145?112:76,rx=127+r+4,rz=85+r+4;
 if(abs_i(dx)>=rx||abs_i(dz)>=rz)return 0;
 unsigned x2=rx*rx,z2=rz*rz;
 return (unsigned)(dx*dx)*z2 < x2*z2-(unsigned)(dz*dz)*x2;
}
/* Estimated body contact, derived from the exact profile ranges used
 * by bird_body below. Legs and the woven nest have separate residual contact. */
static int day_bird_body_actor_hits(int i,int lower,int x,int y,int z){
 int dx=x-day_bird_sites[i],dz=z-DAY_BIRD_Z;
 if(abs_i(dx)>245||abs_i(dz)>205)return 0;
 int top=day_bird_head_at_phase(i,lower),scale=clamp((DAY_CLIFF_Y-top)*4096/300,1100,4096);
 int hi=top+mul(day_bird_profile(lower,124,34),scale)-mul(25,scale);
 int lo=hi+mul(day_bird_profile(lower,142,79),scale);
 if(y<=hi||y-310>=lo)return 0;
 int radius=day_bird_profile(lower,106,11),r=hi-y<-145?112:76;
 int rx=radius+r+4,rz=radius*3/4+r+4;
 if(abs_i(dx)>=rx||abs_i(dz)>=rz)return 0;
 unsigned x2=rx*rx,z2=rz*rz;
 return (unsigned)(dx*dx)*z2<x2*z2-(unsigned)(dz*dz)*x2;
}
/* Standing legs are actual narrow tapered frusta. Use the measured
 * local actor section bounds (16-unit height bands), with a small margin.
 * The held item is intentionally excluded from physical clearance. */
static const unsigned char day_leg_actor_bounds[19][4]={
 {57,56,68,101},{55,53,67,101},{48,46,61,92},{41,38,53,73},
 {51,27,20,46},{51,0,16,52},{45,18,16,51},{40,45,16,43},
 {42,44,21,41},{35,35,13,52},{40,41,21,68},{45,46,30,73},
 {68,68,73,57},{71,70,73,57},{74,73,68,47},{74,73,64,45},
 {73,75,57,13},{72,72,48,11},{64,63,44,11}
};
static int day_leg_segment_actor(Pos a,Pos b,int ra,int rb,int x,int y,int z,int cs,int sn){
 int h=b.y-a.y;if(h<=0||y<=a.y||y-304>=b.y)return 0;
 int ax=mul(cs,a.x-x)-mul(sn,a.z-z),az=mul(sn,a.x-x)+mul(cs,a.z-z);
 int bx=mul(cs,b.x-x)-mul(sn,b.z-z),bz=mul(sn,b.x-x)+mul(cs,b.z-z);
 int first=clamp((y-b.y)/16,0,18),last=clamp((y-a.y)/16,0,18);
 for(int i=first;i<=last;i++){
  int lo=clamp(y-(i+1)*16-a.y,0,h),hi=clamp(y-i*16-a.y,0,h);
  if(hi<=lo)continue;
  int lx=ax+(bx-ax)*lo/h,hx=ax+(bx-ax)*hi/h,lz=az+(bz-az)*lo/h,hz=az+(bz-az)*hi/h;
  int r0=ra+(rb-ra)*lo/h,r1=ra+(rb-ra)*hi/h,rr=((r0>r1?r0:r1)*3+1)/2+3;
  const unsigned char*q=day_leg_actor_bounds[i];
  if((lx<hx?lx:hx)<q[1]+rr&&(lx>hx?lx:hx)>-(int)q[0]-rr&&(lz<hz?lz:hz)<q[3]+rr&&(lz>hz?lz:hz)>-(int)q[2]-rr)return 1;
 }
 return 0;
}
static __attribute__((noinline)) int day_bird_leg_actor_hits(int i,int lower,int x,int y,int z,int heading){
 int cx=day_bird_sites[i],cz=DAY_BIRD_Z;
 if(abs_i(x-cx)>270||abs_i(z-cz)>180||y<DAY_CLIFF_Y-380||y>DAY_CLIFF_Y+40)return 0;
 int top=day_bird_head_at_phase(i,lower),scale=clamp((DAY_CLIFF_Y-top)*4096/300,1100,4096);
 int base=top+mul(day_bird_profile(lower,235,119),scale),bend=mul(8,isin(g_trace.frames*90+i*950)),cs=icos(heading),sn=isin(heading);
 for(int q=-1;q<=1;q+=2){
  Pos hip={cx+q*59,base,cz},foot={cx+q*107,DAY_CLIFF_Y-14,cz+33};
  Pos knee={cx+q*(125+lower*35/60),base+(foot.y-base)/2,cz-27+bend};
  if(day_leg_segment_actor(hip,knee,day_bird_profile(lower,15,3),8,x,y,z,cs,sn)||day_leg_segment_actor(knee,foot,8,4,x,y,z,cs,sn))return 1;
 }
 return 0;
}
static int day_bird_leg_side_block(int x,int y,int z,int heading){
 if(x<1350||x>2650||z<5350||z>5920)return 0;
 for(int i=0;i<3;i++)if(day_bird_leg_actor_hits(i,day_bird_lower[i],x,y,z,heading)){
  if(day_bird_leg_actor_hits(i,day_bird_lower[i],player.x,player.y,player.z,alice_heading)){
   int dx=x-day_bird_sites[i],dz=z-DAY_BIRD_Z,ox=player.x-day_bird_sites[i],oz=player.z-DAY_BIRD_Z;
   if(dx*dx+dz*dz>ox*ox+oz*oz)continue;
  }
  return 1;
 }return 0;
}
static int day_bird_actor_hits(int i,int lower,int x,int y,int z){
 return day_bird_head_actor_hits(i,lower,x,y,z)||day_bird_body_actor_hits(i,lower,x,y,z);
}
static int day_bird_may_lower(int i){
 return !day_bird_actor_hits(i,day_bird_lower[i]+1,player.x,player.y,player.z)&&!day_bird_leg_actor_hits(i,day_bird_lower[i]+1,player.x,player.y,player.z,alice_heading);
}
static int day_bird_side_block(int x,int y,int z){
 if(x<1350||x>2650||z<5350||z>5920)return 0;
 for(int i=0;i<3;i++)if(day_bird_actor_hits(i,day_bird_lower[i],x,y,z)){
  if(day_bird_actor_hits(i,day_bird_lower[i],player.x,y,player.z)){
   int dx=x-day_bird_sites[i],dz=z-DAY_BIRD_Z,ox=player.x-day_bird_sites[i],oz=player.z-DAY_BIRD_Z;
   if(dx*dx+dz*dz>ox*ox+oz*oz)continue;
  }
  return 1;
 }return 0;
}
static int day_bird_ceiling_block(int x,int oldy,int y,int z){
 if(x<1350||x>2650||z<5350||z>5920)return 0;
 for(int i=0;i<3;i++)if(day_bird_actor_hits(i,day_bird_lower[i],x,y,z)&&!day_bird_actor_hits(i,day_bird_lower[i],x,oldy,z))return 1;
 return 0;
}
/* C747–751 overhead reveal of the tall standing creatures. Only the
 * normal lens/pitch ease near the local standing heads. The eye and
 * requested yaw are not moved, leaving close zoom as the nearer view. */
static int day_bird_camera_weight(void){
 if(closeup||player.z<5300||player.z>5750||player.x<1430||player.x>2610)return 0;
 int w=0;
 for(int i=0;i<3;i++){int a=clamp((480-abs_i(player.x-day_bird_sites[i]))*4096/300,0,4096);a=a*(60-(int)day_bird_lower[i])/60;if(a>w)w=a;}
 int z=clamp((player.z-5300)*4096/140,0,4096),x=clamp((player.x-1430)*4096/100,0,4096);
 return mul(mul(w,z),x);
}
static int day_bird_head_at(int x,int z){for(int i=0;i<3;i++){int dx=x-day_bird_sites[i],dz=z-DAY_BIRD_Z;if(day_bird_lower[i]>=60&&dx*dx+dz*dz*9/4<105*105)return i;}return -1;}
enum {DAY_EXIT_X=1630,DAY_EXIT_Y=-600,DAY_EXIT_FRONT=6050,DAY_EXIT_KEY_Z=6120,DAY_EXIT_BACK=6210};
static unsigned day_exit_seen,day_exit_entered,day_exit_land;
static int day_exit_ground(int x,int z){return z>=5750&&z<=DAY_EXIT_BACK&&x>=1450&&x<=1840&&(z<DAY_EXIT_FRONT||abs_i(x-DAY_EXIT_X)<=118);}
static int day_exit_solid(int x,int z,int y){
 if(z>=DAY_EXIT_FRONT&&z<=DAY_EXIT_BACK&&x>=1450&&x<=1840&&abs_i(x-DAY_EXIT_X)>118)return 1;
 return day_exit_ground(x,z)&&y>DAY_EXIT_Y+8;
}


static int day_cliff_cap_at(int x,int z){for(int i=0;i<3;i++){const DayCliffCap*c=&day_cliff_caps[i];int dx=x-c->x,dz=z-c->z;if(dx*dx+dz*dz*16/9<(c->r-16)*(c->r-16))return i;}return -1;}
enum {DAY_BONE_X=440,DAY_BONE_Z=3310,DAY_BONE_Y=-30,DAY_BONE_KEY_Z=3380,DAY_SKULL_X=350,DAY_SKULL_Z=3660,DAY_GRASS_KEY_X=980,DAY_GRASS_KEY_Z=4110};

static unsigned day_nest_state,day_nest_start,day_nest_tick,day_nest_lands,day_nest_clears,day_hill_seen;
enum {DAY_LEDGE_X=-140,DAY_LEDGE_Z=960,DAY_LEDGE_Y=-55,DAY_NEST_X=-240,DAY_NEST_Z=1000,DAY_NEST_TOP=-138,DAY_NEST_RIM=-85,DAY_NEST_LENGTH=140,DAY_HILL_X=300,DAY_HILL_Z=2270,DAY_HILL_R=340};
static int day_keyflash;static uint16_t day_key_page;
enum {DAY_ISLAND_X=1840,DAY_ISLAND_Y=-230,DAY_ISLAND_Z=1600,DAY_ISLAND_R=205,DAY_RIDE_LENGTH=600,DAY_KEY_X=2250,DAY_KEY_Z=1645,DAY_KEY_Y=-180};
typedef struct {short x,y,z,r;} DayIsland;
static const DayIsland day_islands[]={{1840,-230,1600,205},{2250,-180,1670,150},{1760,-420,2180,155},{1410,-270,1720,190}};
enum {DAY_NISLANDS=sizeof day_islands/sizeof day_islands[0]};

static const short day_rows[][3]={{-900,-1080,540},{-550,-1160,640},{-150,-1100,690},{250,-1030,720},{650,-1000,645},{1050,-900,480},{1450,-670,400},{1750,-410,180},{2100,-620,450},{2450,-500,680},{2800,-320,750},{3200,-450,650}};
enum {DAY_NROWS=sizeof day_rows/sizeof day_rows[0]};
static const short day_back_gems[3][2]={{120,2100},{300,2270},{420,2440}};
static const short day_gemsites[3][2]={{-180,600},{-690,850},{-260,1000}};
enum {DAY_MUSH_X=770,DAY_MUSH_Z=620,DAY_MUSH_Y=-68,DAY_MUSH_R=145,DAY_TREE_R=280,DAY_ENEMY_X=0,DAY_ENEMY_Z=370};
static int day_edge(int z,int side){
 for(int i=0;i<DAY_NROWS-1;i++)if(z<=day_rows[i+1][0])return day_rows[i][side]+(day_rows[i+1][side]-day_rows[i][side])*(z-day_rows[i][0])/(day_rows[i+1][0]-day_rows[i][0]);
 return day_rows[DAY_NROWS-1][side];
}
static int day_mush_here(int x,int z){int dx=x-DAY_MUSH_X,dz=z-DAY_MUSH_Z;return dx*dx+dz*dz<DAY_MUSH_R*DAY_MUSH_R;}
static int day_on_land(int x,int z){return z>=day_rows[0][0]&&z<=day_rows[DAY_NROWS-1][0]&&x>=day_edge(z,1)&&x<=day_edge(z,2);}
static int day_island_at(int x,int z){
 // Conservative circular support radius inside the independently modeled caps.
 for(int i=0;i<DAY_NISLANDS;i++){
  const DayIsland *a=&day_islands[i];int dx=x-a->x,dz=z-a->z,r=a->r-18;
  if(dx*dx+dz*dz<r*r)return i;
 }
 return -1;
}
static int day_island_here(int x,int z){return day_island_at(x,z)>=0;}
static int day_ground_height(int x,int z){
 int dx=x-DAY_HILL_X,dz=z-DAY_HILL_Z,d=dx*dx+dz*dz;
 return d<DAY_HILL_R*DAY_HILL_R?-130*(DAY_HILL_R*DAY_HILL_R-d)/(DAY_HILL_R*DAY_HILL_R):0;
}
static int day_nest_here(int x,int z){int dx=x-DAY_NEST_X,dz=z-DAY_NEST_Z;return dx*dx+dz*dz<110*110;}
static int day_ledge_here(int x,int z){return abs_i(x-DAY_LEDGE_X)<185&&abs_i(z-DAY_LEDGE_Z)<125;}
static int day_bone_here(int x,int z){
 int dx=abs_i(x-DAY_BONE_X),dz=abs_i(z-DAY_BONE_Z);
 return dz<145&&dx<(dz>75?87:53);
}
static int day_skull_bank(int x,int z){
 if(z>=3460&&z<=3980)return x>=-235&&x<=1200;
 if(z>3980&&z<=4460)return x>=710&&x<=1460;
 return 0;
}
static int day_skull_solid(int x,int z){return abs_i(x-DAY_SKULL_X)<445&&z>=DAY_SKULL_Z-18&&z<=DAY_SKULL_Z+410;}
/* Local root study from C590/C596 and 2013 still. One curved,
 * pointed buttress is independently estimated; level topology is not
 * claimed. Lower ring coordinates are shared exactly with walk support. */
static const short day_root_xz[4][12][2]={
 {{456,0},{283,163},{212,366},{0,319},{-232,401},{-290,167},{-398,0},{-283,-163},{-236,-407},{0,-337},{194,-338},{484,-281}},
 {{310,0},{268,154},{155,268},{0,310},{-155,268},{-269,155},{-310,0},{-269,-155},{-156,-269},{0,-310},{154,-269},{393,-228}},
 {{292,0},{246,141},{145,250},{0,280},{-147,254},{-245,141},{-290,0},{-245,-141},{-149,-257},{0,-285},{144,-252},{320,-186}},
 {{275,0},{238,137},{137,238},{0,275},{-138,238},{-239,137},{-275,0},{-239,-138},{-138,-239},{0,-275},{137,-239},{238,-138}}
};
static const short day_root_y[4]={0,-10,-86,-235};
static int day_root_triangle_y(int x,int z,const short*a,const short*b,const short*c,int ya,int yb,int yc){
 int det=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);
 if(!det)return 0;
 int wb=(x-a[0])*(c[1]-a[1])-(z-a[1])*(c[0]-a[0]);
 int wc=(b[0]-a[0])*(z-a[1])-(b[1]-a[1])*(x-a[0]);
 int wa=det-wb-wc;
 if(det<0){det=-det;wa=-wa;wb=-wb;wc=-wc;}
 if(wa<0||wb<0||wc<0)return 0;
 return (wa*ya+wb*yb+wc*yc)/det;
}
static __attribute__((noinline)) int day_tree_root_height(int x,int z){
 x-=DAY_TREE_X;z-=DAY_TREE_Z;
 if(x*x+z*z>=570*570)return 0;
 // Find only the radial sector containing the point. All lower rings
 // lie on the same twelve rays, allowing a bounded six triangles.
 int h=0;
 for(int i=0;i<12;i++){
  int k=(i+1)%12;
  const short*a=day_root_xz[0][i],*b=day_root_xz[0][k];
  // The rounded integer rays can differ by one unit between rings.
  // Overlap adjacent sectors conservatively; the triangle test remains exact.
  if(a[0]*z-a[1]*x < -512||x*b[1]-z*b[0] < -512)continue;
  for(int j=0;j<3;j++){
   const short*c=day_root_xz[j+1][i],*d=day_root_xz[j+1][k];
   a=day_root_xz[j][i];b=day_root_xz[j][k];
   int q=day_root_triangle_y(x,z,c,d,a,day_root_y[j+1],day_root_y[j+1],day_root_y[j]);
   if(q<h)h=q;
   q=day_root_triangle_y(x,z,d,b,a,day_root_y[j+1],day_root_y[j],day_root_y[j]);if(q<h)h=q;
  }
 }
 return h;
}
/* Exact shared local nest mesh; all coordinates are generated with the
 * same integer trig and interpolation as the draw. The topmost local
 * triangle supports the feet instead of leaving them inside the lip. */
static short day_nest_shape[4][10][2],day_nest_shape_y[4][10];
static int day_nest_shape_ready;
static void day_nest_shape_init(void){
 if(day_nest_shape_ready)return;
 static const short rad[]={88,142,111,58},hs[]={0,-55,-57,-7};
 static const signed char rim[]={0,-3,4,-2,3,-4,2,-3,4,-1};
 for(int j=0;j<4;j++)for(int i=0;i<10;i++){
  int a=i*4096/10,r=rad[j]+(i%3-1)*5;
  day_nest_shape[j][i][0]=mul(r,icos(a));day_nest_shape[j][i][1]=mul(r*7/8,isin(a));
  day_nest_shape_y[j][i]=hs[j]+((j==1||j==2)?rim[i]:0);
 }
 day_nest_shape_ready=1;
}
static __attribute__((noinline)) int day_bird_nest_support(int x,int z){
 if(z<5448||z>5712||x<1470||x>2410)return DAY_CLIFF_Y;
 int h=0;
 for(int n=0;n<3;n++){
  int xx=x-day_bird_sites[n],zz=z-DAY_BIRD_Z;
  if(abs_i(xx)>148||abs_i(zz)>130)continue;
  day_nest_shape_init();
  const short center[2]={0,0};
  for(int i=0;i<10;i++){
   int k=(i+1)%10;
   int q=day_root_triangle_y(xx,zz,center,day_nest_shape[3][i],day_nest_shape[3][k],-7,day_nest_shape_y[3][i],day_nest_shape_y[3][k]);if(q<h)h=q;
   for(int j=0;j<3;j++){
    const short*a=day_nest_shape[j][i],*b=day_nest_shape[j][k],*c=day_nest_shape[j+1][i],*d=day_nest_shape[j+1][k];
    int ya=day_nest_shape_y[j][i],yb=day_nest_shape_y[j][k],yc=day_nest_shape_y[j+1][i],yd=day_nest_shape_y[j+1][k];
    q=day_root_triangle_y(xx,zz,a,b,c,ya,yb,yc);if(q<h)h=q;
    q=day_root_triangle_y(xx,zz,c,b,d,yc,yb,yd);if(q<h)h=q;
   }
  }
 }
 return DAY_CLIFF_Y+h;
}
static int day_walk_surface(int x,int z){
 int hill=day_ground_height(x,z),root=day_tree_root_height(x,z);
 return root<hill?root:hill;
}
static int day_surface(int x,int z,int y){
 if(day_exit_ground(x,z)&&y<=DAY_EXIT_Y+8)return DAY_EXIT_Y;
 int bi=day_bird_head_at(x,z);if(bi>=0&&y<=day_bird_head(bi)+8)return day_bird_head(bi);
 if(day_bird_ground(x,z)&&y<=DAY_CLIFF_Y+8){int f=day_bird_nest_support(x,z);return y<=f+8?f:DAY_CLIFF_Y;}
 int ci=day_cliff_cap_at(x,z);if(ci>=0&&y<=day_cliff_caps[ci].y+8)return day_cliff_caps[ci].y;
 if(day_cliff_upper(x,z)&&y<=DAY_CLIFF_Y+8)return DAY_CLIFF_Y;
 if(day_cliff_lower(x,z))return 0;
 if(day_bone_here(x,z)&&y<=DAY_BONE_Y+8)return DAY_BONE_Y;
 if(day_mush_here(x,z)&&y<=DAY_MUSH_Y+8)return DAY_MUSH_Y;
 int i=day_island_at(x,z);
 if(i>=0&&y<=day_islands[i].y+8)return day_islands[i].y;
 int top=day_nest_state==2?DAY_NEST_RIM:DAY_NEST_TOP;
 if(day_nest_here(x,z)&&y<=top+8)return top;
 if(day_ledge_here(x,z)&&y<=DAY_LEDGE_Y+8)return DAY_LEDGE_Y;
 return day_on_land(x,z)?day_walk_surface(x,z):day_skull_bank(x,z)?0:900;
}
static int day_tree_solid(int x,int z){int dx=x-DAY_TREE_X,dz=z-DAY_TREE_Z;return dx*dx+dz*dz<(DAY_TREE_R+28)*(DAY_TREE_R+28);}
#include "day_ride_font.h"
#include "day_key_font.h"
static void day_dialog_load(void){
 static const PackedTexture pages[]={PACKED_TEXTURE(day_dialog1_tex),PACKED_TEXTURE(day_dialog2_tex),PACKED_TEXTURE(day_dialog3_tex),PACKED_TEXTURE(day_ride_font_tex),PACKED_TEXTURE(day_key_font_tex),PACKED_TEXTURE(day_riddle_1_tex),PACKED_TEXTURE(day_riddle_2_tex)};
 RECT r={640,168,256,48};dialog_upload(&r,pages[day_page-1]);day_page_start=(unsigned)VSync(-1);
}
#include "day_combat.h"
static void day_reset(void){
 day_combat_reset();
 day_intro_tick=0;day_cliff_lands=day_cliff_mask=day_cliff_seen=0;for(int i=0;i<3;i++)day_cliff_flash[i]=day_bird_lower[i]=0;day_bird_lands=day_bird_seen=0;day_exit_seen=day_exit_entered=day_exit_land=0;
 day_camera_live=day_camera_blocked=0;player=(Pos){0,0,-170};grounded=1;vy=0;yaw=0;alice_heading=0;alice_motion=0;closeup=0;steps=0;jump_age=0;peak=0;
 day_gems=day_hit=day_slashes=day_quakes=day_mushlands=day_falls=day_enemy=0;
 day_slash_timer=day_quake_timer=day_enemy_timer=day_burst=0;day_enemy_visual_dir=0;day_invited=day_riding=day_ride_tick=day_rides=day_island_lands=day_boosts=0;day_cap_pulse=day_launch=day_flycam=0;day_keys=day_keypickups=day_keyflash=0;day_keymask=day_bone_lands=day_skull_seen=0;day_nest_state=day_nest_tick=day_nest_lands=day_nest_clears=day_hill_seen=0;day_page=1;day_dialog_load();
}
#include "day_horizon_texture.h"
static uint16_t day_water_fade_page[4],day_island_sidepage,day_column_page;
static uint32_t day_column_hash;
static uint16_t day_fly_page;static uint32_t day_fly_hash;
static uint32_t day_island_sidehash,day_island_support_mask;
static void day_island_check_support(void);
static uint32_t day_water_fade_hash[4];
static uint16_t day_horizon_pages[2],day_horizon_palette;
static unsigned day_horizon_offset,day_horizon_packets;
static void day_horizon_load(void){
 // Two 256-texel 8bpp pages in inactive upper day VRAM; CLUT below
 // them, all clear of the dialogue area (starts at y=168).
 RECT r0={640,0,128,64},r1={768,0,128,64},cl={640,128,256,1};
 dialog_upload(&r0,(PackedTexture)PACKED_TEXTURE(day_horizon_page0_rle));
 dialog_upload(&r1,(PackedTexture)PACKED_TEXTURE(day_horizon_page1_rle));
 LoadImage(&cl,(const uint32_t*)day_horizon_clut);DrawSync(0);
 day_horizon_pages[0]=getTPage(1,0,640,0);day_horizon_pages[1]=getTPage(1,0,768,0);
 day_horizon_palette=getClut(640,128);
}
/* Build four fade tiles from the existing RGB555 water edges once on
 * stage entry. Same shared VRAM upload scratch; no extra static assets. */
static void day_water_fades_load(void){
 int blend[64];
 for(int i=0;i<64;i++){int t=(i*4096+31)/63;blend[i]=mul(mul(t,t),3*4096-2*t);}
 for(int side=0;side<4;side++){
  RECT r={640+side*64,64,64,64};DrawSync(0);uint32_t hash=2166136261u;
  for(int y=0;y<64;y++)for(int x=0;x<64;x++){
   int u=side==0?63-x:x,v=side==2?63-y:y,f=blend[side<2?x:y];
   unsigned src=day_atlas_tex_palette[day_atlas_tex_indices[(64+v)*128+u]];
   int rr=((src&31)*(4096-f)+1*f+2048)>>12;
   int gg=(((src>>5)&31)*(4096-f)+8*f+2048)>>12;
   int bb=(((src>>10)&31)*(4096-f)+22*f+2048)>>12;
   unsigned word=rr|(gg<<5)|(bb<<10);
   dialog_pixels[y*64+x]=word;
   hash=(hash^(word&255))*16777619u;hash=(hash^(word>>8))*16777619u;
  }
  day_water_fade_hash[side]=hash;LoadImage(&r,(const uint32_t*)dialog_pixels);DrawSync(0);
  day_water_fade_page[side]=getTPage(2,0,640+side*64,0);
 }
}
/* Independent dark grass/earth material derived from our own atlas.
 * A grassy fringe gives way to irregular almost-black rock. No video
 * pixels or additional static texture allocation. Native VRAM 896,64. */
static void day_island_side_load(void){
 RECT r={896,64,64,64};DrawSync(0);uint32_t h=2166136261u;
 for(int y=0;y<64;y++)for(int x=0;x<64;x++){
  unsigned g=day_atlas_tex_palette[day_atlas_tex_indices[((y*2+x/5)&63)*128+((x*2)&63)]];
  unsigned b=day_atlas_tex_palette[day_atlas_tex_indices[(64+((y+3*x/8)&63))*128+64+x]];
  int edge=17+mul(4,isin(x*455))+mul(3,icos(x*937));
  int f=clamp((edge-y)*4096/12,0,4096);
  int rr=1+((b&31)>>3),gg=1+((b>>5)&31)/8,bb=1;
  rr=(rr*(4096-f)+((g&31)/2)*f+2048)>>12;
  gg=(gg*(4096-f)+(((g>>5)&31)*3/4)*f+2048)>>12;
  bb=(bb*(4096-f)+(((g>>10)&31)/2)*f+2048)>>12;
  int dark=clamp(y-20,0,44);
  rr=rr*(64-dark)/64;gg=gg*(64-dark)/64;bb=bb*(64-dark)/64;
  unsigned w=rr|(gg<<5)|(bb<<10);if(!w)w=0x8000; // opaque black, not zero texel
  dialog_pixels[y*64+x]=w;h=(h^(w&255))*16777619u;h=(h^(w>>8))*16777619u;
 }
 LoadImage(&r,(const uint32_t*)dialog_pixels);DrawSync(0);
 day_island_sidepage=getTPage(2,0,896,0);day_island_sidehash=h;
}
/* C620-626: isolated cyan cellular forms with lower slopes fading to
 * the saturated blue distance. Independently generated from our atlas. */
static void day_column_load(void){
 RECT r={896,128,64,32};DrawSync(0);uint32_t h=2166136261u;
 for(int y=0;y<32;y++)for(int x=0;x<64;x++){
  int t=(y*4096+15)/31,f=mul(mul(t,t),3*4096-2*t);
  unsigned w=day_atlas_tex_palette[day_atlas_tex_indices[(127-y*2)*128+x]];
  int rr=((w&31)*(4096-f)+2048)>>12;
  int gg=(((w>>5)&31)*(4096-f)+11*f+2048)>>12;
  int bb=(((w>>10)&31)*(4096-f)+24*f+2048)>>12;
  unsigned v=rr|(gg<<5)|(bb<<10);dialog_pixels[y*64+x]=v;
  h=(h^(v&255))*16777619u;h=(h^(v>>8))*16777619u;
 }
 LoadImage(&r,(const uint32_t*)dialog_pixels);DrawSync(0);
 day_column_page=getTPage(2,0,896,0);day_column_hash=h;
}
/* Original independent red/gold RGB555 material swatches. Four
 * 16x32 strips: scarlet body, burgundy wings, mottled head, striped grip.
 * Adjacent to the cyan fade in otherwise unused day VRAM. */
static void day_fly_load(void){
 RECT r={896,160,64,32};DrawSync(0);uint32_t h=2166136261u;
 for(int y=0;y<32;y++)for(int x=0;x<64;x++){
  int u=x&15,t=x>>4,n=((x*213+y*97+x*y*59)^(x*49+y*173))&3;
  int rr,gg,bb;
  if(t==0){rr=24+(u<8?4:0)+n;gg=2+(31-y)/11;bb=1+n/2;}
  else if(t==1){rr=13+u/3+n+(y<9?4:0);gg=2+n/2;bb=1+n/2;}
  else if(t==2){
   if(y<5){rr=28+n;gg=3+n;bb=1;}
   else {rr=25+n+(u>4?2:0);gg=18+n+(u>4?5:0);bb=1+n/2;
    if(u<4){rr=17+n;gg=18+n;bb=2;}}
  }else if((u/3)&1){rr=28+n;gg=18+n+(31-y)/10;bb=1;}
  else {rr=26+n;gg=6+n+(31-y)/12;bb=1;}
  unsigned w=clamp(rr,1,31)|(clamp(gg,1,31)<<5)|(clamp(bb,1,31)<<10);
  dialog_pixels[y*64+x]=w;h=(h^(w&255))*16777619u;h=(h^(w>>8))*16777619u;
 }
 LoadImage(&r,(const uint32_t*)dialog_pixels);DrawSync(0);
 day_fly_page=getTPage(2,0,896,0);day_fly_hash=h;
}
/* Load this local tile only when the day terrain is first drawn,
 * after the unrelated riddle cinematic. No overlap with existing VRAM. */
static unsigned day_bark_ready;
static __attribute__((noinline)) void day_tree_material_load(void){
 RECT r={960,192,64,64};
 dialog_upload_indexed(&r,(IndexedTexture)INDEXED_TEXTURE(day_trunk_bark_tex));
 day_bark_ready=1;
}
#include "day_waterfall_texture.h"
static unsigned day_waterfall_ready;
static __attribute__((noinline)) void day_waterfall_load(void){
 RECT r={640,224,64,32};DrawSync(0);LoadImage(&r,(const uint32_t*)day_waterfall_tex);DrawSync(0);RECT f={704,224,64,32};LoadImage(&f,(const uint32_t*)day_waterfall_foam_tex);DrawSync(0);day_waterfall_ready=1;
}
#include "day_cliff_ground_texture.h"
#include "day_cliff_leaf_rim_texture.h"
#include "day_terrace_patch_texture.h"
static unsigned day_cliff_leaf_rim_ready;
#include "day_creature_cap_texture.h"
static uint16_t day_cliff_soil_page;
static void day_cliff_soil_load(void){
 RECT a={768,224,64,32},b={832,224,64,32};
 LoadImage(&a,(const uint32_t*)day_cliff_warm_ground_tex);DrawSync(0);
 LoadImage(&b,(const uint32_t*)day_cliff_cool_ground_tex);DrawSync(0);
 RECT c={640,136,32,32};LoadImage(&c,(const uint32_t*)day_creature_cap_tex);DrawSync(0);
 RECT sb={800,136,64,32};dialog_upload_indexed(&sb,(IndexedTexture)INDEXED_TEXTURE(skull_bank_tex));
 RECT lm={864,136,32,32},lc={640,130,256,1};LoadImage(&lm,(const uint32_t*)later_meadow_words);DrawSync(0);LoadImage(&lc,(const uint32_t*)later_meadow_clut);DrawSync(0);
 day_cliff_soil_page=getTPage(2,0,768,0);
}
static void day_load(void){
 forest_face_dirty|=3;calibration_tile_dirty=1;RECT r={640,256,128,192};dialog_upload_indexed_strips(&r,(IndexedTexture)INDEXED_TEXTURE(day_atlas_tex));RECT k={768,256,128,64};dialog_upload(&k,(PackedTexture)PACKED_TEXTURE(day_keyhud_tex_rle));day_key_page=getTPage(2,0,768,256);RECT sk={896,256,64,64};dialog_upload_indexed(&sk,(IndexedTexture)INDEXED_TEXTURE(day_skull_stone_tex));DrawSync(0);day_skull_page=getTPage(2,0,896,256);RECT dc={832,320,64,64};dialog_upload_indexed(&dc,(IndexedTexture)INDEXED_TEXTURE(day_cliff_tex));DrawSync(0);day_cliff_page=getTPage(2,0,832,256);RECT cr={768,320,64,64},cp={896,320,64,64};dialog_upload_indexed(&cr,(IndexedTexture)INDEXED_TEXTURE(day_cliff_red_tex));DrawSync(0);dialog_upload_indexed(&cp,(IndexedTexture)INDEXED_TEXTURE(day_cliff_pulse_tex));DrawSync(0);day_cliff_red_page=getTPage(2,0,768,256);day_cliff_pulse_page=getTPage(2,0,896,256);RECT bb={768,384,64,64},bh={832,384,64,64},bn={896,384,64,64};dialog_upload_indexed(&bb,(IndexedTexture)INDEXED_TEXTURE(day_bird_body_tex));DrawSync(0);LoadImage(&bh,(const uint32_t*)day_bird_head_tex);DrawSync(0);dialog_upload_indexed(&bn,(IndexedTexture)INDEXED_TEXTURE(day_bird_nest_tex));DrawSync(0);day_bird_body_page=getTPage(2,0,768,256);day_bird_head_page=getTPage(2,0,832,256);day_bird_nest_page=getTPage(2,0,896,256);RECT em={768,448,64,64};dialog_upload_indexed(&em,(IndexedTexture)INDEXED_TEXTURE(day_exit_metal_tex));DrawSync(0);day_exit_metal_page=getTPage(2,0,768,256);RECT w={896,192,64,64};LoadImage(&w,(const uint32_t*)cat_nest_tex);DrawSync(0);day_bark_ready=0;day_waterfall_ready=0;day_cliff_leaf_rim_ready=0;RECT ih={960,256,64,64};dialog_upload_indexed(&ih,(IndexedTexture)INDEXED_TEXTURE(day_intro_hut_atlas));RECT ic={960,384,64,64};dialog_upload_indexed(&ic,(IndexedTexture)INDEXED_TEXTURE(day_intro_scene_atlas));day_alice_load();day_combat_load();day_horizon_load();day_water_fades_load();day_island_side_load();day_column_load();day_fly_load();day_island_check_support();day_cliff_soil_load();day_alice_half_lid_load();day_reset();day_intro_seen=0;day_intro_tick=1;day_page=6;day_dialog_load();day_page_start--;day_intro_start=(unsigned)VSync(-1)-1; /* retain existing cue phase after the additional synchronized atlas upload */
}
static void day_attack(int quake){
 day_combat_attack(quake);
 if(day_enemy)return;
 int dx=DAY_ENEMY_X-player.x,dz=DAY_ENEMY_Z-player.z;
 int along=mul(dx,isin(alice_heading))+mul(dz,icos(alice_heading));
 int across=mul(dx,icos(alice_heading))-mul(dz,isin(alice_heading));
 // C tutorial: Square hits in front; Circle quake affects nearby enemies.
 // Range, recovery and response are provisional. No guessed original HP.
 if(quake?dx*dx+dz*dz<265*265:along>0&&along<200&&abs_i(across)<88){
  day_hit++;day_enemy=1;day_enemy_timer=28;
  // A render-only departure direction toward the actor at impact.
  int vx=-dx,vz=-dz;
  day_enemy_visual_dir=abs_i(vx)*2<abs_i(vz)?(vz>=0?0:2048):abs_i(vz)*2<abs_i(vx)?(vx>=0?1024:3072):(vx>=0?(vz>=0?512:1536):(vz>=0?3584:2560));
 }
}
static void day_ride_move(void){
 unsigned t=clamp((int)((unsigned)VSync(-1)-day_ride_start),0,DAY_RIDE_LENGTH);
 day_ride_tick=t;
 // C 612–622s attached flight, then release and touchdown by 623.5s.
 // Inferred local trajectory; not original camera/input script.
 static const short times[]={0,100,225,370,540,600};
 Pos p[]={day_ride_origin,{970,-380,815},{1250,-500,1080},{1570,-460,1370},{1840,-420,1600},{1840,DAY_ISLAND_Y,1600}};
 int i=0;while(i<4&&t>=(unsigned)times[i+1])i++;
 int f=(t-times[i])*4096/(times[i+1]-times[i]);
 player=(Pos){p[i].x+mul(p[i+1].x-p[i].x,f),p[i].y+mul(p[i+1].y-p[i].y,f),p[i].z+mul(p[i+1].z-p[i].z,f)};
 yaw=512;alice_heading=512;grounded=0;alice_motion=0;
 if(t>=540)day_riding=2;
 if(t>=DAY_RIDE_LENGTH){day_riding=0;day_flycam=0;grounded=1;vy=0;day_island_lands++;g_trace.landings++;day_rides++;day_launch=0;
  if(!(day_gems&8)){day_gems|=8;day_burst=18;}
 }
}
static void day_take_key(unsigned bit){
 if(day_keymask&bit)return;day_keymask|=bit;day_keys++;day_keypickups++;day_keyflash=24;
 if(bit==2){day_page=5;day_dialog_load();}
}
static void day_step(unsigned keys,unsigned pressed){
 if(pressed&PAD_START){day_reset();return;}
 if(day_intro_tick){
  day_intro_tick=1+(unsigned)VSync(-1)-day_intro_start;
  if(day_intro_tick>=1020){day_intro_seen=1;day_reset();return;}
  if(day_intro_tick>=600)day_page=0;
  else if(day_intro_tick>=315&&day_page!=7){day_page=7;day_dialog_load();}
  return;
 }
 if(day_page==5){if((unsigned)VSync(-1)-day_page_start>=210)day_page=0;}
 else if(day_page){
  if((pressed&PAD_CROSS)&&(unsigned)VSync(-1)-day_page_start>=60){
   if(day_page==4)day_page=0;else if(++day_page>3)day_page=0;else day_dialog_load();
  }
  return;
 }
 if(day_riding){day_ride_move();return;}
 if(!day_hp)return;
 if(day_nest_state==1){day_nest_tick=clamp((int)((unsigned)VSync(-1)-day_nest_start),0,DAY_NEST_LENGTH);if(day_nest_tick>=DAY_NEST_LENGTH){day_nest_state=2;day_nest_clears++;}}

 day_flycam=day_invited&&day_mush_here(player.x,player.z);
 if(day_cap_pulse)day_cap_pulse--;for(int i=0;i<3;i++){if(day_cliff_flash[i])day_cliff_flash[i]--;if((day_keymask&(16u<<i))&&day_bird_lower[i]<60&&day_bird_may_lower(i))day_bird_lower[i]++;}
 if(day_slash_timer)day_slash_timer--;
 if(day_quake_timer)day_quake_timer--;
 if(day_enemy_timer)day_enemy_timer--;
 if(day_burst)day_burst--;if(day_keyflash)day_keyflash--;
 if(pressed&PAD_SQUARE){day_slash_timer=16;day_slashes++;day_attack(0);}
 if(pressed&PAD_CIRCLE){day_quake_timer=22;day_quakes++;day_attack(1);}
 if(keys&PAD_L1)yaw=(yaw-32)&4095;if(keys&PAD_R1)yaw=(yaw+32)&4095;
 int dx=!!(keys&PAD_RIGHT)-!!(keys&PAD_LEFT),dz=!!(keys&PAD_UP)-!!(keys&PAD_DOWN);
 if(pressed&PAD_SELECT)closeup^=1;
 int cs=icos(yaw),sn=isin(yaw);
 int oldx=player.x,oldz=player.z;int intended_heading=alice_heading;
 if(dx||dz){int target=dz>0?(dx>0?512:dx<0?-512:0):dz<0?(dx>0?1536:dx<0?2560:2048):dx>0?1024:3072;intended_heading=(target+yaw)&4095;}
 int nx=clamp(player.x+mul(cs,dx*11)+mul(sn,dz*11),-1700,2700);
 int nz=clamp(player.z-mul(sn,dx*11)+mul(cs,dz*11),-1250,6210);
 int bird_next_y=player.y;
 if(grounded&&day_bird_ground(nx,nz)&&player.y>=DAY_CLIFF_Y-62&&player.y<=DAY_CLIFF_Y+8)bird_next_y=day_bird_nest_support(nx,nz);
 int rootfloor=day_tree_root_height(nx,nz),rootblock=rootfloor<0&&rootfloor<player.y-(grounded?18:8)&&rootfloor<day_tree_root_height(player.x,player.z);
 int legblock=(dx||dz)&&day_bird_leg_side_block(nx,bird_next_y,nz,intended_heading);
 if(!rootblock&&!legblock&&!day_tree_solid(nx,nz)&&!day_skull_solid(nx,nz)&&!day_exit_solid(nx,nz,player.y)&&!day_marker_solid(nx,nz,player.y)&&(!(dx||dz)||!day_bird_side_block(nx,bird_next_y,nz))&&!((day_cliff_upper(nx,nz)||day_bird_ground(nx,nz))&&player.y>DAY_CLIFF_Y+8)){player.x=nx;player.z=nz;}else g_trace.collisions++;
 // Motion follows accepted displacement while grounded, but intended
 // facing and directional airborne poses are retained.
 int moved=player.x!=oldx||player.z!=oldz;
 alice_motion=!!(dx||dz)&&(!grounded||moved||(pressed&PAD_CROSS));
 if(dx||dz){if(alice_motion)steps++;int target=dz>0?(dx>0?512:dx<0?-512:0):dz<0?(dx>0?1536:dx<0?2560:2048):dx>0?1024:3072;if(!legblock||moved)alice_heading=(target+yaw)&4095;}
 if(grounded){
  int floor=day_surface(player.x,player.z,player.y);
  if(day_bird_ground(player.x,player.z)&&player.y>=DAY_CLIFF_Y-62&&player.y<=DAY_CLIFF_Y+8)player.y=day_bird_nest_support(player.x,player.z);
  else if(day_on_land(player.x,player.z)&&floor==day_walk_surface(player.x,player.z)&&abs_i(floor-player.y)<=18)player.y=floor;
  else if(floor>player.y){grounded=0;vy=0;jump_age=0;}
 }
 if((pressed&PAD_CROSS)&&grounded){
  day_launch=(day_invited&&day_mush_here(player.x,player.z)&&player.y==DAY_MUSH_Y);
  grounded=0;vy=day_launch?-37:-22;g_trace.jumps++;jump_age=0;peak=0;
  if(day_launch){day_boosts++;day_cap_pulse=12;}
 }
 if(!grounded){
  int oldy=player.y;if(vy<0&&day_bird_ceiling_block(player.x,oldy,oldy+vy,player.z)){vy=0;g_trace.collisions++;}player.y+=vy;vy+=2;jump_age++;
  if(-player.y>peak)peak=-player.y;
  int floor=day_surface(player.x,player.z,oldy);
  if(day_launch&&day_mush_here(player.x,player.z)&&player.y<-148){
   day_riding=1;day_ride_start=(unsigned)VSync(-1);day_ride_tick=0;day_ride_origin=player;day_launch=0;return;
  }
  if(vy>=0&&oldy<=floor&&player.y>=floor&&floor<900){
   player.y=floor;grounded=1;vy=0;g_trace.landings++;day_launch=0;
   if(floor==DAY_MUSH_Y){day_mushlands++;day_cap_pulse=12;if(!day_invited){day_invited=1;day_flycam=1;day_page=4;day_dialog_load();}}
   if(day_island_at(player.x,player.z)>=0&&floor==day_islands[day_island_at(player.x,player.z)].y)day_island_lands++;
   if(floor==DAY_NEST_TOP&&day_nest_here(player.x,player.z)){day_nest_lands++;if(!day_nest_state){day_nest_state=1;day_nest_start=(unsigned)VSync(-1);day_nest_tick=0;}}
   if(floor==DAY_NEST_RIM&&day_nest_here(player.x,player.z))day_nest_lands++;
   if(floor==DAY_BONE_Y&&day_bone_here(player.x,player.z))day_bone_lands++;
   int ci=day_cliff_cap_at(player.x,player.z);if(ci>=0&&floor==day_cliff_caps[ci].y){day_cliff_lands++;day_cliff_mask|=1u<<ci;day_cliff_flash[ci]=25;}
   int bi=day_bird_head_at(player.x,player.z);if(bi>=0&&floor==day_bird_head(bi))day_bird_lands++;
   if(floor==DAY_EXIT_Y&&day_exit_ground(player.x,player.z))day_exit_land++;

  }
  // Local safety reset for unmodelled void; no claim about original death/HP.
  if(player.y>540){player=(Pos){0,0,-170};grounded=1;vy=0;yaw=0;alice_heading=0;day_falls++;day_launch=0;}
 }
 for(int i=0;i<3;i++)if(!(day_gems&(1u<<i))){
  int gx=player.x-day_gemsites[i][0],gz=player.z-day_gemsites[i][1];
  if(gx*gx+gz*gz<105*105&&player.y>-190){day_gems|=1u<<i;day_burst=18;}
 }
 if(day_ground_height(player.x,player.z)<-20&&grounded)day_hill_seen=1;
 for(int i=0;i<3;i++)if(!(day_gems&(16u<<i))){
  int gx=player.x-day_back_gems[i][0],gz=player.z-day_back_gems[i][1];
  if(gx*gx+gz*gz<105*105&&abs_i(player.y-day_ground_height(day_back_gems[i][0],day_back_gems[i][1]))<100){day_gems|=16u<<i;day_burst=18;}
 }
 // C shows a key on the neighbor and successful key pickups on the later
 // skull route; exact original pickup radius is unknown. A local unique key.
 if(!(day_keymask&1)&&grounded&&day_island_at(player.x,player.z)==1){
  int dx=player.x-DAY_KEY_X,dz=player.z-DAY_KEY_Z;
  if(dx*dx+dz*dz<82*82)day_take_key(1);
 }

 // C 694.5s shows key pickup on/above bone before skull; later grass pickup
 // at 711.5s. No requirement or successful socket-key collection inferred.
 if(!(day_keymask&2)&&grounded&&day_bone_here(player.x,player.z)){
  int dx=player.x-DAY_BONE_X,dz=player.z-DAY_BONE_KEY_Z;if(dx*dx+dz*dz<85*85)day_take_key(2);
 }
 if(day_cliff_upper(player.x,player.z)&&grounded&&player.y==DAY_CLIFF_Y){
  day_cliff_seen=1;if(!(day_keymask&8)){int dx=player.x-DAY_CLIFF_KEY_X,dz=player.z-DAY_CLIFF_KEY_Z;if(dx*dx+dz*dz<85*85)day_take_key(8);}
 }
 if(day_bird_ground(player.x,player.z)&&grounded&&player.y==day_bird_nest_support(player.x,player.z)){
  day_bird_seen=1;
  for(int i=0;i<3;i++){int dx=player.x-day_bird_sites[i],dz=player.z-DAY_BIRD_Z;if(dx*dx+dz*dz<82*82)day_take_key(16u<<i);}
 }
 if(day_exit_ground(player.x,player.z)&&player.y<=DAY_EXIT_Y+8){
  day_exit_seen=1;
  if(player.z>=DAY_EXIT_FRONT)day_exit_entered=1;
  if(!(day_keymask&128)&&!grounded&&player.y<DAY_EXIT_Y-30){
   int dx=player.x-DAY_EXIT_X,dz=player.z-DAY_EXIT_KEY_Z;if(dx*dx+dz*dz<82*82)day_take_key(128);
  }
 }
 day_combat_step();
 if(day_skull_bank(player.x,player.z))day_skull_seen=1;
 if(!(day_keymask&4)&&grounded&&day_skull_bank(player.x,player.z)){
  int dx=player.x-DAY_GRASS_KEY_X,dz=player.z-DAY_GRASS_KEY_Z;if(dx*dx+dz*dz<85*85)day_take_key(4);
 }

}
/* Smooth native PS1 vertex lighting; leave collision coordinates unchanged.
 * The same world-space vertex always receives the same modulation. */
typedef struct {int x,y,u,v,r,g,b;} DayScreenVert;
static unsigned day_screen_clip;
static int day_lerp(int a,int b,int t){return (a*(4096-t)+b*t+2048)>>12;}
static DayScreenVert day_screen_vert(int x,int y,int u,int v,int shade){
 if(shade<=255)shade*=0x010101;
 return (DayScreenVert){x,y,u,v,(shade>>16)&255,(shade>>8)&255,shade&255};
}
static int day_emit_gt3(DayScreenVert a,DayScreenVert b,DayScreenVert c,int z){
 if(next+sizeof(POLY_GT3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return 0;}
 POLY_GT3*p=(POLY_GT3*)next;setPolyGT3(p);
 setRGB0(p,a.r,a.g,a.b);setRGB1(p,b.r,b.g,b.b);setRGB2(p,c.r,c.g,c.b);
 setXY3(p,a.x,a.y,b.x,b.y,c.x,c.y);setUV3(p,a.u,a.v,b.u,b.v,c.u,c.v);
 p->tpage=tpage;p->clut=0;addPrim(db[active].ot+clamp(z+(ground_pass==2?450:ground_pass?500:0),1,OT_LEN-1),p);next+=sizeof(*p);g_trace.polys++;return 1;
}
static int day_screen_dist(DayScreenVert v,int edge){
 return edge==0?v.x:edge==1?320-v.x:edge==2?v.y:240-v.y;
}
static DayScreenVert day_screen_cross(DayScreenVert o,DayScreenVert i,int od,int id,int edge){
 int t=clamp(-od*4096/(id-od),0,4096);
 DayScreenVert v={day_lerp(o.x,i.x,t),day_lerp(o.y,i.y,t),day_lerp(o.u,i.u,t),day_lerp(o.v,i.v,t),
  day_lerp(o.r,i.r,t),day_lerp(o.g,i.g,t),day_lerp(o.b,i.b,t)};
 if(edge==0)v.x=0;else if(edge==1)v.x=320;else if(edge==2)v.y=0;else v.y=240;
 return v;
}
/* GPU-sized primitives cannot cover a huge projected triangle. Clip the
 * oversized screen triangle to the visible draw rectangle, interpolating
 * the affine texture and RGB attributes and retaining its depth bucket. */
static int day_screen_emit(DayScreenVert a,DayScreenVert b,DayScreenVert c,int z){
 DayScreenVert v[8]={a,b,c},w[8];int n=3;
 for(int edge=0;edge<4&&n;edge++){
  int m=0;
  for(int i=0;i<n;i++){
   int j=(i+1)%n,da=day_screen_dist(v[i],edge),db=day_screen_dist(v[j],edge);
   if(da>=0)w[m++]=v[i];
   if((da<0)!=(db<0))w[m++]=da<0?day_screen_cross(v[i],v[j],da,db,edge):day_screen_cross(v[j],v[i],db,da,edge);
  }
  n=m;for(int i=0;i<n;i++)v[i]=w[i];
 }
 // Integer PS1 screen intersections can round a shared clipped
 // edge inward by a fraction of a pixel. A one-pixel conservative
 // guard only on viewport-clipped land polygons prevents hairline
 // water leaks; the regular neighbouring mesh stays at exact GTE
 // coordinates. The guard never goes outside the draw rectangle.
 if(n>=3){
  int cx=0,cy=0;for(int i=0;i<n;i++){cx+=v[i].x;cy+=v[i].y;}
  for(int i=0;i<n;i++){
   int sx=v[i].x*n-cx,sy=v[i].y*n-cy;
   v[i].x=clamp(v[i].x+(sx>0)-(sx<0),0,320);
   v[i].y=clamp(v[i].y+(sy>0)-(sy<0),0,240);
  }
 }
 int emitted=0;
 for(int i=1;i<n-1;i++)emitted+=day_emit_gt3(v[0],v[i],v[i+1],z);
 return emitted;
}
static int day_lit_tri_raw(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2,int s0,int s1,int s2){
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return 0;
 if(cull_back&&((xy[2]-xy[0])*(xy[5]-xy[1])-(xy[3]-xy[1])*(xy[4]-xy[0]))<=0)return 0;
 DayScreenVert v[3]={day_screen_vert(xy[0],xy[1],u0,v0,s0),day_screen_vert(xy[2],xy[3],u1,v1,s1),day_screen_vert(xy[4],xy[5],u2,v2,s2)};
 int minx=xy[0],maxx=xy[0],miny=xy[1],maxy=xy[1];
 for(int i=1;i<3;i++){if(v[i].x<minx)minx=v[i].x;if(v[i].x>maxx)maxx=v[i].x;if(v[i].y<miny)miny=v[i].y;if(v[i].y>maxy)maxy=v[i].y;}
 if(maxx-minx>=1024||maxy-miny>=512){
  // On saturated GTE coordinates recompute the full projection to avoid
  // distorting the clipped edges. This does not affect the normal path.
  Pos p[3]={a,b,c};
  for(int i=0;i<3;i++){
   int dz=depth(p[i]);
   int tx=((view.m[0][0]*p[i].x+view.m[0][1]*p[i].y+view.m[0][2]*p[i].z)>>12)+view.t[0];
   int ty=((view.m[1][0]*p[i].x+view.m[1][1]*p[i].y+view.m[1][2]*p[i].z)>>12)+view.t[1];
   // Keep exact GTE coordinates on every unsaturated shared vertex.
   // Reproject only the clamped coordinate, avoiding one-pixel seams
   // along an edge adjacent to an ordinary (unclipped) triangle.
   if(v[i].x==-1024||v[i].x==1023)v[i].x=160+tx*210/dz;
   if(v[i].y==-1024||v[i].y==1023)v[i].y=120+ty*210/dz;
  }
  day_screen_clip++;return day_screen_emit(v[0],v[1],v[2],z);
 }
 return day_emit_gt3(v[0],v[1],v[2],z);
}
/* Native near-plane clipping for Gouraud-textured day terrain. A whole
 * triangle must not disappear just because one vertex passes the camera.
 * Canonical outside->inside interpolation yields identical shared-edge
 * vertices, UVs and vertex colours in neighbouring triangles. */
typedef struct {Pos p;int u,v,r,g,b;} DayClipVert;
enum {DAY_NEAR=112};
static unsigned day_clip_count,day_clip_ground,day_clip_emit;
static DayClipVert day_clip_vert(Pos p,int u,int v,int shade){
 if(shade<=255)shade*=0x010101;
 return (DayClipVert){p,u,v,(shade>>16)&255,(shade>>8)&255,shade&255};
}
static DayClipVert day_clip_cross(DayClipVert o,DayClipVert i,int od,int id){
 int t=clamp((DAY_NEAR-od)*4096/(id-od),0,4096);
 return (DayClipVert){{day_lerp(o.p.x,i.p.x,t),day_lerp(o.p.y,i.p.y,t),day_lerp(o.p.z,i.p.z,t)},
  day_lerp(o.u,i.u,t),day_lerp(o.v,i.v,t),day_lerp(o.r,i.r,t),day_lerp(o.g,i.g,t),day_lerp(o.b,i.b,t)};
}
static int day_clip_color(DayClipVert v){return (v.r<<16)|(v.g<<8)|v.b;}
static __attribute__((noinline)) void day_lit_land(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2,int s0,int s1,int s2){
 int d[3]={depth(a),depth(b),depth(c)};
 if(d[0]>=DAY_NEAR&&d[1]>=DAY_NEAR&&d[2]>=DAY_NEAR){
  day_lit_tri_raw(a,b,c,u0,v0,u1,v1,u2,v2,s0,s1,s2);return;
 }
 if(d[0]<DAY_NEAR&&d[1]<DAY_NEAR&&d[2]<DAY_NEAR)return;
 DayClipVert in[3]={day_clip_vert(a,u0,v0,s0),day_clip_vert(b,u1,v1,s1),day_clip_vert(c,u2,v2,s2)},out[4];
 int n=0;
 for(int i=0;i<3;i++){
  int j=(i+1)%3,ai=d[i]>=DAY_NEAR,aj=d[j]>=DAY_NEAR;
  if(ai)out[n++]=in[i];
  if(ai!=aj)out[n++]=ai?day_clip_cross(in[j],in[i],d[j],d[i]):day_clip_cross(in[i],in[j],d[i],d[j]);
 }
 day_clip_count++;if(ground_pass==2)day_clip_ground++;
 for(int i=1;i<n-1;i++){
  DayClipVert a=out[0],b=out[i],c=out[i+1];
  day_clip_emit+=day_lit_tri_raw(a.p,b.p,c.p,a.u,a.v,b.u,b.v,c.u,c.v,day_clip_color(a),day_clip_color(b),day_clip_color(c));
 }
}
static void day_lit_tri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2,int s0,int s1,int s2){
 if(ground_pass==2){day_lit_land(a,b,c,u0,v0,u1,v1,u2,v2,s0,s1,s2);return;}
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if(cull_back&&((xy[2]-xy[0])*(xy[5]-xy[1])-(xy[3]-xy[1])*(xy[4]-xy[0]))<=0)return;
 if(next+sizeof(POLY_GT3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_GT3*p=(POLY_GT3*)next;setPolyGT3(p);
 if(s0<=255)s0*=0x010101;if(s1<=255)s1*=0x010101;if(s2<=255)s2*=0x010101;
 setRGB0(p,s0>>16,(s0>>8)&255,s0&255);setRGB1(p,s1>>16,(s1>>8)&255,s1&255);setRGB2(p,s2>>16,(s2>>8)&255,s2&255);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);setUV3(p,u0,v0,u1,v1,u2,v2);
 // Day water is the background layer, just like its fade strips.
 // day_sky() submits the opaque distant panorama first in this same
 // bucket; the reverse OT draws water before the panorama and therefore
 // cannot cover distant trees or clouds when the finite grid projects
 // above the blue haze. Foreground terrain and objects keep depth order.
 p->tpage=tpage;p->clut=0;addPrim(db[active].ot+((ground_pass==1||ground_pass==3)?OT_LEN-1:clamp(z+(ground_pass==2?450:ground_pass?500:0),1,OT_LEN-1)),p);next+=sizeof(*p);g_trace.polys++;
}
static void day_lit_quad(Pos a,Pos b,Pos c,Pos d,int u,int v,int u2,int v2,int s0,int s1,int s2,int s3){
 day_lit_tri(a,b,c,u,v,u2,v,u,v2,s0,s1,s2);
 day_lit_tri(b,d,c,u2,v,u2,v2,u,v2,s1,s3,s2);
}
static int day_grass_light(int x,int z){
 int dx=x-DAY_TREE_X,dz=z-DAY_TREE_Z;
 int shade=clamp(660-abs_i(dx)-abs_i(dz),0,600)*41/600;
 return clamp(120-shade+mul(12,isin(x*3+z))+mul(9,icos(z*5-x)),72,145);
}
static int day_water_light(int x,int z){
 int dist=abs_i(x-player.x)+abs_i(z-player.z);
 int fade=clamp(dist-520,0,1800);
 int green=142-fade*94/1800,blue=136-fade*25/1800;
 return (128<<16)|(green<<8)|blue;
}
/* Visual-only water transition beyond the current textured grid. The
 * original cells, UVs and vertex tint are unchanged. Fade strips share
 * the exact inside edges, then blend to the clear blue far background. */
enum {DAY_WATER_X0=-2160,DAY_WATER_X1=2640,DAY_WATER_Z0=-2200,DAY_WATER_Z1=6440,DAY_WATER_STEP=480,DAY_WATER_FADE=960};
/* World-position dependent transition only on the documented local
 * flight/landing route, not a global water replacement. No physics. */
static int day_haze_level(void){
 if(day_intro_tick||(!day_riding&&!day_rides))return 0;
 int x=clamp((player.x-960)*4096/440,0,4096);
 int z=clamp((player.z-650)*4096/400,0,4096),end=clamp((3100-player.z)*4096/450,0,4096);
 if(z<x)x=z;if(end<x)x=end;
 return mul(mul(x,x),3*4096-2*x);
}
/* Presentation-only blend; no assumption about unseen source inputs
 * or exact gravity. Once ride haze begins it also reduces the low view. */
static int day_cap_camera_weight(void){
 if(!day_flycam)return 0;
 int w=day_riding?4096-clamp(day_ride_tick*4096/100,0,4096):4096;
 if(day_riding)w=mul(w,4096-day_haze_level());
 return w;
}
static unsigned day_haze,day_haze_cutoff,day_haze_columns,day_haze_tiles;
static unsigned day_water_fade_strips;
static void day_water_fades(int xl,int xr,int zl,int zr,int haze){
 uint16_t old=tpage;ground_pass=3;
 for(int side=0;side<4;side++){
  int xside=side<2,edge=xside?(side==0?xr:xl):(side==2?zr:zl);
  int width=DAY_WATER_FADE-mul(448,haze);
  int outer=edge+((side==0||side==2)?width:-width);
  int tint=haze?((128-mul(128,haze))<<16)|((128+mul(48,haze))<<8)|(128+mul(12,haze)):128;
  int l=xside?zl:xl,r=xside?zr:xr;
  // A far strip can be offscreen even when the local grid is busy.
  if(abs_i(edge-(xside?player.x:player.z))>3200)continue;
  tpage=day_water_fade_page[side];
  for(int q=l;q<r;q+=DAY_WATER_STEP){
   int qe=q+480;if(haze&&qe>r)qe=r;
   int cx=xside?(edge+outer)/2:(q+qe)/2,cz=xside?(q+qe)/2:(edge+outer)/2;
   if(!coarse_visible(cx,cz,700))continue;
   unsigned before=g_trace.polys;
   if(xside){
    day_lit_quad((Pos){edge,150,q},(Pos){outer,150,q},(Pos){edge,150,qe},(Pos){outer,150,qe},0,64,63,127,
     day_water_light(edge,q),tint,day_water_light(edge,qe),tint);
   }else{
    day_lit_quad((Pos){q,150,edge},(Pos){qe,150,edge},(Pos){q,150,outer},(Pos){qe,150,outer},0,64,63,127,
     day_water_light(q,edge),day_water_light(qe,edge),tint,tint);
   }
   if(g_trace.polys>before)day_water_fade_strips++;
  }
 }
 tpage=old;ground_pass=1;
}
/* Independently calibrated local meadow illumination from C590,
 * C592/C596 and the archived still: emerald foreground and a softer
 * tree-side shadow. Static native RGB modulation, no new geometry or
 * texture pixels. Rows taper to the exact old colour at z=1450. */
static const uint32_t day_meadow_light[7][6]={
 {0x95c283,0xa0d38d,0x97ca84,0x88c977,0x88e177,0x93ec81},
 {0x88ad77,0x8eb67c,0x7da16d,0x78b368,0x89e878,0x9aec87},
 {0xa0d38d,0x98c585,0x87b676,0x88d077,0x95ec83,0x90ec7e},
 {0x8ab179,0x6c815d,0x6b8f5c,0x8ad879,0x98ec85,0x90ec7e},
 {0x89af78,0x667958,0x6b8e5c,0x8dd87b,0x95ec83,0x83e672},
 {0x708265,0x6a7a60,0x7b9a70,0x8bbc7f,0x8ec882,0x86c57a},
 {0x797979,0x818181,0x868686,0x858585,0x7c7c7c,0x717171}
};
static const uint32_t day_meadow_bank[7][2]={
 {0x6f9162,0x6eb160},
 {0x668159,0x73b165},
 {0x789e69,0x6cb15e},
 {0x67845a,0x6cb15e},
 {0x66835a,0x62ac55},
 {0x54614b,0x64935b},
 {0x5a5a5a,0x545454}
};
/* Keep the existing per-vertex shading evaluation: the reconstructed
 * simulation has frame-based animations, so avoid changing its cadence
 * just to optimize the local green light. The table affects green only. */
static inline unsigned day_meadow_tint(unsigned old,unsigned color){
 return (old<<16)|(color&0xff00)|old;
}
static void day_terrain(void){
 uint16_t old=tpage;tpage=groundpage;
 // Tiled native water lower than the grassy bank, independent world-space mesh.
 ground_pass=1;
 int xl=DAY_WATER_X0,xr=DAY_WATER_X1,zl=DAY_WATER_Z0,zr=DAY_WATER_Z1;
 while(xl<xr&&xl+240<player.x-2600)xl+=480;
 while(xr>xl&&xr-240>player.x+2600)xr-=480;
 while(zl<zr&&zl+240<player.z-3200)zl+=480;
 while(zr>zl&&zr-240>player.z+3200)zr-=480;
 int haze=day_haze_level(),cut=DAY_WATER_X1-mul(DAY_WATER_X1-720,haze);
 day_haze=haze;day_haze_cutoff=cut;day_haze_tiles=0;
 if(haze&&xr>cut)xr=cut;
 day_water_fade_strips=0;
 for(int z=-2200;z<6400;z+=480)for(int x=-2160;x<2640;x+=480){
  if((haze&&x>=cut)||abs_i(x+240-player.x)>2600||abs_i(z+240-player.z)>3200||!coarse_visible(x+240,z+240,480))continue;
  int xe=x+480;if(haze&&xe>cut)xe=cut;unsigned before=g_trace.polys;
  day_lit_quad((Pos){x,150,z},(Pos){xe,150,z},(Pos){x,150,z+480},(Pos){xe,150,z+480},0,64,63,127,
   day_water_light(x,z),day_water_light(xe,z),day_water_light(x,z+480),day_water_light(xe,z+480));
  if(g_trace.polys>before)day_haze_tiles++;
 }
 day_water_fades(xl,xr,zl,zr,haze);
 texture_tint=0;
 // Grass across each longitudinal row; narrow pale green banks match C.
 ground_pass=2;
 for(int i=0;i<DAY_NROWS-1;i++){
  int z=day_rows[i][0],z2=day_rows[i+1][0],l=day_rows[i][1],r=day_rows[i][2],l2=day_rows[i+1][1],r2=day_rows[i+1][2];
  if(abs_i((z+z2)/2-player.z)>2000)continue;
  if(i<6){
   day_lit_quad((Pos){l,0,z},(Pos){l+90,0,z},(Pos){l2,0,z2},(Pos){l2+90,0,z2},64,0,127,63,139,day_meadow_tint(day_grass_light(l+90,z)*3/4,day_meadow_bank[i][0]),139,day_meadow_tint(day_grass_light(l2+90,z2)*3/4,day_meadow_bank[i+1][0]));
   day_lit_quad((Pos){r-135,0,z},(Pos){r,0,z},(Pos){r2-135,0,z2},(Pos){r2,0,z2},64,0,127,63,day_meadow_tint(day_grass_light(r-135,z)*3/4,day_meadow_bank[i][1]),139,day_meadow_tint(day_grass_light(r2-135,z2)*3/4,day_meadow_bank[i+1][1]),139);
  }else{
  day_lit_quad((Pos){l,0,z},(Pos){l+90,0,z},(Pos){l2,0,z2},(Pos){l2+90,0,z2},64,0,127,63,139,day_grass_light(l+90,z)*3/4,139,day_grass_light(l2+90,z2)*3/4);
  day_lit_quad((Pos){r-135,0,z},(Pos){r,0,z},(Pos){r2-135,0,z2},(Pos){r2,0,z2},64,0,127,63,day_grass_light(r-135,z)*3/4,139,day_grass_light(r2-135,z2)*3/4,139);
  }
  int divs=(i>=7&&abs_i((z+z2)/2-player.z)>1150)?2:5;
  for(int j=0;j<divs;j++){
   int a=l+90+(r-l-225)*j/divs,b=l+90+(r-l-225)*(j+1)/divs,c=l2+90+(r2-l2-225)*j/divs,d=l2+90+(r2-l2-225)*(j+1)/divs;
   if(i<6)day_lit_quad((Pos){a,0,z},(Pos){b,0,z},(Pos){c,0,z2},(Pos){d,0,z2},0,0,63,63,
    day_meadow_tint(day_grass_light(a,z),day_meadow_light[i][j]),day_meadow_tint(day_grass_light(b,z),day_meadow_light[i][j+1]),day_meadow_tint(day_grass_light(c,z2),day_meadow_light[i+1][j]),day_meadow_tint(day_grass_light(d,z2),day_meadow_light[i+1][j+1]));
   else{
   day_lit_quad((Pos){a,0,z},(Pos){b,0,z},(Pos){c,0,z2},(Pos){d,0,z2},0,0,63,63,
    day_grass_light(a,z),day_grass_light(b,z),day_grass_light(c,z2),day_grass_light(d,z2));
   }
  }
  ground_pass=0;
  day_lit_quad((Pos){l,0,z},(Pos){l2,0,z2},(Pos){l+40,170,z},(Pos){l2+40,170,z2},64,0,127,63,139,139,60,60);
  day_lit_quad((Pos){r,0,z},(Pos){r2,0,z2},(Pos){r-45,170,z},(Pos){r2-45,170,z2},64,0,127,63,139,139,60,60);
  ground_pass=2;texture_tint=0;
 }
 ground_pass=0;tpage=old;
}
/* C600--610 shows a bright cyan flowing curtain beside the red
 * shore cap. Independently estimated scenic placement, excluded from
 * collision and any navigable route. */
static void day_foam_tri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2){
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if(next+sizeof(POLY_FT3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_FT3*p=(POLY_FT3*)next;setPolyFT3(p);setSemiTrans(p,1);setRGB0(p,128,128,128);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);setUV3(p,u0,v0,u1,v1,u2,v2);p->tpage=getTPage(2,1,704,0);p->clut=0;
 addPrim(db[active].ot+z,p);next+=sizeof(*p);g_trace.polys++;
}
static void day_foam_quad(Pos a,Pos b,Pos c,Pos d){
 day_foam_tri(a,b,c,0,224,63,224,0,255);day_foam_tri(b,d,c,63,224,63,255,0,255);
}
static __attribute__((noinline)) void day_waterfall(void){
 if(day_intro_tick||day_riding||player.x>1150||camera_eye.x>1150||player.z>1600||player.z<-200)return;
 if(!coarse_visible(1600,810,550))return;
 if(!day_waterfall_ready)day_waterfall_load();
 static const short xs[4]={1250,1430,1670,1940},zs[4]={900,840,780,700};
 static const short ys[6]={-1250,-970,-690,-410,-130,150};
 /* Only the dark bordering slopes visible in the reference are
  * suggested here, not a new mapped landmass. Their lower ends
  * meet the water and the unseen upper edges remain offscreen. */
 static const short lx[6]={1080,1100,1060,1130,1110,1190};
 static const short rx[6]={2210,2180,2240,2130,2160,2070};
 uint16_t old=tpage;tpage=day_cliff_page;
 for(int j=0;j<5;j++){
  Pos la={lx[j],ys[j],1010+j*9},lb={1250,ys[j],935},lc={lx[j+1],ys[j+1],1010+(j+1)*9},ld={1250,ys[j+1],935};
  Pos ra={1940,ys[j],735},rb={rx[j],ys[j],790+j*12},rc={1940,ys[j+1],735},rd={rx[j+1],ys[j+1],790+(j+1)*12};
  day_lit_land(la,lb,lc,0,64,63,64,0,127,0x243b80,0x162d75,0x243b80);day_lit_land(lb,ld,lc,63,64,63,127,0,127,0x162d75,0x182c60,0x243b80);
  day_lit_land(ra,rb,rc,0,64,63,64,0,127,0x193474,0x294a8d,0x193474);day_lit_land(rb,rd,rc,63,64,63,127,0,127,0x294a8d,0x253a72,0x193474);
 }
 tpage=getTPage(2,0,640,0);
 int phase=(-(g_trace.frames>>1))&15;int v=224+phase;
 for(int i=0;i<3;i++)for(int j=0;j<5;j++){
  Pos a={xs[i],ys[j],zs[i]},b={xs[i+1],ys[j],zs[i+1]},c={xs[i],ys[j+1],zs[i]},d={xs[i+1],ys[j+1],zs[i+1]};
  unsigned l=i==0?0x609090:i==1?0x90b0a0:0xc0e0b0;
  unsigned r=i==0?0x90b0a0:i==1?0xc0e0b0:0x507080;
  unsigned f=j==4?0xffffff:l,g=j==4?0xffffff:r;
  day_lit_land(a,b,c,0,v,63,v,0,v+15,l,r,f);day_lit_land(b,d,c,63,v,63,v+15,0,v+15,r,g,f);
 }
 /* Soft cyan-white foam along the visible estimated waterline. */
 day_foam_quad((Pos){1180,147,795},(Pos){1530,147,725},(Pos){1180,147,1025},(Pos){1530,147,955});
 day_foam_quad((Pos){1420,147,710},(Pos){1800,147,635},(Pos){1420,147,940},(Pos){1800,147,865});
  day_foam_quad((Pos){1230,-230,825},(Pos){1610,-195,760},(Pos){1230,150,825},(Pos){1610,150,760});
 int swell=mul(34,isin(g_trace.frames*115));
 day_foam_quad((Pos){1280,-100-swell,785},(Pos){1540,-115-swell,740},(Pos){1280,150,785},(Pos){1540,150,740});
 tpage=old;
}
/* Far background hue below the existing panorama, submitted after
 * the terrain so reverse OT draws it before water and skyline. */
static void day_haze_backdrop(void){
 if(!day_haze)return;
 if(next+sizeof(POLY_G4)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_G4*p=(POLY_G4*)next;setPolyG4(p);
 int r=8-mul(8,day_haze),g=66+mul(22,day_haze),b=182+mul(10,day_haze);
 setRGB0(p,8,66,182);setRGB1(p,8,66,182);setRGB2(p,r,g,b);setRGB3(p,r,g,b);
 int y=120-mul(96,day_haze);setXY4(p,0,y,320,y,0,y+32,320,y+32);
 addPrim(db[active].ot+OT_LEN-1,p);next+=sizeof(*p);g_trace.polys++;
}
/* Three local cyan column-like shapes observed through C622-628.
 * Their identity, positions, depth and mechanics are not documented.
 * Pure decoration, no new floor or collision. */
static int day_column_tint(int shade){
 return (clamp(shade+20,0,255)<<16)|(shade<<8)|clamp(shade*7/8,0,132);
}
static void day_haze_form(int x,int y,int z,int r,int height,int spin){
 if(!coarse_visible(x,z,r+100))return;
 Pos ring[6][8];int rad[6]={53,68,82,94,100,78};int yy[6]={y,y+12,y+30,y+51,y+72,y+height};
 uint16_t old=tpage;tpage=groundpage;int oldcull=cull_back;cull_back=1;
 for(int j=0;j<6;j++)for(int i=0;i<8;i++){
  int a=i*512+spin,rr=r*rad[j]/100;
  ring[j][i]=(Pos){x+mul(rr,icos(a)),yy[j],z+mul(rr,isin(a))};
 }
 unsigned before=g_trace.polys;
 int light=92+mul(52,day_haze);
 for(int i=0;i<8;i++){
  int k=(i+1)&7,ai=i*512+spin,ak=k*512+spin;
  day_lit_tri((Pos){x,y-8,z},ring[0][k],ring[0][i],31,95,31+mul(30,icos(ak)),95+mul(30,isin(ak)),31+mul(30,icos(ai)),95+mul(30,isin(ai)),day_column_tint(light+12),day_column_tint(light),day_column_tint(light));
  // Four concentric, stepped cellular rims, C624-626. Each has a pale
  // upper band and a slightly darker slope rather than a smooth cylinder.
  for(int j=0;j<4;j++){
   int hi=day_column_tint(light+12+(j&1)*4),lo=j==3?128:day_column_tint(light-16);
   day_lit_quad(ring[j][i],ring[j][k],ring[j+1][i],ring[j+1][k],0,64,63,127,hi,hi,lo,lo);
  }
  tpage=day_column_page;
  day_lit_quad(ring[4][i],ring[4][k],ring[5][i],ring[5][k],0,128,63,159,128,128,128,128);
  tpage=groundpage;
 }
 if(g_trace.polys>before)day_haze_columns++;
 cull_back=oldcull;tpage=old;
}
static void day_haze_forms(void){
 day_haze_columns=0;
 if(day_haze<512)return;
 day_haze_form(2120,-128,1410,126,595,64);
 day_haze_form(1580,-106,1840,146,555,192);
 day_haze_form(2450,-55,2110,118,510,320);
}
/* Continuous flared trunk and buttress roots, based on the visible C
 * trunk silhouettes. Decoration only: day_tree_solid stays unchanged. */
static __attribute__((noinline)) void day_tree_distant(void){
 enum {N=12,RINGS=6};
 Pos a[RINGS][N];
 static const short ys[]={0,-10,-86,-235,-700,-1500};
 static const short base[N]={456,327,424,319,463,334,398,326,470,337,418,328};
 static const short flare[N]={292,284,290,280,294,283,290,282,296,285,290,282};
 uint16_t old=tpage;tpage=groundpage;cull_back=1;
 for(int j=0;j<RINGS;j++)for(int i=0;i<N;i++){
  int ang=i*4096/N,rr=j==0?base[i]:j==1?310:j==2?flare[i]:j==3?275:j==4?250:208;
  int bend=j==5?-26:j==4?-8:0;
  a[j][i]=(Pos){DAY_TREE_X+bend+mul(rr,icos(ang)),ys[j],DAY_TREE_Z+mul(rr,isin(ang))};
 }
 for(int j=0;j<RINGS-1;j++)for(int i=0;i<N;i++){
  int k=(i+1)%N,si=107+mul(30,icos(i*4096/N+730)),sk=107+mul(30,icos(k*4096/N+730));
  int up=j==0?0:j==1?8:j==2?6:0,down=j==0?22:j==1?6:j==2?4:0;
  int v=j==0?114:j==1?103:64,v2=j==1?114:j==2?103:127;
  day_lit_quad(a[j+1][i],a[j+1][k],a[j][i],a[j][k],64,v,127,v2,si+up,sk+up,si-down,sk-down);
 }
 cull_back=0;tpage=old;
}
static __attribute__((noinline)) void day_tree_near(void){
 enum {N=12,RINGS=6};
 Pos a[RINGS][N];
 static const short ys[]={0,-10,-86,-235,-700,-1500};
 uint16_t old=tpage;tpage=getTPage(2,0,960,0);cull_back=1;
 for(int j=0;j<RINGS;j++)for(int i=0;i<N;i++){
  if(j<4){a[j][i]=(Pos){DAY_TREE_X+day_root_xz[j][i][0],day_root_y[j],DAY_TREE_Z+day_root_xz[j][i][1]};continue;}
  int ang=i*4096/N,rr=j==4?250:208;
  int bend=j==5?-26:j==4?-8:0;
  a[j][i]=(Pos){DAY_TREE_X+bend+mul(rr,icos(ang)),ys[j],DAY_TREE_Z+mul(rr,isin(ang))};
 }
 for(int j=0;j<RINGS-1;j++)for(int i=0;i<N;i++){
  int k=(i+1)%N;
  static const uint8_t vv[]={255,242,223,192,255,192};
  static const uint32_t light[5][24]={
  {0x79b96c,0x63a356,0x6aaa5d,0x549447,0x557a4e,0x3f6438,0x3f3444,0x291e2e,0x350e41,0x1f002b,0x3a1346,0x240030,0x461f52,0x30093c,0x552e61,0x3f184b,0x643d70,0x4e275a,0x6e477a,0x583164,0x7d877d,0x677167,0x83b878,0x6da262},
  {0x81c174,0x73b366,0x72b265,0x64a457,0x5d8256,0x4f7448,0x473c4c,0x392e3e,0x3d1649,0x2f083b,0x421b4e,0x340d40,0x4e275a,0x40194c,0x5d3669,0x4f285b,0x6c4578,0x5e376a,0x764f82,0x684174,0x858f85,0x778177,0x8bc080,0x7db272},
  {0x7fbf72,0x75b568,0x70b063,0x66a659,0x5b8054,0x51764a,0x453a4a,0x3b3040,0x3b1447,0x310a3d,0x40194c,0x360f42,0x4c2558,0x421b4e,0x5b3467,0x512a5d,0x6a4376,0x60396c,0x744d80,0x6a4376,0x838d83,0x798379,0x89be7e,0x7fb474},
  {0x79b96c,0x79b96c,0x6aaa5d,0x6aaa5d,0x557a4e,0x557a4e,0x3f3444,0x3f3444,0x350e41,0x350e41,0x3a1346,0x3a1346,0x461f52,0x461f52,0x552e61,0x552e61,0x643d70,0x643d70,0x6e477a,0x6e477a,0x7d877d,0x7d877d,0x83b878,0x83b878},
  {0x79b96c,0x79b96c,0x6aaa5d,0x6aaa5d,0x557a4e,0x557a4e,0x3f3444,0x3f3444,0x350e41,0x350e41,0x3a1346,0x3a1346,0x461f52,0x461f52,0x552e61,0x552e61,0x643d70,0x643d70,0x6e477a,0x6e477a,0x7d877d,0x7d877d,0x83b878,0x83b878}
  };
  day_lit_quad(a[j+1][i],a[j+1][k],a[j][i],a[j][k],(i&1)?63:0,vv[j+1],(i&1)?0:63,vv[j],light[j][i*2],light[j][k*2],light[j][i*2+1],light[j][k*2+1]);
 }
 cull_back=0;tpage=old;
}
/* The late cliff route is separated from this local tree study by
 * thousands of world units. Preserve its previous distant renderer. */
static void day_tree(void){
 if(player.z>4000){day_tree_distant();return;}
 day_tree_near();
}
static __attribute__((noinline)) void day_mush_legacy(void){
 Pos top={DAY_MUSH_X,DAY_MUSH_Y-15,DAY_MUSH_Z},bot={DAY_MUSH_X,DAY_MUSH_Y+28,DAY_MUSH_Z};
 Pos a[10],b[10];for(int i=0;i<10;i++){int ang=i*4096/10;a[i]=(Pos){DAY_MUSH_X+mul(139,icos(ang)),DAY_MUSH_Y,DAY_MUSH_Z+mul(125,isin(ang))};b[i]=(Pos){DAY_MUSH_X+mul(107,icos(ang)),DAY_MUSH_Y+34,DAY_MUSH_Z+mul(95,isin(ang))};}
 box(DAY_MUSH_X,150,DAY_MUSH_Z,17,DAY_MUSH_Y<0?215:150,17,0xace0cc);
 for(int i=0;i<10;i++){int k=(i+1)%10;tri(top,a[i],a[k],day_cap_pulse?((i&1)?0xb538e8:0x8526bf):((i&1)?0xf52c4e:0xd11937));quad(a[i],a[k],b[i],b[k],day_cap_pulse?0x4c157e:0x940d34);tri(bot,b[k],b[i],0xd18c9a);}
}
/* C600--610: low rounded red cap with smooth highlight and dark
 * beveled edge, purple after contact. Flat top coincides with existing
 * landing height; outer 12-sided radius conservatively covers the
 * established circular collision footprint. Geometry independent. */
static void day_cap_gtri(Pos a,Pos b,Pos c,unsigned ca,unsigned cb,unsigned cc,int bias){
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if((xy[2]-xy[0])*(xy[5]-xy[1])-(xy[3]-xy[1])*(xy[4]-xy[0])<=0)return;
 if(next+sizeof(POLY_G3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_G3*p=(POLY_G3*)next;setPolyG3(p);
 setRGB0(p,ca>>16,(ca>>8)&255,ca&255);setRGB1(p,cb>>16,(cb>>8)&255,cb&255);setRGB2(p,cc>>16,(cc>>8)&255,cc&255);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);addPrim(db[active].ot+clamp(z+bias,1,OT_LEN-1),p);next+=sizeof(*p);g_trace.polys++;
}
static __attribute__((noinline)) void day_mush_near(void){
 static const short ring[12][2]={{151,0},{131,76},{76,131},{0,151},{-76,131},{-131,76},{-151,0},{-131,-76},{-76,-131},{0,-151},{76,-131},{131,-76}};
 static const short lower[12][2]={{121,0},{105,61},{61,105},{0,121},{-61,105},{-105,61},{-121,0},{-105,-61},{-61,-105},{0,-121},{61,-105},{105,-61}};
 static const unsigned red[12]={0x61002c,0x510032,0x3c0035,0x290033,0x250037,0x330039,0x440038,0x5c0027,0x710020,0x81001e,0x7d001a,0x6d0021};
 static const unsigned purple[12]={0x501bba,0x3c1699,0x291182,0x190d6c,0x160b68,0x281078,0x33128e,0x5016a3,0x651cc3,0x7024cc,0x681cca,0x601dc0};
 const unsigned*rim=day_cap_pulse?purple:red;
 unsigned center=day_cap_pulse?0xb135e3:0xf0002e;
 Pos top={DAY_MUSH_X,DAY_MUSH_Y,DAY_MUSH_Z},bot={DAY_MUSH_X,DAY_MUSH_Y+32,DAY_MUSH_Z};
 Pos a[12],b[12];
 for(int i=0;i<12;i++){
  a[i]=(Pos){DAY_MUSH_X+ring[i][0],DAY_MUSH_Y,DAY_MUSH_Z+ring[i][1]};
  b[i]=(Pos){DAY_MUSH_X+lower[i][0],DAY_MUSH_Y+32,DAY_MUSH_Z+lower[i][1]};
 }
 /* Stem attaches at the underside; no top face that can bleed
  * through the cap in the PS1 ordering table. */
 Pos st[4],sb[4];static const short dir[4][2]={{17,17},{-17,17},{-17,-17},{17,-17}};
 for(int i=0;i<4;i++){st[i]=(Pos){DAY_MUSH_X+dir[i][0],DAY_MUSH_Y+32,DAY_MUSH_Z+dir[i][1]};sb[i]=(Pos){DAY_MUSH_X+dir[i][0],150,DAY_MUSH_Z+dir[i][1]};}
 for(int i=0;i<4;i++){int k=(i+1)&3;day_cap_gtri(st[i],st[k],sb[k],0x86bbaa,0xace0cc,0x389da0,12);day_cap_gtri(st[i],sb[k],sb[i],0x86bbaa,0x389da0,0x277780,12);}
 int old_cull=cull_back;cull_back=1;
 for(int i=0;i<12;i++){
  int k=(i+1)%12;
  day_cap_gtri(top,a[k],a[i],center,rim[k],rim[i],0);
  unsigned side=day_cap_pulse?((i>5)?0x35107e:0x230b58):((i>5)?0x590021:0x280031);
  quad(a[i],a[k],b[i],b[k],side);
  tri(bot,b[i],b[k],day_cap_pulse?0x210d43:0x31001c);
 }
 cull_back=old_cull;
}
static void day_mush(void){
 if(player.z>1700){day_mush_legacy();return;}
 day_mush_near();
}
static unsigned day_far_islets;
static void day_islet(int x,int z,int radius,int height){
 // These three distant bark proxies predate the documented local fog
 // field. Its shorter draw distance removes unsupported floating trunks
 // from the open island view; the real coastal tree is unchanged.
 if(day_haze&&abs_i(x-player.x)+abs_i(z-player.z)>4300-mul(3300,day_haze)+radius/2)return;
 if(!coarse_visible(x,z,radius))return;
 unsigned before=g_trace.polys;Pos a[8],b[8];uint16_t old=tpage;tpage=groundpage;
 for(int i=0;i<8;i++){int t=i*512;a[i]=(Pos){x+mul(radius,icos(t)),-height,z+mul(radius,isin(t))};b[i]=(Pos){x+mul(radius*2/3,icos(t)),180,z+mul(radius*2/3,isin(t))};}
 for(int i=0;i<8;i++){int k=(i+1)&7;ttri((Pos){x,-height,z},a[i],a[k],31,31,(i&1)?0:63,0,(k&1)?0:63,63);f_texquad(a[i],a[k],b[i],b[k],64,64,127,127);}
 if(g_trace.polys>before)day_far_islets++;tpage=old;
}
static __attribute__((noinline)) void day_creature_distant(void){
 if(day_enemy&&!day_enemy_timer)return;
 int x=DAY_ENEMY_X,z=DAY_ENEMY_Z,y=-mul(8,isin(g_trace.frames*180));
 if(day_enemy){y-=mul(95,isin((28-day_enemy_timer)*2048/28));x+=(28-day_enemy_timer)*4;}
 // Purple cap/blue body observed at tree (590s); hit effect a proxy.
 Pos a[6],b[6];for(int i=0;i<6;i++){int ang=i*683;a[i]=(Pos){x+mul(44,icos(ang)),y-65,z+mul(43,isin(ang))};b[i]=(Pos){x+mul(29,icos(ang)),y-28,z+mul(27,isin(ang))};}
 for(int i=0;i<6;i++){int k=(i+1)%6;tri((Pos){x,y-87,z},a[i],a[k],(i&1)?0x8429ad:0x9b48cc);quad(a[i],a[k],b[i],b[k],0x68368c);tri((Pos){x,y-5,z},b[i],b[k],0x438eaa);}
 for(int s=-1;s<=1;s+=2)box(x+22*s,y,z,10,18,14,0x18272c);
}
/* C590.0--591.2: squat purple-capped creature, pale underside
 * at rest, blue upright body and four dark paddle-like appendages when
 * active. Visual response only; no original rig, identity or new AI claim. */
static Pos day_creature_p(int x,int y,int z,int ang,int r,int h){
 return (Pos){x+mul(r,isin(ang)),y+h,z+mul(r,icos(ang))};
}
static uint32_t day_creature_colour(uint32_t a,uint32_t b,int mix){
 unsigned r=((a>>16)* (128-mix)+(b>>16)*mix)>>7;
 unsigned g=((((a>>8)&255)*(128-mix)+((b>>8)&255)*mix)>>7);
 unsigned bl=(((a&255)*(128-mix)+(b&255)*mix)>>7);
 return (r<<16)|(g<<8)|bl;
}
/* C591.0--592.8 shows a pale contact flash and later a bright
 * green central form with four dark paddles, also visible in the
 * archived Borman still. Use only the existing hit timer; the origin,
 * flight arc and effect identity are approximate, no new reward/collider. */
static Pos day_response_point(Pos p,int dir,int spin,int r,int tilt,int thick){
 int h=mul(r,icos(spin)),v=mul(r,isin(spin));
 int f=mul(v,isin(tilt))+thick,yy=mul(v,icos(tilt));
 return (Pos){p.x+mul(h,icos(dir))+mul(f,isin(dir)),p.y+yy,p.z-mul(h,isin(dir))+mul(f,icos(dir))};
}
static void day_response_gtri(Pos a,Pos b,Pos c,unsigned ca,unsigned cb,unsigned cc){
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if(next+sizeof(POLY_G3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_G3*p=(POLY_G3*)next;setPolyG3(p);
 setRGB0(p,ca>>16,(ca>>8)&255,ca&255);setRGB1(p,cb>>16,(cb>>8)&255,cb&255);setRGB2(p,cc>>16,(cc>>8)&255,cc&255);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);addPrim(db[active].ot+z,p);next+=sizeof(*p);g_trace.polys++;
}
static __attribute__((noinline)) void day_contact_flash(int x,int y,int z,int age){
 // Low-poly pale flash; no texture/source pixels are sampled.
 int dir=day_enemy_visual_dir,rad=24+age*8,tilt=120;
 Pos p={x+mul(48,icos(dir)),y-35,z-mul(48,isin(dir))};
 for(int i=0;i<8;i++){
  Pos a=day_response_point(p,dir,i*512,rad,tilt,0),b=day_response_point(p,dir,((i+1)&7)*512,rad,tilt,0);
  day_response_gtri(p,a,b,0xc8ffe1,0x279b45,0x279b45);
 }
}
static __attribute__((noinline)) void day_green_response(int age){
 int n=age-5,dir=day_enemy_visual_dir;
 int arc=mul(388,isin(n*2048/22)),drift=n*n*650/(22*22);
 Pos p={DAY_ENEMY_X+age*4+mul(48,icos(dir))+mul(drift,isin(dir)),-72-arc,DAY_ENEMY_Z-mul(48,isin(dir))+mul(drift,icos(dir))};
 int radius=36+clamp(n-12,0,10)*2,spin=age*226+512,tilt=mul(430,isin(age*137));
 Pos upper[8],rim[8],lower[8];
 for(int i=0;i<8;i++){
  int a=i*512+spin;
  upper[i]=day_creature_p(p.x,p.y,p.z,a,radius*3/4,-radius*2/3);
  rim[i]=day_creature_p(p.x,p.y,p.z,a,radius,0);
  lower[i]=day_creature_p(p.x,p.y,p.z,a,radius*3/4,radius*2/3);
 }
 Pos top={p.x,p.y-radius,p.z},bottom={p.x,p.y+radius,p.z};
 for(int i=0;i<8;i++){
  int k=(i+1)&7;
  tri(top,upper[i],upper[k],(i&1)?0x2dff13:0x17ff09);
  quad(upper[i],upper[k],rim[i],rim[k],(i&1)?0x26ff0c:0x20fc08);
  quad(rim[i],rim[k],lower[i],lower[k],(i&1)?0x21ff10:0x19ef0a);
  tri(bottom,lower[k],lower[i],0x0dd509);
 }
 for(int i=0;i<4;i++){
  int a=spin+i*1024,mid=radius*79/36,end=radius*105/36,tipbase=radius*94/36;
  Pos root=day_response_point(p,dir,a,radius-4,tilt,0),
      l=day_response_point(p,dir,a-198,mid,tilt,-4),r=day_response_point(p,dir,a+198,mid,tilt,-4),
      tip=day_response_point(p,dir,a,end,tilt,3),
      ridge=day_response_point(p,dir,a,radius*2,tilt,9),
      gl=day_response_point(p,dir,a-100,tipbase,tilt,2),gr=day_response_point(p,dir,a+100,tipbase,tilt,2);
  tri(root,l,ridge,0x030605);tri(root,ridge,r,0x0a1208);tri(l,tip,ridge,0x071109);tri(ridge,tip,r,0x030604);
  tri(root,r,l,0x030503);tri(l,r,tip,0x08110a);tri(gl,tip,gr,0x1afc16);
 }
}
/* Local cap artwork, using the unused daylight VRAM region below the
 * horizon CLUT and above the dialogue atlas. Topology and state are separate. */
static __attribute__((noinline)) void day_creature_cap_face(Pos a,Pos b,Pos c,int x,int z){
 int u0=clamp(16+(a.x-x)*15/56,0,31),v0=136+clamp(16+(a.z-z)*15/56,0,31);
 int u1=clamp(16+(b.x-x)*15/56,0,31),v1=136+clamp(16+(b.z-z)*15/56,0,31);
 int u2=clamp(16+(c.x-x)*15/56,0,31),v2=136+clamp(16+(c.z-z)*15/56,0,31);
 unsigned save=tpage,shade=texture_shade,tint=texture_tint;
 tpage=getTPage(2,0,640,0);texture_shade=128;texture_tint=0;
 ttri(a,b,c,u0,v0,u1,v1,u2,v2);
 tpage=save;texture_shade=shade;texture_tint=tint;
}
static __attribute__((noinline)) void day_creature_near(void){
 if(day_enemy&&!day_enemy_timer)return;
 int age=28-day_enemy_timer;
 if(day_enemy&&age>=5){day_green_response(age);return;}
 int x=DAY_ENEMY_X,z=DAY_ENEMY_Z,y=-mul(8,isin(g_trace.frames*180));
 if(day_enemy){y-=mul(95,isin((28-day_enemy_timer)*2048/28));x+=(28-day_enemy_timer)*4;}
 int dx=player.x-x,dz=player.z-z;
 int alert=day_enemy?128:clamp((260-abs_i(dx)-abs_i(dz))*128/150,0,128);
 int face=abs_i(dx)*2<abs_i(dz)?(dz>=0?0:2048):abs_i(dz)*2<abs_i(dx)?(dx>=0?1024:3072):(dx>=0?(dz>=0?512:1536):(dz>=0?3584:2560));
 int h=34+alert*64/128,capy=-h;
 Pos bodytop[8],bodywaist[8],bodybell[8],bodybase[8],capcrown[8],caprim[8],capunder[8];
 for(int i=0;i<8;i++){
  int ang=i*512;
  /* C590.5: narrow upper shaft, rounded shoulder and flared lower bell.
   * Keep the original root and height; the bottom narrows under the flare. */
  int wide=39+alert/32;
  bodytop[i]=day_creature_p(x,y,z,ang,23,capy);
  bodywaist[i]=day_creature_p(x,y,z,ang,27+alert/32,-h*3/5);
  bodybell[i]=day_creature_p(x,y,z,ang,wide+12+alert/32,-h/5);
  bodybase[i]=day_creature_p(x,y,z,ang,wide-10,-4);
  capcrown[i]=day_creature_p(x,y,z,ang,30,capy-13+alert*3/128);
  caprim[i]=day_creature_p(x,y,z,ang,56,capy-6);
  capunder[i]=day_creature_p(x,y,z,ang,43,capy+4);
 }
 Pos top={x,y+capy-15+alert*3/128,z},under={x,y+capy+8,z};
 unsigned pale=day_creature_colour(0xa6c0bf,0x0963b4,alert),shade=day_creature_colour(0x536d78,0x055894,alert);
 for(int i=0;i<8;i++){
  int k=(i+1)&7;
  unsigned base=(i&1)?shade:pale;
  quad(bodytop[i],bodytop[k],bodywaist[i],bodywaist[k],tint(base,242));
  quad(bodywaist[i],bodywaist[k],bodybell[i],bodybell[k],base);
  quad(bodybell[i],bodybell[k],bodybase[i],bodybase[k],tint(base,225));
  day_creature_cap_face(top,capcrown[i],capcrown[k],x,z);
  day_creature_cap_face(capcrown[i],capcrown[k],caprim[i],x,z);
  day_creature_cap_face(capcrown[k],caprim[k],caprim[i],x,z);
  quad(caprim[i],caprim[k],capunder[i],capunder[k],(i&1)?0x361353:0x4c1b67);
  tri(under,capunder[k],capunder[i],0x43195d);
 }
 if(alert>=20){
  // Dark face markings on the blue body; camera-facing side follows
  // the existing centre and not an independent collision entity.
  int rr=29+alert/32,side=10,yy=y-h*3/5;
  int cs=icos(face),sn=isin(face);
  for(int sign=-1;sign<=1;sign+=2){
   Pos p={x+mul(rr,sn)+mul(side*sign,cs),yy,z+mul(rr,cs)-mul(side*sign,sn)};
   Pos a={p.x-mul(5,cs),p.y-6,p.z+mul(5,sn)},b={p.x+mul(5,cs),p.y-6,p.z-mul(5,sn)};
   Pos c={p.x-mul(4,cs),p.y+5,p.z+mul(4,sn)},d={p.x+mul(4,cs),p.y+5,p.z-mul(4,sn)};
   quad(a,b,c,d,0x101b2a);
  }
  int mouthr=rr+clamp(14*(39+alert/32+12+alert/32-(27+alert/32))/(h*2/5),0,24);
  Pos p={x+mul(mouthr,sn),yy+14,z+mul(mouthr,cs)};
  quad((Pos){p.x-mul(9,cs),p.y-2,p.z+mul(9,sn)},(Pos){p.x+mul(9,cs),p.y-2,p.z-mul(9,sn)},(Pos){p.x-mul(6,cs),p.y+3,p.z+mul(6,sn)},(Pos){p.x+mul(6,cs),p.y+3,p.z-mul(6,sn)},0x192a3a);
 }
 /* C590.5/591 dark appendages bend at a narrow joint and finish in
  * broad angular paddles. The rise, sway, low-alert retraction and
  * maximum extent are still independently estimated visual motion. */
 for(int i=0;i<4;i++){
  int ang=face+512+i*1024,spread=26+alert*75/128;
  int sway=mul(alert/10,isin(g_trace.frames*150+i*713)),h2=-7-alert*22/128+sway;
  int bend=alert*18/128,elbow=(29+spread)/2;
  Pos a=day_creature_p(x,y,z,ang-100,29,-h/4),
      b=day_creature_p(x,y,z,ang+100,29,-h/4),
      c=day_creature_p(x,y,z,ang-145,elbow,h2-bend),
      d=day_creature_p(x,y,z,ang+145,elbow,h2-bend),
      e=day_creature_p(x,y,z,ang-235,spread-6,h2+2),
      f=day_creature_p(x,y,z,ang+235,spread-6,h2+2),
      g=day_creature_p(x,y,z,ang-105,spread+5,h2+6),
      j=day_creature_p(x,y,z,ang+105,spread+5,h2+6);
  quad(a,b,c,d,0x080f1b);
  quad(c,d,e,f,0x111d2a);
  quad(e,f,g,j,0x090d18);
 }
 if(day_enemy)day_contact_flash(x,y,z,age);
}
/* Preserve the legacy distant path and its pacing outside this
 * source-documented local encounter. */
static void day_creature(void){
 if(player.z>1800){day_creature_distant();return;}
 day_creature_near();
}
/* Four distinct silhouettes. Radii, top y and conservative gameplay
 * support are independent: all eight top edges enclose the old support.
 * C620-626 shows a dark tapered, blunt underside and green tufts at the
 * shoulders, not a regular point-ended prism. Hidden profiles estimated. */
typedef struct {short rotation;uint8_t rim[8],shoulder[8],base[8];short height,shiftx,shiftz;} DayIslandSkin;
static const DayIslandSkin day_island_skin[DAY_NISLANDS]={
 {  64,{104,102,112,104,101,108,106,102},{91,98,90,88,93,89,95,90},{30,49,42,37,35,48,42,35},108,-12,7},
 { 192,{101,112,103,109,102,106,112,101},{88,95,93,90,89,94,90,87},{39,43,30,46,42,35,48,36},132,10,-8},
 { 320,{107,102,104,113,102,108,103,110},{93,89,97,90,87,97,88,93},{44,37,47,38,34,40,47,35},125,-9,-10},
 { 448,{101,106,111,103,108,102,105,109},{89,96,92,91,97,89,93,90},{40,49,36,37,43,35,45,33},116,8,11}
};
// Verify actual integer SDK trigonometry and all 32 top edges at load.
static void day_island_check_support(void){
 day_island_support_mask=0;
 for(int id=0;id<DAY_NISLANDS;id++){
  const DayIsland*a=&day_islands[id];const DayIslandSkin*m=&day_island_skin[id];
  int x[8],z[8],support=a->r-18;
  for(int i=0;i<8;i++){int ang=i*512+m->rotation,rt=a->r*m->rim[i]/100;x[i]=mul(rt,icos(ang));z[i]=mul(rt,isin(ang));}
  for(int i=0;i<8;i++){
   int k=(i+1)&7,dx=x[k]-x[i],dz=z[k]-z[i],cross=x[i]*z[k]-z[i]*x[k];
   if(cross>0&&(uint64_t)cross*cross>=(uint64_t)support*support*(dx*dx+dz*dz))day_island_support_mask|=1u<<(id*8+i);
  }
 }
}
/* Precomputed local grass tint for the fixed four island meshes. Each
 * row holds eight rim colors plus a center color. Explicitly initialized
 * for both LODs, no per-frame color computation. */
static const uint32_t day_island_top_light[DAY_NISLANDS][9]={
 {0x5f8941,0x659145,0x649045,0x5d8640,0x557a3a,0x4f7236,0x507337,0x577d3c,0x93dc65},
 {0x436058,0x46655c,0x44625a,0x3c5750,0x344b45,0x324842,0x334943,0x3a544d,0x689c8f},
 {0x557a3a,0x577d3c,0x547839,0x4b6c33,0x43612e,0x415e2d,0x45632f,0x4d6f35,0x80c058},
 {0x608a42,0x618b42,0x5b833e,0x537739,0x4c6d34,0x4b6c33,0x517437,0x59803d,0x8cd160},
};
static void day_local_island(int id){
 const DayIsland*a=&day_islands[id];const DayIslandSkin*m=&day_island_skin[id];
 int x=a->x,y=a->y,z=a->z,r=a->r;
 if(!coarse_visible(x,z,r+100))return;
 int detail=abs_i(x-player.x)+abs_i(z-player.z)<1450;
 Pos top[8],shoulder[8],base[8];int u[8],v[8];const uint32_t *light=day_island_top_light[id];
 uint16_t old=tpage;tpage=groundpage;int oldcull=cull_back;cull_back=1;
 for(int i=0;i<8;i++){
  int ang=i*512+m->rotation,cs=icos(ang),sn=isin(ang);
  int rt=r*m->rim[i]/100,rs=r*m->shoulder[i]/100,rb=r*m->base[i]/100;
  top[i]=(Pos){x+mul(rt,cs),y,z+mul(rt,sn)};
  if(detail)shoulder[i]=(Pos){x+mul(rs,cs),y+r*(22+(i*7+id*3)%11)/100,z+mul(rs,sn)};
  int bottom=y+r*m->height/100;
  base[i]=(Pos){x+m->shiftx+mul(rb,cs),bottom,z+m->shiftz+mul(rb,sn)};
  u[i]=31+mul(30,cs);v[i]=31+mul(30,sn);
 }

 for(int i=0;i<8;i++){
  int k=(i+1)&7;
  day_lit_tri((Pos){x,y,z},top[k],top[i],31,31,u[k],v[k],u[i],v[i],light[8],light[i],light[k]);
 }
 tpage=day_island_sidepage;
 for(int i=0;i<8;i++){
  int k=(i+1)&7;
  if(!detail){
   ttri_raw(top[i],top[k],base[i],0,64,63,64,0,127);
   ttri_raw(top[k],base[k],base[i],63,64,63,127,0,127);
   continue;
  }
  int shade=105+mul(24,icos(i*512+m->rotation-768));
  day_lit_quad(top[i],top[k],shoulder[i],shoulder[k],0,64,63,82,shade,shade,101,101);
  day_lit_quad(shoulder[i],shoulder[k],base[i],base[k],0,82,63,127,101,101,90,90);
  tri((Pos){x+m->shiftx,y+r*m->height/100,z+m->shiftz},base[i],base[k],0x080b06);
 }
 // The distant LOD has the same closed base. Its underside is only
 // visible to a camera below that plane (e.g. a falling player).
 if(!detail&&camera_eye.y>y+r*m->height/100)
  for(int i=0;i<8;i++)tri((Pos){x+m->shiftx,y+r*m->height/100,z+m->shiftz},base[i],base[(i+1)&7],0x080b06);
 cull_back=oldcull;tpage=old;
}
static void day_float_island(int x,int y,int z,int r,int solid){
 if(!coarse_visible(x,z,r+100))return;
 Pos top[7],low[7],tip={x,y+290,z};uint16_t old=tpage;tpage=groundpage;
 for(int i=0;i<7;i++){int ang=i*4096/7;top[i]=(Pos){x+mul(r,icos(ang)),y,z+mul(r,isin(ang))};low[i]=(Pos){x+mul(r*3/4,icos(ang)),y+120,z+mul(r*3/4,isin(ang))};}
 for(int i=0;i<7;i++){int k=(i+1)%7,ang=i*4096/7,aa=k*4096/7;
  ttri((Pos){x,y,z},top[i],top[k],31,31,31+mul(30,icos(ang)),31+mul(30,isin(ang)),31+mul(30,icos(aa)),31+mul(30,isin(aa)));
  quad(top[i],top[k],low[i],low[k],(i&1)?0x172b0e:0x263916);tri(tip,low[k],low[i],0x101d0f);
 }
 tpage=old;
}
/* The C613-623 flyer has a tall gold head and thin neck, pointed
 * scarlet body, narrow segmented wings, and a red/gold lower grip.
 * Independent jointed visual approximation; original species/rig unknown. */
static Pos flypos(Pos c,int x,int y,int z,int cs,int sn){return (Pos){c.x+mul(cs,x)+mul(sn,z),c.y+y,c.z-mul(sn,x)+mul(cs,z)};}
typedef struct {Pos c;int cs,sn;} FlyModel;
typedef struct {short x,y,z,rx,rz;} FlyRing;
static int day_fly_phase,day_fly_tip_y,day_fly_span,day_fly_grip_error;
static unsigned day_fly_polys,day_fly_wings;
static Pos fly_pt(FlyModel m,Pos p){return flypos(m.c,p.x,p.y,p.z,m.cs,m.sn);}
static int fly_front(Pos a,Pos b,Pos c){
 int ax=b.x-a.x,ay=b.y-a.y,az=b.z-a.z,bx=c.x-a.x,by=c.y-a.y,bz=c.z-a.z;
 int nx=ay*bz-az*by,ny=az*bx-ax*bz,nz=ax*by-ay*bx;
 return nx*(a.x-camera_eye.x)+ny*(a.y-camera_eye.y)+nz*(a.z-camera_eye.z)>0;
}
static void fly_tex(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2,int shade){
 if(cull_back&&!fly_front(a,b,c))return;
 texture_shade=shade;ttri_raw(a,b,c,u0,160+v0,u1,160+v1,u2,160+v2);
}
static void fly_shell(FlyModel m,const FlyRing *shape,int n,int tile){
 // Six-sided asymmetric torso/head/bell lenses. The shoulder height
 // and long lower taper are independent, unlike the old symmetric diamond.
 enum {N=6};Pos rim[N];
 for(int k=0;k<N;k++){
  int a=k*4096/N;
  rim[k]=flypos(m.c,shape[1].x+mul(shape[1].rx,icos(a)),shape[1].y,shape[1].z+mul(shape[1].rz,isin(a)),m.cs,m.sn);
 }
 int u=tile*16;
 Pos top=flypos(m.c,shape[0].x,shape[0].y,shape[0].z,m.cs,m.sn);
 Pos bot=flypos(m.c,shape[2].x,shape[2].y,shape[2].z,m.cs,m.sn);
 for(int k=0;k<N;k++){
  int q=(k+1)%N,shade=114+mul(20,icos(k*4096/N-768)),u0=u+(k%3)*15/3,u1=u+(k%3+1)*15/3;
  fly_tex(top,rim[q],rim[k],(u0+u1)/2,0,u1,16,u0,16,shade+8);
  fly_tex(bot,rim[k],rim[q],(u0+u1)/2,31,u0,16,u1,16,shade-5);
 }
}
static void fly_strut(FlyModel m,Pos a,Pos b,int width,unsigned color){
 // Tapered view-facing strip; keeps the slender silhouette without two
 // crossed quads and near clipping each limb in the distant ride view.
 Pos p=fly_pt(m,a),q=fly_pt(m,b);
 int dx=mul(view.m[0][0],q.x-p.x)+mul(view.m[0][2],q.z-p.z);
 int dy=mul(view.m[1][0],q.x-p.x)+mul(view.m[1][1],q.y-p.y)+mul(view.m[1][2],q.z-p.z);
 int horizontal=abs_i(dx)>=abs_i(dy);
 Pos off=horizontal?(Pos){mul(view.m[1][0],width),mul(view.m[1][1],width),mul(view.m[1][2],width)}:
  (Pos){mul(view.m[0][0],width),0,mul(view.m[0][2],width)};
 Pos r={p.x-off.x,p.y-off.y,p.z-off.z},t={p.x+off.x,p.y+off.y,p.z+off.z};
 tri_raw(r,t,q,color);
}
static void fly_wing(FlyModel m,int side,int phase){
 // Shoulder, elbow and wrist have phase-lagged hinge angles, with
 // narrow swept membranes and a forked tip rather than one flat fan.
 const int len[3]={74,91,105},chord[4]={9,45,36,7},back[3]={-12,-28,-48};
 int a[3]={mul(810,isin(phase)),mul(810,isin(phase))+mul(440,isin(phase-390))+70,
  mul(810,isin(phase))+mul(670,isin(phase-770))+145};
 Pos p[4]={{side*25,-26,-5}},lead[4],ridge[4],trail[4];
 for(int j=0;j<3;j++){
  a[j]=clamp(a[j],-1250,1380);
  p[j+1]=(Pos){p[j].x+side*mul(len[j],icos(a[j])),p[j].y+mul(len[j],isin(a[j])),p[j].z+back[j]};
 }
 int old=cull_back;cull_back=0;
 // C613–616: a narrow folded red-brown membrane has a darker outer
 // panel and uneven midrib. Preserve the articulated leading edge,
 // phase, actual tip/span and hand contact; refine only surface shape.
 for(int j=0;j<4;j++){
  int fold=mul(chord[j]/5,isin(phase+j*460));
  lead[j]=fly_pt(m,p[j]);
  ridge[j]=fly_pt(m,(Pos){p[j].x-side*chord[j]/10,p[j].y-chord[j]/4+fold,p[j].z-chord[j]/2});
  trail[j]=fly_pt(m,(Pos){p[j].x-side*chord[j]/4,p[j].y+chord[j]/5,p[j].z-chord[j]});
 }
 unsigned before=g_trace.polys;
 for(int j=0;j<3;j++){
  int shade=121-j*10;
  texture_tint=((shade*85/100)<<16)|((shade*60/100)<<8)|(shade*55/100);
  fly_tex(lead[j],lead[j+1],ridge[j],16,0,31,0,16,15,shade);
  fly_tex(lead[j+1],ridge[j+1],ridge[j],31,0,31,15,16,15,shade);
  texture_tint=((shade*58/100)<<16)|((shade*45/100)<<8)|(shade*45/100);
  fly_tex(ridge[j],ridge[j+1],trail[j],16,15,31,15,16,31,shade);
  fly_tex(ridge[j+1],trail[j+1],trail[j],31,15,31,31,16,31,shade);
  texture_tint=0;
  if(day_riding&&j==1)fly_strut(m,p[j],p[j+1],4,0x651c17);
 }
 Pos hook=fly_pt(m,(Pos){p[3].x-side*14,p[3].y+9,p[3].z-19});
 if(day_riding)tri_raw(lead[3],trail[3],hook,0x7d2818);
 cull_back=old;
 if(g_trace.polys>before)day_fly_wings|=side<0?1:2;
 if(side>0){day_fly_tip_y=p[3].y;day_fly_span=abs_i(p[3].x)*2;}
}
/* Mounted view C613–615: ochre sack-like head, rounded shoulders,
 * dark underside. Four closed rings rather than a pointed diamond.
 * Keep the original anchor, neck, crest, beak, antenna and hand grip. */
static void fly_mounted_head(FlyModel m,int bend){
 const int y[4]={-250,-230,-177,-158},z[4]={12,17,20,14},rx[4]={10,23,29,13},rz[4]={12,29,30,13};
 Pos r[4][6];for(int i=0;i<4;i++)for(int k=0;k<6;k++){
  int a=k*4096/6;r[i][k]=flypos(m.c,mul(rx[i],icos(a)),y[i],z[i]+bend+mul(rz[i],isin(a)),m.cs,m.sn);
 }
 for(int i=0;i<3;i++)for(int k=0;k<6;k++){
  int n=(k+1)%6,u0=32+k%3*5,u1=u0+5,shade=112+mul(24,icos(k*4096/6-768));
  int warm=i==0?83:i==1?70:58;
  texture_tint=((shade*warm/100)<<16)|((shade*(i==0?78:45)/100)<<8)|(shade*45/100);
  fly_tex(r[i][k],r[i][n],r[i+1][k],u0,i*10,u1,i*10,u0,(i+1)*10,shade);
  fly_tex(r[i][n],r[i+1][n],r[i+1][k],u1,i*10,u1,(i+1)*10,u0,(i+1)*10,shade);
 }
 Pos top=flypos(m.c,0,y[0],z[0]+bend,m.cs,m.sn),bottom=flypos(m.c,0,y[3],z[3]+bend,m.cs,m.sn);
 for(int k=0;k<6;k++){int n=(k+1)%6;
  texture_tint=0x6a5638;fly_tex(top,r[0][n],r[0][k],39,0,47,10,32,10,116);
  texture_tint=0x502e28;fly_tex(bottom,r[3][k],r[3][n],39,31,32,24,47,24,88);
 }
 texture_tint=0;
}
/* Compact ochre free-hover head. Four longitudinal rings preserve the
 * broad blunt wedge seen from the side in C602.75–604.50. Closed surfaces. */
static void fly_idle_head(FlyModel m,int bend){
 const int z[4]={-6,13,66,85},y[4]={-137,-137,-134,-131},rx[4]={11,23,29,18},ry[4]={13,22,25,19};
 Pos r[4][6];
 for(int i=0;i<4;i++)for(int k=0;k<6;k++){
  int a=k*4096/6;
  r[i][k]=flypos(m.c,mul(rx[i],icos(a)),y[i]+mul(ry[i],isin(a)),z[i]+bend,m.cs,m.sn);
 }
 for(int i=0;i<3;i++)for(int k=0;k<6;k++){
  int n=(k+1)%6,u0=32+k%3*5,u1=u0+5,shade=101+mul(22,icos(k*4096/6-768));
  int top=k>=3;texture_tint=((shade*(top?88:68)/100)<<16)|((shade*(top?70:35)/100)<<8)|(shade*50/100);
  fly_tex(r[i][k],r[i+1][k],r[i][n],u0,i*10,u0,(i+1)*10,u1,i*10,shade);
  fly_tex(r[i][n],r[i+1][k],r[i+1][n],u1,i*10,u0,(i+1)*10,u1,(i+1)*10,shade);
 }
 Pos a=flypos(m.c,0,y[0],z[0]+bend,m.cs,m.sn),b=flypos(m.c,0,y[3],z[3]+bend,m.cs,m.sn);
 for(int k=0;k<6;k++){
  int n=(k+1)%6;texture_tint=k>=3?0x594a35:0x502f30;
  fly_tex(a,r[0][k],r[0][n],39,16,32,8,47,8,92);
  fly_tex(b,r[3][n],r[3][k],39,16,47,24,32,24,111);
 }
 texture_tint=0;
}
/* Free hovering torso: fuller shoulder and lower scarlet segment.
 * Closed 6-sided rings; the mounted geometry remains the old mesh. */
static void fly_idle_body(FlyModel m){
 const int y[4]={-43,-20,28,69},rx[4]={17,36,33,10},rz[4]={14,26,22,8};
 Pos r[4][6];for(int i=0;i<4;i++)for(int k=0;k<6;k++){
  int a=k*4096/6;r[i][k]=flypos(m.c,mul(rx[i],icos(a)),y[i],mul(rz[i],isin(a)),m.cs,m.sn);
 }
 for(int i=0;i<3;i++)for(int k=0;k<6;k++){
  int n=(k+1)%6,u0=k%3*5,u1=u0+5,shade=104+mul(23,icos(k*4096/6-768));
  fly_tex(r[i][k],r[i][n],r[i+1][k],u0,i*10,u1,i*10,u0,(i+1)*10,shade);
  fly_tex(r[i][n],r[i+1][n],r[i+1][k],u1,i*10,u1,(i+1)*10,u0,(i+1)*10,shade);
 }
 Pos top=flypos(m.c,0,y[0],0,m.cs,m.sn),bottom=flypos(m.c,0,y[3],0,m.cs,m.sn);
 for(int k=0;k<6;k++){int n=(k+1)%6;
  fly_tex(top,r[0][n],r[0][k],7,0,15,10,0,10,112);
  fly_tex(bottom,r[3][k],r[3][n],7,31,0,24,15,24,88);
 }
}
/* A short flat narrow ribbon with two shaded faces. Close joints at
 * the bends retain the W silhouette even when a wing is foreshortened. */
static void fly_idle_ribbon(FlyModel m,Pos a,Pos b,int width,unsigned c,unsigned d){
 Pos p=fly_pt(m,a),q=fly_pt(m,b);
 int dx=mul(view.m[0][0],q.x-p.x)+mul(view.m[0][2],q.z-p.z);
 int dy=mul(view.m[1][0],q.x-p.x)+mul(view.m[1][1],q.y-p.y)+mul(view.m[1][2],q.z-p.z);
 Pos off=abs_i(dx)>=abs_i(dy)?(Pos){mul(view.m[1][0],width),mul(view.m[1][1],width),mul(view.m[1][2],width)}:
  (Pos){mul(view.m[0][0],width),0,mul(view.m[0][2],width)};
 Pos r={p.x-off.x,p.y-off.y,p.z-off.z},t={p.x+off.x,p.y+off.y,p.z+off.z};
 Pos u={q.x-off.x,q.y-off.y,q.z-off.z},v={q.x+off.x,q.y+off.y,q.z+off.z};
 tri_raw(r,t,u,c);tri_raw(t,v,u,d);
}
/* Free hovering silhouettes in C602.75–604.50: two narrow rear
 * appendages bend in a zigzag rather than the long, near-straight
 * mounted-flight blades. Independent shape/phase; no new actors or AI. */
static void fly_idle_appendage(FlyModel m,int side,int phase){
 Pos local[5]={{side*24,-22,-9},{side*43,-57,-49},{side*52,-12,-89},{side*65,-50,-131},{side*70,-22,-173}};
 int old=cull_back;cull_back=0;
 unsigned before=g_trace.polys;
 for(int i=1;i<5;i++){
  local[i].y+=mul(10,isin(phase+i*450+side*200));
  local[i].x+=side*mul(10,isin(phase+i*320));
 }
 for(int i=0;i<4;i++)fly_idle_ribbon(m,local[i],local[i+1],6-i/2,0x762419,0x451b14);
 cull_back=old;
 if(g_trace.polys>before)day_fly_wings|=side<0?1:2;
 if(side>0){day_fly_tip_y=local[4].y;day_fly_span=abs_i(local[4].x)*2;}
}
static void day_flying(void){
 day_fly_polys=day_fly_wings=0;day_fly_phase=day_fly_tip_y=day_fly_span=0;day_fly_grip_error=0;
 if(!day_invited||day_riding==2||(day_rides&&!day_riding&&!day_mush_here(player.x,player.z)))return;
 Pos c=day_riding==1?(Pos){player.x,player.y-330,player.z}:(Pos){DAY_MUSH_X+20,-425+mul(18,isin(g_trace.frames*90)),DAY_MUSH_Z+15};
 if(!coarse_visible(c.x,c.z,510))return;
 int q=day_riding?alice_heading-768:1024,cs=icos(q),sn=isin(q);
 FlyModel m={c,cs,sn};unsigned before=g_trace.polys;
 int oldc=cull_back,olds=texture_shade,oldt=texture_tint;uint16_t old=tpage;
 tpage=day_fly_page;texture_tint=0;cull_back=1;
 const FlyRing body[]={{0,-45,0,16,13},{0,-20,0,35,23},{0,72,5,7,6}};
 if(day_riding)fly_shell(m,body,3,0);else fly_idle_body(m);
 int phase=(g_trace.frames*425)&4095;day_fly_phase=phase;
 int bend=mul(13,isin(phase-420));
 if(day_riding)fly_mounted_head(m,bend);
 else fly_idle_head(m,bend);
 // Long bowed dark-gold stem, two small red crest pieces and thin antenna.
 cull_back=0;
 #define FP(x,y,z) flypos(c,x,y,z,cs,sn)
 if(day_riding){
 fly_strut(m,(Pos){0,-45,0},(Pos){0,-104,bend/2},5,0x69412a);
 fly_strut(m,(Pos){0,-104,bend/2},(Pos){0,-158,14+bend},4,0x5b4820);
 tri_raw(FP(-9,-237,13+bend),FP(8,-237,13+bend),FP(0,-264,18+bend),0xe44411);
 if(day_riding)tri_raw(FP(-7,-235,4+bend),FP(6,-236,4+bend),FP(-4,-250,-1+bend),0xb72d12);
 fly_strut(m,(Pos){0,-259,18+bend},(Pos){-5,-275,17+bend},3,0x211c12);
 if(day_riding)fly_strut(m,(Pos){-5,-275,17+bend},(Pos){-15,-285,12+bend},2,0x342c16);
 if(day_riding)fly_strut(m,(Pos){-5,-275,17+bend},(Pos){2,-283,25+bend},2,0x342c16);
 // Forward small orange beak, dark eye planes on each side.
 tri_raw(FP(-12,-201,32+bend),FP(12,-202,32+bend),FP(0,-194,55+bend),0xf44310);
 }else{
  fly_idle_ribbon(m,(Pos){0,-40,0},(Pos){0,-81,7+bend/2},5,0x8c2c1c,0x4e2118);
  fly_idle_ribbon(m,(Pos){0,-81,7+bend/2},(Pos){0,-137,12+bend},4,0x732f1e,0x4e2118);
  tri_raw(FP(-10,-142,0+bend),FP(10,-141,1+bend),FP(0,-159,-3+bend),0xba2416);
  fly_strut(m,(Pos){0,-157,0+bend},(Pos){-5,-178,0+bend},2,0x2d1c17);
  for(int side=-1;side<=1;side+=2)tri_raw(FP(side*22,-144,43+bend),FP(side*21,-132,42+bend),FP(side*18,-139,54+bend),0x33231b);
 }
 for(int side=-1;side<=1;side+=2){
  if(day_riding)tri_raw(FP(side*24,-215,24+bend),FP(side*27,-199,28+bend),FP(side*24,-202,38+bend),0x241d0e);
  // Distinct short bent lateral appendages, seen independent of long wings.
  fly_strut(m,(Pos){side*24,-25,4},(Pos){side*47,-49,12},5,0xc82b12);
  if(day_riding)fly_strut(m,(Pos){side*47,-49,12},(Pos){side*61,-37,25},4,0xde3611);
  if(day_riding)tri_raw(FP(side*58,-39,23),FP(side*67,-35,31),FP(side*72,-27,22),0xc83310);
 }
 if(day_riding){fly_wing(m,-1,phase);fly_wing(m,1,phase);}else{fly_idle_appendage(m,-1,phase);fly_idle_appendage(m,1,phase);}
 // Lower striped bell-shaped grip; exact native hand contact (the
 // normal Alice mesh uses 5/4 scale in day mode). The left hand holds
 // the grip, right hand holds the Bat separately.
 fly_strut(m,(Pos){0,66,5},(Pos){-22,80,15},5,0xb05313);
 cull_back=1;
 const FlyRing grip[]={{-22,77,15,9,9},{-22,100,15,25,18},{-22,109,15,14,13}};
 fly_shell(m,grip,3,3);
 if(day_riding==1){
  Pos a=FP(-22,100,15),b=flypos((Pos){player.x,player.y,player.z},-18*5/4,-184*5/4,12*5/4,cs,sn);
  day_fly_grip_error=abs_i(a.x-b.x)+abs_i(a.y-b.y)+abs_i(a.z-b.z);
 }
 #undef FP
 tpage=old;texture_shade=olds;texture_tint=oldt;cull_back=oldc;
 day_fly_polys=g_trace.polys-before;
}
static void day_ride_environment(void){
 // The same four caps now share render and collision coordinates.
 for(int i=0;i<DAY_NISLANDS;i++)day_local_island(i);
 if(!(day_gems&8)){
  int x=DAY_ISLAND_X,z=DAY_ISLAND_Z,y=DAY_ISLAND_Y-75;Pos top={x,y-49,z},bt={x,y+30,z};
  for(int i=0;i<6;i++){int a=i*683,b=(i+1)*683;Pos p={x+mul(32,icos(a)),y,z+mul(32,isin(a))},q={x+mul(32,icos(b)),y,z+mul(32,isin(b))};tri(top,p,q,0xffdb29);tri(bt,q,p,0xe8a923);}
 }
 // Upright rotating key: visually documented on the adjacent islet.
 if(!(day_keymask&1)&&coarse_visible(DAY_KEY_X,DAY_KEY_Z,180)){
  int x=DAY_KEY_X,y=DAY_KEY_Y-77,z=DAY_KEY_Z;
  int cs=icos(g_trace.frames*27),sn=isin(g_trace.frames*27);
  #define KP(u,v) ((Pos){x+mul((u),cs),y+(v),z+mul((u),sn)})
  for(int i=0;i<8;i++){int a=i*512,b=(i+1)*512;
   quad(KP(mul(23,icos(a)),mul(23,isin(a))),KP(mul(23,icos(b)),mul(23,isin(b))),KP(mul(12,icos(a)),mul(12,isin(a))),KP(mul(12,icos(b)),mul(12,isin(b))),i&1?0xeac961:0xc49136);
  }
  quad(KP(-5,17),KP(5,17),KP(-5,61),KP(5,61),0xedc650);
  quad(KP(5,44),KP(22,44),KP(5,55),KP(22,55),0xd6ac39);
  #undef KP
 }
}
static void day_keys_hud(void){
 if(!day_keys)return;
 if(next+2*sizeof(POLY_FT4)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_FT4*p=(POLY_FT4*)next;setPolyFT4(p);setRGB0(p,128,128,128);setXY4(p,15,62,47,62,15,94,47,94);setUV4(p,0,0,31,0,0,31,31,31);p->tpage=day_key_page;p->clut=0;addPrim(db[active].ot,p);next+=sizeof(*p);
 int u=day_keys>=8?33:33+13*(clamp(day_keys,1,7)-1);int v=day_keys>=8?37:5;p=(POLY_FT4*)next;setPolyFT4(p);setRGB0(p,128,128,128);setXY4(p,55,67,68,67,55,88,68,88);setUV4(p,u,v,u+12,v,u,v+20,u+12,v+20);p->tpage=day_key_page;p->clut=0;addPrim(db[active].ot,p);next+=sizeof(*p);
}

/* C542--549: three lines progressively appear in a dark translucent band.
 * Approximate native reveal rate, not recovered original script timing. */
static void day_riddle_draw(void){
 if(next+2*sizeof(TILE)+sizeof(DR_TPAGE)+3*sizeof(POLY_FT4)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 unsigned tick=(unsigned)VSync(-1)-day_page_start;
 int remaining=(int)tick*3,page=day_page-6;
 for(int row=0;row<3;row++){
  int width=day_riddle_widths[page][row],w=clamp(remaining,0,width);remaining-=width;
  if(w<=0)continue;
  POLY_FT4*p=(POLY_FT4*)next;setPolyFT4(p);setRGB0(p,128,128,128);
  int y=157+row*16,v=168+row*16;
  setXY4(p,24,y,24+w,y,24,y+16,24+w,y+16);setUV4(p,0,v,w-1,v,0,v+15,w-1,v+15);
  p->tpage=getTPage(2,0,640,0);p->clut=0;addPrim(db[active].ot,p);next+=sizeof(*p);
 }
 // Two native half-background dark quads yield a quarter-light band;
 // earlier non-riddle tutorial pages keep their existing presentation.
 for(int i=0;i<2;i++){
  TILE*b=(TILE*)next;setTile(b);setRGB0(b,0,0,0);setXY0(b,0,152);setWH(b,320,73);setSemiTrans(b,1);addPrim(db[active].ot,b);next+=sizeof(*b);
 }
 DR_TPAGE*m=(DR_TPAGE*)next;setDrawTPage(m,0,1,getTPage(0,0,0,0));addPrim(db[active].ot,m);next+=sizeof(*m);
}
static void day_dialog_draw(void){
 if(!day_page)return;
 if(day_page>=6){day_riddle_draw();return;}
 if(next+sizeof(TILE)+sizeof(POLY_FT4)+2*sizeof(POLY_F4)+((day_page==4||day_page==5)?sizeof(DR_TPAGE):0)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 int w=clamp(((int)((unsigned)VSync(-1)-day_page_start))*5,1,256);
 POLY_FT4*p=(POLY_FT4*)next;setPolyFT4(p);setRGB0(p,128,128,128);int sw=day_page==4?(w*267+255)/256:day_page==5?(w*291+255)/256:w;setXY4(p,25,156,25+sw,156,25,204,25+sw,204);setUV4(p,0,168,w-1,168,0,215,w-1,215);p->tpage=getTPage(2,0,640,0);p->clut=0;addPrim(db[active].ot,p);next+=sizeof(*p);
 if(day_page<5&&(unsigned)VSync(-1)-day_page_start>=60){
 for(int i=0;i<2;i++){POLY_F4*q=(POLY_F4*)next;setPolyF4(q);setRGB0(q,120,143,209);if(!i)setXY4(q,299,211,301,211,306,218,308,218);else setXY4(q,306,211,308,211,299,218,301,218);addPrim(db[active].ot,q);next+=sizeof(*q);}
 }
 TILE*b=(TILE*)next;setTile(b);setRGB0(b,0,0,0);setXY0(b,0,(day_page==4||day_page==5)?152:150);setWH(b,320,(day_page==4||day_page==5)?73:75);if(day_page==4||day_page==5)setSemiTrans(b,1);addPrim(db[active].ot,b);next+=sizeof(*b);
 if(day_page==4||day_page==5){DR_TPAGE*m=(DR_TPAGE*)next;setDrawTPage(m,0,1,getTPage(0,0,0,0));addPrim(db[active].ot,m);next+=sizeof(*m);}
}
/* Distant, visual-only horizon: 512-texel periodic panorama, about
 * 79 degrees visible (112 texels). Native 8-bit pages wrap with the actual
 * visual camera orbit, not the player heading. No inferred map topology. */
static void day_sky(void){
 int angle=day_camera_live?day_camera_angle:yaw;
 int u=((angle>>3)+512-56)&511,done=0;
 day_horizon_offset=u;day_horizon_packets=0;
 while(done<112){
  int page=u>>8,local=u&255,span=256-local;
  if(span>112-done)span=112-done;
  int x0=done*320/112,x1=(done+span)*320/112;
  if(next+sizeof(POLY_FT4)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
  POLY_FT4*p=(POLY_FT4*)next;setPolyFT4(p);setRGB0(p,128,128,128);
  int sy=-mul(96,day_haze),bottom=120+mul(25,day_cap_camera_weight());setXY4(p,x0,sy,x1,sy,x0,bottom+sy,x1,bottom+sy);setUV4(p,local,0,local+span-1,0,local,63,local+span-1,63);
  p->tpage=day_horizon_pages[page];p->clut=day_horizon_palette;addPrim(db[active].ot+OT_LEN-1,p);next+=sizeof(*p);
  day_horizon_packets++;done+=span;u=(u+span)&511;
 }
}
/* Low, broad leaf clumps rather than evenly spaced bare triangular blades.
 * Each frond is folded along a raised midrib; native Gouraud colours preserve
 * dark undersides and green/cyan highlights. No collision or pickup changes. */
static void day_leaf_tri(Pos a,Pos b,Pos c,unsigned ca,unsigned cb,unsigned cc){
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if(next+sizeof(POLY_G3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_G3*p=(POLY_G3*)next;setPolyG3(p);
 setRGB0(p,ca>>16,(ca>>8)&255,ca&255);setRGB1(p,cb>>16,(cb>>8)&255,cb&255);setRGB2(p,cc>>16,(cc>>8)&255,cc&255);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);
 addPrim(db[active].ot+z,p);next+=sizeof(*p);g_trace.polys++;
}
static void day_frond(int x,int z,int ang,int len,int width,int h,int bright){
 int cs=icos(ang),sn=isin(ang),mid=len/2;
 Pos root={x,-4,z},tip={x+mul(len,cs),-9,z+mul(len,sn)};
 Pos ridge={x+mul(mid,cs),-h,z+mul(mid,sn)};
 Pos l={ridge.x-mul(width,sn),-6,ridge.z+mul(width,cs)},r={ridge.x+mul(width,sn),-6,ridge.z-mul(width,cs)};
 unsigned croot=0x082b19,cedge=0x0b3824,ctip=0x1d6541,cmid=bright?0x419a54:0x2d7647;
 day_leaf_tri(root,l,ridge,croot,cedge,cmid);
 day_leaf_tri(l,tip,ridge,cedge,ctip,cmid);
 day_leaf_tri(root,r,ridge,croot,0x092b22,0x164c31);
 day_leaf_tri(r,tip,ridge,0x092b22,ctip,0x164c31);
}
static void day_leaf_clump(int x,int z,int scale,int seed){
 if(!day_on_land(x,z)||!coarse_visible(x,z,135))return;
 int n=scale<70?6:abs_i(player.x-x)+abs_i(player.z-z)>1050?5:10;
 for(int j=0;j<n;j++){
  int ang=(seed*173+j*4096/n+(j%3)*87)&4095;
  int len=scale*(66+((seed*19+j*31)%57))/100;
  day_frond(x,z,ang,len,scale*((scale<70?14:9)+(j%3)*3)/100,scale*(12+(j%3)*4)/100,(seed+j)%3!=0);
 }
}
/* C715/C728: broad folded leaves on the later grassy bank. Centers
 * and dimensions are visual estimates; existing land/foe rules unchanged. */
/* Low serrated rim around the observed pale patches. Fixed native
 * folded leaves, independent approximate locations, no collision. */
#include "day_later_meadow_fringe.h"
static __attribute__((noinline)) void day_meadow_fringe_draw(void){
 if(player.z<3500)return;
 int vis[2]={coarse_visible(980,4110,240),coarse_visible(1295,4306,200)};
 for(unsigned i=0;i<sizeof meadow_fringe/sizeof meadow_fringe[0];i++){
  const short*p=meadow_fringe[i];if(!vis[p[0]])continue;
  Pos a={p[1],p[2],p[3]},b={p[4],p[5],p[6]},m={p[7],p[8],p[9]},tip={p[10],p[11],p[12]};
  unsigned hi=i&1?0x0d9445:0x0f7838;
  day_leaf_tri(a,m,tip,0x031a0b,0x075c25,hi);
  day_leaf_tri(b,tip,m,0x04180d,0x09552b,0x0b3820);
 }
}
static void day_late_leaf_clump(int x,int z,int scale,int seed){
 if(!day_skull_bank(x,z)||!coarse_visible(x,z,135))return;
 for(int j=0;j<6;j++){
  int ang=(seed*173+j*4096/6+(j%3)*87)&4095;
  int len=scale*(66+((seed*19+j*31)%57))/100;
  day_frond(x,z,ang,len,scale*(18+(j%3)*3)/100,scale*(12+(j%3)*4)/100,(seed+j)%3!=0);
 }
}
/* C590--595: broad low green radial plants beside the large
 * tree. Preserve the earlier anchor estimates. The mesh follows the
 * established reconstructed root/ground surface; visual decoration only. */
#include "day_rosette_mesh.h"
static __attribute__((noinline)) void day_rosette(int id){
 int x=id?DAY_TREE_X+420:DAY_TREE_X+330,z=id?DAY_TREE_Z-94:DAY_TREE_Z-240;
 if(!day_on_land(x,z)||!coarse_visible(x,z,135))return;
 for(int j=0;j<6;j++){
  const Pos*v=day_rosette_leaves[id][j];
  unsigned root=0x123315,edge=0x15491c,mid=(j%3)?0x317f32:0x479f42,tip=(j%2)?0x276d29:0x368a32;
  day_leaf_tri(v[0],v[1],v[6],root,edge,mid);
  day_leaf_tri(v[1],v[2],v[6],edge,tip,mid);
  day_leaf_tri(v[2],v[3],v[6],tip,tip,mid);
  day_leaf_tri(v[3],v[4],v[6],tip,0x236925,mid);
  day_leaf_tri(v[4],v[5],v[6],0x236925,0x103b17,mid);
  day_leaf_tri(v[5],v[0],v[6],0x103b17,root,mid);
 }
}
static void day_leaf_border(void){
 static const short clusters[][3]={{-630,175,84},{-410,245,106},{-210,160,91},{40,250,120},{265,156,98},{430,215,111},{653,165,83},{905,230,110},{1120,165,89},{1390,225,98}};
 for(int i=0;i<(int)(sizeof clusters/sizeof *clusters);i++){
  int z=clusters[i][0],x=day_edge(z,2)-clusters[i][1];
  day_leaf_clump(x,z,clusters[i][2],i+4);
 }
 // Small broad plants visible close to the rooted trunk in C 590–595.
 if(player.z<=1600){day_rosette(0);day_rosette(1);}
 else{
 day_leaf_clump(DAY_TREE_X+330,DAY_TREE_Z-240,48,17);
 day_leaf_clump(DAY_TREE_X+420,DAY_TREE_Z-94,42,19);
 }
 day_leaf_clump(DAY_TREE_X-325,DAY_TREE_Z-166,68,23);
 if(player.z>3500){
  day_meadow_fringe_draw();
  day_late_leaf_clump(815,4150,80,31);
  day_late_leaf_clump(1365,4080,75,35);
  day_late_leaf_clump(1350,4350,88,39);
 }

}
/* Small low folded rosettes from the dark leaf clusters visible in
 * C624–626. The five patch centers/radii are independent estimates and
 * stay well inside the established four cap footprints. Decoration only. */
typedef struct {short id,dx,dz,scale,seed;} DayFernPatch;
static const DayFernPatch day_fern_patches[]={
 {0,-96,54,36,3},{0,60,-53,18,11},
 {1,-52,-28,20,5},{2,31,-38,27,7},{3,-33,55,34,13}
};
enum {DAY_FERN_COUNT=sizeof day_fern_patches/sizeof day_fern_patches[0]};
static unsigned day_fern_mask,day_fern_polys;
// A small local ordering bias keeps the folded leaves on the cap.
 // An island's large top fan triangles otherwise hide nearly coplanar
 // fronds through average-depth sorting. Ground plants elsewhere use
 // the old packet path unchanged.
static void day_fern_tri(Pos a,Pos b,Pos c,unsigned ca,unsigned cb,unsigned cc,int bias){
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if(next+sizeof(POLY_G3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_G3*p=(POLY_G3*)next;setPolyG3(p);
 setRGB0(p,ca>>16,(ca>>8)&255,ca&255);setRGB1(p,cb>>16,(cb>>8)&255,cb&255);setRGB2(p,cc>>16,(cc>>8)&255,cc&255);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);
 addPrim(db[active].ot+clamp(z-bias,1,OT_LEN-1),p);next+=sizeof(*p);g_trace.polys++;
}
static void day_island_fern(int x,int y,int z,int scale,int seed,int n){
 // Low, dark radial base under the main rosette; keeps the root
 // readable against the green texture without a new collision object.
 if(scale>30&&n>=6){
  Pos mid={x,y-6,z};
  for(int j=0;j<6;j++){
   int a=j*4096/6,b=(j+1)*4096/6,r=scale*3/8;
   day_fern_tri(mid,(Pos){x+mul(r,icos(a)),y-6,z+mul(r,isin(a))},
    (Pos){x+mul(r,icos(b)),y-6,z+mul(r,isin(b))},0x03170a,0x0b3018,0x0b3018,9);
  }
 }
 for(int j=0;j<n;j++){
  int ang=(seed*173+j*4096/n+(j%3)*87)&4095,cs=icos(ang),sn=isin(ang);
  int len=scale*(74+((seed*19+j*31)%35))/100,width=scale*(12+(j%3)*2)/100;
  int mid=len*2/5,hh=5+scale*(15+(j%3)*3)/100;
  Pos root={x,y-7,z},tip={x+mul(len,cs),y-9,z+mul(len,sn)};
  Pos ridge={x+mul(mid,cs),y-hh,z+mul(mid,sn)};
  Pos l={ridge.x-mul(width,sn),y-7,ridge.z+mul(width,cs)},r={ridge.x+mul(width,sn),y-7,ridge.z-mul(width,cs)};
  // Dark underside plus pale green folded midrib, not tall meadow grass.
  unsigned base=0x020f07,edge=0x062b14,tipc=0x196436,hi=(j+seed)%3?0x4aa757:0x347e42;
  day_fern_tri(root,l,ridge,base,edge,hi,13);
  day_fern_tri(l,tip,ridge,edge,tipc,hi,13);
  day_fern_tri(root,r,ridge,base,0x052a16,0x1d6030,13);
  day_fern_tri(r,tip,ridge,0x052a16,tipc,0x1d6030,13);
  // The close C625 tuft has small side leaflets rather than an even
  // star of bare blades. Two paired tapered pinnae along each longer
  // frond; omit this subpixel detail for the distant LOD.
  if(scale>=32&&n>=6){
   for(int k=0;k<2;k++){
    int along=len*(k?59:27)/100,reach=len*(k?80:54)/100;
    int sidew=width*(k?2:3)/2+2;
    Pos a={x+mul(along,cs),y-hh/2-5,z+mul(along,sn)};
    Pos b={x+mul(reach,cs),y-8,z+mul(reach,sn)};
    for(int side=-1;side<=1;side+=2){
     Pos c={b.x-side*mul(sidew,sn),y-8,b.z+side*mul(sidew,cs)};
     day_fern_tri(a,b,c,0x337c3d,0x082b16,0x3b9148,12);
    }
   }
  }
 }
}
static void day_island_ferns(void){
 day_fern_mask=day_fern_polys=0;
 // Detailed small tufts become legible near the descent/landed
 // camera; never add expense to the stationary cap or mid-flight.
 if(day_haze<2048||day_riding==1||(!day_rides&&day_riding!=2))return;
 for(int i=0;i<DAY_FERN_COUNT;i++){
  const DayFernPatch*p=&day_fern_patches[i];const DayIsland*a=&day_islands[p->id];
  int x=a->x+p->dx,z=a->z+p->dz,dist=abs_i(player.x-x)+abs_i(player.z-z);
  if(dist>1000||!coarse_visible(x,z,p->scale+24))continue;
  unsigned before=g_trace.polys;
  int n=dist>520?4:(p->scale>32?8:5);
  day_island_fern(x,a->y,z,p->scale,p->seed,n);
  if(g_trace.polys>before){day_fern_mask|=1u<<i;day_fern_polys+=g_trace.polys-before;}
 }
}
static void day_back_gem(int x,int z,int index){
 int y=day_ground_height(x,z)-75+mul(10,isin(g_trace.frames*90+index*400)),phase=g_trace.frames*36+index*381;
 Pos top={x,y-50,z},bot={x,y+40,z};
 for(int i=0;i<6;i++){int a=i*683+phase,b=(i+1)*683+phase;Pos p={x+mul(33,icos(a)),y,z+mul(33,isin(a))},q={x+mul(33,icos(b)),y,z+mul(33,isin(b))};tri(top,p,q,(i&1)?0xf1bd04:0xffe144);tri(bot,q,p,0xeac029);}
}
static void day_mound(void){
 if(player.z<1400||!coarse_visible(DAY_HILL_X,DAY_HILL_Z,DAY_HILL_R+150))return;
 Pos r[3][10];uint16_t old=tpage;tpage=groundpage;texture_tint=0xb9a84a;
 for(int j=0;j<3;j++)for(int i=0;i<10;i++){int rr=DAY_HILL_R*(3-j)/3,a=i*4096/10,x=DAY_HILL_X+mul(rr,icos(a)),z=DAY_HILL_Z+mul(rr,isin(a));r[j][i]=(Pos){x,day_ground_height(x,z)-2,z};}
 for(int j=0;j<2;j++)for(int i=0;i<10;i++){int k=(i+1)%10;f_texquad(r[j][i],r[j][k],r[j+1][i],r[j+1][k],64,0,127,63);}
 for(int i=0;i<10;i++)ttri((Pos){DAY_HILL_X,-132,DAY_HILL_Z},r[2][i],r[2][(i+1)%10],96,31,64,0,127,63);
 texture_tint=0;tpage=old;
 // Tall warm ochre rock at the far bank, visual silhouette only.
 if(player.z<2850)witch_round(600,-180,2680,230,260,175,0xd29719);
}
static void day_nest_render(void){
 if(player.x>490||abs_i(player.z-DAY_NEST_Z)>1100||!coarse_visible(DAY_NEST_X,DAY_NEST_Z,320))return;
 // Low brown branch-side ledge beneath the red lobes.
 uint16_t old=tpage;tpage=groundpage;
 f_texquad((Pos){DAY_LEDGE_X-185,DAY_LEDGE_Y,DAY_LEDGE_Z-125},(Pos){DAY_LEDGE_X+185,DAY_LEDGE_Y,DAY_LEDGE_Z-125},(Pos){DAY_LEDGE_X-185,DAY_LEDGE_Y,DAY_LEDGE_Z+125},(Pos){DAY_LEDGE_X+185,DAY_LEDGE_Y,DAY_LEDGE_Z+125},64,64,127,127);
 // The branch reaches from the large trunk to the local ledge. Its
 // exact hidden geometry is uncertain, but it is a connected 3D form.
 Pos a={DAY_TREE_X+60,-80,DAY_TREE_Z+100},b={DAY_NEST_X,-75,DAY_NEST_Z};
 Pos aa={a.x-85,a.y,a.z+50},ab={a.x+85,a.y,a.z-50},ba={b.x-110,b.y,b.z+70},bb={b.x+110,b.y,b.z-70};
 f_texquad(aa,ab,ba,bb,64,64,127,127);
 f_texquad(aa,ba,(Pos){aa.x,aa.y+100,aa.z},(Pos){ba.x,ba.y+52,ba.z},64,64,127,127);
 f_texquad(ab,bb,(Pos){ab.x,ab.y+100,ab.z},(Pos){bb.x,bb.y+52,bb.z},64,64,127,127);
 tpage=old;
 // Wicker bowl attached to trunk, dark opening and gold-brown rim.
 Pos r[2][10];for(int i=0;i<10;i++){int a=i*4096/10;r[0][i]=(Pos){DAY_NEST_X+mul(120,icos(a)),DAY_NEST_RIM,DAY_NEST_Z+mul(112,isin(a))};r[1][i]=(Pos){DAY_NEST_X+mul(88,icos(a)),DAY_LEDGE_Y+14,DAY_NEST_Z+mul(78,isin(a))};}
 tpage=getTPage(2,0,896,0);texture_tint=0xe0b060;
 for(int i=0;i<10;i++){int k=(i+1)%10;f_texquad(r[0][i],r[0][k],r[1][i],r[1][k],0,192,63,255);}
 texture_tint=0;tpage=old;
 for(int i=0;i<10;i++){int k=(i+1)%10;tri((Pos){DAY_NEST_X,DAY_NEST_RIM+9,DAY_NEST_Z},r[0][i],r[0][k],0x100a06);
  Pos a=r[0][i],b=r[0][k];quad(a,b,(Pos){a.x,a.y+10,a.z},(Pos){b.x,b.y+10,b.z},(i&1)?0xeeb33e:0x96702a);}
 if(day_nest_state!=2){
  int sc=day_nest_state==1?clamp(4096-((int)day_nest_tick*3000/DAY_NEST_LENGTH),900,4096):4096;
  for(int j=0;j<3;j++){int a=j*1365,xx=DAY_NEST_X+mul(60,icos(a)),zz=DAY_NEST_Z+mul(48,isin(a));
   witch_round(xx,DAY_NEST_RIM-mul(38,sc),zz,mul(73,sc),mul(47,sc),mul(63,sc),j==0?0xf12643:0xd71b59);
  }
  witch_round(DAY_NEST_X,DAY_NEST_RIM-mul(65,sc),DAY_NEST_Z,mul(72,sc),mul(40,sc),mul(66,sc),0xf82b4a);
 }
 if(day_nest_state==1){
  int t=day_nest_tick,y=-245-t*2;Pos c={DAY_NEST_X,y,DAY_NEST_Z};
  int rx=view.m[0][0],rz=view.m[0][2],f=mul(15,isin(t*83));
  #define CW(xx,yy) ((Pos){c.x+mul((xx)+f,rx),c.y+(yy),c.z+mul((xx)+f,rz)})
  Pos a=CW(42,-67),b=CW(-12,-79),c0=CW(-65,-42),d=CW(-72,6),e=CW(-50,58),h=CW(0,79),i=CW(44,55);
  Pos m=CW(9,-34),n=CW(-19,-8),o=CW(-12,33);
  tri(a,b,m,0xe5ffff);tri(b,c0,m,0xf5ffff);quad(c0,m,d,n,0xf2ffff);quad(d,n,e,o,0xcdf9fc);quad(e,o,h,i,0xf3ffff);tri(o,h,i,0xe4ffff);
  #undef CW
  for(int j=0;j<9;j++){int a=j*455+t*41;cat_star((Pos){DAY_NEST_X+mul(70,icos(a)),y+80+j*9,DAY_NEST_Z+mul(55,isin(a))},5+(j&3),0xbbfaff);}
 }
}
static void day_key_model(int x,int y,int z){
 if(!coarse_visible(x,z,180))return;
 int cs=icos(g_trace.frames*27),sn=isin(g_trace.frames*27);
 #define KPP(u,v) ((Pos){x+mul((u),cs),y+(v),z+mul((u),sn)})
 for(int i=0;i<8;i++){int a=i*512,b=(i+1)*512;quad(KPP(mul(23,icos(a)),mul(23,isin(a))),KPP(mul(23,icos(b)),mul(23,isin(b))),KPP(mul(11,icos(a)),mul(11,isin(a))),KPP(mul(11,icos(b)),mul(11,isin(b))),i&1?0xeac961:0xc49136);}
 quad(KPP(-5,17),KPP(5,17),KPP(-5,61),KPP(5,61),0xedc650);
 quad(KPP(5,44),KPP(22,44),KPP(5,55),KPP(22,55),0xd6ac39);
 #undef KPP
}
static void day_bone_render(void){
 if(player.z<2340||!coarse_visible(DAY_BONE_X,DAY_BONE_Z,200))return;
 static const short zz[]={-145,-120,-82,-48,48,82,120,145},ww[]={45,87,72,49,49,72,87,45};
 Pos r[8][8];for(int j=0;j<8;j++)for(int i=0;i<8;i++){int a=i*512;r[j][i]=(Pos){DAY_BONE_X+mul(ww[j],icos(a)),DAY_BONE_Y+28+mul(28,isin(a)),DAY_BONE_Z+zz[j]};}
 static const unsigned bone_light[8][8]={{0x856125,0x4f4825,0x423518,0x5d3f15,0xac6410,0xd87f18,0xeb8f23,0xc8872c},
{0x756729,0x444d28,0x39381a,0x524317,0x9b6b15,0xc2881d,0xd29929,0xb19031},
{0x507145,0x2a543b,0x263e28,0x394a2a,0x717634,0x8c9646,0x96a956,0x7b9e59},
{0x3e7156,0x1e5347,0x1c3d31,0x2d4a35,0x5d7647,0x74965e,0x7aa871,0x629d72},
{0x3e7156,0x1e5347,0x1c3d31,0x2d4a35,0x5d7647,0x74965e,0x7aa871,0x629d72},
{0x507145,0x2a543b,0x263e28,0x394a2a,0x717634,0x8c9646,0x96a956,0x7b9e59},
{0x756729,0x444d28,0x39381a,0x524317,0x9b6b15,0xc2881d,0xd29929,0xb19031},
{0x856125,0x4f4825,0x423518,0x5d3f15,0xac6410,0xd87f18,0xeb8f23,0xc8872c}};
 for(int j=0;j<7;j++)for(int i=0;i<8;i++){int k=(i+1)&7;
  day_leaf_tri(r[j][i],r[j][k],r[j+1][i],bone_light[j][i],bone_light[j][k],bone_light[j+1][i]);
  day_leaf_tri(r[j][k],r[j+1][k],r[j+1][i],bone_light[j][k],bone_light[j+1][k],bone_light[j+1][i]);}
 for(int i=0;i<8;i++){int k=(i+1)&7;
  day_leaf_tri((Pos){DAY_BONE_X,DAY_BONE_Y+28,DAY_BONE_Z-145},r[0][i],r[0][k],0x98621e,bone_light[0][i],bone_light[0][k]);
  day_leaf_tri((Pos){DAY_BONE_X,DAY_BONE_Y+28,DAY_BONE_Z+145},r[7][i],r[7][k],0x98621e,bone_light[7][i],bone_light[7][k]);}
 if(!(day_keymask&2))day_key_model(DAY_BONE_X,DAY_BONE_Y-84,DAY_BONE_KEY_Z);
}
/* C696–708: the visible skull bank has a rounded sloping edge
 * meeting the water. Keep the existing playable top footprint and y=0
 * exactly; all decorative bottom vertices are strictly inside the bank.
 * A two-ring, blue-green slope prevents a thin floating rectangular edge. */
static void day_skull_bank_slope_edge(int x,int z,int xe,int ze,int dx,int dz){
 if(!coarse_visible((x+xe)/2,(z+ze)/2,260))return;
 int u=32+(x+235)*63/1435,ue=32+(xe+235)*63/1435,v=136+(z-3460)*31/520,ve=136+(ze-3460)*31/520;
 int us=clamp(32+(x+dx+235)*63/1435,32,95),ues=clamp(32+(xe+dx+235)*63/1435,32,95);
 int vs=clamp(136+(z+dz-3460)*31/520,136,167),ves=clamp(136+(ze+dz-3460)*31/520,136,167);
 Pos a={x,0,z},b={xe,0,ze},c={x+dx/3,58,z+dz/3},d={xe+dx/3,58,ze+dz/3};
 Pos e={x+dx,147,z+dz},f={xe+dx,147,ze+dz};
 unsigned top=0x808080,mid=0x527f89,bot=0x234d69;
 day_lit_tri(a,b,c,u,v,ue,ve,u,v,top,top,mid);
 day_lit_tri(b,d,c,ue,ve,ue,ve,u,v,top,mid,mid);
 day_lit_tri(c,d,e,u,v,ue,ve,us,vs,mid,mid,bot);
 day_lit_tri(d,f,e,ue,ve,ues,ves,us,vs,mid,bot,bot);
}
/* Close the triangular joins where two inset faces meet. The top
 * corner is retained exactly; the bevel joins the same lower edge points. */
static void day_skull_bank_corner(int x,int z,int dx,int dz,int ex,int ez){
 if(!coarse_visible(x,z,100))return;
 int u=32+(x+235)*63/1435,v=136+(z-3460)*31/520;
 int u1=clamp(32+(x+dx+235)*63/1435,32,95),v1=clamp(136+(z+dz-3460)*31/520,136,167);
 int u2=clamp(32+(x+ex+235)*63/1435,32,95),v2=clamp(136+(z+ez-3460)*31/520,136,167);
 Pos a={x,0,z},b={x+dx/3,58,z+dz/3},c={x+ex/3,58,z+ez/3};
 Pos d={x+dx,147,z+dz},e={x+ex,147,z+ez};
 day_lit_tri(a,b,c,u,v,u,v,u,v,0x808080,0x527f89,0x527f89);
 day_lit_tri(b,d,c,u,v,u1,v1,u,v,0x527f89,0x234d69,0x527f89);
 day_lit_tri(c,d,e,u,v,u1,v1,u2,v2,0x527f89,0x234d69,0x234d69);
}
static __attribute__((noinline)) void day_skull_bank_slopes(void){
 uint16_t old=tpage;int oc=cull_back,og=ground_pass;
 tpage=getTPage(2,0,768,0);cull_back=0;ground_pass=0;
 // Front edge, left/right, and only the exposed part of the rear edge.
 static const short front[]={-235,25,285,545,805,1065,1200};
 for(int i=0;i<6;i++)day_skull_bank_slope_edge(front[i],3460,front[i+1],3460,0,38);
 for(int z=3460;z<3980;z+=260){
  day_skull_bank_slope_edge(-235,z,-235,z+260,35,0);
  day_skull_bank_slope_edge(1200,z,1200,z+260,-35,0);
 }
 static const short back[]={-235,25,285,545,710};
 for(int i=0;i<4;i++)day_skull_bank_slope_edge(back[i],3980,back[i+1],3980,0,-38);
 day_skull_bank_corner(-235,3460,0,38,35,0);day_skull_bank_corner(1200,3460,0,38,-35,0);day_skull_bank_corner(-235,3980,0,-38,35,0);
 tpage=old;cull_back=oc;ground_pass=og;
}
/* 64-pixel 8-bit meadow in the same 32-word VRAM allocation. The
 * separate palette at y130 avoids overlap with the horizon CLUT at y128. */
static void day_later_meadow_tri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2){
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if(cull_back&&((xy[2]-xy[0])*(xy[5]-xy[1])-(xy[3]-xy[1])*(xy[4]-xy[0]))<=0)return;
 if(next+sizeof(POLY_FT3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_FT3*p=(POLY_FT3*)next;setPolyFT3(p);
 if(texture_tint)setRGB0(p,texture_tint>>16,(texture_tint>>8)&255,texture_tint&255);else setRGB0(p,texture_shade,texture_shade,texture_shade);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);setUV3(p,u0,v0,u1,v1,u2,v2);
 p->tpage=getTPage(1,0,832,0);p->clut=getClut(640,130);addPrim(db[active].ot+clamp(z+450,1,OT_LEN-1),p);next+=sizeof(*p);g_trace.polys++;
}
static void day_skull_ground(void){
 if(player.z<2500)return;
 uint16_t old=tpage;tpage=groundpage;ground_pass=2;
 for(int z=3460;z<4460;z+=260){
  int ze=z+260;if(ze>4460)ze=4460;
  int l=z<3980?-235:710,r=z<3980?1200:1460;
  for(int x=l;x<r;x+=260){int xe=x+260;if(xe>r)xe=r;
   if(z<3980){tpage=getTPage(2,0,768,0);int u=32+(x+235)*63/1435,ue=32+(xe+235)*63/1435,v=136+(z-3460)*31/520,ve=136+(ze-3460)*31/520;
    f_texquad((Pos){x,0,z},(Pos){xe,0,z},(Pos){x,0,ze},(Pos){xe,0,ze},u,v,ue,ve);tpage=groundpage;
   }else{int u=64+(x-710)*63/750,ue=64+(xe-710)*63/750,v=136+(z-3980)*31/480,ve=136+(ze-3980)*31/480;
    Pos a={x,0,z},b={xe,0,z},c={x,0,ze},d={xe,0,ze};
    day_later_meadow_tri(a,b,c,u,v,ue,v,u,ve);day_later_meadow_tri(b,d,c,ue,v,ue,ve,u,ve);}
  }
 }
 ground_pass=0;tpage=old;day_skull_bank_slopes();
}
static Pos skull_pos(int i){
 int x=skull_xy[i][0],y=skull_xy[i][1];
 int z=DAY_SKULL_Z+x*x*65/(450*450)+(y+400)*(y+400)*48/(425*425);
 return (Pos){DAY_SKULL_X+x,y,z};
}
static void skull_face_tex(Pos a,Pos b,Pos c){
 int ax=clamp((a.x-DAY_SKULL_X+450)*63/900,0,63),ay=clamp((a.y+825)*63/825,0,63);
 int bx=clamp((b.x-DAY_SKULL_X+450)*63/900,0,63),by=clamp((b.y+825)*63/825,0,63);
 int cx=clamp((c.x-DAY_SKULL_X+450)*63/900,0,63),cy=clamp((c.y+825)*63/825,0,63);
 ttri(a,b,c,ax,ay,bx,by,cx,cy);
}
static void skull_cavity(const unsigned char *loop,int n,int cx,int cy,int nz){
 Pos mid={DAY_SKULL_X+cx,cy,nz+115};
 for(int i=0;i<n;i++){Pos a=skull_pos(loop[i]),b=skull_pos(loop[(i+1)%n]),aa={a.x,a.y,a.z+92},bb={b.x,b.y,b.z+92};
  int shade=clamp((a.y+b.y-2*cy+190)*88/380,12,88);unsigned rim=((unsigned)(shade*44/88)<<16)|((unsigned)(shade*95/88)<<8)|(unsigned)(shade*115/88);quad(a,b,aa,bb,rim);tri(mid,aa,bb,0x020609);
 }
}
static void day_skull_render(void){
 if(player.z<2480||!coarse_visible(DAY_SKULL_X,DAY_SKULL_Z,570))return;
 uint16_t old=tpage;tpage=day_skull_page;
 // 156 triangles on faceted front, excluding both eye holes and nose.
 for(int i=0;i<sizeof skull_faces/sizeof skull_faces[0];i++){
  Pos a=skull_pos(skull_faces[i][0]),b=skull_pos(skull_faces[i][1]),c=skull_pos(skull_faces[i][2]);
  skull_face_tex(a,b,c);
 }
 for(int i=0;i<sizeof skull_outer;i++){Pos a=skull_pos(skull_outer[i]),b=skull_pos(skull_outer[(i+1)%sizeof skull_outer]),aa={DAY_SKULL_X+(a.x-DAY_SKULL_X)*3/4,a.y+20,DAY_SKULL_Z+395},bb={DAY_SKULL_X+(b.x-DAY_SKULL_X)*3/4,b.y+20,DAY_SKULL_Z+395};skull_face_tex(a,b,aa);skull_face_tex(b,bb,aa);tri((Pos){DAY_SKULL_X,-390,DAY_SKULL_Z+430},aa,bb,0x4d7883);}
 tpage=old;
 skull_cavity(skull_left,sizeof skull_left,-210,-400,DAY_SKULL_Z);
 skull_cavity(skull_right,sizeof skull_right,210,-400,DAY_SKULL_Z);
 skull_cavity(skull_nose,sizeof skull_nose,0,-155,DAY_SKULL_Z);
 // Key remains visibly in right socket; no successful pickup shown in C.
 day_key_model(DAY_SKULL_X+210,-415,DAY_SKULL_Z+25);
 // Pale crescent in left socket is a visible animated effect, not a new mechanic.
 int x=DAY_SKULL_X-205,y=-410+mul(10,isin(g_trace.frames*110)),z=DAY_SKULL_Z+22;
 Pos a={x+16,y-35,z},b={x-16,y-32,z},c={x-28,y,z},d={x-12,y+32,z},e={x+20,y+28,z},f={x-1,y-18,z},g={x-8,y+12,z};
 tri(a,b,f,0xb7eaff);quad(b,f,c,g,0xeaffff);quad(c,g,d,e,0xc3f5ff);
 if(!(day_keymask&4))day_key_model(DAY_GRASS_KEY_X,-90,DAY_GRASS_KEY_Z);
}
#include "day_intro.h"
#include "day_cliff.h"
#include "day_birds.h"
#include "day_exit.h"
/* C625 shows a dark contact shadow on the floating cap. A visual
 *-only subtractive Gouraud ellipse leaves the grass texels visible.
 * Limit every vertex to the conservative existing landing support. */
static void day_island_shadow_tri(Pos a,Pos b,Pos c,int intensity){
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if(next+sizeof(POLY_G3)+sizeof(DR_TPAGE)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_G3*p=(POLY_G3*)next;setPolyG3(p);setSemiTrans(p,1);
 setRGB0(p,intensity,intensity,intensity);setRGB1(p,0,0,0);setRGB2(p,0,0,0);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);
 unsigned bucket=clamp(z+2,1,OT_LEN-1);addPrim(db[active].ot+bucket,p);next+=sizeof(*p);
 DR_TPAGE*m=(DR_TPAGE*)next;setDrawTPage(m,0,1,getTPage(0,2,0,0));addPrim(db[active].ot+bucket,m);next+=sizeof(*m);g_trace.polys++;
}
static __attribute__((noinline)) void day_island_shadow(void){
 if(day_riding||!day_rides)return;
 int i=day_island_at(player.x,player.z);if(i<0)return;
 const DayIsland*a=&day_islands[i];int h=a->y-player.y;
 if(h<0||h>160)return;
 int dx=player.x-a->x,dz=player.z-a->z;
 int margin=(a->r-18)-moon_cam_sqrt(dx*dx+dz*dz)-2;
 int rx=clamp(margin,0,42),rz=rx*3/4;
 if(rx<4)return;
 Pos center={player.x,a->y-3,player.z};
 int intensity=72-h*38/160;
 for(int k=0;k<8;k++){int u=k*512,v=(k+1)*512;
  day_island_shadow_tri(center,(Pos){center.x+mul(rx,icos(u)),center.y,center.z+mul(rz,isin(u))},(Pos){center.x+mul(rx,icos(v)),center.y,center.z+mul(rz,isin(v))},intensity);
 }
}
/* C625 shows a dark contact ellipse beneath the adjacent island key.
 * Fixed on the previously supported cap, not a new collision primitive. */
static __attribute__((noinline)) void day_key_contact_shadow(void){
 if((day_keymask&1)||!coarse_visible(DAY_KEY_X,DAY_KEY_Z,70))return;
 Pos center={DAY_KEY_X,DAY_KEY_Y-3,DAY_KEY_Z};
 for(int k=0;k<8;k++){int u=k*512,v=(k+1)*512;
  day_island_shadow_tri(center,(Pos){center.x+mul(42,icos(u)),center.y,center.z+mul(31,isin(u))},(Pos){center.x+mul(42,icos(v)),center.y,center.z+mul(31,isin(v))},120);
 }
}
static void day_render(void){
 day_clip_count=day_clip_ground=day_clip_emit=day_screen_clip=day_horizon_packets=0;day_haze_columns=day_haze_tiles=day_haze_cutoff=0;day_far_islets=day_fern_mask=day_fern_polys=0;day_haze=day_haze_level();
 if(day_intro_tick&&day_intro_tick<840){day_intro_render();return;}
 day_early_hair_update(!day_invited);
 if(!day_bark_ready)day_tree_material_load();
 day_sky();day_terrain();day_waterfall();day_haze_backdrop();day_haze_forms();day_leaf_border();day_tree();day_mush();day_nest_render();day_mound();day_skull_ground();day_bone_render();day_skull_render();day_cliff_decor();for(int i=0;i<3;i++)day_cliff_cap(i);day_cliff_marker();day_bird_draw();day_exit_draw();
 // Distant visual elements only, no traversable floating island topology yet.
 day_islet(-1950,2700,370,220);day_islet(-1800,3900,220,200);day_islet(2950,2900,340,350);day_ride_environment();day_island_ferns();day_flying();
 for(int i=0;i<3;i++)if(!(day_gems&(1u<<i)))cat_crystal_draw(day_gemsites[i][0],day_gemsites[i][1],i);
 for(int i=0;i<3;i++)if(!(day_gems&(16u<<i))&&coarse_visible(day_back_gems[i][0],day_back_gems[i][1],90))day_back_gem(day_back_gems[i][0],day_back_gems[i][1],i);
 day_creature();day_foe_draw();
 if(day_on_land(player.x,player.z)&&!day_riding)forest_shadow();else if(player.z>4460)day_cliff_shadow();
 alice_draw();
 if(day_rides&&!day_riding&&!day_on_land(player.x,player.z)&&player.z<=4460){day_island_shadow();day_key_contact_shadow();}
 if((day_burst&&day_island_here(player.x,player.z))||day_keyflash){for(int i=0;i<7;i++){int a=i*585+(day_burst+day_keyflash)*100;cat_star((Pos){player.x+mul(50,icos(a)),player.y-110+mul(75,isin(a)),player.z+mul(50,isin(a))},14,0xffdc21);}}
 if(day_quake_timer){
  int r=45+(22-day_quake_timer)*11;
  for(int i=0;i<10;i++){int a=i*4096/10,b=(i+1)*4096/10;quad((Pos){player.x+mul(r,icos(a)),player.y-3,player.z+mul(r,isin(a))},(Pos){player.x+mul(r,icos(b)),player.y-3,player.z+mul(r,isin(b))},(Pos){player.x+mul(r-12,icos(a)),player.y-3,player.z+mul(r-12,isin(a))},(Pos){player.x+mul(r-12,icos(b)),player.y-3,player.z+mul(r-12,isin(b))},0xffd654);}
 }
 day_health_hud();day_keys_hud();day_dialog_draw();
}
