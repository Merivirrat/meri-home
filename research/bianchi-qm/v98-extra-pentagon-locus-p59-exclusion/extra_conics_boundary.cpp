#define main oldmain
#include "base59.cpp"
#undef main
int conj(int x){return x%59+59*mod(-x/59);}
array<int,4> key(int u,Row x){
 // Keep only a cyclic rotation and F_59 conjugation reduction;
 // no assumption about full S3 or u sign is used here.
 array<int,4> k={u,x[0],x[1],x[2]};
 for(int i=0;i<3;i++){
  k=min(k,{u,x[i],x[(i+1)%3],x[(i+2)%3]});
  k=min(k,{conj(u),conj(x[i]),conj(x[(i+1)%3]),conj(x[(i+2)%3])});
 }
 return k;
}
int main(){
 init();int lc[59];fill(lc,lc+59,-1);lc[0]=0;for(int i=1;i<59;i++)lc[i*i%59]=1;
 vector<int8_t> chi(Q);for(int i=0;i<Q;i++)chi[i]=lc[norm(i)];
 vector<vector<int>> roots(Q);for(int x=0;x<Q;x++)roots[sq(x)].push_back(x);
 set<array<int,4>> seen;long long regular=0,H=0,hits=0; array<long long,5> by{},hr{};
 cout<<"u,x0,x1,x2,A0,A1,A2,C0,C1,C2,t,sign1,sign2,route\n";
 for(int u=0;u<Q;u++){
  if(u==0||sq(u)==1)continue;
  int su2=sq(u),u4=sq(su2),s=ad(su2,3),n=sq(su(su2,1));
  int P1=dv(ad(ad(u4,mu(12,su2)),12),4),P2=ad(u4,3);
  auto handle=[&](int x0,int route,int P){
   if(!x0)return;
   int sum=su(s,x0),prod=dv(n,x0);
   if(P>=0&&ad(mu(x0,sum),prod)!=P)return;
   int disc=su(sq(sum),mu(4,prod));
   for(int d:roots[disc]){
    int x1=dv(ad(sum,d),2),x2=su(sum,x1);
    if(!x1||!x2)continue;if(sq(u)!=9&&x0!=x1&&x1!=x2&&x0!=x2)continue;
    Row x={x0,x1,x2};auto k=key(u,x);
    if(!seen.insert(k).second)continue;
    try{
     // Canonical A has the correct norm, square root (u−1,1,1).
     Data dd=get_x(u,x);regular++;by[route]++;
     int h=hasse(dd);if(norm(h)!=20&&norm(h)!=39)continue;H++;hr[route]++;
     auto a=dd.a,c=dd.c;auto par=dd.par;int b=par[0],s0=par[1],delta=par[5],a0=dv(ne[s0],su(s0,b)),A0=dv(ne[b],su(s0,1));
     int c1=chi[mu(delta,mu(a0,ad(a0,1)))],c2=chi[mu(delta,mu(A0,ad(A0,1)))];
     int xx0[Q],xx1[Q];for(int x=0;x<Q;x++){xx0[x]=mu(a[0],x);xx1[x]=mu(c[1],x);}
     long long S=0;
     for(int y=1;y<Q;y++){
      int m1=ad(y,c[0]),m2=ad(mu(c[2],y),a[2]),m3=ad(mu(a[1],y),1);
      long long row=0;for(int x=1;x<Q;x++)row+=chi[x]*chi[ad(xx0[x],m1)]*chi[ad(x,m2)]*chi[ad(xx1[x],m3)];
      S+=chi[y]*row;
     }
     long long t=S-Q*(c1+c2);assert(mod(t)==norm(h));
     if(abs(t)==256){hits++;cout<<u<<","<<x0<<","<<x1<<","<<x2;for(int a0:a)cout<<","<<a0;for(int c0:c)cout<<","<<c0;cout<<","<<t<<","<<c1<<","<<c2<<","<<route<<endl;}
    }catch(const char*){}catch(const runtime_error&){}
   }
  };
  for(int x=1;x<Q;x++){
   int hx=ad(su(cb(x),mu(s,sq(x))),mu(P1,x));if(hx==n)handle(x,0,P1);
   hx=ad(su(cb(x),mu(s,sq(x))),mu(P2,x));if(hx==n)handle(x,1,P2);
   // h = x³−(4u²+6)x²+(4u⁴+12u²+9)x−4u⁴+8u²−4.
   int h=ad(su(cb(x),mu(ad(mu(4,su2),6),sq(x))),mu(ad(ad(mu(4,u4),mu(12,su2)),9),x));
   if(h==mu(4,n))handle(x,2,-1);
   if(sq(u)==4)handle(x,4,-1);
  }
  handle(ad(1,mu(2,u)),3,-1);handle(su(1,mu(2,u)),3,-1);
  if(u%500==0)cerr<<"u "<<u<<" regular "<<regular<<" H "<<H<<" hits "<<hits<<"\n";
 }
 cerr<<"total "<<regular<<" H "<<H<<" hits "<<hits<<" by route ";for(int i=0;i<5;i++)cerr<<by[i]<<":"<<hr[i]<<" ";cerr<<endl;
}
