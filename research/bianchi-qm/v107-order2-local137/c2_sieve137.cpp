#include<bits/stdc++.h>
using namespace std;constexpr int p=137,q=p*p,dd=3;
int mod(long long x){x%=p;return x<0?x+p:x;}
int enc(int a,int b){return mod(a)+p*mod(b);}
int add(int x,int y){return enc(x%p+y%p,x/p+y/p);}
int neg(int x){return enc(-(x%p),-(x/p));}
int sub(int x,int y){return add(x,neg(y));}
int mul(int x,int y){int a=x%p,b=x/p,c=y%p,d=y/p;return enc(a*c+dd*b*d,a*d+b*c);}
int sq(int x){return mul(x,x);}
int norm(int x){int a=x%p,b=x/p;return mod(a*a-dd*b*b);}
int leg[p],ivp[p],iv[q];vector<int> roots[p];int8_t chi[q];
int dv(int x,int y){if(!y)throw 0;return mul(x,iv[y]);}
using Row=array<int,3>;using Cfg=array<int,4>;
int det(Row a,Row b,Row c){return add(sub(mul(a[0],sub(mul(b[1],c[2]),mul(b[2],c[1]))),mul(a[1],sub(mul(b[0],c[2]),mul(b[2],c[0])))),mul(a[2],sub(mul(b[0],c[1]),mul(b[1],c[0]))));}
void init(){fill(leg,leg+p,-1);leg[0]=0;roots[0].push_back(0);for(int i=1;i<p;i++){leg[i*i%p]=1;roots[i*i%p].push_back(i);int j=1;while(i*j%p!=1)j++;ivp[i]=j;}assert(leg[dd]==-1);for(int x=0;x<q;x++){chi[x]=leg[norm(x)];if(x){int a=x%p,b=x/p,n=norm(x);iv[x]=enc(a*ivp[n],-b*ivp[n]);assert(mul(x,iv[x])==1);}}}
int f1(int a,int b,int c,int e){return mod(1LL*(e+1)*(e+1)*a*a+2LL*a*c*((e-1)-b*(e+1))+1LL*(b-1)*(b-1)*c*c+4LL*dd*(b*(e+1)-e));}
template<class Fun>vector<int> sol(Fun f){int C=f(0),A=mod(1LL*(f(1)+f(p-1)-2*C)*ivp[2]),B=mod(f(1)-A-C);vector<int>res;if(A){int de=mod(1LL*B*B-4LL*A*C);for(int r:roots[de])res.push_back(mod(1LL*(r-B)*ivp[mod(2*A)]));}else if(B)res.push_back(mod(-1LL*C*ivp[B]));else if(!C)for(int z=0;z<p;z++)res.push_back(z);for(int z:res)assert(!f(z));return res;}
struct Data{Row L[6];int d,e,f,ap,bp,cp,delta,c1,c2;};
Data geom(Cfg v){auto[a,b,c,e]=v;Data o;
 Row L[6]={{1,0,0},{p,p,1},{enc(a,b),enc(c,e),1},{neg(p),neg(p),1},{0,1,0},{enc(a,-b),enc(c,-e),1}};
 for(int i=0;i<6;i++)for(int j=i+1;j<6;j++)for(int k=j+1;k<6;k++)if(!det(L[i],L[j],L[k]))throw 0;
 copy(L,L+6,o.L);auto x=L[0],y=L[1],z=L[2];int den=det(x,y,z);
 auto co=[&](Row r){return Row{dv(det(r,y,z),den),dv(det(x,r,z),den),dv(det(x,y,r),den)};};
 auto D=co(L[3]),E=co(L[4]),F=co(L[5]);
 int d=dv(E[0],D[0]),e0=dv(E[1],D[1]),f=dv(E[2],D[2]),ap=dv(F[0],D[0]),bp=dv(F[1],D[1]),cp=dv(F[2],D[2]);
 int P=mul(bp,f),R=mul(ap,e0),Q=mul(cp,d),T=add(add(mul(bp,d),mul(ap,f)),mul(cp,e0));
 if(sub(sq(sub(T,P)),mul(4,mul(Q,R)))||sub(sq(sub(T,R)),mul(4,mul(P,Q))))throw runtime_error("incorrect tangency");
 int s=dv(sub(f,d),sub(e0,d)),bb=mul(sub(s,1),sub(1,dv(d,f))),k=mul(s,sub(dv(bp,cp),1)),la=sub(mul(sub(s,1),sub(dv(ap,cp),1)),k);
 int a0=dv(neg(s),sub(s,bb)),c0=dv(neg(bb),sub(s,bb)),A0=dv(neg(bb),sub(s,1)),C0=dv(neg(mul(bb,s)),sub(s,1)),u=sub(mul(a0,c0),dv(mul(bb,s),sub(s,bb))),h=dv(sub(s,bb),sub(s,1)),zz=dv(sub(sub(k,c0),mul(a0,la)),2);
 if(sub(sq(zz),mul(u,la)))throw runtime_error("incorrect signed first");
 if(add(sub(sub(k,C0),mul(A0,la)),mul(2,mul(h,zz))))throw 0;
 int delta=dv(neg(mul(mul(mul(s,sub(s,1)),f),cp)),mul(mul(D[0],D[1]),D[2]));
 o.d=d;o.e=e0;o.f=f;o.ap=ap;o.bp=bp;o.cp=cp;
 o.delta=dv(1,mul(mul(D[0],D[1]),D[2])); // coordinate scalar before standard transformation
 o.c1=chi[mul(delta,mul(a0,add(a0,1)))];o.c2=chi[mul(delta,mul(A0,add(A0,1)))];if(!o.c1||!o.c2)throw 0;
 return o;
}
long long count1(Cfg r){
 // all Fp-projective points with XY nonzero. W=1 then W=0; if X or Y zero branch product zero
 auto[a,b,c,e]=r;long long S=0;
 for(int x=1;x<p;x++)for(int y=1;y<p;y++){
  int n1=mod(1-1LL*dd*(x+y)*(x+y));
  int k=mod(a*x+c*y+1),l=mod(b*x+e*y),n2=mod(1LL*k*k-1LL*dd*l*l);
  S+=leg[x]*leg[y]*leg[n1]*leg[n2];
 }
 // infinity Y=1 and X!=0; Y=0 is branch
 for(int x=1;x<p;x++){
  int n1=mod(-1LL*dd*(x+1)*(x+1)),k=mod(a*x+c),l=mod(b*x+e),n2=mod(1LL*k*k-1LL*dd*l*l);
  S+=leg[x]*leg[n1]*leg[n2];
 }
 return S;
}
int main(){init();set<Cfg> configs;
 for(int e=1;e<p;e++)for(int c=0;c<p;c++){
   for(int a:sol([&](int a){return f1(a,e,c,e);}))configs.insert({a,e,c,e});
   if(c){
    auto av=[&](int b){return mod(1LL*dd*(b*e+1)*ivp[c]);};
    for(int b:sol([&](int b){return f1(av(b),b,c,e);}))if(b)configs.insert({av(b),b,c,e});
   }else{
    int b=mod(-ivp[e]);for(int a:sol([&](int a){return f1(a,b,0,e);}))configs.insert({a,b,0,e});
   }
 }
 int good=0,pairplus=0,hits=0;
 cout<<"u0,u1,v0,v1,S,trace_p_possible,d,e,f,ap,bp,cp,delta\n";
 for(auto v:configs){try{auto o=geom(v);good++;if(o.c1!=1||o.c2!=1)continue;pairplus++;long long S=count1(v);vector<int>t;for(int eps:{-2,0,2})if(abs(S-p*eps)==256)t.push_back(S-p*eps);if(t.empty())continue;hits++;cout<<v[0]<<","<<v[1]<<","<<v[2]<<","<<v[3]<<","<<S<<","<<t[0]<<","<<o.d<<","<<o.e<<","<<o.f<<","<<o.ap<<","<<o.bp<<","<<o.cp<<","<<o.delta<<"\n";
 }catch(int){}}
 cerr<<"solutions "<<configs.size()<<" signed regular "<<good<<" both split over Fp² "<<pairplus<<" necessary trace hits "<<hits<<"\n";
 return 0;
}
