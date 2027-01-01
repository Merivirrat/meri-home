x;y;a;t;
read("bianchi-dyadic-A4-screen/scope-models.gp");read("bianchi-local-orientation-isogeny/data.gp");
{
for(kk=1,2,DD=[31,59][kk];K=nfinit(t^2-t+(DD+1)/4);b=Mod(t,K.pol);S=if(DD==31,S31,S59);W=if(DD==31,ISO31,ISO59);C=List();C3=0;C5=0;
for(j=1,#W,label=W[j][1];p=W[j][2];row=select(z->z[1]==label,S);if(#row!=1||kronecker(p,7)!=-1,error("scope/degree"));E=ellinit(subst(row[1][2],a,b),K);M=ellisomat(E,p,0);if(M[1][1][1]!=[-E.c4/48,-E.c6/864],error("source short curve"));ii=select(k->M[2][1,k]==p,vector(#M[1],k,k));if(#ii<1,error("no actual prime-degree isogeny"));i=ii[1];AB=M[1][1][1];AB2=M[1][i][1];F=M[1][i][2];P=F[1];Q=F[2];G=F[3];
 if(poldegree(P,x)!=p||poldegree(G,x)!=(p-1)\2||poldegree(gcd(P,G),x)!=0||poldegree(Q,y)!=1,error("map degree or shape"));
 R=polcoef(Q,1,y);S0=polcoef(Q,0,y);if(2*R*S0-R^2*(E.a1*x+E.a3)!=0 || (x^3+E.a2*x^2+E.a4*x+E.a6)*R^2+S0^2 != P^3+AB2[1]*P*G^4+AB2[2]*G^6,error("isogeny equation"));
 if(poldegree(R,x)<3*poldegree(G,x),error("infinity"));if(4*AB2[1]^3+27*AB2[2]^2==0,error("singular target"));
 listput(C,[label,p,liftall(E[1..5]),liftall(AB2),liftall([P,Q,G])]);if(p==3,C3++,if(p==5,C5++,error("unexpected p")));print("PASS exact original-to-short curve identity, origin-preserving degree ",p," D",DD," ",label);
);
print("D",DD," exact degree3 ",C3," degree5 ",C5);
write("bianchi-local-orientation-isogeny/maps.gp","MAP",DD,"=",Vec(C),";\n");
);
}
