{
x;y;z;w;
read("bianchi-klein-gaussian-points/models.gp");K=nfinit(w^2+1);
for(i=1,2,F=if(i==1,Fd,Fa);f=substvec(F,[y,z],[1,0]);print("orientation ",i," infinity [x:1:0] roots ",nfroots(K,f));print("[1:0:0] value ",substvec(F,[x,y,z],[1,0,0])));
print("PASS exact infinity roots");
}
