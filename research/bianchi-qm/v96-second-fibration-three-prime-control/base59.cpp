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
Data get_a(int xi,Row x,Row a){
 Row c;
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
Data get_x(int xi,Row x){return get_a(xi,x,{sq(su(xi,1)),1,1});}
int hasse(const Data &a){auto f=coeff(a.a[0],1,a.c[0]),g=coeff(1,a.c[2],a.a[2]),h=coeff(a.c[1],a.a[1],1);int re=0,im=0;for(auto tr:triples){int v=mt[mt[f[tr[0]]*Q+g[tr[1]]]*Q+h[tr[2]]];re+=v%p;im+=v/p;}return mod(re)+p*mod(im);}

int main(){
 init();int lc[59];fill(lc,lc+59,-1);lc[0]=0;for(int i=1;i<59;i++)lc[i*i%59]=1;vector<int8_t> chi(Q);for(int i=0;i<Q;i++)chi[i]=lc[norm(i)];
 int cnt=0,good=0,bad=0,hs=0,pass=0;
 cout<<"xi,x0,x1,x2,H,t,c1,c2\n";
 vector<vector<int>> roots(Q);for(int x=0;x<Q;x++)roots[sq(x)].push_back(x);
 for(int xi:{78,3441,99,3462}){
  int s=ad(sq(xi),3),n=sq(su(sq(xi),1));
  for(int x0=1;x0<Q;x0++){
   int sum=su(s,x0),prod=dv(n,x0),disc=su(sq(sum),mu(4,prod));
   for(int d:roots[disc]){int x1=dv(ad(sum,d),2),x2=su(sum,x1);if(!x1||!x2||mu(mu(x0,x1),x2)!=n)throw runtime_error("root");cnt++;
   Row x={x0,x1,x2};if(x>Row{x1,x2,x0}||x>Row{x2,x0,x1})continue;
   try{
    auto d=get_x(xi,x);good++;int h=hasse(d);if(norm(h)!=20&&norm(h)!=39)continue;hs++;
    auto a=d.a,c=d.c; auto par=d.par;int b=par[0],s=par[1],delta=par[5],a0=dv(ne[s],su(s,b)),A0=dv(ne[b],su(s,1));int c1=chi[mu(delta,mu(a0,ad(a0,1)))],c2=chi[mu(delta,mu(A0,ad(A0,1)))];
    int xx0[Q],xx1[Q];for(int x=0;x<Q;x++){xx0[x]=mu(a[0],x);xx1[x]=mu(c[1],x);}
    long long sum=0;
    for(int y=0;y<Q;y++){int yy=chi[y];if(!yy)continue;int m1=ad(y,c[0]),m2=ad(mu(c[2],y),a[2]),m3=ad(mu(a[1],y),1);long long row=0;
     for(int x=0;x<Q;x++)if(chi[x])row+=chi[x]*chi[ad(xx0[x],m1)]*chi[ad(x,m2)]*chi[ad(xx1[x],m3)];
     sum+=yy*row;
    }
    long long t=sum-Q*(c1+c2);assert(mod(t)==norm(h));
    if(t==256||t==-256){pass++;cout<<xi<<","<<x0<<","<<x1<<","<<x2<<","<<h<<","<<t<<","<<c1<<","<<c2<<"\n";}
   }catch(const char*m){bad++;}
  }
 }
 }
 cerr<<"raw "<<cnt<<" good orbits "<<good<<" bad "<<bad<<" Hasse "<<hs<<" matches "<<pass<<"\n";
}
