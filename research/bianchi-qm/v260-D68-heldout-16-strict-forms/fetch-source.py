"""Fetch the six tiny immutable upstream blobs; no private authentication needed.
Offline alternative: python3 fetch-source.py /path/to/pinned/bianchi-data-clone
The replay can use raw/ already populated by this script. No ECNF target equation is used.
"""
from pathlib import Path
import subprocess,sys,urllib.request
pin='73d00de01edf963b8ed144f0ac8a9f9460155a96'
keys=['1002.1','1002.4','1014.2','1014.5','1023.3','1023.6']
Path('raw').mkdir(exist_ok=True)
for k in keys:
 path='newform-data/2.0.68.1/'+k
 if len(sys.argv)>1:
  b=subprocess.check_output(['git','-C',sys.argv[1],'show',pin+':'+path])
 else:
  url='https://raw.githubusercontent.com/JohnCremona/bianchi-data/'+pin+'/'+path
  b=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Meri-Bianchi-audit'}),timeout=45).read()
 (Path('raw')/('68.'+k+'.raw')).write_bytes(b)
subprocess.run([sys.executable,'source.py'],check=True)
