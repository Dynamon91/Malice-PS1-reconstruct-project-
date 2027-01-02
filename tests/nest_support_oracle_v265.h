/* Independent double-precision barycentric height oracle from the published
 * nest mesh specification. Quantization margin <= 2 native units. */
#include <math.h>
static double nest_tri(double x,double z,const double*a,const double*b,const double*c){
 double det=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);
 if(fabs(det)<1e-8)return 0;
 double v=((x-a[0])*(c[1]-a[1])-(z-a[1])*(c[0]-a[0]))/det;
 double w=((b[0]-a[0])*(z-a[1])-(b[1]-a[1])*(x-a[0]))/det;
 double u=1-v-w;
 return u>=-1e-8&&v>=-1e-8&&w>=-1e-8?u*a[2]+v*b[2]+w*c[2]:0;
}
static int expected_nest_y(int x,int z){
 const int radius[]={88,142,111,58},height[]={0,-55,-57,-7},rim[]={0,-3,4,-2,3,-4,2,-3,4,-1};
 double p[4][10][3],center[]={0,0,-7};double min=0;
 for(int j=0;j<4;j++)for(int i=0;i<10;i++){
  int rr=radius[j]+(i%3-1)*5;double ang=(i*4096/10)*6.283185307179586/4096.0;
  p[j][i][0]=floor(rr*round(4096*cos(ang))/4096);p[j][i][1]=floor((rr*7/8)*round(4096*sin(ang))/4096);p[j][i][2]=height[j]+((j==1||j==2)?rim[i]:0);
 }
 for(int n=0;n<3;n++)for(int i=0;i<10;i++){
  int k=(i+1)%10;double xx=x-(1630+n*310),zz=z-5580;
  double q=nest_tri(xx,zz,center,p[3][i],p[3][k]);if(q<min)min=q;
  for(int j=0;j<3;j++){q=nest_tri(xx,zz,p[j][i],p[j][k],p[j+1][i]);if(q<min)min=q;q=nest_tri(xx,zz,p[j+1][i],p[j][k],p[j+1][k]);if(q<min)min=q;}
 }
 return -310+(int)min;
}
static int nest_oracle_ok(int x,int y,int z){int want=expected_nest_y(x,z);printf("NESTSUPPORT root %d %d %d expected %d error %d\n",x,y,z,want,y-want);return abs(y-want)<=2;}
