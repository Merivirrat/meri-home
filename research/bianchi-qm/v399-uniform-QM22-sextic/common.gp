ly(j)={my(s2=(j-1)^2*(9*j+64),s3=(j-1)^2*(351*j^2-782*j+539),s5=3^5*(j-1)^4*j*(j+1)^2,s6=3^5*(j-1)^4*(3*j^5+5*j^4+23*j^3+10*j^2+4*j+3),i1=2^13*3^5*s6^5/s5^6,i2=2^9*3^5*s2*s6^3/s5^4,i3=2^7*3^4*(4*s2*s6+s3*s5)*s6^2/s5^4);[1,i2/i1,i3/i1,1/i1];};
mestre(I)={my(r4=I[2]/I[1]^2,r6=I[3]/I[1]^3,r10=I[4]/I[1]^5,xx=8*(1+20*r4)/225,yy=16*(1+80*r4-600*r6)/3375,zz=-64*(-10800000*r10-9-700*r4+3600*r6+12400*r4^2-48000*r4*r6)/253125,l00=xx+6*yy,l01=6*xx^2+2*yy,l02=2*zz,l11=l02,l12=9*xx^3+4*xx*yy+6*yy^2,l22=6*xx^2*yy+2*yy^2+3*xx*zz,L=[l00,l01,l02;l01,l11,l12;l02,l12,l22]);[L,xx,yy,zz];};
cub(M,U,V,W)={my(xx=M[2],yy=M[3],zz=M[4]);
 my(c1=12*xx*yy-2*yy/3-4*zz);
 my(c2=-18*xx^3-12*xx*yy-36*yy^2-2*zz);
 my(c3=-9*xx^3-36*xx^2*yy-4*xx*yy-6*xx*zz-18*yy^2);
 my(c4=c3);
 my(c5=-54*xx^4-36*xx^2*yy-36*xx*yy^2-6*xx*zz-4*yy^2-24*yy*zz);
 my(c6=-27*xx^4/2-72*xx^3*yy-6*xx^2*yy-9*xx^2*zz-39*xx*yy^2-36*yy^3-2*yy*zz);
 my(c7=-27*xx^4-18*xx^2*yy-6*xx*yy^2-8*yy^2/3+2*yy*zz);
 my(c8=9*xx^3*yy-27*xx^2*zz+6*xx*yy^2+18*yy^3-8*yy*zz);
 my(c9=-81*xx^5/2-27*xx^3*yy-9*xx^2*yy^2-4*xx*yy^2+3*xx*yy*zz-6*zz^2);
 my(c10=27*xx^4*yy/2-27*xx^3*zz/2+9*xx^2*yy^2+3*xx*yy^3-6*xx*yy*zz+4*yy^3/3-10*yy^2*zz);
 return(c1*U^3+c2*U^2*V+c3*U^2*W+c4*U*V^2+c5*U*V*W+c6*U*W^2+c7*V^3+c8*V^2*W+c9*V*W^2+c10*W^3);
};

qnorm(d,m,n)={my(s=Mod(z,z^2+n),de=Mod(y,y^2+d),q=matdiagonal([1,d,-d*m,m*n]),v=qfsolve(q));if(type(v)!="t_COL"||v~*q*v||!v[4],error("qfsolve"));my(R=v[1],S=v[2],L=v[3],Z=v[4],T=d*L^2-n*Z^2,b=((-d*L*S+s*R*Z)+(L*R+s*S*Z)*de)/T);if(b*subst(lift(b),y,-de)!=m,error("norm"));return(b);};

