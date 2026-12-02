# Errata

This directory is the errata ledger of the project. The rules are in spec 14.4. This file gives them in short.

## The state on 2026-11-30

Knuth started a moratorium on 2026-11-25. Error reports sent after that date are not read until he posts updated errata. The project sends nothing to Knuth while the moratorium lasts.

## The rules

1. **Deduplicate first.** Check each candidate against Knuth's published errata for the volume and the printing.
2. **Prove it.** A candidate becomes confirmed only when Lean proves that the printed claim is false, and two people of the project have read the case.
3. **Batch, and wait.** Confirmed errata go into one batch file for each volume in `errata/batches/`. The owner sends one batch for each volume when Knuth says that reports are welcome again, in the form he asks for.
4. **The confirm list.** Knuth asked readers to confirm about 35 exercises of Volume 4B and Fascicle 7 (spec 07.6). For these the owner follows the current instructions on his news page.
5. **Public listing.** The site lists an erratum only 90 days after it was sent, or after Knuth posts it. Until then a node shows only that a candidate is being checked.
6. **Neutral words.** An erratum page says what is printed, what Lean proves and the smallest case.
7. **No reward chase.** The project does not ask for the reward checks.

## Files

| Path | Content |
|---|---|
| `errata/ledger.yaml` | one entry for each candidate, with its state and no details until rule 5 allows them |
| `errata/batches/` | the batches for each volume, kept private until they are sent |

The ledger lists the candidates of Volumes 2 and 3 found while their exercises were formalized. A candidate that is already in Knuth's errata has the state `known`. The other entries stay `candidate` until two people of the project have read them; the batches stay private.
