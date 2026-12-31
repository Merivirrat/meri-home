read("allowed.gp");
{for(i=1,#ALLOWED,my(r=ALLOWED[i],p=r[1],a=r[2],tr=r[3],f=Mod(1,p)*(z^3-z^2+(2*a-1)*z+a+3),A=List());for(t=0,p-1,my(g=polresultant(f,x-(z-Mod(t,p))^2,z));if(poldisc(g)!=0,my(E=ellinit(Vec([0,polcoef(g,2),0,polcoef(g,1),polcoef(g,0)]),p));if(ellap(E)^2==tr^2,listput(A,t))));if(poldisc(f)!=0,my(g=subst(f,z,x),E=ellinit([0,polcoef(g,2),0,polcoef(g,1),polcoef(g,0)],p));if(ellap(E)^2==tr^2,listput(A,p)));if(Set(Vec(A))!=Set(r[4]),error("local parameter set mismatch",p,a,Vec(A),r[4])););}
print(["independent GP all local parameter residues PASS",#ALLOWED]);
