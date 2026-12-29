import csv
from collections import deque
def read(p):
 rows=[[int(x) for x in line] for line in list(csv.reader(open(p)))[1:]]
 seed={r[0]:r[1] for r in rows if r[1]>=0};tg=[r[0] for r in rows if r[2]]
 pre=[[[] for _ in range(9)] for r in rows]
 for r in rows:
  for i,t in enumerate(r[3:]):
   if t>=0:pre[t][i].append(r[0])
 return seed,tg,pre
S,T,B=read('graph5.csv');U,V,C=read('graph13.csv')
todos=deque();visited={}
for x in T:
 for y in V:todos.append((x,y));visited[(x,y)]=''
print('targets',len(T),len(V),'seeds',len(S),len(U),flush=True)
hits=[]
while todos:
 x,y=todos.popleft();w=visited[(x,y)]
 if x in S and y in U:
  print('MATCH',w,S[x],U[y],len(visited),flush=True);hits.append((w,S[x],U[y]))
  if len(hits)>=10:break
 if len(w)>=10:continue
 for op in range(9):
  for a in B[x][op]:
   for b in C[y][op]:
    if (a,b) not in visited:visited[(a,b)]=str(op)+w;todos.append((a,b))
print('visited',len(visited),'hits',len(hits))
