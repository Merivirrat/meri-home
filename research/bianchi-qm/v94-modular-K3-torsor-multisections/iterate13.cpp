#define main previous_main
#include "base.cpp"
#undef main
K move2(K x,int xi,int which){
 int s=ad(mu(xi,xi),3),n=su(mu(xi,xi),1);n=mu(n,n);
 int es[3]={ne[mu(su(xi,1),su(xi,1))],ne[mu(ad(xi,1),ad(xi,1))],ne[mu(n,iv[4])]};
 int e=es[which],d=mu(su(e,es[(which+1)%3]),su(e,es[(which+2)%3]));
 K X=dv(k(ne[n]),sig(x)),Y=dv(sc(x,n),sig(x));
 K yy=add(Y,sc(add(sc(X,s),k(n)),iv[2]));
 K z=sub(X,k(e)),Xn=add(k(e),dv(k(d),z));
 K yn=neg(dv(sc(yy,d),sq(z)));
 K Yn=sub(yn,sc(add(sc(Xn,s),k(n)),iv[2]));
 K xn=neg(dv(Yn,Xn)),x1=neg(dv(k(n),Xn)),x2=sub(sub(k(s),xn),x1);
 assert(sig(xn)==x1&&sig(x1)==x2&&norm(xn)==n);
 return xn;
}
K neg2(K x,int xi){
 int s=ad(mu(xi,xi),3),n=su(mu(xi,xi),1);n=mu(n,n);
 int a2=mu(mu(s,s),iv[4]),a4=mu(mu(s,n),iv[2]);
 K X=dv(k(ne[n]),sig(x)),Y=dv(sc(x,n),sig(x));
 K yy=add(Y,sc(add(sc(X,s),k(n)),iv[2]));
 K lam=dv(add(add(sc(sq(X),3),sc(X,mu(2,a2))),k(a4)),sc(yy,2));
 K Xn=sub(sub(sq(lam),k(a2)),sc(X,2)),yn=sub(yy,mul(lam,sub(X,Xn)));
 K Yn=sub(yn,sc(add(sc(Xn,s),k(n)),iv[2]));
 K xn=neg(dv(Yn,Xn)),x1=neg(dv(k(n),Xn)),x2=sub(sub(k(s),xn),x1);
 assert(sig(xn)==x1&&sig(x1)==x2&&norm(xn)==n);
 return xn;
}
int main(){
 init(13);K al=k(0,1),v0=dv(add(add(sc(al,mod(21)),sc(betaR,3)),k(8%P)),k(mod(43)));K w=sub(sig(v0),sig(sig(v0)));
 set<pair<int,K>> hit;ifstream f("matches.csv");string line;getline(f,line);
 while(getline(f,line)){
  replace(line.begin(),line.end(),',',' ');istringstream i(line);int xi;K x;i>>xi>>x[0]>>x[1]>>x[2];for(int j=0;j<3;j++,x=sig(x)){hit.emplace(xi,x);K y=x;for(int &a:y)a=a%P+P*mod(-(a/P));hit.emplace(xi%P+P*mod(-(xi/P)),y);}
 }
 cout<<"q,xi,iter,shift,x0,x1,x2\n";
 int tested=0,m=0;for(int q=0;q<=Q;q++)try{
  K v=q==Q?neg(v0):dv(add(sc(v0,su(1,mu(3,mu(q,q)))),sc(w,mu(2,q))),k(ad(1,mu(3,mu(q,q)))));
  int nn=norm(v),tt=mu(nn,iv[3]);if(!tt)throw "zero";int xi=mu(mod(18),iv[nn]),l=mu(su(mod(12),mu(3,mu(tt,tt))),iv[mu(tt,mu(tt,tt))]);
  K x=add(k(4),sc(add(k(tt),v),l));
  for(int iter=0;iter<=30;iter++){
   for(int shift=-1;shift<3;shift++){
     K xn=shift<0?x:move2(x,xi,shift);tested++;
     if(hit.count({xi,xn})){m++;cout<<q<<","<<xi<<","<<iter<<","<<shift<<","<<xn[0]<<","<<xn[1]<<","<<xn[2]<<"\n";}
   }
   x=neg2(x,xi);
  }
 }catch(const char* msg){}
 cerr<<"tested "<<tested<<" hits "<<m<<"\n";
}
