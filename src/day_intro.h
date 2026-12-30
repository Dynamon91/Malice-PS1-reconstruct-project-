/* C 542–559s. Local cutscene only: no inferred NPC combat or quest puzzle.
 * All geometry newly made, supplemental dark still used for silhouette only. */
static void intro_ring(Pos *out,int x,int y,int z,int rx,int rz,int n){
 for(int i=0;i<n;i++){int a=i*4096/n;out[i]=(Pos){x+mul(rx,icos(a)),y,z+mul(rz,isin(a))};}
}
static void intro_frustum(int x,int y,int z,int rx,int rz,int h,int r2,int z2,int n,unsigned a,unsigned b){
 Pos low[12],hi[12];intro_ring(low,x,y,z,rx,rz,n);intro_ring(hi,x,y-h,z,r2,z2,n);
 for(int i=0;i<n;i++){int j=(i+1)%n;quad(low[i],low[j],hi[i],hi[j],i&1?a:b);tri((Pos){x,y-h,z},hi[i],hi[j],b);}
}
static void intro_hut(int x,int z){
 // Irregular red/orange plank walls, open doorway, bent pointed roof.
 Pos b[8],t[8];intro_ring(b,x,0,z,188,144,8);intro_ring(t,x,-190,z,173,136,8);
 for(int i=0;i<8;i++){int j=(i+1)%8;
  // Camera faces front (-Z). Build real aperture in the central face.
  if(i==5||i==6){
   Pos p=b[i],q=b[j],v=t[i],w=t[j];Pos mid={x,-130,z-155};
   tri(v,w,mid,0x8e2910);
   if(i==5)quad(p,(Pos){x-53,0,z-149},v,(Pos){x-53,-115,z-149},0xb63810);
   else quad((Pos){x+53,0,z-149},q,(Pos){x+53,-115,z-149},w,0xca5118);
  }else{
   for(int k=0;k<6;k++){
    int f=k*4096/6,g=(k+1)*4096/6;
    Pos p={b[i].x+mul(t[i].x-b[i].x,f),-190*k/6,b[i].z+mul(t[i].z-b[i].z,f)},q={b[j].x+mul(t[j].x-b[j].x,f),p.y,b[j].z+mul(t[j].z-b[j].z,f)};
    Pos v={b[i].x+mul(t[i].x-b[i].x,g),-190*(k+1)/6,b[i].z+mul(t[i].z-b[i].z,g)},w={b[j].x+mul(t[j].x-b[j].x,g),v.y,b[j].z+mul(t[j].z-b[j].z,g)};
    quad(p,q,v,w,(i==7||i==0)?(k&1?0x9a2c14:0xe37c26):(k&1?0x5c2322:0xb75816));
   }
  }
 }
 // Arch jambs and shadow inside doorway.
 quad((Pos){x-53,0,z-145},(Pos){x+53,0,z-145},(Pos){x-53,-118,z-145},(Pos){x+53,-118,z-145},0x100b10);
 tri((Pos){x-53,-118,z-145},(Pos){x+53,-118,z-145},(Pos){x,-155,z-145},0x100b10);
 for(int s=-1;s<=1;s+=2){
  box(x+s*69,0,z-145,12,116,7,0xcc5323);
  quad((Pos){x+s*58,-114,z-149},(Pos){x+s*83,-114,z-149},(Pos){x+s*5,-163,z-149},(Pos){x+s*26,-160,z-149},0x98451c);
 }
 // Uneven dark shingled rings and leaning chimney.
 uint16_t old=tpage;tpage=groundpage;
 Pos r[5][10];
 const short widths[]={245,188,127,68,18},depths[]={194,153,100,57,20},ys[]={-181,-213,-251,-292,-337},offset[]={0,0,9,27,42};
 for(int k=0;k<5;k++)intro_ring(r[k],x+offset[k],ys[k],z,widths[k],depths[k],10);
 for(int k=0;k<4;k++)for(int i=0;i<10;i++){
  int j=(i+1)%10;texture_tint=k&1?0x77532e:0x493320;
  f_texquad(r[k][i],r[k][j],r[k+1][i],r[k+1][j],64,64,127,127);
 }
 texture_tint=0;tpage=old;
 box(x+45,-327,z,23,55,22,0x85532a);
 for(int s=-1;s<=1;s+=2){
  int xx=x+s*123;box(xx,-63,z-105,27,48,9,0x39211b);
  for(int j=0;j<2;j++)for(int k=0;k<2;k++)box(xx-13+26*k,-68-j*22,z-116,10,17,3,0xffcb24);
 }
}
static void intro_pyramid(int x,int z,int radius,int h){
 Pos top={x,-h,z},a={x-radius,0,z-radius},b={x+radius,0,z-radius},c={x+radius,0,z+radius},d={x-radius,0,z+radius};
 tri(top,a,b,0xc0c955);tri(top,b,c,0x9b9e36);tri(top,c,d,0x757532);tri(top,d,a,0xdae079);
}
static void intro_link(Pos a,Pos b,int r,unsigned color){
 // Polygonal bone segment with defined elbow/end joints.
 Pos m[4]={{a.x-r,a.y,a.z-r},{a.x+r,a.y,a.z-r},{a.x+r,a.y,a.z+r},{a.x-r,a.y,a.z+r}};
 Pos n[4]={{b.x-r,b.y,b.z-r},{b.x+r,b.y,b.z-r},{b.x+r,b.y,b.z+r},{b.x-r,b.y,b.z+r}};
 for(int i=0;i<4;i++){int j=(i+1)&3;quad(m[i],m[j],n[i],n[j],i&1?color:((color&0xfefefe)>>1));}
}
static void intro_pirate(void){
 // Skinny green bones and tattered red coat; bone arms gesturing with crescent.
 int x=0,z=-38,sw=mul(16,isin(day_intro_tick*29)),bob=mul(5,isin(day_intro_tick*37));
 Pos neck={x,-132+bob,z},hip={x,-62+bob,z};
 for(int s=-1;s<=1;s+=2){
  Pos knee={x+s*20,-34,z+s*4},ankle={x+s*29,-8,z-7};
  intro_link((Pos){x+s*13,hip.y,z},knee,4,0xa3ba4a);intro_link(knee,ankle,3,0x899f36);
  box(ankle.x,-1,ankle.z-8,11,7,16,0xd4e671);
 }
 intro_frustum(x,-36+bob,z,32,12,80,23,15,8,0x7d140e,0xc32915);
 for(int i=0;i<8;i++){int a=i*512,j=(i+1)*512;Pos u={x+mul(33,icos(a)),-43+bob,z+mul(14,isin(a))},v={x+mul(33,icos(j)),-43+bob,z+mul(14,isin(j))},tip={x+mul(38,icos(a+256)),-24+bob,z+mul(18,isin(a+256))};tri(u,v,tip,i&1?0x9e2015:0x54130e);}
 intro_frustum(x,-109+bob,z,24,17,16,12,11,8,0xc2cb41,0xe3de68);
 // Faceted pale skull, dark inset eyes and jaw; red collar.
 intro_frustum(x,-126+bob,z,17,13,35,27,18,8,0xc9d178,0xe0e7a5);
 intro_frustum(x,-161+bob,z,27,18,13,22,15,8,0xcbd17d,0xe7eac1);
 for(int s=-1;s<=1;s+=2){
  Pos eye={x+s*12,-148+bob,z-20};
  for(int j=0;j<8;j++){int a=j*512,b=(j+1)*512;tri(eye,(Pos){eye.x+mul(10,icos(a)),eye.y+mul(12,isin(a)),eye.z},(Pos){eye.x+mul(10,icos(b)),eye.y+mul(12,isin(b)),eye.z},0x11151a);}
  box(x+s*8,-127+bob,z-14,4,7,2,0x8b9b42);
 }
 tri((Pos){x,-143+bob,z-20},(Pos){x-5,-133+bob,z-18},(Pos){x+5,-133+bob,z-18},0x13181a);
 box(x,-126+bob,z-15,12,4,2,0x858f37);
 for(int i=-2;i<=2;i++)box(x+i*5,-128+bob,z-18,2,5,1,0xf2e5ad);
 // Tall black tricorn-like hat with pointed brim and blue feather.
 intro_frustum(x,-167+bob,z,43,29,6,40,28,8,0x131218,0x201b1a);
 intro_frustum(x,-173+bob,z,27,20,20,21,17,8,0x141216,0x27211e);
 for(int s=-1;s<=1;s+=2)tri((Pos){x+s*44,-171+bob,z-3},(Pos){x+s*26,-195+bob,z-3},(Pos){x+s*8,-171+bob,z-23},0x161417);
 quad((Pos){23,-172+bob,z-3},(Pos){29,-175+bob,z-3},(Pos){41,-206+bob,z-2},(Pos){50,-203+bob,z-2},0x1829c8);
 tri((Pos){41,-206+bob,z-2},(Pos){50,-203+bob,z-2},(Pos){66,-196+bob,z-2},0x2a48ef);
 for(int s=-1;s<=1;s+=2){
  Pos shoulder={x+s*24,-117+bob,z},elbow={x+s*55,-94+bob+s*sw,z-8},hand={x+s*(78+sw/2),-124+bob+s*sw,z-16};
  intro_link(shoulder,elbow,4,0xa4ad38);intro_link(elbow,hand,4,0xb9c850);
  intro_frustum(hand.x,hand.y+6,hand.z,8,6,12,6,5,6,0xc7d55d,0x8d9d36);
  for(int j=0;j<4;j++){Pos end={hand.x+s*(9+j*2),hand.y-3-j*4,hand.z-2};intro_link(hand,end,2,0xc1cf51);}
  if(s<0){
   // Crescent follows the hand throughout the gesture. No weapon gameplay inferred.
   for(int j=0;j<9;j++){int a=1024+j*2048/9,b=1024+(j+1)*2048/9;Pos u={hand.x+mul(30,icos(a)),hand.y+mul(30,isin(a)),hand.z-7},v={hand.x+mul(30,icos(b)),hand.y+mul(30,isin(b)),hand.z-7},p={hand.x-5+mul(17,icos(a)),hand.y+mul(25,isin(a)),hand.z-7},q={hand.x-5+mul(17,icos(b)),hand.y+mul(25,isin(b)),hand.z-7};quad(u,v,p,q,0xe2eee2);}
  }
 }
}
static void intro_torch(int x,int z){
 box(x,0,z,7,120,7,0x522d17);
 intro_frustum(x,-113,z,22,19,17,26,23,8,0x9b5614,0xc37d28);
 int s=mul(11,isin(day_intro_tick*67));
 Pos a={x-16,-130,z},b={x+16,-130,z},tip={x+s,-188,z};
 tri(a,b,tip,0xffc42a);tri((Pos){x-9,-133,z-5},(Pos){x+9,-133,z-5},(Pos){x+s/2,-169,z-5},0xfff48d);
}
static void day_intro_render(void){
 day_sky();
 uint16_t old=tpage;tpage=groundpage;ground_pass=1;
 for(int z=-1600;z<2800;z+=480)for(int x=-1920;x<2400;x+=480){
  if(!coarse_visible(x+240,z+240,480))continue;
  f_texquad((Pos){x,420,z},(Pos){x+480,420,z},(Pos){x,420,z+480},(Pos){x+480,420,z+480},0,64,63,127);
 }
 ground_pass=0;tpage=old;
 // Stylized island panorama. The continuous filmed camera pass constrains
 // order, not original world coordinates. All meshes and textures native.
 day_float_island(0,0,180,560,1);
 day_islet(-860,1300,290,150);day_islet(850,1590,325,230);
 day_float_island(-520,-35,2300,210,0);day_float_island(1280,-70,2400,300,0);
 day_float_island(720,10,300,190,0);day_float_island(1100,-40,-150,175,0);
 intro_hut(0,220);intro_pyramid(-112,-125,45,104);intro_pyramid(112,-125,45,104);
 intro_pyramid(-160,-305,34,68);intro_pyramid(154,-310,34,68);
 intro_torch(-240,70);intro_pirate();
 // Small distant spires and a bone-like yellow bridge visible in pullback.
 for(int i=0;i<7;i++)intro_pyramid(-1050+i*330,1900+(i%3)*230,80+(i%3)*20,200+(i%4)*72);
 for(int i=0;i<10;i++)box(445+i*30,-8+mul(8,isin(i*360)),100,13,5,25,0xe2bb54);
 day_health_hud();day_dialog_draw();
}
