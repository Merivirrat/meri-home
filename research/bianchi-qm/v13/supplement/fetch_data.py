"""Restore exact source data from John Cremona's public repository.
Usage: from public-stage/ run fetch_data.py PARENT, where PARENT is
the directory where the v06..v11 stage archives have been extracted.
The v06 archive contains its files at the root; extract it into v06.
No external data are relicensed or redistributed here.
"""
import base64,hashlib,json,sys
from pathlib import Path
from urllib.request import Request,urlopen
root=Path(sys.argv[1] if len(sys.argv)>1 else '.')
manifest=json.loads(Path(__file__).with_name('source-data-manifest.json').read_text())
for e in manifest:
    p=Path(e['path'])
    stage=e['archive'].split('-v')[-1].split('.')[0]
    if not str(p).startswith('v'+stage+'/'): p=Path('v'+stage)/p
    dst=root/p
    req=Request('https://api.github.com/repos/JohnCremona/bianchi-data/git/blobs/'+e['git_blob_sha'],headers={'User-Agent':'Bianchi-QM-reproduction','Accept':'application/vnd.github+json'})
    with urlopen(req) as r: data=base64.b64decode(json.load(r)['content'])
    assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==e['git_blob_sha']
    dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(data)
    print(dst)
