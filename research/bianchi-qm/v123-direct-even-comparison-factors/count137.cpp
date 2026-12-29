#include <cstdio>
#include <cassert>
#include <cstdint>
#include <array>
#include <cstdlib>
constexpr int p=137,d=3,q=p*p; // 3 nonsquare mod137
struct F{int x,y;};
inline int m(int x){x%=p;if(x<0)x+=p;return x;}
inline F add(F a,F b){int x=a.x+b.x,y=a.y+b.y;return {x>=p?x-p:x,y>=p?y-p:y};}
inline F mul(F a,F b){return {m(a.x*b.x+d*a.y*b.y),m(a.x*b.y+a.y*b.x)};}
int C[7][7],leg[p];F elem[q];
inline int chi(F a){return leg[m(a.x*a.x-d*a.y*a.y)];}
int main(int argc,char**argv){
 if(argc!=2)return 1;FILE*f=fopen(argv[1],"r");assert(f);
 for(int i=0;i<7;i++)for(int j=0;j<=6-i;j++){assert(fscanf(f,"%d",&C[i][j])==1);}
 fclose(f);for(int i=0;i<p;i++)leg[i]=-1;leg[0]=0;for(int i=1;i<p;i++)leg[i*i%p]=1;assert(leg[d]==-1);
 for(int i=0;i<q;i++)elem[i]={i%p,i/p};
 long long total=0;
 #pragma omp parallel for reduction(+:total) schedule(static)
 for(int j=0;j<q;j++){
  F Y=elem[j],coeff[7];
  for(int i=0;i<7;i++){F c{0,0};for(int k=6-i;k>=0;k--)c=add(mul(c,Y),{C[i][k],0});coeff[i]=c;}
  long long row=0;
  for(int k=0;k<q;k++){F X=elem[k],v=coeff[6];for(int i=5;i>=0;i--)v=add(mul(v,X),coeff[i]);row+=chi(v);}
  total+=row;
 }
 for(int j=0;j<q;j++){F X=elem[j],v{0,0};for(int i=6;i>=0;i--)v=add(mul(v,X),{C[i][6-i],0});total+=chi(v);}total+=chi({C[6][0],0});
 printf("sum S2=%lld, transcend t2=%lld\n",total,total-2LL*q);
}
