{
read("bianchi-dyadic-A4-screen/v217.gp");
X=vector(#Labs,k,[Labs[k],Models[k]]);
read("bianchi-dyadic-A4-screen/extra59.gp");
S59=concat(X,Xextra);
read("bianchi-dyadic-A4-screen/v219.gp");
S31=vector(#Labs,k,[Labs[k],Models[k]]);
for(j=1,3,read(Str("bianchi-dyadic-A4-screen/v",[213,214,216][j],".gp"));S31=concat(S31,vector(#M,k,[M[k][1],[0,subst(M[k][2],y,a),0,subst(M[k][3],y,a),0]])));
if(#S59!=100||#S31!=232,error("scope count ",[#S59,#S31]));
if(#Set(vector(#S59,k,S59[k][1]))!=100||#Set(vector(#S31,k,S31[k][1]))!=232,error("duplicate"));
print("S59=",S59,";");print("S31=",S31,";");
}
