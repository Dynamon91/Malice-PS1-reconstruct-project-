/* C 723–730s: accessible sequence of glowing red caps and raised ledge.
 * Local model and collision elevations estimated from observed jumps. */
/* C725: cool blue light on the lower high cliff face adjacent to the
 * blue water, falling off toward the upper dark cliff (C735).
 * A local inferred light field only; unchanged wall/support geometry. */
static unsigned day_cliff_lower_light(int z){
 int f=clamp(256-abs_i(z-4890)*256/430,0,256);
 return (128<<16)|((128+f*104/256)<<8)|(128+f*127/256);
}
/* C725–728: a dense continuous leafy fringe drapes over the
 * dark cliff lip instead of a thin row of isolated points. Render
 * a short textured slope with a transparent serrated lower edge;
 * the traversable support plane and collision stay untouched. */
static __attribute__((noinline)) void day_cliff_rim_assets(void){
 if(!day_cliff_leaf_rim_ready){
  RECT r={672,136,32,32},p={736,136,64,32};dialog_upload_indexed(&r,(IndexedTexture)INDEXED_TEXTURE(day_cliff_leaf_rim));dialog_upload_indexed(&p,(IndexedTexture)INDEXED_TEXTURE(day_terrace_patches));day_cliff_leaf_rim_ready=1;
 }
}
static __attribute__((noinline)) void day_cliff_leaf_rim_draw(void){
 day_cliff_rim_assets();
 uint16_t old=tpage;int os=texture_shade,ot=texture_tint;
 tpage=getTPage(2,0,640,0);texture_tint=0;
 for(int k=0;k<16;k++){
  int x=710+k*47,z=5320,xe=k==15?1470:x+47;
  if(!coarse_visible((x+xe)/2,z,80))continue;
  int va=DAY_CLIFF_Y+42+((k*13)%19)-9,vb=DAY_CLIFF_Y+42+(((k+1)*13)%19)-9;
  int za=z-10-(k*7)%13,zb=z-10-((k+1)*7)%13;
  int flip=k&1;texture_shade=104+(k*17&15);
  f_texquad((Pos){x,DAY_CLIFF_Y-2,z+20},(Pos){xe,DAY_CLIFF_Y-2,z+20},(Pos){x,va,za},(Pos){xe,vb,zb},flip?63:32,136,flip?32:63,167);
  // One short folded blade per patch breaks the planar edge silhouette.
  int a=x+18+(k*11)%14,side=(k&1)?-1:1;
  Pos p={a,DAY_CLIFF_Y-3,z+12},tip={a+side*(20+(k*3)%11),DAY_CLIFF_Y+17+(k*5)%9,z-22-(k*3)%9};
  Pos mid={a+side*11,DAY_CLIFF_Y-4,z-6},l={a-7,DAY_CLIFF_Y+7,z-5},r={a+7,DAY_CLIFF_Y+7,z-5};
  day_leaf_tri(p,l,tip,0x0b3824,0x123827,0x216c49);
  day_leaf_tri(p,mid,tip,0x124b37,0x267d58,0x164c31);

 }
 texture_shade=os;texture_tint=ot;tpage=old;
}
/* C727.5/728.5: pale olive clearing by the key and marker and a
 * smaller cool patch nearby. Transparent native decals preserve the
 * visible underlying terrain and exact support plane. Local OT bias
 * draws after the base ground but behind actors/wall geometry. */
static void day_terrace_patch_tri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2){
 short xy[6] __attribute__((aligned(4)));int z;if(!project(a,b,c,xy,&z))return;
 if(next+sizeof(POLY_FT3)>db[active].packets+PACKET_LEN){g_trace.overflow++;return;}
 POLY_FT3*p=(POLY_FT3*)next;setPolyFT3(p);setRGB0(p,110,110,110);
 setXY3(p,xy[0],xy[1],xy[2],xy[3],xy[4],xy[5]);setUV3(p,u0,v0,u1,v1,u2,v2);p->tpage=getTPage(2,0,640,0);p->clut=0;
 addPrim(db[active].ot+clamp(z+340,1,OT_LEN-1),p);next+=sizeof(*p);g_trace.polys++;
}
static __attribute__((noinline)) void day_terrace_patches_draw(void){
 day_cliff_rim_assets();
 static const short rect[2][4]={{930,1300,5380,5600},{750,930,5420,5610}};
 for(int i=0;i<2;i++){
  int x=rect[i][0],xe=rect[i][1],z=rect[i][2],ze=rect[i][3],y=DAY_CLIFF_Y-2,u=96+i*32;
  if(!coarse_visible((x+xe)/2,(z+ze)/2,230))continue;
  Pos a={x,y,z},b={xe,y,z},c={x,y,ze},d={xe,y,ze};
  day_terrace_patch_tri(a,b,c,u,136,u+31,136,u,167);day_terrace_patch_tri(b,d,c,u+31,136,u+31,167,u,167);
 }
}
static void day_cliff_decor(void){
 if(player.z<3810)return;
 uint16_t old=tpage;tpage=groundpage;
 ground_pass=2;texture_tint=0x466f56;
 // Low shoreline with darker grass, exact outline uncertain.
 for(int z=4460;z<5320;z+=215)for(int x=710;x<1470;x+=190){
  int ze=clamp(z+215,4460,5320);
  // C725: broad irregular moss/earth patches either side of the cap route.
  // Local placement/shape are visual approximations; same support geometry.
  int warm=x==710&&(z==4675||z==4890),cool=x==1090&&z==4890;
  if(warm||cool){
   tpage=day_cliff_soil_page;texture_tint=0x808080;
   int u=cool?64:0,v=cool?224:(z==4675?224:240),v2=cool?255:(z==4675?239:255);
   f_texquad((Pos){x,0,z},(Pos){x+190,0,z},(Pos){x,0,ze},(Pos){x+190,0,ze},u,v,u+63,v2);
   tpage=groundpage;texture_tint=0x466f56;
  }else f_texquad((Pos){x,0,z},(Pos){x+190,0,z},(Pos){x,0,ze},(Pos){x+190,0,ze},0,0,63,63);
 }
 // Upper terrace matching collision plane.
 for(int z=5320;z<5830;z+=170)for(int x=710;x<1470;x+=190){
  f_texquad((Pos){x,DAY_CLIFF_Y,z},(Pos){x+190,DAY_CLIFF_Y,z},(Pos){x,DAY_CLIFF_Y,z+170},(Pos){x+190,DAY_CLIFF_Y,z+170},0,0,63,63);
 }
 day_terrace_patches_draw();
 texture_tint=0;ground_pass=0;tpage=day_cliff_page;
 for(int x=710;x<1470;x+=190){
  f_texquad((Pos){x,DAY_CLIFF_Y,5320},(Pos){x+190,DAY_CLIFF_Y,5320},(Pos){x,0,5320},(Pos){x+190,0,5320},0,64,63,127);
  f_texquad((Pos){x,-910,5830},(Pos){x+190,-910,5830},(Pos){x,DAY_CLIFF_Y,5830},(Pos){x+190,DAY_CLIFF_Y,5830},0,64,63,127);
 }
 for(int z=4460;z<5830;z+=170){
  int ze=clamp(z+170,4460,5830), y=z<5320?0:DAY_CLIFF_Y;
  if(z<5320)day_lit_quad((Pos){710,-900,z},(Pos){710,-900,ze},(Pos){710,y,z},(Pos){710,y,ze},0,64,63,127,0x808080,0x808080,day_cliff_lower_light(z),day_cliff_lower_light(ze));
  else f_texquad((Pos){710,-900,z},(Pos){710,-900,ze},(Pos){710,y,z},(Pos){710,y,ze},0,64,63,127);
  f_texquad((Pos){1470,y,z},(Pos){1470,y,ze},(Pos){1470,y+280,z},(Pos){1470,y+280,ze},0,64,63,127);
 }
 tpage=old;
 day_cliff_leaf_rim_draw();
 for(int j=0;j<18;j++){
  int x=1340+(j%3)*22,z=4480+j*43;
  tri((Pos){x-14,0,z},(Pos){x+17,0,z+4},(Pos){x+9,-21,z-9},0x155637);
 }
 /* C725: serrated low leaf clusters at the edges of the two bare
  * patches. Retain the shoreline rim and add the localized leaf clusters, keeping
  * the foliage non-colliding and the grass support unchanged. */
 static const short fringe_center[12][2]={{861,5010},{851,5058},{795,5086},{744,4930},{737,4742},{750,4695},{821,4708},{869,4795},{1246,5054},{1137,5051},{1121,5011},{1239,4931}};
 /* Fixed local leaf vertices avoid per-frame trigonometric overhead. */
 static const short fringe_leaf[12][3][7]={
{{857,5000,865,5020,822,-19,5027},{864,4997,858,5023,809,-26,4998},{869,5003,853,5017,832,-33,4975}},
{{855,5048,847,5068,805,-22,5040},{862,5051,840,5065,820,-29,5007},{862,5059,840,5057,856,-19,5006}},
{{805,5082,785,5090,773,-25,5035},{808,5089,782,5083,806,-32,5039},{802,5094,788,5078,840,-22,5048}},
{{754,4934,734,4926,760,-28,4889},{751,4941,737,4919,791,-35,4901},{743,4941,745,4919,791,-25,4934}},
{{741,4752,733,4732,784,-31,4722},{734,4755,740,4729,779,-21,4752},{729,4749,745,4735,771,-28,4784}},
{{746,4705,754,4685,804,-34,4716},{739,4702,761,4688,776,-24,4738},{739,4694,761,4696,746,-31,4737}},
{{811,4712,831,4704,839,-20,4750},{808,4705,834,4711,808,-27,4763},{814,4700,828,4716,783,-34,4739}},
{{859,4791,879,4799,849,-23,4844},{862,4784,876,4806,831,-30,4818},{870,4784,868,4806,813,-20,4790}},
{{1244,5043,1248,5065,1187,-26,5064},{1252,5042,1240,5066,1200,-33,5030},{1256,5049,1236,5059,1227,-23,5014}},
{{1148,5049,1126,5053,1129,-29,5004},{1149,5057,1125,5045,1164,-19,4998},{1142,5061,1132,5041,1183,-26,5029}},
{{1123,5022,1119,5000,1175,-32,5002},{1115,5023,1127,4999,1163,-22,5032},{1111,5016,1131,5006,1147,-29,5063}},
{{1228,4933,1250,4929,1246,-35,4973},{1227,4925,1251,4937,1214,-25,4979},{1234,4921,1244,4941,1198,-32,4951}}};
 for(int j=0;j<12;j++){
  if(!coarse_visible(fringe_center[j][0],fringe_center[j][1],90))continue;
  for(int k=0;k<3;k++){
   const short *v=fringe_leaf[j][k];
   tri((Pos){v[0],0,v[1]},(Pos){v[2],0,v[3]},(Pos){v[4],v[5],v[6]},k==1?0x216c49:k==2?0x124b37:0x0d402b);
  }
 }
}
static void day_cliff_cap(int idx){
 const DayCliffCap *c=&day_cliff_caps[idx];
 if(player.z<3860||!coarse_visible(c->x,c->z,180))return;
 int pulse=day_cliff_flash[idx]>0;Pos ring[3][12],root={c->x,c->y+38,c->z};
 int uv[2][12][2];
 Pos top={c->x,c->y-17,c->z};
 for(int i=0;i<12;i++){
  int q=i*4096/12,rx=c->r+(i%3-1)*4;
  for(int j=0;j<3;j++){
   int rad=j==0?rx*3/5:j==1?rx:rx*4/5;
   ring[j][i]=(Pos){c->x+mul(rad,icos(q)),c->y+(j==0?-12:j==1?0:30),c->z+mul(rad*3/4,isin(q))};
   if(j<2){uv[j][i][0]=31+mul(j?30:18,icos(q));uv[j][i][1]=95+mul(j?30:18,isin(q));}
  }
 }
 uint16_t old=tpage;tpage=pulse?day_cliff_pulse_page:day_cliff_red_page;
 for(int i=0;i<12;i++){int j=(i+1)%12;
  ttri(top,ring[0][i],ring[0][j],31,95,uv[0][i][0],uv[0][i][1],uv[0][j][0],uv[0][j][1]);
  ttri(ring[0][i],ring[1][i],ring[0][j],uv[0][i][0],uv[0][i][1],uv[1][i][0],uv[1][i][1],uv[0][j][0],uv[0][j][1]);
  ttri(ring[1][i],ring[1][j],ring[0][j],uv[1][i][0],uv[1][i][1],uv[1][j][0],uv[1][j][1],uv[0][j][0],uv[0][j][1]);
  /* C725/C730: shallow dark purple/red underside, not a wide cyan cone.
   * Preserve every upper support vertex, elevation and collision footprint. */
  unsigned rim=i<6?(pulse?0x42178e:0x461878):(pulse?0x531041:0x4b1236);
  quad(ring[1][i],ring[1][j],ring[2][i],ring[2][j],rim);
  tri(root,ring[2][j],ring[2][i],i&1?0x250e39:0x32134a);
 }
 /* Only the small tapered pale stem visible under the cap in the supplied
  * recording is represented. Exact hidden stem length/shape is unknown. */
 Pos tip={c->x,c->y+105,c->z};
 for(int i=0;i<3;i++){
  int a=i*4096/3,b=(i+1)*4096/3;
  Pos u={c->x+mul(15,icos(a)),c->y+38,c->z+mul(12,isin(a))};
  Pos v={c->x+mul(15,icos(b)),c->y+38,c->z+mul(12,isin(b))};
  tri(tip,v,u,i&1?0x39798f:0x61bac9);
 }
 tpage=old;
}
static void day_cliff_shadow(void){
 int y=day_surface(player.x,player.z,player.y);if(y>=900||player.y>y)return;
 int x=player.x,z=player.z;
 for(int i=0;i<10;i++){int a=i*4096/10,b=(i+1)*4096/10;
  tri((Pos){x,y-3,z},(Pos){x+mul(37,icos(a)),y-3,z+mul(25,isin(a))},(Pos){x+mul(37,icos(b)),y-3,z+mul(25,isin(b))},0x122839);
 }
}
static void day_cliff_marker_bowl(void){
 if(!coarse_visible(1285,5490,130))return;
 /* C727.5/C729.5: leaning dark support, wide irregular yellow-olive
  * bowl with recessed dark opening. Independent compact static mesh. */
 static const Pos stem0[]={ {1284,-310,5500},{1270,-310,5509},{1256,-310,5500},{1270,-310,5491} };
 static const Pos stem1[]={ {1308,-498,5482},{1301,-498,5488},{1294,-498,5482},{1301,-498,5476} };
 static const Pos lip[]={ {1344,-519,5482},{1321,-524,5509},{1279,-520,5506},{1264,-523,5482},{1280,-518,5455},{1324,-522,5457} };
 static const Pos base[]={ {1323,-480,5482},{1312,-480,5497},{1290,-480,5497},{1279,-480,5482},{1290,-480,5467},{1312,-480,5467} };
 static const Pos inner[]={ {1334,-516,5482},{1316,-521,5501},{1284,-517,5498},{1274,-520,5482},{1285,-515,5463},{1319,-519,5465} };
 for(int k=0;k<4;k++){int n=(k+1)&3;quad(stem0[k],stem0[n],stem1[k],stem1[n],k<2?0x171611:0x28251a);}
 for(int k=0;k<6;k++){int n=(k+1)%6;
  quad(lip[k],lip[n],base[k],base[n],k&1?0xab7928:0xc2a33d);
  quad(lip[k],inner[k],lip[n],inner[n],k&1?0xb7c94d:0xd9de62);
  tri((Pos){1301,-492,5482},inner[k],inner[n],k&1?0x414f23:0x303b1d);
 }
}
static __attribute__((noinline)) void day_cliff_marker(void){
 if(player.z<4700)return;
 day_cliff_marker_bowl();
 // Tiny blue/purple cap seen beyond the key; no enemy interaction inferred.
 int mx=810,mz=5660,y=DAY_CLIFF_Y;box(mx,y,mz,9,38,9,0x527fb9);
 Pos p={mx,y-59,mz};for(int i=0;i<8;i++){int a=i*512,b=(i+1)*512;tri(p,(Pos){mx+mul(29,icos(a)),y-35,mz+mul(29,isin(a))},(Pos){mx+mul(29,icos(b)),y-35,mz+mul(29,isin(b))},i&1?0x6837a8:0x9874d5);}
 if(!(day_keymask&8))day_key_model(DAY_CLIFF_KEY_X,DAY_CLIFF_Y-87,DAY_CLIFF_KEY_Z);
}
