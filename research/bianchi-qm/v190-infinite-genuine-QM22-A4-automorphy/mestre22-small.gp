ck(x,s)=if(!x,error(s));
getL22(j)={my(s2,s3,s5,s6,i1,i2,i3,r4,r6,r10,xx,yy,zz,l00,l01,l02,l11,l12,l22,L);s2=(j-1)^2*(9*j+64);s3=(j-1)^2*(351*j^2-782*j+539);s5=3^5*(j-1)^4*j*(j+1)^2;s6=3^5*(j-1)^4*(3*j^5+5*j^4+23*j^3+10*j^2+4*j+3);if(!s5||!s6,return(0));i1=2^13*3^5*s6^5/s5^6;i2=2^9*3^5*s2*s6^3/s5^4;i3=2^7*3^4*(4*s2*s6+s3*s5)*s6^2/s5^4;r4=i2/i1;r6=i3/i1;r10=1/i1;xx=8*(1+20*r4)/225;yy=16*(1+80*r4-600*r6)/3375;zz=-64*(-10800000*r10-9-700*r4+3600*r6+12400*r4^2-48000*r4*r6)/253125;l00=xx+6*yy;l01=6*xx^2+2*yy;l02=2*zz;l11=l02;l12=9*xx^3+4*xx*yy+6*yy^2;l22=6*xx^2*yy+2*yy^2+3*xx*zz;L=[l00,l01,l02;l01,l11,l12;l02,l12,l22];return([L,xx,yy,zz,[i1,i2,i3]])};
makeF(v,R)={my(xx=v[2],yy=v[3],zz=v[4],U=R[1],V=R[2],W=R[3],c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,F);
 c1=12*xx*yy-2*yy/3-4*zz;
 c2=-18*xx^3-12*xx*yy-36*yy^2-2*zz;
 c3=-9*xx^3-36*xx^2*yy-4*xx*yy-6*xx*zz-18*yy^2;c4=c3;
 c5=-54*xx^4-36*xx^2*yy-36*xx*yy^2-6*xx*zz-4*yy^2-24*yy*zz;
 c6=-27*xx^4/2-72*xx^3*yy-6*xx^2*yy-9*xx^2*zz-39*xx*yy^2-36*yy^3-2*yy*zz;
 c7=-27*xx^4-18*xx^2*yy-6*xx*yy^2-8*yy^2/3+2*yy*zz;
 c8=9*xx^3*yy-27*xx^2*zz+6*xx*yy^2+18*yy^3-8*yy*zz;
 c9=-81*xx^5/2-27*xx^3*yy-9*xx^2*yy^2-4*xx*yy^2+3*xx*yy*zz-6*zz^2;
 c10=27*xx^4*yy/2-27*xx^3*zz/2+9*xx^2*yy^2+3*xx*yy^3-6*xx*yy*zz+4*yy^3/3-10*yy^2*zz;
 F=c1*U^3+c2*U^2*V+c3*U^2*W+c4*U*V^2+c5*U*V*W+c6*U*W^2+c7*V^3+c8*V^2*W+c9*V*W^2+c10*W^3;F
};

pointL(L,p)={my(q);for(a=0,p-1,for(b=0,p-1,q=Col([Mod(a,p),Mod(b,p),Mod(1,p)]);if(q~*L*q==0,return(q))));for(a=0,p-1,q=Col([Mod(a,p),Mod(1,p),Mod(0,p)]);if(q~*L*q==0,return(q)));q=Col([Mod(1,p),Mod(0,p),Mod(0,p)]);if(q~*L*q==0,return(q));return(0)};
reco(j,p)={my(v=getL22(Mod(j,p)),L,q,d,R,F,ig0);if(v==0,return(0));L=v[1];if(!matdet(L),return(0));q=pointL(L,p);if(q==0,return(0));for(i=1,3,d=if(i==1,[x,1,0]~,if(i==2,[x,0,1]~,[0,x,1]~));R=(d~*L*d)*q-2*(q~*L*d)*d;F=makeF(v,R);if(poldegree(F)==6&&poldegree(gcd(F,deriv(F)))==0,return(F)));return(0)};
for(k=1,5,p=[29,29,37,41,73][k];w=[12,17,6,9,27][k];rr=Mod(1+w,p);A=(rr+11/rr)/(8*Mod(w,p));B=(rr-11/rr)/2;j=A*A;F=reco(lift(j),p);if(!F,error("reco"));P=hyperellcharpoly(F);aa=-polcoeff(P,3)/2;ck(P==(x*x-aa*x+p)^2,"not square");print("p ",p," w ",w," r ",rr," j ",j," F ",lift(F)," poly ",P," a ",aa," delta ",aa^2-4*p," quartic factors ",factor(x^4-4*x^3+16*(1-j))));
