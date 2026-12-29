#include <bits/stdc++.h>
using namespace std;
int P,Q,D; vector<int> mt,at,ne,iv,chi;
int mod(int a){a%=P;return a<0?a+P:a;}int ad(int a,int b){return at[a*Q+b];}int mu(int a,int b){return mt[a*Q+b];}int su(int a,int b){return ad(a,ne[b]);}
using K=array<int,3>;
K k(int a=0,int b=0,int c=0){return {a,b,c};}K add(K a,K b){return {ad(a[0],b[0]),ad(a[1],b[1]),ad(a[2],b[2])};}K neg(K a){return {ne[a[0]],ne[a[1]],ne[a[2]]};}K sub(K a,K b){return add(a,neg(b));}K sc(K a,int b){return {mu(a[0],b),mu(a[1],b),mu(a[2],b)};}K mul(K a,K b){int c[5]={};for(int i=0;i<3;i++)for(int j=0;j<3;j++)c[i+j]=ad(c[i+j],mu(a[i],b[j]));for(int i=4;i>=3;i--){int x=c[i];c[i-1]=su(c[i-1],x);c[i-2]=ad(c[i-2],mu(mod(14),x));c[i-3]=su(c[i-3],mu(mod(8),x));}return {c[0],c[1],c[2]};}
K betaR, beta2;
K sig(K x){return add(k(x[0]),add(sc(betaR,x[1]),sc(beta2,x[2])));}
int norm(K x){K y=mul(x,mul(sig(x),sig(sig(x))));if(y[1]||y[2])throw runtime_error("norm");return y[0];}
K inverse(K x){int n=norm(x);if(!n)throw "zero";return sc(mul(sig(x),sig(sig(x))),iv[n]);}K dv(K a,K b){return mul(a,inverse(b));}K sq(K a){return mul(a,a);}K cb(K a){return mul(a,sq(a));}
K det(array<K,3>a,array<K,3>b,array<K,3>c){return add(sub(mul(a[0],sub(mul(b[1],c[2]),mul(b[2],c[1]))),mul(a[1],sub(mul(b[0],c[2]),mul(b[2],c[0])))),mul(a[2],sub(mul(b[0],c[1]),mul(b[1],c[0]))));}
void init(int p){
 P=p;Q=p*p;D=mod(-19);mt.resize(Q*Q);at.resize(Q*Q);ne.resize(Q);iv.resize(Q);chi.assign(Q,-1);chi[0]=0;
 vector<int> inv(P,0);for(int i=1;i<P;i++)for(int j=1;j<P;j++)if(i*j%P==1){inv[i]=j;break;}
 for(int a=0;a<Q;a++){int x=a%P,y=a/P;ne[a]=mod(-x)+P*mod(-y);int n=mod(x*x-D*y*y);if(n)iv[a]=mod(x*inv[n])+P*mod(-y*inv[n]);for(int b=0;b<Q;b++){int u=b%P,v=b/P;mt[a*Q+b]=mod(x*u+D*y*v)+P*mod(x*v+y*u);at[a*Q+b]=(x+u)%P+P*((y+v)%P);}}
 for(int i=1;i<Q;i++)chi[mu(i,i)]=1;
 if(chi[P]==0)throw runtime_error("field");
 betaR=k(mod(-5),inv[2],inv[2]);beta2=mul(betaR,betaR);if(sig(sig(sig(k(0,1))))!=k(0,1))throw runtime_error("sigma");
}
// Store norm homogeneous cubic as coefficients in total degree 3 monomial ordering
vector<array<int,3>> mons;int idx[4][4];
vector<int> normpoly(array<K,3> a){
 vector<int> co(mons.size());auto b=a,c=a;for(int i=0;i<3;i++){b[i]=sig(a[i]);c[i]=sig(b[i]);}
 vector<K> z(mons.size(),k());
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int t=0;t<3;t++){int m[3]={};m[i]++;m[j]++;m[t]++;int ix=idx[m[0]][m[1]];z[ix]=add(z[ix],mul(mul(a[i],b[j]),c[t]));}
 for(int i=0;i<(int)z.size();i++){if(z[i][1]||z[i][2])throw runtime_error("not scalar");co[i]=z[i][0];}return co;
}
struct Pt{vector<int> mon;int8_t xchi;K X,Y,Z;};
int directNorm(K v){int a=v[0],b=v[1],c=v[2];int a2=mu(a,a),b2=mu(b,b),c2=mu(c,c);int t=0;auto term=[&](int co,int v){t=ad(t,mu(mod(co),v));};term(1,mu(a2,a));term(-1,mu(a2,b));term(29,mu(a2,c));term(-14,mu(a,b2));term(38,mu(a,mu(b,c)));term(180,mu(a,c2));term(-8,mu(b2,b));term(8,mu(b2,c));term(112,mu(b,c2));term(64,mu(c2,c));return t;}
vector<Pt> pts;
void initpoints(){
 memset(idx,-1,sizeof(idx));for(int i=0;i<=3;i++)for(int j=0;j<=3-i;j++){idx[i][j]=mons.size();mons.push_back({i,j,3-i-j});}
 auto nx=normpoly({k(1),k(0,1),k(0,0,1)});
 auto point=[&](int a,int b,int c){int x[4]={1,a,mu(a,a),mu(a,mu(a,a))},y[4]={1,b,mu(b,b),mu(b,mu(b,b))},z[4]={1,c,mu(c,c),mu(c,mu(c,c))};Pt r;int r0=0;for(int i=0;i<(int)mons.size();i++){auto m=mons[i];int t=mu(mu(x[m[0]],y[m[1]]),z[m[2]]);r.mon.push_back(t);r0=ad(r0,mu(nx[i],t));}r.X=k(a,b,c);r.Y=sig(r.X);r.Z=sig(r.Y);if(directNorm(r.X)!=r0)throw runtime_error("norm disagreement");r.xchi=chi[r0];if(r.xchi)pts.push_back(move(r));};
 for(int a=0;a<Q;a++)for(int b=0;b<Q;b++)point(a,b,1);
 for(int a=0;a<Q;a++)point(a,1,0);point(1,0,0);
}
vector<int> gen(K A,K C){array<K,3> a={k(1),k(0,1),k(0,0,1)},m;for(int i=0;i<3;i++)m[i]=add(add(mul(A,a[i]),sig(a[i])),mul(C,sig(sig(a[i]))));return normpoly(m);}
int targettrace(){
 vector<array<int,2>> coeff={{1434672,618192},{-4424544,1096416},{-6065280,-622080},{600480,-846720},{1162080,-15120},{45126,42786},{-12657,973}};
 vector<int> c;for(auto a:coeff)c.push_back(mod(2*a[0])+P*mod(2*a[1]));long long S=0;for(int x=0;x<Q;x++){int y=0;for(int i=6;i>=0;i--)y=ad(mu(y,x),c[i]);S+=chi[y];}long long pts=Q+S+1+chi[c[6]];
 int t=(Q+1-pts)/2;assert(Q+1-pts==2*t);cerr<<"target C points="<<pts<<" a="<<t<<" square="<<t*t<<"\n";return t*t;
}
int main(int argc,char**argv){
 int p=argc>1?atoi(argv[1]):13;init(p);initpoints();int target=targettrace();
 K al=k(0,1),v0=dv(add(add(sc(al,mod(21)),sc(betaR,3)),k(8%P)),k(mod(43)));
 K w=sub(sig(v0),sig(sig(v0)));
 int good=0,bad=0,pass=0;map<long long,int> hist;
 cout<<"q,t,conic1,conic2\n";
 for(int q=0;q<=Q;q++)try{
  K v=q==Q ? neg(v0) : dv(add(sc(v0,su(1,mu(3,mu(q,q)))),sc(w,mu(2,q))),k(ad(1,mu(3,mu(q,q)))));
  int n=norm(v),tt=mu(n,iv[3]);if(!tt)throw "zero";int l=mu(su(mod(12),mu(3,mu(tt,tt))),iv[mu(tt,mu(tt,tt))]);
  K x=add(k(4),sc(add(k(tt),v),l)),A=sq(dv(sub(k(3),v),v)),C=dv(x,sig(A));
  K Z=k(),I=k(1);array<K,3> L[6]={{I,Z,Z},{Z,I,Z},{Z,Z,I},{A,I,C},{I,sig(sig(C)),sig(sig(A))},{sig(C),sig(A),I}};
  for(int i=0;i<6;i++)for(int j=i+1;j<6;j++)for(int k=j+1;k<6;k++)if(det(L[i],L[j],L[k])==Z)throw "triple";
  K d=inverse(A),e=sig(sig(C)),f=dv(sig(sig(A)),C),ap=dv(sig(C),A),bp=sig(A),cp=inverse(C);
  K s=dv(sub(f,d),sub(e,d)),b=mul(sub(s,I),sub(I,dv(d,f))),kk=mul(s,sub(dv(bp,cp),I)),la=sub(mul(sub(s,I),sub(dv(ap,cp),I)),kk);
  K a0=dv(neg(s),sub(s,b)),c0=dv(neg(b),sub(s,b)),A0=dv(neg(b),sub(s,I)),C0=dv(neg(mul(b,s)),sub(s,I)),u=sub(mul(a0,c0),dv(mul(b,s),sub(s,b))),h=dv(sub(s,b),sub(s,I)),z=sc(sub(sub(kk,c0),mul(a0,la)),iv[2]);
  if(sub(sq(z),mul(u,la))!=Z||add(sub(sub(kk,C0),mul(A0,la)),sc(mul(h,z),2))!=Z)throw runtime_error("signed");
  K delta=dv(neg(mul(mul(mul(s,sub(s,I)),f),cp)),mul(A,C));
  int c1=chi[norm(mul(delta,mul(a0,add(a0,I))))],c2=chi[norm(mul(delta,mul(A0,add(A0,I))))];if(!c1||!c2)throw "conic";
  long long sum=0;for(auto &pt:pts){K M=add(add(mul(A,pt.X),pt.Y),mul(C,pt.Z));int acc=directNorm(M);sum+=pt.xchi*chi[acc];}
  long long trace=sum-Q*(c1+c2);if(q==Q)cerr<<"infinity S="<<sum<<" trace="<<trace<<"\n";hist[trace]++;good++;if(trace==target||trace==-target){cout<<q<<","<<trace<<","<<c1<<","<<c2<<"\n";pass++;}
 }catch(const char* msg){bad++;cerr<<"bad q="<<q<<" reason="<<msg<<"\n";}
 cerr<<"p="<<P<<" good="<<good<<" bad="<<bad<<" pass="<<pass<<"\n";
 for(auto [v,c]:hist)cerr<<v<<":"<<c<<" ";cerr<<"\n";
}
