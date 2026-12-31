#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <tuple>
#include <unordered_map>
#include <vector>
using namespace std;
using Poly=vector<int>;
using Mat=array<array<int,3>,3>;
using C=array<int,6>;
int mod(int x,int p){x%=p;return x<0?x+p:x;}
int powm(int a,int n,int p){int z=1;while(n){if(n&1)z=z*a%p;a=a*a%p;n>>=1;}return z;}
void trim(Poly &a){while(a.size()&&a.back()==0)a.pop_back();}
Poly mul(const Poly&a,const Poly&b,int p){if(a.empty()||b.empty())return {};Poly c(a.size()+b.size()-1);for(int i=0;i<(int)a.size();i++)for(int j=0;j<(int)b.size();j++)c[i+j]=(c[i+j]+a[i]*b[j])%p;trim(c);return c;}
Poly rem(Poly a,const Poly&b,int p){int ib=powm(b.back(),p-2,p);while(a.size()>=b.size()&&!a.empty()){int k=a.size()-b.size(),t=a.back()*ib%p;for(int i=0;i<(int)b.size();i++)a[k+i]=mod(a[k+i]-t*b[i],p);trim(a);}return a;}
bool squarefree(const Poly&h,int p){Poly a=h,b(h.size()-1);for(int i=1;i<(int)h.size();i++)b[i-1]=i*h[i]%p;trim(b);while(!b.empty()){auto r=rem(a,b,p);a=b;b=r;}return a.size()==1;}
Mat mm(const Mat&a,const Mat&b,int p){Mat c{};for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)c[i][j]=(c[i][j]+a[i][k]*b[k][j])%p;return c;}
Poly normsextic(int p,int a,int v0,int v1,int v2,int u2=0){Mat A={{{0,0,mod(-a-3,p)},{1,0,mod(1-2*a,p)},{0,1,1}}},A2=mm(A,A,p),V{};for(int i=0;i<3;i++)for(int j=0;j<3;j++)V[i][j]=mod((i==j?v0:0)+v1*A[i][j]+v2*A2[i][j],p);
 Mat V2=mm(V,V,p),U=A;for(int i=0;i<3;i++)for(int j=0;j<3;j++) U[i][j]=mod(A[i][j]+u2*A2[i][j],p);Mat U2=mm(U,U,p);int d=mod(37+7*a,p);Poly M[3][3];for(int i=0;i<3;i++)for(int j=0;j<3;j++) M[i][j]={mod(U2[i][j]-d*V2[i][j],p),mod(-2*U[i][j],p),i==j?1:0};
 array<int,3> s{0,1,2};Poly h(7);do{int inv=(s[0]>s[1])+(s[0]>s[2])+(s[1]>s[2]);auto v=mul(mul(M[0][s[0]],M[1][s[1]],p),M[2][s[2]],p);for(int i=0;i<(int)v.size();i++)h[i]=mod(h[i]+(inv%2?-1:1)*v[i],p);}while(next_permutation(s.begin(),s.end()));
 assert(h[6]==1);return h;
}
int eval(const Poly&a,int x,int p){int y=0;for(int i=a.size()-1;i>=0;i--)y=(y*x+a[i])%p;return y;}
int test(int p,int a,int tr,int v0,int v1,int v2,int u2=0){
 auto h=normsextic(p,a,v0,v1,v2,u2);if(!squarefree(h,p))return 2;
 int s=0;for(int x=0;x<p;x++){int y=eval(h,x,p);if(y)s+=powm(y,(p-1)/2,p)==1?1:-1;}
 int b1=-1-s;bool plus=false,minus=false;for(int T=-2;T<=2;T++)if(b1==T*tr)plus=true;if(b1==0)minus=true;
 if(!plus&&!minus)return 0;
 Poly u{1},z=h;int e=(p-1)/2;while(e){if(e&1)u=mul(u,z,p);e>>=1;if(e)z=mul(z,z,p);}
 auto cf=[&](int x){return x<(int)u.size()?u[x]:0;};int d=mod(cf(p-1)*cf(2*p-2)-cf(p-2)*cf(2*p-1),p),t=mod(tr*tr,p);
 return ((plus&&d==t)||(minus&&d==mod(-t,p)))?1:0;
}
int main(int argc,char**argv){
 int H=argc>1?atoi(argv[1]):3, u=argc>2?atoi(argv[2]):0, w=argc>3?atoi(argv[3]):0; vector<C> cand;
 for(int x0=-H;x0<=H;x0++)for(int x1=-H;x1<=H;x1++)for(int x2=-H;x2<=H;x2++)for(int x3=-H;x3<=H;x3++)for(int x4=-H;x4<=H;x4++)for(int x5=-H;x5<=H;x5++){C c{x0,x1,x2,x3,x4,x5};int j=0;while(j<6&&c[j]==0)j++;if(j==6||c[j]<0)continue;cand.push_back(c);}
 cout<<"initial "<<H<<" "<<cand.size()<<" u2 "<<u<<" "<<w<<endl;
 ifstream in("primes.txt");int p,a,tr;
 while(in>>p>>a>>tr){unordered_map<int,int> memo;vector<C> keep;long good=0,bad=0,pass=0,deg=0;for(auto c:cand){int v0=mod(c[0]+a*c[1],p),v1=mod(c[2]+a*c[3],p),v2=mod(c[4]+a*c[5],p),id=v0+p*v1+p*p*v2;int t;auto it=memo.find(id);if(it==memo.end()){t=test(p,a,tr,v0,v1,v2,mod(u+w*a,p));memo[id]=t;}else t=it->second;
 if(t==2){deg++;keep.push_back(c);}else if(t==1){pass++;good++;keep.push_back(c);}else{good++;bad++;}}
 cout<<p<<" "<<a<<" "<<tr<<" tested "<<good<<" reject "<<bad<<" pass "<<pass<<" singular-skip "<<deg<<" remain "<<keep.size()<<" distinct "<<memo.size()<<endl;cand.swap(keep);if(cand.empty())break;
 }
 ofstream o("survivors-"+to_string(u)+"_"+to_string(w)+".txt");for(auto c:cand){for(int x:c)o<<x<<" ";o<<"\n";}
}
