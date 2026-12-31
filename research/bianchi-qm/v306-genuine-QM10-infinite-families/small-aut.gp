read("small.gp");
cross(w,a,b,c)=(w-a)*(b-c)/((w-c)*(b-a));
{for(j=1,2,my(p=13,s0=Mod([6,7][j],p),f=sum(i=0,6,subst(lift(polcoef(G,i)),z,s0)*x^i),F=factor(f),ed=lcm(apply(poldegree,Vec(F[,1]))),u=ffgen(ffinit(p,ed,'ff)),rt=Vec(polrootsff(f*u^0)));if(#rt!=6,error("bad branches"));my(r=rt[1],s=rt[2],t=rt[3],cnt=0,tu=Set(vector(6,i,if(i==3,[1],[0,cross(rt[i],r,s,t)]))));
for(a=1,6,for(b=1,6,if(a==b,next);for(c=1,6,if(c==a||c==b,next);my(v=Set(vector(6,i,if(i==c,[1],[0,cross(rt[i],rt[a],rt[b],rt[c])]))));if(v==tu,cnt++))));print(["aut reduced branch",j,ed,apply(poldegree,Vec(F[,1])),cnt]);if(cnt==1,print("PASS no nontrivial branch symmetry");break));}
