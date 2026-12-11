# Report: ablation paragraphs on both benchmarks

Edited `sections/04_experiments.tex`, paragraphs `%% P 4.7.2` and `%% P 4.7.3` only. Not committed.

## Macros

All 14 `\gap` macros named in the prompt resolve in `generated/numbers.tex` (values at 4 rounds: BIRD 2.61, 2.61, 0.65, 0.65, 3.26; Spider 4.89, 4.71, 3.54, 1.35, 0.18; warm-up 3.06 / 0.18; pooled 0.75 Spider, 0.65 BIRD). They match Table 7 (`tab_ablation`), and the BIRD sum 2.61 + 0.65 = 3.26 holds. No number is left out.

## P 4.7.2, new text

```
Renewing the pairs and the reference model in each preference round and
adding the NLL term together account for the gap from FedDPO to \method{},
\gap{spider}{k2}{4}{feddpo}{4} EX points on Spider test and
\gap{bird}{k2}{4}{feddpo}{4} on BIRD dev, and each raises EX on both
benchmarks. On BIRD dev their gains add up: renewal adds
\gap{bird}{k2}{4}{fixed}{4} points and the NLL term
\gap{bird}{k2}{4}{nonll}{4}, with or without the other. On Spider test
either one alone closes most of the gap: the NLL term alone adds
\gap{spider}{feddpo}{4}{fixed}{4} points and renewal alone
\gap{spider}{feddpo}{4}{nonll}{4}. On top of the other, the NLL term adds
\gap{spider}{k2}{4}{nonll}{4} points and renewal
\gap{spider}{k2}{4}{fixed}{4}. At equal rounds, warm-up raises EX by
\gap{bird}{k2}{4}{k0}{4} points on BIRD dev and \gap{spider}{k2}{4}{k0}{4}
on Spider test, and on the Spider sets evaluated with the official suite
its gain shows in TS (Tables~\ref{tab:ablation} and~\ref{tab:models}).
```

What it says now: renewal and the NLL term together make up the gap from FedDPO to the method on both benchmarks (Spider 4.89, BIRD 3.26), and each one raises EX on both. On BIRD their gains add up (renewal 2.61, NLL 0.65, the same with or without the other). On Spider either one alone closes most of the gap (NLL 4.71, renewal 3.54), and on top of the other they add 1.35 and 0.18. Warm-up at equal rounds now has its EX gain on both benchmarks (3.06 BIRD, 0.18 Spider), plus the TS sentence it had before. In every pair the larger number comes first. The paragraph has no p-value and no hedge. "Renewal" is the short name, defined in the first clause and matching the table row "Fixed pairs and reference".

## P 4.7.3, new text

```
From the same federated warm-up, the federated preference rounds and the
same rounds at one site on pooled data come within
\gap{spider}{k2}{4}{pooled}{4} EX points of each other on Spider test, where
one site is higher, and \gap{bird}{k2}{4}{pooled}{4} on BIRD dev, where the
federated rounds are higher.
Starting from their own Local SFT models, BIRD clients running $T-T_w$
preference rounds alone average \fact{localk2.bird.mean}\% EX, with a range of
\fact{localk2.bird.min}\% to \fact{localk2.bird.max}\%. Re-averaging the
first preference-round adapters with question counts or equal weights changes
EX by less than one point on either benchmark (Table~\ref{tab:ablation}).
```

What changed: one sentence now covers both benchmarks and replaces the two old sentences (the Spider gap, then the one-site BIRD level `\ex{bird}{pooled}{4}`). It gives the gap on each benchmark and which side is higher. The sentences on clients training alone and on aggregation weights are unchanged.

## Build and lint

```
Extended results: 10 pages, build/extended.pdf
draft: 16 numbers wait for a committed result and print as ??
20 pages (no limit; the fee covers 15, 5 above)
references.bib:0: note reference: 'luo2026fedrepair' is not cited
0 STOP, 79 notes
```

The new text adds no undefined macro. In `build/main.log`, the 16 pending numbers are table cells, the `a05k10part5`/`a05k20` rows, and the three `fact/localk2.bird.*` macros. Those three come from the unchanged sentence of 4.7.3 and were pending before this edit.
