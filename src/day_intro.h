/* C 542–559s. Local cutscene only: no inferred NPC combat or quest puzzle.
 * All geometry newly made, supplemental dark still used for silhouette only. */
static void intro_ring(Pos *out,int x,int y,int z,int rx,int rz,int n){
 for(int i=0;i<n;i++){int a=i*4096/n;out[i]=(Pos){x+mul(rx,icos(a)),y,z+mul(rz,isin(a))};}
}
static void intro_frustum(int x,int y,int z,int rx,int rz,int h,int r2,int z2,int n,unsigned a,unsigned b){
 Pos low[12],hi[12];intro_ring(low,x,y,z,rx,rz,n);intro_ring(hi,x,y-h,z,r2,z2,n);
 for(int i=0;i<n;i++){int j=(i+1)%n;quad(low[i],low[j],hi[i],hi[j],i&1?a:b);tri((Pos){x,y-h,z},hi[i],hi[j],b);}
}
static Pos intro_front(int x,int y,int z,int xx,int yy){
 return (Pos){x+xx,yy,z-144+abs_i(xx)*42/132+(-yy)*8/190};
}
static void intro_hut(int x,int z){
 // Native weathered cylindrical hut; front arch and eave visible in C.
 uint16_t old=tpage;tpage=getTPage(2,0,960,256);
 Pos b[8],t[8];intro_ring(b,x,0,z,188,144,8);intro_ring(t,x,-190,z,173,136,8);
 for(int i=0;i<8;i++){if(i==5||i==6)continue;int j=(i+1)%8;
  int u=(b[i].x+b[j].x<x*2)?16:0;texture_tint=i<4?0x595951:0x9c9b82;
  f_texquad(b[i],b[j],t[i],t[j],u,63,u+15,0);
 }
 // Faceted front walls, preserve a true aperture under a curved arch.
 for(int side=-1;side<=1;side+=2){
  int u=side<0?16:0;texture_tint=side<0?0x717e72:0xc2a36a;
  Pos a=intro_front(x,0,z,side*132,0),b=intro_front(x,0,z,side*66,0),c=intro_front(x,0,z,side*122,-190),d=intro_front(x,0,z,side*66,-190);
  f_texquad(a,b,c,d,u,63,u+15,0);
 }
 // Dark room recessed behind the actual curved entrance; amber stone trim.
 Pos archi[7],archo[7];
 for(int i=0;i<=6;i++){
  int a=i*2048/6;archi[i]=intro_front(x,0,z,mul(51,icos(a)),-99-mul(51,isin(a)));
  archo[i]=intro_front(x,0,z,mul(70,icos(a)),-99-mul(65,isin(a)));
  archi[i].z-=4;archo[i].z-=4;
 }
 Pos mid=intro_front(x,0,z,0,-94);mid.z+=10;
 for(int i=0;i<6;i++){
  Pos a=archi[i],b=archi[i+1];a.z+=12;b.z+=12;tri(mid,a,b,0x08070b);
  texture_tint=i==0||i==5?0x966b44:0xc29870;
  f_texquad(archi[i],archi[i+1],archo[i],archo[i+1],48,50,63,5);
  Pos c=intro_front(x,0,z,archo[i].x-x,-190),d=intro_front(x,0,z,archo[i+1].x-x,-190);
  texture_tint=0x9b6946;f_texquad(archo[i],archo[i+1],c,d,0,63,15,0);
 }
 Pos door_a=intro_front(x,0,z,-51,0),door_b=intro_front(x,0,z,51,0),door_c=archi[6],door_d=archi[0];door_a.z+=8;door_b.z+=8;door_c.z+=8;door_d.z+=8;quad(door_a,door_b,door_c,door_d,0x08070b);
 for(int side=-1;side<=1;side+=2){
  int i=side<0?6:0;Pos a=intro_front(x,0,z,side*51,0),b=intro_front(x,0,z,side*70,0);
  texture_tint=side<0?0x78553b:0xc58b5e;f_texquad(a,b,archi[i],archo[i],48,63,63,0);
 }
 // Broad dark underside and angular eaves, then weathered shingle rows.
 Pos roof[6][10];const short widths[]={236,249,195,132,72,19},depths[]={186,199,155,105,58,21},ys[]={-176,-190,-221,-260,-301,-342},offset[]={0,0,1,7,23,37};
 for(int k=0;k<6;k++)intro_ring(roof[k],x+offset[k],ys[k],z,widths[k],depths[k],10);
 for(int i=0;i<10;i++){
  int j=(i+1)%10;quad(roof[0][i],roof[0][j],roof[1][i],roof[1][j],0x08070a);
  tri((Pos){x,-176,z},roof[0][j],roof[0][i],0x060609);
 }
 // Above the eave the worn shingle rows are visible. The low close
 // view shows the shadowed underside/front rather than bright roof tiles.
 // The crossover models the two observed camera views, not a recovered
 // original light map. Keep the four continuous shingle UV bands.
 int low=clamp((-camera_eye.y-105)*256/120,0,256);
 for(int k=1;k<5;k++)for(int i=0;i<10;i++){
  int j=(i+1)%10;
  if(low<20)quad(roof[k][i],roof[k][j],roof[k+1][i],roof[k+1][j],0x09080a);
  else{
   texture_tint=tint(i<5?0x82806a:0xaa8363,26+low*230/256);
   int top=(k-1)*63/4,bot=k*63/4;
   f_texquad(roof[k][i],roof[k][j],roof[k+1][i],roof[k+1][j],32,bot,47,top);
  }
 }
 texture_tint=0;tpage=old;
 // Leaning taper and amber cap, not an inferred interactive object.
 Pos p[4]={{x+21,-337,z-14},{x+52,-337,z-14},{x+52,-337,z+14},{x+21,-337,z+14}};
 Pos q[4]={{x+27,-395,z-13},{x+53,-405,z-13},{x+53,-405,z+12},{x+27,-395,z+12}};
 for(int i=0;i<4;i++){int j=(i+1)&3;quad(p[i],p[j],q[i],q[j],i&1?0x775024:0x48351b);}
 quad(q[0],q[1],q[3],q[2],0xd2ab38);
 // Distinct pale cyan detail on left and orange on right; no inferred sign text.
 Pos l=intro_front(x,0,z,-110,-95),r=intro_front(x,0,z,-83,-95);
 l.z-=5;r.z-=5;quad(l,r,(Pos){l.x,l.y-8,l.z},(Pos){r.x,r.y-8,r.z},0x9ac2b6);
 int xx=x-99,zz=z-117;quad((Pos){xx-4,-75,zz},(Pos){xx+5,-75,zz},(Pos){xx-4,-110,zz},(Pos){xx+5,-110,zz},0xc5eee3);
}
static void intro_pyramid(int x,int z,int radius,int h){
 Pos top={x,-h,z},a={x-radius,0,z-radius},b={x+radius,0,z-radius},c={x+radius,0,z+radius},d={x-radius,0,z+radius};
 tri(top,a,b,0xc0c955);tri(top,b,c,0x9b9e36);tri(top,c,d,0x757532);tri(top,d,a,0xdae079);
}
/* The four foreground forms in C are irregular tapered gold/olive
 * shapes, not exact equilateral pyramids. Their identity is unknown. */
static void intro_cone(int x,int z,int radius,int h,int lean){
 Pos ring[3][6];const int rx[]={100,lean<0?76:86,lean<0?38:45},ys[]={0,29,69};
 static const int fac[]={96,106,94,105,98,90};
 for(int k=0;k<3;k++)for(int i=0;i<6;i++){
  int a=i*4096/6,r=radius*rx[k]*fac[i]/10000;
  ring[k][i]=(Pos){x+lean*ys[k]/100+mul(r,icos(a)),-h*ys[k]/100,z+mul(r*83/100,isin(a))};
 }
 Pos tip={x+lean,-h,z+4};
 unsigned old=tpage;tpage=getTPage(2,0,960,256);
 static const unsigned tintside[]={0x8e8952,0x646e50,0x596a43,0x92996e,0xbfb580,0xa19a79};
 for(int i=0;i<6;i++){
  int j=(i+1)%6;texture_tint=tintside[i];
  if(lean<0){unsigned c=texture_tint;texture_tint=(((c>>16)*92/100)<<16)|(((((c>>8)&255)*91/100)&255)<<8)|clamp((c&255)*122/100,0,255);}
  f_texquad(ring[0][i],ring[0][j],ring[1][i],ring[1][j],0,191,31,171);
  f_texquad(ring[1][i],ring[1][j],ring[2][i],ring[2][j],0,171,31,147);
  ttri(ring[2][i],ring[2][j],tip,0,147,31,147,15,128);
 }
 texture_tint=0;tpage=old;
}
static void intro_link(Pos a,Pos b,int r,unsigned color){
 // Polygonal bone segment with defined elbow/end joints.
 Pos m[4]={{a.x-r,a.y,a.z-r},{a.x+r,a.y,a.z-r},{a.x+r,a.y,a.z+r},{a.x-r,a.y,a.z+r}};
 Pos n[4]={{b.x-r,b.y,b.z-r},{b.x+r,b.y,b.z-r},{b.x+r,b.y,b.z+r},{b.x-r,b.y,b.z+r}};
 for(int i=0;i<4;i++){int j=(i+1)&3;quad(m[i],m[j],n[i],n[j],i&1?color:((color&0xfefefe)>>1));}
}
/* Independently authored angular skull, broad gone-to-seed collar and
 * short tattered coat. The close source frames C542--546 show long thin
 * greenish limbs; their exact original topology and poses are unknown. */
static void intro_bone(Pos a,Pos b,int r0,int r1,unsigned c){
 int dx=b.x-a.x,dy=b.y-a.y,len=abs_i(dx)+abs_i(dy);
 if(len<1)return;
 int ax=-dy*r0/len,ay=dx*r0/len,bx=-dy*r1/len,by=dx*r1/len;
 Pos p[4]={{a.x+ax,a.y+ay,a.z-r0},{a.x-ax,a.y-ay,a.z-r0},{a.x-ax,a.y-ay,a.z+r0},{a.x+ax,a.y+ay,a.z+r0}};
 Pos q[4]={{b.x+bx,b.y+by,b.z-r1},{b.x-bx,b.y-by,b.z-r1},{b.x-bx,b.y-by,b.z+r1},{b.x+bx,b.y+by,b.z+r1}};
 for(int i=0;i<4;i++){int j=(i+1)&3;quad(p[i],p[j],q[i],q[j],tint(c,i==0?256:i==1?178:i==2?112:211));}
}
static void intro_pirate(void){
 int x=0,z=8,sw=mul(16,isin(day_intro_tick*29)),bob=mul(5,isin(day_intro_tick*37));
 // Long bent dark green bones remain visible below the short hem.
 for(int s=-1;s<=1;s+=2){
  Pos a={x+s*17,-77+bob,z},k={x+s*30,-42,z-3+s*8},b={x+s*21,-3,z-18+s*15};
  intro_bone(a,k,4,3,0x73742e);intro_bone(k,b,3,2,0x777535);
  intro_frustum(k.x,k.y+4,k.z,6,6,8,4,5,6,0xafa345,0x70662f);
  intro_bone(b,(Pos){b.x+s*9,-1,b.z-13},3,2,0xa39b47);
 }
 // Faceted short red coat, darker ragged irregular strips along hem.
 Pos r[4][8];intro_ring(r[0],x,-78+bob,z,37,19,8);
 intro_ring(r[1],x,-94+bob,z,43,22,8);intro_ring(r[2],x,-121+bob,z,43,20,8);intro_ring(r[3],x,-141+bob,z,23,15,8);
 static const unsigned cols[4][8]={{0x24100c,0x1a0807,0x1b0908,0x2a0a09,0x3b0a08,0x570b08,0x290606,0x450907},{0x7a160d,0x50100a,0x390909,0x64100b,0x9d1a0a,0xd3260d,0x7b0b06,0xc51a0a},{0xb82813,0x72170e,0x661209,0x96190d,0xcf1d0a,0xf23513,0xac0d06,0xe52309},{0x99190b,0x6b1209,0x530d07,0x86150b,0xb71908,0xd6290c,0x990c05,0xc52108}};
 for(int k=0;k<3;k++)for(int i=0;i<8;i++){int j=(i+1)&7;wa_gtri(r[k][i],r[k][j],r[k+1][i],cols[k][i],cols[k][i],cols[k+1][i]);wa_gtri(r[k][j],r[k+1][j],r[k+1][i],cols[k][i],cols[k+1][i],cols[k+1][i]);}
 // Source C542--546 shows a darker hanging, irregular ragged hem.
 for(int i=0;i<8;i++){int j=(i+1)&7;Pos a=r[0][i],b=r[0][j];
  Pos c={(3*a.x+b.x)/4,-56+bob-(i%3)*5,(3*a.z+b.z)/4};
  Pos d={(a.x+3*b.x)/4,-60+bob-((i+1)%3)*4,(a.z+3*b.z)/4};
  quad(a,b,c,d,i&1?0x250908:0x4c0a08);
 }
 // Angular yellow collar and front pale bone-like decoration.
 Pos collar[8],rim[8];intro_ring(collar,x,-130+bob,z,43,25,8);intro_ring(rim,x,-116+bob,z,46,26,8);
 for(int i=0;i<8;i++)rim[i].y+=(i%3)*3-3;
 for(int i=0;i<8;i++){int j=(i+1)&7;unsigned bright=i>=4?0xffde49:0x9ca538,dark=i>=4?0xc1b332:0x667828;
  wa_gtri(collar[i],collar[j],rim[i],bright,bright,dark);wa_gtri(collar[j],rim[j],rim[i],bright,dark,dark);
}
 // C542: pale angular bone-like shoulder ornaments on either side.
 for(int s=-1;s<=1;s+=2){
  Pos a={x+s*24,-140+bob,z-20},b={x+s*36,-125+bob,z-23},c={x+s*20,-122+bob,z-24};
  tri(a,b,c,0xffe6bc);tri((Pos){x+s*25,-133+bob,z-26},(Pos){x+s*31,-127+bob,z-26},(Pos){x+s*23,-127+bob,z-26},0x302113);
 }
 // C542: larger pale angular chest pendant with two dark sockets.
 // Exact source identity is uncertain; preserve the observed motif.
 Pos tl={x-13,-127+bob,z-28},tr={x+13,-127+bob,z-28};
 Pos bl={x-11,-112+bob,z-30},br={x+11,-112+bob,z-30};
 quad(tl,tr,bl,br,0xf4e4b5);
 quad(bl,br,(Pos){x-6,-101+bob,z-30},(Pos){x+6,-101+bob,z-30},0xd8c48e);
 for(int s=-1;s<=1;s+=2){int cx=x+s*6;quad((Pos){cx-3,-124+bob,z-43},(Pos){cx+3,-124+bob,z-43},(Pos){cx-3,-117+bob,z-43},(Pos){cx+3,-117+bob,z-43},0x14120c);}
 intro_frustum(x,-139+bob,z,9,10,9,10,11,8,0x9f9e48,0xdcd694);
 // Skull: bulging upper cranium, tapering cheek/jaw and forward muzzle.
 Pos h[4][8];intro_ring(h[0],x,-148+bob,z-2,8,9,8);
 intro_ring(h[1],x,-157+bob,z,15,14,8);intro_ring(h[2],x,-177+bob,z+1,25,18,8);intro_ring(h[3],x,-190+bob,z+1,19,15,8);
 for(int k=0;k<3;k++)for(int i=0;i<8;i++){int j=(i+1)&7;unsigned ca=i>=4?0xe0d4a3:0x8c8568,cb=j>=4?0xffefbf:0xa39a79,cc=i>=4?0xf8e9be:0xb2a687,cd=j>=4?0xfff2c5:0xbeb08a;wa_gtri(h[k][i],h[k][j],h[k+1][i],ca,cb,cc);wa_gtri(h[k][j],h[k+1][j],h[k+1][i],cb,cd,cc);}
 for(int s=-1;s<=1;s+=2){
  // Slightly asymmetric black orbits and a strong cream brow.
  int ex=x+s*12,ey=-172+bob,xx=s<0?8:7;
  Pos center={ex,ey,z-23};Pos eye[6]={{ex-xx,ey-7,z-22},{ex,ey-11,z-22},{ex+xx,ey-7,z-23},{ex+xx,ey+7,z-24},{ex,ey+11,z-24},{ex-xx,ey+7,z-24}};
  // Project the pale curved brow in front of the dark hat edge,
  // then the recessed black socket. Keep an independent angular PS1 mesh.
  tri((Pos){ex-xx-2,ey-6,z-25},(Pos){ex,ey-15,z-25},(Pos){ex+xx+2,ey-6,z-25},0xeedfb1);
  for(int i=0;i<6;i++)tri(center,eye[i],eye[(i+1)%6],0x080b0c);
  tri((Pos){x+s*18,-158+bob,z-17},(Pos){x+s*10,-151+bob,z-24},(Pos){x+s*3,-159+bob,z-29},0xe4d291);
 }
 Pos sn={x,-151+bob,z-34};
 tri((Pos){x-7,-171+bob,z-22},(Pos){x+7,-171+bob,z-22},sn,0xffedc4);
 tri((Pos){x+7,-171+bob,z-22},(Pos){x+8,-151+bob,z-21},sn,0xc0ad82);
 tri((Pos){x-7,-171+bob,z-22},sn,(Pos){x-8,-151+bob,z-21},0xe7d2a4);
 tri((Pos){x,-165+bob,z-32},(Pos){x-4,-157+bob,z-34},(Pos){x+4,-157+bob,z-34},0x14120c);
 for(int i=-2;i<=2;i++){int tx=x+i*3;quad((Pos){tx-1,-151+bob,z-29},(Pos){tx+1,-151+bob,z-29},(Pos){tx-1,-146+bob,z-29},(Pos){tx+1,-146+bob,z-29},0xf4e4b7);}
 // Dark broad, irregular hat with the two surviving pale/blue details.
 intro_frustum(x,-188+bob,z+2,43,29,5,38,27,8,0x090b0e,0x111116);
 intro_frustum(x,-193+bob,z+2,27,21,17,21,17,8,0x090a0d,0x131319);
 for(int s=-1;s<=1;s+=2)tri((Pos){x+s*45,-191+bob,z-2},(Pos){x+s*29,-207+bob,z+1},(Pos){x+s*9,-191+bob,z-24},0x08090c);
 quad((Pos){-10,-195+bob,z-24},(Pos){8,-195+bob,z-24},(Pos){-10,-198+bob,z-25},(Pos){8,-199+bob,z-25},0xc5d7ca);
 quad((Pos){19,-194+bob,z-3},(Pos){27,-190+bob,z-3},(Pos){46,-213+bob,z-2},(Pos){57,-208+bob,z-2},0x6773a6);
 tri((Pos){46,-213+bob,z-2},(Pos){57,-208+bob,z-2},(Pos){63,-216+bob,z-2},0x93a1b5);
 for(int s=-1;s<=1;s+=2){
  Pos shoulder={x+s*25,-133+bob,z},elbow={x+s*51,-108+bob+s*sw,z-8},hand={x+s*(82+sw/2),-133+bob+s*sw,z-16};
  intro_bone(shoulder,elbow,4,3,0x8f8e32);intro_bone(elbow,hand,4,3,0xa3a746);
  intro_frustum(hand.x,hand.y+4,hand.z,6,5,9,5,4,6,0xc8c959,0x777c35);
  for(int j=0;j<3;j++){Pos end={hand.x+s*(11+j*3),hand.y-3-j*5,hand.z-2};intro_bone(hand,end,2,1,0xd1ca6a);}
  if(s<0){
   // Crescent follows the existing gesture; function remains unknown.
   for(int j=0;j<9;j++){int a=1024+j*2048/9,b=1024+(j+1)*2048/9;Pos u={hand.x+mul(30,icos(a)),hand.y+mul(30,isin(a)),hand.z-7},v={hand.x+mul(30,icos(b)),hand.y+mul(30,isin(b)),hand.z-7},p={hand.x-5+mul(17,icos(a)),hand.y+mul(25,isin(a)),hand.z-7},q={hand.x-5+mul(17,icos(b)),hand.y+mul(25,isin(b)),hand.z-7};quad(u,v,p,q,0xe2eee2);}
  }else{
   // C542/C548: dark curved upright form with a pale angular
   // illuminated tip beside the right-hand gesture. Identity and
   // attachment are estimates from the visible silhouette only.
   Pos low={hand.x-37,-24+bob,hand.z-8},mid={hand.x,-135+bob,hand.z-2},top={hand.x+33,-224+bob,hand.z-7};
   quad((Pos){low.x-5,low.y,low.z},(Pos){low.x+7,low.y,low.z},(Pos){mid.x-5,mid.y,mid.z},(Pos){mid.x+5,mid.y,mid.z},0x151515);
   quad((Pos){mid.x-5,mid.y,mid.z},(Pos){mid.x+5,mid.y,mid.z},(Pos){top.x-4,top.y,top.z},(Pos){top.x+4,top.y,top.z},0x201c15);
   Pos c={top.x,top.y-9,top.z-5};
   Pos l={c.x-5,c.y-4,c.z},r={c.x+5,c.y-4,c.z},d={c.x+4,c.y+5,c.z},e={c.x-4,c.y+5,c.z};
   tri(e,d,(Pos){c.x+1,c.y-22,c.z},0xffffdb);
   tri(r,d,(Pos){c.x+21,c.y-11,c.z},0xe5ddb0);
   tri(r,l,(Pos){c.x-11,c.y+19,c.z},0xffffdb);
   tri(e,l,(Pos){c.x-18,c.y+2,c.z},0xe5ddb0);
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
/* C542/548: flanking thick rocky islands and dark green rims.
 * Visual-only independent scenic meshes; no original world coordinates. */
static const Pos intro_scenic_mesh[2][4][8]={
{{{-568,-620,848},{-663,-611,1056},{-929,-602,1073},{-1192,-620,1015},{-1230,-611,790},{-1119,-602,592},{-862,-620,563},{-612,-611,633}},
{{-567,-462,847},{-659,-462,1048},{-917,-462,1065},{-1173,-462,1010},{-1208,-462,791},{-1102,-462,599},{-852,-462,571},{-610,-462,638}},
{{-609,-62,843},{-685,-62,1011},{-901,-62,1024},{-1114,-62,978},{-1144,-62,796},{-1055,-62,636},{-846,-62,612},{-645,-62,668}},
{{-661,155,837},{-718,155,966},{-883,155,977},{-1046,155,941},{-1069,155,801},{-1001,155,679},{-842,155,661},{-687,155,704}}},
{{{1505,-665,1241},{1308,-656,1469},{979,-647,1418},{682,-665,1278},{726,-656,995},{938,-647,784},{1262,-665,817},{1537,-656,968}},
{{1505,-495,1238},{1314,-495,1458},{994,-495,1409},{705,-495,1274},{749,-495,999},{954,-495,794},{1269,-495,827},{1536,-495,972}},
{{1454,-62,1218},{1294,-62,1402},{1027,-62,1361},{787,-62,1248},{822,-62,1019},{994,-62,848},{1257,-62,875},{1480,-62,997}},
{{1391,165,1195},{1270,165,1335},{1065,165,1304},{881,165,1218},{909,165,1042},{1040,165,912},{1241,165,933},{1411,165,1025}}}
};
static const short intro_scenic_uv[2][8][2]={{{60,34},{49,54},{27,60},{7,49},{1,27},{12,7},{34,1},{54,12}},{{58,41},{43,58},{20,58},{3,43},{3,20},{18,3},{41,3},{58,18}}};
static const unsigned intro_scenic_light[2][8]={{0x583f3b,0x493430,0x44302d,0x4c3632,0x5e433e,0x6d4e49,0x72524c,0x6a4c47},{0x656565,0x555555,0x545454,0x646464,0x7a7a7a,0x8a8a8a,0x8b8b8b,0x7b7b7b}};
static void intro_scenic_cliff(int id){
 static const short cx[]={-895,1120},cy[]={-620,-665},cz[]={820,1120},radius[]={350,440};
 static const unsigned char v[]={128,138,165,191};
 if(!coarse_visible(cx[id],cz[id],radius[id]+160))return;
 const Pos (*ring)[8]=intro_scenic_mesh[id];const short (*uv)[2]=intro_scenic_uv[id];
 unsigned old=tpage;tpage=groundpage;int oldcull=cull_back;cull_back=1;
 texture_tint=0x6a9370;
 if(camera_eye.y<cy[id]+20)for(int i=0;i<8;i++){int j=(i+1)&7;ttri((Pos){cx[id],cy[id],cz[id]},ring[0][i],ring[0][j],31,31,uv[i][0],uv[i][1],uv[j][0],uv[j][1]);}
 tpage=getTPage(2,0,960,256);
 for(int i=0;i<8;i++){
  int j=(i+1)&7;
  int mx=(ring[1][i].x+ring[1][j].x)/2,mz=(ring[1][i].z+ring[1][j].z)/2;
  // Skip conservatively back-facing column strips before projecting
  // their individual triangles; retain the boundary strips.
  if((camera_eye.x-mx)*(mx-cx[id])+(camera_eye.z-mz)*(mz-cz[id]) < -120000)continue;
  texture_tint=intro_scenic_light[id][i];
  for(int k=0;k<3;k++)f_texquad(ring[k][i],ring[k][j],ring[k+1][i],ring[k+1][j],32,v[k],63,v[k+1]);
 }
 texture_tint=0;tpage=old;cull_back=oldcull;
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
 intro_scenic_cliff(0);intro_scenic_cliff(1);
 day_float_island(-520,-35,2300,210,0);day_float_island(1280,-70,2400,300,0);
 day_float_island(720,10,300,190,0);day_float_island(1100,-40,-150,175,0);
 intro_hut(0,220);intro_cone(-68,-125,34,90,9);intro_cone(105,-125,34,94,-7);
 intro_cone(-145,-305,27,64,5);intro_cone(145,-310,27,65,-5);
 intro_torch(-240,70);intro_pirate();
 // Small distant spires and a bone-like yellow bridge visible in pullback.
 for(int i=0;i<7;i++)intro_pyramid(-1050+i*330,1900+(i%3)*230,80+(i%3)*20,200+(i%4)*72);
 for(int i=0;i<10;i++)box(445+i*30,-8+mul(8,isin(i*360)),100,13,5,25,0xe2bb54);
 day_health_hud();day_dialog_draw();
}
