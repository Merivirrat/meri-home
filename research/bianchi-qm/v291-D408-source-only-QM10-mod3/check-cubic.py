import json
D=-408
def isprime(n):return n>1 and all(n%d for d in range(2,int(n**.5)+1))
def typ(p):
 if p==2:return 0 if D%2==0 else (1 if D%8==1 else -1)
 return 0 if D%p==0 else (1 if pow(D%p,(p-1)//2,p)==1 else -1)
qs=[]
for p in range(2,2000):
 if isprime(p):qs.extend([(p,p)]*2 if typ(p)==1 else [(p,p)] if typ(p)==0 else [(p*p,p)])
qs.sort()
rows=json.load(open('private-row.json'));ts=json.loads(rows[0].split()[-1])
seen={}
for i,((q,p),a) in enumerate(zip(qs,ts),1):
 if p==3:continue
 det=q%3; tr=a%3; ds=(a*a-4*q)%9
 cl='transposition' if det==2 and tr==0 else '4cycle' if det==2 else 'double2' if tr==0 else '3cycle' if ds else 'id_or_3'
 print(i,q,p,a,cl)

 if p in seen: assert seen[p]==cl
 seen[p]=cl
assert len(ts)==25 and len(seen)==14
ty={'transposition':1,'4cycle':2,'double2':3,'3cycle':4,'id_or_3':5}
rule=[[p,ty[cl]] for p,cl in seen.items()]
assert rule==[[2,1],[17,1],[23,1],[5,3],[37,4],[41,1],[7,5],[53,1],[59,2],[61,3],[71,1],[83,2],[101,2],[103,3]]
assert pow(3,12,37)==10 and (25-4*37)%9==3
print("PASS all 24 unramified row entries, 14 rational prime tests and the nontrivial cubic witness")
