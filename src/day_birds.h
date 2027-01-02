/* C 743–770: long-legged red creatures above woven green nests.
 * Source shows key pickups followed by low head platforms, but trigger
 * details are uncertain. This is a conservative local implementation. */
static void day_bird_ground_draw(void){
 if(player.z<4710)return;
 uint16_t old=tpage;tpage=groundpage;ground_pass=2;texture_tint=0x456d56;
 for(int x=1470;x<2610;x+=190){
  int xe=clamp(x+190,1470,2610);
  f_texquad((Pos){x,DAY_CLIFF_Y,5430},(Pos){xe,DAY_CLIFF_Y,5430},(Pos){x,DAY_CLIFF_Y,5580},(Pos){xe,DAY_CLIFF_Y,5580},0,0,63,63);
  f_texquad((Pos){x,DAY_CLIFF_Y,5580},(Pos){xe,DAY_CLIFF_Y,5580},(Pos){x,DAY_CLIFF_Y,5750},(Pos){xe,DAY_CLIFF_Y,5750},0,0,63,63);
 }
 texture_tint=0;ground_pass=0;tpage=day_cliff_page;
 for(int x=1470;x<2610;x+=190){
  int xe=clamp(x+190,1470,2610);
  if(camera_eye.z<5430)f_texquad((Pos){x,DAY_CLIFF_Y,5430},(Pos){xe,DAY_CLIFF_Y,5430},(Pos){x,90,5430},(Pos){xe,90,5430},0,64,63,127);
  if(camera_eye.z>5750)f_texquad((Pos){x,DAY_CLIFF_Y,5750},(Pos){xe,DAY_CLIFF_Y,5750},(Pos){x,90,5750},(Pos){xe,90,5750},0,64,63,127);
 }
 // Only exterior-facing sides of this closed ledge: the rear side
 // must not paint over the walkable upper face in the PS1 ordering table.
 if(camera_eye.x>2610)f_texquad((Pos){2610,DAY_CLIFF_Y,5430},(Pos){2610,DAY_CLIFF_Y,5750},(Pos){2610,90,5430},(Pos){2610,90,5750},0,64,63,127);
 // The continuous cliff backdrop is drawn by day_exit_draw.
 tpage=old;
 for(int i=0;i<32;i++){
  int x=1480+i*34;
  tri((Pos){x-12,DAY_CLIFF_Y,5440},(Pos){x+14,DAY_CLIFF_Y,5450},(Pos){x+4,DAY_CLIFF_Y-18,5429},(i&1)?0x16412c:0x266c43);
 }
}
static void bird_nest(int x,int z){
 Pos rings[4][10];uint16_t old=tpage;tpage=day_bird_nest_page;
 day_nest_shape_init();
 for(int j=0;j<4;j++)for(int i=0;i<10;i++)
  rings[j][i]=(Pos){x+day_nest_shape[j][i][0],DAY_CLIFF_Y+day_nest_shape_y[j][i],z+day_nest_shape[j][i][1]};
 for(int j=0;j<3;j++)for(int i=0;i<10;i++){
  int k=(i+1)%10;
  f_texquad(rings[j][i],rings[j][k],rings[j+1][i],rings[j+1][k],0,128+j*21,63,128+(j+1)*21);
 }
 tpage=old;for(int i=0;i<10;i++)tri((Pos){x,DAY_CLIFF_Y-7,z},rings[3][i],rings[3][(i+1)%10],0x121d09);
}
static void bird_leg(Pos a,Pos b,int ra,int rb,unsigned color){
 Pos p[4]={{a.x-ra,a.y,a.z-ra},{a.x+ra,a.y,a.z-ra},{a.x+ra,a.y,a.z+ra},{a.x-ra,a.y,a.z+ra}};
 Pos q[4]={{b.x-rb,b.y,b.z-rb},{b.x+rb,b.y,b.z-rb},{b.x+rb,b.y,b.z+rb},{b.x-rb,b.y,b.z+rb}};
 for(int i=0;i<4;i++){int j=(i+1)&3;quad(p[i],p[j],q[i],q[j],i&1?color:((color&0xfefefe)>>1)+((color&0xfcfcfc)>>2));}
}
/* C745/C757/C759: warm bright yellow upper legs, orange knees,
 * darker ochre/olive side shade and golden narrow lower tips. Native
 * Gouraud interpolation retains the exact former triangles and clips. */
typedef struct {Pos p;int r,g,b;} BirdLegV;
static void bird_leg_graw(BirdLegV a,BirdLegV b,BirdLegV c){
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a.p,b.p,c.p,xy,&z))return;
 if(cull_back&&((xy[2]-xy[0])*(xy[5]-xy[1])-(xy[3]-xy[1])*(xy[4]-xy[0]))<=0)return;
 if(next+sizeof(POLY_G3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_G3*p=(POLY_G3*)next;setPolyG3(p);
 setRGB0(p,a.r,a.g,a.b);setRGB1(p,b.r,b.g,b.b);setRGB2(p,c.r,c.g,c.b);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);addPrim(db[active].ot+clamp(z+(ground_pass==2?450:ground_pass?500:0),1,OT_LEN-1),p);next+=sizeof(*p);g_trace.polys++;
}
static __attribute__((noinline)) void bird_leg_gtri(BirdLegV a,BirdLegV b,BirdLegV c){
 if(forest_mode!=1||(depth(a.p)>=104&&depth(b.p)>=104&&depth(c.p)>=104)){bird_leg_graw(a,b,c);return;}
 BirdLegV in[3]={a,b,c},out[4];int n=0;
 for(int i=0;i<3;i++){
  a=in[i];b=in[(i+1)%3];int da=depth(a.p)-104,dbb=depth(b.p)-104;
  if(da>=0)out[n++]=a;
  if((da<0)!=(dbb<0)){int t=(da*4096)/(da-dbb);BirdLegV v={{a.p.x+mul(b.p.x-a.p.x,t),a.p.y+mul(b.p.y-a.p.y,t),a.p.z+mul(b.p.z-a.p.z,t)},a.r+mul(b.r-a.r,t),a.g+mul(b.g-a.g,t),a.b+mul(b.b-a.b,t)};out[n++]=v;}
 }
 if(n>0&&n!=3)clip_count++;
 for(int i=1;i<n-1;i++)bird_leg_graw(out[0],out[i],out[i+1]);
}
static __attribute__((noinline)) void bird_leg_light(Pos a,Pos b,int ra,int rb,int lower,int side){
 static const unsigned upper[4]={0xa99612,0xffe525,0xfcc51a,0x959b06};
 static const unsigned knee[4]={0xb85d09,0xf49812,0xdf6e08,0x8c4c08};
 static const unsigned foot[4]={0xc28b11,0xf9cd22,0xe29d06,0x91760c};
 const unsigned*aa=lower?knee:upper,*bb=lower?foot:knee;
 Pos p[4]={{a.x-ra,a.y,a.z-ra},{a.x+ra,a.y,a.z-ra},{a.x+ra,a.y,a.z+ra},{a.x-ra,a.y,a.z+ra}};
 Pos q[4]={{b.x-rb,b.y,b.z-rb},{b.x+rb,b.y,b.z-rb},{b.x+rb,b.y,b.z+rb},{b.x-rb,b.y,b.z+rb}};
 BirdLegV u[4],v[4];
 for(int i=0;i<4;i++){int j=side<0?(i^1):i;unsigned x=aa[j],y=bb[j];u[i]=(BirdLegV){p[i],x>>16,(x>>8)&255,x&255};v[i]=(BirdLegV){q[i],y>>16,(y>>8)&255,y&255};}
 for(int i=0;i<4;i++){int j=(i+1)&3;bird_leg_gtri(u[i],u[j],v[i]);bird_leg_gtri(u[j],v[j],v[i]);}
}
static short bird_head_cos[12],bird_head_sin[12];
static int bird_head_angles_ready;
static void bird_body(int x,int z,int head_y,int idx){
 if(!bird_head_angles_ready){for(int i=0;i<12;i++){int a=i*4096/12;bird_head_cos[i]=icos(a);bird_head_sin[i]=isin(a);}bird_head_angles_ready=1;}
 int top=head_y;
 // Preserve above-ground silhouette at every point of the fold.
 int scale=clamp((DAY_CLIFF_Y-top)*4096/300,1100,4096);
 #define BH(v) mul((v),scale)
 int lower=day_bird_lower[idx];int body_y=top+BH(day_bird_profile(lower,124,34)),base=top+BH(day_bird_profile(lower,235,119));
 /* C753–755: differently angled standing heads, dark rounded side.
  * C764–768: lowered heads retain depth rather than collapsing flat.
  * During folding, blend the estimated tilt to zero before support is
  * enabled. All lowered upper-ring/support coordinates remain exact. */
 int head_depth=clamp(BH(99)-10,20,62);
 int tilt=idx==0?-38:idx==1?3:19;
 tilt=tilt*(60-(int)day_bird_lower[idx])/60;
 int bend=mul(8,isin(g_trace.frames*90+idx*950));
 Pos b[4][10];short radii[]={day_bird_profile(lower,35,8),day_bird_profile(lower,79,3),day_bird_profile(lower,106,11),65};
 short ry[]={0,day_bird_profile(lower,32,23),day_bird_profile(lower,95,80),day_bird_profile(lower,142,79)};
 uint16_t old=tpage;tpage=day_bird_body_page;
 for(int j=0;j<4;j++)for(int i=0;i<10;i++){
  int a=i*4096/10,r=radii[j];
  b[j][i]=(Pos){x+mul(r,icos(a)),body_y-BH(25)+BH(ry[j]),z+mul(r*3/4,isin(a))};
 }
 for(int j=0;j<3;j++)for(int i=0;i<10;i++){int k=(i+1)%10;f_texquad(b[j][i],b[j][k],b[j+1][i],b[j+1][k],i*63/10+0,128+j*20,k? k*63/10:63,128+(j+1)*20);}
 tpage=old;
 // Two long knee-jointed yellow legs with taper. When crouched, fold outward.
 for(int q=-1;q<=1;q+=2){
  Pos hip={x+q*59,base,z},foot={x+q*107,DAY_CLIFF_Y-14,z+33};
  int knee_y=base+(foot.y-base)/2;
  Pos knee={x+q*(125+((day_bird_lower[idx]*35)/60)),knee_y,z-27+bend};
  bird_leg_light(hip,knee,day_bird_profile(lower,15,3),8,0,q);bird_leg_light(knee,foot,8,4,1,q);
  tri(foot,(Pos){foot.x+q*28,foot.y,foot.z+15},(Pos){foot.x+q*7,foot.y-7,foot.z-11},0xf8d94b);
 }
 // Purple neck frill, bent yellow neck, triangular beak and feather tail.
 intro_frustum(x,body_y-BH(13),z,42,27,BH(17),28,21,8,0x6528a9,0x9b60df);
 int neck_end=top+head_depth+3;
 Pos na={x,body_y-BH(25),z},nb={x+18,(body_y-BH(25)+neck_end)/2,z+22},nc={x-12,neck_end,z-5};
 bird_leg(na,nb,8,5,0xfbd43d);bird_leg(nb,nc,5,5,0xeab52b);
 for(int i=0;i<3;i++){int dz=10+i*8;tri((Pos){x+80,body_y+BH(60),z+33},(Pos){x+130+i*12,body_y+BH(24),z+dz},(Pos){x+107,body_y+BH(70),z+51},i&1?0x6626b7:0x903bca);}
 // Flattened broad head, mix of red/green and purple/blue radial motifs.
 Pos h[3][12];int uv[2][12][2];Pos c={x,top-5,z};
 for(int j=0;j<3;j++)for(int i=0;i<12;i++){
  int cs=bird_head_cos[i],sn=bird_head_sin[i],rx=j==0?81:j==1?127:107+((i*5)%9)-4;
  int off=j==0?0:j==1?BH(12):head_depth+((i*3)%7)-3;
  h[j][i]=(Pos){x+mul(rx,cs),top+off+mul(tilt*rx/127,cs),z+mul(rx*2/3,sn)};
  if(j<2){uv[j][i][0]=15+mul(j?14:9,cs);uv[j][i][1]=143+mul(j?14:9,sn);}
 }
 tpage=day_bird_head_page;
 for(int i=0;i<12;i++){int j=(i+1)%12;
  ttri(c,h[0][i],h[0][j],15,143,uv[0][i][0],uv[0][i][1],uv[0][j][0],uv[0][j][1]);
  ttri(h[0][i],h[1][i],h[0][j],uv[0][i][0],uv[0][i][1],uv[1][i][0],uv[1][i][1],uv[0][j][0],uv[0][j][1]);
  ttri(h[1][i],h[1][j],h[0][j],uv[1][i][0],uv[1][i][1],uv[1][j][0],uv[1][j][1],uv[0][j][0],uv[0][j][1]);
  f_texquad(h[1][i],h[1][j],h[2][i],h[2][j],i*63/12,160,j?j*63/12:63,191);
  tri((Pos){x,top+head_depth+5,z},h[2][j],h[2][i],i&1?0x48371c:0x30391d);
 }
 tpage=old;
 tri((Pos){x-105,top+BH(20)-tilt*105/127,z-35},(Pos){x-150,top+BH(28)-tilt*150/127,z-15},(Pos){x-119,top+BH(105)-tilt*119/127,z-20},0xd13b20);
 tri((Pos){x-105,top+BH(20)-tilt*105/127,z-35},(Pos){x-119,top+BH(105)-tilt*119/127,z-20},(Pos){x-104,top+BH(18)-tilt*104/127,z+10},0x9c1e19);
 #undef BH
}
static void day_bird_draw(void){
 if(player.z<4800)return;
 day_bird_ground_draw();
 for(int i=0;i<3;i++){
  int x=day_bird_sites[i],z=DAY_BIRD_Z;
  if(!coarse_visible(x,z,230))continue;
  bird_nest(x,z);bird_body(x,z,day_bird_head(i),i);
  if(!(day_keymask&(16u<<i)))day_key_model(x,DAY_CLIFF_Y-79,z);
 }
}
