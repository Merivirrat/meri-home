from pathlib import Path
import ast,hashlib,urllib.request,sys
sha='73d00de01edf963b8ed144f0ac8a9f9460155a96';path='newforms/newforms.57.1-100';blob='990de9a7420b07d7a8394d26acaba5369c7ad57c'
if len(sys.argv)>1:
 p=Path(sys.argv[1]);p=p/path if p.is_dir() else p;raw=p.read_bytes()
else:
 raw=urllib.request.urlopen('https://raw.githubusercontent.com/JohnCremona/bianchi-data/'+sha+'/'+path,timeout=90).read()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==blob
lines=raw.decode().splitlines()
out=[]
for lab in "abef":
 row,=[s for s in lines if s.startswith("2.0.228.1 81.1 "+lab+" ")]
 a=ast.literal_eval(row.rsplit(" x ",1)[1]);assert len(a)==101 and all(type(x) is int for x in a)
 out.append(a)
Path("source.gp").write_text("AP="+repr(out[0])+";\n")
Path("source4.gp").write_text("AP4="+repr(out)+";\n")
print("PASS D228 raw pinned blob, 4 rows, 101 entries each (100 unramified)")

