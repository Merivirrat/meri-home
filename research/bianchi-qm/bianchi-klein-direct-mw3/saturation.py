from km import *
assert R==p
N={3:28,5:156,11:1400,17:4914,19:7240,29:28672,31:29792,37:58608,41:68922,43:79688,47:106080,53:148288,59:216000,61:230764}[p]
for l in [3,5,7,13]:
 if N%l:continue
 A=times(G0,N//l);B=times(G1,N//l)
 M=[W0];NN=[W0]
 for j in range(1,l):M.append(add(M[-1],A));NN.append(add(NN[-1],B))
 ker=[]
 # [N/l] kills all l-multiples; find exact kernel of this map on generator residues.
 for a in range(l):
  for b in range(l):
   if zero(add(M[a],NN[b])):ker.append((a,b))
 print('saturation test',p,l,'kernel',ker,flush=True)
