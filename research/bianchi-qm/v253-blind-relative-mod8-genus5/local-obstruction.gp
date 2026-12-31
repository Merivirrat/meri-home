read("relative.gp");
th0=dw*(th-t0)^2+ref.a2/3;ash=ref.a4-ref.a2^2/3;aa=myis(ash);tb=myis(th0);DD=myis(W8*d0);wv=select(w->nfmodpr(T,aT,w)==0,Vec(idealprimedec(T,2)));if(sum(k=1,#wv,wv[k].e*wv[k].f)!=3,error("wrong prime restriction"));
print(["places of T over (2,a)",vector(#wv,k,[k,wv[k].e,wv[k].f,idealhnf(T,wv[k])])]);
decide(b)={my(chart=b[1],u=b[2],n=b[3],A2=if(chart,DD*(-aa-2*tb^2),9*DD),B2=-6*DD*tb,C2=if(chart,9*DD,DD*(-aa-2*tb^2)),F=A2*u^2+B2*u+C2,der=2*A2*u+B2);for(k=1,#wv,my(w=wv[k],e=w.e,V=if(F,idealval(T,F,w),10^8),L=min(if(der,idealval(T,der,w),10^8)+n*e,idealval(T,A2,w)+2*n*e));if(F&&L>V+2*e&&!nfislocalpower(T,w,F,2),print(["excluded",if(chart,"u=1/t","t"),u,2^n,k,e,V,L,2*e]);return(1)));0;};
todo=List([[0,0,1],[0,1,1],[1,0,1]]);num=0;maxn=0;
{while(#todo,my(b=todo[#todo]);listpop(todo,#todo);if(decide(b),num++;maxn=max(maxn,b[3]),if(b[3]>5,error("incomplete cover"));listput(todo,[b[1],b[2],b[3]+1]);listput(todo,[b[1],b[2]+2^b[3],b[3]+1])));}
if(num!=6,error("different disk count"));print(["PASS no alternate-orientation K_v-point, exhausts P¹(Q₂)",num,"max modulus",2^maxn]);
