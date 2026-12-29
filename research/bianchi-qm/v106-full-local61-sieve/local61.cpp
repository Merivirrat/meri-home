#include <bits/stdc++.h>
using namespace std;
constexpr int p=61,Q=p*p*p;
using Row=array<int,3>;
int mod(long long a){a%=p;return a<0?a+p:a;}
Row d(int a){return {a%p,(a/p)%p,a/(p*p)};}
int enc(long long a,long long b,long long c){return mod(a)+p*mod(b)+p*p*mod(c);}
int add(int x,int y){auto a=d(x),b=d(y);return enc(a[0]+b[0],a[1]+b[1],a[2]+b[2]);}
int neg(int x){auto a=d(x);return enc(-a[0],-a[1],-a[2]);}
int sub(int x,int y){return add(x,neg(y));}
int mul(int x,int y){
 auto a=d(x),b=d(y);long long c[5]={};for(int i=0;i<3;i++)for(int j=0;j<3;j++)c[i+j]+=a[i]*b[j];
 // alpha³ = -alpha²+14alpha-8
 for(int i=4;i>=3;i--){c[i-1]-=c[i];c[i-2]+=14*c[i];c[i-3]-=8*c[i];}
 return enc(c[0],c[1],c[2]);
}
int pw(int x,int n){int r=1;while(n){if(n&1)r=mul(r,x);x=mul(x,x);n>>=1;}return r;}
int sq(int x){return mul(x,x);}
vector<int> sig(Q),inv(Q),nm(Q),tr(Q),chi(Q);
int dv(int x,int y){if(!y)throw 0;return mul(x,inv[y]);}
int det(Row a,Row b,Row c){return add(sub(mul(a[0],sub(mul(b[1],c[2]),mul(b[2],c[1]))),mul(a[1],sub(mul(b[0],c[2]),mul(b[2],c[0])))),mul(a[2],sub(mul(b[0],c[1]),mul(b[1],c[0]))));}
int leg[p];
int normrep[p];
vector<vector<int>> bytn(p*p);
vector<int> points;
void init(){
 for(int x=0;x<p;x++)if(mod(1LL*x*x*x+x*x-14*x+8)==0)throw runtime_error("cubic reducible");
 fill(leg,leg+p,-1);leg[0]=0;for(int i=1;i<p;i++)leg[i*i%p]=1;
 // Frobenius linear map; conjugate powers computed directly for the basis.
 int ap=pw(p,p),ap2=sq(ap);
 for(int x=0;x<Q;x++){auto a=d(x);sig[x]=add(a[0],add(mul(a[1],ap),mul(a[2],ap2)));}
 for(int x=1;x<Q;x++){
   int y=sig[x],z=sig[y];assert(sig[z]==x);
   nm[x]=mul(mul(x,y),z);assert(nm[x]>0&&nm[x]<p);
   tr[x]=add(add(x,y),z);assert(tr[x]<p);
   chi[x]=leg[nm[x]];
   int ni=1;while(ni*nm[x]%p!=1)ni++;
   inv[x]=mul(mul(y,z),ni);assert(mul(x,inv[x])==1);
   if(!normrep[nm[x]])normrep[nm[x]]=x;
   if(x<=y&&x<=z)bytn[tr[x]*p+nm[x]].push_back(x);
 }
 for(int a=0;a<p;a++)for(int b=0;b<p;b++)points.push_back(enc(a,b,1));
 for(int a=0;a<p;a++)points.push_back(enc(a,1,0));
 points.push_back(1);assert(points.size()==p*p+p+1);
}
struct Data{int A,C,c1,c2;Row LA,LB;};
Data get(int A,int C){
 int A1=sig[A],A2=sig[A1],C1=sig[C],C2=sig[C1];
 Row L[6]={{1,0,0},{0,1,0},{0,0,1},{A,1,C},{1,C2,A2},{C1,A1,1}};
 for(int i=0;i<6;i++)for(int j=i+1;j<6;j++)for(int k=j+1;k<6;k++)if(!det(L[i],L[j],L[k]))throw 0;
 int dd=inv[A],e=C2,f=dv(A2,C),ap=dv(C1,A),bp=A1,cp=inv[C];
 int s=dv(sub(f,dd),sub(e,dd)),b=mul(sub(s,1),sub(1,dv(dd,f))),k=mul(s,sub(dv(bp,cp),1)),la=sub(mul(sub(s,1),sub(dv(ap,cp),1)),k);
 int a0=dv(neg(s),sub(s,b)),c0=dv(neg(b),sub(s,b)),A0=dv(neg(b),sub(s,1)),C0=dv(neg(mul(b,s)),sub(s,1)),uu=sub(mul(a0,c0),dv(mul(b,s),sub(s,b))),h=dv(sub(s,b),sub(s,1)),z=dv(sub(sub(k,c0),mul(a0,la)),2);
 if(sub(sq(z),mul(uu,la)))throw runtime_error("first tangent");
 if(add(sub(sub(k,C0),mul(A0,la)),mul(2,mul(h,z))))throw 0; // other signed component
 int delta=dv(neg(mul(mul(mul(s,sub(s,1)),f),cp)),mul(A,C));
 int c1=chi[mul(delta,mul(a0,add(a0,1)))],c2=chi[mul(delta,mul(A0,add(A0,1)))];
 if(!c1||!c2)throw 0;
 return {A,C,c1,c2,{1,p,p*p},{add(add(A,1),C),add(add(mul(A,p),sig[p]),mul(C,sig[sig[p]])),add(add(mul(A,p*p),sig[p*p]),mul(C,sig[sig[p*p]]))}};
}
long long count1(Data v){
 long long sum=0;
 for(int x:points){
   int y=add(add(mul(v.A,x),sig[x]),mul(v.C,sig[sig[x]]));
   sum+=chi[x]*chi[y];
 }
 return sum;
}
int main(){
 init();int triples=0,raw=0,good=0,wrongaxes=0,hits=0,degenerate=0;
 cout<<"P,R,T,x,A,C,c1,c2,S,t,M0,M1,M2\n";
 for(int P=1;P<p;P++)for(int R=1;R<p;R++)for(int T=0;T<p;T++){
   if(mod(1LL*(T-P)*(T-P)-4*R)||mod(1LL*(T-R)*(T-R)-4*P))continue;
   triples++;
   for(int x:bytn[T*p+P*R%p]){raw++;int A=normrep[P],C=dv(x,sig[A]);assert(nm[C]==R);
     try{auto v=get(A,C);good++;if(v.c1!=v.c2){wrongaxes++;continue;}long long S=count1(v),tt=S-p*(v.c1+v.c2);
       if(abs(tt)==45){hits++;cout<<P<<","<<R<<","<<T<<","<<x<<","<<A<<","<<C<<","<<v.c1<<","<<v.c2<<","<<S<<","<<tt<<","<<v.LB[0]<<","<<v.LB[1]<<","<<v.LB[2]<<"\n";}
     }catch(int){degenerate++;}
   }
 }
 cerr<<"tangency triples "<<triples<<" orbit representatives "<<raw<<" signed regular "<<good<<" excluded sign mismatch "<<wrongaxes<<" degenerate/other branch "<<degenerate<<" trace hits "<<hits<<"\n";
 return 0;
}
