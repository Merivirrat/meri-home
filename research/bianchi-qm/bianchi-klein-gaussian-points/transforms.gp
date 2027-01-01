val(F,v)=substvec(F,[x,y,z],Vec(v));
jet(F,H,J,k,pt,chart,N)={
 my(j0=(-162432+186624*ii)/41,vars=[x,y,z],ix=select(i->i!=chart,[1,2,3]),Q0=1728*J^3-j0*k*H^7);
 my(D=matrix(2,2,i,j,val(deriv(if(i==1,F,Q0),vars[ix[j]]),pt)));
 if(matdet(D)==0 || val(F,pt)!=0 || val(Q0,pt)!=0 || val(H,pt)==0,error("invalid local frame"));
 my(X=vector(3,i,pt[i]+if(i==chart,0,O(t^N))));
 for(n=1,N-1,
    my(a=polcoef(val(F,X),n,t),b=polcoef(1728*val(J,X)^3-(j0+t)*k*val(H,X)^7,n,t));
    my(c=-D^-1*[a,b]~);
    X[ix[1]]+=c[1]*t^n;X[ix[2]]+=c[2]*t^n;
 );
 if(val(F,X)!=0 || 1728*val(J,X)^3-(j0+t)*k*val(H,X)^7!=0,error("jet residual"));
 X
};

{
x;y;z;t;w;
read("bianchi-mod7-gaussian/jmap-data.gp");srcF=F2;srcH=H2;srcJ=J2;srck=k2;antiF=F1;
read("bianchi-klein-gaussian-points/jmap-data.gp");dstF=F1;dstH=H1;dstJ=J1;dstk=k1;dstA=F2;
N=6;pt=[(-35476-17738*ii)/5,(-3528-1176*ii)/85,1];
X=jet(srcF,srcH,srcJ,srck,pt,3,N);Y=jet(dstF,dstH,dstJ,dstk,[0,1,0],2,N);
M=matrix(2*N,9,i,j,my(c=(i-1)\N+1,deg=(i-1)%N,rr=(j-1)\3+1,cc=(j-1)%3+1,d=if(c==1,1,3));polcoef(if(rr==d,X[cc],if(rr==2,-Y[d]*X[cc],0)),deg,t));
K=matker(M);if(matsize(K)!=[9,1],error("nonunique frame"));A=matrix(3,3,i,j,K[3*(i-1)+j,1]);A*=denominator(liftall(A));if(matdet(A)==0,error("singular"));
rat=val(dstF,A*[x,y,z]~)/srcF;c=polcoef(polcoef(polcoef(rat,0,x),0,y),0,z);if(rat!=c||c==0,error("not exact direct correspondence"));
print("direct matrix=",A," scalar=",c);print("ref point maps ",A*pt~);
write("bianchi-klein-gaussian-points/transform.gp","Ad=",A,";");
read("bianchi-mod7-gaussian/axis-control-data.gp");sy=polsym(P42,82);GG=matrix(21,21,i,j,sy[2*i+2*j-1]/2);
Vp=GG^-1*MomP;Vm=GG^-1*MomM;B=Vp~*GG*Vm;B=matrix(3,3,i,j,subst(lift(B[i,j]),y,ii));
Aa=(A~)^-1*B;Aa*=denominator(liftall(Aa));
rat=val(dstA,Aa*[x,y,z]~)/antiF;c=polcoef(polcoef(polcoef(rat,0,x),0,y),0,z);
if(rat!=c||c==0,error("not exact anti correspondence"));
print("anti matrix=",Aa," scalar=",c);
write("bianchi-klein-gaussian-points/transform.gp","Aa=",Aa,";");
print("PASS exact Gaussian direct and reverse HK source isomorphisms");
}
