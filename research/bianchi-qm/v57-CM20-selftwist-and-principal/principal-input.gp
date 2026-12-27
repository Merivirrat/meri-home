read("basic.gp");read("models-data.gp");
for(i=1,#allmodels,r=allmodels[i];if(r[2]=="2.0.616.1-49.1-d",K=Kof(r[1]);N=nK(K,r[6]);pv=primevec(K,#r[7]);print("154 49 1 1000003 ",#pv);for(j=1,#pv,print(pv[j][1]," ",idealhnf(K,pv[j][5])[1,2]," ",r[7][j]));break));
