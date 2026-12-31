read("opp-recover.gp");
known(i,j,n)={my(t=d0*(i+j*A)/n,k=3*t,fk=subst(cf,x,k),s=-((ash-k^2)^2-8*k*bsh)/(8*fk),d=81/(4*fk),b=polresultant(RF,x-lift((th0-s)^2),y),c2=polcoef(b,2),c4=polcoef(b,1),c6=polcoef(b,0),u=(c4-c2^2/3)/d^2,v=(c6-c2*c4/3+2*c2^3/27)/d^3,un=81648*A-2083104,vn=-70462224*A+1134930960,m,h);m=v*un/(vn*u);if(!nfeltispower(BK,m,2,&h),error("not iso"));h=nfbasistoalg(BK,h);if(u!=h^4*un||v!=h^6*vn,error("not iso eqs"));print(["exact scale to original strictly verified v219 target",h]);};
for(i=1,#SURVIVORS,known(SURVIVORS[i][1],SURVIVORS[i][2],SURVIVORS[i][3]));
