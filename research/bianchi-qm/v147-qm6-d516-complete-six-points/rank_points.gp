\\ Exact point/lower-rank certificate, no point search.
read("rank_descent.gp");
pointmask(q,prds)={for(i=1,#prds,if(#nfroots(nf,x^2-q/prds[i]),return(i-1)));error("missing squareclass")};
cert(ind,tw,xys,expected,order_checks)={
 my(dat=[[R11,R12],[R21,R22]][ind][tw+1],P=[y^3+4*y-2,y^3+9*y-8][ind],ep=dat[1],nG=#dat[2],E,prds,bas,pc,xx,yy,ors,Q,r);
 nf=nfinit(P);E=ellinit([0,2*ep,0,-3*ep^2,0],nf);
 prds=vector(2^nG,k,Mod(prod(i=1,nG,if(bittest(k-1,i-1),dat[2][i],1)),P));
 bas=vector(2*nG);
 for(i=1,#order_checks,
  ors=vector(#idealprimedec(nf,order_checks[i][1]),j,ellcard(E,idealprimedec(nf,order_checks[i][1])[j]));
  if(!setsearch(Set(ors),order_checks[i][2]),error("reduction order"));print("good reduction ",order_checks[i]);
 );
 pc=pointmask(-3,prds)+2^nG*pointmask(-ep,prds);bas=ins(bas,pc);
 if(ep==1,
  if(!ellisoncurve(E,[3,6])||ellmul(E,[3,6],2)!=[1,0]||ellmul(E,[3,6],4)!=[0],error("4 torsion"));
  pc=pointmask(3,prds)+2^nG*pointmask(2,prds);bas=ins(bas,pc),
  pc=pointmask(ep,prds);bas=ins(bas,pc)
 );
 if(rk(bas)!=2,error("torsion 2-descent rank"));
 for(i=1,#xys,
  xx=nfbasistoalg(nf,Col(xys[i][1]));yy=nfbasistoalg(nf,Col(xys[i][2]));
  if(yy==0||!ellisoncurve(E,[xx,yy]),error("point equation"));
  pc=pointmask(xx,prds)+2^nG*pointmask(xx-ep,prds);
  if(pc!=expected[i]||contains(bas,pc),error("unexpected point Kummer class"));
  bas=ins(bas,pc);print("point ",xys[i]," Kummer mask ",pc," dimension ",rk(bas));
 );
 if(rk(bas)!=valuation(#dat[3],2),error("rank not sharp"));
 print("EXACT case ",[ind,tw]," rank ",rk(bas)-2);
};
cert(1,1,[[[-3,6,0],[36,0,-12]]],[283],[[11,8],[17,16],[41,36]]);
cert(2,0,[[[-3,4,-2],[24,-8,-2]]],[513],[[17,16],[23,32],[31,24]]);
cert(2,1,[[[-33,-6,15],[288,-126,0]],[[-9/2,1/2,5/4],[393/4,13/4,-271/8]]],[402,384],[[17,20],[23,32],[31,40]]);
