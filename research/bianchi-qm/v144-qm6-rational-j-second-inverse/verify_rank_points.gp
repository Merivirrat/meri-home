\\ Exact Kummer rank lower bounds for D91 and D516.
read("cubic_selmer.gp");
pmask(nf,gvals,q)={for(i=1,#gvals,if(#nfroots(nf,x^2-Mod(q,nf.pol)/Mod(gvals[i],nf.pol)),return(i-1)));error("not in S-squareclasses")};
verify_pts(label,R,pts)={
 my(nf=R[1],dd=R[2],gvals=R[4],nG=#R[3],E=ellinit([0,2*dd,0,-3*dd^2,0],nf),bas=vector(2*nG),Q,code);
 bas=ins(bas,pmask(nf,gvals,-3)+2^nG*pmask(nf,gvals,-dd));
 if(dd==1,if(ellorder(E,[3,6])!=4,error("expected torsion4"));bas=ins(bas,pmask(nf,gvals,3)+2^nG*pmask(nf,gvals,2)),bas=ins(bas,pmask(nf,gvals,dd)));
 if(rk(bas)!=2,error("torsion image"));
 for(i=1,#pts,
 Q=vector(2,k,nfbasistoalg(nf,Col(pts[i][k])));if(!ellisoncurve(E,Q),error("not point"));
 code=pmask(nf,gvals,Q[1])+2^nG*pmask(nf,gvals,Q[1]-dd);
 if(contains(bas,code),error("dependent Kummer class"));bas=ins(bas,code);
 print(label," point ",pts[i]," masks pair ",[code%2^nG,code\2^nG]," rank lower ",rk(bas)-2," torsion order ",ellorder(E,Q));
 );
 if(rk(bas)!=valuation(R[5],2),error("lower not equal upper"));
 print("EXACT RANK ",label," = ",rk(bas)-2);
};
verify_pts("D91 z",R91a,[]);
verify_pts("D91 Dz",R91b,[[[-3,6,0],[36,0,-12]]]);
verify_pts("D516 z",R516a,[[[-3,4,-2],[24,-8,-2]]]);
verify_pts("D516 Dz",R516b,[[[-33,-6,15],[288,-126,0]],[[-9/2,1/2,5/4],[393/4,13/4,-271/8]]]);
