ck(q,s)=if(!q,error(s));
nn(p,n)={my(u=ffgen(ffinit(p,n,y),'u),q=p^n,ct=1+#polrootsmod(x+49*x^2+343*x^3,u),t,fv);for(k=0,q-1,t=sum(j=0,n-1,((k\p^j)%p)*u^j);fv=2*t^2+(t^3-19*t^2+20*t-8)*x+(49*t^2-147*t+98)*x^2+343*(t-1)*x^3;ct+=#polrootsmod(fv,u));ct;};
for(i=1,3,p=[3,19,31][i];if(p==3,next);ct=vector(3,j,nn(p,j));ps=vector(3,j,1+p^j-ct[j]);e1=ps[1];e2=(ps[1]^2-ps[2])/2;e3=(ps[3]-e1*ps[2]+e2*ps[1])/3;ord=1-e1+e2-e3+p*e2-p^2*e1+p^3;ck(ord==if(p==19,6320,32200),"exact Jacobian order");print(p," #C(F_{p^n}) ",ct," #J(Fp) ",ord," PASS"));
