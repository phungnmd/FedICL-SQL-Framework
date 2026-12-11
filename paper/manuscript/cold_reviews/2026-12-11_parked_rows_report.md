# Report: three rows of the paper will not be run

Edited `sections/04_experiments.tex` only. No commit.

## Changes, paragraph by paragraph

- 4.4.1 (`%% P 4.4.1`): "FedProx SFT uses the main non-IID partitions" (plural, read as both benchmarks) now reads "uses the main non-IID partition of BIRD train". The Local SFT sentence names no benchmark ("on each client's data"), so it is unchanged.
- 4.4.3 (`%% P 4.4.2 4.4.3`): the sentence describing the "\method{} at one site" baseline (pooled data, `\setting{onesite.epochs}` epochs of centralized SFT, then $T-T_w$ preference rounds) is cut. The FedDPO description stays as it was.
- 4.6.1.2 (`%% P 4.6.1.2`): cut the Spider test score of FedProx SFT (`\ex{spider}{fedprox}{4}`), the Local SFT mean on Spider test (`\fact{local.spider.mean}`) and the sentence on the gaps to the method at one site (`\gap{...}{centralk2}{4}`). The first sentence is unchanged. The Centralized SFT and FedProx SFT sentences are joined into one, which keeps the pointer to Table~\ref{tab:main}: "Centralized SFT is less than one EX point above FedAvg SFT on either benchmark, and FedProx SFT is close to FedAvg SFT on BIRD dev (Table~\ref{tab:main})."
- 4.6.2 (`%% P 4.6.2.1 4.6.2.2 4.6.2.3`): cut the sentence giving the Local SFT range on Spider test. The table pointer it carried, (Table~\ref{tab:main}), moves to the preceding sentence, "The shared FedAvg SFT model exceeds every Local SFT model on BIRD dev", which takes its numbers from that table.
- 4.8.2 (`%% P 4.8.2`): "the proximity to preference training at one site on Spider test" now reads "on both benchmarks". It adds no number.

Nothing else changed. Two notes for the main session, left untouched as instructed:

- The caption of Table~\ref{tab:ablation} still uses `\setting{onesite.epochs}` for clients training alone. It still resolves (`generated/settings.tex`, line 30, value 2), so it builds.
- 4.7.3 (`%% P 4.7.3`) still gives the one-site gap only for Spider test and the BIRD dev cell as a level (`\ex{bird}{pooled}{4}`). It is true as written, and the prompt did not ask for a change.

## Build

`make 2>&1 | tail -3` after the edit:

```
Extended results: 10 pages, build/extended.pdf
draft: 16 numbers wait for a committed result and print as ??
20 pages (no limit; the fee covers 15, 5 above)
```

Before the edit the same command reported 22 waiting numbers. The six that went are the macros cut above, and no new undefined macro appears. `python3 tools/lint.py sections/04_experiments.tex`: 0 STOP, 79 notes (uncited bib entries and similar). The diff contains no em dashes.
