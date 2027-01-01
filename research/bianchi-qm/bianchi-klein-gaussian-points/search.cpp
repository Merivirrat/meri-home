#include <array>
#include <vector>
#include <numeric>
#include <iostream>
#include <cstdlib>
#include <algorithm>
#include <cassert>
using namespace std;
using I=__int128_t;
struct Z{I a,b;};
Z operator+(Z x,Z y){return {x.a+y.a,x.b+y.b};}
Z operator-(Z x,Z y){return {x.a-y.a,x.b-y.b};}
Z operator*(Z x,Z y){return {x.a*y.a-x.b*y.b,x.a*y.b+x.b*y.a};}
I norm(Z x){return x.a*x.a+x.b*x.b;}
I roundq(I a,I b){I q=a/b,r=a%b;if(r<0)r=-r;if(2*r>=b)q+=a<0?-1:1;return q;}
Z rem(Z a,Z b){I n=norm(b);Z q=a*Z{b.a,-b.b};return a-b*Z{roundq(q.a,n),roundq(q.b,n)};}
Z gcdg(Z a,Z b){while(norm(b)){Z r=rem(a,b);a=b;b=r;}return a;}
int mod(long long a,int p){a%=p;return a<0?a+p:a;}
int inv(int a,int p){for(int i=1;i<p;i++)if(mod(a*i,p)==1)return i;abort();}
int eval(Z a,int r,int p){return mod((long long)a.a+(long long)a.b*r,p);}
struct Pre{
 int p,r,W;
 vector<vector<int>> roots;
 vector<Z> yc;
 Pre(int p_,int r_,int m,const vector<Z>& cs):p(p_),r(r_){
  W=m/p*inv(m/p%p,p);
  roots.resize(p*p*p*p);
  vector<int> coeff[2];for(int e=0;e<2;e++)for(Z a:cs)coeff[e].push_back(eval(a,e?p-r:r,p));
  vector<vector<int>> L[2];for(int e=0;e<2;e++){L[e].resize(p*p);for(int a=0;a<p;a++)for(int c=0;c<p;c++){
    int xpow[5]={1},zpow[5]={1};for(int k=1;k<=4;k++){xpow[k]=xpow[k-1]*a%p;zpow[k]=zpow[k-1]*c%p;}
    int v[5]={};int m=0;for(int i=0;i<=4;i++)for(int j=0;j<=4-i;j++)v[j]=(v[j]+coeff[e][m++]*xpow[i]*zpow[4-i-j])%p;
    for(int b=0;b<p;b++){int t=v[4];for(int j=3;j>=0;j--)t=(t*b+v[j])%p;if(!t)L[e][a*p+c].push_back(b);}
  }}
  int ir=inv(2*r,p),it=inv(2,p);
  for(int xa=0;xa<p;xa++)for(int xb=0;xb<p;xb++)for(int za=0;za<p;za++)for(int zb=0;zb<p;zb++){
    int i=((xa*p+xb)*p+za)*p+zb;
    auto &out=roots[i];
    for(int u:L[0][mod(xa+r*xb,p)*p+mod(za+r*zb,p)])for(int v:L[1][mod(xa-r*xb,p)*p+mod(za-r*zb,p)]){
     int a=mod((u+v)*it,p),b=mod((u-v)*ir,p);out.push_back(a*p+b);
    }
  }
 }
 const vector<int>& get(Z x,Z z)const{
   int a=mod((long long)x.a,p),b=mod((long long)x.b,p),c=mod((long long)z.a,p),d=mod((long long)z.b,p);
   return roots[((a*p+b)*p+c)*p+d];
 }
};
Z E(const vector<Z>&c,Z x,Z y,Z z){
 Z X[5]={{1,0}},Y[5]={{1,0}},Zp[5]={{1,0}};for(int i=1;i<5;i++){X[i]=X[i-1]*x;Y[i]=Y[i-1]*y;Zp[i]=Zp[i-1]*z;}
 Z v={0,0};int k=0;for(int i=0;i<=4;i++)for(int j=0;j<=4-i;j++)v=v+c[k++]*X[i]*Y[j]*Zp[4-i-j];return v;
}
int main(int argc,char**argv){
 int H=argc>1?atoi(argv[1]):20;int m=5*13*17;assert(2*H<m);
 for(int k=0;k<2;k++){
 vector<Z> cs;for(int j=0;j<15;j++){long long a,b;cin>>a>>b;cs.push_back({a,b});}
 Pre A(5,2,m,cs),B(13,5,m,cs),C(17,4,m,cs);
 long long tested=0,found=0;
 for(int za=1;za<=H;za++)for(int zb=0;zb<=H;zb++)for(int xa=-H;xa<=H;xa++)for(int xb=-H;xb<=H;xb++){
 Z z={za,zb},x={xa,xb};auto& aa=A.get(x,z);if(aa.empty())continue;auto& bb=B.get(x,z);if(bb.empty())continue;auto& cc=C.get(x,z);if(cc.empty())continue;
 for(int u:aa)for(int v:bb)for(int w:cc){
 int ya=mod(u/A.p*A.W+v/B.p*B.W+w/C.p*C.W+H,m)-H;
 int yb=mod(u%A.p*A.W+v%B.p*B.W+w%C.p*C.W+H,m)-H;
 if(ya>H||yb>H)continue;
 Z y={ya,yb};if(norm(gcdg(gcdg(x,y),z))!=1)continue;
 tested++;if(norm(E(cs,x,y,z))==0){found++;cout<<"mode "<<k+1<<" point ["<<xa<<","<<xb<<";"<<ya<<","<<yb<<";"<<za<<","<<zb<<"]\n";}
 }
 }
 cout<<"mode "<<k+1<<" affine height "<<H<<" exact checks "<<tested<<" points "<<found<<"\n";
 }
}
