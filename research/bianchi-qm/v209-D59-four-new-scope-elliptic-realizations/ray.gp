default(parisizemax,8000000000);
K=bnfinit(y^2-y+15,1);print("class group ",K.clgp);S=idealprimedec(K,2);print("2 ",S);R=bnrinit(K,2,1);print("ray ",R.cyc," order ",R.no);for(i=1,1,L=bnrclassfield(R,3,2);print("classfields ",L));
