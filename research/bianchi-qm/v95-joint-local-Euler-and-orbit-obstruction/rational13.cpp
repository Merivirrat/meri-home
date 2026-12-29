#define main previous_main
#include "base13.cpp"
#undef main
int leg(int n){if(n>=P)throw runtime_error("not rational");if(!n)return 0;for(int i=1;i<P;i++)if(mu(i,i)==n)return 1;return -1;}
int main(){
 init(13);ifstream f("matches13.csv");string l;getline(f,l);
 while(getline(f,l)){
  replace(l.begin(),l.end(),',',' ');istringstream in(l);
  int xi,H,t,ci,cj,o;K x,a,c;in>>xi>>x[0]>>x[1]>>x[2]>>a[0]>>a[1]>>a[2]>>c[0]>>c[1]>>c[2]>>H>>t>>ci>>cj>>o;
  if(xi>=P||*max_element(x.begin(),x.end())>=P)continue;
  K I=k(1),d=inverse(a),e=sig(sig(c)),ff=dv(sig(sig(a)),c),ap=dv(sig(c),a),bp=sig(a),cp=inverse(c);
  K s=dv(sub(ff,d),sub(e,d)),b=mul(sub(s,I),sub(I,dv(d,ff))),a0=dv(neg(s),sub(s,b)),A0=dv(neg(b),sub(s,I));
  K delta=dv(neg(mul(mul(mul(s,sub(s,I)),ff),cp)),mul(a,c));
  int c1=leg(norm(mul(delta,mul(a0,add(a0,I))))),c2=leg(norm(mul(delta,mul(A0,add(A0,I)))));
  int S=0;auto pt=[&](K X){K Y=sig(X),Z=sig(Y),M=add(add(mul(a,X),Y),mul(c,Z));S+=leg(norm(X))*leg(norm(M));};
  for(int u=0;u<P;u++)for(int v=0;v<P;v++)pt(k(u,v,1));
  for(int u=0;u<P;u++)pt(k(u,1,0));pt(k(1,0,0));
  int t1=S-P*(c1+c2),e2=(t1*t1-t)/2;cout<<xi<<","<<S<<","<<c1<<","<<c2<<","<<t1<<","<<t<<","<<e2<<"\n";
 }
}
