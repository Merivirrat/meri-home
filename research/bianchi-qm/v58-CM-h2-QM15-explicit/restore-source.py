#!/usr/bin/env python3
# Optional public target-row restore; the main theorem/model replay
# uses the exact classical modular form and does not require this row.
import json,hashlib,pathlib,re,urllib.request,argparse
p=argparse.ArgumentParser();p.add_argument('--blob',type=pathlib.Path);p.add_argument('--row',type=pathlib.Path);args=p.parse_args()
m=json.load(open('source-manifest.json'))
if args.row is not None:
    row=args.row.read_text().strip()
else:
    if args.blob:raw=args.blob.read_bytes()
    else:
        url='https://raw.githubusercontent.com/JohnCremona/bianchi-data/73d00de01edf963b8ed144f0ac8a9f9460155a96/newforms/'+m['file']
        with urllib.request.urlopen(url,timeout=120) as f:raw=f.read()
    assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==m['sha']
    row=raw.decode().splitlines()[m['line']-1]
a=re.fullmatch(r"(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\d+)\s+(-?\d+)\s+(-?\d+)\s+(.*?)\s+(\[[^\]]+\])\s*",row)
base,lev,suf,ideal,wt,bc,cm,_,tr=a.groups();assert f'{base}-{lev}-{suf}'==m['label'] and ideal==m['ideal'] and int(wt)==2 and int(bc)==m['bc'] and int(cm)==m['cm']
t=json.loads(tr);s=json.dumps(t,separators=(',',':'));assert len(t)==m['trace_count'] and hashlib.sha256(s.encode()).hexdigest()==m['trace_sha256']
pathlib.Path('target-data.gp').write_text('aps='+s+';\n');print('Exact target row restored, local only.')
