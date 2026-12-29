#define main previous_main
#include "base59.cpp"
#undef main
struct State{int z;Row x,B;};
int sum(Row x){return ad(ad(x[0],x[1]),x[2]);}
int prod(Row x){return mu(mu(x[0],x[1]),x[2]);}
State seed(int q){
 Row v0={9,29,21},v,x,B;int d0=ad(1,mu(3,sq(q)));for(int i=0;i<3;i++)v[i]=dv(ad(mu(su(1,mu(3,sq(q))),v0[i]),mu(mu(2,q),su(v0[(i+1)%3],v0[(i+2)%3]))),d0);
 int n=prod(v),t=dv(n,3),z=dv(18,n),l=dv(su(12,mu(3,sq(t))),cb(t));
 for(int i=0;i<3;i++){x[i]=ad(4,mu(l,ad(t,v[i])));B[i]=dv(su(3,v[i]),v[i]);}
 assert(prod(B)==su(z,1));return {z,x,B};
}
State Bstep(State s){
 int z=s.z;if(!z||sq(z)==1||sq(z)==9)throw "boundary";int ss=ad(sq(z),3);Row v;for(int i=0;i<3;i++)v[i]=su(s.x[i],dv(ss,3));
 int c=ad(ad(mu(v[0],v[1]),mu(v[1],v[2])),mu(v[2],v[0])),n=prod(v),t=dv(su(9,sq(z)),6);
 auto D=[&](int t){return su(su(n,mu(2,mu(c,t))),mu(8,cb(t)));};
 int t0=dv(ne[mu(3,n)],mu(2,c)),G=mu(mu(6,c),D(t0)),X=dv(G,su(t,t0)),Y=mu(z,D(t)),Z=dv(mu(G,Y),sq(su(t,t0)));
 int gA=mu(mu(6,c),su(ne[mu(2,c)],mu(24,sq(t0)))),gB=ne[mu(mu(G,mu(6,c)),mu(24,t0))],gC=ne[mu(mu(48,c),sq(G))];
 assert(sq(Z)==ad(ad(ad(cb(X),mu(gA,sq(X))),mu(gB,X)),gC));
 int l=dv(ad(ad(mu(3,sq(X)),mu(mu(2,gA),X)),gB),mu(2,Z)),Xn=su(su(sq(l),gA),mu(2,X)),Zn=su(Z,mu(l,su(X,Xn)));
 int tn=ad(t0,dv(G,Xn)),Yn=dv(mu(G,Zn),sq(Xn)),zn=dv(Yn,D(tn));Row xn,B;
 auto line=[&](int tt,int yy){int Xq=dv(G,su(tt,t0)),Zq=dv(mu(yy,G),sq(su(tt,t0)));return su(su(Zq,Z),mu(l,su(Xq,X)));};
 for(int i=0;i<3;i++){xn[i]=dv(su(su(mu(4,n),mu(8,cb(tn))),mu(mu(4,ad(mu(3,sq(tn)),c)),v[i])),D(tn));B[i]=ne[dv(line(ne[v[i]],D(ne[v[i]])),mu(line(dv(v[i],2),0),sq(s.B[i])))];}
 assert(sum(xn)==ad(sq(zn),3)&&prod(xn)==sq(su(sq(zn),1))&&prod(B)==su(zn,1));return {zn,xn,B};
}
struct PtJ{int x,y;bool O;};PtJ inf={0,0,true};int gA,gB;
PtJ jplus(PtJ a,PtJ b){if(a.O)return b;if(b.O)return a;int l;if(a.x==b.x){if(ad(a.y,b.y)==0)return inf;l=dv(ad(ad(mu(3,sq(a.x)),mu(mu(2,gA),a.x)),gB),mu(2,a.y));}else l=dv(su(b.y,a.y),su(b.x,a.x));int X=su(su(su(sq(l),gA),a.x),b.x),Y=su(mu(l,su(a.x,X)),a.y);return {X,Y,false};}
State Astep(State a,int op){int z=a.z;if(!z||sq(z)==1||sq(z)==9)throw "boundary";int s=ad(sq(z),3),n=sq(su(sq(z),1));gA=dv(sq(s),4);gB=dv(mu(s,n),2);int es[]={ne[sq(su(z,1))],ne[sq(ad(z,1))],ne[dv(n,4)]};
 int X=dv(ne[n],a.x[1]),Y=ad(dv(mu(n,a.x[0]),a.x[1]),dv(ad(mu(s,X),n),2));PtJ P={X,Y,false},R=jplus(P,P);
 if(op<4)R.y=ne[R.y];else R=jplus(R,R);
 if(op%4)R=jplus(R,{es[(op%4)-1],0,false});if(R.O)throw "infty";
 int YY=su(R.y,dv(ad(mu(s,R.x),n),2)),x0=ne[dv(YY,R.x)],x1=ne[dv(n,R.x)],x2=su(su(s,x0),x1);assert(mu(mu(x0,x1),x2)==n);
 return {z,{x0,x1,x2},a.B};
}
State multiply(State a,int m0){int z=a.z;if(!z||sq(z)==1||sq(z)==9)throw "boundary";int s=ad(sq(z),3),n=sq(su(sq(z),1));gA=dv(sq(s),4);gB=dv(mu(s,n),2);int X=dv(ne[n],a.x[1]),Y=ad(dv(mu(n,a.x[0]),a.x[1]),dv(ad(mu(s,X),n),2));PtJ P={X,Y,false},R=inf;while(m0){if(m0&1)R=jplus(R,P);P=jplus(P,P);m0>>=1;}if(R.O)throw "infty";int YY=su(R.y,dv(ad(mu(s,R.x),n),2)),x0=ne[dv(YY,R.x)],x1=ne[dv(n,R.x)],x2=su(su(s,x0),x1);assert(mu(mu(x0,x1),x2)==n);return {z,{x0,x1,x2},a.B};}
int conj(int x){return x%59+59*mod(-x/59);}
array<int,4> key(State a){auto x=a.x;int z=a.z;array<int,4> k={z,x[0],x[1],x[2]};for(int i=0;i<3;i++){k=min(k,{z,x[i],x[(i+1)%3],x[(i+2)%3]});k=min(k,{conj(z),conj(x[i]),conj(x[(i+1)%3]),conj(x[(i+2)%3])});}return k;}
vector<int8_t> chi;
long long exact(Data d){auto a=d.a,c=d.c;auto par=d.par;int b=par[0],s=par[1],delta=par[5],a0=dv(ne[s],su(s,b)),A0=dv(ne[b],su(s,1));int c1=chi[mu(delta,mu(a0,ad(a0,1)))],c2=chi[mu(delta,mu(A0,ad(A0,1)))];int xx0[Q],xx1[Q];for(int x=0;x<Q;x++){xx0[x]=mu(a[0],x);xx1[x]=mu(c[1],x);}long long S=0;for(int y=1;y<Q;y++){int m1=ad(y,c[0]),m2=ad(mu(c[2],y),a[2]),m3=ad(mu(a[1],y),1);long long row=0;for(int x=1;x<Q;x++)row+=chi[x]*chi[ad(xx0[x],m1)]*chi[ad(x,m2)]*chi[ad(xx1[x],m3)];S+=chi[y]*row;}return S-Q*(c1+c2);}
int main(int argc,char**argv){init();int lc[59];fill(lc,lc+59,-1);lc[0]=0;for(int i=1;i<59;i++)lc[i*i%59]=1;chi.resize(Q);for(int i=0;i<Q;i++)chi[i]=lc[norm(i)];
 string w=argc>1?argv[1]:"4887838";set<array<int,4>> visited;int regular=0,hs=0,hits=0;cout<<"word,m,q,z,x0,x1,x2,B0,B1,B2,t\n";
 vector<pair<int,State>> seeds;set<array<int,4>> ss;for(int q=0;q<Q;q++)try{auto a=seed(q);for(char op:w)a=op=='8'?Bstep(a):Astep(a,op-'0');if(ss.insert(key(a)).second)seeds.push_back({q,a});}catch(const char*){}
 for(int m0=1;m0<=1201;m0+=60){regular=hs=hits=0;
 for(auto [q,a]:seeds)try{a=multiply(a,m0);if(!visited.insert(key(a)).second)continue;Row aa;for(int i=0;i<3;i++)aa[i]=sq(a.B[i]);auto dd=get_a(a.z,a.x,aa);regular++;int h=hasse(dd);if(norm(h)!=20&&norm(h)!=39)continue;hs++;long long t=exact(dd);assert(mod(t)==norm(h));if(abs(t)==256){hits++;cout<<w<<","<<m0<<","<<q<<","<<a.z;for(int x:a.x)cout<<","<<x;for(int b:a.B)cout<<","<<b;cout<<","<<t<<"\n";}}
 catch(const char*){}
 cerr<<"m "<<m0<<" regular "<<regular<<" Hasse "<<hs<<" hits "<<hits<<"\n";if(hits)break;}
}
