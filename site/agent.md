---
title: The toolchain
description: The taocp command, which indexes the book and the Lean build, computes the status, runs the leak guard and builds this site.
lead: The toolchain is in tamnd/taocp-agent. It is one Go binary, taocp.
---
## Commands

| Command | What it does |
|---|---|
| `taocp check` | checks the map, the routes and the milestones |
| `taocp status` | counts the nodes by status, kind, volume and rating band |
| `taocp index` | reads the record of the Lean build and computes the status of each node |
| `taocp book index` | writes the nodes of the exercises from the private book files, with no text |
| `taocp guard` | checks that a change has no text of the book |
| `taocp site build` | builds this site |

The model roles of spec 10 come later. Each role has a budget, and each model call is in a ledger with its cost.
