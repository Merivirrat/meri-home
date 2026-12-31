read("source.gp");
U=352428068568973281986913694159;V=314555069389461057915003356797;
{my(n=0);for(i=1,#R,my(w=R[i],p=w[1],h=w[2],A=w[3],f=Mod(1,p)*(x^3-x^2+(2*h-1)*x+h+3),t=(U+V*h)%p,g=f*subst(f,x,t-x),P);if(poldisc(g)==0,error("singular",w));P=liftall(hyperellcharpoly(g));if((-polcoef(P,3)-2*A)%8||(polcoef(P,2)-(A^2+2*p))%8,error("wrong residue",w,t,P));n++);print(["direct integral witness passed all exact E^2 mod8 at good reductions",n]);}
