# Independent replay notes

Copy this folder to `bianchi-from-hecke-mod25`, and v419 and v420 to sibling directories `bianchi-mod25-hecke-D3` and `bianchi-mod5-paley-conic`. Regenerate the companion inputs using their run scripts if desired. Run `GP=/path/to/gp bash bianchi-from-hecke-mod25/run.sh` from the parent. Python/SymPy, PARI/GP and a C++17 compiler are required.

The independently copied replay completed every stage, with all eight source, field, family, sieve, class and constructed-model outputs matching byte for byte. The compiled sieve executable is omitted from the archive; the script builds it from source.
