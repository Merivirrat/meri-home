read("bianchi-census-basic.gp");
oddlevels=0;hits=List();
for(j=1,#data,r=data[j];K=Kof(r[1]);N=nK(K,r[4]);nf=idealfactor(K,N);if(sum(k=1,matsize(nf)[1],nf[k,2]%2),oddlevels++);pv=primevec(K,#r[5]);for(i=1,#pv,P=pv[i][5];p=P.p;t=r[5][i];if(P.f==2&&P.e==1&&idealval(K,N,P)==0&&p>=5&&(t==0&&p%4==1||abs(t)==p&&p%3==1),listput(hits,[r[2],p,t]))));
ck(oddlevels==40&&#hits==0,"level shape and positive markers");
print("40 odd ideal-exponent labels; no positive good inert Schur markers in stored traces.");
