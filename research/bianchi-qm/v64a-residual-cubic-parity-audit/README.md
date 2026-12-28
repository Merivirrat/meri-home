# Independent explicit residual-cubic parity audit (v60, v61, v63, v64)

A ray-class field reconstruction may be incorrect if character coordinates computed in one ray group are applied to a newly initialized group with a different generator basis. During a **not-yet-published** calculation over discriminant −1259 this hazard was caught by direct Frobenius parity checking. We therefore independently checked the exact absolute residual polynomials used in four already-published QM comparison releases, without reinitializing a ray group to select a field.

For each published polynomial, the scripts certify the fields, check the automorphisms fixing the embedded quadratic base have order three, compute relative discriminant norm, and evaluate all actual stored good odd prime splitting types for both embeddings of the base. The relative discriminant norms 16,1,1,16 are supported only at 2, as allowed, and every odd trace corresponds to a nonsplit residual cubic Frobenius. Results:

| Release | labels | good odd rows per label | embedding-row tests | mismatches |
|---|---:|---:|---:|---:|
| v60 D91 |2|98|392|0|
| v61 D516 |4|24|192|0|
| v63 D212 |4|98|784|0|
| v64 D1187 |2|23|92|0|

Thus these published residual-cubic comparisons remain valid on this issue; there is no need to alter their rank certificates or models. For future ray class computations, retain the original exact ray group object with its character coordinates and **always explicitly verify splitting parity in the reconstructed field**. The direct check also certifies the selected field against the uniqueness calculation, independently of the ray-group basis selection.

To reproduce, copy each corresponding audit GP script into the release directory below, run that release's pinned source restoration (generated source-data.gp stays local), then run 'gp -q -f -s 500000000 <Dxxx>-parity-audit.gp'.

- [v60 D91](../v60-D91-QM6-mixed-Hecke)
- [v61 D516](../v61-D516-QM6-mixed-Hecke)
- [v63 D212](../v63-D212-QM14-Mestre)
- [v64 D1187](../v64-D1187-QM14-Mestre-Hecke)

No raw upstream trace arrays are included.
