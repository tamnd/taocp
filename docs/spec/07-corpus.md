# 07. The corpus: what the project formalizes

This document says what "the book" is for the project:
- the files it is read from;
- the counts;
- the printings and the errata the project pins;
- the parts of Volume 4C that are still drafts;
- the numbering of the nodes;
- the research problems.

The counts of 7.2 were measured on 2026-11-30 from the exercise files of the private repository (today `tamnd/taocp`, after the rename `tamnd/taocp-book`, 08.6). The public facts are from report B (research/sources/B), tagged [P], [S] and [U] as in 01.

## 7.1 The private book and the answer split

**What the private repository has** (seen 2026-11-30):

| Path | Content | State |
|---|---|---|
| `pdf/` | `vol_1.pdf`, `vol_2.pdf`, `vol_3.pdf`, `vol_4a.pdf`, `vol_4b.pdf` and Volume 4 Fascicle 6; git-ignored | the source of the pins (7.3) |
| `md/<vol>/page_NNNN.md` | one Markdown file per PDF page, from OCR, with math in LaTeX | Volume 3 starts at page 20, so its front matter pages are missing (7.3) |
| `content/<vol>/NN_<section>.md` | one file per section, from the extraction scripts | the text items of 7.5 come from these |
| `content/<vol>/exercises/<section>/<n>.md` | one file per exercise with front matter: `section`, `section_title`, `chapter`, `volume`, `book_pages`, `exercise`, `rating`, `category`, `recommended`; 5,885 files with Fascicle 6 | the exercise nodes; see the defects below |
| `en/`, `vi/`, `zh/`, `ja/` | translations | not used by the project |
| `src/extract/`, `src/ocr/` | the extraction pipeline and its quality audit | reused by `taocp book index` (10.1) |

**Defects that the S0 indexer must fix.** These were found while this spec was written. Each one is a test case of `taocp book index`.
1. **Wrong volume field.** All 890 exercise files of Volume 2 say `volume: 1`. The indexer takes the volume from the directory, not the field.
2. **Front matter that is not front matter.**
   - The 147 `frontmatter` exercises of Volume 4B are the exercises of Mathematical Preliminaries Redux (pages i to 30). Knuth cites them as MPR-$n$.
   - The 145 `frontmatter` exercises of Volume 4A (pages i to 46) are mostly the exercises of the opening of Chapter 7. They are cited as 7-$n$.
   - The sample exercises in the Notes on the Exercises of each volume (4, 4, 3 files for Volumes 1 to 3) are cited by volume and number (7.5).
3. **Ratings that do not parse.** 12 exercises have a rating string that is not a valid rating:
   - 3.1-13 `Mg2`; 3.3.1-19 and -20 `HM\infty`; 4.3.1-1 `\frac{25}{2}`; 4.5.1-4 `1t`;
   - 7.1.1-28 `2\dagger`; 7.1.3-106 `?`;
   - 7.2.2.1-141 and -142 `\tfrac{21}{2}`; 7.2.2.1-144 `2\frac{1}{2}`; 7.2.2-64 `2↑`;
   - MPR-119 `HM2x`.

   Some of these may be Knuth's own playful ratings, and others are OCR errors. Each is read again from the PDF.
4. **Ratings above 50.** 3.3.3-26 `M91`, 5.1.4-21 `HM91` and 7.1.1-112 `M97` are OCR errors.
5. **Suspect ratings.** 1.2.1-14 is recorded as `50`. A research problem in Section 1.2.1 is unlikely, so it is read again. Every rating of 46 or more is read again from the PDF before it enters the list of 7.6, because those nodes get kind K9 (06.3).

The indexer prints the file path with every defect.

**The answer split.** Knuth's answers are in the section "Answers to Exercises" at the end of each volume. In the private repository they are page files, not per exercise. `taocp book answers` (10.1) splits them:
1. It finds each answer by its section heading and its number in the page text.
2. It writes `answers/<vol>/<section>/<n>.md` in the private repository, with `pages` and a hash.
3. It links each answer file to its exercise node in the private part of the map. The public map holds only the hash and the page reference.
4. It reports exercises with no answer. Knuth gives no answer to some exercises, and the node records `book_answer: none` for each.
5. It reports answers that cite other answers ("see exercise 12") and adds `uses` edges (03.8).

The answers go only to the roles that need them (F3, the `stater` and the `checker`, 10.3), through the providers of 14.6, rule 7.

## 7.2 Counts

**Exercises of Volumes 1 to 4B**, measured from the exercise files with the rating as a first parse reads it. A string of 7.1 that starts with a digit is counted by that digit, and the others are under "?", with the three ratings above 50:

| Volume | Exercises | 00 to 10 | 11 to 20 | 21 to 30 | 31 to 40 | 41 to 45 | 46 to 49 | 50 | ? or above 50 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 874 | 124 | 241 | 431 | 50 | 7 | 6 | 2 | 0 |
| 2 | 890 | 49 | 176 | 501 | 116 | 15 | 21 | 7 | 5 |
| 3 | 942 | 35 | 217 | 514 | 97 | 50 | 25 | 3 | 1 |
| 4A | 1,464 | 25 | 340 | 894 | 144 | 14 | 44 | 1 | 2 |
| 4B | 1,202 | 22 | 279 | 787 | 83 | 11 | 17 | 1 | 2 |
| **Total** | **5,372** | 255 | 1,253 | 3,127 | 490 | 97 | 113 | 14 | 10 |

The first parse missed the 13 exercises of Section 1.2.11.1, because the private section file stopped at the end of book page 110. The indexer found the gap, and tamnd/taocp#19 added them, so Volume 1 has 874 exercises and the total is 5,372. The rating columns do not yet include the 13 exercises. The parse that 02.4 cites counted the same 210 ratings of 41 to 49, and 17 ratings of 50, not 14. The difference is in the treatment of the strings of 7.1. The S0 indexer reads every rating of 41 or more from the PDF, and the table above is replaced by the indexer's report.

**Markers:** 2,301 M, 615 HM, 1,110 recommended (▶) (03.6).

**Sections with exercises:** 40 in Volume 1, 34 in Volume 2, 35 in Volume 3, 11 in Volume 4A (the 10 sections of 7.1 and 7.2.1, and the opening of Chapter 7), 4 in Volume 4B (MPR, 7.2.2, 7.2.2.1, 7.2.2.2). Section 1.2 has 387 exercises in its 11 subsections and its 3 sub-subsections of 1.2.11 (Target T, 04.12).

**Cross-check with public counts** (B §1.7):
- 4A: "approximately 1500" (publisher) [S]; the files have 1,464.
- 4B: about 1,189 in Fascicles 5 (663) and 6 (526) [S]; the files have 1,202, and Fascicle 6 in the files has 526.
- Volumes 1 to 3: no public count.

**Fascicle 6** (526 files) is the earlier version of 7.2.2.2. The project maps only the 4B version and reads Fascicle 6 for errata and for the history of an exercise (03.5).

**Other items** (estimates until the indexer counts them, 02.4): about 200 to 250 algorithms, about 100 MIX programs, about 300 numbered theorems, lemmas and corollaries, and a larger number of numbered equations that claim something (03.1).

**Beyond 4B** (not in the 5,372):

| Unit | Exercises | State |
|---|---|---|
| Volume 4 Fascicle 7, 7.2.2.3 Constraint satisfaction | "nearly 500" [P] | published 2025-02-05; the first part of 4C |
| Pre-fascicle 8a, 7.2.2.4 Hamiltonian paths and cycles | hundreds, changing [U] | alpha draft, updated often |
| Pre-fascicle 9b, 7.2.2.8 A potpourri of puzzles | not counted [U] | alpha draft |
| Volume 1 Fascicle 1, MMIX | not counted | the MMIX definition (06.5); it replaces 1.3 in a later edition |

## 7.3 Printings, errata and pins

Knuth fixes the text in every printing. The answer to an exercise can change between printings, and a rating can change too: Volume 1 used Fermat's Last Theorem as its sample HM45 problem, and Volume 4B uses the Poincaré conjecture (B §1.8) [P]. So each node records where its statement was read.

**What each node records:**

| Field | Example | Meaning |
|---|---|---|
| `source` | `vol1.pdf` with sha256 | the file the statement was read from |
| `edition` | `V1 3rd ed.` | from the copyright page |
| `printing` | `27th printing` or `unknown` | from the copyright page, if the PDF has it |
| `errata_date` | `2026-05-31` | the date of Knuth's errata file applied to the node, or `none` |
| `rating`, `rating_as_of` | `M22`, `V1 3rd ed. 27th printing` | the rating with the source that gave it |
| `pages` | `52 to 53` | the pages of the statement and of the answer |

**The editions and Knuth's errata files** (B §1.1, §3.3) [P]:

| Unit | Edition | Latest printing known | Knuth's errata updated | The project's PDF |
|---|---|---|---|---|
| Volume 1 | 3rd ed., 1997 | [U] | 2026-05-31 | 3rd ed., copyright 1997 page seen; printing to be read (Q-10) |
| Volume 2 | 3rd ed., 1997 | [U] | 2026-06-09 | 3rd ed.; printing to be read |
| Volume 3 | 2nd ed., 1998 | [U] | 2026-06-09 | the Markdown lacks the front matter pages; printing read from the PDF |
| Volume 4A | 1st ed., 2011 | 26th printing (news page) | 2025-09-09 | printing to be read |
| Volume 4B | 1st ed., 2023 (released 2022) | 4th printing (news page) | 2026-04-16 | printing to be read |
| Volume 1 Fascicle 1 (MMIX) | 2005 | [U] | 2025-01-08 | not in the repository; to be bought (06.5) |
| Volume 4 Fascicle 7 | 2025 | [U] | 2026-11-07 | not in the repository; for G6 |

**The pin rule (Q-10).** At S0 the pin is the printing of each PDF in the private repository, with Knuth's errata of the dates above applied to the nodes they touch. Knuth publishes the errata as lists of changes by page and line. The `reader` role turns each change into a node event:
- `erratum-known`, if it changes a statement or an answer;
- `text-change`, if it changes only the text.

A change of a statement sends the node back to `stated` (06.6). When the owner gets a later printing, `taocp book diff -printing <id>` lists the nodes whose source changed, and the same rule applies.

**Why this matters to 14.4.** An error that the project finds may already be in Knuth's errata or fixed in a later printing. Rule 1 of 14.4 checks the errata of the pinned date and the latest errata file before any candidate is counted.

## 7.4 The Volume 4C watch list

The project maps released fascicles within three months (G6, 02.3). Drafts are mapped from S9 as status-only nodes with a `draft` flag (Q-17). The watch list is checked monthly by the `linker` role (10.3) against Knuth's TAOCP page.

| Section | Title | State on 2026-11-30 | Plan |
|---|---|---|---|
| 7.2.2.3 | Constraint satisfaction | Fascicle 7, published 2025-02-05, xiv+281 pages, "nearly 500" exercises, errata of 2026-11-07; the frozen draft f7a is free [P] | map after S8; dancing cells and the CWEB program SSXCC in the lab; exercises 7.2.2.3-483 and -484 are on Knuth's confirm list, so they enter E10 earlier (13.4) |
| 7.2.2.4 | Hamiltonian paths and cycles | pre-fascicle 8a, updated often; Claude's cycles come from it; exercise 224 of the 2026-04-10 draft is claimed solved (7.6) [P] | status-only nodes pinned to a dated draft; research exercises may enter R9 earlier (Q-17) |
| 7.2.2.5 to 7.2.2.7 | Cliques; Covers; Squares | outline only [P] | none |
| 7.2.2.8 | A potpourri of puzzles | pre-fascicle 9b [P] | as 8a |
| 7.2.2.9, 7.2.3 | Estimating backtrack costs; Generating inequivalent patterns | outline only | none |
| 7.3 to 7.10 | Shortest paths; Graph algorithms; Graphs and optimization; Independence theory; Dynamic programming; Branch and bound; Herculean tasks; Near-optimization | outline only [P] | none |
| Chapter 8 | Recursion | outline only | none |
| Volume 5 | Chapters 9 and 10, Syntactic algorithms | in preparation [P] | none |

**MMIX in Volumes 1 to 3.** Knuth says that MMIX will replace MIX in all later editions of Volumes 1 to 3 [P]. When a new edition appears, its programs are new nodes, and the MIX nodes stay with their pin. Ruckert's *MMIX Supplement* (2015) rewrites the MIX programs of Volumes 1 to 3 in MMIX. The project writes its MMIX programs anew from the algorithms (14.6) and uses the supplement only as a reference for the reader (Q-08).

**Draft numbers change.** An exercise number in a pre-fascicle is valid only for its draft. A draft node has the id `7.2.2.4-224@2026-04-10` (7.5), and a new draft re-maps it.

## 7.5 Numbering

**Book references** follow Knuth's own forms, so that a reader can find the item in the book.

| Item | Reference | Example | Lean name (06.8) |
|---|---|---|---|
| Exercise | `<section>-<n>` | `1.2.6-42` | `TAOCP.S1_2_6.Ex42` |
| Exercise of Mathematical Preliminaries Redux | `MPR-<n>` | `MPR-61` | `TAOCP.MPR.Ex61` |
| Exercise of the opening of Chapter 7 | `7-<n>` | `7-15` | `TAOCP.S7.Ex15` |
| Sample exercise of the Notes on the Exercises | `V<vol>-NE-<n>` | `V1-NE-3` | `TAOCP.V1NE.Ex3` |
| Numbered equation | `<section>-(<n>)` | `1.2.6-(21)` | `TAOCP.S1_2_6.eq21` |
| Algorithm | `Algorithm <section><letter>` | `Algorithm 1.1E` | `TAOCP.S1_1.AlgE` |
| Program | `Program <section><letter>` | `Program 1.3.2P` | `TAOCP.S1_3_2.ProgP` |
| Theorem, lemma, corollary | `Theorem <section><letter>` | `Theorem 2.3.4.4A` | `TAOCP.S2_3_4_4.ThmA` |
| Law | `Law <section><letter>` | `Law 1.2.4A` | `TAOCP.S1_2_4.lawA` |
| Item that the book does not number | `<section>-<short kind>-<name>` | `1.1-def-algorithm`, `1.2.1-thm-induction`, `1.1-anal-tn` | `TAOCP.S1_2_1.induction`, or a declaration of the library |
| Pre-fascicle exercise | `<section>-<n>@<draft date>` | `7.2.2.4-224@2026-04-10` | `TAOCP.Draft.S7_2_2_4.Ex224` |

**Rules.**
1. **Map node ids are stable; references can change.** A map node has an id `TA` plus 8 base32 characters (08.3). The reference is an attribute. If a later printing renumbers an exercise, the id stays and the reference changes, and the old reference is kept as an alias.
2. **Equations are named by their number.** An equation with no number but a claim, such as a mean in the text of 1.2.10, gets the reference `<section>-text-<k>`, with $k$ in order of appearance. The indexer gives these numbers (06.8).
3. **Items with no number get a name.** A definition, a named principle, an analysis or an example that the book gives in the text with no number gets the reference `<section>-<short kind>-<name>`. The short kinds are `def` (kind `definition`), `thm` (kind `theorem`, for a named principle such as induction or the method of assertions), `anal` (kind `analysis`) and `ex` (kind `example`). The name is letters, digits and hyphens, and keeps a letter of the book where it helps, as in `1.2.10-anal-algM` and `1.2.11.1-def-O`. The list of these items is `blueprint/unnumbered.yaml`, with a title, a summary and the uses of each item in the project's own words. `taocp book index` reads the list and makes one node per item, with the volume and the pages of its section. A name is kept once it is chosen. A new name keeps the old reference as an alias (rule 1). The handbook names these items on its Node lines in the same form, so that `thb coverage` counts them (11.3).
4. **Letters for algorithms are per section.** Knuth reuses letters across sections (Algorithm 2.3.1T and Algorithm 2.3.2T are different), so the section is always part of the reference.
5. **No exercise exists twice.** The F6 version of 7.2.2.2 is not a node. 4B's front matter exercises have one reference each (MPR-$n$), and the indexer refuses a duplicate.
6. **The answer file has the exercise reference**, never its own number.

## 7.6 Research problems and the confirm list

**What K9 means here.** A node of kind K9 (06.3) is an exercise rated 46 to 50, or a problem that the answers call open. The open problem is stated as an open problem in `Open/`, with no answer in Lean (06.3). Its record has `status_checked_on` and a list of literature links. The site shows its state "as of" that date (12.2).

**The list from the files.** Exercises with a rating of 46 to 50, after the defects of 7.1 are removed: 6 and 2 in Volume 1, 21 and 7 in Volume 2, 25 and 3 in Volume 3, 44 and 1 in Volume 4A, 17 and 1 in Volume 4B, about 127 in total. The indexer reads each rating again from the PDF at S0. The 14 rated exactly 50, as the files show them:
- 1.2.1-14 (suspect, 7.1);
- 2.5-40 HM50;
- 3.5-17 HM50; 4.3.2-14 M50; 4.5.4-16, -33, -47 M50; 4.6.4-12 M50; one Volume 2 Notes on the Exercises sample, M50;
- 5.3.1-34 and -36 M50; 5.3.4-44 (50);
- 7-15 (50);
- MPR-136 HM50.

**Literature state** (B §4, 01.5). The links of exercise numbers to problems are [P] where report B gives the number and the files agree, and [U] otherwise.

| Problem | Node | Rating in the files | State, 2026-11-30 | Lean route |
|---|---|---|---|---|
| Middle levels conjecture, Knuth's symmetric form | 7.2.1.3-56 [P] | M49 | solved (Mütze 2014; Merino, Mička and Mütze 2020) | R9: a formal statement first; the proof is a large project |
| Sigma-tau Gray code for odd $n$ | 7.2.1.2-71 [P] | 48 | solved (Sawada and Williams 2018, 2020) | R9 |
| Minimum comparison sorting $S(n)$ | 5.3.1-34 or -36 [U] | M50 | partly settled: $S(16)=46$ refutes Knuth's conjecture $S(16)=45$; $S(23)$ to $S(25)$ open | R8 for small $n$ by a certificate; R9 |
| Optimal size and depth of sorting networks | 5.3.4-43, -44, -47, -62 [U which] | 48, 50, 47, 49 | $s(11)$, $s(12)$ settled with an Isabelle-checked certificate; depth known to 17 inputs | R8: SAT certificates through LRAT (04.9) |
| Scholz-Brauer conjecture | 4.6.3-29 or -31 [U] | M49, M46 | open; verified for $n < 5{,}784{,}689$ | R9 (low weight) |
| Dedekind numbers | 7.1.1 [U] | | $D(9)$ known (2023); $D(10)$ open | R8 is not practical; status only |
| Langford pairs | 7-15 or nearby [U] | 50 | $L(27)$, $L(28)$ known (2015) | status only |
| Minimum Boolean chains of 6 variables | 7.1.2-21 or -24 [U] | 46, 47 | open | status only |
| $SB(3,n)$ has no Hamiltonian cycle for even $n$ | 7.2.2.4-224@2026-04-10 [P] | 46 | claimed solved (arXiv 2605.09489); not yet in Knuth's text | R9: the proof is a sign argument, a good early Lean target (Q-17) |
| Claude's cycles | pre-fascicle 8a [P] | (in an answer) | solved; Lean proof by Morrison | port when it enters a released fascicle (05.4) |
| Van der Waerden numbers $W(3,k)$ | 7.2.2.2 [U] | | exact to $k=21$ [U] | R8 for small $k$ |
| Shellsort increments | 5.2.1 [U] | | open [U] | status only |

**The confirm list.** Knuth asks readers to confirm that these exercises and their answers are fully correct (01.7) [P]:
- MPR-28, -29, -50, -59, -61, -99, -103, -104, -121, -122, -127, -130, -131;
- 7.2.2-79; 7.2.2.1-29, -30;
- 7.2.2.2-6, -57, -165, -212, -306, -307, -308, -318, -322, -335, -339, -347, -356, -363, -442, -443, -444, -518;
- 7.2.2.3-483, -484 (Fascicle 7, outside the 5,372).

These 35 exercises are experiment E10 (13.4). They get statements at S1 and proofs by S3, ahead of the order of 04. They are sent to Knuth only in the form and at the time that his news page asks for (14.4, rule 4).

## 7.7 The companion corpus

The handbook and the lab use these. None of them is formalized as a book.

| Source | Use | Access |
|---|---|---|
| *Concrete Mathematics* (2nd ed., 1994) | spine of P1 (11.2); the notation of 06.1 follows it where TAOCP does | bought copy; cited, not copied |
| *Mathematics for the Analysis of Algorithms* (Greene and Knuth, 3rd ed., 1990) | spine of parts of P2 | bought copy |
| *An Introduction to the Analysis of Algorithms*, *Analytic Combinatorics* (Sedgewick and Flajolet) | spine of P2; R4 | booksite and bought copies |
| Knuth's CWEB programs | the lab oracles (13.1) | free download; licence per file |
| The Stanford GraphBase | data for the examples of Volume 4 | free download; unchanged |
| MMIXware | the MMIX oracle (13.1) | free download; unchanged |
| Knuth's Christmas lectures and Computer Musings | Notes and history in the handbook | free video |
| Knuth's errata files | 7.3 | free download |
