#!/usr/bin/env bash
set -euo pipefail
D=bianchi-klein-q-anti-generators
GP=${GP:-tools-pari/installed/usr/bin/gp}
rm -f "$D"/{flex-data.gp,triangle-data.gp,cubic-data.gp,fake-class.gp,R-data.gp}
run_gp() {
 "$GP" -fq -s 2000000000 "$D/$1.gp" >"$D/$1.log" 2>&1
 ! grep -q '\*\*\*' "$D/$1.log"
}
run_gp flex
grep -q 'PASS exact degree24 flex field' "$D/flex.log"
run_gp triangle
grep -q 'PASS moved divisor evaluation exact' "$D/triangle.log"
run_gp residual
grep -q 'PASS exact rational noncollinear' "$D/residual.log"
run_gp independent
grep -q 'PASS moved divisor squareclass not rational' "$D/independent.log"
echo 'PASS two explicit mod-2 independent rational Jacobian classes'
