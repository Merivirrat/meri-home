from pathlib import Path
import hashlib
H={'1002.1':'38a9aaa76cd2ab53af2c2ab55223bfb1d4333ca6','1002.4':'664eab6e3ce202bd5da36aae1f976e3b80910e10','1014.2':'298858af33b2ca04321588ea000981e3a76a9dbc','1014.5':'f43150e5851d64ca5f457e239486ac2ad84b5574','1023.3':'34ac8f919f0eae818384bfc7901d2e5e4825d54c','1023.6':'e44ec076f71627ddb7a95dce4daa1df8bcc32810'}
R=[];L=[];I=[]
for k,h in H.items():
 raw=Path('raw/68.'+k+'.raw').read_bytes()
 assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==h
 b=raw.decode().strip().split('\n\n'); header=b[0].splitlines()
 n=int(header[0].split()[0]);assert int(header[0].split()[1])==0
 assert int(header[2])==25 and len(header)==17
 assert all(list(map(int,s.split()))==[0]*n for s in header[-3:])
 a=[list(map(int,line.split())) for line in b[-1].splitlines()]
 assert len(a)==25
 for j,vec in enumerate(zip(*a)):
  L.append(f'{k}-col{j+1}');R.append(list(vec));I.append(list(map(int,k.split('.'))))
ii=[0,2,1,4,3,6,5,8,7,9,11,10,12,14,13,16,15,18,17,20,19,22,21,24,23]
for i,j in [(0,2),(1,3),(4,5),(6,7)]:assert [R[i][k] for k in ii]==R[j]
Path('rows68.gp').write_text('rows='+str(R)+';\nlabs='+str(L).replace("'",'"')+';\nides='+str(I)+';\n')
print('PASS six immutable Cremona raw blobs, eight 25-coefficient columns, four exact conjugate pairs.')
