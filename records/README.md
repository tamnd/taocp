# Records

Tools write the files of this directory. Do not edit them by hand.

| File | Writer | Content |
|---|---|---|
| `lean.json` | `taocp index` | the record of the build of taocp-lean at a release |
| `status.json` | `taocp index` | the status of each node |
| `fidelity.json` | `taocp fidelity run` | the checks F1 to F7 of the statements of each node, by the reference of the node |
| `trust.json` | `taocp trust` | the rows Q0 to Q10 of spec 14 |

`lean.json` and `fidelity.json` are written. The other records are not written yet.
