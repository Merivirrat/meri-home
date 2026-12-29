#define main previous_main
#include "base13.cpp"
#undef main
struct State{int z;K x,B;};
int tr(K x){return ad(su(mu(3,x[0]),x[1]),mu(mod(29),x[2]));}
int s2(K x){return tr(mul(x,sig(x)));} // pairwise products
int d(int x,int y){if(!y)throw "zero";return mu(x,iv[y]);}
int sq0(int x){return mu(x,x);}int cb0(int x){return mu(x,sq0(x));}
int conj0(int x){return x%P+P*mod(-(x/P));}
State seed(int q){
 K v0=k(mod(-14),mod(45),3);v0=sc(v0,iv[mod(86)]);K w=sub(sig(v0),sig(sig(v0)));
 K v=q==Q?neg(v0):dv(add(sc(v0,su(1,mu(3,sq0(q)))),sc(w,mu(2,q))),k(ad(1,mu(3,sq0(q)))));
 int n=norm(v),t=d(n,3),z=d(mod(18),n),l=d(su(mod(12),mu(3,sq0(t))),cb0(t));
 K x=add(k(4),sc(add(k(t),v),l)),B=dv(sub(k(3),v),v);assert(norm(B)==su(z,1));return {z,x,B};
}
State Bstep(State s){if(s.z==0||sq0(s.z)==1||sq0(s.z)==9)throw "boundary";
 int z=s.z,ss=ad(sq0(z),3);K v=sub(s.x,k(d(ss,3)));int c=s2(v),n=norm(v),t=d(su(9,sq0(z)),6);
 auto D=[&](int t){return su(su(n,mu(2,mu(c,t))),mu(8,cb0(t)));};
 auto DK=[&](K t){return sub(sub(k(n),sc(t,mu(2,c))),sc(cb(t),8));};
 int t0=d(ne[mu(3,n)],mu(2,c)),G=mu(mu(6,c),D(t0)),X=d(G,su(t,t0)),Y=mu(z,D(t)),Z=d(mu(G,Y),sq0(su(t,t0)));
 int gA=mu(mu(6,c),su(ne[mu(2,c)],mu(mod(24),sq0(t0)))),gB=ne[mu(mu(G,mu(6,c)),mu(mod(24),t0))],gC=ne[mu(mu(mod(48),c),sq0(G))];
 assert(sq0(Z)==ad(ad(ad(cb0(X),mu(gA,sq0(X))),mu(gB,X)),gC));
 int l=d(ad(ad(mu(3,sq0(X)),mu(mu(2,gA),X)),gB),mu(2,Z)),Xn=su(su(sq0(l),gA),mu(2,X)),Zn=su(Z,mu(l,su(X,Xn)));
 int tn=ad(t0,d(G,Xn)),Yn=d(mu(G,Zn),sq0(Xn)),zn=d(Yn,D(tn));
 K xn=dv(sub(k(su(mu(4,n),mu(8,cb0(tn)))),sc(v,mu(4,ad(mu(3,sq0(tn)),c)))),k(D(tn)));
 assert(tr(xn)==ad(sq0(zn),3)&&norm(xn)==sq0(su(sq0(zn),1)));
 auto line=[&](K tt,K yy){K Xq=dv(k(G),sub(tt,k(t0))),Zq=dv(sc(yy,G),sq(sub(tt,k(t0))));return sub(sub(Zq,k(Z)),sc(sub(Xq,k(X)),l));};
 K B=k();
 return {zn,xn,B};
}
struct PtJ{K x,y;bool O;};PtJ inf={k(),k(),true};K gA,gB;
PtJ jplus(PtJ a,PtJ b){if(a.O)return b;if(b.O)return a;K l;
 if(a.x==b.x){if(add(a.y,b.y)==k())return inf;l=dv(add(add(sc(sq(a.x),3),sc(mul(gA,a.x),2)),gB),sc(a.y,2));}
 else l=dv(sub(b.y,a.y),sub(b.x,a.x));
 K X=sub(sub(sub(sq(l),gA),a.x),b.x),Y=sub(mul(l,sub(a.x,X)),a.y);return {X,Y,false};}
State Astep(State a,int op){if(a.z==0||sq0(a.z)==1||sq0(a.z)==9)throw "boundary";int z=a.z,s=ad(sq0(z),3),n=sq0(su(sq0(z),1));gA=k(d(sq0(s),4));gB=k(d(mu(s,n),2));int es[]={ne[sq0(su(z,1))],ne[sq0(ad(z,1))],ne[d(n,4)]};
 K X=dv(k(ne[n]),sig(a.x)),Y=add(dv(sc(a.x,n),sig(a.x)),sc(add(sc(X,s),k(n)),iv[2]));
 PtJ P={X,Y,false},R=jplus(P,P);
 if(op<4)R.y=neg(R.y);else R=jplus(R,R);
 if(op%4)R=jplus(R,{k(es[(op%4)-1]),k(),false});
 if(R.O)throw "infty";K YY=sub(R.y,sc(add(sc(R.x,s),k(n)),iv[2])),xn=neg(dv(YY,R.x)),x1=neg(dv(k(n),R.x));
 assert(sig(xn)==x1&&tr(xn)==s&&norm(xn)==n);return {z,xn,a.B};
}
bool target(State s){if(s.z!=2&&s.z!=11)return false;K x=k(12,8,6);for(int i=0;i<3;i++,x=sig(x))if(x==s.x)return true;return false;}


int main(){init(13);using Key=array<int,4>;auto key=[](State a){return Key{a.z,a.x[0],a.x[1],a.x[2]};};map<Key,int> ids;vector<State> states;map<int,int> seeds;
 auto addstate=[&](State a){auto [it,ok]=ids.emplace(key(a),states.size());if(ok)states.push_back(a);return it->second;};
 for(int q=0;q<=Q;q++)try{auto a=seed(q);seeds[addstate(a)]=q;}catch(const char*){}
 cout<<"id,seed,target,t0,t1,t2,t3,t4,t5,t6,t7,t8\n";
 for(int i=0;i<(int)states.size();i++){auto a=states[i];cout<<i<<","<<(seeds.count(i)?seeds[i]:-1)<<","<<target(a);for(int op=0;op<9;op++){int v=-1;try{auto b=op==8?Bstep(a):Astep(a,op);if(b.z&&sq0(b.z)!=1&&sq0(b.z)!=9)v=addstate(b);}catch(const char*){}cout<<","<<v;}cout<<"\n";}
}
