// Independent direct enumeration of Gaussian quartic points in F_{p^m}.
// No polynomial root finder: vectorized multiplication table and all affine points.
#include <iostream>
#include <vector>
#include <array>
#include <cassert>
using namespace std;
struct FF{
 int p,m,q; vector<array<int,3>> d;vector<int> add, mul;array<int,3> r;
 FF(int P,int M):p(P),m(M),q(1),r{0,0,0}{
 for(int j=0;j<m;j++)q*=p;
 if(m==2){int a=1;while(true){bool ok=true;for(int x=0;x<p;x++)if((x*x+a)%p==0)ok=false;if(ok)break;a++;}r[0]=((p-a)%p);}
 if(m==3){int a=1,b=0;bool got=false;for(a=1;a<p&&!got;a++)for(b=0;b<p;b++){bool ok=true;for(int x=0;x<p;x++)if((x*x*x+b*x+a)%p==0)ok=false;if(ok){r[0]=(p-a)%p;r[1]=(p-b)%p;got=true;break;}}assert(got);}
 d.resize(q);for(int x=0;x<q;x++){int a=x;for(int j=0;j<m;j++){d[x][j]=a%p;a/=p;}}
 add.resize(q*q);mul.resize(q*q);
 for(int x=0;x<q;x++)for(int y=0;y<q;y++){
  int a=0,b=1;for(int j=0;j<m;j++){a+=((d[x][j]+d[y][j])%p)*b;b*=p;}add[x*q+y]=a;
  int A[5]={};for(int j=0;j<m;j++)for(int k=0;k<m;k++)A[j+k]=(A[j+k]+d[x][j]*d[y][k])%p;
  for(int j=2*m-2;j>=m;j--)for(int k=0;k<m;k++)A[j-m+k]=(A[j-m+k]+A[j]*r[k])%p;
  a=0;b=1;for(int j=0;j<m;j++){a+=A[j]*b;b*=p;}mul[x*q+y]=a;
 }
 }
 int s(int a,int b){return add[a*q+b];}int t(int a,int b){return mul[a*q+b];}
 int mod(int a){return (a%p+p)%p;}
};
int main(){
 for(int p:{5,13})for(int i=0;i<p;i++)if((i*i+1)%p==0){
  cout<<p<<" i="<<i<<" point counts";
  for(int m=1;m<=3;m++){
   FF F(p,m);int a=-2-i,b=-1-i;int cc[]={a,7*b,3,-3*a*a,-6*b,-5*a*b,2,3*a,2*a*a,-4*b*b};for(int &x:cc)x=F.mod(x);
   int N=0;auto calc=[&](int X,int Y,int Z){
    int x2=F.t(X,X),x3=F.t(x2,X),x4=F.t(x2,x2),y2=F.t(Y,Y),y3=F.t(y2,Y),z2=F.t(Z,Z),z3=F.t(z2,Z),z4=F.t(z2,z2);
    int mon[]={x4,F.t(x3,Z),F.t(x2,y2),F.t(x2,z2),F.t(F.t(X,Y),z2),F.t(X,z3),F.t(y3,Z),F.t(y2,z2),F.t(Y,z3),z4};
    int v=0;for(int k=0;k<10;k++)v=F.s(v,F.t(cc[k],mon[k]));return v==0;
   };
   for(int x=0;x<F.q;x++)for(int y=0;y<F.q;y++)N+=calc(x,y,1);
   for(int x=0;x<F.q;x++)N+=calc(x,1,0);
   N+=calc(1,0,0);cout<<" "<<N;
  }
  cout<<endl;
 }
}
