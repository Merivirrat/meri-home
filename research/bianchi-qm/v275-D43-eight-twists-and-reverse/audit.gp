read("fast.gp");
setrand(270);for(j=1,#S,my(pr=S[j],c=ctx(pr),k=0);for(i=1,24,my(v=nfbasistoalg(F,Col(vector(8,h,random(9)-4))),w=nfbasistoalg(F,Col(vector(8,h,random(9)-4))));if(!v||!w,next);if(coo(v*w,c)!=coo(v,c)+coo(w,c)||(!nfislocalpower(F,pr,v,3))!=(coo(v,c)!=0*coo(v,c)),error("oracle mismatch"));k++);print(["exact arithmetic checks",j,k]));
