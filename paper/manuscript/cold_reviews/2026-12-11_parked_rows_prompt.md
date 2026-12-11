# Fix: three rows of the paper will not be run

You are the writer of the paper in `paper/manuscript/` (sections under
`sections/`). Read `AGENTS.md` (section Writing) and
`paper/notes/WRITING_PLAN.md` before editing. Edit
`sections/04_experiments.tex` only. Do not commit. Write no number by hand:
numbers are macros of `generated/numbers.tex`.

## What changed

The owner decided on 2026-12-11 that three rows of Table 2 will not be run:

1. The method trained at one site from the start (centralized SFT, then the
   preference rounds on pooled data), on both benchmarks. Its macros
   (`\gap{...}{centralk2}...`, `\setting{onesite.epochs}`) no longer resolve.
2. FedProx SFT on Spider test. FedProx SFT stays on BIRD dev, where it is
   close to FedAvg SFT, and in the table of tests on BIRD dev.
3. Local SFT on Spider test. Local SFT stays on BIRD dev, where FedAvg SFT
   exceeds every Local SFT model.

`generated/tab_main.tex` already prints Table 2 without these rows: the
BIRD block has No training, Local SFT, Centralized SFT, FedAvg SFT, FedProx
SFT, FedDPO and the method; the Spider block has the same rows without
Local SFT and FedProx SFT.

## What the text must stop saying

- 4.4.3 (the paragraph after `%% P 4.4.2 4.4.3`): the description of the
  baseline "\method{} at one site" goes; the FedDPO description stays.
- 4.4.1: check that it does not say Local SFT or FedProx SFT run on both
  benchmarks; if it does, it says BIRD dev for them.
- 4.6.1.2 (`%% P 4.6.1.2`): no sentence on FedProx SFT or Local SFT on
  Spider test, and no sentence on the gaps to the method at one site. What
  stays true: the method exceeds FedDPO and Centralized SFT on both
  benchmarks and FedProx SFT on BIRD dev; Centralized SFT is less than one
  EX point above FedAvg SFT on either benchmark; FedProx SFT is close to
  FedAvg SFT on BIRD dev.
- 4.6.2 (the paragraph that ends with the Local SFT range on Spider test):
  the sentence on the Local SFT range on Spider test goes.

## One fact that is now complete

- 4.8.2 (`%% P 4.8.2`) cites the proximity to preference training at one
  site "on Spider test". The BIRD dev cell of that row is now in Table 7
  (`\ex{bird}{pooled}{4}`, below the method by `\gap{bird}{k2}{4}{pooled}{4}`
  points), so the proximity holds on both benchmarks (Spider test: the
  one-site row is `\gap{spider}{k2}{4}{pooled}{4}` points above the method).
  The clause may name both benchmarks; it states no new number.

Change nothing else. Cut only what the list above names, and rewrite a
sentence only where a cut leaves it broken. Report in a few lines what you
changed, paragraph by paragraph.
