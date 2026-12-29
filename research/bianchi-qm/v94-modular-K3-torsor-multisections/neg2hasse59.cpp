#ifndef SHIFT
#define SHIFT 0
#endif
#include <bits/stdc++.h>
using namespace std;
constexpr int p=59,Q=p*p,N=29,D=40;
using U=uint16_t;
vector<U> mt(Q*Q),at(Q*Q),ne(Q),iv(Q);
int mod(int x){x%=p;return x<0?x+p:x;}
int ad(int a,int b){return at[a*Q+b];}
int mu(int a,int b){return mt[a*Q+b];}
int su(int a,int b){return ad(a,ne[b]);}
int dv(int a,int b){if(!b)throw "zero";return mu(a,iv[b]);}
int sq(int a){return mu(a,a);}
int cb(int a){return mu(a,sq(a));}
int norm(int a){return mod((a%p)*(a%p)-D*(a/p)*(a/p));}
struct Mono {int i,j,k,m;};
vector<Mono> mon;
vector<array<U,3>> triples;
void init(){
 int inv[p]={};for(int i=1;i<p;i++)for(int j=1;j<p;j++)if(i*j%p==1){inv[i]=j;break;}
 for(int a=0;a<Q;a++){int x=a%p,y=a/p;ne[a]=mod(-x)+p*mod(-y);int n=norm(a);if(n)iv[a]=mod(x*inv[n])+p*mod(-y*inv[n]);for(int b=0;b<Q;b++){int u=b%p,v=b/p;mt[a*Q+b]=mod(x*u+D*y*v)+p*mod(x*v+y*u);at[a*Q+b]=(x+u)%p+p*((y+v)%p);}}
 int fact[N+1];fact[0]=1;for(int i=1;i<=N;i++)fact[i]=fact[i-1]*i%p;
 int index[N+1][N+1];memset(index,-1,sizeof(index));
 for(int i=0;i<=N;i++)for(int j=0;j<=N-i;j++){int k=N-i-j;int m=fact[N]*inv[fact[i]]%p*inv[fact[j]]%p*inv[fact[k]]%p;index[i][j]=mon.size();mon.push_back({i,j,k,m});}
 for(int a=0;a<(int)mon.size();a++)for(int b=0;b<(int)mon.size();b++){int i=N-mon[a].i-mon[b].i,j=N-mon[a].j-mon[b].j;if(i>=0&&j>=0&&i+j<=N)triples.push_back({(U)a,(U)b,(U)index[i][j]});}
}
vector<U> coeff(int a,int b,int c){int x[N+1],y[N+1],z[N+1];x[0]=y[0]=z[0]=1;for(int i=1;i<=N;i++){x[i]=mu(x[i-1],a);y[i]=mu(y[i-1],b);z[i]=mu(z[i-1],c);}vector<U> out;for(auto m:mon)out.push_back(mu(m.m,mu(x[m.i],mu(y[m.j],z[m.k]))));return out;}
using Row=array<int,3>;
int det(Row a,Row b,Row c){return ad(su(mu(a[0],su(mu(b[1],c[2]),mu(b[2],c[1]))),mu(a[1],su(mu(b[0],c[2]),mu(b[2],c[0])))),mu(a[2],su(mu(b[0],c[1]),mu(b[1],c[0]))));}
struct Data {Row a,c;array<int,6> par;};
Data get(int q){
 Row v0={9,29,21},v,x,a,c;
 int d=ad(1,mu(3,sq(q)));for(int i=0;i<3;i++)v[i]=dv(ad(mu(su(1,mu(3,sq(q))),v0[i]),mu(mu(2,q),su(v0[(i+1)%3],v0[(i+2)%3]))),d);
 int n=mu(v[0],mu(v[1],v[2])),t=dv(n,3),l=dv(su(12,mu(3,sq(t))),cb(t));
 for(int i=0;i<3;i++){x[i]=ad(4,mu(l,ad(t,v[i])));a[i]=sq(dv(su(3,v[i]),v[i]));}
 int xi=dv(18,n),ss=ad(sq(xi),3),nn=sq(su(sq(xi),1)),e0=ne[sq(su(xi,1))],e1=ne[sq(ad(xi,1))],e2=ne[dv(nn,4)],dd2=mu(su(e2,e0),su(e2,e1));
 Row xn,xx;
 for(int i=0;i<3;i++){
   int X=dv(ne[nn],x[(i+1)%3]),Y=dv(mu(nn,x[i]),x[(i+1)%3]),yy=ad(Y,dv(ad(mu(ss,X),nn),2));
   int a2=dv(sq(ss),4),a4=dv(mu(ss,nn),2),ll=dv(ad(ad(mu(3,sq(X)),mu(mu(2,a2),X)),a4),mu(2,yy));
   int Xn=su(su(sq(ll),a2),mu(2,X)),yn=su(yy,mu(ll,su(X,Xn))),Yn=su(yn,dv(ad(mu(ss,Xn),nn),2));xx[i]=ne[dv(Yn,Xn)];
 }
 x=xx;
 int es[3]={e0,e1,e2};int iShift=SHIFT; e2=es[iShift];dd2=mu(su(e2,es[(iShift+1)%3]),su(e2,es[(iShift+2)%3]));
 Row dummy;

 for(int i=0;i<3;i++){
   int X=dv(ne[nn],x[(i+1)%3]),Y=dv(mu(nn,x[i]),x[(i+1)%3]);
   int yy=ad(Y,dv(ad(mu(ss,X),nn),2)),z=su(X,e2),Xn=ad(e2,dv(dd2,z));
   int yn=ne[dv(mu(yy,dd2),sq(z))],Yn=su(yn,dv(ad(mu(ss,Xn),nn),2));xn[i]=ne[dv(Yn,Xn)];
 }
 if(ad(ad(xn[0],xn[1]),xn[2])!=ss||mu(mu(xn[0],xn[1]),xn[2])!=nn)throw runtime_error("translate");
 x=xn;
 for(int i=0;i<3;i++)c[i]=dv(x[i],a[(i+1)%3]);
 Row L[6]={{1,0,0},{0,1,0},{0,0,1},{a[0],1,c[0]},{1,c[2],a[2]},{c[1],a[1],1}};
 for(int i=0;i<6;i++)for(int j=i+1;j<6;j++)for(int k=j+1;k<6;k++)if(!det(L[i],L[j],L[k]))throw "triple";
 if(!a[0]||!c[0])throw "zero";
 int dd=iv[a[0]],e=c[2],f=dv(a[2],c[0]),ap=dv(c[1],a[0]),bp=a[1],cp=iv[c[0]];
 int s=dv(su(f,dd),su(e,dd)),b=mu(su(s,1),su(1,dv(dd,f))),k=mu(s,su(dv(bp,cp),1)),la=su(mu(su(s,1),su(dv(ap,cp),1)),k);
 int a0=dv(ne[s],su(s,b)),c0=dv(ne[b],su(s,b)),A0=dv(ne[b],su(s,1)),C0=dv(ne[mu(b,s)],su(s,1)),u=su(mu(a0,c0),dv(mu(b,s),su(s,b))),h=dv(su(s,b),su(s,1)),z=dv(su(su(k,c0),mu(a0,la)),2);
 if(su(sq(z),mu(u,la))||ad(su(su(k,C0),mu(A0,la)),mu(2,mu(h,z))))throw runtime_error("sign");
 int delta=dv(ne[mu(mu(mu(s,su(s,1)),f),cp)],mu(a[0],c[0]));
 if(!mu(delta,mu(a0,ad(a0,1)))||!mu(delta,mu(A0,ad(A0,1))))throw "conic";
 return {a,c,{b,s,la,k,z,delta}};
}
int hasse(const Data &a){auto f=coeff(a.a[0],1,a.c[0]),g=coeff(1,a.c[2],a.a[2]),h=coeff(a.c[1],a.a[1],1);int re=0,im=0;for(auto tr:triples){int v=mt[mt[f[tr[0]]*Q+g[tr[1]]]*Q+h[tr[2]]];re+=v%p;im+=v/p;}return mod(re)+p*mod(im);}
int main(){
 init();cerr<<"monomials "<<mon.size()<<" triples "<<triples.size()<<"\n";
 vector<int> good,bad,hist(p);cout<<"q,H,n,a0,a1,a2,c0,c1,c2,b,s,lambda,k,z,delta\n";
 for(int q=0;q<Q;q++)try{auto d=get(q);int h=hasse(d),n=norm(h);good.push_back(q);hist[n]++;if(q==2||q==3||q==7)cerr<<"q="<<q<<" H="<<h<<" norm="<<n<<"\n";if(n==20||n==39){cout<<q<<","<<h<<","<<n;for(int x:d.a)cout<<","<<x;for(int x:d.c)cout<<","<<x;for(int x:d.par)cout<<","<<x;cout<<"\n";}}catch(const char* s){bad.push_back(q);}
 cerr<<"good "<<good.size()<<" bad "<<bad.size()<<" survive "<<hist[20]+hist[39]<<"\n";
 for(int i=0;i<p;i++)cerr<<hist[i]<<(i==p-1?'\n':',');
}
