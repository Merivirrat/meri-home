read("basic.gp");read("models-data.gp");
which=[[1336,9],[1912,9],[2280,9],[2392,9],[952,9],[952,81],[456,49],[616,49],[568,81],[568,9],[1528,9],[2296,9],[2488,9]];
for(k=1,#which,D=which[k][1];NN=which[k][2];for(i=1,#allmodels,r=allmodels[i];if(r[1]!=D,next);K=Kof(D);N=nK(K,r[6]);if(idealnorm(K,N)!=NN,next);pv=primevec(K,#r[7]);print("INPUT ",r[2]," ",if(D%4,D,D/4)," ",NN," 1 1000003 ",#pv);for(j=1,#pv,print(pv[j][1]," ",idealhnf(K,pv[j][5])[1,2]," ",r[7][j]));break));
