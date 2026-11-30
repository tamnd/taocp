---
title: The Art of Computer Programming in Lean
description: A public Lean project that states every definition, theorem, algorithm, program and exercise of The Art of Computer Programming, proves the ones with known answers, and explains them to students.
eyebrow: Open project
lead: The Art of Computer Programming has five volumes in print and about 5,360 exercises, from warm-ups rated 00 to research problems rated 50. This project states each item in Lean 4, proves the items that have a known answer, and says honestly which problems are still open.
doors:
  - title: I study TAOCP
    path: learn/
    text: Reading paths through the handbook, from the prerequisites to the solutions, section by section.
  - title: I look for an exercise
    path: book/
    text: Every volume, section and exercise, with its rating and the status of its Lean statement.
  - title: I know Lean
    path: code/
    text: The package TAOCP, the algorithm model, the MIX and MMIX machines, and how to contribute.
  - title: I referee
    path: trust/
    text: The checks that a result must pass, and the state of each check.
  - title: I want the plan
    path: map/
    text: The map of nodes, the routes and the milestones.
  - title: I am a program
    path: llms.txt
    text: A text map of the site, and the data in JSON at /api/.
---
This project states *The Art of Computer Programming* by Donald E. Knuth in Lean 4 with Mathlib. Each definition, theorem, algorithm, program and exercise of Volumes 1 to 4B is a node of a map. A tool computes the status of each node from the Lean build. A person does not set the status by hand.

The site has no text of the book. It cites each item by volume, section and number, and it explains the mathematics in its own words. Keep your own copy of TAOCP next to it.

The project is at milestone S0. The [book page](/book/) lists the volumes and the counts of the exercises by rating, and the [map](/map/) shows the status of each node.

The project has four public repositories. [tamnd/taocp](https://github.com/tamnd/taocp) has the map, the records and this site. [tamnd/taocp-lean](https://github.com/tamnd/taocp-lean) has the Lean code. [tamnd/taocp-agent](https://github.com/tamnd/taocp-agent) has the `taocp` command, which indexes the book, checks the map and builds the site. [tamnd/taocp-handbook](https://github.com/tamnd/taocp-handbook) has the handbook, a set of volumes in HTML, PDF and EPUB.
