from pathlib import Path
import ast,hashlib,urllib.request,sys
sha='73d00de01edf963b8ed144f0ac8a9f9460155a96';path='newforms/newforms.43.1-15000';blob='5bd81959919a64a5429788386a3f993cb8ac7a33'
if len(sys.argv)>1:
 p=Path(sys.argv[1]);p=p/path if p.is_dir() else p;raw=p.read_bytes()
else:
 raw=urllib.request.urlopen('https://raw.githubusercontent.com/JohnCremona/bianchi-data/'+sha+'/'+path,timeout=90).read()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==blob
s=raw.decode().splitlines()[14];assert s.startswith('2.0.43.1 256.1 e ')
a=ast.literal_eval(s.rsplit(' x ',1)[1]);assert len(a)==100 and all(type(x)==int for x in a)
Path('source.gp').write_text('AP='+repr(a)+';\n');print('PASS pinned blob, raw label and 100 coefficient count')
