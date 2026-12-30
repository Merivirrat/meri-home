E1=ellinit([0,19,0,48,-676]);E2=ellinit([0,-24,0,-3211,-57122]);EE=ellinit([0,1,0,-16,-32]);
for(i=1,3,E=[E1,E2,EE][i];print("conductor=",ellglobalred(E)[1]," rank=",ellrank(E)," tors=",elltors(E)));
print("exception field factorization: ",nffactor(nfinit(y^2+5),x^4-46*x^2-40*x+309));
