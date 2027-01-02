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
  f_texquad((Pos){x,DAY_CLIFF_Y,5430},(Pos){xe,DAY_CLIFF_Y,5430},(Pos){x,90,5430},(Pos){xe,90,5430},0,64,63,127);
  f_texquad((Pos){x,DAY_CLIFF_Y,5750},(Pos){xe,DAY_CLIFF_Y,5750},(Pos){x,90,5750},(Pos){xe,90,5750},0,64,63,127);
 }
 // Outer face of ledge and cliff backdrop.
 f_texquad((Pos){2610,DAY_CLIFF_Y,5430},(Pos){2610,DAY_CLIFF_Y,5750},(Pos){2610,90,5430},(Pos){2610,90,5750},0,64,63,127);
 // The continuous cliff backdrop is drawn by day_exit_draw.
 tpage=old;
 for(int i=0;i<32;i++){
  int x=1480+i*34;
  tri((Pos){x-12,DAY_CLIFF_Y,5440},(Pos){x+14,DAY_CLIFF_Y,5450},(Pos){x+4,DAY_CLIFF_Y-18,5429},(i&1)?0x16412c:0x266c43);
 }
}
static void bird_nest(int x,int z){
 Pos rings[4][10];uint16_t old=tpage;tpage=day_bird_nest_page;
 /* C745/C757/C759: deep, angular woven bowls, irregular raised rims.
  * Retain the outer horizontal footprint and key/ledge positions. */
 static const short rad[]={88,142,111,58},hs[]={0,-55,-57,-7};
 static const signed char rim[]={0,-3,4,-2,3,-4,2,-3,4,-1};
 for(int j=0;j<4;j++)for(int i=0;i<10;i++){
  int a=i*4096/10,r=rad[j]+(i%3-1)*5;
  int lift=(j==1||j==2)?rim[i]:0;
  rings[j][i]=(Pos){x+mul(r,icos(a)),DAY_CLIFF_Y+hs[j]+lift,z+mul(r*7/8,isin(a))};
 }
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
static short bird_head_cos[12],bird_head_sin[12];
static int bird_head_angles_ready;
static void bird_body(int x,int z,int head_y,int idx){
 if(!bird_head_angles_ready){for(int i=0;i<12;i++){int a=i*4096/12;bird_head_cos[i]=icos(a);bird_head_sin[i]=isin(a);}bird_head_angles_ready=1;}
 int top=head_y;
 // Preserve above-ground silhouette at every point of the fold.
 int scale=clamp((DAY_CLIFF_Y-top)*4096/300,1100,4096);
 #define BH(v) mul((v),scale)
 int lower=day_bird_lower[idx];int body_y=top+BH(day_bird_profile(lower,124,34)),base=top+BH(day_bird_profile(lower,235,143));
 /* C753–755: differently angled standing heads, dark rounded side.
  * C764–768: lowered heads retain depth rather than collapsing flat.
  * During folding, blend the estimated tilt to zero before support is
  * enabled. All lowered upper-ring/support coordinates remain exact. */
 int head_depth=clamp(BH(99)-10,20,62);
 int tilt=idx==0?-38:idx==1?3:19;
 tilt=tilt*(60-(int)day_bird_lower[idx])/60;
 int bend=mul(8,isin(g_trace.frames*90+idx*950));
 Pos b[4][10];short radii[]={day_bird_profile(lower,35,8),day_bird_profile(lower,79,3),day_bird_profile(lower,106,11),65};
 short ry[]={0,day_bird_profile(lower,32,23),day_bird_profile(lower,95,80),day_bird_profile(lower,142,103)};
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
  bird_leg(hip,knee,day_bird_profile(lower,15,3),8,0xeecf34);bird_leg(knee,foot,8,4,0xf6a027);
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
