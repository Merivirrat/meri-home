#include <iostream>
#include <vector>
#include <cstdint>
#include <array>
#include <set>
using namespace std;
struct Field{
 int p=7,f,q;vector<int> irr;vector<array<int,4>> dig;vector<uint16_t>A,M;vector<int> sq,chi;
 Field(int F,vector<int> P):f(F),irr(P){
  q=1;for(int i=0;i<f;i++)q*=p;dig.resize(q);
  for(int i=0;i<q;i++){int j=i;for(int k=0;k<f;k++){dig[i][k]=j%p;j/=p;}}
  A.resize(q*q);M.resize(q*q);sq.resize(q);chi.assign(q,-1);chi[0]=0;
  for(int a=0;a<q;a++)for(int b=0;b<q;b++){
   int x=0,r=1;for(int k=0;k<f;k++){x+=((dig[a][k]+dig[b][k])%p)*r;r*=p;}A[a*q+b]=x;
   int z[7]={};for(int j=0;j<f;j++)for(int k=0;k<f;k++)z[j+k]+=dig[a][j]*dig[b][k];
   for(int j=2*f-2;j>=f;j--){int u=z[j]%p;for(int k=0;k<f;k++)z[j-f+k]-=u*irr[k];}
   x=0;r=1;for(int j=0;j<f;j++){x+=(z[j]%p+p)%p*r;r*=p;}M[a*q+b]=x;
  }
  for(int a=0;a<q;a++){sq[a]=mul(a,a);if(a)chi[sq[a]]=1;}
 }
 inline int add(int a,int b){return A[a*q+b];}
 inline int mul(int a,int b){return M[a*q+b];}
 inline int c(int a){return (a%p+p)%p;}
 long long count(const vector<int>&D,const vector<int>&L,const vector<int>&N){
  long long s=0;
  vector<int> xx(q),yy(q),xxL(q),yyL(q),xxN(q),yyN(q);
  for(int x=0;x<q;x++){
   xx[x]=add(mul(c(D[0]),sq[x]),mul(c(D[2]),x));yy[x]=add(add(mul(c(D[3]),sq[x]),mul(c(D[4]),x)),c(D[5]));
   xxL[x]=mul(c(L[0]),x);yyL[x]=add(mul(c(L[1]),x),c(L[2]));xxN[x]=mul(c(N[0]),x);yyN[x]=add(mul(c(N[1]),x),c(N[2]));
  }
  for(int x=0;x<q;x++)for(int y=0;y<q;y++){
   int c1=add(y,mul(c(-1),sq[x])); // C= y*z-x^2, z=1
   if(!chi[c1])continue;
   int d=add(add(xx[x],yy[y]),mul(c(D[1]),mul(x,y)));
   int l=add(xxL[x],yyL[y]),n=add(xxN[x],yyN[y]);
   s+=chi[c1]*chi[d]*chi[l]*chi[n];
  }
  // z=0: C=-x²; point x=0 contributes zero
  for(int y=0;y<q;y++){
   int d=add(add(c(D[0]),mul(c(D[1]),y)),mul(c(D[3]),sq[y]));
   int l=add(c(L[0]),mul(c(L[1]),y)),n=add(c(N[0]),mul(c(N[1]),y));
   s+=chi[c(-1)]*chi[d]*chi[l]*chi[n];
  }
  return s;
 }
};
int main(){
 Field f1(1,{1}),f2(2,{1,0}),f3(3,{1,0,1}),f4(4,{1,0,0,1});
 int id;vector<int>D(6),L(3),N(3);set<array<long long,3>> seen;int n4=0;
 while(cin>>id){
  for(auto &i:D)cin>>i;for(auto&i:L)cin>>i;for(auto&i:N)cin>>i;
  long long a=f1.count(D,L,N),b=f2.count(D,L,N),c=f3.count(D,L,N);
  if(seen.insert({a,b,c}).second){long long d=f4.count(D,L,N);cout<<id<<" "<<a<<" "<<b<<" "<<c<<" "<<d<<endl;if(++n4==40)break;}
 }
}
