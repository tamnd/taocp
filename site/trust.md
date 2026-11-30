---
title: Trust
description: The checks that each Lean result of taocp must pass before the project calls it proved, and the state of each check.
lead: A Lean proof is only as good as its statement and its build. These checks say what a reader can trust. A hostile referee must be able to repeat each one.
---
## The rows

Each row has one of four answers: yes, no, open (a person must decide), or not run. The rows come from `records/trust.json`, which `taocp trust` writes. A person does not edit it.

| Row | Question |
|---|---|
| Q0 | Is the source the one that the site describes? |
| Q1 | Does the package build at the pinned toolchain with no `sorry`? |
| Q2 | Does each proof use only `propext`, `Classical.choice` and `Quot.sound`, or the compiler where the status says so? |
| Q3 | Does a second kernel accept the proofs? |
| Q4 | Does the comparator find that each solution proves the pinned statement and nothing weaker? |
| Q5 | Did each statement pass the fidelity checks F1 to F5, and did two people sign F6? |
| Q6 | Does each answer agree with the answer of the book, or is the difference an erratum candidate? |
| Q7 | Do the costs and step counts match the cost model of the book? |
| Q8 | Do the machine programs match the published MIX and MMIX specifications? |
| Q9 | Are the certificates of the computations checked by a verified checker? |
| Q10 | Is the public text free of the text of the book? |

## The state

No row of the table has run yet. The first fidelity checks have run on the first 20 stated exercises of Section 1.2: the table at the end of this page gives F1, F2 and F4 of each one. Spec 14 gives the full rules.

## AI work

Models write much of the code and the text. Every pull request that a model wrote names the model and the role in its body. A model judgement is never a status.
