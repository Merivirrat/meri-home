#include <bits/stdc++.h>
using namespace std;
constexpr int p=13,q=p*p*p;
using U=uint64_t;
struct F{
 vector<array<int,3>> dig;vector<uint16_t>A,M;vector<int> chi,sq;
 F(){
  dig.resize(q);for(int a=0;a<q;a++)dig[a]={a%p,a/p%p,a/(p*p)};
  A.resize(q*q);M.resize(q*q);chi.resize(q);sq.resize(q);
  int ch[p];fill(ch,ch+p,-1);ch[0]=0;for(int i=1;i<p;i++)ch[i*i%p]=1;
  for(int a=0;a<q;a++) {
   auto [x,y,z]=dig[a];chi[a]=ch[((x*x*x+2*y*y*y+4*z*z*z-6*x*y*z)%p+p)%p];
   for(int b=0;b<q;b++){
    auto [u,v,w]=dig[b];
    A[a*q+b]=(x+u)%p+p*((y+v)%p)+p*p*((z+w)%p);
    M[a*q+b]=(x*u+2*(y*w+z*v))%p+p*((x*v+y*u+2*z*w)%p)+p*p*((x*w+y*v+z*u)%p);
   }
  }
  for(int i=0;i<q;i++)sq[i]=mul(i,i);
 }
 inline int add(int a,int b)const{return A[a*q+b];}
 inline int mul(int a,int b)const{return M[a*q+b];}
};
struct Mask{vector<U> nz,neg;Mask(){}Mask(size_t n):nz(n),neg(n){} inline void set(size_t k,int c){if(c){nz[k/64]|=(1ULL<<(k%64));if(c<0)neg[k/64]|=(1ULL<<(k%64));}}};
int main(){
 F Fp;vector<array<int,3>> L;map<array<int,3>,int> lid;
 for(int i=0;i<p;i++)for(int j=0;j<p;j++)L.push_back({1,i,j});
 for(int i=0;i<p;i++)L.push_back({0,1,i});L.push_back({0,0,1});
 for(int i=0;i<(int)L.size();i++)lid[L[i]]=i;
 size_t n=(size_t)q*q+q+1,nw=(n+63)/64;
 vector<Mask> B(L.size(),Mask(nw));vector<Mask> W(p,Mask(nw));
 // lines on P²: (x,y,1), (1,y,0), (0,1,0)
 #pragma omp parallel for schedule(dynamic)
 for(int k=0;k<(int)L.size();k++){
  auto [l,m,r]=L[k];auto& mask=B[k];size_t idx=0;
  vector<int> u(q),v(q);for(int i=0;i<q;i++){u[i]=Fp.mul(l,i);v[i]=Fp.add(Fp.mul(m,i),r);}
  for(int x=0;x<q;x++)for(int y=0;y<q;y++)mask.set(idx++,Fp.chi[Fp.add(u[x],v[y])]);
  for(int y=0;y<q;y++)mask.set(idx++,Fp.chi[Fp.add(l,Fp.mul(m,y))]);mask.set(idx++,Fp.chi[m]);
 }
 // h=4 mod13, D=y²−18x²+(160/3)xz−15z² modulo 13.
 int a=8,be=10,c=11; // verify: −18=8, 160*inverse3=10, −15=11 mod13
 // 160/3: 160 mod13=4, inv3=9 -> 36=10
 #pragma omp parallel for schedule(dynamic)
 for(int la=0;la<p;la++){
  auto&mask=W[la];size_t idx=0;
  vector<int> xx(q),yy(q);for(int i=0;i<q;i++){xx[i]=Fp.add(Fp.mul((a-la+p)%p,Fp.sq[i]),Fp.mul(be,i));yy[i]=Fp.add(Fp.add(Fp.sq[i],Fp.mul(la,i)),c);}
  for(int x=0;x<q;x++)for(int y=0;y<q;y++){
    int C=Fp.add(y,Fp.mul(p-1,Fp.sq[x]));int D=Fp.add(xx[x],yy[y]);mask.set(idx++,Fp.chi[C]*Fp.chi[D]);
  }
  for(int y=0;y<q;y++)mask.set(idx++,Fp.chi[p-1]*Fp.chi[Fp.add((a-la+p)%p,Fp.sq[y])]);mask.set(idx++,0);
 }
 int la,s1,s2;array<int,3> l,m;
 while(cin>>la>>l[0]>>l[1]>>l[2]>>m[0]>>m[1]>>m[2]>>s1>>s2){
  auto& X=B[lid.at(l)];auto&Y=B[lid.at(m)];auto&Z=W[la];int nz=0,negative=0;
  for(size_t k=0;k<nw;k++){U mask=X.nz[k]&Y.nz[k]&Z.nz[k];nz+=__builtin_popcountll(mask);negative+=__builtin_popcountll(mask&(X.neg[k]^Y.neg[k]^Z.neg[k]));}
  cout<<la<<" "<<l[0]<<" "<<l[1]<<" "<<l[2]<<" "<<m[0]<<" "<<m[1]<<" "<<m[2]<<" "<<s1<<" "<<s2<<" "<<nz-2*negative<<"\n";
 }
}
