import ast,pathlib
p=pathlib.Path('.')
a=[ast.literal_eval(s) for s in (p/'masks-full.log').read_text().splitlines() if s.startswith('[') and s[1].isdigit()]
b=[ast.literal_eval(s) for s in (p/'masks2-full.log').read_text().splitlines() if s.startswith('[') and s[1].isdigit()]
assert len(a)==len(b)==53
assert all(x==y and u==v and set(c)<=set(d) for (x,u,c),(y,v,d) in zip(a,b))
for f,M in [('masks-original.txt',a),('masks-conservative.txt',b)]:
 (p/f).write_text('\n'.join(' '.join(map(str,[x,u,len(c)]+c)) for x,u,c in M))
print('PASS independent norm masks are conservative supersets; differing',sum(c!=d for (x,u,c),(y,v,d) in zip(a,b)))
