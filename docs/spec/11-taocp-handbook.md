# 11. tamnd/taocp-handbook: The TAOCP Handbook

The handbook teaches the mathematics and the algorithms of *The Art of Computer Programming* to a student who reads it next to the book. It has three parts:
- **The prerequisite volumes, P0 to P8.** They teach the mathematics, the machines and the reasoning about programs that TAOCP assumes or teaches fast. They start at proofs by induction and end at singularity analysis, finite fields, Boolean functions and program logic.
- **The companion volumes, C1 to C9.** One volume per chapter group of TAOCP. Each goes through the sections of the book in order, explains the ideas, gives the proofs in full, describes each algorithm and its analysis, and guides the reader through the exercises.
- **The Solutions volumes, X1 to X5.** One per volume of TAOCP (1, 2, 3, 4A, 4B). Each gives a full human solution of every exercise that has an answer, with hints first, a check and the Lean link.

Who it is for and how it is written:
- **Voice.** An expert writes it for a student, as a good teacher writes a course text. Each chapter says what it will do, does it, and says what it did. A proof is complete. A computation shows every step that a student could get wrong.
- **Readers.** There are four kinds:
  - a strong undergraduate in computer science or mathematics who wants to read TAOCP and needs the mathematics first; the reader starts at P0;
  - a reader who knows *Concrete Mathematics* and wants a guide through one volume; the reader starts at the companion volume;
  - a reader who works the exercises alone and wants hints and a way to check an answer; the reader uses the Solutions volumes;
  - a teacher who builds a course on one chapter.
- **Formats.** PDF and EPUB volumes. The site has the same text in HTML at `/learn/` (12).
- **The book is required.** The handbook is a companion. The first page of every volume says that the reader needs the volume of TAOCP that it follows, and gives the edition and printing (07.3). The handbook never prints the text of the book (11.3, 14.6).

The handbook differs from the sibling handbooks (singularity, langlands, mmp) in four ways.
1. **It follows one book.** The sibling handbooks build their subject from a literature of papers. This handbook follows the order of TAOCP section by section, so that a reader can keep both open on the desk.
2. **Its main product is the solutions.** TAOCP has about 5,360 exercises (07.2), and Knuth's answers are short by design. A student needs the steps between. The Solutions volumes are the largest part of the handbook.
3. **It teaches the machine.** Algorithms in TAOCP are proved and timed on MIX and MMIX. P7 and the companion volumes teach the reader to read and reason about these programs, and the Lean code gives a second view of the same proof.
4. **It reports errors.** When the Lean work finds an error in an answer (04.11), the Solutions volume gives the correct answer and says that Knuth has been told, after the disclosure rule of 14.4.

## 11.1 The prerequisite volumes P0 to P8

The page counts are estimates [U]. The spine texts are the books that the volume follows most closely; the `reads_with` key of each section names the chapter.

| | Volume | Level | Pages (estimate) | Spine texts | Chapters |
|---|---|---|---|---|---|
| P0 | Guide: how to read TAOCP, the handbook and Lean | first year | 200 | Knuth's prefaces and "Notes on the exercises"; *Theorem Proving in Lean 4*; *Mathematics in Lean* | 6 |
| P1 | Proof, induction and invariants | first year | 300 | Velleman, *How to Prove It*; Lehman, Leighton and Meyer, *Mathematics for Computer Science* | 9 |
| P2 | Concrete mathematics: sums, integer functions, binomials, special numbers | second year | 550 | Graham, Knuth and Patashnik, *Concrete Mathematics*, Ch. 1 to 6 | 12 |
| P3 | Generating functions and enumeration | second and third year | 450 | *Concrete Mathematics* Ch. 7; Wilf, *generatingfunctionology*; Stanley, *Enumerative Combinatorics* 1; Flajolet and Sedgewick, *Analytic Combinatorics*, Part A | 11 |
| P4 | Discrete probability and average-case analysis | third year | 350 | *Concrete Mathematics* Ch. 8; Mitzenmacher and Upfal, *Probability and Computing*; Sedgewick and Flajolet, *An Introduction to the Analysis of Algorithms* | 9 |
| P5 | Asymptotics and complex analysis for algorithms | third year and first graduate year | 500 | *Concrete Mathematics* Ch. 9; de Bruijn, *Asymptotic Methods in Analysis*; Flajolet and Sedgewick, Part B; Greene and Knuth, *Mathematics for the Analysis of Algorithms* | 12 |
| P6 | Algebra and number theory for algorithms | third year | 400 | Shoup, *A Computational Introduction to Number Theory and Algebra*; Lidl and Niederreiter, *Finite Fields*; von zur Gathen and Gerhard, *Modern Computer Algebra* | 11 |
| P7 | Machines, programs and their correctness | second and third year | 450 | Knuth, *MMIXware*; Apt, de Boer and Olderog, *Verification of Sequential and Concurrent Programs*; Gries, *The Science of Programming*; *Functional Programming in Lean* | 12 |
| P8 | Graphs, Boolean functions and satisfiability | third year | 400 | Bondy and Murty, *Graph Theory*; Crama and Hammer, *Boolean Functions*; Biere, Heule, van Maaren and Walsh, *Handbook of Satisfiability* | 10 |
| | Total | | about 3,600 | | 92 |

The chapters of each volume:

- **P0. Guide.**
  1. What TAOCP is, how its volumes and fascicles fit, which printing to use (07.3).
  2. How to read an exercise: the ratings, the markers M, HM and the triangle (3.6), and how much time to give each band.
  3. How to use the handbook: the paths of 11.5, the hints before the solutions, the status lines.
  4. Lean for readers: how to read a statement of 06.8, what `answer`, `statement` and `solved` mean, how to read `#print axioms`, what `proved-native` means.
  5. The map and the site: nodes, statuses, the fidelity battery in plain words.
  6. The table of black boxes (11.3) and the table of errata found by the project.
- **P1. Proof, induction and invariants.** Sets, functions and relations; quantifiers; direct and indirect proof; induction, strong induction and well-ordering; structural induction on lists and trees; recursion and its proofs; invariants and variants; counting arguments and the pigeonhole principle; how to write a proof that a reader can check.
- **P2. Concrete mathematics.** Sums and their manipulation; the perturbation method; finite calculus; floors, ceilings and $\bmod$; divisibility, primes, gcd and congruences; binomial coefficients with real and integer arguments and their identities; Stirling numbers of both kinds; Eulerian numbers; harmonic numbers; Fibonacci numbers; Bernoulli numbers; continuants. Each chapter ends with a table that maps its results to the numbered equations of TAOCP 1.2 that use them (by number, not by text).
- **P3. Generating functions and enumeration.** Ordinary and exponential generating functions; the operations and their meaning; solving recurrences; the symbolic method; permutations, cycles and inversions; set partitions and integer partitions; trees and the Catalan family; Lagrange inversion; the exponential formula; Pólya counting; $q$-analogues.
- **P4. Discrete probability.** Probability spaces of finite structures; random variables, mean and variance; probability generating functions; the uniform permutation and its statistics; the uniform tree; occupancy and the balls-in-bins model of hashing; tail bounds; Markov chains for algorithms; how TAOCP states an average and a variance, and how the Lean code states them (06.4).
- **P5. Asymptotics.** $O$, $\Omega$, $\Theta$ and $\sim$; $O$ with explicit constants (`BigOWith`, 06.1); asymptotic series; Euler-Maclaurin summation with the remainder; Stirling's approximation; the Laplace method; complex analysis for the reader who has not seen it (analytic functions, Cauchy's formula, residues); singularity analysis and transfer theorems; the saddle point method; Mellin transforms and harmonic sums; the asymptotics of the digital trees and of the partition numbers as worked cases.
- **P6. Algebra and number theory.** Groups and permutation groups; rings, polynomial rings and the division algorithm; the Euclidean algorithm and continued fractions; modular arithmetic and the Chinese remainder theorem; primality and factoring; finite fields and their construction; linear recurrences over finite fields and the period of a generator; linear algebra over $\mathbb{F}_2$; lattices and the spectral test as a lattice problem; polynomial factoring; fast multiplication and the FFT.
- **P7. Machines and programs.** A machine model in general; MIX: words, bytes, registers, instructions, timing; MIXAL; MMIX: registers, the instruction set, $\mu$ and $\upsilon$; MMIXAL; subroutines, coroutines and interpreters; linked memory; how to prove a program: assertions, Floyd's method, Hoare triples, loop invariants and variants; how to count its time: Kirchhoff's law and the frequency of each step; refinement from an algorithm to a program; the same proof in Lean (06.2, 06.5).
- **P8. Graphs, Boolean functions and satisfiability.** Graphs, digraphs, trees and their counts; connectivity, matchings and colouring; Boolean functions, normal forms and their sizes; binary decision diagrams; Boolean chains and circuits; satisfiability, resolution and its proofs of unsatisfiability; the DPLL and CDCL methods in outline; proof certificates (DRAT, LRAT) and why a checker can trust them (13.5).

## 11.2 The companion volumes C1 to C9

Each companion volume follows one chapter group of TAOCP. Its chapters have the numbers of the sections of TAOCP, so that "C1, Section 1.2.6" is the guide to Section 1.2.6.

| | Volume | Follows | Needs | Pages (estimate) |
|---|---|---|---|---|
| C1 | Basic concepts | Vol 1 Ch. 1, with the MMIX fascicle 1.3´ | P1, P2, P7; P3 and P5 for 1.2.9 to 1.2.11 | 600 |
| C2 | Information structures | Vol 1 Ch. 2 | C1; P3 Ch. on trees; P7 Ch. on linked memory | 500 |
| C3 | Random numbers | Vol 2 Ch. 3 | P4, P6 | 400 |
| C4 | Arithmetic | Vol 2 Ch. 4 | P6; P5 for 4.5.3 and 4.6.3 | 550 |
| C5 | Sorting | Vol 3 Ch. 5 | P3, P4, P5 | 600 |
| C6 | Searching | Vol 3 Ch. 6 | P4, P5; C5 | 450 |
| C7 | Zeros and ones; generating all possibilities | Vol 4A Ch. 7 to 7.2.1 | P6 Ch. on $\mathbb{F}_2$, P8; C1 | 650 |
| C8 | Backtracking, dancing links and satisfiability | Vol 4B 7.2.2 to 7.2.2.2 | P8; C7 | 550 |
| C9 | The living book: Volume 4C and the open problems | the pre-fascicles of 4C (07.4) and the problems of 07.6 | as each section needs | 200, rewritten at each milestone |
| | Total | | | about 4,500 |

C9 is a dated report, like the frontier volumes of the sibling handbooks. Its chapters on pre-fascicles are written only from the released fascicles, and they change when Knuth changes the fascicle.

## 11.3 A section of a companion volume

The folder layout, the numbering, the `Node:` lines and the status rules are those of the sibling handbooks. So `thb` starts as a copy of `mhb` (11.9).

**Folders.**
- A volume is a folder `content/<id>-<slug>/`, with id `p0` to `p8`, `c1` to `c9` or `x1` to `x5`. Examples: `content/p5-asymptotics/`, `content/c1-basic-concepts/`, `content/x1-solutions-vol1/`.
- The folder has a `volume.yaml` with `number`, `title`, `subtitle`, `level`, `requires`, `spine` (P volumes) or `follows` (C and X volumes, with the edition and printing of 07.3).
- In a C or X volume, a chapter is a TAOCP section, with folder name `s1_2_6-binomial-coefficients/`. In a P volume, chapters are numbered `NN-slug`.

**Front matter.**

```yaml
---
title: Binomial coefficients
follows: "1.2.6"
nodes: [TA4N7Y1KTE, TA8XQ2V0CD]            # the theorem and equation nodes of the section
sources: [taocp1, gkp94, stanley-ec1]
reads_with: [gkp94:5.1, gkp94:5.2]        # parallel reading
requires: [P2.6, P2.7, C1.1.2.3]
level: core              # guide | prereq | core | advanced | research
kind: companion          # prereq | companion | solutions | survey
status: drafted          # drafted | checked | reviewed
drafted_by: writer@claude-opus-5-5
reviewed_by: []
---
```

**The seven parts of a companion section.** A section with `kind: companion` starts with one `##` heading, the title of the section. The seven parts follow as `###` headings, in this order, as in the sibling handbooks. `thb check` faults a missing heading or a wrong order.

1. **Overview.** What the section of TAOCP does, in one paragraph, and why it matters for the rest of the book. Which earlier sections it uses.
2. **The ideas.** The key ideas in the handbook's own words, with small examples that a reader can do by hand. The handbook may take a different order or a different proof from Knuth's, and then it says so.
3. **Definitions, results and proofs.** Every definition, theorem, lemma, corollary and numbered equation of the section that the map has as a node, in the order of the section. Each item is a block with these parts:
   - the statement in the handbook's own words and notation, with a number of the handbook and the reference to the book;
   - the explanation: what the item says, why it is true or why the definition is made this way, and where the book uses it later;
   - at least one worked example with numbers, done in full;
   - for a theorem, lemma, corollary or equation, a full proof with each step of the calculation. The proof may differ from Knuth's proof, and then the text says so;
   - the `Node:` line, directly after the statement.

   ```markdown
   **Theorem C1.1.2.6.3** (the addition formula, TAOCP eq. 1.2.6(9)). For every real $r$ and integer $k$, ...

   Node: TA8XQ2V0CD · Lean: `TAOCP.S1_2_6.eq9` · status: proved
   ```

   The builder fills in the status from `records/status.json` at build time. The writer never types it. When the Lean code has no declaration for the item yet, the line says `Lean: not yet stated`, and the builder replaces it when the map gets a declaration.
4. **Algorithms and programs.** Every algorithm, MIX or MMIX program and cost analysis of the section that the map has as a node. Each item is a block with these parts:
   - what the algorithm computes, its input and its output;
   - the idea, in a few sentences;
   - the steps in the handbook's own pseudocode, never the step text of the book;
   - a worked run on a small input, as a table of the state after each step;
   - the proof of correctness, with the invariant named and checked at each step, and the proof that the algorithm stops;
   - the cost analysis, with the frequency of each step and each step of the calculation;
   - for a program: the use of each register, the invariant at each label and the derivation of the running time;
   - the `Node:` line, with the Lean definition of the algorithm and the Lean statements of its correctness and its cost.

   An algorithm in the Lean code is a definition that runs. The block shows its Lean definition next to the pseudocode, so that a reader can compare the two step by step, and it shows the result of `#eval` on the input of the worked run.
5. **The exercises.** A table of the section's exercises with number, rating, markers, kind (06.3), Lean status and a link to the Solutions volume, and a short guide: which exercises to do first, which ones teach a technique that later sections use, which ones are research problems. The table has no text of the exercises. It has the one-line `summary` of the map node at most.
6. **Lean.** The Lean statements of the main results and algorithms, copied by the builder from `tamnd/taocp-lean` at the commit of `EDITION`, each with its status and the fidelity choices that a reader must know, for example "the byte size is any $b$ with $64 \le b \le 100$ (06.5)" or "the average is over the uniform distribution on permutations of $\{1, \dots, n\}$ (06.4)".
7. **Notes and history.** Where the results come from, other proofs, later work, open questions, and the errata of the section that the project found or that Knuth lists (07.3, 14.4).

A section with `kind: prereq` (P volumes) has the five parts of the sibling handbooks' background sections: Statement, Proof, Examples, Exercises, Notes; and a Lean part where Mathlib or `TAOCP/Library` has the result.

**The rule of own words.** This rule makes the handbook a companion and not a copy (14.6).
- The handbook refers to the book's items by number: "Theorem 1.2.4A", "eq. 1.2.6(21)", "Algorithm 5.2.2Q", "exercise 1.2.6-42".
- It never copies a sentence of the book. It does not paraphrase sentence by sentence either: it explains the content in its own order and its own words.
- Short quotations, under fair use, are allowed only in Notes and history, at most one sentence, with the page, and with the label `quote` in the Markdown, so the leak guard can skip it and a person can count them. The total per volume is capped at 20.
- Algorithms are given in the handbook's own pseudocode and in Lean, not in Knuth's step format with his step texts.
- Figures are drawn new from the data.
- The leak guard of 08.6 runs on every file of the repository.

**Coverage.** The handbook explains every item of the book, not only the exercises. `thb check` reads the nodes of the section from the map of `tamnd/taocp` at the commit of `EDITION`. Each node of kind `definition`, `theorem`, `algorithm`, `program` or `analysis` must have exactly one `Node:` line in the section. A missing node is a fault in a section with status `checked` or `reviewed`, and a warning in a section with status `drafted`. The report of `thb coverage` lists, for each volume, the number of nodes that the text explains and the number of nodes that it does not explain yet. A section that leaves a node out for a reason, for example because a later section treats it in full, says so in a line `Node: <id> · see <section>`.

**Rules.**
- The text never claims more than the status. If a node is `open`, `refuted` or `proved-mod`, the section says so in words. `thb check` searches for the word.
- A result that the handbook uses without proof is a **black box**, with one row in the table of P0 Ch. 6 and a named hypothesis in Lean (09.2). The first expected ones are analytic results of P5 that Mathlib lacks.
- A companion volume never proves again a result of a P volume. It cites it by number.

## 11.4 The Solutions volumes X1 to X5

| | Volume | Exercises (07.2) | Pages (estimate) |
|---|---|---|---|
| X1 | Solutions to Volume 1 | 874 | 900 |
| X2 | Solutions to Volume 2 | 890 | 1,000 |
| X3 | Solutions to Volume 3 | 942 | 1,000 |
| X4 | Solutions to Volume 4A | 1,464 | 1,300 |
| X5 | Solutions to Volume 4B | 1,202 | 1,100 |
| | Total | 5,372 | about 5,300 |

The counts are those of the extracted files, with the front matter exercises in X5 and the duplicate of 7.2.2.2 removed (07.2). A volume may be split into books of about 500 pages for print.

**The format of one exercise.** Each exercise is one file, `x1-solutions-vol1/s1_2_6/42.md`, with front matter `ref`, `node`, `rating`, `markers`, `exkind`, `status` (drafted, checked, reviewed) and `hints`. The file has these parts, in this order:

1. **The task.** One or two sentences in the handbook's own words that say what is to be shown or found, from the map `summary`, with the exercise number and the rating. The reader reads the exact wording in the book.
2. **Hints.** One to three graded hints. The first says where to look. The second gives the method. The third gives the key step. On the site the hints are folded, one at a time.
3. **Solution.** A full solution in words, with every step that a student at the level of the rating needs. For a rating of 30 or more, a plan of the proof comes first. When the solution differs from Knuth's answer, the text says how and why. When Knuth's answer is a reference to a paper, the solution gives the argument of the paper at the level of the handbook, or says that it does not and why.
4. **Check.** How a reader can test the answer: the small cases and their values (from the F2 run, 06.6), a lab run (13), or a sanity check such as a limit or a special value.
5. **Lean.** The statement and the status, copied by the builder, with a link to the solution file in `tamnd/taocp-lean`. For a `proved-native` solution, the computation and its time. For a K9 problem, the open statement and its state.
6. **Remarks.** Generalizations, links to other exercises, the OEIS entry (F7), and the errata note if the node is `refuted` or `erratum-confirmed` (14.4).

An exercise of kind `informal` has the task, a discussion in place of the solution, and the reason it is informal. An exercise of kind K9 has the task, the state of the problem with its date and references, what is known, and the Lean statement of the open problem.

**Hints before answers.** TAOCP prints its answers in the back of the book. The Solutions volumes do not hide anything that the book does not hide. They help a student not to look too early: the hints come first, and the site shows the solution only after a click.

## 11.5 Reading paths

| Path | For | Chapters | Time |
|---|---|---|---|
| **Full** | a strong undergraduate | P0, P1, P2, P7; then C1 and C2 with X1; then P3, P4, P5 and C3 to C6 with X2, X3; then P6, P8 and C7, C8 with X4, X5 | four years at the pace of a course a semester |
| **Volume 1 course** | a one-semester course | P0 Ch. 1 to 3; P2 Ch. 1 to 8; P7 Ch. 1 to 7; C1 Ch. 1.1 to 1.3; C2 Ch. 2.1 to 2.3 | one semester |
| **Concrete Mathematics reader** | a reader who knows GKP | P0; P7; C1 to C6 | two years |
| **Sorting and searching** | a reader who wants Volume 3 | P0; P2 Ch. 1 to 8; P3 Ch. 1 to 5; P4; P5 Ch. 1 to 5; C5; C6 | two semesters |
| **Combinatorial algorithms** | a reader who wants Volume 4 | P0; P2; P3; P6 Ch. 8; P8; C7; C8 | two semesters |
| **Seminumerical** | a reader who wants Volume 2 | P0; P2; P4; P6; C3; C4 | two semesters |
| **Analysis of algorithms** | a graduate student | P3, P4, P5 in full; C1 Ch. 1.2.9 to 1.2.11; C5 Ch. 5.1, 5.2.2; C6 Ch. 6.3, 6.4 | one semester |
| **Lean contributor** | a person who wants to write Lean for the project | P0 Ch. 4 and 5; P7 Ch. 9 to 12; C1 Ch. 1.2 with its Lean parts; 06 of this spec | four weeks |

The site shows each path at `/learn/paths/` with a checkbox per chapter.

## 11.6 The learner kit

Each release of the handbook has these parts, also on the site at `/learn/`:

1. **The status table.** Rows: the chapters of TAOCP. Columns: theorems, algorithms, programs, exercises by kind, and the levels G1 to G4. Each cell has counts from the records, written by the builder.
2. **The black box table** of P0 Ch. 6.
3. **The glossary.** Every term with its first definition in the handbook and its node.
4. **The notation table.** The notation of TAOCP with its meaning and its name in `TAOCP.Notation` (06.1), for example $[P]$ (Iverson's bracket), $\left[ {n \atop k} \right]$ and $\left\{ {n \atop k} \right\}$, $H_n^{(r)}$, $x^{\underline{k}}$ and $x^{\overline{k}}$, $x \bmod y$ for real $y$.
5. **The simulators.** A MIX simulator and the MMIXware simulator, packaged with the programs of the companion volumes, so that a reader runs each program and sees its time (13.1).
6. **The notebooks.** For each exercise with a lab check, a notebook that runs it (13).
7. **The errata list** found by the project, with the state of each item (14.4).

## 11.7 Style by band

| Band | Volumes | Style |
|---|---|---|
| Guide | P0 | short chapters, no proofs, many examples, the status table |
| Prerequisite | P1 to P8 | complete proofs; each definition followed by two examples; follows the spine text and says so in `reads_with`; Lean names where Mathlib has them; 20 to 40 exercises per chapter, with full solutions at the end of the volume |
| Companion, Chapters 1 and 2 | C1, C2 | slow; every computation shown; every algorithm run by hand on an input |
| Companion, analysis | C3 to C6 | a proof plan before each long analysis; the generating function and the asymptotic step separated; tables of exact values next to each asymptotic formula |
| Companion, combinatorial | C7, C8 | pictures of the data structures and of the search trees; bit diagrams for the bit tricks; the SAT encodings as small tables |
| Solutions | X1 to X5 | as long as the student needs and no longer; the level of detail follows the rating |
| Research | C9 | full statements, proof sketches, a dated status |

The text uses ASD-STE100: short sentences, no "we", no em dash and no en dash, math in `$...$`. The banned word list of `mhb` is copied into `thb`. Knuth's own notation is used in the companion and Solutions volumes, so that the reader can move between the two books with no translation.

## 11.8 Who writes and who checks

The `writer` role (10.3) drafts from the private book text, the map, the Lean code and the lab runs. The book text is in its context as a marked data block, and its output passes the leak guard before it is saved.
- **`checked`.** A draft becomes `checked` when a second model pass and the script checks find no problem:
  - every number in a worked example or a Check part agrees with the lab run or the F2 run;
  - every cited item of TAOCP exists at the given number;
  - every `Node:` line and every `requires` and `reads_with` key resolves;
  - the parts are present and in order;
  - the solution agrees with the Lean `answer` of the node when there is one;
  - the leak guard passes and the quote count is within the cap;
  - the style rules hold.
- **`reviewed`.** A section becomes `reviewed` when a person with the right background has read it and signed it in `reviewed_by`. For the Solutions volumes, a reviewer signs a batch of one TAOCP section, after reading all exercises rated 30 and above and a sample of 20% of the rest, as for F6 (06.6).

Only `reviewed` chapters go into a numbered release. Drafts are in the `-dev` builds and on the site with a banner.

Reviewers (Q-19):
- **P volumes.** Graduate students who have taught from the spine text. One faculty member signs each volume.
- **C1, C2 and X1.** These come first and set the standard. The project looks for teachers of courses on Volume 1 and for readers of the TAOCP errata lists.
- **C5, C6, X3 and the HM exercises.** People from the analysis of algorithms community (the AofA conference).
- **C7, C8, X4, X5.** People from combinatorial algorithms and SAT.

## 11.9 The builder `thb`

`thb` is written in Python, like `shb`, `lhb` and `mhb`. It starts as a copy of `mhb`, with the MMP parts removed and these additions:
- the `follows` key and the TAOCP section numbering of C and X volumes;
- the seven-part check of companion sections and the six-part check of solution files;
- the exercise table of part 5, built from the map;
- the `quote` label, the per-volume quote count and the leak guard call;
- the folded hints in HTML;
- the status table and the errata list built from `records/`;
- the notation table built from `TAOCP/Notation` and the front matter.

Commands:

```
thb new volume c1 "Basic concepts"
thb new section c1 1.2.6 binomial-coefficients
thb new solutions x1 1.2.6               # one stub per exercise of the section, from the map
thb check [-volume c1]                   # front matter, parts, Node lines, requires, style, leak guard, quotes
thb paths                                # 11.5 → build/paths.json for /learn/paths/
thb build -volume c1 -format pdf,epub,html
thb release -volume c1                   # only if every section is reviewed
```

The steps of a build are those of `mhb`: read, number, check, fill in Lean and status from `tamnd/taocp-lean` and `tamnd/taocp` at the commits of `EDITION`, write LaTeX and run LuaLaTeX, write the EPUB and the HTML.

## 11.10 The order of writing

The handbook follows the milestones (15). The Lean work needs its reference text early, and a student needs the low volumes first.

| Milestone | Drafted | Released |
|---|---|---|
| S1 | P0; P2 Ch. 1 to 8; C1 Section 1.2 | none |
| S2 | P1; P7 Ch. 1 to 8; X1 Section 1.2 (387 exercises) | none |
| S3 | C1 Sections 1.1, 1.3, 1.4; C7 Section 7.1.3 with X4 for 7.1.3 | P0; the pilot: C1 Section 1.2 with X1 Section 1.2 |
| S4 | C2; X1 complete; P3; P4 | P1, P2 |
| S5 | P5; C3; C4 | P7; C1; X1 |
| S6 | C5; C6; X2; X3; P6 | C2; P3; P4 |
| S7 | C7; X4; P8 | C3 to C6; X2; X3; P5; P6 |
| S8 | C8; X5 | C7; X4; P8 |
| S9 | C9 | C8; X5; the first full edition |

C9 is rewritten at each milestone from S3 on.
