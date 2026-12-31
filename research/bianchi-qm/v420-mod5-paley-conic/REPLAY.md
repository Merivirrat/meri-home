# Independent replay notes

Copy this folder to a directory named `bianchi-mod5-paley-conic`, and the companion v419 folder to a sibling directory named `bianchi-mod25-hecke-D3` (needed only by posthoc checks). Run `GP=/path/to/gp bash bianchi-mod5-paley-conic/run.sh` from the parent directory. Requires Python with SymPy and PARI/GP.

The inverse stages take only the compact degree-24 field input and the signed residual trace packet. The source equation is used only in the separate input generator and posthoc validation. An independent clean replay verified all stages and reproduced the conic, reduced basis, j-map, both reference models, x-coordinate and source packet byte for byte.
