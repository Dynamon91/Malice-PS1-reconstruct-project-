/* C 330–380: independently reconstructed witch silhouette.
 * Model root is unchanged. Shapes and pose timing are estimates from
 * visible frames, not recovered source mesh or animation. */
typedef struct {short y,x,z,rx,rz;uint32_t color;} WitchActorRing;
static const WitchActorRing wa_body[]={
 {-3,0,0,33,24,0x030711},{-40,0,1,39,29,0x071125},
 {-91,0,2,27,24,0x0b1329},{-133,0,2,39,31,0x10182c},
 {-153,0,0,26,20,0x1b1935}
};
static const WitchActorRing wa_face[]={
 {-135,0,-12,16,13,0x7d6546},{-151,0,-10,14,16,0xa0855f},
 {-176,0,-7,19,19,0x6e5149},{-201,0,0,22,22,0x33244b}
};
static const WitchActorRing wa_hair[]={
 {-183,0,0,16,20,0x23205a},{-214,-1,1,37,35,0x28225d},
 {-247,-7,2,64,49,0x514565},
 {-251,-7,2,66,49,0x5a4a60},{-255,-7,2,67,49,0x816d68},
 {-260,-8,2,69,48,0x776064},{-264,-8,2,71,48,0x9c835f},
 {-267,-8,2,72,48,0xb29969},
 {-284,-4,3,56,40,0xab9b70},{-299,-8,4,30,27,0x89886b}
};
static const WitchActorRing wa_bun[]={
 {-295,-9,4,15,13,0x5c5770},{-307,-18,6,27,22,0x4d527e},
 {-330,-19,8,31,24,0x6d748c},{-347,-17,8,21,17,0x9ca48b}
};
enum {WA_BODY=sizeof wa_body/sizeof wa_body[0],WA_FACE=sizeof wa_face/sizeof wa_face[0],WA_HAIR=sizeof wa_hair/sizeof wa_hair[0],WA_BUN=sizeof wa_bun/sizeof wa_bun[0]};
static Pos wa_mesh[4][10][8];
static uint32_t wa_shade[4][10][8];
static void witch_actor_init(void){
 const WitchActorRing* rings[]={wa_body,wa_face,wa_hair,wa_bun};
 const int counts[]={WA_BODY,WA_FACE,WA_HAIR,WA_BUN};
 static const unsigned shades[]={75,63,61,65,84,108,128,114};
 for(int m=0;m<4;m++)for(int j=0;j<counts[m];j++)for(int i=0;i<8;i++){
  const WitchActorRing*r=&rings[m][j];int a=i*512;
  wa_mesh[m][j][i]=(Pos){475+r->x+mul(r->rx,icos(a)),r->y,WITCH_Z-155+r->z+mul(r->rz,isin(a))};
  unsigned c=r->color,k=shades[i];
  // Small asymmetric dark ridges are baked in the front sloped vertices,
  // rather than floating over the geometry. The top retains gold glints.
  if(m==2&&j>=3&&j<=6){
   static const short ridge[8]={0,0,0,0,1,-1,2,-2};
   wa_mesh[m][j][i].y+=ridge[i];
   if(i>=4&&(j==3||j==5))k=k*3/4;
  }
  wa_shade[m][j][i]=((((c>>16)*k/128)&255)<<16)|(((((c>>8)&255)*k/128)&255)<<8)|((c&255)*k/128);
 }
}
static void wa_gtri(Pos a,Pos b,Pos c,unsigned ca,unsigned cb,unsigned cc){
 // Local Gouraud surfaces, clipped by the existing near-plane path.
 if(depth(a)<104||depth(b)<104||depth(c)<104){tri(a,b,c,cb);return;}
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if(next+sizeof(POLY_G3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_G3*p=(POLY_G3*)next;setPolyG3(p);
 setRGB0(p,ca>>16,(ca>>8)&255,ca&255);setRGB1(p,cb>>16,(cb>>8)&255,cb&255);setRGB2(p,cc>>16,(cc>>8)&255,cc&255);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);
 addPrim(db[active].ot+clamp(z,1,OT_LEN-1),p);next+=sizeof(*p);g_trace.polys++;
}
static void wa_rings(int m,int count,int bob){
 Pos(*v)[8]=wa_mesh[m];uint32_t(*c)[8]=wa_shade[m];
 int ex=camera_eye.x-475,ez=camera_eye.z-(WITCH_Z-155);
 for(int j=0;j<count-1;j++)for(int i=0;i<8;i++){
  int k=(i+1)&7;
  if(ex*cat_trunk_nx[i]+ez*cat_trunk_nz[i]<-(abs_i(ex)+abs_i(ez))*700)continue;
  Pos a=v[j][i],b=v[j][k],d=v[j+1][i],e=v[j+1][k];
  a.y+=bob;b.y+=bob;d.y+=bob;e.y+=bob;
  wa_gtri(a,b,d,c[j][i],c[j][k],c[j+1][i]);
  wa_gtri(b,e,d,c[j][k],c[j+1][k],c[j+1][i]);
 }
 // Close both eight-sided caps; submit the visible cap only.
 int cap=camera_eye.y<v[0][0].y+bob?count-1:0;
 Pos a=v[cap][0],op=v[cap][4];a.x=(a.x+op.x)/2;a.z=(a.z+op.z)/2;a.y+=bob+(cap?-3:3);
 for(int i=0;i<8;i++){Pos b=v[cap][i],d=v[cap][(i+1)&7];b.y+=bob;d.y+=bob;wa_gtri(a,b,d,c[cap][i],c[cap][i],c[cap][(i+1)&7]);}
}
static Pos wa_at(int x,int y,int z){return (Pos){475+x,y,WITCH_Z-155+z};}
static void wa_limb(Pos a,Pos b,int ra,int rb,unsigned col){
 int dx=b.x-a.x,dy=b.y-a.y,len=abs_i(dx)+abs_i(dy);
 if(len<1)return;
 int ax=-dy*ra/len,ay=dx*ra/len,bx=-dy*rb/len,by=dx*rb/len;
 Pos p[4]={{a.x+ax,a.y+ay,a.z-ra/2},{a.x-ax,a.y-ay,a.z-ra/2},{a.x-ax,a.y-ay,a.z+ra/2},{a.x+ax,a.y+ay,a.z+ra/2}};
 Pos q[4]={{b.x+bx,b.y+by,b.z-rb/2},{b.x-bx,b.y-by,b.z-rb/2},{b.x-bx,b.y-by,b.z+rb/2},{b.x+bx,b.y+by,b.z+rb/2}};
 unsigned dark=(col&0xfefefe)>>1,mid=dark+((col&0xfcfcfc)>>2);
 // Front, outer side and rear are actual tapered volumes, not a billboard.
 quad(p[0],p[1],q[0],q[1],col);
 quad(p[1],p[2],q[1],q[2],mid);
 quad(p[2],p[3],q[2],q[3],dark);
 quad(p[3],p[0],q[3],q[0],mid);
}
static void wa_hand(Pos wrist,int side,int lift,int prop){
 Pos palm={wrist.x+side*15,wrist.y+6-lift/6,wrist.z-4};
 wa_limb(wrist,palm,10,14,0xb6a16c);
 // Three separated long tapered fingers seen in C377 and C378.
 for(int i=0;i<3;i++){
  Pos a={palm.x+side*(4+i*5),palm.y+2+i*3,palm.z-6+i*5};
  Pos b={a.x+side*(13+i*3),a.y+22-i*3,a.z-5};
  Pos d={b.x-side*4,b.y+12,b.z+1};
  wa_limb(a,b,4,2,0xb9a777);
  tri(b,(Pos){b.x+side*3,b.y,b.z-1},d,0x958669);
 }
 if(prop){
  // Visible small pointed turquoise/gold detail in the resting left hand;
  // its identity is unresolved, so no gameplay function is assigned.
  int x=palm.x-3,y=palm.y,z=palm.z-9;
  tri((Pos){x-8,y,z},(Pos){x+8,y,z},(Pos){x,y-28,z},0x40856b);
  tri((Pos){x-8,y,z},(Pos){x+8,y,z},(Pos){x+2,y-14,z-4},0xd8b855);
 }
}
static void witch_actor_draw(void){
 int bob=mul(4,isin(g_trace.frames*69));
 // Tall coiffure and separate top bun; narrow coat, two pointed shoes.
 wa_rings(0,WA_BODY,0);wa_rings(1,WA_FACE,bob);wa_rings(2,WA_HAIR,bob);wa_rings(3,WA_BUN,bob);
 for(int side=-1;side<=1;side+=2){
  Pos a=wa_at(side*16,-12,1),b=wa_at(side*18,-4,-27);
  wa_limb(a,b,10,12,0x16212b);
  tri(wa_at(side*18-12,-2,-22),wa_at(side*18+12,-2,-22),wa_at(side*18,-2,-39),0x293438);
 }
 // Nose and jaw, front cyan eyes behind the hair's tapered lower edge.
 Pos n=wa_at(0,-149+bob,-48);
 tri(wa_at(-8,-184+bob,-24),wa_at(7,-184+bob,-24),n,0xad875f);
 tri(wa_at(7,-184+bob,-24),wa_at(14,-151+bob,-24),n,0x674a3f);
 tri(wa_at(-8,-184+bob,-24),n,wa_at(-12,-150+bob,-24),0x89684d);
 for(int s=-1;s<=1;s+=2){
  int x=s*14;
  quad(wa_at(x-8,-184+bob,-32),wa_at(x+7,-184+bob,-32),
       wa_at(x-6,-179+bob,-34),wa_at(x+8,-179+bob,-34),0x1fc2db);
  tri(wa_at(x-7,-189+bob,-33),wa_at(x+7,-190+bob,-33),wa_at(x,-186+bob,-34),0x29223c);
 }
 // Two thin pale chain/ribbon accents trail beside the coiffure.
 for(int s=-1;s<=1;s+=2)for(int j=0;j<5;j++){
  int x=s*(31+j*4),y=-179-j*13+bob;
  Pos a=wa_at(x,y,-14+j*3),b=wa_at(x+s*4,y-8,-12+j*3);
  quad(a,wa_at(x+s*5,y+2,-14+j*3),b,wa_at(x+s*9,y-6,-12+j*3),(j&1)?0x555f58:0x9ba591);
 }
 // Dialog mostly holds the small object. Free-play gesture samples
 // C377–378.5 show open sleeves and a raised hand. Timing estimated.
 int wave=mul(20,isin(g_trace.frames*69+850));
 int spread=witch_page?19:45+mul(42,isin(g_trace.frames*47+500));
 int lift=witch_page?wave/4:wave;
 if(witch_demo_tick&&witch_demo_tick<240){spread=36;lift=mul(92,isin((int)witch_demo_tick*7));}
 for(int s=-1;s<=1;s+=2){
  int g=s>0?lift:-lift/2;
  Pos shoulder=wa_at(s*35,-130,0);
  Pos elbow=wa_at(s*(73+spread/2),-105-g/2,-1);
  Pos wrist=wa_at(s*(78+spread),-78-g,-22);
  if(!witch_page&&spread>65){wrist.y-=spread/3;elbow.y-=spread/5;}
  if(s<0&&witch_page){wrist.y=-112;elbow.y=-95;}
  wa_limb(shoulder,elbow,21,16,0x10152d);wa_limb(elbow,wrist,16,21,0x10182e);
  wa_hand(wrist,s,g,s<0&&witch_page);
 }
}
