E=nfinit(y^2+3);s=Mod(y,E.pol);A=-1-3*s;B=(1-3*s)/3;p=A+B;q=A*B;a=A-B;eta0=q/conj(q);cc=eta0*conj(a)/a;L=-2*norm(p)+4*trace(q);m=L/norm(a);c=m+2;
if(m!=-386/31||trace(cc)!=-46/31||norm(cc)!=1,error("descent constants"));
H2=eta0*x^3;V2=a^2+L*H2+conj(a)^2*H2^2;if(V2/a^2!=1+m*cc*x^3+cc^2*x^6,error("dihedral model"));
F0=y^3-y^2-10*y+8;F=nfinit(F0);U=nfroots(F,31*x^3-93*x+46);if(#U!=3||F.disc!=961,error("cyclic cubic"));
EE=ellinit([0,9,0,6*c,c^2],F);Pt=vector(3);for(i=1,3,xx=c/(U[i]-2);sy=nfroots(F,x^2-(xx^3+9*xx^2+6*c*xx+c^2));if(#sy!=2,error("no witness"));Pt[i]=[xx,sy[1]];if(ellorder(EE,Pt[i])!=0||poldegree(lift(ellmul(EE,Pt[i],3)[1]))!=2,error("unexpected torsion")));print("F31 ",F.pol," discr ",F.disc," cubic conjugate x ",apply(z->z[1],Pt));
E0=ellinit([0,9,0,6*c,c^2]);EM=ellminimalmodel(E0);if(EM[1..5]!=[1,0,1,-63927,6678442]||ellrank(E0)[1..2]!=[1,1],error("rational rank"));if(elltors(EE)[1]!=3,error("torsion"));print("F31 rational model ",EM[1..5]," rank 1; F31 torsion order 3, witness order infinite");
