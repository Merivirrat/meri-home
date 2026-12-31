K=bnfinit(y^2+29,1);P=idealprimedec(K,2)[1];Q=idealprimedec(K,29)[1];if(!bnfcertify(K),error("certify"));
test(e,other)={my(R=bnrinit(K,idealmul(K,idealpow(K,P,e),other),1),cy=R.cyc,n=#cy,M=bnrgaloismatrix(R,-y),ns=vector(n,i,idealnorm(K,R.gen[i])),etav,cs=List(),row,oc);
etav=apply(v->kronecker(-8,numerator(v))*kronecker(-8,denominator(v)),ns);if(vecmin(abs(etav))==0,return(0));
forvec(V=vector(n,i,[0,cy[i]-1]),row=vector(n,i,V[i]/cy[i])*(M-matid(n));if(vector(n,j,frac(row[j]))==apply(v->(1-v)/4,etav),listput(cs,V)));
if(#cs,oc=apply(c->lcm(vector(n,i,denominator(c[i]/cy[i]))),Vec(cs));print([e,cy,M,etav,"solutions",#cs,"minorder",vecmin(oc),"sample",cs[vecsearch(oc,vecmin(oc))]]),print([e,cy,etav,"no solution"]));};
for(e=4,8,test(e,Q))
R=bnrinit(K,idealmul(K,idealpow(K,P,5),Q),1);cy=R.cyc;w=[21,3,0];ns=vector(#cy,i,idealnorm(K,R.gen[i]));M=bnrgaloismatrix(R,-y);etav=apply(v->kronecker(-8,numerator(v))*kronecker(-8,denominator(v)),ns);if(vector(#cy,j,frac((vector(#cy,i,w[i]/cy[i])*(M-matid(#cy)))[j]))!=apply(v->(1-v)/4,etav),error("ray equation"));
top=vector(#cy,i,(-1)^lift(Mod(8*w[i]/cy[i],2)));if(top!=apply(n->kronecker(29,numerator(n))*kronecker(29,denominator(n)),ns),error("top character"));print("chosen ",w," conductor ",bnrconductor(R,w)," top=chi29 ",top);print("PASS");
