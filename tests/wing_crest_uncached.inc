 // C174--198.5 shows a repeating warm stacked form: two broad
 // amber lobes with a narrow dark separation and a rounded top that
 // alternates gold and reddish brown. Its exact identity and rig are
 // unresolved. Approximate the observed cycle, retaining the tether root.
 {
  enum{R=10,N=6};
  static const short yy[]={-143,-166,-181,-191,-201,-212,-221,-235,-252,-268};
  static const short rx[]={12,16,28,32,27,34,27,29,21,0};
  static const short rz[]={16,18,24,28,23,29,24,26,19,0};
  static const unsigned tall[]={0x2a1908,0x67450a,0x9c6d14,0x502e08,0xbf8319,0x966216,0x5c3610,0x6b2e0e,0x53240c};
  static const unsigned broad[]={0x2a1908,0x78500a,0xb07c18,0x64440b,0xd38f1a,0xb88114,0xc98a16,0xba7b12,0x925c0c};
  int phase=(isin(wing_flap*468)+4096)/32; // about 0.44 s at tested idle rate
  Pos r[R][N],bottom={x-26,-143,z-20};
  for(int j=0;j<R;j++)for(int i=0;i<N;i++){
   int a=i*4096/N,wide=256+phase*j/48;
   int h=yy[j]+(166+yy[j])*(-phase)/1390; if(j<2)h=yy[j];
   r[j][i]=(Pos){x-26+mul(rx[j]*wide/256,icos(a))+(j>5?3:0),h,z-20+mul(rz[j]*wide/256,isin(a))-j};
  }
  int oc=cull_back;cull_back=1;
  for(int i=0;i<N;i++){int n=(i+1)%N;tri(bottom,r[0][i],r[0][n],0x2a1908);}
  for(int j=0;j<R-1;j++){
   unsigned a=tall[j],b=broad[j],base=((((a>>16)&255)*(256-phase)+((b>>16)&255)*phase)/256<<16)|((((a>>8)&255)*(256-phase)+((b>>8)&255)*phase)/256<<8)|(((a&255)*(256-phase)+(b&255)*phase)/256);
   for(int i=0;i<N;i++){int n=(i+1)%N,l=202+mul(38,isin(i*4096/N-1024));
    if(j==R-2)tri(r[j][n],r[j][i],r[j+1][i],tint(base,l));
    else quad(r[j][n],r[j][i],r[j+1][n],r[j+1][i],tint(base,l));
   }
  }
  cull_back=oc;
 }
