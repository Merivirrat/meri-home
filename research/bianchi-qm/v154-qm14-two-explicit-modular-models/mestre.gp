getL(j)={my(q=j*(j-1),g=3*j^6-6*j^5+4*j^4+4*j^3+j^2-6*j+3,h=36*j^8+48*j^7-29*j^6-34*j^5+233*j^4+120*j^3-138*j^2-80*j+100,i1=8192*g^5/q^12,i2=512*g^3*(3*j+5)^2/q^8,i3=128*g^2*h/q^8,r4=i2/i1,r6=i3/i1,r10=1/i1,xx=8*(1+20*r4)/225,yy=16*(1+80*r4-600*r6)/3375,zz=-64*(-10800000*r10-9-700*r4+3600*r6+12400*r4^2-48000*r4*r6)/253125,l00=xx+6*yy,l01=6*xx^2+2*yy,l02=2*zz,l11=l02,l12=9*xx^3+4*xx*yy+6*yy^2,l22=6*xx^2*yy+2*yy^2+3*xx*zz,L=[l00,l01,l02;l01,l11,l12;l02,l12,l22]);[L,xx,yy,zz,i1,i2,i3]};
diagonal(M)={my(P=matid(3),r,D);for(i=1,2,ck(M[i,i]!=0,"pivot");for(j=i+1,3,r=M[i,j]/M[i,i];P[,j]-=r*P[,i];M[,j]-=r*M[,i];M[j,]-=r*M[i,]));[M,P]};
ck(x,s)=if(!x,error(s));
test(D,j)={my(v=getL(j),L=v[1],Q=diagonal(L),M=Q[1],P=Q[2],d=vector(3,i,M[i,i]),p0,mm,w=Mod(y,y^2+D));ck(P~*L*P==M,"diagonal");print("D,j=",D," ",j," diag classes ",vector(3,i,core(numerator(d[i])*denominator(d[i]))));for(i=1,3,mm=d;mm[i]*=-D;p0=qfsolve(matdiagonal(mm));if(type(p0)=="t_COL",p0[i]*=w;p0=P*p0;ck(p0~*L*p0==0,"conic point");print("POINT ",i," ",p0);return(p0)));print("no diagonal-axis witness");0};
findnorm(M,n)={my(N=matsize(M)[1],A=matconcat([M,matrix(N,1);matrix(1,N),Mat(-n)]),v=qfsolve(A));ck(type(v)=="t_COL","finding norm failed");ck(v[N+1]!=0,"anisotropic M");v=v[1..N]/v[N+1];ck(v~*M*v==n,"norm verification");v};
isom(L,D)={my(s=matdet(L)/(42*D),u=findnorm(L,s),V=matker(Mat(u~*L)),M=V~*L*V,v=V*findnorm(M,14*s),Q=matker(matconcat([u~*L;v~*L])),z=Q[,1],c=z~*L*z,p,rt);ck(c!=0&&issquare(3*D*s/c,&rt),"last norm square");z*=rt;p=Mat([u,v,z]);ck(p~*L*p==s*matdiagonal([1,14,3*D]),"isometry exact");p};
qpoint(D)={my(w=Mod(y,y^2+D),v=if(D==109,[-49,-4,-14,1,25],[189,4,54,-1,-125]),p=[v[1]+v[2]*w,v[3]+v[4]*w,v[5]/w]~);ck(p~*matdiagonal([1,14,3*D])*p==0,"norm conic");print("Conic witness ",p);return(p)};
reconstruct(D,j)={my(v=getL(j),L=v[1],xx=v[2],yy=v[3],zz=v[4],P=isom(L,D),w=Mod(y,y^2+D),q=qpoint(D),d=[x,1,0]~,B=matdiagonal([1,14,3*D]),G=(d~*B*d)*q-2*(q~*B*d)*d,R=P*G,U=R[1],V=R[2],W=R[3],c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,F,co,den,gg);
 ck(q~*B*q==0&&G~*B*G==0&&R~*L*R==0,"param exact");
 c1=12*xx*yy-2*yy/3-4*zz;
 c2=-18*xx^3-12*xx*yy-36*yy^2-2*zz;
 c3=-9*xx^3-36*xx^2*yy-4*xx*yy-6*xx*zz-18*yy^2;
 c4=c3;
 c5=-54*xx^4-36*xx^2*yy-36*xx*yy^2-6*xx*zz-4*yy^2-24*yy*zz;
 c6=-27*xx^4/2-72*xx^3*yy-6*xx^2*yy-9*xx^2*zz-39*xx*yy^2-36*yy^3-2*yy*zz;
 c7=-27*xx^4-18*xx^2*yy-6*xx*yy^2-8*yy^2/3+2*yy*zz;
 c8=9*xx^3*yy-27*xx^2*zz+6*xx*yy^2+18*yy^3-8*yy*zz;
 c9=-81*xx^5/2-27*xx^3*yy-9*xx^2*yy^2-4*xx*yy^2+3*xx*yy*zz-6*zz^2;
 c10=27*xx^4*yy/2-27*xx^3*zz/2+9*xx^2*yy^2+3*xx*yy^3-6*xx*yy*zz+4*yy^3/3-10*yy^2*zz;
 F=c1*U^3+c2*U^2*V+c3*U^2*W+c4*U*V^2+c5*U*V*W+c6*U*W^2+c7*V^3+c8*V^2*W+c9*V*W^2+c10*W^3;
 ck(poldegree(F)==6&&poldisc(F)!=0,"smooth reconstructed sextic");
 co=vector(7,i,[polcoef(lift(polcoef(F,i-1)),0,y),polcoef(lift(polcoef(F,i-1)),1,y)]);den=lcm(concat(vector(7,i,vector(2,j,denominator(co[i][j])))));co*=den;gg=gcd(concat(co));co/=gg;co
};

{for(k=1,2,D=[109,989][k];forstep(sgn=-1,1,2,j=sgn*[2/3,2/5][k];iferr(co=reconstruct(D,j);print("D=",D," j=",j," coeff=",co),ERR,print(ERR))))}

