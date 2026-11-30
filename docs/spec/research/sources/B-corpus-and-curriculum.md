# B. TAOCP corpus and curriculum: sourced research report

Compiled 2026-11-30 for spec 2161-taocp. Every claim has a URL. Markers used:

- **[V]**: verified against the cited page during this research session.
- **[UNVERIFIED]**: from memory, from a secondary aggregator, or inferred. Re-check before it goes into the spec as fact.
- **[INFERRED]**: my own reading of tables of contents or other sources. These are judgments, not quotations.

Knuth's primary pages: https://www-cs-faculty.stanford.edu/~knuth/ plus taocp.html, news.html (archives news25/news21/news20.html), moratorium.html, programs.html, mmix.html, boss.html, musings.html.

---

## 0. Findings that change the spec

1. **Error-report moratorium.** Knuth will not look at error reports submitted after **25 November 2026** until he posts an updated errata list for the book concerned. The reason is that LLM-assisted readers send far more reports than he can handle, mostly duplicates. The page's list of "books for which errata are now welcome" is currently empty (https://www-cs-faculty.stanford.edu/~knuth/moratorium.html) [V; paraphrase]. **Effect:** goal G4/14.4 ("errors go to Knuth") must change. Keep a project errata ledger and send nothing during the moratorium. Afterwards, send only human-vetted plain-ASCII reports to taocp@cs.stanford.edu.
2. **Knuth's "please confirm" list.** news.html asks for letters saying "I have read exercise N and its answer very carefully, and I believe that it is 100% correct" for: MPR-28-29, -50, -59, -61, -99, -103-104, -121-122, -127, -130-131; 7.2.2-79; 7.2.2.2-6, -57, -165, -212, -306…308, -318, -322, -335, -339, -347, -356, -363, -442…444, -518 [V]. news25.html also listed 7.2.2.1-29/30 and 7.2.2.3-483/484 [V]. **These are ready-made Lean verification priorities.**
3. **F7 published; 4C started.** Vol 4 Fascicle 7, *Constraint Satisfaction* (§7.2.2.3): 5 Feb 2025, xiv+281 pp., "nearly 500 exercises", the opening ~275 pages of Volume 4C (taocp.html; news25.html; https://www.informit.com/store/art-of-computer-programming-volume-4-fascicle-7-constraint-9780135328248) [V]. **No Fascicle 8 is in print.** Only Pre-Fascicles 8a (Hamiltonian paths and cycles) and 9b (A potpourri of puzzles) exist [V].
4. **Lean has already been used on a TAOCP draft problem.** "Claude's Cycles" (28 Feb 2026, revised 14 Apr 2026, https://www-cs-faculty.stanford.edu/~knuth/papers/claude-cycles.pdf) solves a problem from the Pre-F 8a draft. Kim Morrison formalized the odd case in Lean by 4 Mar 2026 (https://github.com/kim-em/KnuthClaudeLean) [V]. Knuth closes the note: "please do not write to me with further thoughts about the topics considered here. Please work with like-minded researchers as much as you can, but without putting me into the loop!" [V]. The 30th Christmas lecture, **3 Dec 2026**, is titled "Claude and The Art of Computer Programming" (musings.html) [V].
5. **No systematic TAOCP formalization exists.** Only single-algorithm verifications were found (§3.2).

---

## 1. The complete TAOCP corpus (late 2026)

### 1.1 Published hardcover volumes

| Vol | Title | Edition and year | Pages (taocp.html) | ISBN | Chapters |
|---|---|---|---|---|---|
| 1 | Fundamental Algorithms | 3rd ed., 1997 | xx+650 | 0-201-89683-4 | 1, 2 |
| 2 | Seminumerical Algorithms | 3rd ed., 1997 | xiv+762 | 0-201-89684-2 | 3, 4 |
| 3 | Sorting and Searching | 2nd ed., 1998 | xiv+780 + foldout | 0-201-89685-0 | 5, 6 |
| 4A | Combinatorial Algorithms, Part 1 | 2011 | xvi+883 | 0-201-03804-8 | 7 (§7-7.2.1) |
| 4B | Combinatorial Algorithms, Part 2 | 2023 (released Sep/Oct 2022) | xviii+714 | 0-201-03806-4 | MPR + 7.2.2-7.2.2.2 |

Source: https://www-cs-faculty.stanford.edu/~knuth/taocp.html [V]. On printings, news.html says 4A is in its 26th printing and 4B (published "at the close of 2022") in its 4th [V]. InformIT lists 4B as published 28 Sep 2022 with a 2023 copyright (https://www.informit.com/store/art-of-computer-programming-volume-4b-combinatorial-9780201038064) [V]. First editions: Vol 1 1968, Vol 2 1969, Vol 3 1973 (https://en.wikipedia.org/wiki/The_Art_of_Computer_Programming) [V].

**Original 12-chapter plan, Jan 1962.** 1 Basic concepts; 2 Information structures; 3 Random numbers; 4 Arithmetic; 5 Sorting; 6 Searching; 7 Combinatorial searching; 8 Recursion; 9 Lexical scanning; 10 Parsing techniques; 11 Mathematical linguistics; 12 Programming language translation. Source: Wikipedia, above [V for the plan's existence and the planned volume contents; chapter titles 1-8 are confirmed by the book TOCs below].

### 1.2 Section lists (from publisher TOCs)

Starred sections (*) are those Knuth marks as skippable on a first reading.

**Volume 1 (3rd ed.)**: TOC with page numbers from the publisher preview PDF, https://api.pageplace.de/preview/DT0400.9780133488784_A23586207/preview-9780133488784_A23586207.pdf [V]

- Front matter: Preface v; Procedure for Reading This Set of Books xii; Notes on the Exercises xv.
- **Ch. 1 Basic Concepts** (p. 1): 1.1 Algorithms (1); 1.2 Mathematical Preliminaries (10): 1.2.1 Mathematical Induction (11), 1.2.2 Numbers, Powers, and Logarithms (21), 1.2.3 Sums and Products (27), 1.2.4 Integer Functions and Elementary Number Theory (39), 1.2.5 Permutations and Factorials (45), 1.2.6 Binomial Coefficients (52), 1.2.7 Harmonic Numbers (75), 1.2.8 Fibonacci Numbers (79), 1.2.9 Generating Functions (87), 1.2.10 Analysis of an Algorithm (96), *1.2.11 Asymptotic Representations (107): *1.2.11.1 The O-notation, *1.2.11.2 Euler's summation formula (111), *1.2.11.3 Some asymptotic calculations (116); 1.3 MIX (124): 1.3.1 Description of MIX, 1.3.2 The MIX Assembly Language (144), 1.3.3 Applications to Permutations (164); 1.4 Some Fundamental Programming Techniques (186): 1.4.1 Subroutines, 1.4.2 Coroutines (193), 1.4.3 Interpretive Routines (200): 1.4.3.1 A MIX simulator, *1.4.3.2 Trace routines; 1.4.4 Input and Output (215); 1.4.5 History and Bibliography (229).
- **Ch. 2 Information Structures** (p. 232): 2.1 Introduction; 2.2 Linear Lists (238): 2.2.1 Stacks, Queues, and Deques, 2.2.2 Sequential Allocation (244), 2.2.3 Linked Allocation (254), 2.2.4 Circular Lists (273), 2.2.5 Doubly Linked Lists (280), 2.2.6 Arrays and Orthogonal Lists (298); 2.3 Trees (308): 2.3.1 Traversing Binary Trees (318), 2.3.2 Binary Tree Representation of Trees (334), 2.3.3 Other Representations of Trees (348), 2.3.4 Basic Mathematical Properties of Trees (362): 2.3.4.1 Free trees, 2.3.4.2 Oriented trees (372), *2.3.4.3 The "infinity lemma" (382), *2.3.4.4 Enumeration of trees (386), 2.3.4.5 Path length (399), *2.3.4.6 History and bibliography (406); 2.3.5 Lists and Garbage Collection (408); 2.4 Multilinked Structures (424); 2.5 Dynamic Storage Allocation (435); 2.6 History and Bibliography (457).
- Answers to Exercises 466-618; App. A Tables of Numerical Quantities 619; App. B Index to Notations 623; App. C Index to Algorithms and Theorems 628; Index 630.

**Volume 2 (3rd ed.)**: TOC from https://www.pearson.de/media/muster/toc/toc_9780133488791.pdf [V] (no page numbers; 3.1 starts at p. 1 and 3.2 at p. 10 per the search snippet [UNVERIFIED])

- **Ch. 3 Random Numbers**: 3.1 Introduction; 3.2 Generating Uniform Random Numbers: 3.2.1 The Linear Congruential Method (3.2.1.1 Choice of modulus, 3.2.1.2 Choice of multiplier, 3.2.1.3 Potency), 3.2.2 Other Methods; 3.3 Statistical Tests: 3.3.1 General Test Procedures, 3.3.2 Empirical Tests, *3.3.3 Theoretical Tests, 3.3.4 The Spectral Test; 3.4 Other Types of Random Quantities: 3.4.1 Numerical Distributions, 3.4.2 Random Sampling and Shuffling; *3.5 What Is a Random Sequence?; 3.6 Summary.
- **Ch. 4 Arithmetic**: 4.1 Positional Number Systems; 4.2 Floating Point Arithmetic: 4.2.1 Single-Precision Calculations, 4.2.2 Accuracy of Floating Point Arithmetic, *4.2.3 Double-Precision Calculations, 4.2.4 Distribution of Floating Point Numbers; 4.3 Multiple-Precision Arithmetic: 4.3.1 The Classical Algorithms, *4.3.2 Modular Arithmetic, *4.3.3 How Fast Can We Multiply?; 4.4 Radix Conversion; 4.5 Rational Arithmetic: 4.5.1 Fractions, 4.5.2 The Greatest Common Divisor, *4.5.3 Analysis of Euclid's Algorithm, 4.5.4 Factoring into Primes; 4.6 Polynomial Arithmetic: 4.6.1 Division of Polynomials, *4.6.2 Factorization of Polynomials, 4.6.3 Evaluation of Powers, 4.6.4 Evaluation of Polynomials; *4.7 Manipulation of Power Series.
- Answers; App. A (constants in octal); B; C; Index.

**Volume 3 (2nd ed.)**: TOC from https://www.pearson.de/media/muster/toc/toc_9780133488838.pdf [V]. Page anchors: 5.1 at p. 11, 5.3.4 at 219, 5.4 at 248, 6.4 at 513, 6.5 at 559, Answers at 584 (search-result snippet of book TOC) [UNVERIFIED but consistent across 3 listings]

- **Ch. 5 Sorting**: *5.1 Combinatorial Properties of Permutations: *5.1.1 Inversions, *5.1.2 Permutations of a Multiset, *5.1.3 Runs, *5.1.4 Tableaux and Involutions; 5.2 Internal Sorting: 5.2.1 Insertion, 5.2.2 Exchanging, 5.2.3 Selection, 5.2.4 Merging, 5.2.5 Distribution; 5.3 Optimum Sorting: 5.3.1 Minimum-Comparison Sorting, *5.3.2 Minimum-Comparison Merging, *5.3.3 Minimum-Comparison Selection, *5.3.4 Networks for Sorting; 5.4 External Sorting: 5.4.1 Multiway Merging and Replacement Selection, *5.4.2 Polyphase Merge, *5.4.3 Cascade Merge, *5.4.4 Reading Tape Backwards, *5.4.5 Oscillating Sort, *5.4.6 Practical Considerations for Tape Merging, *5.4.7 External Radix Sorting, *5.4.8 Two-Tape Sorting, *5.4.9 Disks and Drums; 5.5 Summary, History, and Bibliography.
- **Ch. 6 Searching**: 6.1 Sequential Searching; 6.2 Searching by Comparison of Keys: 6.2.1 Ordered Table, 6.2.2 Binary Tree Searching, 6.2.3 Balanced Trees, 6.2.4 Multiway Trees; 6.3 Digital Searching; 6.4 Hashing; 6.5 Retrieval on Secondary Keys.

**Volume 4A**: TOC from the publisher preview PDF, https://api.pageplace.de/preview/DT0400.9780133488876_A23586211/preview-9780133488876_A23586211.pdf [V]

- Notes on the Exercises xi. **Ch. 7 Combinatorial Searching** (intro pp. 1-46: Langford pairs, the five questions of existence, construction, enumeration, generation and optimization, graphs and digraphs). 7.1 Zeros and Ones (47): 7.1.1 Boolean Basics (47), 7.1.2 Boolean Evaluation (96), 7.1.3 Bitwise Tricks and Techniques (133), 7.1.4 Binary Decision Diagrams (202); 7.2 Generating All Possibilities (281): 7.2.1 Generating Basic Combinatorial Patterns: 7.2.1.1 n-tuples (281), 7.2.1.2 permutations (319), 7.2.1.3 combinations (355), 7.2.1.4 partitions (390), 7.2.1.5 set partitions (415), 7.2.1.6 trees (440), 7.2.1.7 History and further references (486).
- Answers 514-817; App. A (constants in hexadecimal) 818; B 822; C 828; **App. D Index to Combinatorial Problems** 830; Index 834.

**Volume 4B**: structure from https://www.pearson.de/media/muster/toc/toc_9780137926794.pdf [V]; page numbers from Pearson listings via search [UNVERIFIED but consistent]

- **Mathematical Preliminaries Redux** (p. 1): inequalities; martingales; tail inequalities from martingales; applications; "statements that are almost sure, or even quite sure"; exercises. Knuth cites these as "MPR-n".
- **7.2.2 Backtrack Programming** (p. 30): data structures; Walker's method; permutations and Langford pairs; word rectangles; commafree codes; dynamic ordering of choices; sequential allocation redux; a general mechanism for doing and undoing; running time estimates; *estimating the number of solutions; factoring the problem; history; exercises.
- **7.2.2.1 Dancing links** (p. 65): exact cover; secondary items; progress reports; sudoku; polyominoes; polycubes; factoring an exact cover problem; color-controlled covering; introducing multiplicity; *a new dance step; *analysis of Algorithm X; *analysis of matching problems; *maintaining a decent focus; exploiting local equivalence; *preprocessing the options; minimum-cost solutions; *implementing the min-cost cutoffs; *dancing with ZDDs; three sets of exercises.
- **7.2.2.2 Satisfiability** (p. 185): example applications; backtracking algorithms; random clauses; resolution; clause-learning algorithms; Monte Carlo algorithms; the Local Lemma; *message-passing algorithms; *preprocessing of clauses; encoding constraints into clauses; unit propagation and forcing; symmetry breaking; satisfiability-preserving maps; one hundred test cases; tuning the parameters; exploiting parallelism; history; exercises.
- Answers p. 370; App. A-D; **App. E Answers to Puzzles in the Answers**; Index.

**Volume 4, Fascicle 7 (future 4C, part 1)**: https://www.informit.com/store/art-of-computer-programming-volume-4-fascicle-7-constraint-9780135328248 [V]

- Preface iii; **7.2.2.3 Constraint satisfaction** p. 1; Answers p. 158; Index to Algorithms and Theorems 262; Answers to Puzzles in the Answers 263; Index 264. Topics from the publisher blurb: CSP as a framework alongside XCC and SAT; computer vision; graph embedding; graceful graphs; new lookahead methods; search heuristics; cases where backtracking isn't needed; **sparse-set data structures and "dancing cells"**; knight's tours; fillomino.

### 1.3 Paperback fascicles (all from taocp.html [V])

| Fascicle | Title | Year | Pages | Absorbed into |
|---|---|---|---|---|
| V1 F1 | MMIX: A RISC Computer for the New Millennium | 2005 | v+134 | future Vol 1 (replaces §1.3) |
| V4 F0 | Introduction to Combinatorial Algorithms and Boolean Functions | 2008 | xii+216 | 4A |
| V4 F1 | Bitwise Tricks & Techniques; Binary Decision Diagrams | 2009 | xiii+261 | 4A |
| V4 F2 | Generating All Tuples and Permutations | 2005 | v+128 | 4A |
| V4 F3 | Generating All Combinations and Partitions | 2005 | vi+150 | 4A |
| V4 F4 | Generating All Trees; History of Combinatorial Generation | 2006 | vi+120 | 4A |
| V4 F5 | Mathematical Preliminaries Redux; Introduction to Backtracking; Dancing Links | 2019 | xiii+384 | 4B |
| V4 F6 | Satisfiability | 2015 | xiii+310 | 4B |
| V4 F7 | Constraint Satisfaction | 2025 | xiv+281 | 4C |

Wikipedia gives release dates: F5 2019-11-22; F6 2015-12-08; F7 2025-02-05 (https://en.wikipedia.org/wiki/The_Art_of_Computer_Programming) [V].

### 1.4 Pre-fascicles (alpha drafts, free PostScript)

Currently posted on taocp.html [V]:

- **Pre-Fascicle 8a**, *Hamiltonian Paths and Cycles* (§7.2.2.4): https://www-cs-faculty.stanford.edu/~knuth/fasc8a.ps.gz. "Updated frequently" (claude-cycles.pdf ref [3]). An arXiv paper cites a "10 April 2026 draft" (https://arxiv.org/abs/2605.09489) [V].
- **Pre-Fascicle 9b**, *A Potpourri of Puzzles* (§7.2.2.8): https://www-cs-faculty.stanford.edu/~knuth/fasc9b.ps.gz.
- **Prefascicle f7a**, a frozen free preview of Fascicle 7 that will not be maintained: fasc7a.ps.gz (news25.html) [V].

Superseded pre-fascicles: 5a/5b/5c (→ F5) and 6a (→ F6) (https://news.ycombinator.com/item?id=21289104) [UNVERIFIED labels]. **Spec implication:** exercise numbers change between drafts, so pin each node to a dated draft, as Li's "7.2.2.4-224 (10 April 2026 draft)" does.

### 1.5 Volume 4C and beyond: Knuth's published outline

From taocp.html [V]: 4A and 4B are "the first in a series of several subvolumes 4A, 4B, 4C, …". Knuth is "working full time on Volume 4C these days". The remaining Volume 4 outline:

7.2.2.3 Constraint satisfaction (**published, F7**); 7.2.2.4 Hamiltonian paths and cycles (**Pre-F 8a**); 7.2.2.5 Cliques; 7.2.2.6 Covers; 7.2.2.7 Squares; 7.2.2.8 A potpourri of puzzles (**Pre-F 9b**); 7.2.2.9 Estimating backtrack costs; 7.2.3 Generating inequivalent patterns; 7.3 Shortest paths; 7.4 Graph algorithms (7.4.1 Components and traversal: 7.4.1.1 Union-find, 7.4.1.2 Depth-first search, 7.4.1.3 Vertex and edge connectivity; 7.4.2 Special classes of graphs; 7.4.3 Expander graphs; 7.4.4 Random graphs); 7.5 Graphs and optimization (7.5.1 Bipartite matching … 7.5.6 Optimum orderings; intermediate titles [UNVERIFIED]); 7.6 Independence theory (7.6.1 Independence structures; 7.6.2 Efficient matroid algorithms); 7.7 Discrete dynamic programming; 7.8 Branch-and-bound techniques; 7.9 Herculean tasks (aka NP-hard problems); 7.10 Near-optimization; **Chapter 8 Recursion**.

Wikipedia: "the plan for Volume 4 has since expanded to include Volumes 4A, 4B, 4C, 4D, and possibly more". A 2020 Quanta article says Knuth "anticipates that the book will have at least parts A through F" (https://en.wikipedia.org/wiki/The_Art_of_Computer_Programming) [V via Wikipedia].

**Volume 5, Syntactic Algorithms** (in preparation): Ch. 9 Lexical scanning (including string search and data compression); Ch. 10 Parsing techniques [V, taocp.html]. **Volume 6**, Theory of context-free languages (Ch. 11), and **Volume 7**, Compiler techniques (Ch. 12), are planned only "if the things I want to say about those topics are still relevant and still haven't been said" [V paraphrase, taocp.html]. After Volume 5, Volumes 1-3 are to be revised with the beta-test fascicle material, and a "reader's digest" edition of Volumes 1-5 is planned [V]. No target years are given on taocp.html [V]. The mmix.html page still shows a stale "target date for the ultimate volumes is 2020" [V; obviously obsolete].

### 1.6 MIX → MMIX

- MMIX "will replace MIX in all subsequent editions of Volumes 1, 2, and 3" (taocp.html) [V]. Volume 1 Fascicle 1 (2005) is the MMIX tutorial. Volume 4A already uses MMIX [V].
- Volunteer translation efforts: MMIXmasters, http://mmixmasters.sourceforge.net; http://mmix.cs.hm.edu [V links].
- **The MMIX Supplement** by Martin Ruckert (Munich University of Applied Sciences), Addison-Wesley, Feb 2015, 224 pp., ISBN 978-0-13-399231-1, with a foreword by Knuth. It rewrites all MIX programs of Vols 1-3 in MMIX (https://www.oreilly.com/library/view/the-mmix-supplement/9780133992892/title.html) [V via listings]. Taocp.html calls it a "200-page companion" [V].
- MMIXware: Knuth, *MMIXware: A RISC Computer for the Third Millennium*, LNCS 1750 (1999), with a literate-programming simulator and assembler (https://www-cs-faculty.stanford.edu/~knuth/mmixware.html) [V that the page exists; bibliographic details UNVERIFIED].
- **Spec implication:** a Lean project needs semantics for both machines. MIX is the published text of Vols 1-3. MMIX is the text of 4A/4B/F7 and the future of Vols 1-3. The MMIXware CWEB source is an executable reference specification to test a Lean MMIX model against.

### 1.7 Exercise counts

| Unit | Exercises | Source |
|---|---|---|
| Vol 1 (3rd ed.) | ~900-1,100 (est.) | [UNVERIFIED estimate; no published count found] |
| Vol 2 (3rd ed.) | ~900-1,200 (est.) | [UNVERIFIED] |
| Vol 3 (2nd ed.) | ~900-1,200 (est.) | [UNVERIFIED] |
| Vol 4A | "approximately 1500" | publisher blurb (Apple Books/ACM DL/Amazon, e.g. https://books.apple.com/us/book/art-of-computer-programming-volume-4a-the/id918549914) [V via search] |
| Vol 4B | ≈1,189 counted in F5 (663) + F6 (526); the final book may differ slightly | TUGboat 41:1 review, https://tug.org/books/reviews/tb127reviews-knuth-fascicle5.html [V via search snippet]. Dancing links alone has 450 in three sets [V]. Knuth: SAT has "more than 500" [V] |
| F7 (§7.2.2.3) | "nearly 500" | InformIT [V] |
| Pre-F 8a, 9b | hundreds; changing | [UNVERIFIED] |
| Concrete Mathematics | "more than 500" | https://www-cs-faculty.stanford.edu/~knuth/gkp.html [V] |

The project's own spec (02.4, citing its 07.2) uses **≈5,360 exercises in Vols 1-4B, of which 17 are rated 50 and 210 are rated 41-49**. That is consistent with the table: 5,360 − 1,500 − ~1,200 ≈ 2,660 for Vols 1-3, about 890 per volume. That count comes from the internal indexer, not from a public source. Per-volume counts should be measured by the S0 indexer and published. Knuth also notes that several sections of 4A have more than 100 exercises (4A Notes on the Exercises, via search) [UNVERIFIED wording].

### 1.8 The rating system of Volume 1 (3rd ed.), in the project's words

Source: Volume 1, Notes on the Exercises, pages xv to xvii, read in the publisher preview (https://api.pageplace.de/preview/DT0400.9780133488784_A23586207/preview-9780133488784_A23586207.pdf) [V]. The public copy of this report gives a paraphrase and not the text. The private copy of the report keeps the text for the owner.

- **The numbers.** A rating is a number from 00 to 50 on a scale that Knuth calls logarithmic. 00 is an exercise that a reader who understood the text answers at once. 10 takes about a minute. 20 is an average exercise of about a quarter of an hour. 30 is moderately hard and can take some hours. 40 is a term project. 50 is a research problem that was not solved when the section was written. A number between two marks is read by interpolation.
- **The last digit.** The remainder of the rating modulo 5 measures the amount of routine work. A 24 can take longer than a 25, and the 25 needs more ideas.
- **Research problems.** Every rating of 46 or more is an open problem. The number grows with the attacks that the problem resisted. A 50 that a reader solves can come back as a 40 in a later printing or in the errata.
- **M and HM.** M marks an exercise with more mathematics than a reader who only wants to program the algorithms needs. HM marks an exercise that needs calculus or other mathematics that the book does not develop. HM does not mean that the exercise is hard.
- **The arrowhead.** An arrowhead marks an exercise that is especially instructive and recommended. Knuth asks every reader to try at least all exercises rated 10 or less.
- **Earlier answers.** A reader may use the answers of earlier exercises unless the exercise says otherwise. So exercise $n+1$ can have a lower rating than exercise $n$ even when it contains exercise $n$ as a special case. **This is a dependency rule that the Lean dependency graph must model.**
- **The sample exercises.** The notes give sample exercises for the scale, among them an HM45 that was a famous open problem when the volume first appeared. Volume 4B uses another famous problem for the same slot (https://www.informit.com/articles/article.aspx?p=3150366&seqNum=2) [V]. The Volume 1 example has been solved since, which is a direct example of rating drift.
- **Newer printings.** The newer volumes add a short joke to the definition of 00 (search snippet of 4A and 4B) [UNVERIFIED exact wording].

**Spec implication:** store `rating` as {prefix ∈ {∅, M, HM}, number 0-50, recommended: bool}, with a `rating_as_of` (edition/printing). A 50 that was solved may become 40 in a later printing, so re-sync from the errata.

---

## 2. Companions and prerequisites

### 2.1 Knuth's related books

| Book | Details | Role for the project | Source |
|---|---|---|---|
| **Concrete Mathematics** (Graham, Knuth, Patashnik) | 2nd ed. 1994, xiii+657 pp., ISBN 0-201-55802-5. Based on Knuth's Stanford course, 1970-1989. Topics: sums, recurrences, integer functions, elementary number theory, binomial coefficients, special numbers, generating functions, discrete probability, asymptotics. Gosper-Zeilberger added in the 2nd ed. "More than 500" exercises with complete answers. 1988/89 sample exams online. Errata to the 34th printing (Jan 2022, Bernoulli-number definition change) | Prerequisite volume for §1.2 and most M-rated exercises | https://www-cs-faculty.stanford.edu/~knuth/gkp.html [V] |
| **Mathematics for the Analysis of Algorithms** (Greene & Knuth) | 3rd ed., Birkhäuser 1990, viii+132 pp. Binomial identities, recurrences, operator methods, asymptotics (Stieltjes integration, asymptotics from generating functions). About half the book is Stanford exam problems with solutions. Errata updated 26 Nov 2024 | Bridge to HM-rated analysis in Vol 3 and 4 | https://www-cs-faculty.stanford.edu/~knuth/gk.html [V] |
| **Selected Papers** (CSLI), 9 vols 1992-2011 | most relevant: **Analysis of Algorithms (2000)**, **Discrete Mathematics (2003)**, **Design of Algorithms (2010)**, **Fun and Games (2011)** | Original papers behind many sections and exercises | https://cs.stanford.edu/~knuth/selected.html [V via search]; https://en.wikipedia.org/wiki/Selected_papers_series_of_Knuth |
| **The Stanford GraphBase** | ACM Press/Addison-Wesley 1993/94, viii+576 pp. 30+ literate programs and standard graph datasets. Knuth says Vol 4 uses it for many examples. Updated sources: https://github.com/ascherer/sgb | Data and generators behind 4A/4B/4C examples. Needed to reproduce numeric claims | https://www-cs-faculty.stanford.edu/~knuth/sgb.html [V] |
| **Literate Programming** / **CWEB** (Knuth & Levy) | CWEB is the language of almost all of Knuth's programs | Reference implementations to differential-test against | https://www-cs-faculty.stanford.edu/~knuth/lp.html, /cweb.html [V links exist] |
| **Knuth's programs page** | CWEB programs keyed to algorithms: SAT0/SAT0W/SAT8/SAT9/SAT10/SAT11/SAT13 (7.2.2.2 Algorithms A, B, W, S, D, L, C); DLX1/2/3/5/6 (7.2.2.1 X, C, M, C$, Z); SSXCC (dancing cells); DYNAHAM, HAMSAT (7.2.2.4); BDD14/15, SIMPATH (7.1.4); GARSIA-WACHS (6.2.2G); RANARRAY; BACK-* (7.2.2). No license stated | **Executable oracle** for differential testing of Lean versions | https://www-cs-faculty.stanford.edu/~knuth/programs.html [V] |
| **MMIXware**, **MMIX Supplement** | see §1.6 | Machine semantics | §1.6 |

### 2.2 Non-Knuth analytic companions

- **Sedgewick & Flajolet, *An Introduction to the Analysis of Algorithms***, 2nd ed. (2013/2015 per booksite). Chapters: Analysis of Algorithms; Recurrence Relations; Generating Functions; Asymptotic Approximations; Analytic Combinatorics; Trees; Permutations; Strings and Tries; Words and Maps. https://aofa.cs.princeton.edu/home/ [V]. Maps almost one to one onto §1.2.9-1.2.11, §2.3.4, §5.1, §6.2-6.3.
- **Flajolet & Sedgewick, *Analytic Combinatorics*** (Cambridge UP, 2009; free PDF on the booksite). Chapters: OGFs and combinatorial structures; labelled structures and EGFs; multivariate GFs; complex analysis with rational/meromorphic asymptotics; applications; singularity analysis; applications; **saddle-point asymptotics**; multivariate asymptotics and limit laws. https://ac.cs.princeton.edu/home/ [V for chapters and free PDF; year and publisher UNVERIFIED on the page]. Its appendices also cover Mellin transforms [UNVERIFIED]. This is the standard modern treatment of the HM material scattered through Vols 1, 3 and 4A.

### 2.3 Math assumed by chapter [INFERRED from TOCs; Mathlib readiness is a rough judgment]

| Part | Mathematics assumed or developed | Mathlib readiness |
|---|---|---|
| 1.2.1-1.2.8 | induction, sums, floor/ceiling, elementary number theory, factorials/gamma/Stirling, binomial identities, harmonic and Fibonacci numbers | Strong |
| 1.2.9-1.2.11 | OGF/EGF, probability generating functions, O-notation, **Euler-Maclaurin with remainder**, Bernoulli numbers | Partial (`PowerSeries`, `Asymptotics`; Euler-Maclaurin missing) |
| 1.3-1.4 | MIX semantics, coroutines, interpreters | Project-built |
| 2.3.4, 2.5 | free/oriented trees, **König's infinity lemma**, tree enumeration (Cayley, Lagrange inversion), path length; storage allocation | Partial |
| Ch. 3 | modular arithmetic, primitive roots, Carmichael λ; chi-square/KS statistics; **lattices for the spectral test**; discrepancy; Kolmogorov-style randomness (*3.5) | NT strong; statistics weak; 3.5 hard |
| Ch. 4 | floating-point error analysis; **continued fractions, Gauss-Kuzmin/Wirsing** (4.5.3); primality and factoring; **polynomials over finite fields, Berlekamp**; FFT; **addition chains**; power series, Lagrange inversion | Algebra strong; ergodic/analytic parts weak |
| Ch. 5 | inversions, multisets, Eulerian numbers, **Young tableaux, RSK, hook-length**, saddle point (involutions), decision-tree lower bounds, **0-1 principle**, generalized Fibonacci (polyphase) | Partial; RSK/hook length absent or partial [UNVERIFIED] |
| Ch. 6 | BST and AVL analysis (Fibonacci trees), B-trees, **tries: Mellin transform and gamma asymptotics (HM)**, hashing (Ramanujan Q-function), designs (6.5) | Mellin missing |
| 7, 7.1 | Boolean function classes (monotone, threshold, Horn, Krom, median), **Boolean chains**, broadword/2-adic tricks, **BDD/ZDD theory** | Small; `BitVec` + `bv_decide` help 7.1.3 |
| 7.2.1 | Gray codes and Hamiltonicity, **permutation groups (Sims tables)**, Euler's pentagonal theorem, **Hardy-Ramanujan-Rademacher asymptotics**, Stirling/Bell numbers, Catalan, Tamari lattice | Group theory strong; partition asymptotics absent |
| MPR | probability inequalities, martingales and tail bounds, FKG, four-functions theorem, Local Lemma, KL divergence, coupling from the past | Measure theory present; discrete toolkit thin |
| 7.2.2-7.2.2.2 | backtrack estimation, exact cover, **resolution and proof complexity**, random k-SAT, algorithmic Local Lemma, message passing, encodings, symmetry breaking, van der Waerden numbers | **Verified LRAT checker in Lean core** (`bv_decide`; https://lean-lang.org/doc/api/Std/Tactic/BVDecide.html [V]) |
| F7, 4C plan | CSP consistency and lookahead, graph embedding, graceful labelings, sparse sets; later shortest paths, union-find, DFS, connectivity, expanders, random graphs, matching/flows, **matroids (7.6)**, DP, NP-hardness | Mixed; Mathlib has `Matroid` [UNVERIFIED depth] |

Cross-cutting: **linear algebra over GF(2)** (Vol 2 LFSRs and Berlekamp; 4A bit matrices) and **lattice theory** (spectral test, Tamari lattice, distributive lattices in FKG) [INFERRED].

---

## 3. Courses, solution resources and errata

### 3.1 Courses that teach this material

| Course | Status, 2025-26 | Relation to TAOCP | Source |
|---|---|---|---|
| Knuth's **Concrete Mathematics** course, Stanford | Taught 1970-1989; Knuth taught it "ten times". Originally used TAOCP §1.2 as its text | The origin of the GKP book | https://www-cs-faculty.stanford.edu/~knuth/gkp.html [V]; Stanford oral history, https://stacks.stanford.edu/file/druid:jq248bz8097/jq248bz8097_SC0932_s5_Knuth_script.pdf [V via search]. Course number (CS 260?) [UNVERIFIED] |
| Stanford **CS 97SI** | No evidence found of a TAOCP link. CS 97SI is believed to be a programming-contest seminar | Not a TAOCP course [UNVERIFIED] | none found |
| **MIT 6.1200J / 18.062J** (formerly 6.042J), Mathematics for Computer Science | Spring 2024 OCW (Demaine, Abel, Chapman). Text: Lehman-Leighton-Meyer, CC BY-SA | Overlaps §1.2 and GKP chs. 1-2, 4-5, 8-9; a prerequisite-level course | https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/pages/syllabus/ [V]; text https://courses.csail.mit.edu/6.042/spring18/mcs.pdf |
| **Princeton / Coursera: Analysis of Algorithms** (Sedgewick) | Booksite since 2011, MOOC since 2013 | §1.2.9-1.2.11, Vol 3 analyses | https://www.coursera.org/learn/analysis-of-algorithms, https://aofa.cs.princeton.edu [V] |
| **Princeton / Coursera: Analytic Combinatorics** (Sedgewick) | Running since 2018 | HM asymptotics (saddle point, singularity analysis) | https://www.coursera.org/learn/analytic-combinatorics, https://sedgewick.io/ [V] |
| GKP adoptions elsewhere | MNIT Jaipur 2026 CSE scheme (reference); UCSB Math 116 (2005, main text) | evidence of GKP as a text | https://www.mnit.ac.in/dept_cse/downloads/Syllabus/UG/2026_CSE_UG_1st_Scheme.pdf; https://web.math.ucsb.edu/~jon.mccammond/courses/spring05/116/syllabus.html [V via search] |
| Knuth's lectures | Computer Musings, Christmas lectures, MIT fall-1999 lectures (YouTube) | per-section primary lectures | https://www-cs-faculty.stanford.edu/~knuth/musings.html [V] |

No current university course was found that uses TAOCP Vol 4 as its primary text (search: no syllabi) [V negative result].

**Christmas lectures 2015-2026** (https://www-cs-faculty.stanford.edu/~knuth/musings.html, news20.html) [V]:

2015 Universal Commafree Codes (7.2.2); 2016 Hamiltonian Paths in Antiquity (7.2.2.4); 2017 A Conjecture That Had To Be True; 2018 Dancing Links (7.2.2.1); 2019 Pi and TAOCP; **2020 and 2021: none** ("no Christmas lecture this year"); 7 Dec 2022 Twintrees, Baxter Permutations, and Floorplans; 6 Dec 2023 Dancing Cells (7.2.2.3); 5 Dec 2024 Strong Components and Weak Components (7.4.1, planned); 4 Dec 2025 Adventures with Knight's Tours (7.2.2.4); **3 Dec 2026 Claude and The Art of Computer Programming (30th; upcoming)**. The section links in parentheses are [INFERRED].

### 3.2 Existing solution resources

- **The books' own answers.** "Solutions to most of the exercises appear in the answer section". Answers "will often be quite short", sometimes giving "less information than was asked; often it gives more" (Vol 1 Notes on the Exercises) [V]. 4B and F7 add "Answers to Puzzles in the Answers" [V]. **Copyright caution:** the answers are Pearson/Addison-Wesley copyrighted text. The handbook must paraphrase and cite by exercise ID (Knuth's own format, e.g. "7.2.2.2-518"), never reproduce text.
- **Concrete Mathematics:** complete answers for all exercises except research problems, which get hints (GKP preface via https://ptgmedia.pearsoncmg.com/images/9780201558029/samplepages/9780201558029.pdf) [V via search].
- **Community repos (GitHub)**, all partial and informal:
  - Solutions: github.com/QuantamHD/TAOCP-Solutions (LaTeX, ch. 1, stale); github.com/mnaoumov/taocp-solutions (§1.1-1.2.8); github.com/LACSRG/TAOCP (goal: all exercises rated <40); github.com/Schinkenkoenig/taocp (Vols 1-4B, Markdown + Odin); github.com/tordmjohnson/taocp.
  - Code: dkettlestrings/taocp (MIX emulator), tlehman/taocp-exercises, brhannan/taocp, Qazzian/taocp.
  - Topic index: https://github.com/topics/taocp (includes an LLM-assisted result for a Pre-F 8a exercise) [V via search]
  - The sister project **tamnd/taocp-solver** has about 3,860 informal, model-judged solutions, 2,229 of them marked unverified (spec 02.2) [internal].
- **Lean prior art on TAOCP material:**
  - Kim Morrison, KnuthClaudeLean (odd-m Claude's cycles proof; checked with Comparator; `Challenge.lean` is the audit file): https://github.com/kim-em/KnuthClaudeLean [V via search]
  - no-way-labs/residue (full odd/even solution; Lean formalization marked "in progress"): https://github.com/no-way-labs/residue [V via search]
  - Google DeepMind LEAP formalized an even-m subproblem (>5,000 Lean lines): https://arxiv.org/pdf/2606.03303 [V via search]
  - a 3,389-line, sorry-free odd-case formalization described on Medium: https://medium.com/@mikito3/from-knuth-to-lean-formalizing-claudes-cycles-one-broken-lemma-at-a-time-5ce16302fd01 [UNVERIFIED]
- **Other formal verifications of TAOCP algorithms** (non-Lean): Knuth's prime algorithm in Coq (Théry), https://www.researchgate.net/publication/252635146; KMP in Coq/Why3/Isabelle; Dancing Links in ACL2 (Hardin, Rust implementation) cited in https://arxiv.org/pdf/2504.14561; survey by Manuel Eberl, https://www21.in.tum.de/~eberlm/pdfs/algorithms_survey.pdf [V via search; ACL2 paper author UNVERIFIED].

### 3.3 Errata and rewards

- Errata files per volume (short form, long form, TeX form) are on taocp.html. Recent updates: Vol 1 31 May 2026; Vols 2 and 3 9 Jun 2026; 4A 9 Sep 2025; 4B 16 Apr 2026; V1F1 8 Jan 2025; **V4F7 7 Nov 2026** [V].
- Reward: **0x$1.00 ($2.56)** to the first finder of each error and **0x$0.20 ($0.32)** for each valuable suggestion, deposited at the **Bank of San Serriffe**. Knuth aims to reply within nine months [V, taocp.html].
- The Bank of San Serriffe was founded October 2008. Balances reflect rewards for errors reported since the start of 2006, are listed as of 21 June 2026, and are in hexadecimal dollars at 0x$1 = US$2.56. The top account is Udo Wermuth at 0x$c16.e8. Many real checks were issued 1968-2005 (https://www-cs-faculty.stanford.edu/~knuth/boss.html) [V]. Real checks ended because of check fraud [UNVERIFIED; the page links an explanation not retrieved].
- **The moratorium of 25 Nov 2026 overrides the above** until the per-book list reopens (§0.1).

---

## 4. Research problems (rated 46-50 and open problems in the text)

This is not exhaustive: the full list needs the indexer over the books. Below are items with public status. Exercise numbers are given only where a source states them.

| # | Problem (location) | Rating | Status, Nov 2026 | Sources |
|---|---|---|---|---|
| R1 | **Middle levels conjecture**; Knuth's stronger rotation-symmetric version (4A §7.2.1.3, problem 56, p. 735) | 49, "hardest open problem in the book" | **Solved.** Mütze 2014 (arXiv 1404.4442), journal 2016; short proof by Gregor-Mütze-Nummenpalo 2018. Knuth's symmetric version solved by Merino-Mička-Mütze 2020 | https://arxiv.org/pdf/2007.07164; https://mathworld.wolfram.com/MiddleLevelsConjecture.html; https://arxiv.org/pdf/1710.08249 [V via search] |
| R2 | **Sigma-tau Gray code** for permutations, odd n (4A §7.2.1.2, problem 71) | 48 | **Solved.** Sawada-Williams: Hamilton path at SODA 2018; Hamilton cycle in ACM TALG 16(1) 2020. O(1)-time successor later (SPIRE) | https://socs.uoguelph.ca/~sawada/papers/sigmaTauCycle.pdf; https://dl.acm.org/doi/10.5555/3174304.3175307 [V via search] |
| R3 | **Minimum-comparison sorting S(n)** (Vol 3 §5.3.1; Knuth conjectured S(16)=45) | research-level | S(n)=F(n) (Ford-Johnson) for all n ≤ 22 (Wells 1965 n=12; Kasai 1994 n=13; Peczarski 2004 n=14, 15, 22). **Stober-Weiß, ALENEX 2023: S(16)=46, S(17)=50, S(18)=54, disproving Knuth's S(16)=45**, and S(28) ≥ 99. **S(23), S(24), S(25) open.** Ford-Johnson beaten at n=26 (Sager) [UNVERIFIED; a 2026 preprint claims 90 comparisons for 26] | https://arxiv.org/abs/2206.05597; https://oeis.org/A036604; https://en.wikipedia.org/wiki/Merge-insertion_sort [V via search] |
| R4 | **Optimal sorting-network size s(n)** (Vol 3 §5.3.4) | research-level | s(9)=25, s(10)=29: Codish-Cruz-Filipe-Frank-Schneider-Kamp 2014 (arXiv 1405.5754; ICTAI 2014; JCSS 2016). **s(11)=35, s(12)=39: Harder 2020 (arXiv 2012.04400), with a certificate checked by an Isabelle/HOL-verified checker; "positively settles the optimality of the networks given in TAOCP vol. 3"**. s(13) open (45 suffice) | https://arxiv.org/abs/1405.5754; https://arxiv.org/pdf/2012.04400; https://problemhive.org/s/cs-theory/p/gbxkd [V via search] |
| R5 | **Optimal sorting-network depth** (Vol 3 §5.3.4) | research-level | n ≤ 10 known by 1989 (Parberry). **n=11-16: Bundala-Závodný 2014 (SAT)**: depth 8 for 11-12 and 9 for 13-16. **n=17: depth 10, Ehlers-Müller 2015**, extended in Codish et al. JCSS | https://arxiv.org/pdf/1310.6271; https://arxiv.org/pdf/1501.06946; https://arxiv.org/html/1507.01428 [V via search] |
| R6 | **Dedekind numbers** (count of monotone Boolean functions; 4A §7.1.1 [UNVERIFIED location]) | none | **D(9) = 286386577668298411128469151667598498812366**, found independently in 2023 by Jäkel (GPU; arXiv 2304.00895) and by Van Hirtum et al. (FPGA; arXiv 2304.03039). D(10) open | https://arxiv.org/pdf/2304.00895; https://ar5iv.labs.arxiv.org/html/2304.03039 [V via search] |
| R7 | **Langford pair counts** L(n) (4A ch. 7 opening, eq. (1), lists through L(24)) | none | **L(27), L(28) computed in 2015** (Assarpour-Bar-Noy-Liu, arXiv 1507.00315; Krajecki team agreed in 2016). L(31) claimed in a 2026 GitHub repo [UNVERIFIED] | https://arxiv.org/abs/1507.00315; https://dialectrix.com/langford/Timeline.html; https://github.com/Jourdelune/langford31 |
| R8 | **Minimum Boolean chains** (4A §7.1.2) | various | Knuth computed C(f) for all 5-variable functions (2011). **6-variable exact costs open.** Knuth's MOD3 conjecture (answer to exercise 480 per Kulikov et al. [UNVERIFIED numbering]) has a matching upper bound but no lower bound | https://drops.dagstuhl.de/storage/00lipics/lipics-vol241-mfcs2022/LIPIcs.MFCS.2022.67/LIPIcs.MFCS.2022.67.pdf; https://cp4space.hatsya.com/wp-content/uploads/2023/03/sfobc_transcript.pdf [V via search] |
| R9 | **Scholz-Brauer conjecture** l(2ⁿ−1) ≤ n−1+l(n) (Vol 2 §4.6.3) | research-level [UNVERIFIED rating] | **Open.** Verified for n < 5,784,689 (Clift, Computing 91, 2011). Equality is not always tight (Clift, 2024). Knuth verified n ≤ 16 | https://link.springer.com/content/pdf/10.1007/s00607-010-0118-8.pdf; https://en.wikipedia.org/wiki/Scholz_conjecture; https://math.colgate.edu/~integers/a17Proc23/a17Proc23.pdf [V via search] |
| R10 | **"Claude's cycles"**: decompose the arcs of Cay(Z_m³, {e₀,e₁,e₂}) into 3 Hamiltonian cycles, m > 2 (from the answer to an exercise in Pre-F 8a, §7.2.2.4) | (in the answer) | **Solved 2026.** Odd m: Claude Opus 4.6 (coached by F. Stappers), proof by Knuth, **Lean by Kim Morrison (4 Mar 2026)**. Even m ≥ 8: GPT-5.3-codex code and a GPT-5.4 Pro proof (Ho Boon Suan). Unified simpler constructions: Aquino-Michaels (GPT + Claude). m=2 impossible (Aubert-Schneider 1982) | https://www-cs-faculty.stanford.edu/~knuth/papers/claude-cycles.pdf [V] |
| R11 | **SB(3,n) has no Hamiltonian cycle for even n** (Pre-F 8a, exercise 7.2.2.4-224, 10 Apr 2026 draft) | 46 | **Claimed solved** by Shisheng Li, arXiv 2605.09489 (May 2026), with a sign-of-permutation proof extending to odd m ≡ 3 (mod 4). Not yet reflected by Knuth [UNVERIFIED acceptance] | https://arxiv.org/abs/2605.09489 [V] |
| R12 | **Van der Waerden numbers W(3,k)** (4B §7.2.2.2 examples; Knuth asks readers to verify a new lower bound in 7.2.2.2-6) | none | Exact through k=19 (Ahmed-Kullmann-Snevily); k=20 = 389 (Kouril); **k=21 = 416 (Nahmias, "Lean-checked" per Wikipedia)** [UNVERIFIED Lean claim]. Green disproved the W(3,k)=O(k²) conjecture | https://en.wikipedia.org/wiki/Van_der_Waerden_number; https://arxiv.org/html/1102.5433v4 [V via search] |
| R13 | **Knight's tour counts** (7.2.2.4; 2025 Christmas lecture) | none | Closed tours: 13,267,364,410,532 undirected (McKay 1997). Open tours: G = 1,224,489,260,686,244 geometrically distinct (Chernov) | https://arxiv.org/pdf/1507.03642; https://en.wikipedia.org/wiki/Knight's_tour [V via search] |
| R15 | Shellsort: best increments and asymptotic average case (Vol 3 §5.2.1) | [UNVERIFIED] | Open [UNVERIFIED] | none |

**Spec implication:** status for 46-50 problems now changes month to month. A "research" node needs `status_checked_on` and a list of literature links, and the site has to say the status is "as of" a date. Some of these, such as R4/R5 via SAT certificates and R6/R7 via counting, have computational certificates that Lean can check (`bv_decide`/LRAT for UNSAT claims; `native_decide` for counts, flagged `proved-native`).

---

## 5. Handbook models and recommendations

### 5.1 Models studied

| Model | Structure | What to copy |
|---|---|---|
| **Knuth, TAOCP** | Graded exercises per section; terse answers at the back; "answers to puzzles in the answers"; indexes of algorithms, notation, combinatorial problems | Rating codes, the answer-dependency rule, indexes as first-class artifacts |
| **Concrete Mathematics** | Six exercise classes: **warmups, basics, homework, exam problems, bonus problems, research problems**. Complete answers except research, which get hints. **Margin graffiti** from the first students ("Please do all the warmups in all the chapters!") | Student-voice margin notes; an exercise taxonomy by *purpose*, alongside difficulty (GKP preface, https://ptgmedia.pearsoncmg.com/images/9780201558029/samplepages/9780201558029.pdf; https://en.wikipedia.org/wiki/Concrete_Mathematics) [V via search] |
| **Pólya-Szegő, *Problems and Theorems in Analysis*** | Problems first, brief solutions at the end. "Isolated problems are rare": problems come in **sequences** that build one idea (MAA review) | Exercise chains that lead to a theorem (https://old.maa.org/press/maa-reviews/problems-and-theorems-in-analysis-i-series-integral-calculus-theory-of-functions) [V via search] |
| **Spivak, *Calculus*** | ~625 problems; selected answers in the book; separate **Combined Answer Book** (~450 pp.) | Split into a main volume and a Solutions volume (https://mathpop.com/products/combined-answer-book-for-calculus-third-and-fourth-editions) [V via search] |
| **Tao, *Analysis I* Lean companion** (launched 31 May 2025) | One Lean file per section; **exercises as `sorry`**; own definitions first, then a switch to Mathlib via isomorphisms; **no official solutions** (forks host them); lesson: worked examples before exercises | https://github.com/teorth/analysis; https://terrytao.wordpress.com/2025/05/31/a-lean-companion-to-analysis-i/ [V] |
| **Mathematics in Lean** (Avigad, Massot) | **One source generates text, exercise files and solution files** via markup (`TEXT:`, `QUOTE:`, `SOLUTIONS:`); solutions are Lean-checked but hidden | The build pattern: https://github.com/avigad/mathematics_in_lean_source; https://leanprover-community.github.io/mathematics_in_lean/ [V via search] |
| **Verso** (Lean documentation tool) | Books as Lean files; every example checked at build; used for the Lean Reference Manual | The handbook toolchain: https://github.com/leanprover/verso; https://verso.lean-lang.org/ [V via search] |
| **Flajolet-Sedgewick; Greene-Knuth** | Free booksite + MOOC + slides (https://ac.cs.princeton.edu/home/); Greene-Knuth is half notes, half exam problems with solutions (gk.html) | Free online companion; "exam" problem sets [V] |

### 5.2 Recommendations for the handbook series [INFERRED design advice]

1. **Series layout.** *Prerequisite volumes:* P1 Concrete Math for TAOCP (§1.2), P2 Asymptotics and Analytic Combinatorics, P3 Discrete Probability (for MPR), P4 Machines (MIX/MMIX semantics and a program logic). *Companions:* one per unit (1, 2, 3, 4A, 4B, F7), plus living drafts for 8a and 9b. Each companion gets a separate **Solutions** volume (Spivak/MIL).
2. **Per-section template**, written in Verso so every Lean fragment is checked:
   - a map citing Knuth IDs ("Algorithm 7.2.2.1X", "7.2.2.2-518") with no copied text;
   - prerequisites (P-volume and Mathlib links);
   - our own narrative, with prose on the left and the Lean def/theorem plus fidelity notes on the right;
   - an algorithm card: Knuth-style steps, Lean implementation, correctness and cost theorems, and a differential test against the CWEB program;
   - an exercise ladder: Knuth's rating, GKP purpose class, Lean status (stated/proved/proved-native/refuted/open/informal), and a separate formalization-difficulty tag;
   - graffiti-style margin notes;
   - a dated frontier box for exercises rated 46-50.
3. **Faithful core with `sorry` stubs** (Tao). Proofs live in a parallel `Solutions` namespace generated from a single MIL-style source.
4. **Model the answer-dependency rule.** Exercise n may import earlier answers unless the text forbids it.
5. **Copyright.** Paraphrase and cite by number. Never reproduce TAOCP text or answers.
6. **Errata etiquette.** Keep a project errata ledger. Send nothing during the 25 Nov 2026 moratorium. Afterwards, send only human-checked batches with Lean links, prioritising Knuth's "please confirm" list (§0.2). On Claude's-cycles-type follow-ups, do not write to Knuth: he asked not to be put in the loop.
7. **Pilots.** §1.2 (best Mathlib coverage) and the "please confirm" exercises (highest value to the author).
8. **Pre-fascicle drift.** Pin each 4C node to a dated draft and re-map on every update.

---

## 6. Open verification tasks for the spec owner

- [ ] Count exercises per volume and section and the rating distribution (00-50, M/HM, ▶). No public source has them for Vols 1-3.
- [ ] Confirm the 4A exercise numbers and locations for the Dedekind numbers (R6) and Boolean chain conjectures (R8), and the Vol 2/3 exercise numbers and ratings for Scholz-Brauer (R9) and Shellsort (R15).
- [ ] Retrieve Pre-F 8a and 9b (the server refused connections to the .ps.gz during this session), get the current exercise counts, and extract all 46-50 ratings.
- [ ] Verify the Ford-Johnson n=26 claim (R3) and the Nahmias W(3,21) Lean claim (R12).
- [ ] Confirm the Stanford course numbers (Concrete Mathematics, CS 97SI).
