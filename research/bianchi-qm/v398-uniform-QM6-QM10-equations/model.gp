\\ Generic exact QM10 model, with norm witness supplied by rational quaternary qfsolve.
\\ Run from this directory: gp -fq model.gp
delta=Mod(y,y^2+10);
sg(u)=subst(lift(u),y,-delta);
bg(s,t)={return(t^3*(s^2+2*s-10)*x^6-4*t^3*(3*s+4)*x^5+15*t^2*(3*s^2+2*s+2)*x^4-40*t^2*s*x^3+15*t*(-3*s^2+2*s-2)*x^2-4*t*(3*s-4)*x-(s^2-2*s-10));};
norm5(n)={my(q=matdiagonal([1,10,-50,5*n]),v=qfsolve(q),s=Mod(z,z^2+n));if(type(v)!="t_COL"||v~*q*v||!v[4],error("rational quadratic form failed ",n));my(R=v[1],S=v[2],L=v[3],Z=v[4],T=10*L^2-n*Z^2);if(!T,error("degenerate norm case"));my(b=((-10*L*S+s*R*Z)+(L*R+s*S*Z)*delta)/T,eta=(1+delta)/(1-delta));if(b*sg(b)!=5,error("bad norm"));for(i=0,4,if(b^2!=5&&b^2!=-5,return([b,v,i]));b*=eta);error("Hilbert90 chart");};
getmodel(n,A,B)={my(s=Mod(z,z^2+n),t=A^2/5,F);if(B^2+2*A^2!=-50||!A,error("nongeneric marking"));if(n==10,F=bg(B*s/10,t),my(wa=norm5(n),b=wa[1],f=bg(B*delta/10,t),r=A/b,c=5*b/A^3,h=c*r^3,w=-t^3*c^2,e=1+1/w,k=1+h);if(r*sg(r)!=t||hgcheck(h,w,e,k)==0,error("Hilbert 90"));if(sum(i=0,6,sg(polcoef(f,i))*x^i)!=-t^3*sum(i=0,6,polcoef(f,i)*x^(6-i)/t^i),error("BG identity"));F=k^2*e/(2*delta)^6*sum(i=0,6,polcoef(f,i)*(delta+x)^i*(delta-x)^(6-i)/r^i);for(i=0,6,if(sg(polcoef(F,i))!=polcoef(F,i),error("coefficient not K-rational")));F=sum(i=0,6,polcoef(lift(polcoef(F,i)),0)*x^i));if(poldegree(F)<5||!poldisc(F),error("not a smooth binary sextic"));return(F);};
hgcheck(h,w,e,k)={return(e&&k&&h*sg(h)==1&&w*sg(w)==1&&sg(e)==w*e&&sg(k)*h==k);};
cw(v)={return([0,-v[3],v[2];v[3],0,-v[1];-v[2],v[1],0])};
rot(H)={my(v=Col(H[2..4]),a=H[1]);return((a^2-v~*v)*matid(3)+2*v*v~+2*a*cw(v));};
packet(n,U,H)={my(s=Mod(z,z^2+n),a=U[1],b=U[2],c=U[3],V=rot(H)*Col([a*c+s*b,b*c-s*a,-a^2-b^2]),A=5*(V[2]+V[3])/(V[2]-V[3]),B=10*V[1]/(V[2]-V[3]));return(getmodel(n,A,B));};
ns=[2,3,5,13,17,35,57,1697];us=[[0,1,1],[1,1,1],[0,1,2],[0,2,3],[0,1,4],[1,3,5],[2,2,7],[0,4,41]];hs=[[0,1,0,1],[0,1,1,3],[0,1,0,2],[0,1,0,1],[0,1,0,3],[0,0,3,2],[0,0,0,1],[0,1,2,1]];
{for(i=1,#ns,my(n=ns[i],F=packet(n,us[i],hs[i]));print(["model verified",n,norm5(n)[2..3],poldegree(F)]));}
\\ Check the δ in K branch separately; here no claim of full residual image is needed.
{my(n=10,F=packet(n,[0,1,3],[1,0,0,0]));print(["direct model verified",n,poldegree(F)]);}
\\ A larger independent norm-only sweep, not a scope of newly identified Hecke labels.
{my(N=0);for(n=1,2000,if(!issquarefree(n)||n==10,next);my(d=quaddisc(-n));if(kronecker(d,2)==1||kronecker(d,5)==1,next);my(b=norm5(n)[1]);if(b*sg(b)!=5,error("batch norm"));N++);print(["all eligible n <= 2000 except direct n=10",N]);}
