P3=idealprimedec(TT,3)[1];B3=idealstar(TT,idealpow(TT,P3,7),2);if(idealval(TT,s,P3)!=1,error("uniformizer"));print(["U/U^7",B3.cyc]);
unitcode(h)={my(v=idealval(TT,h,P3),u=h/s^v,X=ideallog(TT,u,B3));vector(#X+1,i,if(i==1,v%3,if(B3.cyc[i-1]%3,0,X[i-1]%3)))};
ou(s0,d)={my(inc=Map(),ss=List(),si=List());for(n=0,80,my(v=vector(4,j,n\3^(j-1)%3),k=sum(j=1,4,v[j]*aT^(j-1)));for(b=0,1,if(b&&v[1],next);my(l=if(b,1-k*s0,k-s0),h=d*l/emb(norm4(l)*norm4(d)),cd=unitcode(h));if((vecsum(cd)==0)!=nfislocalpower(TT,P3,h,3),error("local Kummer mismatch",n,b));if(vecsum(cd)==0,if(b,listput(si,n),listput(ss,n)));mapput(inc,cd,if(mapisdefined(inc,cd),mapget(inc,cd)+1,1))));print(["ideallog independent",Vec(ss),Vec(si),"image",#inc]);[Vec(ss),Vec(si)]};
RR=ou(s,D9);

