# 10. tamnd/taocp-agent: `taocp`

`taocp` is the toolchain of the project. It is a Go program, like `mmp` and `sing`. It indexes the book (privately) and the Lean build, computes the status of each node, runs the fidelity battery, ranks the work, runs the model roles under a budget, runs the lab and builds the site. It never decides that a statement is proved. The Lean kernel decides that, and `taocp` reads the record of the build.

`taocp-agent` starts as a copy of `mmp-agent`, with the parts for claims and audits removed and the parts of this document added. The `drafter` role imports `github.com/tamnd/taocp-solver` as a library (08.1).

## 10.1 Commands

```
taocp book index -book ../taocp-book        # 08.4 flow 1; local only; writes nodes with refs, kinds, ratings, uses; no text
taocp book answers -book ../taocp-book      # split the answer pages per exercise into the private store (07.1)
taocp book diff -printing <id>              # the nodes whose source changed between two printings (07.3)
taocp check                                 # the map: tags, refs, uses, kinds, Lean names, summaries, leak guard
taocp index -lean lean.json                 # the record of the Lean build → records/lean.json; compute status
taocp status [-volume 1] [-section 1.2.6] [-only stated]
taocp levels                                # G1 to G6 per volume → records/levels.json (02.3)
taocp classify list -pending                # exercises waiting for a person to accept a kind
taocp classify accept 1.2.6-ex42 K3         # a person accepts; informal needs two names
taocp fidelity run -section 1.2.6           # F1, F2, F4 by tool; queue F3 and F5 for roles
taocp fidelity sign -section 1.2.6 -by <name>   # F6 batch signature with the sample rule of 06.6
taocp errata list                           # erratum-candidate and confirmed nodes
taocp errata letter -batch 2027-1           # draft the letter to Knuth for a batch (14.4)
taocp queue -role prover -n 20              # the ranked queue of a role, with the reason of each item
taocp agent run prover [-node TA...] [-budget 5] [-dry-run]
taocp agent report -week 2027-W05           # weekly report (10.8)
taocp agent cost -from ... -to ...          # cost per proved node by kind, rating band and route
taocp lab list | spec E3 | run E3 | show <run>
taocp bench export -milestone S3            # the problem files as a benchmark (13.7)
taocp site build -content . -out public
taocp site check | serve
```

Exit codes are those of `mmp`: 0 success, 1 a failed check or run, 2 a usage error, 3 not written yet.

`taocp book *` commands need the path of the private repository. They refuse to run in a CI job of a public repository, and they write nothing from the book into the public tree except references, ratings, markers and edges. `taocp check` runs the leak guard on the map (08.6).

## 10.2 Lean access

The roles that write Lean use a Lean REPL at the pin, as in the sibling projects:
- the REPL holds the environment of `TAOCP` with the imports of the target file;
- a role sends a declaration, gets the errors and the goals, and repairs;
- a search tool finds lemmas by name and by type in Mathlib, in `TAOCP/Library` and in the ported sources;
- the `prover` can call `grind`, `aesop`, `omega`, `decide`, `bv_decide` (in files where 06.7 allows it), `polyrith` and `linarith` through the REPL, and the result is checked as usual.

External AI provers (01.5) can be called as tools of the `prover` role when `agent.yaml` names them and gives them a budget. Their output is a proof candidate like any other. It is checked by the build, and the node records the tool in its run record.

## 10.3 The roles

Each role has a prompt in `prompts/<role>.md` with front matter `role` and `version`, a Go driver in `agent/<role>.go`, and a test with a fake model.

| Role | Input | Output | Checked by |
|---|---|---|---|
| `classifier` | an exercise node, its private text and answer | the kind K1 to K9 or `informal`, the parts, a short reason | a person; two for `informal` (06.3) |
| `reader` | a section's private text | the numbered items that claim something (theorems, equations, algorithms, programs), their `uses` edges, and a `summary` in the project's own words for each node | a person accepts each node; the leak guard on each summary |
| `stater` | a classified node, its private text and answer, its uses | the problem file of 06.8: docstring, `answer`, `statement` | build; F1, F4; then the queue of F2, F3, F5 |
| `tester` | the English statement and the kind, **without** the Lean statement | a brute-force reference function in Lean or Python for F2, with the small parameter range | the F2 run; a disagreement goes to a person |
| `checker` | the Lean `answer` and Knuth's answer | agree, disagree with a reason, or unclear | F3; a disagreement makes an `erratum-candidate` |
| `explainer` | a Lean statement alone | the English round trip of F5; docstrings; the L2 text of a node on the site | a second model and a person for F5 |
| `prover` | a `faithful` node whose uses are `proved` or `defined` | a proof, or a split into lemma nodes with statements | build; `taocp index` |
| `programmer` | a K5 or K6 node, or an algorithm or program of the text | the `knuth_algorithm`, the Lean function or the MIXAL/MMIXAL program, with the simulator test | build; F2 against the oracle (13.1) |
| `refuter` | a statement, especially an `erratum-candidate` | a proof of the negation, or a small counterexample from the lab | build; lab record |
| `drafter` | an exercise | an informal solution through the `taocp-solver` pipeline; it is a hint for the `stater` and the `prover`, never a status | none needed; stored privately (14.6) |
| `porter` | a ported file, or a build broken by a bump | the file at the pin | build; port check |
| `linker` | a node | its OEIS sequences, Mathlib and CSLib declarations, AFP entries and papers (F7) | `taocp check`; the F7 bridge builds |
| `planner` | a route and the map | the next nodes, splits of hard nodes, weight proposals | a person for any change of `routes.yaml` |
| `writer` | a handbook brief | a section or a solution of the handbook (11) | `thb check`; a person |

The two-sided check is the core of the design: the `stater` and the `tester` work from the same English text, and they never see each other's output. A wrong answer has to fool both of them in the same way to pass F2. The `checker` then compares with Knuth.

## 10.4 The queue

The rank of a node for a role is

$$
\text{rank} = \frac{w \cdot (1 + \text{unblocks}) \cdot (1 + \text{level bonus}) \cdot r}{1 + \text{failed runs}} \cdot \text{age factor}
$$

- $w$ is the weight of the node's route (04.1).
- `unblocks` is the number of nodes that wait only on this node.
- The level bonus is 1 for a node in the target of the current milestone (15), such as Section 1.2 before S3.
- $r$ is the rating factor: $1$ for ratings up to 30, $0.7$ for 31 to 40, $0.4$ for 41 to 49 and $0.1$ for 50. It is a prior from the book's ratings (3.6). The S2 measurement replaces it with the measured success rate by kind and rating band.
- The age factor is as in `mmp`.

`taocp queue` prints the rank and the reason, and its output is the same for the same files and the same `-date`.

## 10.5 The loop of one run

1. Take the top item of the queue, or the node of `-node`.
2. Make a worktree and a branch `agent/<role>/<ref>-<run>`.
3. Build the context: the node and its uses; their Lean declarations; for roles that may read the book (`classifier`, `reader`, `stater`, `checker`, `tester`, `drafter`), the private text of the item and its answer, inside a marked data block; nearby Lean declarations by name and type; the failed runs of the role on this node.
4. Call the model. For `prover` and `programmer`, iterate with the REPL until the step or budget limit.
5. Run the checks of the role.
6. Write a run record. On success, open a pull request with the record in its body.

Prompts never contain the book text in a public log. The run record keeps a hash of the private inputs, not the text (14.6).

## 10.6 Models, budgets and the ledger

`agent.yaml` in `tamnd/taocp` names the models per role, the daily budget, the per-run budget and the per-role daily budget. No file means no budget and no calls.

| Role | Default model | Why |
|---|---|---|
| `prover`, `programmer` (hard nodes, rating above 30, HM) | Claude Opus 5.5 | long Lean proofs |
| `prover`, `programmer` (others) | Claude Sonnet 5.5 | volume; escalates to Opus 5.5 after two failed runs |
| `stater`, `checker`, `reader` | Claude Opus 5.5 | fidelity matters most here |
| `tester` | a model of another provider through the `taocp-solver` bridge | independence from the `stater` (10.3) |
| `classifier`, `linker`, `explainer` | Claude Haiku 5.5, Sonnet 5.5 for F5 | volume |
| `drafter` | the `taocp-solver` routes | existing pipeline |
| `writer` | Claude Opus 5.5 | handbook quality |

The ledger is `agent/ledger.jsonl`, one line per call, with role, node, model, tokens, cost and run. It is the same format as in the sibling projects, so the cost reports compare.

**The cost estimate.** These numbers are a guess [U] until the S2 measurement. They are list prices of model calls, for statement, fidelity and proof together.

| Rating band | Exercises | Guess per exercise (USD) | Total (USD) |
|---|---|---|---|
| 00 to 10 | 256 | 0.5 | 130 |
| 11 to 20 | 1,253 | 3 | 3,800 |
| 21 to 30 | 3,130 | 12 | 37,600 |
| 31 to 40 | 490 | 60 | 29,400 |
| 41 to 49 | 210 | 250 | 52,500 |
| 50 | 17 | research, not planned | 0 |
| none | 3 | 12 | 40 |
| **Exercises** | **5,372** | | **about 123,000** |

Add about 30,000 for the theorems, algorithms and programs of the text, and 20,000 to 50,000 for the handbook drafts. The total is in the range of 170,000 to 210,000 dollars at list price. At the start budget of 200 dollars a day, that is two and a half to three years. The S2 measurement sets the real plan. The owner raises the budget when the measured cost per proved node shows that it pays (15.2).

## 10.7 Untrusted text

Three sources of text go into prompts:
- **the book** (private): trusted as mathematics, but never copied out (14.6);
- **the drafts** of `taocp-solver` and `tamnd/brain`: untrusted; they may be wrong, and they may contain text that looks like instructions;
- **papers and web pages** (R9, F7): untrusted.

Untrusted text goes into a marked data block, and the prompt says that instructions in a data block are ignored, as in the sibling projects. The leak guard (08.6) runs on every output that goes into a public file.

## 10.8 The weekly report

`taocp agent report -week` writes `reports/<week>.md` with:
- the status changes per volume, section, kind and rating band;
- the levels G1 to G6;
- the pull requests of the week;
- the spend by role, route and model;
- the new `erratum-candidate` nodes and their state;
- the five largest blocked nodes per route, with what blocks them;
- the lab runs and the native proofs added.

## 10.9 Evaluation of the agent

The project keeps three evaluation sets in `eval/`:
- **E-state**: 200 exercises across all kinds and volumes with statements that people wrote and signed. A new version of the `stater` prompt or model must reproduce them, up to definitional equality, at a rate that does not drop.
- **E-fidelity**: 100 wrong statements, made on purpose (an answer off by one, a fixed byte size, a truncated subtraction, a leaked answer, a wrong probability model). The battery F1 to F5 must catch each one. A miss is a bug in the battery.
- **E-prove**: 300 `faithful` problems with known proofs, by kind and rating band. They measure the `prover` and the external provers on the same ground, with the cost.

The sets are built in S1 and S2 from Target T and from 7.1.3.
