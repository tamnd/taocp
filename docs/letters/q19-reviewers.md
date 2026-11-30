# Letter to reviewers (Q-19, Q-21)

Subject: a request to read the Lean statements of The Art of Computer Programming

Dear colleague,

I am the maintainer of taocp, a public project that states the theorems and the exercises of *The Art of Computer Programming* in Lean 4 on Mathlib. The project also writes study handbooks for students. The project is at https://github.com/tamnd/taocp and the site is at https://taocp.tamnd.com.

Models write much of the code and the text of the project. Lean checks the proofs, and people check the statements and the text. A statement is useful only if a person who knows the subject agrees that it says what the exercise says. So I ask for your help with the statements of your area. Each statement has a page on the site with the Lean text, a summary in the project's own words and the reference to the book.

I send this letter to three groups: the Lean users who work on algorithms (CSLib), the teachers of courses from TAOCP or *Concrete Mathematics*, and the analysis of algorithms community. I ask each reader for one hour or more, at the time that suits you.

My questions are these:

1. Are the statements of the first 50 exercises of Section 1.2 the ones that you would accept? In particular:
   1. the binomial coefficients with real arguments;
   2. the operation $\bmod$ with real arguments;
   3. the exercises that ask the reader to find a value, where the Lean statement must contain the value.
2. Is the algorithm model right for Knuth's step format? Does the step count of the model agree with Knuth's frequency counts in the cases that you know?
3. Is the MIX model faithful? In particular: the byte size as a parameter, the sign of zero, overflow, and the time of each instruction.
4. Which exercises would you mark as informal, that is, not possible to state in Lean in a useful form? Which reasons for this mark would you not accept?
5. For the exercises rated HM: which tools of analytic combinatorics does the project need first? Is a named hypothesis acceptable for a transfer theorem in its general form?
6. Which research problems of TAOCP (rated 46 to 50) were solved after the printing, and where?
7. For the handbook: which order would you use to teach Volume 1 in one semester? What must a student know before the first chapter?

I also look for readers of the handbook. A graduate student can review a chapter, and a teacher of a course on Volume 1 can review a volume of solutions. For the open problems, the project plans to send its Lean statements to Sequencelib and to the formal-conjectures project when a person has signed them. If you work on one of these projects, I would like to know your conditions.

You can answer by email, or in an issue of the repository. I will name you as a reviewer only if you agree.

With best regards,

The maintainer of taocp
