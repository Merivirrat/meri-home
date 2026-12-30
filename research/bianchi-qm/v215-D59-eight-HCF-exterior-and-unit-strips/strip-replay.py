from pathlib import Path
import ast,itertools,math
groups={}
for line in Path('log-tables.log').read_text().splitlines():
 if line.startswith('GROUP'):
  _,k,_,n=line.split();k=int(k);groups[k]={'n':int(n),'log':{},'allow':{},'pair':{}}
 elif line.startswith('ARCH '):groups[k]['arch']=ast.literal_eval(line[5:])
 elif line.startswith('LOG '):
  p,i,L=ast.literal_eval(line[4:]);groups[k]['log'][p,i]=L
 elif line.startswith('ALLOW '):
  p,i,A=ast.literal_eval(line[6:]);groups[k]['allow'][p,i]=set(A)
 elif line.startswith('PAIR '):
  p,i,A=ast.literal_eval(line[5:]);groups[k]['pair'][p,i]=A
def perms(t):return sorted(set(itertools.permutations(t)))
def v2(intflag):return ([(a,b,12-a-b) for a in range(13) for b in range(13-a)] if intflag else [])+[x for k in range(1,17) for x in perms((12+2*k,-k,-k))]
def v17(intflag):return ([(0,0,0)] if intflag else [])+[x for k in range(1,13) for x in perms((2*k,-k,-k))]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def modoff(L,s,ctr,c):return dot(L[:len(s)],s)+L[-3]*ctr[0]+L[-2]*ctr[1]+L[-1]*c
def mul(x,y,p):
 a,b=x;c,d=y;return ((a*c-15*b*d)%p,(a*d+b*c+b*d)%p)
for side,g in groups.items():
 n=g['n'];m=n-3;arch=g['arch'];u=[r[-3] for r in arch];v=[r[-2] for r in arch];aa=dot(u,u);bb=dot(u,v);cc=dot(v,v);det=aa*cc-bb*bb
 basis={}
 l1,l2=g['log'][5,1],g['log'][5,2]
 for x in range(-40,41):
  for y in range(-40,41):
   key=((l1[-3]*x+l1[-2]*y)%124,(l2[-3]*x+l2[-2]*y)%124)
   basis.setdefault(key,[]).append((x,y))
 allowed=list(itertools.product(sorted(g['allow'][5,1]),sorted(g['allow'][5,2])))
 SS=[a+b for a in v2(True) for b in v17(True)] if side==1 else [a+(b[0],b[1],c[0],b[2],c[1],c[2]) for a in v2(False) for b in v17(False) for c in v17(False)]
 print('GROUP',side,'valuation sets',len(SS),flush=True)
 tested=[0]*4;out=[]
 def fieldtest(p,e):
  h=[]
  for i in (1,2,3):
   idx=dot(g['log'][p,i],e)%(p*p-1);h.append(g['pair'][p,i][idx])
  s=[sum(t[j] for t in h)%p for j in (0,1)]
  if s!=[(-48)%p,0]:return False
  return mul(mul(h[0],h[1],p),h[2],p)==((-4096)%p,0)
 for s in SS:
  y0=[dot(r[:m],s) for r in arch]
  wu,wv=dot(u,y0),dot(v,y0)
  ctr=(round(-(cc*wu-bb*wv)/det),round(-(-bb*wu+aa*wv)/det))
  off751=[modoff(g['log'][7,i],s,ctr,0)%342 for i in (1,2)]
  base=[y0[i]+ctr[0]*u[i]+ctr[1]*v[i] for i in range(3)]
  for c in (0,1):
   o1=modoff(l1,s,ctr,c)%124;o2=modoff(l2,s,ctr,c)%124
   off7=[(off751[i]+g['log'][7,i+1][-1]*c)%342 for i in (0,1)]
   for a,b in allowed:
    for x,y in basis.get(((a-o1)%124,(b-o2)%124),()):
     tested[0]+=1
     if any((off7[i-1]+g['log'][7,i][-3]*x+g['log'][7,i][-2]*y)%342 not in g['allow'][7,i] for i in (1,2)):continue
     tested[1]+=1
     vals=sorted((base[i]+u[i]*x+v[i]*y for i in range(3)),reverse=True)
     if vals[0]-vals[1]>math.log(8)+1e-8:continue
     tested[2]+=1
     e=s+(ctr[0]+x,ctr[1]+y,c)
     if not fieldtest(11,e):continue
     if not fieldtest(13,e):continue
     tested[3]+=1;out.append(e)
 print('counts p5,p7,strip,p11+p13',tested,'unique',len(set(out)),flush=True)
 for e in sorted(set(out)):print('VECTOR',side,list(e),flush=True)
