E1=ellinit([0,-59,0,1312,-4864]);E2=ellinit([0,-82,0,1121,-5776]);E=ellinit([0,-7,0,-5,-1]);EE=ellinit([0,0,0,-1728,158976]);for(i=1,4,ec=[E1,E2,E,EE][i];print(ellglobalred(ec)[1]," rank ",ellrank(ec)," tors ",elltors(ec)));
print("exception field factorization ",nffactor(nfinit(y^2+5),x^4+10*x^2+8*x+17));
