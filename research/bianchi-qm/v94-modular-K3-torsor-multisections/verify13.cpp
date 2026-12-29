#define main previous_main
#include "base.cpp"
#undef main
int nn(K x){
 int a=x[0],b=x[1],c=x[2],aa=mu(a,a),bb=mu(b,b),cc=mu(c,c),ab=mu(a,b);
 int v[]={mu(aa,a),mu(aa,b),mu(aa,c),mu(a,bb),mu(ab,c),mu(a,cc),mu(bb,b),mu(bb,c),mu(b,cc),mu(cc,c)};
 int weights[]={1,-1,29,-14,38,180,-8,8,112,64},out=0;
 for(int i=0;i<10;i++)out=ad(out,mu(mod(weights[i]),v[i]));return out;
}
int main(){
 init(13);ifstream f("matches.csv");string l;getline(f,l);
 int total=0;
 while(getline(f,l)){
  replace(l.begin(),l.end(),',',' ');istringstream in(l);
  int xi,H,t,c1,c2,o;K x,a,c;in>>xi>>x[0]>>x[1]>>x[2]>>a[0]>>a[1]>>a[2]>>c[0]>>c[1]>>c[2]>>H>>t>>c1>>c2>>o;
  assert(mul(c,sig(a))==x);
  long long S=0;
  auto pt=[&](K X){K Y=sig(X),Z=sig(Y),M=add(add(mul(a,X),Y),mul(c,Z));S+=chi[nn(X)]*chi[nn(M)];};
  for(int u=0;u<Q;u++)for(int v=0;v<Q;v++)pt(k(u,v,1));
  for(int u=0;u<Q;u++)pt(k(u,1,0));pt(k(1,0,0));
  assert(S-Q*(c1+c2)==t);
  cout<<xi<<","<<x[0]<<","<<x[1]<<","<<x[2]<<","<<S<<","<<t<<"\n";total++;
 }
 cerr<<"independent norm counts "<<total<<"\n";
}
