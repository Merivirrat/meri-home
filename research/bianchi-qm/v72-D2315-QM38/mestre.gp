ck(x,s)=if(!x,error(s));
sdata(B,k,j)={if(B==15,if(k==1,return([25,4*j^2+64*j+121,2^6*(j-1)^2*j,2^4*(j^4+72*j^3+174*j^2+8*j+1)]),return([5*(4*j+1),4*j^2+190*j-5,2^4*(j-1)^2*(j+3),2^4*(j^4+15*j^3+105*j^2+125*j+10)])));
 if(B==26,if(k==1,return([25*j^2-306*j+1305,2*(49*j^3+27*j^2-5913*j+23085),2^2*3^5*(j-1)^2*(j+3)^2,3^5*(3*j^6-2*j^5+13*j^4-92*j^3+2733*j^2+7038*j+2595)]),return([(5*j^2+12*j+15)^2,2*(7*j^2+12*j+9)*(7*j^4+60*j^3+144*j^2+108*j+297),2^2*3^5*(j-3)^2*(j-1)^2*(j^2-5)^2,3^5*(3*j^12-24*j^11+22*j^10+280*j^9-651*j^8-880*j^7+3348*j^6-848*j^5-2819*j^4+3336*j^3+2166*j^2-34632*j+42987)])));
 if(B==38,if(k==1,return([9*j^6-60*j^5+346*j^4-240*j^3+153*j^2-180*j+36,675*j^8-2016*j^7+2600*j^6-8064*j^5+11610*j^4-6048*j^3+3240*j^2+243,3^5*(j+1)^2*(j^2+1)^2*(j^2+3)^2*(j^2+j+2)^2,3^5*(3*j^18+12*j^17+61*j^16+160*j^15+525*j^14+1068*j^13+2612*j^12+4032*j^11+7533*j^10+8548*j^9+12532*j^8+9984*j^7+11971*j^6+6180*j^5+6792*j^4+2208*j^3+2592*j^2+576*j+435)]),return([9*j^3+46*j^2+393*j+576,81*j^4-836*j^3-6822*j^2-13068*j-13851,-3^5*(j-1)^2*j*(j+1)^2*(3*j+1)^2,3^5*(3*j^9+153*j^8+1077*j^7+2848*j^6+4149*j^5+2872*j^4+987*j^3+172*j^2+24*j+3)])));
 error("B,k");
};
getLs(B,k,j)={my(s=sdata(B,k,j),s2=s[1],s3=s[2],s5=s[3],s6=s[4],i1=2^13*3^5*s6^5/s5^6,i2=2^9*3^5*s2*s6^3/s5^4,i3=2^7*3^4*(4*s2*s6+s3*s5)*s6^2/s5^4,r4=i2/i1,r6=i3/i1,r10=1/i1,xx=8*(1+20*r4)/225,yy=16*(1+80*r4-600*r6)/3375,zz=-64*(-10800000*r10-9-700*r4+3600*r6+12400*r4^2-48000*r4*r6)/253125,l00=xx+6*yy,l01=6*xx^2+2*yy,l02=2*zz,l11=l02,l12=9*xx^3+4*xx*yy+6*yy^2,l22=6*xx^2*yy+2*yy^2+3*xx*zz,L=[l00,l01,l02;l01,l11,l12;l02,l12,l22]);[L,xx,yy,zz,i1,i2,i3]};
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
findnorm(M,n)={my(N=matsize(M)[1],A=matconcat([M,matrix(N,1);matrix(1,N),Mat(-n)]),v=qfsolve(A));ck(type(v)=="t_COL","finding norm failed");ck(v[N+1]!=0,"anisotropic M");v=v[1..N]/v[N+1];ck(v~*M*v==n,"norm verification");v};
isomref(L,B,Q)={my(di=[1,B,Q],s=matdet(L)/(B*Q),u=findnorm(L,s),V=matker(Mat(u~*L)),M=V~*L*V,v=V*findnorm(M,B*s),U=matker(matconcat([u~*L;v~*L])),z=U[,1],c=z~*L*z,p,rt);ck(c!=0&&issquare(Q*s/c,&rt),"last norm square");z*=rt;p=Mat([u,v,z]);ck(p~*L*p==s*matdiagonal(di),"isometry exact");p};
qpoint(D,a,b)={my(M=matdiagonal([1,-a,-b]),w=Mod(y,y^2+D),v,r,u,t,z);
 for(i=1,3,r=M;r[i,i]*=-D;v=qfsolve(r);if(type(v)=="t_COL",v[i]*=w;ck(v~*M*v==0,"axis qpoint");return(v)));
 v=qfsolve(matdiagonal([a,b,-a*b,D]));ck(type(v)=="t_COL"&&v[4]!=0,"embedding qfsolve");u=v[1]/v[4];z=v[2]/v[4];t=v[3]/v[4];ck(a*u^2+b*z^2-a*b*t^2==-D,"pure quaternion embedding");if(!t,r=[-w,u,z]~,r=[a*u*t-z*w,u*z-t*w,z^2-a*t^2]~);ck(r!=0*r&&r~*M*r==0,"explicit nonzero conic point");r
};
primitive(F)={my(co,den,gg);ck(poldegree(F)==6&&poldisc(F)!=0,"smooth reconstructed sextic");co=vector(7,i,[polcoef(lift(polcoef(F,i-1)),0,y),polcoef(lift(polcoef(F,i-1)),1,y)]);den=lcm(concat(vector(7,i,vector(2,j,denominator(co[i][j])))));co*=den;gg=gcd(concat(co));co/gg};
reco(B,D,k,j,m)={my(v=getLs(B,k,j),L=v[1],H=L*denominator(L)/gcd(concat(Vec(L*denominator(L)))),P=isomref(H,B,m*D),M=matdiagonal([1,B,m*D]),q=qpoint(D,-B,-m*D),d,G,R,F,co,best=0,siz=0,sz,qq);
 ck(q~*M*q==0&&P~*H*P==matdet(H)/(B*m*D)*M,"reference isometry");
 for(i=1,3,d=if(i==1,[x,1,0]~,if(i==2,[x,0,1]~,[0,x,1]~));G=(d~*M*d)*q-2*(q~*M*d)*d;R=P*G;ck(R~*L*R==0,"param exact");iferr(F=makeF(v,R);co=primitive(F);sz=vecmax(apply(abs,concat(co)));if(!siz||sz<siz,siz=sz;best=co),E,next));
 ck(siz,"no sextic");print("MESTRE ",[B,D,k,j,m,q,siz]);best
};
co=reco(38,2315,1,-2,3);ck(co==[[-17929294604135505920,1629267007675034624],[-112365451894919116800,-1044467490194299392],[33369545297424232320,-1129602707583709632],[11963587398884113280,135842340138449464],[-257903209940818980,31509253250879664],[-90428286069413040,474808517014962],[-1295960650310855,-39075644570872]],"exact reconstructed primitive coefficients");print("MESTRE EXACT ",co);
