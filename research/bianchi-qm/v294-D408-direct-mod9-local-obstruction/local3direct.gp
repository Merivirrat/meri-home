read("audit-mod9.gp");
P=select(q->q.e==6,Vec(idealprimedec(T,3)))[1];Th=3*th;
Ksc=vector(27,n,my(k=n-1,a0=k%3,b0=(k\3)%3,c0=k\9);aT^a0*(-2*aT-1)^b0*(3*aT+1)^c0);
vmax=0;hits=0;cnt=0;
{for(i=0,323,my(t=0,w);if(i<243,my(n=i);for(j=0,4,t+=(n%3)*aT^j;n=n\3);w=t-Th;vmax=max(vmax,idealval(T,w,P)),my(n=i-243);for(j=1,4,t+=(n%3)*aT^j;n=n\3);w=1-t*Th);for(j=1,27,cnt++;if(nfislocalpower(T,P,D9*w*Ksc[j],3),hits++;print(["hit",i,j]))));}
print(["direct cube tests",cnt,hits,"max finite valuation",vmax]);if(hits||vmax!=5,error("audit fail"));
