mf=mfinit([225,2],0);f=mfeigenbasis(mf)[6];g=mftwist(f,-3);if(mfisCM(f)!=-15,error("CM"));B=mfsturm([225,2]);a=mfcoefs(f,B);b=mfcoefs(g,B);if(sum(i=1,#a,subst(lift(a[i]),y,1-Mod(y,y^2-y-1))==b[i])!=#a,error("inner twist"));print("Sturm ",B," exact inner twist");
K=bnfinit(y^2-y+1,1);
pv=List();forprime(p=2,3000,DD=idealprimedec(K,p);for(i=1,#DD,P=DD[i];listput(pv,[p^P.f,idealhnf(K,P)[1,2],p,P.f])));pv=vecsort(Vec(pv));
read("target-data.gp");
cnt=0;for(i=1,#aps,p=pv[i][3];if(p==3||p==5,next);c=mfcoef(f,p);tr=lift(if(pv[i][4]==1,c,c^2-2*p));if(type(tr)=="t_POL",if(poldegree(tr)>0,error("not rational"));tr=polcoeff(tr,0));if(tr!=aps[i],error("trace mismatch",i,p,tr,aps[i]));cnt++);print("SOURCE match ",cnt," exact good traces; source length ",#aps);
