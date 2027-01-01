import json
from pathlib import Path
R=[json.loads(l) for l in Path('bianchi-intrinsic-schur-all-ray/ray.log').read_text().splitlines() if l.startswith('["')]
assert len(R)==88
Path('/tmp/v449-remaining.gp').write_text('REM='+json.dumps(R,separators=(',',':'))+';\n')
