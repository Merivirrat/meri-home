"""Reproduce the exact label-overlap check with the iis:2612.01339 archive.
Usage: python check.py [path to Bianchi61.zip]; without path, downloads the public archive.
"""
import csv, hashlib, io, pathlib, sys, urllib.request, zipfile
root=pathlib.Path(__file__).resolve().parent
url="https://files.isitsolved.com/files/379916f7e9d499c855ad01df82289d6ca9475b7d24956e470c4bd261729a74f6/Bianchi61.zip"
expected="379916f7e9d499c855ad01df82289d6ca9475b7d24956e470c4bd261729a74f6"
data=pathlib.Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else urllib.request.urlopen(url,timeout=30).read()
assert hashlib.sha256(data).hexdigest()==expected
with zipfile.ZipFile(io.BytesIO(data)) as z:
    prior=[r["label"] for r in csv.DictReader(io.StringIO(z.read("curves61.csv").decode()))]
targets=(root/"targets.txt").read_text().splitlines()
exclusions=(root/"prior-10-exclusions.txt").read_text().splitlines()
assert len(prior)==len(set(prior))==61
assert sorted(prior)==sorted((root/"prior-61-labels.txt").read_text().splitlines())
assert len(targets)==len(set(targets))==38
assert len(exclusions)==len(set(exclusions))==10
print("Target labels",len(targets))
print("Previous positive cases",len(prior),"overlap",sorted(set(prior)&set(targets)))
print("Previous conditional excluded cases",len(exclusions),"overlap",sorted(set(exclusions)&set(targets)))
