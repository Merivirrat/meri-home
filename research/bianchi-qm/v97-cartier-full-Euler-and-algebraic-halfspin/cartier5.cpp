#include <bits/stdc++.h>
using namespace std;
constexpr int p=59, M=p*p*p*p*p, PREC=5;
struct R{
 int a=0,b=0;
 R()=default; R(__int128 x,__int128 y=0){a=(x%M+M)%M;b=(y%M+M)%M;}
 bool nz()const{return a||b;}
 R operator+(R z)const{return R(1LL*a+z.a,1LL*b+z.b);}
 R operator-(R z)const{return R(a-z.a,b-z.b);}
 R operator*(R z)const{return R((__int128)a*z.a-19*(__int128)b*z.b,(__int128)a*z.b+(__int128)b*z.a);}
 R conj()const{return R(a,-b);}
 R& operator+=(R z){return *this=*this+z;}
};
using K=pair<int,int>; using Poly=map<K,R>;
R enc(int x){return R(x%p,x/p);}
void put(Poly& A,K k,R x){if(x.nz()){A[k]+=x;if(!A[k].nz())A.erase(k);}}
Poly mult(Poly a,const Poly&b){Poly c;for(auto [ij,x]:a)for(auto [kl,y]:b)put(c,{ij.first+kl.first,ij.second+kl.second},x*y);return c;}
Poly conj(Poly a){for(auto &e:a)e.second=e.second.conj();return a;}
Poly scale(Poly a,R c){for(auto it=a.begin();it!=a.end();){it->second=it->second*c;if(!it->second.nz())it=a.erase(it);else ++it;}return a;}
void polyplus(Poly&a,const Poly&b){for(auto [k,v]:b)put(a,k,v);}
long long choose(long long n,int k){__int128 z=1;for(int i=1;i<=k;i++)z=z*(n+1-i)/i;return z%M;}
int floor_div(int x,int d){return x>=0?x/d:-((-x+d-1)/d);}
int ceil_div(int x,int d){return -floor_div(-x,d);}
struct Dense{
 int n=0, side=1;vector<R> c{R(1)};
 Dense(int n_):n(n_),side(3*n+1),c(side*side){}
 Dense()=default;
 R get(int a,int b)const {a+=n;b+=n;if(a<0||b<0||a+b>=side)return {};return c[a*side+b];}
};
map<int,Dense> powers;
Poly small(int n,bool flip){
 Poly r;auto &D=powers.at(n);
 for(int i=-n;i<=2*n;i++)for(int j=-n;j<=n-i;j++){
  R v=D.get(i,j);if(flip)v=v.conj();if(v.nz())r[{i,j}]=v;
 }return r;
}
Poly cart(const Poly& A,int n,bool flip){
 Poly T;auto &D=powers.at(n);
 for(auto [ij,c]:A){
  int a=ij.first,b=ij.second;
  for(int u=ceil_div(a-n,p);u<=floor_div(a+2*n,p);u++)
   for(int v=ceil_div(b-n,p);v<=floor_div(a+b+n-p*u,p);v++){
    R z=D.get(p*u-a,p*v-b);if(flip)z=z.conj();put(T,{u,v},c*z);
   }
 }
 return T;
}
R C(int k,int depth){
 R res; int d=(k-1)/2;
 for(int i=-d;i<=2*d;i++)for(int j=-d;j<=d-i;j++){
  array<Poly,PREC> A;A[0][{i,j}]=R(1);
  bool flip=false;
  for(int s=depth;s>=1;s--){
   long long pp=1;for(int t=1;t<s;t++)pp*=p;
   long long m=k*(pp-1)/2;
   array<Poly,PREC>B;
   for(int a=0;a<PREC;a++)for(int l=0;l<PREC-a&&l<=m;l++){
    Poly U;
    for(int r=0;r<=l;r++){
     Poly g=cart(A[a],29*k-a+59*r,flip);
     g=mult(g,small(l-r,!flip));
     polyplus(U,scale(g,R(((l-r)%2?-1:1)*choose(l,r))));
    }
    polyplus(B[l],scale(U,R(choose(m,l))));
   }
   A=std::move(B);flip=!flip;
  }
  res+=A[0][{i,j}];
 }
 return res;
}
int main(){
 Poly F={{{0,0},R(1)}};
 ifstream in;
 // Directly multiply three line polynomials, then divide by xy.
 array<array<int,3>,3> lines={{{2824,1,3378},{1,2459,3306},{617,108,1}}};
 for(auto v:lines){Poly l={{{1,0},enc(v[0])},{{0,1},enc(v[1])},{{0,0},enc(v[2])}};F=mult(F,l);}
 Poly G;for(auto [ij,v]:F)G[{ij.first-1,ij.second-1}]=v;
 set<int> wants={0,1,2,3,4};for(int k:{1,3,5,7,9})for(int a=0;a<PREC;a++)for(int r=0;r<PREC-a;r++)wants.insert(29*k-a+59*r);
 Dense D;D.c[0]=R(1);powers[0]=D;
 for(int n=1;n<=*wants.rbegin();n++){
  Dense E(n);
  // use homogeneous triangle indexing for H^n, avoid map updates.
  for(int i=0;i<D.side;i++)for(int j=0;j<D.side-i;j++){
   R v=D.c[i*D.side+j];if(!v.nz())continue;
   for(auto [ij,z]:G){
    int a=i+ij.first+1,b=j+ij.second+1;
    E.c[a*E.side+b]+=v*z;
   }
  }
  D=std::move(E);if(wants.count(n))powers[n]=D;
 }
 for(int depth:{4}){
  R S;
  for(int k:{1,3,5,7,9}){
   R r=C(k,depth);cout<<"depth "<<depth<<" k "<<k<<": "<<r.a<<" "<<r.b<<endl;
   const int coeff[]={315,-420,378,-180,35};S+=r*R(coeff[k/2]);
  }
  long long n=1;for(int i=0;i<depth;i++)n=n*p%M;n=(n-1+M)%M;
  int inv8=0;for(int j=1;j<=128;j++)if((1LL+1LL*j*M)%128==0){inv8=(1LL+1LL*j*M)/128;break;}
  S=S*R(1LL*n*n)*R(inv8);
  cout<<"depth "<<depth<<" character sum modulo "<<M<<": "<<S.a<<" "<<S.b<<endl;
 }
}
