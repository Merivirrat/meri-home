paircoord(v)=Col([unitpart(v[1]),polcoef(cor(v[2]),1,t)]);
G2=Mat([paircoord(GV[1][2]),paircoord(GV[2][2])]);GA=matrix(2,2,i,j,if(i==j,unitpart(GV[i][1]),unitpart(GV[3][1]-GV[1][1]-GV[2][1])/2));qht(v)={my(c=G2^(-1)*paircoord(v));(c~*GA*c)};
out(c)=unitpart(c);
{print("det valuation ",valuation(matdet(G2),5)," normalized ",lift(Mod(lift(matdet(G2)/25),5)));for(i=1,3,my(pos=PV[i],k2=glob(elladd(Em,pos,pos)));print("height doubling ",i," ord ",vv(k2[1]-4*GV[i][1])," log add ",vv(vecsum(GV[i][2]))));}
{P0g=ellchangepoint(pt(1,4),tr);pp0=glob(P0g);print("P0 direct height validation ",vv(pp0[1]-qht(pp0[2]))," index2 ",pp0[3]);}
ev(z,yv)={my(r=vector(3,i,padloc(ellchangepoint([c*HH[i]*z/(HH[i]*z-1)^2,c*yv/(3*(HH[i]*z-1)^3)],tr))),lp=2*(LCu(vector(3,i,r[i][1]))+LC(vector(3,i,r[i][2])))/M^2-2*LCu(vector(3,i,1-HH[i]*z)),hq=qht(vector(3,i,r[i][3])));out(lp-hq)};
es(z)={my(u=sqrt(normcurve(z)+O(5^N)));if(lift(Mod(lift(u),5))!=4,u=-u);ev(z,u);};
{v0=es(1);print("P0 qc=",v0," chi uniformizers ",apply(a->out(LCf(a)),pi2));for(i=0,24,my(val=es(1+5*i)-v0);print("QC5 ",i," ",lift(Mod(lift(val/5),125))));}
