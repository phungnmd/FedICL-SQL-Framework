# FedExec-SQL: what the paper claims

Each claim, the evidence behind it and how far it goes (Limit: the sets,
rounds and readings the evidence covers). The rows are lab shorthand and
supply no wording for the paper; a draft is read against them. The
column "In the paper" says where the present text states the claim
(section x.y, with the paragraph id `%% P` where useful) and which table
or figure carries it, or that the paper does not state it and where its
data are: the extended results (`extended.tex`, by section name; not part
of the submission, its PDF is in the code repository) or
`generated/results.md`. The paper has no Supplementary Materials, and a
number it states is in one of its tables or figures, with two accepted
exceptions (the per-client sentence of 6.2 and the execution-error counts
of the row "No preference term" in 6.3). Values are those of
`generated/numbers.md` and print through their macros; the facts behind a
claim are in `checks/NN_checks.md`. History: `paper/notes/LAB_LOG.md` and
Git (the rows before the rewrite of 2026-12-03 are in commit `a314656`).

Shared rules: the paper states differences in points and prints no p, in
a table or in the text. The exact McNemar tests of the headline
comparisons (the method after 4 rounds against FedAvg SFT at each of the
three BIRD training seeds, FedProx SFT, FedDPO and centralized SFT on
BIRD dev; against FedAvg SFT, FedDPO and centralized SFT on Spider test;
the two other models against FedAvg SFT), Holm-corrected over the eleven
rows of their one table, are in the extended results, section
"Statistical tests and the gain by database" (all adjusted p at or below
0.0056). Section 5.4 (P 5.4.2) defines the test; 6.1 (P 6.1.1, 6.1.2) and
6.2 (P 6.2.3) say in words that these differences are significant at the
0.05 level. No other difference is called significant: the ablation rows
carry no test. "Notes only" marks a value that bounds a claim but is not
printed.

Research questions: the section headings below carry the RQ numbers of
the present text (RQ3 components, RQ4 cost). The revision of 2026-12-10
(`OUTLINE.md`, section 6) moves to the advisor's four RQs: his RQ1 takes
section A and D1, D2, D4; his RQ2 takes D3, C6 and A7; his RQ3 is
section E (cost); his RQ4 is section B, with B6 and B7 as its
federated-aggregation part. The headings and the "In the paper" column
change when the text does. Two limits the new frame adds: RQ2 is
answered as a stable gain and an effect of the number of clients, not
as a method that overcomes non-IID data (FedAvg SFT is 42.50 under IID
and 42.57 under alpha 0.1); RQ3 states the saving of LoRA against the
full model and the added computation of the method against FedAvg SFT,
never a saving of the method against FedAvg SFT.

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

## 2. Contributions (the list of Section 1)

1. Client-side execution supervision: a client's databases label the
   shared model's queries, and only the client can compute these labels.
   "To our knowledge, the first federated Text-to-SQL method to use this
   source of supervision" (contribution 1); 2.5 (P 2.5.1) says that among
   the federated methods of Table 1 only the method trains on execution
   labels computed at the clients.
2. Federated preference rounds: FedAvg SFT warm-up, then preference
   rounds in which the pairs and the reference are renewed at each
   communication round, with the broadcast global model as the source of
   every client's samples and their common reference; a client uploads
   only its LoRA adapter and its count (Section 4). What is claimed as
   the paper's design is this federated schedule. Renewing pairs from the
   current model and taking the previous model as reference at one site
   is earlier work, described in 2.4.1 (Lanchantin et al., IRPO); the
   paper does not present renewal as such as new. The contribution also
   says that warm-up and round-wise renewal each improve EX in the BIRD
   dev ablation. Evidence: B1, B5 and B10.
3. Empirical evaluation: the gain over FedAvg SFT (5.02 on BIRD dev, mean
   of 3 training seeds; 3.49 on Spider test), about half the execution
   errors, above centralized SFT and FedDPO, gains across partitions, base
   models and Spider evaluation sets, the same upload per round (A1, C1,
   A5, A6, D1 to D4, E1). The release of code, prompts with the chat
   template, client partitions and settings is one sentence of 5.5
   (P 5.5.3) pointing to the repository of the Availability statement,
   which is still "To be completed."; it is not a contribution.

## 3. Claims

### A. Effectiveness (RQ1; Section 6.1, Table 2, Fig. 3)

| # | Claim | Evidence | Limit | In the paper |
|---|---|---|---|---|
| A1 | Above FedAvg SFT at 4 rounds | BIRD dev 48.76 against 42.57, `\gap{bird}{fedavg}{4}{k2}{4}` 6.19 (seed 0); Spider test 78.20 against 74.71, 3.49. Three training seeds on BIRD dev (`\fact{seeds.*}`): gains 6.19, 4.18, 4.69, mean 5.02 (sd 1.04), each significant (Holm p 4.3e-5 or lower); the method 48.65 ± 0.25 against 43.63 ± 1.04 | Both benchmarks, after 4 rounds each. The abstract, contribution 3 and Section 8 give the BIRD gain as the mean over three seeds (`\fact{seeds.gap.mean}`); every other comparison is on seed 0. The smaller spread of the method across seeds is stated as the observed values, with no causal reading; Spider has one seed | Abstract; 1 (contribution 3); 6.1 (P 6.1.1: seed-0 gains, mean, range and sd of the seeds, significance); 8. Table 2 (seed-0 rows and the two rows "mean of 3 seeds"). Table by seed and the tests: extended results, "Statistical tests and the gain by database" |
| A2 | More FedAvg SFT rounds do not reach it | FedAvg SFT by round: BIRD 38.85, 42.70, 43.68, 42.57, 42.96 (round 5); Spider 72.43, 74.10, 74.71, 74.71, 73.92 (round 5). The method after 4 rounds is 5.80 above BIRD round 5 (150 against 61) and 4.28 above Spider round 5; 5.08 above the best BIRD round (notes only). A third preference round of the method on BIRD is 48.44 (-0.33 against 4 rounds; notes only) | Holds for the rounds run (5 on both): FedAvg SFT gains nothing after its third round. Not a claim of convergence or of a decline | 6.1 (P 6.1.3), Fig. 3; the 5.80 and 4.28 of round 5 in 6.4 (P 6.4.2). Values by round: extended results, "Results by round, ablations, and test-suite analysis" |
| A3 | The gain is on every difficulty level | BIRD simple, moderate, challenging 56.00, 39.66, 31.72 against 51.35, 29.96, 26.90; Spider easy to extra 91.91, 81.91, 71.06, 60.50 against 90.64, 78.18, 66.74, 55.74 | Every level on both benchmarks; largest on BIRD moderate and Spider extra-hard (Table 2 only; the text does not name the largest). No test per level | 6.1 (P 6.1.1, one clause), Table 2 |
| A4 | One preference round adds more than a further SFT round | From FedAvg SFT round 2: BIRD +3.52 against +0.98; Spider +3.36 against +0.61 | In points, from FedAvg SFT round 2 | 6.1 (P 6.1.3: the BIRD values; Spider in words), Fig. 3 |
| A5 | Above centralized SFT on the pooled data of the clients | BIRD 48.76 against 43.29 (3 epochs), 5.47; Spider 78.20 against 75.03, 3.17, both significant. Centralized SFT is 0.72 (BIRD) and 0.32 (Spider) above FedAvg SFT | Both benchmarks, against SFT on the pooled data of the clients. Stated as a comparison of the two models' EX, not of sources of supervision: the execution labels come from the same gold SQL and the training objectives differ, so never "execution labels add more than pooling the gold SQL" (two cold reads, 2026-12-10). Not a claim that federated training beats centralized training (B7 is the method at one site). Scoped to the partitions of this paper; Zhang et al. report FedAvg far below centralized training in theirs | Abstract; 1.2 (pooling gold SQL adds less than one point); 1 (contribution 3); 6.1 (P 6.1.2, gaps and significance). Table 2 |
| A6 | Above FedDPO and FedProx SFT | FedDPO at 4 rounds: BIRD 45.50, 3.26 below the method; Spider 73.31, 4.89 below; both significant. FedDPO against FedAvg SFT: BIRD +2.93 EX (TS on the generated suite +0.91, notes only), Spider -1.40. FedProx SFT (mu 0.01) on BIRD: 42.76, 6.00 below the method, level with FedAvg SFT | Both benchmarks for FedDPO; BIRD for FedProx SFT. FedDPO here trains on the first execution-labeled pairs of the method, which the abstract, contribution 3, 5.3 (where FedDPO is defined) and 6.1 (P 6.1.1) say. FedDPO is below FedAvg SFT on Spider, so there is no general claim of FedDPO against FedAvg SFT; its +2.93 on BIRD is the Δ of Table 2 and no sentence | Abstract; 1 (contribution 3); 6.1 (P 6.1.1, with the opposite moves of the method and FedDPO on Spider in the first preference round, Fig. 3). Table 2 |
| A7 | No client reaches FedAvg SFT alone | Local SFT on BIRD dev, 3 epochs at each client: 34.81, 37.68, 38.98, 34.16, 39.50, against FedAvg SFT 42.57 | BIRD only | 6.1 (P 6.1.2), Table 2 (mean 37.03 with the lowest and highest client) |
| C1 | Execution errors fall by about half | At 4 rounds, FedAvg SFT against the method: BIRD 268 against 128; Spider 173 against 84 | About half, in counts, on both benchmarks. Notes only (execution filter at inference, `REBUTTAL_NOTES.md` C28): a greedy prediction that fails to run is replaced by the first of 10 samples that runs, no gold in the choice. FedAvg SFT: 46.74 on BIRD dev (+4.17) and 78.25 on Spider test (+3.54, the level of the method without the filter, 78.20). The method: 50.59 (+1.83) and 79.69 (+1.49). With the filter on both rows the method is 3.85 above FedAvg SFT on BIRD dev and 1.44 on Spider test, against 6.19 and 3.49 without it. The paper compares single greedy outputs and prints no filter row; no sentence says that these errors can only be removed by training, that the model needs no execution at inference where others do, or that the EX gain is what remains after such a filter | Abstract; 1.2 (268 of 1,534 after FedAvg SFT); 1 (contribution 3); 6.1 (P 6.1.4); 8. Table 2, column "Exec. errors" |
| C2 | Incorrect results do not fall | BIRD 613 against 658; Spider 370 against 384. Of the execution errors of FedAvg SFT, 107 of 268 (BIRD) and 51 of 173 (Spider) return an incorrect result under the method: an inflow larger than the rise (45 and 14) | There is no claim of fewer incorrect results | Not stated in the paper; kept for a reviewer. Data: extended results, "Results by round, ablations, and test-suite analysis" (figure of incorrect predictions by round, question-by-question counts); `generated/results.md`, section 3 and `moved` |
| C5 | Where the removed errors go | Of the execution errors of FedAvg SFT: BIRD 75 correct, 107 incorrect result, 86 stay; Spider 67, 51, 55 | Counts; no causal claim | Not stated in the paper. Extended results, "Results by round, ablations, and test-suite analysis"; `generated/results.md`, `moved` |
| C8 | Most execution errors of FedAvg SFT are one kind and the preference term removes most of it; FedDPO's outputs become malformed, which either the NLL term or the renewal prevents | Execution errors after 4 rounds by the database's error message (`\fact{causes.*}`). A column of the schema on the wrong table or alias: FedAvg SFT 220 of 268 (BIRD dev) and 153 of 173 (Spider test); without the preference term 181 and 108; the method 91 and 46; FedDPO 56 and 52; fixed pairs and reference 56 and 45; without the NLL term 112 and 82. Syntax errors: FedDPO 23 and 50; fixed pairs and reference (NLL term kept) 7 and 9; without the NLL term (renewed) 5 and 6; the method 4 and 2. FedDPO also has 30 outputs cut at the token limit on BIRD dev (the method 12, fixed 12, without the NLL term 4) and 14 and 20 ambiguous columns (the method 2 and 8) | Seed 0, the main setups, evaluation predictions. "In the schema" is read from the CREATE TABLE text of the prompt. "Most of it": without the preference term this kind still falls (220 to 181, 153 to 108), so the term accounts for 90 of the 129 removed on BIRD dev and 62 of 107 on Spider test; never "the preference term is what removes them". Malformed outputs (syntax errors) are a property of FedDPO, which has neither the NLL term nor the renewal; the row without the NLL term alone (pairs renewed) has none, so never "without the NLL term malformed outputs appear". Notes only: after the first preference round the NLL term alone separates them (round 3, same pairs and reference: syntax errors 21 against 4 on BIRD dev, 30 against 6 on Spider test); fixed pairs and reference have fewer execution errors than the method on BIRD dev (91 against 128) with EX 2.61 lower, so fewer execution errors is never the reason a variant is called better. The method has more cut outputs on BIRD dev than FedAvg SFT (12 against 1) and more "table not in the schema" on Spider test (16 against 3). No count per client (the training samples are not committed): the kind of error is known on the evaluation sets only | Not stated in the paper. Extended results, "Results by round, ablations, and test-suite analysis" (table of causes of execution errors); `generated/results.md`, `causes` |

### B. Components (RQ3; Section 6.3, Tables 5 and 4)

| # | Claim | Evidence | Limit | In the paper |
|---|---|---|---|---|
| B1 | Pairs and reference renewed each round beat those of the first preference round | BIRD at 4 rounds 46.15, 2.61 below the method. Spider 78.02 against 78.20 | BIRD only; on Spider the two are level. Not shown to be essential | 6.3 (P 6.3.4: renewal adds 2.61 with or without the NLL term); 7 (P 7.2). Table 6, row "Fixed pairs and reference" |
| B2 | The second preference round adds | BIRD +2.54; Spider +0.74 | BIRD only | Not stated in words; visible in Fig. 3. Values: extended results, "Results by round, ablations, and test-suite analysis" |
| B3 | Without the NLL term EX is lower on both benchmarks; on Spider the first preference round without it falls below its start | Spider at 3 rounds 73.59, 3.87 below the method and below its start (74.10); with the pairs and reference of the first round at 4 rounds the term adds 4.71 on Spider and 0.65 on BIRD. BIRD at 3 rounds 1.24 below, and above its start by 2.28. At 4 rounds with renewed pairs and reference, without the term: Spider 76.85, 1.35 below (51/80, p 0.014, notes only); BIRD 48.11, 0.65 below (55/65, p 0.41, notes only) | Stated as the observed differences, as an ablation table reads; no test is printed for ablation rows. The fall below the start holds on Spider only. The Discussion does not compare the size of this effect with other papers | 6.3 (P 6.3.4: 0.65 on BIRD with either pairs; 4.71 on Spider with fixed pairs); the fall on Spider in 6.1 (P 6.1.1) as FedDPO's first preference round (the same model as "no NLL term" after 3 rounds), Fig. 3. Tables 5 and 2. The 3-round values: extended results, "Results by round, ablations, and test-suite analysis" |
| B4 | The preference term removes execution errors that training on the correct samples alone leaves | BIRD at 4 rounds without it 45.24, 3.52 below; that row is itself 2.67 above FedAvg SFT; execution errors 228 against 128; incorrect results 612 against 658, more with the method. At 3 rounds: BIRD 248 against 102 errors, Spider 153 against 99. Spider at 4 rounds without it 76.94, 1.26 below (67/94, p 0.04, notes only); execution errors 126 against 84, incorrect results 369 against 384 | The error counts carry the claim, on both benchmarks; the text gives those after 4 rounds (no table carries them; accepted exception); after 4 rounds EX is 3.52 (BIRD) and 1.26 (Spider) lower without the term. The paper says nothing on incorrect results and makes no claim that they fall | 6.3 (P 6.3.3: the two EX gains and the error counts); 7 (P 7.1: the preference term reduces execution errors on both benchmarks). Table 6, row "No preference term". 3-round counts: not in the paper (`generated/results.md`, section 5) |
| B5 | Warm-up increases BIRD dev EX and Spider TS at 4 rounds | Without warm-up, BIRD dev EX falls by 3.06 and TS falls by 3.20, 4.16 and 5.11 on Spider dev, Syn and Realistic; the gap between EX and TS is larger without warm-up on all three (10.06, 10.74, 14.17 against 7.25, 7.45, 8.27). EX is higher without warm-up on Realistic (71.26 against 70.47). Spider test EX is 78.02, 78.20 and 77.97 with 0, 2 and 3 warm-up rounds. Notes only: BIRD at 3 rounds is 0.91 below | Equal total rounds. Realistic shows the largest TS difference alongside higher EX without warm-up. The text states the BIRD EX and Spider TS effects and the larger EX-TS gap; Table 5 prints the cells where EX is higher without warm-up and Table 6 the level Spider test EX (Δ -0.18); no sentence claims or denies a gain in EX on Spider | 6.3 (P 6.3.2); 7 (P 7.2, the TS reading as an interpretation). Table 6, row "No warm-up rounds"; Table 5, row "no warm-up rounds". 3 warm-up rounds: extended results, "Results by round, ablations, and test-suite analysis" (table of warm-up schedules) |
| B8 | Gold SQL as the correct side for questions without a correct sample lowers EX | BIRD, no warm-up, one preference round on the same samples and labels, 2 pairs of the gold SQL with an incorrect sample for each of the 4,035 questions without a correct sample: 39.24 against 41.85, `\gap{bird}{k0}{1}{k0gold}{1}` 2.61 lower; execution errors 219 to 105, incorrect results 673 to 827 | BIRD, one round from the pretrained model. Read with B5: warm-up rounds are how the method gives these questions a correct sample. No claim on gold pairs after warm-up | Not stated in the paper. Extended results, "Results by round, ablations, and test-suite analysis" (table of warm-up schedules and pairing rules) |
| B10 | The gap to FedDPO is the NLL term and the renewal: on BIRD dev the two add up, on Spider test either one closes most of it | EX after 4 rounds, the four combinations. BIRD dev: FedDPO 45.50, NLL term alone (fixed pairs and reference) 46.15, renewal alone (no NLL term) 48.11, the method 48.76; the renewal adds 2.61 with and without the NLL term (`\gap{bird}{k2}{4}{fixed}{4}`, `\gap{bird}{feddpo}{4}{nonll}{4}`), the NLL term 0.65 with and without the renewal, and 2.61 + 0.65 is the 3.26 to FedDPO. Spider test: FedDPO 73.31, NLL term alone 78.02, renewal alone 76.85, the method 78.20; of the 4.89 to FedDPO the NLL term alone closes 4.71 (`\gap{spider}{feddpo}{4}{fixed}{4}`) and the renewal alone 3.54 (`\gap{spider}{feddpo}{4}{nonll}{4}`). Syntax errors follow the same pattern (C8) | Seed 0, the main setups; ablation rows carry no test in the paper (notes only: the renewal without the NLL term 109/69, p 0.0033 on BIRD dev and 162/86, p 1.6e-6 on Spider test; the NLL term at fixed pairs 83/73, p 0.47 and 154/53, p 1.3e-12). This is how the Spider rows are read: with the NLL term the renewal makes no EX difference there (B1), without it the renewal adds 3.54. No claim that the two interact in general, and none that either alone is enough on BIRD dev | 6.3 (P 6.3.4, BIRD dev only; no sentence reads the Spider test rows, which Table 6 prints), Tables 5 and 2 |
| B9 | The training settings of the preference rounds do not account for the gain | FedAvg SFT at those settings: BIRD 43.16 and 43.09 at 3 and 4 rounds, the method 3.06 and 5.67 above; Spider 75.45 and 75.08, the method 2.01 and 3.12 above | At 4 rounds in the paper | 6.3 (P 6.3.1), Table 6, row "FedAvg SFT, preference-round settings". 3-round values: extended results, "Results by round, ablations, and test-suite analysis" (ablation after 3 rounds) |

Notes only: the generated suite of BIRD dev:
the method 41.59 TS against FedAvg SFT 36.70 (4.89), and without warm-up
rounds 37.87 (3.72 below the method). Correct predictions on other
tables or columns than the gold SQL: BIRD 191 against 136 under EX.

### D. Partitions, client supervision, models and evaluation sets (RQ2; Section 6.2, Tables 3 and 4)

| # | Claim | Evidence | Limit | In the paper |
|---|---|---|---|---|
| D1 | A smaller model | Qwen2.5-Coder-0.5B on Spider test: 66.19 against 64.09, +2.10, significant | No claim on how the gain scales with model size | 1 (contribution 3, "base models"); 6.2 (P 6.2.3), Table 3 (right) |
| D2 | A model of another family | DeepSeek-Coder-1.3B on Spider test: 76.20 against 70.80, +5.40, significant | One model of another family | 6.2 (P 6.2.3), Table 3 (right) |
| D3 | Other partitions of BIRD train | IID over databases: 48.37 against 42.50, +5.87 on BIRD dev. Alpha 0.5 with 5 clients: 49.22 against 44.65, +4.57. Alpha 0.5 with 10 clients: 46.74 against 41.46, +5.28 (159/78, p 1.6e-7, notes only) | Each partition with a committed row; no test printed for these rows | 1.1 (client heterogeneity in schemas and question difficulty named as a condition of the setting); 1 (contribution 3, "client partitions"); 6.2 (P 6.2.1, the range 4.57 to 6.19), Table 3 (left) |
| D4 | The gain holds on Spider dev and its variants under EX and TS | EX gain at 4 rounds: dev +2.51, Syn +3.87, Realistic +2.75. TS gain: dev +2.42, Syn +3.67, Realistic +3.34 | EX and TS on the three sets with the official Spider dev suite. Notes only: both models lose about 15 EX points from Spider dev to Spider-Syn; Spider-DK is not evaluated in the paper (its EX gain, +3.92, is in `generated/results.md`, section 8) | 1 (contribution 3, "Spider evaluation sets"); 6.2 (P 6.2.4: smallest on Spider dev, largest on Spider-Syn), Table 5 |
| C7 | The supply of execution-labeled pairs varies by client | Spider train client 4: 1,648 of 3,479 training questions on databases without rows, and 1,178 questions yield pairs. Client 3 has 111 questions on databases without rows. The other Spider clients and the BIRD clients have none | Counts from training data and the labeling step | Not stated in the paper (4.4, P 4.4.2, states only the rule for databases without rows). Extended results, "Labels at each client" and "Execution labels and time limits" (questions that yield no pair) |
| C6 | The share of correct samples rises at every client | From the samples of the first to those of the second preference round, the share of correct samples rises at each client by 18.0 to 22.9 points on BIRD and 10.5 to 13.8 on Spider. Execution errors fall by 23.5 to 29.4 and 7.5 to 12.3 points. Without the preference term on BIRD, correct samples increase by 8.8 to 9.9 points | Samples on each client's training questions, main BIRD and Spider partitions | 6.2 (P 6.2.2) with Table 4 (`tab_clients_main`), no numbers in the text; contribution 2 states it in words. Full table by client: extended results, "Labels at each client" |
| D5 | The preference term gives the clients' updates a common direction in the first preference round | Mean pairwise cosine between client updates (`delta_stats` of the round records; `\fact{agree.*}`). From FedAvg SFT round 2 at the preference-round settings, one round, BIRD / Spider: FedAvg SFT 0.09 / 0.07, the NLL term alone 0.08 / 0.04, FedDPO 0.34 / 0.34, the method 0.31 / 0.27. First preference round of nine setups (four BIRD partitions, three seeds, three models): 0.27 to 0.35. FedAvg SFT at its own settings: 0.22, 0.04 / 0.03, 0.01 / 0.00, 0.00 | The controlled comparison of one round only. Agreement is not accuracy and does not explain the EX gain (gold SQL as the chosen side has 0.43 with lower EX; fixed pairs and reference have 0.08 in the second round against 0.05 renewed). It falls to 0.05 / 0.04 in the second preference round. Not an effect of non-IID data (the IID line falls the same way) and not a reason for the value of T_w. The paper does not mention it | Not stated in the paper. Extended results, "Labels at each client" (table of agreement between client updates) |
| B6 | EX changes little under alternative aggregation weights after one preference round | Using weights by question count or equal weights instead of pair counts changes EX by at most 0.20 points on BIRD dev and 0.52 on Spider test | The same client adapters are averaged again after the first preference round | Not stated in the paper. Extended results, "Labels at each client" (table of aggregation weights) |

### E. Cost (RQ4; Section 6.4, Table 7)

| # | Claim | Evidence | Limit | In the paper |
|---|---|---|---|---|
| E1 | No added communication | the same adapter in both kinds of round, 73.9 MB per client per round; samples, labels and pairs stay at the client. The full model has 1.54 billion parameters, 3,087.4 MB in bfloat16; the adapter is 2.4% of it (`\fact{cost.model_mb}`, `\fact{cost.adapter_pct}`; the 2.4% is not printed) | Per client and per round, the same as FedAvg SFT | Abstract; 1.4 and contribution 3; 4.7 (P 4.7.2); 6.4 (P 6.4.1: 73.9 MB and 3,087.4 MB in the text; Table 7 has no column for them); 8 |
| E2 | The cost is client computation | Five clients of a round on one RTX A5000. GPU time (sampling and training): an SFT round 173 min on BIRD, 124 on Spider; preference rounds 310 and 223 on BIRD (1.8 and 1.3 times), 201 and 106 on Spider (1.6 and 0.9). Over 4 rounds 879 against 692 GPU minutes on BIRD (+27%), 555 against 496 on Spider (+12%); in mean minutes of one client 175.8 against 138.4 on BIRD and 110.8 against 98.8 on Spider. Labeling on 16 CPU threads: 159 and 168 min on BIRD, 3 and 3 on Spider; 65.6 and 1.1 mean minutes of one client over the two preference rounds. Pairs: BIRD 11,754 then 7,066; Spider 8,026 then 3,354. FedAvg SFT with a fifth round: 865 GPU minutes on BIRD (14 below the method's 879), EX 5.80 below the method; 620 on Spider (65 above the method's 555), EX 4.28 below | GPU time and label time are reported apart, never added and never called client time. The times are five clients one after another on one card, not the wall-clock time of a federation. Where the BIRD labeling time sits (label budget probe, 2026-12-08: the label step run again on the stored samples of preference round 1, 16 workers, the load of the server not recorded): 32.7 minutes per client at 30 s (the round itself: 31.9), two of the five clients 70% of it; at 5 s, 9.5 minutes per client (29%) and 5,550 of 5,879 questions with a pair (94%). The 5 s numbers stay in the notes (owner, 2026-12-08; R21), and no model was trained on 5 s labels | 6.4 (P 6.4.2: +27% and +12%, the mean labeling minutes, time-limit queries as most of the BIRD labeling time, the fifth round on both), Table 7 (means of one client over 4 rounds). Rows by round and the 70% of two clients: extended results, "Execution labels and time limits", subsection "Computation cost by round" |

### One-site comparison (Section 6.3, P 6.3.5)

| # | Claim | Evidence | Limit | In the paper |
|---|---|---|---|---|
| B7 | Running the preference rounds at one site gives higher EX on Spider test | 78.95 at one site against 78.20 federated (97 questions against 81) | One comparison on Spider test, a difference of 0.75 EX points | 6.3 (P 6.3.5, "within 0.75 points"), Table 6, row "Preference rounds at one site". Section 7 does not read it |

## 4. Limits that hold everywhere

1. The label needs the gold SQL. The method is not unlabeled or
   self-supervised training, and execution alone does not show that a
   query is right.
2. The two main BIRD rows (FedAvg SFT, the method) have three training
   seeds (0, 1, 2); every other row one (seed 0). Differences in points;
   the tests are in the extended results ("Statistical tests and the
   gain by database").
3. BIRD numbers are on BIRD dev; no number is held-out.
4. No EX gain is claimed for the warm-up rounds on Spider, and none for
   the weights of the average.
5. The first contribution is "to our knowledge" and scoped to federated
   Text-to-SQL methods. Zhang et al. (federated semantic parsing)
   train with SFT; federated DPO (OpenFedLLM) uses fixed preference
   datasets; PubSwap and Fed-GRPO use verifiable rewards for math,
   medical and code tasks; FedAgent (rollouts of the current policy in
   each client's environment, GRPO or PPO) and Fed-SE (likelihood on the
   client's own successful trajectories) are federated work on agent
   tasks, neither on Text-to-SQL nor on preference pairs (fact rows AH,
   AI); CodeLutra runs the sample, label and DPO plus likelihood loop at
   one site, and PLUM builds execution-labeled pairs for code from the
   policy's own samples (fact row AJ). CodeLutra's places are in
   `AGENTS.md`, Writing.
6. Privacy is that data stay at the client. No claim about differential
   privacy or about what an adapter reveals.
7. No state-of-the-art claim. Every comparison is inside one setup: the
   same model, prompt, decoding and rounds.
8. "Federated Text-to-SQL" means federated training of the model, said
   once in the Introduction (1.1).
9. The method builds two pairs per question. The paper gives M and the
   other preference-round values (N and temperature in 4.1 and 4.3;
   beta and lambda in 4.6; learning rate, pairs per update, weight decay
   and schedule in 5.5; one epoch in 4.7) as its own values and names no
   source and no reason. Seven of them were taken from CodeLutra
   (checked against its Table 5 on 2026-12-09; the record is in
   `REBUTTAL_NOTES.md`); LoRA rank (16 against its 8) and the length
   normalization of the NLL term differ from it. No claim on other
   numbers of pairs.

## 5. Scope and future work (Section 7, P 7.4; Section 8)

1. The method needs a gold SQL query for each training question and
   databases on which the client can execute queries.
2. The benchmarks are SQLite databases with English questions; a label,
   like EX, compares results on one database.
3. The federations studied have at most ten clients, all of which take
   part in every round; partial participation is future work.
4. Privacy is data isolation; differential privacy for the uploaded
   adapters is future work.
5. Aggregation that accounts for differences among the clients' pairs is
   the third item of future work in 7.4. Section 8 closes with a
   different next step: checking candidate queries against the gold
   result on several versions of the local database (the principle of
   test-suite evaluation). None is run. Federated GRPO is not named.

Notes only, ready for a reviewer: one training run per model and one
draw of each partition; McNemar covers the evaluation questions, not
training runs; what an adapter or a pair count reveals; model sizes of
0.5B to 1.5B.
