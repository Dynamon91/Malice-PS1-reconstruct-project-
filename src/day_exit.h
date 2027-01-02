/* C 769–773: orange-rimmed metal aperture in the dark-blue cliff.
 * Its destination is unobserved (camera obstructed). Local alcove only. */
static void day_exit_pipe(void){
 int x=1380,y=DAY_EXIT_Y-60,z=6040;
 Pos r[6][8];uint16_t old=tpage;tpage=day_exit_metal_page;
 for(int k=0;k<6;k++){
  int a=k*1024/5,px=x-60-mul(150,icos(a)),py=y-mul(150,isin(a));
  for(int j=0;j<8;j++){
   int q=j*512;int delta=mul(49,icos(q));
   r[k][j]=(Pos){px+mul(delta,icos(a)),py+mul(delta,isin(a)),z+mul(49,isin(q))};
  }
 }
 for(int k=0;k<5;k++)for(int j=0;j<8;j++){int l=(j+1)%8;f_texquad(r[k][j],r[k][l],r[k+1][j],r[k+1][l],0,192,63,255);}
 tpage=old;
}
static void day_exit_draw(void){
 if(player.z<5100)return;
 uint16_t old=tpage;tpage=groundpage;
 ground_pass=2;texture_tint=0x456d56;
 for(int z=5750;z<DAY_EXIT_FRONT;z+=150)for(int x=1450;x<1840;x+=130){
  int ze=clamp(z+150,5750,DAY_EXIT_FRONT);
  f_texquad((Pos){x,DAY_EXIT_Y,z},(Pos){x+130,DAY_EXIT_Y,z},(Pos){x,DAY_EXIT_Y,ze},(Pos){x+130,DAY_EXIT_Y,ze},0,0,63,63);
 }
 texture_tint=0;ground_pass=0;tpage=day_cliff_page;
 // Exterior-visible upper ledge sides only; hidden faces must not
 // overwrite the green walkable top in the ordering table.
 if(camera_eye.z<5750)for(int x=1450;x<1840;x+=130)f_texquad((Pos){x,DAY_EXIT_Y,5750},(Pos){x+130,DAY_EXIT_Y,5750},(Pos){x,DAY_CLIFF_Y,5750},(Pos){x+130,DAY_CLIFF_Y,5750},0,64,63,127);
 if(camera_eye.x<1450)f_texquad((Pos){1450,DAY_EXIT_Y,5750},(Pos){1450,DAY_EXIT_Y,DAY_EXIT_FRONT},(Pos){1450,DAY_CLIFF_Y,5750},(Pos){1450,DAY_CLIFF_Y,DAY_EXIT_FRONT},0,64,63,127);
 if(camera_eye.x>1840)f_texquad((Pos){1840,DAY_EXIT_Y,5750},(Pos){1840,DAY_EXIT_Y,DAY_EXIT_FRONT},(Pos){1840,DAY_CLIFF_Y,5750},(Pos){1840,DAY_CLIFF_Y,DAY_EXIT_FRONT},0,64,63,127);
 // Octagonal aperture framed by real beveled copper geometry.
 static const short outer[8][2]={{-111,-355},{111,-355},{161,-299},{161,-53},{111,0},{-111,0},{-161,-53},{-161,-299}};
 static const short inner[8][2]={{-98,-327},{98,-327},{132,-289},{132,-65},{98,-22},{-98,-22},{-132,-65},{-132,-289}};
 /* The adjoining ledge fills the lower central wall. Do not paint
  * the buried panel below its green upper face; retain the two exposed
  * narrow side strips beyond the ledge footprint. */
 static const short wall[8][2]={{-260,-740},{260,-740},{260,-450},{260,0},{115,0},{-115,0},{-260,0},{-260,-450}};
 // Join aperture to the contiguous cliff rather than floating a separate rim.
 for(int x=710;x<1370;x+=220){int xe=clamp(x+220,710,1370);f_texquad((Pos){x,-1340,DAY_EXIT_FRONT},(Pos){xe,-1340,DAY_EXIT_FRONT},(Pos){x,-310,DAY_EXIT_FRONT},(Pos){xe,-310,DAY_EXIT_FRONT},0,64,63,127);}
 for(int x=1890;x<2630;x+=185){int xe=clamp(x+185,1890,2630);f_texquad((Pos){x,-1340,DAY_EXIT_FRONT},(Pos){xe,-1340,DAY_EXIT_FRONT},(Pos){x,-310,DAY_EXIT_FRONT},(Pos){xe,-310,DAY_EXIT_FRONT},0,64,63,127);}
 f_texquad((Pos){1370,DAY_EXIT_Y,DAY_EXIT_FRONT},(Pos){1450,DAY_EXIT_Y,DAY_EXIT_FRONT},(Pos){1370,DAY_CLIFF_Y,DAY_EXIT_FRONT},(Pos){1450,DAY_CLIFF_Y,DAY_EXIT_FRONT},0,64,63,127);
 f_texquad((Pos){1840,DAY_EXIT_Y,DAY_EXIT_FRONT},(Pos){1890,DAY_EXIT_Y,DAY_EXIT_FRONT},(Pos){1840,DAY_CLIFF_Y,DAY_EXIT_FRONT},(Pos){1890,DAY_CLIFF_Y,DAY_EXIT_FRONT},0,64,63,127);
 Pos a[8],b[8],c[8],w[8],bb[8];
 for(int i=0;i<8;i++){
  a[i]=(Pos){DAY_EXIT_X+outer[i][0],DAY_EXIT_Y+outer[i][1],DAY_EXIT_FRONT};
  b[i]=(Pos){DAY_EXIT_X+inner[i][0],DAY_EXIT_Y+inner[i][1],DAY_EXIT_FRONT+18};
  c[i]=(Pos){DAY_EXIT_X+inner[i][0],DAY_EXIT_Y+inner[i][1],DAY_EXIT_FRONT+26};
  w[i]=(Pos){DAY_EXIT_X+wall[i][0],DAY_EXIT_Y+wall[i][1],DAY_EXIT_FRONT};
  bb[i]=(Pos){DAY_EXIT_X+inner[i][0],DAY_EXIT_Y+inner[i][1],DAY_EXIT_BACK};
 }
 for(int i=0;i<8;i++){
  int j=(i+1)%8;tpage=day_cliff_page;
  f_texquad(w[i],w[j],a[i],a[j],0,64,63,127);
  tpage=day_exit_metal_page;
  /* C770/C772: much warmer light across the lower copper rim and threshold,
   * while the tall upright side stays dark brown. Local render colour only. */
  texture_tint=(i==3||i==4||i==5)?0xb29888:0x808080;
  f_texquad(a[i],a[j],b[i],b[j],0,192,63,255);
  quad(b[i],b[j],c[i],c[j],0xffcc79);
  if(i==3||i==4||i==5)f_texquad(c[i],c[j],bb[i],bb[j],0,192,63,255);
  else quad(c[i],c[j],bb[i],bb[j],0x290d0a);
  texture_tint=0;
  tri((Pos){DAY_EXIT_X,DAY_EXIT_Y-168,DAY_EXIT_BACK},bb[i],bb[j],0x000000);
 }
 tpage=old;
 // Accessible local floor extends to the black back wall. No transition,
 // no level guessed. Render the floor orange immediately at the aperture.
 quad((Pos){DAY_EXIT_X-122,DAY_EXIT_Y,DAY_EXIT_FRONT},(Pos){DAY_EXIT_X+122,DAY_EXIT_Y,DAY_EXIT_FRONT},(Pos){DAY_EXIT_X-122,DAY_EXIT_Y,DAY_EXIT_BACK},(Pos){DAY_EXIT_X+122,DAY_EXIT_Y,DAY_EXIT_BACK},0x42130b);
 for(int i=0;i<15;i++){
  int x=1465+i*25;
  tri((Pos){x-12,DAY_EXIT_Y,5762},(Pos){x+10,DAY_EXIT_Y,5770},(Pos){x+4,DAY_EXIT_Y-17,5750},(i&1)?0x16412c:0x266c43);
 }
 day_exit_pipe();
 if(!(day_keymask&128))day_key_model(DAY_EXIT_X,DAY_EXIT_Y-133,DAY_EXIT_KEY_Z);
}
