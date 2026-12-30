from pathlib import Path
import json,ast
rows={l.split()[2]:json.loads(l.split()[-1]) for l in Path('target1024.txt').read_text().splitlines()}
for file,labels in [('certify-four2.log','amjd'),('certify-S3.log','lckb')]:
    lines=Path(file).read_text().splitlines()
    seen=set()
    for i in range(1,len(lines),2):
        lab=lines[i].split()[0]; T=ast.literal_eval(lines[i+1])
        assert lab in labels and T==rows[lab] and len(T)==100
        seen.add(lab)
        if file=='certify-four2.log':
            assert all(T[k]%2 for k in [0,1,3,4])
            assert sorted(map(abs,T[3:5]))==[1,3]
        else:
            assert all(T[k]%2==0 for k in [0,1,3,4])
            assert T[5]%2 and T[6]%2
            assert sorted(map(abs,T[3:5]))==[0,4]
        print(lab,'100/100 source entries, correct residual and genuine witness')
    assert seen==set(labels)
q=Path('S3-ray.log').read_text().splitlines()
for l in q:
    if not l.startswith('candidate'): continue
    label=l.split()[1]; v=ast.literal_eval(l.split('parity ')[1])
    dif=[sum(x!=abs(y)%2 for x,y in zip(v,rows[k])) for k in 'bckl']
    assert (label=='2') == (dif==[0,0,0,0])
    print('ray candidate',label,'mismatch counts',dif)
