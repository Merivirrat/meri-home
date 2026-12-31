default(parisizemax,1000000000);
read("data-dual.gp");D=-3131;AA=pollead(D*P);F=AA^8*subst(D*P,x,x/AA);
count(p,d)={my(q=p^d,chi=0,rr=ffinit(p,d,z),gen=ffgen(rr),FF=Mod(1,p)*F);for(i=0,q-1,my(xx=sum(j=0,d-1,((i\p^j)%p)*gen^j),v=subst(FF,x,xx));if(v!=0,chi+=if(issquare(v),1,-1)));q+1+chi};
for(i=1,3,p=[11,13,19][i];Ns=vector(4,d,count(p,d));tr=vector(4,d,p^d+1-Ns[d]);e=vector(5);e[1]=1;for(k=1,4,e[k+1]=sum(j=1,k,(-1)^(j-1)*e[k-j+1]*tr[j])/k);pol=sum(j=0,4,(-1)^j*e[j+1]*x^(8-j))+sum(j=0,3,(-1)^j*e[j+1]*p^(4-j)*x^j);if(pol!=hyperellcharpoly(Mod(1,p)*F),error("polynomial mismatch ",p,pol));print([p,Ns,pol,subst(pol,x,1),valuation(subst(pol,x,1),2)]));
print("PASS direct counts");
