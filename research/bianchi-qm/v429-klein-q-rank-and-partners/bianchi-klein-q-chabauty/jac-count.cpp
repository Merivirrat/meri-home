// Exact counts on the two plane quartics over F_{p^m}, m=1,2,3.
#include <vector>
#include <array>
#include <iostream>
#include <numeric>
#include <cassert>
#include <cstdint>
#include <cstdlib>
using namespace std;
int mod(int a,int p){a%=p;return a<0?a+p:a;}
struct FF {
 int p,d,q; vector<int> f; vector<array<int,3>> dec; vector<uint16_t> ad,mu;
 FF(int p_,int d_):p(p_),d(d_),q(1){
  for(int i=0;i<d;i++)q*=p;
  if(d>1){
   for(int n=1;n<q;n++){
    vector<int> a(d);int t=n;for(auto&c:a){c=t%p;t/=p;}
    bool ok=true;for(int r=0;r<p;r++){int u=1;for(int j=d-1;j>=0;j--)u=(u*r+a[j])%p;if(!u){ok=false;break;}}
    if(ok){f=a;break;}
   }assert(f.size()==(size_t)d);
  }else f={0};
  dec.resize(q);for(int a=0;a<q;a++){int t=a;for(int j=0;j<d;j++){dec[a][j]=t%p;t/=p;}}
  ad.resize(size_t(q)*q);mu.resize(size_t(q)*q);
  for(int a=0;a<q;a++)for(int b=0;b<=a;b++){
   int t=0,pp=1;for(int j=0;j<d;j++){t+=((dec[a][j]+dec[b][j])%p)*pp;pp*=p;}
   ad[size_t(a)*q+b]=ad[size_t(b)*q+a]=t;
   int w[5]={};for(int i=0;i<d;i++)for(int j=0;j<d;j++)w[i+j]+=dec[a][i]*dec[b][j];
   for(int j=2*d-2;j>=d;j--){int z=mod(w[j],p);for(int k=0;k<d;k++)w[j-d+k]-=z*f[k];}
   t=0;pp=1;for(int j=0;j<d;j++){t+=mod(w[j],p)*pp;pp*=p;}
   mu[size_t(a)*q+b]=mu[size_t(b)*q+a]=t;
  }
 }
 int add(int a,int b)const{return ad[size_t(a)*q+b];}
 int mul(int a,int b)const{return mu[size_t(a)*q+b];}
};
long long count(const FF& A, const vector<int>& co){
 int p=A.p,q=A.q; long long n=0;
 // co order: a=0..4, b=0..4-a.
 for(int x=0;x<q;x++){
  int powx[5]={1};for(int a=1;a<5;a++)powx[a]=A.mul(powx[a-1],x);
  int h[5]={};int idx=0;
  for(int a=0;a<=4;a++)for(int b=0;b<=4-a;b++){h[b]=A.add(h[b],A.mul(co[idx++],powx[a]));}
  for(int y=0;y<q;y++){
   int v=h[4];for(int b=3;b>=0;b--)v=A.add(A.mul(v,y),h[b]);if(v==0)n++;
  }
  int v=0;idx=0;
  for(int a=0;a<=4;a++)for(int b=0;b<=4-a;b++){if(a+b==4)v=A.add(v,A.mul(co[idx],powx[a]));idx++;}
  if(v==0)n++;
 }
 if(co.back()==0)n++; // [1:0:0]
 return n;
}
int main(){
 int p;while(cin>>p){
  vector<int> co[2];for(int k=0;k<2;k++){co[k].resize(15);for(auto&a:co[k])cin>>a;}
  long long N[2][3];
  for(int m=1;m<=3;m++){FF F(p,m);cout<<"p "<<p<<" m "<<m<<" field";for(int c:F.f)cout<<" "<<c;cout<<" monic\n";for(int k=0;k<2;k++)N[k][m-1]=count(F,co[k]);}
  for(int k=0;k<2;k++){
   long long a=p+1-N[k][0],b=p*p+1-N[k][1],c=p*p*p+1-N[k][2];
   assert((a*a-b)%2==0 && (a*a*a-3*a*b+2*c)%6==0);
   long long e2=(a*a-b)/2,e3=(a*a*a-3*a*b+2*c)/6;
   long long NJ=1LL*p*p*p+1-a*(1LL*p*p+1)+e2*(p+1)-e3;
   cout<<"orient "<<k+1<<" p "<<p<<" #C "<<N[k][0]<<" "<<N[k][1]<<" "<<N[k][2]<<" e "<<a<<" "<<e2<<" "<<e3<<" #J "<<NJ<<"\n";
  }
 }
}
