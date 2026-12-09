# FedExec-SQL: what the paper claims

Each claim, the evidence behind it and how far it goes (Limit: the sets,
rounds and readings the evidence covers). This file is the instrument of
the claim audit: a draft is written first, from the method and the
tables, and its claims are then read against these rows. The rows are
lab shorthand and supply no wording for the paper. Values are those of
`generated/numbers.md` (one training seed) and print through their
macros; the facts behind a claim are in `checks/NN_checks.md`. This file
is corrected when a value changes or a row is wrong. Since 2026-12-09 the
paper has no Supplementary Materials and states a number only when one
of its tables or figures carries it: where a row below places a claim
in "Section S..." or "Table S...", it is now in the extended results of
the code repository (`extended.tex`), and the main text no longer states
C2 (incorrect results), C7 (pairs and databases of a client), C8
(causes of the execution errors), D5 (agreement between client
updates), B6 (aggregation weights) or the error counts of B10; of C6
it keeps one sentence (every client draws more correct samples in the
second preference round). Section and float numbers
are those of `OUTLINE.md` (version 2). Rebuilt on 2026-12-03 from the
earlier version (commit `a314656`), which also holds the history of each
row.

Shared rules: the paper states differences in points and prints no p
in a result table or in the text; the exact McNemar tests of the
headline comparisons (the method after 4 rounds against FedAvg SFT,
FedDPO, centralized SFT and FedProx SFT, and the two other models
against FedAvg SFT), Holm-corrected over their one table, are Table S9
(all nine adjusted p at or below 0.0056). Section 5.4 names the test;
Sections 6.1.1, 6.1.2 and 6.2.3 say in words that these differences are
significant at the 0.05 level (owner, 2026-12-08). No other difference
is called significant: the ablation rows carry no test. "Notes only"
marks a value that bounds a claim but is not printed.

Lines: `fedavg` FedAvg SFT; `k2` the method; `feddpo` FedDPO (no NLL
term, the pairs and reference of the method's first preference round
fixed); `fixed` the method with the pairs and reference of the first
preference round; `rft` the method without the preference term; `k0`,
`k3` no and three warm-up rounds; `fedavgp` FedAvg SFT rounds 3 and 4 at
the training settings of the preference rounds; `pooled` the preference
rounds at one site; `central` SFT on the union of the clients' data;
`local1` to `local5` SFT at each client alone; `fedprox` FedProx SFT.

## 1. Thesis

In federated Text-to-SQL a client holds questions with gold SQL and the
databases to run SQL on. FedAvg SFT learns from the first alone;
FedExec-SQL also learns from the second, by executing the model's own
queries at the client and training on which of them return the gold
result.

## 2. Contributions

1. A source of supervision: a client's databases turn the one gold SQL
   of a question into many correct and incorrect queries of the model's
   own, and only the client can compute these labels. To our knowledge,
   the first federated training method for Text-to-SQL that uses them
   (Sections 1, 2.5).
2. The framework FedExec-SQL: warm-up rounds of FedAvg SFT, then
   preference rounds in which every client samples from the round's
   global model, labels by execution, pairs correct with incorrect
   samples and trains with a DPO term and an NLL term, with the round's
   global model as common reference; a client uploads only its LoRA
   adapter and its pair count (Section 4). What is claimed as the
   paper's design is the federated schedule: the communication round is
   the unit of renewal, and the global model the server broadcasts is
   the source of every client's samples and the common reference of
   every client's loss. Renewing pairs from the current model and
   taking the previous model as reference at one site is earlier work,
   credited in Section 2.4.1; the paper does not present renewal as
   such as new (corrected 2026-12-09: the earlier sentence here denied
   the paper any claim on the renewal, against the Introduction and
   contribution 2 of the text). Evidence: B1 and B10.
3. The evidence: above FedAvg SFT and FedDPO after four rounds on BIRD
   dev and Spider test, and above centralized SFT on the same data.
   The DPO term reduces execution errors compared with learning from
   correct samples alone. Warm-up improves EX on BIRD dev and TS on
   the three Spider sets with an official suite. The method adds
   computation and preserves communication volume (Section 6).
   The code, the client splits and the predictions of every row are
   released (said in the availability statement, not in the list of
   contributions).

## 3. Claims

### A. Effectiveness (RQ1; Section 6.1, Table 2, Fig. 3)

| # | Claim | Evidence | Limit |
|---|---|---|---|
| A1 | Above FedAvg SFT at 4 rounds | BIRD dev 48.76 against 42.57, `\gap{bird}{fedavg}{4}{k2}{4}` 6.19 (seed 0); Spider test 78.20 against 74.71, 3.49. Three training seeds on BIRD dev (`\fact{seeds.*}`, Table S of seeds): gains 6.19, 4.18, 4.69, mean 5.02 (sd 1.04), each significant in Table S5 (Holm p 4.3e-5 or lower); the method 48.65 ± 0.25 against 43.63 ± 1.04 | Both benchmarks, after 4 rounds each. Since 2026-12-09 (owner) the abstract, contribution 3 and the Conclusion give the BIRD gain as the mean over three seeds (`\fact{seeds.gap.mean}`); tables and every other comparison stay on seed 0. The smaller spread of the method across seeds is stated as the observed values, with no causal reading; Spider has one seed |
| A2 | More FedAvg SFT rounds do not reach it | FedAvg SFT by round: BIRD 38.85, 42.70, 43.68, 42.57; Spider 72.43, 74.10, 74.71, 74.71, 73.92 (round 5). The method is 5.08 above the best BIRD round and 4.28 above Spider round 5 (Table S6) | Holds for the rounds run (4 on BIRD, 5 on Spider): FedAvg SFT gains nothing after its third round. Not a claim of convergence or of a decline |
| A3 | The gain is on every difficulty level | BIRD simple, moderate, challenging 56.00, 39.66, 31.72 against 51.35, 29.96, 26.90; Spider easy to extra 91.91, 81.91, 71.06, 60.50 against 90.64, 78.18, 66.74, 55.74 | Every level on both benchmarks; largest on BIRD moderate and Spider extra-hard. No test per level |
| A4 | One preference round adds more than a further SFT round | From FedAvg SFT round 2: BIRD +3.52 against +0.98; Spider +3.36 against +0.61 | In points, from FedAvg SFT round 2 (Fig. 3) |
| A5 | Above centralized SFT on the pooled data of the clients | BIRD 48.76 against 43.29 (3 epochs), 5.47; Spider 78.20 against 75.03, 3.17. Centralized SFT is 0.72 (BIRD) and 0.32 (Spider) above FedAvg SFT | Both benchmarks, against SFT on the pooled data of the clients. The reading: execution labels at the clients add more than pooling the gold SQL. Not a claim that federated training beats centralized training (B7 is the method at one site). The 0.72 and 0.32 of centralized SFT over FedAvg SFT may also stand in the motivation of Section 1.2, beside the execution errors of FedAvg SFT: in these setups pooling the gold SQL adds less than one point (since 2026-12-09). Scoped to the partitions of this paper; Zhang et al. report FedAvg far below centralized training in theirs |
| A6 | Above FedDPO and FedProx SFT | FedDPO at 4 rounds: BIRD 45.50, 3.26 below the method; Spider 73.31, 4.89 below. FedDPO against FedAvg SFT: BIRD +2.93 EX (TS +0.91, notes only), Spider -1.40. FedProx SFT (mu 0.01) on BIRD: 42.76, 6.00 below the method, level with FedAvg SFT | Both benchmarks for FedDPO; BIRD for FedProx SFT. FedDPO here trains on the first execution-labeled pairs of the method, which is said in the abstract, in contribution 3 and where FedDPO is defined (Section 5.3); Section 6.1 points to 5.3. FedDPO is below FedAvg SFT on Spider, so there is no general claim of FedDPO against FedAvg SFT |
| A7 | No client reaches FedAvg SFT alone | Local SFT on BIRD dev, 3 epochs at each client: 34.81, 37.68, 38.98, 34.16, 39.50, against FedAvg SFT 42.57 | BIRD only (Table 2) |
| C1 | Execution errors fall by about half | At 4 rounds, FedAvg SFT against the method: BIRD 268 against 128; Spider 173 against 84 | About half, in counts, on both benchmarks. Notes only (execution filter at inference, four rows read 2026-12-09, `REBUTTAL_NOTES.md` C28): a greedy prediction that fails to run is replaced by the first of 10 samples that runs, no gold in the choice. FedAvg SFT: 46.74 on BIRD dev (+4.17) and 78.25 on Spider test (+3.54, the level of the method without the filter, 78.20). The method: 50.59 (+1.83) and 79.69 (+1.49). With the filter on both rows the method is 3.85 above FedAvg SFT on BIRD dev and 1.44 on Spider test, against 6.19 and 3.49 without it. The paper compares single greedy outputs and prints no filter row (the Spider comparison does not serve it); no sentence says that these errors can only be removed by training, that the model needs no execution at inference where others do, or that the EX gain is what remains after such a filter |
| C2 | Incorrect results do not fall | BIRD 613 against 658; Spider 370 against 384. Of the execution errors of FedAvg SFT, 107 of 268 (BIRD) and 51 of 173 (Spider) return an incorrect result under the method: an inflow larger than the rise (45 and 14); notes only since 2026-12-08 | Section 6.1.4 only, with its reason and the counts of Section S5 (since 2026-12-09: an independent reader took the bare clause "does not decrease" for more wrong answers; the paragraph opens and lands on the halving of execution errors). Before: one clause pointing to Fig. S2 (owner, 2026-12-08: the paper does not dwell on what did not improve). The execution errors of every main row are the last column of Table 2 since 2026-12-09 (Fig. 4 removed). There is no claim of fewer incorrect results |
| C5 | Where the removed errors go | Of the execution errors of FedAvg SFT: BIRD 75 correct, 107 incorrect result, 86 stay; Spider 67, 51, 55 | Counts; no causal claim. Printed in Section S5 of the Supplementary Materials, beside Fig. S2 |
| C8 | Most execution errors of FedAvg SFT are one kind and the preference term removes most of it; FedDPO's outputs become malformed, which either the NLL term or the renewal prevents | Execution errors after 4 rounds by the database's error message (Table S, causes, six rows; `\fact{causes.*}`). A column of the schema on the wrong table or alias: FedAvg SFT 220 of 268 (BIRD dev) and 153 of 173 (Spider test); without the preference term 181 and 108; the method 91 and 46; FedDPO 56 and 52; fixed pairs and reference 56 and 45; without the NLL term 112 and 82. Syntax errors: FedDPO 23 and 50; fixed pairs and reference (NLL term kept) 7 and 9; without the NLL term (renewed) 5 and 6; the method 4 and 2. FedDPO also has 30 outputs cut at the token limit on BIRD dev (the method 12, fixed 12, without the NLL term 4) and 14 and 20 ambiguous columns (the method 2 and 8) | Seed 0, the main setups, evaluation predictions. "In the schema" is read from the CREATE TABLE text of the prompt. "Most of it": without the preference term this kind still falls (220 to 181, 153 to 108), so the term accounts for 90 of the 129 removed on BIRD dev and 62 of 107 on Spider test; never "the preference term is what removes them". Malformed outputs (syntax errors) are a property of FedDPO, which has neither the NLL term nor the renewal; the row without the NLL term alone (Table 5, pairs renewed) has none, so never "without the NLL term malformed outputs appear" (corrected 2026-12-09; the earlier row read it from FedDPO alone). Notes only: after the first preference round the NLL term alone separates them (round 3, same pairs and reference: syntax errors 21 against 4 on BIRD dev, 30 against 6 on Spider test); fixed pairs and reference have fewer execution errors than the method on BIRD dev (91 against 128) with EX 2.61 lower, so fewer execution errors is never the reason a variant is called better. The method has more cut outputs on BIRD dev than FedAvg SFT (12 against 1) and more "table not in the schema" on Spider test (16 against 3): in the table, not in the text. No count per client (the training samples are not committed): the kind of error is known on the evaluation sets only |

### B. Components (RQ3; Section 6.3, Tables 5 and 4)

| # | Claim | Evidence | Limit |
|---|---|---|---|
| B1 | Pairs and reference renewed each round beat those of the first preference round | BIRD at 4 rounds 46.15, 2.61 below the method. Spider 78.02 against 78.20 | BIRD only; on Spider the two are level. Not shown to be essential |
| B2 | The second preference round adds | BIRD +2.54; Spider +0.74 (Table S6) | BIRD only |
| B3 | Without the NLL term EX is lower on both benchmarks; on Spider the first preference round without it falls below its start | Spider at 3 rounds 73.59, 3.87 below the method and below its start (74.10); with the pairs and reference of the first round at 4 rounds the term adds 4.71 on Spider and 0.65 on BIRD. BIRD at 3 rounds 1.24 below, and above its start by 2.28. At 4 rounds with renewed pairs and reference, without the term: Spider 76.85, 1.35 below (51/80, p 0.014); BIRD 48.11, 0.65 below (55/65, p 0.41) | Stated as the observed differences, as an ablation table reads (owner, 2026-12-07); no test is printed for ablation rows. The fall below the start holds on Spider only. The Discussion does not compare the size of this effect with other papers |
| B4 | The preference term removes execution errors that training on the correct samples alone leaves | BIRD at 4 rounds without it 45.24, 3.52 below; that row is itself 2.67 above FedAvg SFT; execution errors 228 against 128; incorrect results 612 against 658, more with the method. At 3 rounds: BIRD 248 against 102 errors, Spider 153 against 99. Spider at 4 rounds without it 76.94, 1.26 below (67/94, p 0.04); execution errors 126 against 84, incorrect results 369 against 384 | The error counts carry the claim, on both benchmarks; the text gives those after 4 rounds (the 3-round counts are notes only since 2026-12-08); after 4 rounds EX is 3.52 (BIRD) and 1.26 (Spider) lower without the term. Section 6.3.3 says nothing on incorrect results (they are one clause of 6.1.4) and makes no claim that they fall |
| B5 | Warm-up increases BIRD dev EX and Spider TS at 4 rounds | Without warm-up, BIRD dev EX falls by 3.06 and TS falls by 3.20, 4.16 and 5.11 on Spider dev, Syn and Realistic. EX is higher without warm-up on Realistic (71.26 against 70.47) and DK (67.10 against 63.55). Spider test EX is 78.02, 78.20 and 77.97 with 0, 2 and 3 warm-up rounds (Table S8). Notes only: BIRD at 3 rounds is 0.91 below | Equal total rounds. Realistic shows the largest TS difference alongside higher EX without warm-up. DK has EX only. The text states the BIRD EX and Spider TS effects and that Spider test EX is level; Table 4 prints the cells where EX is higher without warm-up, and no sentence claims a gain in EX on Spider |
| B8 | Gold SQL as the correct side for questions without a correct sample lowers EX | BIRD, no warm-up, one preference round on the same samples and labels, 2 pairs of the gold SQL with an incorrect sample for each of the 4,035 questions without a correct sample: 39.24 against 41.85 (Table S8), `\gap{bird}{k0}{1}{k0gold}{1}` 2.61 lower; execution errors 219 to 105, incorrect results 673 to 827 | BIRD, one round from the pretrained model. Stated in Section S5 of the Supplementary Materials, not in the main text (since 2026-12-09). Read with B5: warm-up rounds are how the method gives these questions a correct sample. No claim on gold pairs after warm-up |
| B10 | The gap to FedDPO is the NLL term and the renewal: on BIRD dev the two add up, on Spider test either one closes most of it | EX after 4 rounds, the four combinations (Table 5 and Table 2). BIRD dev: FedDPO 45.50, NLL term alone (fixed pairs and reference) 46.15, renewal alone (no NLL term) 48.11, the method 48.76; the renewal adds 2.61 with and without the NLL term (`\gap{bird}{k2}{4}{fixed}{4}`, `\gap{bird}{feddpo}{4}{nonll}{4}`), the NLL term 0.65 with and without the renewal, and 2.61 + 0.65 is the 3.26 to FedDPO. Spider test: FedDPO 73.31, NLL term alone 78.02, renewal alone 76.85, the method 78.20; of the 4.89 to FedDPO the NLL term alone closes 4.71 (`\gap{spider}{feddpo}{4}{fixed}{4}`) and the renewal alone 3.54 (`\gap{spider}{feddpo}{4}{nonll}{4}`). Syntax errors follow the same pattern (C8) | Seed 0, the main setups; ablation rows carry no test in the paper (notes only: the renewal without the NLL term 109/69, p 0.0033 on BIRD dev and 162/86, p 1.6e-6 on Spider test; the NLL term at fixed pairs 83/73, p 0.47 and 154/53, p 1.3e-12). This is how the Spider rows are read: with the NLL term the renewal makes no EX difference there (B1), without it the renewal adds 3.54. No claim that the two interact in general, and none that either alone is enough on BIRD dev |
| B9 | The training settings of the preference rounds do not account for the gain | FedAvg SFT at those settings: BIRD 43.16 and 43.09 at 3 and 4 rounds, the method 3.06 and 5.67 above; Spider 75.45 and 75.08, the method 2.01 and 3.12 above | With Table 5 |

Notes only: the generated suite of BIRD dev:
the method 41.59 TS against FedAvg SFT 36.70 (4.89), and without warm-up
rounds 37.87 (3.72 below the method). Correct predictions on other
tables or columns than the gold SQL: BIRD 191 against 136 under EX.

### D. Partitions, client supervision, models and evaluation sets (RQ2, Section 6.2, Tables 3–4 and S6)

| # | Claim | Evidence | Limit |
|---|---|---|---|
| D1 | A smaller model | Qwen2.5-Coder-0.5B on Spider test: 66.19 against 64.09, +2.10 | No claim on how the gain scales with model size |
| D2 | A model of another family | DeepSeek-Coder-1.3B on Spider test: 76.20 against 70.80, +5.40 | One model of another family |
| D3 | Other partitions of BIRD train | IID over databases: 48.37 against 42.50, +5.87 on BIRD dev. Alpha 0.5 with 5 clients: 49.22 against 44.65, +4.57. Alpha 0.5 with 10 clients: 46.74 against 41.46, +5.28 (159/78, p 1.6e-7) | Each partition with a committed row |
| D4 | The gain holds on Spider dev and its variants under EX, and under TS where available | EX gain at 4 rounds: dev +2.51, Syn +3.87, Realistic +2.75, DK +3.92. TS gain: dev +2.42, Syn +3.67, Realistic +3.34 (Table 4) | EX on all four sets and TS on the three with an official suite. Both models lose about 15 EX points from Spider dev to Spider-Syn |
| C7 | The supply of execution-labeled pairs varies by client | Spider train client 4: 1,648 of 3,479 training questions on databases without rows, and 1,178 questions yield pairs. Client 3 has 111 questions on databases without rows. The other Spider clients and the BIRD clients have none | Counts from training data and the labeling step |
| C6 | The share of correct samples rises at every client | From the samples of the first to those of the second preference round, the share of correct samples rises at each client by 18.0 to 22.9 points on BIRD and 10.5 to 13.8 on Spider. Execution errors fall by 23.5 to 29.4 and 7.5 to 12.3 points (Table S10). Without the preference term on BIRD, correct samples increase by 8.8 to 9.9 points | Samples on each client's training questions |
| D5 | The preference term gives the clients' updates a common direction in the first preference round | Mean pairwise cosine between client updates (`delta_stats` of the round records; Table S, agreement; `\fact{agree.*}`). From FedAvg SFT round 2 at the preference-round settings, one round, BIRD / Spider: FedAvg SFT 0.09 / 0.07, the NLL term alone 0.08 / 0.04, FedDPO 0.34 / 0.34, the method 0.31 / 0.27. First preference round of nine setups (four BIRD partitions, three seeds, three models): 0.27 to 0.35. FedAvg SFT at its own settings: 0.22, 0.04 / 0.03, 0.01 / 0.00, 0.00 | The controlled comparison of one round only. Agreement is not accuracy and does not explain the EX gain (gold SQL as the chosen side has 0.43 with lower EX; fixed pairs and reference have 0.08 in the second round against 0.05 renewed). It falls to 0.05 / 0.04 in the second preference round (printed in the table). Not an effect of non-IID data (the IID line falls the same way) and not a reason for the value of T_w. The Discussion may join it to C8 in one sentence marked as an interpretation; what is measured is that execution errors fall at every client (C6) and that on the evaluation sets most of them are of one kind (C8), not the kind of error at each client |
| B6 | EX changes little under alternative aggregation weights after one preference round | Using weights by question count or equal weights instead of pair counts changes EX by at most 0.20 points on BIRD dev and 0.52 on Spider test (Table S11) | The same client adapters are averaged again after the first preference round |

### E. Cost (RQ4; Section 6.4, Table 6)

| # | Claim | Evidence | Limit |
|---|---|---|---|
| E1 | No added communication | the same adapter in both kinds of round, 73.9 MB per client per round; samples, labels and pairs stay at the client. The full model has 1.54 billion parameters, 3,087.4 MB in bfloat16; the adapter is 2.4% of it (`\fact{cost.model_mb}`, `\fact{cost.adapter_pct}`) | Per client and per round, the same as FedAvg SFT |
| E2 | The cost is client computation | Five clients of a round on one RTX A5000. GPU time (sampling and training): an SFT round 173 min on BIRD, 124 on Spider; preference rounds 310 and 223 on BIRD (1.8 and 1.3 times), 201 and 106 on Spider (1.6 and 0.9). Over 4 rounds 879 against 692 GPU minutes on BIRD (+27%), 555 against 496 on Spider (+12%). Labeling on 16 CPU threads: 159 and 168 min on BIRD, 3 and 3 on Spider. Pairs: BIRD 11,754 then 7,066; Spider 8,026 then 3,354 | GPU time and label time are reported apart, never added and never called client time. The times are five clients one after another on one card, not the wall-clock time of a federation. Table 6 prints the totals over 4 rounds and Table S5 the rows by round, both in mean minutes of one client since 2026-12-08 (the sums of this row divided by the five clients: 138.4 against 175.8 GPU minutes and 65.6 labeling minutes on BIRD; 98.8 against 110.8 and 1.1 on Spider); the percentages are unchanged. Where the BIRD labeling time sits (label budget probe, 2026-12-08: the label step run again on the stored samples of preference round 1, 16 workers, the load of the server not recorded): 32.7 minutes per client at 30 s (the round itself: 31.9), two of the five clients 70% of it; at 5 s, 9.5 minutes per client (29%) and 5,550 of 5,879 questions with a pair (94%). The paper prints only the 70% (6.4.2; the round itself gives the same share, clients 2 and 5 about 56 of 159 minutes each); the 5 s numbers stay in the notes (owner, 2026-12-08; R21), and no model was trained on 5 s labels |

### One-site comparison (reported in Section 6.3.5, read in Section 7.3)

| # | Claim | Evidence | Limit |
|---|---|---|---|
| B7 | Running the preference rounds at one site gives higher EX on Spider test | 78.95 at one site against 78.20 federated (97 questions against 81) | One comparison on Spider test, a difference of 0.75 EX points |

## 4. Limits that hold everywhere

1. The label needs the gold SQL. The method is not unlabeled or
   self-supervised training, and execution alone does not show that a
   query is right.
2. The two main BIRD rows (FedAvg SFT, the method) have three training
   seeds (0, 1, 2); every other row one (seed 0). Differences in points;
   the tests in Table S9.
3. BIRD numbers are on BIRD dev; no number is held-out.
4. No EX gain is claimed for the warm-up rounds on Spider, and none for
   the weights of the average.
5. The first contribution is "to our knowledge" and scoped to federated
   training for Text-to-SQL. Zhang et al. (federated semantic parsing)
   train with SFT; federated DPO (OpenFedLLM) uses fixed preference
   datasets; PubSwap and Fed-GRPO use verifiable rewards for math,
   medical and code tasks; FedAgent (rollouts of the current policy in
   each client's environment, GRPO or PPO) and Fed-SE (likelihood on the
   client's own successful trajectories) are federated work on agent
   tasks, neither on Text-to-SQL nor on preference pairs (fact rows AH,
   AI; cited since 2026-12-09); CodeLutra runs the sample, label and DPO
   plus likelihood loop at one site, and PLUM builds execution-labeled
   pairs for code from the policy's own samples (fact row AJ). CodeLutra's places are in `AGENTS.md`,
   Writing.
6. Privacy is that data stay at the client. No claim about differential
   privacy or about what an adapter reveals.
7. No state-of-the-art claim. Every comparison is inside one setup: the
   same model, prompt, decoding and rounds.
8. "Federated Text-to-SQL" means federated training of the model, said
   once in the introduction.
9. The method builds two pairs per question; Section 5.5 gives the
   value beside the settings that follow CodeLutra (N, temperature,
   beta, learning rate, pairs per update, epochs, weight decay; checked
   against its Table 4 on 2026-12-09), with no reason stated. LoRA rank
   (16 against its 8) and the length normalization of the NLL term
   (from IRPO) also differ; the paper states them as our values, not as
   following it. No claim on other numbers of pairs. Section 4.5 gives the share of BIRD questions that
   yield pairs in the first preference round (62.3%).

## 5. Scope and future work (Discussion, one paragraph)

1. The method needs a gold SQL query for each training question and
   databases on which the client can execute queries.
2. The benchmarks are SQLite databases with English questions; a label,
   like EX, compares results on one database.
3. The federations studied have at most ten clients, all of which take
   part in every round; partial participation is future work.
4. Privacy is data isolation; differential privacy for the uploaded
   adapters is future work.
5. Two further next steps are named in 7.4 (since 2026-12-08):
   aggregation that accounts for differences among the clients' pairs,
   and a comparison of preference pairs with an execution reward under
   federated GRPO. Neither is run.

Notes only, ready for a reviewer: one training run per model and one
draw of each partition; McNemar covers the evaluation questions, not
training runs; what an adapter or a pair count reveals; model sizes of
0.5B to 1.5B.
