#define main previous_main
#include "base.cpp"
#undef main

int fastnorm(K x){
 int a=x[0],b=x[1],c=x[2],aa=mu(a,a),bb=mu(b,b),cc=mu(c,c),ab=mu(a,b),ac=mu(a,c),bc=mu(b,c);
 int v[]={mu(aa,a),mu(aa,b),mu(aa,c),mu(a,bb),mu(ab,c),mu(a,cc),mu(bb,b),mu(bb,c),mu(b,cc),mu(cc,c)};
 int weights[]={1,-1,29,-14,38,180,-8,8,112,64};
 int out=0;for(int i=0;i<10;i++)out=ad(out,mu(mod(weights[i]),v[i]));return out;
}
int tr(K x){return ad(su(mu(3,x[0]),x[1]),mu(mod(29),x[2]));}
int conj(int a){return a%P+P*mod(-(a/P));}
K conj(K x){for(int &a:x)a=conj(a);return x;}
int enc(K a){return a[0]+Q*(a[1]+Q*a[2]);}
K dec(int a){return {a%Q,a/Q%Q,a/(Q*Q)};}
int power(int a,int n){int r=1;while(n){if(n&1)r=mu(r,a);a=mu(a,a);n>>=1;}return r;}
using Poly=array<int,19*19>;
Poly sixth(vector<int> a){
 Poly f{},g{};f[0]=1;
 for(int d=0;d<6;d++){
  g.fill(0);
  for(int i=0;i<=3*d;i++)for(int j=0;j<=3*d-i;j++){
   int z=f[19*i+j];if(!z)continue;
   for(int t=0;t<(int)mons.size();t++){
    int ix=19*(i+mons[t][0])+j+mons[t][1];
    g[ix]=ad(g[ix],mu(z,a[t]));
   }
  }
  f=g;
 }
 return f;
}
int hasse(Poly &nx,vector<int> m){
 Poly nm=sixth(m);int r=0;
 for(int i=0;i<=12;i++)for(int j=0;j<=12;j++)if(i+j<=18 && 24-i-j<=18)
   r=ad(r,mu(nx[19*i+j],nm[19*(12-i)+12-j]));
 int n=power(r,14);if(n>=P)throw runtime_error("Hasse norm");return n;
}
int main(){
 init(13);initpoints();int target=targettrace();
 vector<K> A(Q);vector<bool> seen(Q);
 for(int t=1;t<Q*Q*Q;t++){
  K a=dec(t);int n=fastnorm(a);if(n!=0&&!seen[n]){assert(n==norm(a));seen[n]=true;A[n]=a;}
  if(count(seen.begin(),seen.end(),true)==Q-1)break;
 }
 assert(count(seen.begin(),seen.end(),true)==Q-1);
 vector<vector<int>> roots(Q);for(int xi=0;xi<Q;xi++)roots[mu(xi,xi)].push_back(xi);
 auto nx=sixth(normpoly({k(1),k(0,1),k(0,0,1)}));
 long long pairs=0,reps=0,regular=0,bad=0,hs=0,pass=0;map<int,int> hist;map<string,int> rejects;
 K Z=k(),I=k(1);
 cout<<"xi,x0,x1,x2,A0,A1,A2,C0,C1,C2,hasse,t,c1,c2,orbit\n";
 for(int t=1;t<Q*Q*Q;t++){
  K x=dec(t);int tr0=tr(x),xi2=su(tr0,3);
  if(roots[xi2].empty())continue;
  int nn=su(xi2,1);nn=mu(nn,nn);
  if(fastnorm(x)!=nn)continue;
  assert(norm(x)==nn);
  for(int xi:roots[xi2]){
   pairs++;
   // Generic smooth genus-one fiber; omit xi=0, ±1, ±3 as boundary.
   if(xi==0||xi==1||xi==P-1||xi==3||xi==P-3)continue;
   pair<int,int> key={xi,t};
   set<pair<int,int>> orbit;
   K u=x;for(int i=0;i<3;i++,u=sig(u)){orbit.insert({xi,enc(u)});orbit.insert({conj(xi),enc(conj(u))});}
   if(key!=*orbit.begin())continue;
   reps++;
   try{
    K a=A[mu(su(xi,1),su(xi,1))],c=dv(x,sig(a));assert(norm(c)==mu(ad(xi,1),ad(xi,1)));
    array<K,3> L[6]={{I,Z,Z},{Z,I,Z},{Z,Z,I},{a,I,c},{I,sig(sig(c)),sig(sig(a))},{sig(c),sig(a),I}};
    for(int i=0;i<6;i++)for(int j=i+1;j<6;j++)for(int l=j+1;l<6;l++)if(det(L[i],L[j],L[l])==Z)throw "triple";
    K d=inverse(a),e=sig(sig(c)),f=dv(sig(sig(a)),c),ap=dv(sig(c),a),bp=sig(a),cp=inverse(c);
    K s=dv(sub(f,d),sub(e,d)),b=mul(sub(s,I),sub(I,dv(d,f))),kk=mul(s,sub(dv(bp,cp),I)),la=sub(mul(sub(s,I),sub(dv(ap,cp),I)),kk);
    K a0=dv(neg(s),sub(s,b)),c0=dv(neg(b),sub(s,b)),A0=dv(neg(b),sub(s,I)),C0=dv(neg(mul(b,s)),sub(s,I)),u=sub(mul(a0,c0),dv(mul(b,s),sub(s,b))),h=dv(sub(s,b),sub(s,I)),z=sc(sub(sub(kk,c0),mul(a0,la)),iv[2]);
    if(sub(sq(z),mul(u,la))!=Z)throw "tangent";
    if(add(sub(sub(kk,C0),mul(A0,la)),sc(mul(h,z),2))!=Z)throw "sign";
    K delta=dv(neg(mul(mul(mul(s,sub(s,I)),f),cp)),mul(a,c));
    int c1=chi[norm(mul(delta,mul(a0,add(a0,I))))],c2=chi[norm(mul(delta,mul(A0,add(A0,I))))];if(!c1||!c2)throw "conic";
    regular++;auto np=gen(a,c);int H=hasse(nx,np);
    if(H!=mod(target)&&H!=mod(-target))continue;
    hs++;
    long long sum=0;for(auto &pt:pts){int acc=0;for(int j=0;j<(int)np.size();j++)acc=ad(acc,mu(np[j],pt.mon[j]));sum+=pt.xchi*chi[acc];}
    long long trace=sum-Q*(c1+c2);if(mod(trace)!=H)throw runtime_error("Hasse mismatch");
    hist[trace]++;
    if(trace==target||trace==-target){
      pass++;cout<<xi;for(auto y:x)cout<<","<<y;for(auto y:a)cout<<","<<y;for(auto y:c)cout<<","<<y;cout<<","<<H<<","<<trace<<","<<c1<<","<<c2<<","<<orbit.size()<<"\n";
    }
   }catch(const char*m){bad++;rejects[m]++;}
  }
 }
 cerr<<"pairs="<<pairs<<" reps="<<reps<<" regular="<<regular<<" bad="<<bad<<" Hasse="<<hs<<" exact_trace_pass="<<pass<<"\n";for(auto [s,n]:rejects)cerr<<s<<":"<<n<<" ";cerr<<"\n";for(auto [s,n]:hist)cerr<<s<<":"<<n<<" ";cerr<<"\n";
}
