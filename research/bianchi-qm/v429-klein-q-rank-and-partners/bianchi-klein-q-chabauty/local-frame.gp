val(F,v)=substvec(F,[x,y,z],Vec(v));
jet(F,H,J,k,pt,chart,N)={
 my(j0=-6912/23,vars=[x,y,z],ix=select(i->i!=chart,[1,2,3]),Q0=1728*J^3-j0*k*H^7);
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
read("bianchi-mod7-axis-quartic/jmap-data.gp");read("bianchi-klein-q-chabauty/small-data.gp");
N=6;
X=jet(F2,H2,J2,k2,[-17738/5,1176/17,1],3,N);
Y=jet(Fs,Hs,Js,ks,[0,1,0],2,N);
M=matrix(2*N,9,i,j,
 my(c=(i-1)\N+1,deg=(i-1)%N,rr=(j-1)\3+1,cc=(j-1)%3+1,d=if(c==1,1,3));
 polcoef(if(rr==d,X[cc],if(rr==2,-Y[d]*X[cc],0)),deg,t)
);
K=matker(M);if(matsize(K)!=[9,1],error("nonunique frame"));
A=matrix(3,3,i,j,K[3*(i-1)+j,1]);A=A*denominator(A);A/=gcd(Vec(A));
if(matdet(A)==0,error("singular exact matrix"));
rat=val(Fs,A*[x,y,z]~)/F2;
c=polcoef(polcoef(polcoef(rat,0,x),0,y),0,z);if(rat!=c || c==0,error("not an exact isomorphism"));rat=c;
print("projective transform A=",A," scalar=",rat);
print("reference point maps to ",A*[-17738/5,1176/17,1]~);
write("bianchi-klein-q-chabauty/transform.gp","A=",A,";");
print("PASS exact small HK model isomorphism, recovered by formal modular parameter jets");
}
