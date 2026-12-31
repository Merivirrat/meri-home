read("relative.gp");
th0=dw*(th-t0)^2+ref.a2/3;ash=ref.a4-ref.a2^2/3;bsh=ref.a6-ref.a2*ref.a4/3+2*ref.a2^3/27;
{for(j=0,1,my(dj=myis(W8*d0^j),sn=if(j==0,"chen0.txt","chen1.txt"));for(i=1,#pre,my(p=pre[i][1],h=pre[i][2],Lq=select(q->q.f==1&&nfmodpr(T,aT,q)==h,Vec(idealprimedec(T,p))));if(!#Lq,next);my(vv=vector(#Lq,k,nfmodpr(T,dj,Lq[k])),tt=vector(#Lq,k,nfmodpr(T,myis(th0),Lq[k])),aa=nfmodpr(K,ash,pre[i][3]),S=select(x->prod(k=1,#Lq,issquare(vv[k]*(if(x==p,1,x^2-aa/9-2*x*tt[k]/3-2*tt[k]^2/9)))),[0..p]));write(sn,Str(p," ",h," 0 ",#S," ",concat(vector(#S,q,Str(S[q]," ")))))));}
