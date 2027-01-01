"""Enumerate the actual production floor predicate against independently
merged rendered rectangle intervals; no inferred original level geometry."""
from pathlib import Path
import tempfile,subprocess,re
root=Path(__file__).resolve().parents[1]
s=(root/'src/cat_scene.h').read_text()
i=s.index('static int cat_floor_supported(');j=s.index('static int cat_solid(',i);fn=s[i:j]
code='#include <stdio.h>\n#include <assert.h>\n'+fn+r'''
typedef struct {int x0,x1,z0,z1;} Rect;
static const Rect tiles[]={{-1536,1536,-768,5376},{-2304,1536,5376,7872},{-8064,-2304,4032,7872}};
/* Check full horizontal coverage of each critical row, merging all
 * intersecting closed intervals. Between breakpoints membership is constant. */
static int row(int left,int right,int z){
 int l=left;int changed=1;
 while(changed){changed=0;for(int i=0;i<3;i++){Rect r=tiles[i];
  if(z>=r.z0&&z<=r.z1&&r.x0<=l&&r.x1>=l){
   if(r.x1>=right)return 1;
   if(r.x1>l){l=r.x1;changed=1;}
  }
 }}
 return 0;
}
static int expected(int x,int z){
 int l=x-112,r=x+112,b=z-112,t=z+112;
 if(!row(l,r,b)||!row(l,r,t))return 0;
 const int critical[]={4031,4032,4033,5375,5376,5377};
 for(int i=0;i<6;i++)if(b<critical[i]&&t>critical[i]&&!row(l,r,critical[i]))return 0;
 return 1;
}
int main(void){
 unsigned long long yes=0,no=0;
 for(int z=-650;z<=7250;z++)for(int x=-7650;x<=1420;x++){
  int a=cat_floor_supported(x,z),b=expected(x,z);
  if(a!=b){printf("MISMATCH %d %d %d %d\n",x,z,a,b);return 1;}
  if(a)yes++;else no++;
 }
 assert(yes+no==71669971ULL);
 for(int x=-7650;x<=1420;x++)assert(cat_floor_supported(x,5950));
 printf("PASS %llu clamp positions: %llu supported, %llu blocked; complete pawn-square coverage and continuous z5950 side route\n",yes+no,yes,no);
}
'''
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'test.c').write_text(code)
 subprocess.run(['gcc','-O2',str(d/'test.c'),'-o',str(d/'test')],check=True)
 subprocess.run([str(d/'test')],check=True)
