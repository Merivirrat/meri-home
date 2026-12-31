"""Independent finite-field check of all local residue tables using Newton sums,
rather than shifting the cubic and expanding the square-root resultant."""
import json,subprocess
from pathlib import Path
D=json.loads(Path("field-data.json").read_text())
code=r'''
#include <iostream>
#include <vector>
#include <set>
using namespace std;
int mod(long long x,int p){x%=p;return x<0?x+p:x;}
int main(){int p,a,b,c,tr,n;long long count=0;
while(cin>>p>>a>>b>>c>>tr>>n){set<int> expected, actual;for(int i=0,x;i<n;i++){cin>>x;expected.insert(x);}
vector<int> chi(p,-1);chi[0]=0;for(int i=1;i<p;i++)chi[(long long)i*i%p]=1;
int tr0=0;for(int x=0;x<p;x++)tr0-=chi[mod((long long)x*x*x+(long long)c*x*x+b*x+a,p)];
if(tr0*tr0==tr*tr)actual.insert(p);
long long s[7]={3,-c,0,0,0,0,0};s[2]=mod(-c*s[1]-2*b,p);s[3]=mod(-c*s[2]-b*s[1]-3*a,p);
for(int k=4;k<=6;k++)s[k]=mod(-c*s[k-1]-b*s[k-2]-a*s[k-3],p);
int iv2=(p+1)/2,iv3=1;while(3*iv3%p!=1)iv3++;
int C[7][7]={{0}};for(int i=0;i<=6;i++){C[i][0]=C[i][i]=1;for(int j=1;j<i;j++)C[i][j]=C[i-1][j-1]+C[i-1][j];}
for(int t=0;t<p;t++){long long r[7]={1};for(int k=1;k<=6;k++)r[k]=mod(r[k-1]*(-t),p);
long long H[4]={3,0,0,0};for(int k=1;k<=3;k++)for(int j=0;j<=2*k;j++)H[k]=mod(H[k]+C[2*k][j]*s[j]*r[2*k-j],p);
int A=H[1],B=mod((A*A-H[2])*iv2,p),D=mod((H[3]-A*H[2]+B*A)*iv3,p);
long long discriminant=mod((long long)A*A*B*B-4LL*B*B*B-4LL*A*A*A*D-27LL*D*D+18LL*A*B*D,p);
if(!discriminant)continue;
int ap=0;for(int x=0;x<p;x++)ap-=chi[mod((long long)x*x*x-(long long)A*x*x+(long long)B*x-D,p)];
if(ap*ap==tr*tr)actual.insert(t);}
if(actual!=expected){cerr<<"FAIL "<<p<<" "<<a<<" "<<b<<" "<<c<<" "<<tr<<" expected "<<expected.size()<<" actual "<<actual.size()<<endl;return 1;}count++;
}cout<<"PASS independent Newton-sum finite-field tables: "<<count<<endl;}
'''
Path("audit-allowed.cpp").write_text(code)
lines=[]
for rec in D:
 for line in Path("allowed-"+rec["label"]+".txt").read_text().splitlines():
  p,r,tr,n,*allow=map(int,line.split())
  c=[(u+v*r)%p for u,v in rec["coeff"]]
  assert c[3]==1 and p>3
  lines.append(" ".join(map(str,[p,*c[:3],tr,n,*allow])))
subprocess.run(["g++","-O3","audit-allowed.cpp","-o","audit-allowed"],check=True)
subprocess.run(["./audit-allowed"],input="\n".join(lines)+"\n",text=True,check=True)
