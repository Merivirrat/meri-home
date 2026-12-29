\\ D680 genus-five inverse model and quotient ranks; PARI/GP 2.17.2.
f1=u^2+1;f2=u^2+2*u+5;f3=u^2-2*u+5;
jac(g)={my(a=polcoeff(g,4),b=polcoeff(g,3),c=polcoeff(g,2),d=polcoeff(g,1),e=polcoeff(g,0),ii,jj);ii=12*a*e-3*b*d+c^2;jj=72*a*c*e+9*b*c*d-27*a*d^2-27*b^2*e-2*c^3;return(ellminimalmodel(ellinit([-27*ii,-27*jj])))};
result_rank(E)={my(r=ellrank(E));if(r[1]!=r[2],error("rank undetermined"));return(r)};
pairrQ=0;pairrK=0;do_pairs()={for(i=1,3,
 g=[34*f1*f2,5*f1*f3,170*f2*f3][i];E=jac(g);T=ellminimalmodel(elltwist(E,-680));r=result_rank(E);rt=result_rank(T);
 pairrQ+=r[1];pairrK+=r[1]+rt[1];
 print("pair ",i," g=",g," E=",E[1..5]," rank/tors=",r," / ",elltors(E)," twist=",T[1..5]," rank/tors=",rt," / ",elltors(T));
)};
do_pairs();
print("pair ranks Q,K total=",pairrQ,",",pairrK);
E1=ellinit([0,-14,0,124,-200]);E2=ellinit([0,-62,0,700,-5000]);
triplerQ=0;triplerK=0;do_triple()={for(i=1,2,
 E=[E1,E2][i];T=ellminimalmodel(elltwist(E,-680));r=result_rank(E);rt=result_rank(T);
 triplerQ+=rt[1];triplerK+=r[1]+rt[1];
 print("Hill-Lawson elliptic ",i," E=",E[1..5]," rank/tors=",r," / ",elltors(E)," Delta twist=",T[1..5]," rank/tors=",rt," / ",elltors(T));
)};
do_triple();
print("Total genus-five inverse ranks Q,K=",pairrQ+triplerQ,",",pairrK+triplerK);
