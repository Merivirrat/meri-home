# Independent replay notes

Copy the folders v422, v421, and v420 into sibling directories `bianchi-projective-quintic`, `bianchi-from-hecke-mod25`, and `bianchi-mod5-paley-conic`. Run `GP=/path/to/gp bash bianchi-projective-quintic/run.sh` from the parent. The target signed input is from v421 (E1); the v420 residual field is read only in posthoc checks. Python, PARI/GP, and a C++17 compiler are required.

An independent clean replay passed every stage. The blind quintic, vector reduced polynomial, recovered compact field input and independent posthoc quintic were byte-identical. The compiled search executable is omitted.
