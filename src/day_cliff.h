/* C 723–730s: accessible sequence of glowing red caps and raised ledge.
 * Local model and collision elevations estimated from observed jumps. */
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
 texture_tint=0;ground_pass=0;tpage=day_cliff_page;
 for(int x=710;x<1470;x+=190){
  f_texquad((Pos){x,DAY_CLIFF_Y,5320},(Pos){x+190,DAY_CLIFF_Y,5320},(Pos){x,0,5320},(Pos){x+190,0,5320},0,64,63,127);
  f_texquad((Pos){x,-910,5830},(Pos){x+190,-910,5830},(Pos){x,DAY_CLIFF_Y,5830},(Pos){x+190,DAY_CLIFF_Y,5830},0,64,63,127);
 }
 for(int z=4460;z<5830;z+=170){
  int ze=clamp(z+170,4460,5830), y=z<5320?0:DAY_CLIFF_Y;
  f_texquad((Pos){710,-900,z},(Pos){710,-900,ze},(Pos){710,y,z},(Pos){710,y,ze},0,64,63,127);
  f_texquad((Pos){1470,y,z},(Pos){1470,y,ze},(Pos){1470,y+280,z},(Pos){1470,y+280,ze},0,64,63,127);
 }
 tpage=old;
 // Pointed leaf tufts along the terrace rim, dark green highlights.
 for(int j=0;j<20;j++){
  int x=727+j*37,z=5330+(j%3)*12;
  for(int k=0;k<3;k++){
   tri((Pos){x-12,DAY_CLIFF_Y,z+k*9},(Pos){x+13,DAY_CLIFF_Y,z+k*9+4},(Pos){x+(k-1)*11,DAY_CLIFF_Y-18,z-8},(k&1)?0x0d472f:0x155637);
  }
 }
 for(int j=0;j<18;j++){
  int x=1340+(j%3)*22,z=4480+j*43;
  tri((Pos){x-14,0,z},(Pos){x+17,0,z+4},(Pos){x+9,-21,z-9},0x155637);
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
static void day_cliff_marker(void){
 if(player.z<4700)return;
 // Skull-colored bowl on a dark, leaning-looking support next to key.
 int x=1270,z=5500,y=DAY_CLIFF_Y;box(x,y,z,8,157,8,0x211c17);
 Pos a[8],b[8],c[8];
 for(int i=0;i<8;i++){int q=i*512;a[i]=(Pos){x+mul(37,icos(q)),y-162,z+mul(26,isin(q))};b[i]=(Pos){x+mul(28,icos(q)),y-135,z+mul(20,isin(q))};c[i]=(Pos){x+mul(22,icos(q)),y-161,z+mul(14,isin(q))};}
 for(int i=0;i<8;i++){int j=(i+1)&7;quad(a[i],a[j],b[i],b[j],i&1?0xb97e30:0xd9a941);quad(a[i],c[i],a[j],c[j],0xc7d860);tri((Pos){x,y-144,z},c[i],c[j],0x293526);}
 // Tiny blue/purple cap seen beyond the key; no enemy interaction inferred.
 int mx=810,mz=5660;box(mx,y,mz,9,38,9,0x527fb9);
 Pos p={mx,y-59,mz};for(int i=0;i<8;i++){int a=i*512,b=(i+1)*512;tri(p,(Pos){mx+mul(29,icos(a)),y-35,mz+mul(29,isin(a))},(Pos){mx+mul(29,icos(b)),y-35,mz+mul(29,isin(b))},i&1?0x6837a8:0x9874d5);}
 if(!(day_keymask&8))day_key_model(DAY_CLIFF_KEY_X,DAY_CLIFF_Y-87,DAY_CLIFF_KEY_Z);
}
