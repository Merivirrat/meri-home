#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
GP=tools-pari/installed/usr/bin/gp
rm -f bianchi-mod25-hecke-recovery/trace-data.gp bianchi-mod25-hecke-recovery/recovered.gp
python bianchi-mod25-hecke-recovery/family.py
"$GP" -fq -s 1000000000 bianchi-mod25-hecke-recovery/make-input.gp 2>&1 | tee bianchi-mod25-hecke-recovery/input.log
! grep -Fq '***' bianchi-mod25-hecke-recovery/input.log
"$GP" -fq -s 1000000000 bianchi-mod25-hecke-recovery/recover.gp 2>&1 | tee bianchi-mod25-hecke-recovery/recover.log
! grep -Fq '***' bianchi-mod25-hecke-recovery/recover.log
grep -Fq 'BLIND TRACE-ONLY KUMMER RECOVERY PASS' bianchi-mod25-hecke-recovery/recover.log
"$GP" -fq -s 1000000000 bianchi-mod25-hecke-recovery/validate.gp 2>&1 | tee bianchi-mod25-hecke-recovery/validate.log
! grep -Fq '***' bianchi-mod25-hecke-recovery/validate.log
grep -Fq 'POSTHOC CUSP VALIDATION PASS' bianchi-mod25-hecke-recovery/validate.log
