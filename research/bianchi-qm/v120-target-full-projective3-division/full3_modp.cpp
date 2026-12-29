#include <cstdio>
#include <cstdlib>
#include <vector>
#include <array>
#include <cassert>
#include <algorithm>
using namespace std;
int p; vector<int> invv,sqrtv;
inline int mod(long long a){a%=p;if(a<0)a+=p;return a;}
using A=array<int,7>; using V=array<int,2>;
inline V qm(V a,V b,int u0,int u1){int q=mod((long long)a[1]*b[1]);return {mod((long long)a[0]*b[0]-(long long)u0*q),mod((long long)a[0]*b[1]+(long long)a[1]*b[0]-(long long)u1*q)};}
V rem(A f,int u0,int u1){V q={0,0};for(int j=6;j>=0;j--){q={mod(f[j]-(long long)q[1]*u0),mod(q[0]-(long long)q[1]*u1)};}return q;}
inline bool qinv(V a,int u0,int u1,V &out){
 int n=mod((long long)a[0]*(a[0]-(long long)u1*a[1])+(long long)u0*a[1]*a[1]);if(!n)return false;
 out={mod((long long)(a[0]-(long long)u1*a[1])*invv[n]),mod(-(long long)a[1]*invv[n])};return true;
}
// Find square-root pairs directly using t=r+s, s²=delta/4.
int qroots(V f,int u0,int u1,array<V,4>&out){
 int r=mod(-(long long)u1*invv[2]);int d=mod((long long)r*r-u0);
 int A0=mod(f[0]+(long long)f[1]*r),B=f[1];int norm=mod((long long)A0*A0-(long long)d*B*B);
 int s=sqrtv[norm];if(s<0||norm==0)return 0;
 int n=0;
 if(!B){
  int c=sqrtv[A0];if(c>=0&&c){out[n++]={c,0};out[n++]={p-c,0};}
  if(d){int c=sqrtv[mod((long long)A0*invv[d])];if(c>=0&&c){V z={mod(-(long long)c*r),c};out[n++]=z;out[n++]={mod(-z[0]),mod(-z[1])};}}
  return n;
 }
 for(int e=0;e<2;e++){
  int c=sqrtv[mod((long long)(A0+(e?-s:s))*invv[2])];if(c<=0)continue;
  int h=mod((long long)B*invv[mod(2*c)]);
  if(mod((long long)c*c+(long long)d*h*h)!=A0)continue;
  V z={mod(c-(long long)h*r),h};
  bool dup=false;for(int k=0;k<n;k++)if(out[k]==z)dup=true;if(dup)continue;
  out[n++]=z;out[n++]={mod(-z[0]),mod(-z[1])};
 }
 return n;
}
A fdiv(A f,int u0,int u1){A q{};for(int j=6;j>=2;j--){int c=f[j];q[j-2]=c;f[j]=0;f[j-1]=mod(f[j-1]-(long long)c*u1);f[j-2]=mod(f[j-2]-(long long)c*u0);}assert(f[0]==0&&f[1]==0);return q;}
int main(int argc,char**argv){
 if(argc<4)return 1;p=atoi(argv[1]);int w=atoi(argv[2]),tw=atoi(argv[3]),shift=argc>4?atoi(argv[4]):0;
 invv.assign(p,0);sqrtv.assign(p,-1);invv[1]=1;for(int i=2;i<p;i++)invv[i]=mod(-(long long)(p/i)*invv[p%i]);
 for(int i=0;i<p;i++)sqrtv[mod((long long)i*i)]=i;
 const long long pairs[][2]={{1434672,618192},{-4424544,1096416},{-6065280,-622080},{600480,-846720},{1162080,-15120},{45126,42786},{-12657,973}};
 A f{};int C[7][7]{};for(int i=0;i<7;i++){C[i][0]=C[i][i]=1;for(int j=1;j<i;j++)C[i][j]=C[i-1][j-1]+C[i-1][j];}
 for(int i=0;i<7;i++){int ci=mod(2LL*tw*(pairs[i][0]+pairs[i][1]*w));int power=1;for(int j=i;j>=0;j--){f[6-j]=mod(f[6-j]+(long long)ci*C[i][j]*power);power=mod((long long)power*shift);}}
 int count=0;
 for(int u0=0;u0<p;u0++)for(int u1=0;u1<p;u1++){
  V ar=rem(f,u0,u1);array<V,4> vv;int n=qroots(ar,u0,u1,vv);
  for(int i=0;i<n;i++){
   V v=vv[i];if(v[1]?(v[1]>p-v[1]):v[0]>p-v[0])continue; // one of ±
   assert(qm(v,v,u0,u1)==ar);
   V inv;if(!qinv({mod(2*v[0]),mod(2*v[1])},u0,u1,inv))continue;
   A q=f;q[0]=mod(q[0]-(long long)v[0]*v[0]);q[1]=mod(q[1]-2LL*v[0]*v[1]);q[2]=mod(q[2]-(long long)v[1]*v[1]);q=fdiv(q,u0,u1);
   V B=qm(rem(q,u0,u1),inv,u0,u1);
   A h={mod(v[0]+(long long)u0*B[0]),mod(v[1]+(long long)u1*B[0]+(long long)u0*B[1]),mod(B[0]+(long long)u1*B[1]),B[1],0,0,0};
   q=f;for(int j=0;j<4;j++)for(int k=0;k<4;k++)q[j+k]=mod(q[j+k]-(long long)h[j]*h[k]);
   int c=q[6];if(!c)continue;
   A u3={};A us={u0,u1,1,0,0,0,0};A u2={};for(int j=0;j<3;j++)for(int k=0;k<3;k++)u2[j+k]=mod(u2[j+k]+(long long)us[j]*us[k]);
   for(int j=0;j<5;j++)for(int k=0;k<3;k++)u3[j+k]=mod(u3[j+k]+(long long)u2[j]*us[k]);
   bool eq=true;for(int j=0;j<7;j++)if(q[j]!=mod((long long)c*u3[j]))eq=false;
   if(eq){printf("%d %d %d %d %d %d %d\n",u0,u1,h[0],h[1],h[2],h[3],c);count++;}
  }
 }
 fprintf(stderr,"p%d w%d tw%d shift%d count%d\n",p,w,tw,shift,count);
}
