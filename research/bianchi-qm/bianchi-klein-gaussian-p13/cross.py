from pathlib import Path
import ast,re
base=Path(__file__).resolve().parent
p13=[ast.literal_eval(x.removeprefix('joint ')) for x in (base/'joint.log').read_text().splitlines() if x.startswith('joint (')]
p5=[ast.literal_eval(x.removeprefix('joint ')) for x in (base.parent/'bianchi-klein-gaussian-p5/joint.log').read_text().splitlines() if x.startswith('joint (')]
assert len(p13)==3 and all(len(t[2])==1 for t in p13)
assert len(p5)==4
unknown=[x for x in p13 if x[2][0][2] not in [(0,0),(0,1)]]
assert len(unknown)==1 and unknown[0][2][0][2]==(3,1)
s=(base/'remote-5.log').read_text()
points=ast.literal_eval(re.search(r'compatible with \(3,1\) (.*)',s)[1])
assert points==[(1,2,3)]
# p5 local model swaps x,z; coefficient convention and base point preserved.
def swap(P):
 a,b,c=P;t=(c,b,a);u=next(v%5 for v in t if v%5)
 return tuple(v*pow(u,-1,5)%5 for v in t)
assert swap(points[0])==(1,4,2)
assert swap(points[0]) not in {x[0] for x in p5}
assert (p13[0][0],p13[0][1])==((0,1,0),(0,1,0))
assert all((x[0],x[1])==((1,12,12),(1,12,12)) for x in p13 if x[2][0][2]==(0,1))
print('PASS conditional on MW rank=2: all third point candidates excluded; P0 and P1 unique')
