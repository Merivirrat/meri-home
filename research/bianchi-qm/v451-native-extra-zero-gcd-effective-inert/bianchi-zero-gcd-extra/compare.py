import re,ast
from pathlib import Path
HERE=Path(__file__).resolve().parent
P={}
for l in (HERE/'verify.log').read_text().splitlines():
 m=re.match(r'(2.0.\S+) column \d+ gcd (\d+) candidate (\[.*?\]) witnesses (\[.*?\]) remaining (\[.*?\])',l)
 if m:P[m[1]]=int(m[2]),ast.literal_eval(m[3]),list(map(list,ast.literal_eval(m[4]))),ast.literal_eval(m[5])
G={}
for l in (HERE/'audit.log').read_text().splitlines():
 m=re.match(r'(2.0.\S+) gcd (\d+) C (\[.*?\]) witnesses (.*) remainder (\[.*?\])',l)
 if m:G[m[1]]=int(m[2]),ast.literal_eval(m[3]),ast.literal_eval(m[4]),ast.literal_eval(m[5])
assert len(P)==22 and P==G
print('ALL 22 independent exact GCD and witnesses matched')
