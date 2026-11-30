# 12. The site

The site is static. `taocp site build` (10.1) writes it from three sources:
- `tamnd/taocp`: the map, the records, the errata list, the lab runs and the pages;
- `tamnd/taocp-lean`: the Lean index of `TAOCP`;
- the handbook build of `tamnd/taocp-handbook`.

Its host name is decided by Q-01 (08.7). The plan is `taocp.tamnd.com`, with the private reader of `taocp-solver` moved to `book.taocp.tamnd.com`. This document says "the site".

The workflow `deploy` of `tamnd/taocp` puts it on a Cloudflare Worker `taocp-site` with no script, which serves the files of `public/`, as for the sibling sites:

```jsonc
// The Worker that serves the public site of the TAOCP project. No script: Cloudflare serves public/, which taocp site build writes.
{
  "name": "taocp-site",
  "compatibility_date": "2026-11-01",
  "workers_dev": true,
  "routes": [{ "pattern": "taocp.tamnd.com", "custom_domain": true }],
  "assets": {
    "directory": "public",
    "html_handling": "auto-trailing-slash",
    "not_found_handling": "404-page"
  }
}
```

The Worker name differs from `taocp`, which may be the name of the existing reader Worker. S0 checks the Cloudflare account for name conflicts before the first deploy.

The templates, the CSS and the search start as a copy of the `site/` package of `mmp-agent`, so the sites look like one family. Three pieces are new: the exercise pages with folded hints, the program pages with a MIX or MMIX trace, and the errata pages.

## 12.1 The home page and its doors

The home page has three parts:
- **The project in one paragraph.** Every theorem, algorithm, program and exercise of TAOCP, stated in Lean and checked by the Lean kernel; and a handbook that teaches it.
- **One status line, computed from the records.** For example: "exercises: N of 5,372 stated faithfully, P proved, R refuted, O open, I informal; theorems and algorithms: T of U proved; Section 1.2: complete".
- **Doors**:

| Door | For | Goes to |
|---|---|---|
| I am reading TAOCP | readers of the book | `/book/`: the volumes and sections in the book's order, each with its status, its companion chapter and its exercises |
| I am a student | learners | `/learn/`: the reading paths of 11.5, starting from the reader's background |
| I teach | teachers | `/teach/`: course plans (12.5) |
| I know Lean | Lean users | `/code/`: the package, the problem files, how to contribute, the benchmark |
| I found an error | readers and checkers | `/errata/`: the errata found by the project, and how to report a problem with a statement |
| I am a program | agents and tools | `/llms.txt` and `/api/` |

## 12.2 The levels report

`taocp levels` writes `records/levels.json`. The page `/levels/` shows it, and the home page shows its first line. No block has a hand-written number.

| Level | Measure on the page | Computed from |
|---|---|---|
| G1 | per volume and per section: nodes by status from `unclassified` to `faithful`; the `informal` share and its reasons | `records/status.json`, `records/fidelity.json` |
| G2 | Target T and 7.1.3: each item with its status; the MIX machine and its logic; the pilot programs | `records/status.json` |
| G3 | per volume: theorems, algorithms and programs `proved`, `proved-native`, `proved-mod`; the named hypotheses in use; the released handbook volumes | `records/status.json`, the handbook release files |
| G4 | per volume and per rating band: exercises `proved`, `proved-native`, `refuted`, `stated`; the errata by state | `records/status.json`, `errata/` |
| G5 | the research problems of 07.6 with their kind, literature state and Lean state | `blueprint/research.yaml`, `records/status.json` |
| G6 | each released fascicle of Volume 4C with its release date, the date it was mapped and its G1 share | `blueprint/fascicles.yaml` |

`proved-native` is counted apart from `proved` in every block. The page never adds the columns without saying so.

## 12.3 The pages

| Path | Content | Source |
|---|---|---|
| `/book/` and `/book/<vol>/` | the volumes and their sections in the order of the book, each with a progress bar by status | `blueprint/nodes/`, `records/status.json` |
| `/book/<section>/` | one section of TAOCP, for example `/book/1.2.6/`: its theorems, equations, algorithms and programs by number, with summary, Lean name and status; its exercises in a table (number, rating, markers, kind, status); its companion chapter; its errata | the map, records, handbook |
| `/ex/<section>/<n>/` | one exercise, for example `/ex/1.2.6/42/`: number, rating, markers, kind, the map summary; the hints, folded; the solution of the Solutions volume, behind a click; the Lean statement and solution with links to the source lines; the fidelity rows F1 to F7; the run history; errata | the map, `tamnd/taocp-lean`, the handbook build, `records/` |
| `/node/<tag>/` | any node: statement summary, Lean, uses and used by, external links, handbook section, history | all of the above |
| `/alg/<ref>/` | one algorithm: the handbook's pseudocode, the Lean `knuth_algorithm`, the correctness and cost theorems with status, a run on a sample input, the step counts | `TAOCP/V*/`, lab |
| `/prog/<ref>/` | one MIX or MMIX program: the program in the project's own encoding, the invariants, the time theorem, a trace on a sample input from the simulator, the differential test results | `TAOCP/MIX/`, `TAOCP/MMIX/`, lab |
| `/map/` | the map as a graph, filtered by volume, section, kind, route or status | `blueprint/nodes/` |
| `/routes/` and `/routes/<R>/` | each route of 04 with its nodes and progress | `blueprint/routes.yaml` |
| `/research/` | the research problems (07.6): each with its rating, literature state, references and Lean statement | `blueprint/research.yaml` |
| `/errata/` and `/errata/<n>/` | each erratum the project found: the item, what is wrong in plain words, the Lean refutation or the corrected statement, the date it was sent to Knuth, and Knuth's answer when public; a page goes public only under the rule of 14.4 | `errata/` |
| `/lab/` and `/lab/<run>/` | computations, certificates and the nodes they support | `lab/runs/` |
| `/native/` | every `proved-native` node: the computation, its time and the independent recheck (06.7) | `manifests/native.yaml`, `records/` |
| `/trust/` | the trust table Q0 to Q10 (14) and the fidelity table (06.6) | `records/trust.json` |
| `/learn/`, `/learn/paths/<path>/`, `/learn/glossary/`, `/learn/notation/`, `/learn/blackboxes/` | the learner kit of 11.6 | the handbook build |
| `/teach/` and `/teach/<course>/` | course plans | `site/teach/` |
| `/handbook/` | the volumes, the downloads, the HTML chapters | the handbook build |
| `/code/` | the layout of `TAOCP`, the pin, how to build, how to contribute, the benchmark of 13.7 | `tamnd/taocp-lean` |
| `/timeline/` | the weekly reports and releases | `reports/` |
| `/search/` | search over nodes by reference, summaries, Lean names and the handbook | built index |
| `/api/nodes.json`, `/api/status.json`, `/api/levels.json`, `/api/errata.json` | the data | `records/` |
| `/llms.txt` | a short text map of the site | generated |

Every page that names an item of TAOCP gives the section and number, so that the reader goes to the book. No page has the book's text (14.6). `taocp site check` runs the leak guard on the built site as a last gate.

## 12.4 Pictures

TAOCP is full of structures that a student understands from a picture. The site and the handbook share one set of pictures, built at build time from data:
- **Trees and linked structures**: binary trees, forests, the threaded trees of 2.3.1, the AVL and B-trees of 6.2, drawn from the Lean data or a lab run.
- **Sorting networks** in Knuth's horizontal-line style, drawn from `Certificate/` data, with the comparators of each layer.
- **Bit diagrams** for the bit tricks of 7.1.3 and broadword computing.
- **BDDs and ZDDs** of 7.1.4, from the lab.
- **Search trees** of backtrack programs and the dancing links matrix of 7.2.2.1, on small cases.
- **Step-count plots**: the measured step counts of an algorithm on random inputs next to the exact mean from its Lean theorem.

The pictures are SVG files. No JavaScript is needed to see them.

## 12.5 Teaching

Each page in `/teach/` lists the weeks, the chapters, the TAOCP sections, the exercises and the parallel text. The first course plans:

| Course | Weeks | Chapters | Parallel text |
|---|---|---|---|
| Mathematical preliminaries for algorithms | 14 | P1; P2; C1 Section 1.2 with X1 | *Concrete Mathematics* |
| Fundamental algorithms | 14 | P7 Ch. 1 to 8; C1 Sections 1.1, 1.3, 1.4; C2 | TAOCP Vol 1 |
| Analysis of algorithms | 14 | P3; P4; P5 Ch. 1 to 6; C5 Sections 5.1 to 5.2.2 | Sedgewick and Flajolet |
| Seminumerical algorithms | 14 | P6; C3; C4 | TAOCP Vol 2 |
| Sorting and searching | 14 | C5; C6 | TAOCP Vol 3 |
| Bitwise and combinatorial algorithms | 14 | P8 Ch. 1 to 5; C7 | TAOCP Vol 4A |
| Satisfiability | 10 | P8 Ch. 6 to 10; C8 Section 7.2.2.2 | TAOCP Vol 4B; *Handbook of Satisfiability* |
| Verified algorithms in Lean | 10 | P0 Ch. 4; P7 Ch. 9 to 12; C1 Section 1.2 and C5 Section 5.2 with their Lean parts; 06 of this spec | `TAOCP/Problems/` |

The last course teaches a student to state and prove an exercise in Lean. Its final project is one exercise taken from `unstated` to `proved` with the fidelity battery.

## 12.6 Rules

1. **Every number on the site comes from a record.**
2. **No claim beyond the status.** "Solved" on an exercise page means `proved` or `proved-native`. A `proved-native` node always shows the label. A K9 problem is "open" unless its node is `proved`, and then the site also shows the expert check of 14.2.
3. **No judgement of people.** An erratum page reports what a check found in neutral words, for example "the answer as printed gives 13 for $n = 4$; the brute force count is 14; the Lean proof of the corrected formula is here". It never says more.
4. **Drafts carry a banner.** Handbook text that is not `reviewed` is marked.
5. **Math renders without JavaScript where possible.** KaTeX runs at build time.
6. **`taocp site check`** checks every internal link, every node tag, every Lean link (to a line of the pinned commit of `tamnd/taocp-lean`), every handbook link, the style rules and the leak guard.
