#define main previous_main
#include "base13.cpp"
#undef main
int id(K a){return a[0]+13*a[1]+169*a[2];}
K dec(int x){return k(x%13,x/13%13,x/169);}
int main(){
 init(13);const int R=2197;
 vector<int> addT(R*R),mulT(R*R),chi3(R,-1);chi3[0]=0;
 for(int i=0;i<R;i++){if(i)chi3[id(sq(dec(i)))]=1;for(int j=0;j<R;j++){addT[i*R+j]=id(add(dec(i),dec(j)));mulT[i*R+j]=id(mul(dec(i),dec(j)));}}
 auto A=[&](int x,int y){return addT[x*R+y];};auto M=[&](int x,int y){return mulT[x*R+y];};
 ifstream f("matches13.csv");string l;getline(f,l);
 while(getline(f,l)){
  replace(l.begin(),l.end(),',',' ');istringstream in(l);int xi,H,t,c1,c2,o;K x,a,c;in>>xi>>x[0]>>x[1]>>x[2]>>a[0]>>a[1]>>a[2]>>c[0]>>c[1]>>c[2]>>H>>t>>c1>>c2>>o;
  if(xi>=P||*max_element(x.begin(),x.end())>=P)continue;
  int a0=id(a),a1=id(sig(a)),a2=id(sig(sig(a))),c0=id(c),c1v=id(sig(c)),c2v=id(sig(sig(c)));long long S=0;
  vector<int> u0(R),u1(R);for(int u=0;u<R;u++){u0[u]=M(a0,u);u1[u]=M(c1v,u);}
  for(int v=1;v<R;v++){int m0=A(v,c0),m1=A(M(c2v,v),a2),m2=A(M(a1,v),1);long long row=0;for(int u=1;u<R;u++)row+=chi3[u]*chi3[A(u0[u],m0)]*chi3[A(u,m1)]*chi3[A(u1[u],m2)];S+=chi3[v]*row;}
  int t3=S+2*R,e3=(t3+11*121)/3; // Newton with t1=-11 and e2=0: t3=t1*t2+3e3
  int sign=e3/(-11*169);assert(e3==sign*(-11*169)&&abs(sign)==1);
  // polynomial of Frobenius over F13: T^4+11T^3-e3*T+sign*13^4
  // F169 second coefficient = e2^2-2e1e3+2e4.
  long long e2sq=22LL*e3+2LL*sign*28561;
  cout<<xi<<","<<S<<","<<t3<<","<<e3<<","<<sign<<","<<e2sq<<"\n";
 }
}
