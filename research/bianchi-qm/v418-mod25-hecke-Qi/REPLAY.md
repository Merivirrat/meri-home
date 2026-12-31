# Independent replay notes

Copy this folder to a directory named `bianchi-mod25-hecke-Qi`, then run `GP=/path/to/gp bash bianchi-mod25-hecke-Qi/run.sh` from its parent directory. Python 3 with SymPy and PARI/GP are needed.

The published `field-pre-data.gp` reduces the original expressions for the embeddings modulo the degree-24 defining polynomial using exact polynomial arithmetic; it encodes exactly the same field elements. An independent clean replay with these normalized expressions completed all stages. The source trace packet, recovered element, principal-norm list, and rational class-number bound log were byte-identical to the frozen results.
