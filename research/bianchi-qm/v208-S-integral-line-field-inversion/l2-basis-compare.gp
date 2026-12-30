P=x^6-2*x^5-166*x^4+628*x^3+10845*x^2-88538*x+190306;
G80=read("l2-basis80.log");G160=read("l2-basis160.log");print(vector(7,i,Mod(G80[i]/G160[i],P)==1));print("first fundamental inverted? ",Mod(G80[5]*G160[5],P)==1);
