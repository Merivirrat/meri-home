import mpmath as mp,json,pathlib,itertools,sys
here=pathlib.Path(__file__).resolve().parent
D=json.loads((here/'theta_precise_2_1.json').read_text());mp.mp.dps=D['dps']-8
u,v,s,t=[mp.mpc(*a)for a in D['values'][0]]
L0=[[1,0,0],[0,1,0],[0,0,1],[1,1,1],[1,u,v],[1,s,t]]
fl=json.loads((here/'theta_float.json').read_text())
rec=next(x for x in fl if x['k']==2 and x['eps']==1 and x['ix']==1) # real small branch; matches float order
perm=rec['signed'][0][0];print('perm',perm,flush=True)
L=mp.matrix([L0[i]for i in perm])
p={}
for J in itertools.combinations(range(6),3):
 if 0 not in J:continue
 other=[i for i in range(6)if i not in J]
 b=mp.det(mp.matrix([[L[i,j]for j in range(3)]for i in J]))*mp.det(mp.matrix([[L[i,j]for j in range(3)]for i in other]))
 p[''.join(str(i+1)for i in J)]=b*b
ps=sum(p.values());p={k:v/ps for k,v in p.items()}
groups=[['123','126','134','146'],['124','125','135','136','145','156']]
b=mp.findroot(lambda b:b**3+172*b-516,3)
out=[]
for gp in groups:
 pp=[p[x]for x in gp]
 es=[mp.mpc(1)]+[mp.mpc(0)]*len(pp)
 for x in pp:
  for j in range(len(pp),0,-1):es[j]+=x*es[j-1]
 print('orbit',gp,flush=True);res=[]
 for i,x in enumerate(es[1:],1):
  assert abs(x.imag)<mp.mpf('1e-100')
  x=x.real
  sc=(12*32783)**i
  sol=mp.pslq(mp.matrix([x*sc,1,b,b*b]),tol=mp.mpf('1e-90'),maxcoeff=10**40,maxsteps=10000)
  print('scaled e',i,mp.nstr(x,30),sol, 'first',sol[0]if sol else None,flush=True)
  res.append(sol)
 out.append(res)
(here/'partition_orbit_relations.json').write_text(json.dumps(out,indent=2)+'\n')
