# FedExec-SQL: what the paper claims

Each claim, the evidence behind it and how far it goes (Limit: the sets,
rounds and readings the evidence covers). The rows are lab shorthand and
supply no wording for the paper; a draft is read against them. The
column "In the paper" says where the paper, as `OUTLINE.md` (section 4)
lays it out, states the claim: the step id, which is also the `%% P`
marker of the paragraph, and the table or figure that carries it; or
that the paper does not state it and where its data are: the extended
results (`extended.tex`, by section name; not part of the submission,
its PDF is in the code repository) or `generated/results.md`. The paper
has no Supplementary Materials, and every number it states is in one of
its tables or figures (no exception in the new frame; where a step
needs a float to carry a number, the claim says so). Values are those of
`generated/numbers.md` and print through their macros; the facts behind
a claim are in `checks/NN_checks.md`. A value marked "computed
2026-12-11" was computed in a session of that day from the committed
predictions or round records named with it and is not a generated
number. History: `paper/notes/LAB_LOG.md` and Git (the rows before the
rewrite of 2026-12-03 are in commit `a314656`; the rows of the
8-section frame, tag `v5`, in commit `2f88055`).

Shared rules: the paper states differences in points and prints no p, in
a table or in the text. The exact McNemar tests of the headline
comparisons (the method after 4 rounds against FedAvg SFT at each of the
three BIRD training seeds, FedProx SFT, FedDPO and centralized SFT on
BIRD dev; against FedAvg SFT, FedDPO and centralized SFT on Spider test;
the two other models against FedAvg SFT), Holm-corrected over the eleven
rows of their one table, are in the extended results, section
"Statistical tests and the gain by database" (all adjusted p at or below
0.0056). Step 4.5.2 defines the test; 4.6.1.1, 4.6.1.2 and 4.6.1.5 say
in words that these differences are significant at the 0.05 level. No
other difference is called significant: the ablation rows (4.7) and the
partition rows (4.6.2) carry no test in the paper. "Notes only" marks a
value that bounds a claim but is not printed.

Research questions: the sections of the claims below follow the
advisor's four RQs (`OUTLINE.md`, section 3). RQ1 (4.6.1): A1 to A6,
C1, D1, D2, D4. RQ2 (4.6.2): D3, D6, A7, D5. RQ3 (4.6.3): E1 to E3.
RQ4 (4.7): B9, B11, B4, B1, B3, B10, B5, B7, B6. Two limits bind the
frame: RQ2 is answered as a gain that holds across partitions and client
counts and as measured agreement of client updates, never as a method
that overcomes non-IID data (FedAvg SFT is 42.50 under IID and 42.57
under alpha 0.1); RQ3 states LoRA's part only as adapter against full
model in trained parameters and upload bytes, and the added computation
of the method against FedAvg SFT; never that LoRA reduces training time
or memory, and never a saving of the method against FedAvg SFT.

Lines: `fedavg` FedAvg SFT; `k2` the method; `feddpo` FedDPO (no NLL
term, the pairs and reference of the method's first preference round
fixed); `fixed` the method with the pairs and reference of the first
preference round; `nonll` the method without the NLL term, pairs and
reference renewed; `rft` the method without the preference term (NLL on
the correct side of the same pairs, same schedule); `k0`, `k3` no and
three warm-up rounds; `fedavgp` FedAvg SFT rounds 3 and 4 at the
training settings of the preference rounds; `pooled` the two preference
rounds at one site, on the pooled data of the five clients, starting
from FedAvg SFT round 2 (the federated warm-up); `central` SFT on the
union of the clients' data; `local1` to `local5` SFT at each client
alone; `fedprox` FedProx SFT. Waiting (no committed row): `central_k2`
(centralized SFT epoch 2, then two pooled preference rounds: the method
at one site from the start), `local_k2` (each client's preference rounds
alone from its local SFT).

## 1. Thesis

In federated Text-to-SQL a client holds questions with gold SQL and the
databases to run SQL on. FedAvg SFT learns from the first alone;
FedExec-SQL also learns from the second, by executing the model's own
queries at the client and training on which of them return the gold
result.

## 2. Contributions (the four bullets of step 1.7)

1. Federated Text-to-SQL framework. Clients optimize one shared model
   without sharing databases or execution records; "to our knowledge,
   the first federated Text-to-SQL method that uses execution at clients
   as a source of supervision". Evidence: what leaves a client (3.8.2:
   one adapter and one count; E1); the federated methods of Table 1 and
   the scan for the "first" claim (`checks/02_related_table1_rows.md`;
   `LAB_LOG.md`, 2026-12-10, scan of the literature). Limit: "to our
   knowledge" and scoped to federated Text-to-SQL methods (limit 5);
   privacy is data isolation (limit 6); step 2.5.1 does not repeat
   "first".
2. Execution-based preference construction. Clients build preferred and
   rejected candidates themselves from local execution feedback, with no
   existing preference dataset. Evidence: the labeling and pairing steps
   (3.5, 3.6); pairs in the two preference rounds, BIRD 11,754 and 7,066,
   Spider 8,026 and 3,354 (E2); the share of correct samples rises at
   every client (C6); training on the model's own correct samples
   already beats SFT at the same settings (B11). Limit: a label needs the
   gold SQL of the question and a database with rows (limit 1; 3.5.3); a
   label compares results on one database, so a pair can be wrong when an
   incorrect query matches the gold result (5.2).
3. Federated preference optimization. Local DPO with server
   aggregation; a federated schedule that opens with FedAvg SFT warm-up
   and then renews pairs and reference in each communication round, with
   the broadcast global model as the shared source of samples and the
   shared reference of all clients; upload the same as FedAvg SFT.
   Evidence: the design (3.4.1, 3.7.1, 3.8); E1; the ablations of RQ4
   (B1, B5, B10). What is claimed as the paper's design is this federated
   schedule. Renewing pairs from the current model and taking the
   previous model as reference at one site is earlier work (2.4.2:
   Lanchantin et al., IRPO); the paper does not present renewal as such
   as new. The bullet makes no claim about the size of each component's
   effect; those are RQ4 results with their limits (renewal adds on BIRD
   dev only, B1; warm-up at 4 rounds and 5 clients only, B5).
4. Evaluation. 5.02 EX points over FedAvg SFT on BIRD dev (mean of 3
   training seeds) and 3.49 on Spider test, execution errors about
   half, in words (A1, C1); the gain holds across the measured client
   partitions (D3, D6). Limit: exactly these two numbers in the bullet;
   "holds across" means the gain is there in each partition and client
   count measured (four BIRD partitions, 5 and 10 clients, one seed
   each), not a mechanism for non-IID data. The same upload as FedAvg
   SFT is said in bullet 3 (E1). The added computation is not in the
   bullets: the results for RQ3 own it (E2; +27% and +12% GPU time,
   never a saving).

The release of code, prompts with the chat template, client partitions
and settings is one sentence of 4.3.3 pointing to the repository of the
Availability statement; it is not a contribution.

## 3. Claims

### RQ1: accuracy against federated SFT (4.6.1; Table 2, Fig. 3, Table 3)

| # | Claim | Evidence | Limit | In the paper |
|---|---|---|---|---|
| A1b | The gain spans BIRD dev databases | Round 4 on the main partition. In each training seed (0, 1, 2), 10 wins, one tie (financial), zero losses vs FedAvg SFT. Generated from paired outcomes in the six prediction files (`bydb.bird.s*`, `tab_bydb`) | Same 11 databases and split across seeds. Counts use unrounded numbers of correct answers, with no test per database | Table 2 caption and extended S8 |
| A1 | Above FedAvg SFT at 4 rounds | BIRD dev 48.76 against 42.57, `\gap{bird}{fedavg}{4}{k2}{4}` 6.19 (seed 0); Spider test 78.20 against 74.71, 3.49. Three training seeds on BIRD dev (`\fact{seeds.*}`): gains 6.19, 4.18, 4.69, mean 5.02 (sd 1.04), each significant (Holm p 4.3e-5 or lower); the method 48.65 ± 0.25 against 43.63 ± 1.04 | Both benchmarks, after 4 rounds each. The abstract, contribution 4 and 5.1 give the BIRD gain as the mean over three seeds (`\fact{seeds.gap.mean}`); every other comparison is on seed 0. The spread across seeds is in Table 2 (sd) and has no sentence; Spider has one seed | Abstract; 1.7 (contribution 4); 5.1: the mean gain over the three BIRD seeds and the Spider gain. 4.6.1.1 (the same two numbers first, then the seed-0 gain that Fig. 3 and the other tables show; every difficulty level; significance). Table 2 (seed-0 rows and the two rows "mean of 3 seeds", which carry the sd; no sentence on the spread). Tests: extended results, "Statistical tests and the gain by database" |
| A2 | More FedAvg SFT rounds do not reach it | FedAvg SFT by round: BIRD 38.85, 42.70, 43.68, 42.57, 42.96 (round 5); Spider 72.43, 74.10, 74.71, 74.71, 73.92 (round 5). The method after 4 rounds is 5.80 above BIRD round 5 (150 against 61) and 4.28 above Spider round 5 (165 against 73); 5.08 above the best BIRD round (notes only). A third preference round of the method on BIRD is 48.44 (-0.33 against 4 rounds; notes only) | Holds for the rounds run (5 on both): FedAvg SFT gains nothing after its third round. Not a claim of convergence or of a decline | 4.6.1.3, Fig. 3; the round-5 gaps 5.80 and 4.28 in 4.6.3.3 (E3). Values by round: extended results, "Results by round, ablations, and test-suite analysis" |
| A3 | The gain is on every difficulty level | BIRD simple, moderate, challenging 56.00, 39.66, 31.72 against 51.35, 29.96, 26.90; Spider easy to extra 91.91, 81.91, 71.06, 60.50 against 90.64, 78.18, 66.74, 55.74 | Every level on both benchmarks; largest on BIRD moderate and Spider extra-hard (Table 2 only; the text does not name the largest). No test per level | 4.6.1.1 (one clause), Table 2 |
| A4 | One preference round adds more than a further SFT round | From FedAvg SFT round 2: BIRD +3.52 against +0.98; Spider +3.36 against +0.61 | In points, from FedAvg SFT round 2 | 4.6.1.3 (in words, no value), Fig. 3 |
| A5 | Above centralized SFT on the pooled data of the clients | BIRD 48.76 against 43.29 (3 epochs), 5.47; Spider 78.20 against 75.03, 3.17, both significant. Centralized SFT is 0.72 (BIRD) and 0.32 (Spider) above FedAvg SFT | Both benchmarks, against SFT on the pooled data of the clients. Stated as a comparison of the two models' EX, not of sources of supervision: the execution labels come from the same gold SQL and the training objectives differ, so never "execution labels add more than pooling the gold SQL" (two cold reads, 2026-12-10). Not a claim that federated training beats centralized training: the method trained at one site from the start is not run (owner, 2026-12-11), and the pooled preference rounds (B7) start from the federated warm-up. Scoped to the partitions of this paper; Zhang et al. report FedAvg far below centralized training in theirs | 1.3 (centralized SFT 0.72 and 0.32 above FedAvg SFT); 4.6.1.2 (centralized SFT 0.72 and 0.32 above FedAvg SFT; the method 5.47 and 3.17 above centralized SFT, significant); Section 5 (in words). Table 2 |
| A6 | Above FedDPO and FedProx SFT | FedDPO at 4 rounds: BIRD 45.50, 3.26 below the method; Spider 73.31, 4.89 below; both significant. FedDPO against FedAvg SFT: BIRD +2.93 EX (TS on the generated suite +0.91, notes only), Spider -1.40. FedProx SFT (mu 0.01) on BIRD: 42.76, 6.00 below the method, level with FedAvg SFT (+0.19, 61 against 58) | Both benchmarks for FedDPO; BIRD only for FedProx SFT (owner, 2026-12-11: FedProx SFT on Spider is not run). FedDPO here trains on the first execution-labeled pairs of the method (4.4.2 says so; 1.5 and 2.4.4 state FedDPO as published). FedDPO is below FedAvg SFT on Spider, so there is no general claim of FedDPO against FedAvg SFT; its +2.93 on BIRD is the Δ of Table 2 and no sentence | 1.5 and 2.4.4 (FedDPO as published); 4.4.2 (as run here); 4.6.1.2 (above FedDPO on both benchmarks and above FedProx SFT on BIRD dev, significant; no gap in the text). Table 2 |
| C1 | Execution errors fall by about half | At 4 rounds, FedAvg SFT against the method: BIRD 268 against 128; Spider 173 against 84 | About half, in counts, on both benchmarks; stated as an observation, never as the whole gain. Extended S8 (execution filter at inference, `REBUTTAL_NOTES.md` C28): a greedy prediction that fails to run is replaced by the first of 10 samples that runs, no gold in the choice. FedAvg SFT: 46.74 on BIRD dev (+4.17) and 78.25 on Spider test (+3.54, the level of the method without the filter, 78.20). The method: 50.59 (+1.83) and 79.69 (+1.49). With the filter on both rows the method is 3.85 above FedAvg SFT on BIRD dev and 1.44 on Spider test, against 6.19 and 3.49 without it. The paper compares single greedy outputs and prints no filter row; no sentence says that these errors can only be removed by training, that the model needs no execution at inference where others do, or that the EX gain is what remains after such a filter | Abstract (in words); 1.7 (contribution 4, in words); 4.6.1.3 (one sentence, in words; the paragraph carries steps 4.6.1.3 and 4.6.1.4); 5.1. Table 2, column of execution errors (268 against 128, 173 against 84; seed means 261 against 129) |
| C2 | Incorrect results do not fall | BIRD 613 against 658; Spider 370 against 384. Of the execution errors of FedAvg SFT, 107 of 268 (BIRD) and 51 of 173 (Spider) return an incorrect result under the method: an inflow larger than the rise (45 and 14) | There is no claim of fewer incorrect results | Not stated in the paper; kept for a reviewer. Data: extended results, "Results by round, ablations, and test-suite analysis"; `generated/results.md`, section 3 and `moved` |
| C5 | Where the removed errors go | Of the execution errors of FedAvg SFT: BIRD 75 correct, 107 incorrect result, 86 stay; Spider 67, 51, 55 | Counts; no causal claim | Not stated in the paper. Extended results, "Results by round, ablations, and test-suite analysis"; `generated/results.md`, `moved` |
| C8 | Most execution errors of FedAvg SFT are one kind and the preference term removes most of it; FedDPO's outputs become malformed, which either the NLL term or the renewal prevents | Execution errors after 4 rounds by the database's error message (`\fact{causes.*}`). A column of the schema on the wrong table or alias: FedAvg SFT 220 of 268 (BIRD dev) and 153 of 173 (Spider test); without the preference term 181 and 108; the method 91 and 46; FedDPO 56 and 52; fixed pairs and reference 56 and 45; without the NLL term 112 and 82. Syntax errors: FedDPO 23 and 50; fixed pairs and reference (NLL term kept) 7 and 9; without the NLL term (renewed) 5 and 6; the method 4 and 2. FedDPO also has 30 outputs cut at the token limit on BIRD dev (the method 12, fixed 12, without the NLL term 4) and 14 and 20 ambiguous columns (the method 2 and 8) | Seed 0, the main setups, evaluation predictions. "In the schema" is read from the CREATE TABLE text of the prompt. "Most of it": without the preference term this kind still falls (220 to 181, 153 to 108), so the term accounts for 90 of the 129 removed on BIRD dev and 62 of 107 on Spider test; never "the preference term is what removes them". Malformed outputs (syntax errors) are a property of FedDPO, which has neither the NLL term nor the renewal; the row without the NLL term alone (pairs renewed) has none, so never "without the NLL term malformed outputs appear". Notes only: after the first preference round the NLL term alone separates them (round 3, same pairs and reference: syntax errors 21 against 4 on BIRD dev, 30 against 6 on Spider test); fixed pairs and reference have fewer execution errors than the method on BIRD dev (91 against 128) with EX 2.61 lower, so fewer execution errors is never the reason a variant is called better. The method has more cut outputs on BIRD dev than FedAvg SFT (12 against 1) and more "table not in the schema" on Spider test (16 against 3). No count per client (the training samples are not committed): the kind of error is known on the evaluation sets only | Table 2 caption and 4.8.1 report the wrong-table or alias subset for FedAvg SFT and the method. Extended results, "Results by round, ablations, and test-suite analysis" (table of causes of execution errors); `generated/results.md`, `causes` |
| D1 | A smaller model | Qwen2.5-Coder-0.5B on Spider test: 66.19 against 64.09, +2.10, significant | No claim on how the gain scales with model size | 4.6.1.5 (the gain in points, significant), Table 3 (top) |
| D2 | A model of another family | DeepSeek-Coder-1.3B on Spider test: 76.20 against 70.80, +5.40, significant | One model of another family | 4.6.1.5 (the gain in points, significant), Table 3 (top) |
| D4 | The gain holds on Spider dev and its variants under EX and TS | EX gain at 4 rounds: dev +2.51, Syn +3.87, Realistic +2.75. TS gain: dev +2.42, Syn +3.67, Realistic +3.34 | EX and TS on the three sets with the official Spider dev suite; no test printed (notes only: the EX gain on Spider-Realistic has p 0.10, `generated/results.md`, section 13). Notes only: both models lose about 15 EX points from Spider dev to Spider-Syn; Spider-DK is not evaluated in the paper (its EX gain, +3.92, is in `generated/results.md`, section 8) | 4.6.1.5 (EX and TS improve on the three sets, in words), Table 3 (bottom) |

Notes only: the generated suite of BIRD dev: the method 41.59 TS against
FedAvg SFT 36.70 (4.89), and without warm-up rounds 37.87 (3.72 below
the method). Correct predictions on other tables or columns than the
gold SQL: BIRD 191 against 136 under EX.

### RQ2: heterogeneous clients (4.6.2; Tables 4, 5)

| # | Claim | Evidence | Limit | In the paper |
|---|---|---|---|---|
| D3 | The gain holds on other partitions of BIRD train | IID over databases: 48.37 against 42.50, +5.87 on BIRD dev. Alpha 0.5 with 5 clients: 49.22 against 44.65, +4.57. Alpha 0.5 with 10 clients: 46.74 against 41.46, +5.28 (159/78, p 1.6e-7, notes only). Alpha 0.1 with 5 clients (main): +6.19. Every method row is above centralized SFT (43.29). At the same 5 clients, IID against alpha 0.1: FedAvg SFT 42.50 and 42.57 (+0.07, 66 against 65, p 1), the method 48.37 and 48.76 (+0.39, 71 against 65, p 0.67) (computed 2026-12-11 from the committed predictions with `paper/notes/tools/overview_results.py`; the same values are in `LAB_LOG.md`, 2026-12-11) | Each partition with a committed row, one seed and one draw each; no test printed for these rows. The gain holds in each partition; it does not grow or shrink in order of the skew (6.19, 4.57, 5.87). The skew itself does not lower FedAvg SFT (IID and alpha 0.1 level), so no sentence says the method overcomes non-IID data. Caution for any test between two trained lines: FedAvg SFT at alpha 0.5 is 2.15 above IID (89 against 56, p 0.0077) and its three seeds at alpha 0.1 span 2.08, so such a test passes at the size of run-to-run differences | Abstract (the EX advantage holds across the measured partitions and client counts); 1.4 (heterogeneity as a challenge of the setting); 1.7 (contribution 4: the gain holds across the measured client partitions); 4.2.2 (the partitions); 4.6.2.1 (4.57 to 6.19, above centralized SFT in each case); 5.1. Table 4 (the values by partition; IID against alpha 0.1 has no sentence) |
| D6 | The gain holds at 10 clients; both methods are lower at 10 clients than at 5 at the same alpha | Alpha 0.5, BIRD dev after 4 rounds: 10 clients, the method 46.74 against FedAvg SFT 41.46, +5.28 (159/78, p 1.6e-7, notes only); 5 clients 49.22 against 44.65, +4.57. From 5 to 10 clients FedAvg SFT -3.19 (46 against 95 questions, p 4.5e-5) and the method -2.48 (64 against 102, p 0.0040) (`generated/results.md`, sections 6 and 12; the two p values and counts computed 2026-12-11 from the committed predictions, `LAB_LOG.md`, 2026-12-11, gives the same) | One seed, one alpha (0.5), one draw of each split; the 10-client split has at least 3 databases per client against 5 in the 5-client split (`generated/results.md`, section 2.1). The text states no value and no cause for the lower level at 10 clients; Table 4 shows it (notes only: each client runs about half the local updates and the averaged update is 20 to 36% shorter, `LAB_LOG.md`, 2026-12-11, 11:40; a server step of 2 raises FedAvg SFT at 10 clients to 43.22 and the method stays 3.52 above it; about half of FedAvg SFT's fall comes back that way). Never "more clients lower accuracy" in general (two client counts), never that the gain grows with the number of clients (5.28 against 4.57 is one seed). Rows R14 and R16 wait; the step's opening sentence stays only if they show it | 4.6.2.1 (the method leads across the measured client counts, in words); the abstract's "client counts" rests on D3 and D6. Table 4 (the values at 10 clients; the lower level of both methods has no sentence) |
| A7 | No client reaches FedAvg SFT alone | Local SFT on BIRD dev, 3 epochs at each client: 34.81, 37.68, 38.98, 34.16, 39.50 (mean 37.03), against FedAvg SFT 42.57 | BIRD only (owner, 2026-12-11: local SFT on Spider is not run) | 4.6.2.3 (the FedAvg SFT model above every local SFT model on BIRD dev, no number in the text); Table 2 (local SFT row, mean and range). The values by client are no longer printed (the table by client left the paper on 2026-12-11; the extended results' table by client has no local SFT column): `generated/results.md` |
| C6 | The share of correct samples rises at every client | From the samples of the first to those of the second preference round, the share of correct samples rises at each client by 18.0 to 22.9 points on BIRD and 10.5 to 13.8 on Spider. Execution errors fall by 23.5 to 29.4 and 7.5 to 12.3 points. Without the preference term, correct samples increase by 8.8 to 9.9 points on BIRD and 4.2 to 5.9 on Spider | Samples on each client's training questions, main BIRD and Spider partitions | Not stated in the paper since 2026-12-11 (the table by client and its paragraph left). Full table by client: extended results, "Labels at each client" |
| C7 | The supply of execution-labeled pairs varies by client | Spider train client 4: 1,648 of 3,479 training questions on databases without rows, and 1,178 questions yield pairs. Client 3 has 111 questions on databases without rows. The other Spider clients and the BIRD clients have none | Counts from training data and the labeling step | Not stated in the paper (3.5.3 states the rule for databases without rows; the pair counts by client left with the table by client on 2026-12-11). Extended results, "Labels at each client" and "Execution labels and time limits" |
| D5 | In the first preference round the client updates of the method point the same way; in the second they do not | Mean pairwise cosine between client updates (`delta_stats` of the round records; `\fact{agree.*}`). From FedAvg SFT round 2, one round, BIRD / Spider: FedAvg SFT at its own settings 0.01 / 0.00, FedAvg SFT at the preference-round settings 0.09 / 0.07, the NLL term alone 0.08 / 0.04, FedDPO 0.34 / 0.34, the method 0.31 / 0.27. Second preference round of the method 0.05 / 0.04. First preference round of nine setups: 0.27 to 0.35 (`\fact{agree.first.*}`); by setup (computed 2026-12-11 from `audits/protocol_v2/<setup>/dpo/round_1/round.json`): BIRD alpha 0.1 seeds 0, 1, 2: 0.31, 0.30, 0.33; alpha 0.5, 5 clients 0.34; IID 0.34; alpha 0.5, 10 clients 0.35; Spider train with Qwen2.5-Coder-1.5B 0.27, DeepSeek-Coder-1.3B 0.31, Qwen2.5-Coder-0.5B 0.31 | Stated as measured cosines. Cosine measures direction, not update cancellation. Agreement is not accuracy and does not explain the EX gain (gold SQL as the chosen side has 0.43 with lower EX; FedDPO has 0.34 with lower EX; fixed pairs and reference have 0.08 in the second round against 0.05 renewed). Not an effect of non-IID data (the IID line has the same values and falls the same way, 0.34 to 0.08) and not a reason for the value of T_w. The range 0.27 to 0.35 spans six BIRD and three Spider setups: on BIRD alone it is 0.30 to 0.35, so a sentence giving "0.27 to 0.35" names the nine setups, not BIRD. The second-round values differ by setup (BIRD 10 clients 0.10, IID 0.08; computed 2026-12-11) | 4.6.2.4 (0.31 and 0.27 in the text; near zero for one more FedAvg SFT round, weaker for the two controls and in the second preference round, in words), Table 5 (FedAvg SFT, SFT at the preference-round settings, NLL term only, method in the first and second preference rounds); 4.8.2 (interpretation, as interpretation). Range by setup: extended results, "Labels at each client" (table of agreement between client updates) |

### RQ3: communication and computational overhead (4.6.3; Table 6, Fig. 3)

| # | Claim | Evidence | Limit | In the paper |
|---|---|---|---|---|
| E1 | No added communication; a client trains and uploads an adapter of a small fraction of the model | The same adapter in both kinds of round, 73.9 MB per client per round (`\fact{cost.bird.adapter_mb}`; round record, communication_bytes = 4 × 18,464,768 LoRA parameters + 52,008 bytes of header); samples, labels and pairs stay at the client. The full model has 1.54 billion parameters (1,543,714,304), 3,087.4 MB in bfloat16 (`audits/protocol_v2/model_size/Qwen2.5-Coder-1.5B-Instruct.json`); the adapter upload is 2.4% of the model's bytes (`\fact{cost.adapter_pct}`) | Per client and per round, the same as FedAvg SFT. The 2.4% is a ratio of bytes: the adapter is sent in float32, the model is stored in bfloat16; in parameters the adapter is 1.2% of the model (18.46 M of 1,543.7 M, computed 2026-12-11), so "2.4%" is never written of parameters. LoRA's part is the adapter against the full model in trained parameters and upload bytes; it is shared by every baseline. Notes only (probe `fullft_cost`, Qwen2.5-Coder-0.5B, one Spider client; `audits/protocol_v2/fullft_cost_probe/qwen05b_spider_a01_client4.json`): full fine-tuning trains 56.2 times the parameters and uploads 28.0 times the bytes, but its training time is 0.62 (SFT round) and 0.67 (preference round) of LoRA's; so no sentence says LoRA reduces training time, and memory is not stated either (owner, 2026-12-11) | Abstract; 1.6 (clients train and upload only the adapter); 1.7 (contribution 3: the same upload size as FedAvg SFT); 3.8.1 (one adapter and one count); 4.6.3.1 (the same upload; 2.4% of the model in bytes); 5.1. Table 6 (upload block: 18.5 million of 1.54 billion parameters, 73.9 MB against 3,087.4 MB) |
| E2 | The cost is client computation | Five clients of a round on one RTX A5000. GPU time (sampling and training): an SFT round 173 min on BIRD, 124 on Spider (the mean of the cleanly timed rounds: BIRD 1, 2, 4; Spider 1, 2); preference rounds 310 and 223 on BIRD (1.8 and 1.3 times), 201 and 106 on Spider (1.6 and 0.9). Over 4 rounds 879 against 692 GPU minutes on BIRD (+27%), 555 against 496 on Spider (+12%); in mean minutes of one client 175.8 against 138.4 on BIRD and 110.8 against 98.8 on Spider. Labeling on 16 CPU threads: 159 and 168 min on BIRD, 3 and 3 on Spider; 65.6 and 1.1 mean minutes of one client over the two preference rounds. Pairs: BIRD 11,754 then 7,066; Spider 8,026 then 3,354 | GPU time and label time are reported apart, never added and never called client time. The times are five clients one after another on one card, not the wall-clock time of a federation. Where the BIRD labeling time sits (label budget probe, 2026-12-08: the label step run again on the stored samples of preference round 1, 16 workers, the load of the server not recorded): 32.7 minutes per client at 30 s (the round itself: 31.9), two of the five clients 70% of it; at 5 s, 9.5 minutes per client (29%) and 5,550 of 5,879 questions with a pair (94%). The sentence on where the BIRD labeling time goes left the paper on 2026-12-11; for a reviewer: most of the BIRD labeling time goes to queries that run longer than 5 s; in the probe 681 labeled queries reached the 30 s limit (`\fact{probe.bird.b30.met_budget}`). The 5 s numbers stay in the notes (owner, 2026-12-08; R21), and no model was trained on 5 s labels | 3.2.1 (what a client does in a preference round); 4.6.3.1 (+27% and +12% GPU time at equal rounds; labeling time apart and higher on BIRD, no minutes in the text); 5.2 (one clause, no number). Table 6 (means of one client: GPU and labeling minutes). Rows by round and the 70% of two clients: extended results, "Execution labels and time limits", subsection "Computation cost by round" |
| E3 | Accuracy by cost: with one more round FedAvg SFT spends about the method's GPU time on BIRD and more on Spider, and stays below it in EX; at fewer uploads the method is above FedAvg SFT | GPU minutes of the five clients: FedAvg SFT through round 5, 865 (BIRD) and 620 (Spider), against the method after 4 rounds, 879 and 555 (`\fact{cost.*.fedavg5.gpu_total}`, `\fact{cost.*.k2.gpu_total}`); EX 42.96 against 48.76 (5.80; 150 against 61) on BIRD dev and 73.92 against 78.20 (4.28; 165 against 73) on Spider test (`generated/results.md`, sections 4 and 13). By upload: each round uploads one 73.9 MB adapter per client in both methods; the method after 3 rounds (three uploads) reaches 46.22 on BIRD dev and 77.46 on Spider test, FedAvg SFT after 5 rounds (five uploads) 42.96 and 73.92. Notes only (computed 2026-12-11 from the round records, as `tools/paper_numbers.py` sums them): the method after 3 rounds has used 656 (BIRD: 2 × 173 + 310) and 449 (Spider: 2 × 124 + 201) GPU minutes, below FedAvg SFT after 4 rounds (692, 496) | The GPU time of FedAvg SFT through round 5 is five times its mean cleanly timed round (BIRD rounds 1, 2, 4; Spider rounds 1, 2), not a measured fifth round; round 5 was timed at 170.5 (BIRD) and 136.9 (Spider) minutes (computed 2026-12-11 from `experiments/federated/results/*__r5/metrics.json`), which would not change the direction on either benchmark. Labeling time on CPU is not on the GPU axis and is reported apart (E2). Seed 0, the main partitions. Units: 865, 879, 620 and 555 are sums over the five clients, while Table 6 prints mean minutes of one client (FedAvg SFT through round 5 about 173 against the method's 175.8 on BIRD, about 124 against 110.8 on Spider); the text uses the unit of Table 6, and the minutes it states must be readable from a table. Never a claim that the method reduces computation against FedAvg SFT at equal rounds | 4.6.3.3, Table 6 (FedAvg SFT at 4 and 5 rounds and the method at 4 rounds: GPU minutes of one client and EX) and Fig. 3 (EX by round, for upload). EX by cumulative GPU time: extended results, "Execution labels and time limits", subsection "Computation cost by round" |

### RQ4: components (4.7; Table 7, Table 3)

| # | Claim | Evidence | Limit | In the paper |
|---|---|---|---|---|
| B9 | The training settings of the preference rounds do not account for the gain | FedAvg SFT at those settings (`fedavgp`): BIRD 43.16 and 43.09 at 3 and 4 rounds, the method 3.06 and 5.67 above; Spider 75.45 and 75.08, the method 2.01 and 3.12 above | At 4 rounds in the paper | 4.7.1 (the same warm-up adapter and preference-round settings named as the start of the comparison; no value in the text), Table 7 (43.09 and 75.08). 3-round values: extended results, "Results by round, ablations, and test-suite analysis" |
| B11 | Training on the model's own execution-correct samples, without the preference term, raises EX over SFT at the same settings | After 4 rounds, from the same FedAvg SFT round 2 adapter and at the preference-round settings: `rft` (NLL on the correct side of the method's pairs) against `fedavgp` (SFT on gold SQL): BIRD dev 45.24 against 43.09, +2.15 (93 against 60, p 0.0095); Spider test 76.94 against 75.08, +1.86 (109 against 69, p 0.0034). Execution errors: BIRD 228 and 228; Spider 175 and 126. After 3 rounds: BIRD +1.23 (67 against 48, p 0.093), Spider +0.42 (68 against 59, p 0.48) (`generated/results.md`, sections 5 and 12; counts and p computed 2026-12-11 from the committed predictions, notes only) | Seed 0, main partitions, after 4 rounds; the paper reads it as an observed difference (no test printed). The step changes the training target (the model's own correct samples of the questions with both labels, M per question, instead of gold SQL of every question), so it is stated as that step of the ladder, not as an effect of execution labels in isolation. At 3 rounds the two are not separated on either benchmark. On BIRD dev the step leaves execution errors where they are (228, 228); on Spider test it already lowers them (175 to 126), so "execution errors drop only with the preference term" is a BIRD dev statement | 4.7.1 (middle step: +2.15 on BIRD dev; Spider test and the execution errors in words). Table 7 (the ladder rows with their execution errors) |
| B4 | The preference term removes execution errors that training on the correct samples alone leaves | BIRD at 4 rounds without it 45.24, 3.52 below; execution errors 228 against 128; incorrect results 612 against 658, more with the method. At 3 rounds: BIRD 248 against 102 errors, Spider 153 against 99. Spider at 4 rounds without it 76.94, 1.26 below (67/94, p 0.04, notes only); execution errors 126 against 84, incorrect results 369 against 384 | The error counts carry the claim, on both benchmarks; after 4 rounds EX is 3.52 (BIRD) and 1.26 (Spider) lower without the term. The paper says nothing on incorrect results and makes no claim that they fall. On Spider the middle step of the ladder already lowers execution errors (175 to 126, B11), so the reading "bringing in rejected samples through the preference term is what lowers execution errors" (4.8.1) holds for BIRD dev; on Spider test the term lowers them further. 4.8.1 is an interpretation and is stated as one | 4.7.1 (last step: +3.52 on BIRD dev; execution errors fall at both steps on Spider test and only at this step on BIRD dev, in words); 4.8.1 (interpretation). Table 7 (the execution-error column of the ladder rows). 3-round counts: not in the paper (`generated/results.md`, section 5) |
| B1 | Pairs and reference renewed each round beat those of the first preference round on BIRD dev | BIRD at 4 rounds 46.15, 2.61 below the method. Spider 78.02 against 78.20 | Larger on BIRD (2.61) than on Spider (78.20 against 78.02, 0.18); a gain on both. Not shown to be essential | 4.7.2 (renewal adds 2.61 on BIRD dev with or without the NLL term; on Spider test 3.54 alone and 0.18 on top of the NLL term); 4.8.3 (interpretation). Table 7, row with fixed pairs and reference |
| B3 | Without the NLL term EX is lower on both benchmarks; on Spider the first preference round without it falls below its start | Spider at 3 rounds 73.59, 3.87 below the method and below its start (74.10); with the pairs and reference of the first round at 4 rounds the term adds 4.71 on Spider and 0.65 on BIRD. BIRD at 3 rounds 1.24 below, and above its start by 2.28. At 4 rounds with renewed pairs and reference, without the term: Spider 76.85, 1.35 below (51/80, p 0.014, notes only); BIRD 48.11, 0.65 below (55/65, p 0.41, notes only) | Stated as the observed differences, as an ablation table reads; no test is printed for ablation rows. The fall below the start holds on Spider only. The Discussion does not compare the size of this effect with other papers | 4.7.2 (0.65 on BIRD with renewed or fixed pairs; on Spider test 4.71 alone and 1.35 on top of renewal). The fall on Spider is visible in Fig. 3 (FedDPO's first preference round is the method without the NLL term after 3 rounds), with no sentence. Table 7. The 3-round values: extended results, "Results by round, ablations, and test-suite analysis" |
| B10 | The gap to FedDPO is the NLL term and the renewal: on BIRD dev the two add up, on Spider test either one closes most of it | EX after 4 rounds, the four combinations. BIRD dev: FedDPO 45.50, NLL term alone (fixed pairs and reference) 46.15, renewal alone (no NLL term) 48.11, the method 48.76; the renewal adds 2.61 with and without the NLL term (`\gap{bird}{k2}{4}{fixed}{4}`, `\gap{bird}{feddpo}{4}{nonll}{4}`), the NLL term 0.65 with and without the renewal, and 2.61 + 0.65 is the 3.26 to FedDPO. Spider test: FedDPO 73.31, NLL term alone 78.02, renewal alone 76.85, the method 78.20; of the 4.89 to FedDPO the NLL term alone closes 4.71 (`\gap{spider}{feddpo}{4}{fixed}{4}`) and the renewal alone 3.54 (`\gap{spider}{feddpo}{4}{nonll}{4}`). Syntax errors follow the same pattern (C8) | Seed 0, the main setups; ablation rows carry no test in the paper (notes only: the renewal without the NLL term 109/69, p 0.0033 on BIRD dev and 162/86, p 1.6e-6 on Spider test; the NLL term at fixed pairs 83/73, p 0.47 and 154/53, p 1.3e-12). This is how the Spider rows are read: with the NLL term the renewal adds 0.18 there (B1), without it 3.54. No claim that the two interact in general, and none that either alone is enough on BIRD dev | 4.7.2 (both benchmarks: on BIRD dev the two gains add up; on Spider test either one alone closes most of the gap), Table 7 |
| B5 | At 5 clients and 4 total rounds, warm-up raises EX on both benchmarks (more on BIRD dev) and Spider TS | Main partitions (5 clients, alpha 0.1), seed 0. Without warm-up (`k0`, every round a preference round from the pretrained model) after 4 rounds: BIRD dev 45.70 against 48.76, 3.06 lower (89 against 136, p 0.0021, notes only); TS lower by 3.20, 4.16 and 5.11 on Spider dev, Syn and Realistic; the gap between EX and TS is larger without warm-up on all three (10.06, 10.74, 14.17 against 7.25, 7.45, 8.27). EX is higher without warm-up on Realistic (71.26 against 70.47). Spider test EX 78.02, 78.20 and 77.97 with 0, 2 and 3 warm-up rounds. After 3 rounds BIRD dev 45.31 against 46.22 (122 against 136, p 0.42; notes only). Why warm-up rounds precede the preference rounds: from the pretrained model 4,035 BIRD train questions have samples but no correct one, after 2 warm-up rounds 2,698 (`\fact{warmup.bird.*}`; Spider 1,016 and 557). Without warm-up the method is still above FedAvg SFT after 4 rounds: +3.13 on BIRD dev (163 against 115, p 0.0047) and +3.31 on Spider test (178 against 107, p 3.1e-5) (`generated/results.md`, section 13) | Equal total rounds; one seed and one partition for the line without warm-up; measured at 5 clients only (nothing above 5 clients; one warm-up round not run on BIRD; three warm-up rounds run on Spider only). Warm-up raises EX at both round counts on BIRD dev (3.06 at 4 rounds, 0.91 at 3) and by 0.18 on Spider test (78.20 against 78.02); each gain is stated by its size. Never that the method needs warm-up to beat FedAvg SFT (it is above FedAvg SFT without it), nor that warm-up is required in general: the design reason is the count of questions with a correct sample, which 3.3.2 gives in words. Realistic shows the largest TS difference alongside higher EX without warm-up; the TS reading is an interpretation (4.8.3) | 3.3.2 (the reason, in words: a pair needs a correct sample; the counts 4,035 and 2,698 are in the extended results, "Execution labels and time limits", table of labels); 4.7.2 (warm-up raises EX by 3.06 on BIRD dev and 0.18 on Spider test, and Spider TS, at equal rounds); 4.8.3 (interpretation). Table 7, row without warm-up (3.06 on BIRD dev); Table 3, row without warm-up (TS). 3 warm-up rounds: extended results, "Results by round, ablations, and test-suite analysis" (table of warm-up schedules) |
| B7 | Preference rounds run at one site on the pooled data, from the same federated warm-up, are level with the federated preference rounds | `pooled`: both preference rounds at one site on the pooled data of the five clients, starting from FedAvg SFT round 2. Spider test after 4 rounds: 78.95 at one site against 78.20 federated (97 against 81, p 0.26, notes only). BIRD dev after the first preference round (round 3): 45.89 at one site against 46.22 federated (90 against 95, p 0.77, computed 2026-12-11; arm `fedpref_bird_pooled_sftr2_p2_dpo_ddl_r1_vllm_inproc`, `fedicl-sql/experiments/eval_arms/results/eval_arms__s0__20261211T032743__7e95e7b8944a__d44d1dc0059747798fdaa42319ee87c7/`); after 4 rounds (Table 7): 48.11 at one site against 48.76 federated (101 against 111, p 0.54, computed 2026-12-11; arm `fedpref_bird_pooled_sftr2_p2_dpo_ddl_r2_vllm_inproc`, `fedicl-sql` `6dfcf1ad`); execution errors 196 at one site against 128 federated | The warm-up is federated in both rows: the comparison pools the preference rounds only. It does not measure what the federation costs the whole method: the method trained at one site from the start (centralized SFT, then pooled preference rounds) is not run (owner, 2026-12-11); the text never says that the federation costs the whole method nothing. 5 clients, all taking part. Spider: 0.75 points, BIRD: 0.65 points, one seed, in opposite directions; the BIRD round-3 value is notes only (Table 7 reports after 4 rounds) | Abstract (in words: nearly the same EX on both benchmarks, from the same federated warm-up); 4.7.3 (within 0.75 on Spider test, one site higher, and 0.65 on BIRD dev, federated higher); 4.8.2 (one clause: the proximity to preference training at one site on both benchmarks). Table 7, row of preference rounds at one site |
| B6 | EX changes little under alternative aggregation weights after one preference round | Re-averaging the same client adapters of the first preference round with weights by question count or equal weights instead of pair counts changes EX by at most 0.20 points on BIRD dev and 0.52 on Spider test (`\fact{weights.*.ex_max}`) | The same client adapters, averaged again after the first preference round only; no EX gain is claimed for the weights. With FedProx SFT 0.19 above FedAvg SFT, this is why the paper states no gap about naive aggregation (`OUTLINE.md`, section 7) | 4.7.3 (less than one point on either benchmark, after the first preference round), Table 7 (0.20 and 0.52). Table of weights: extended results, "Labels at each client" (table of aggregation weights) |
| B2 | The second preference round adds | BIRD +2.54; Spider +0.74 | BIRD only | Not stated in words; visible in Fig. 3. Values: extended results, "Results by round, ablations, and test-suite analysis" |
| B8 | Gold SQL as the correct side for questions without a correct sample lowers EX | BIRD, no warm-up, one preference round on the same samples and labels, 2 pairs of the gold SQL with an incorrect sample for each of the 4,035 questions without a correct sample: 39.24 against 41.85, `\gap{bird}{k0}{1}{k0gold}{1}` 2.61 lower; execution errors 219 to 105, incorrect results 673 to 827 | BIRD, one round from the pretrained model. Read with B5: warm-up rounds are how the method gives these questions a correct sample. No claim on gold pairs after warm-up | Not stated in the paper. Extended results, "Results by round, ablations, and test-suite analysis" (table of warm-up schedules and pairing rules) |

### Claims no step of the outline uses

C2, C5, C7, C6, B2, B8: kept for a reviewer and for the extended results.

### Waiting (no committed number; no claim until the row is in)

| Row | Float | Task (queue line) |
|---|---|---|
| R14 | Table 4, row of the 10-client partition with 5 clients per round (4.6.2.1, 4.6.2.2) | `bird_a05k10part5_sft/*`, `bird_a05k10part5_k2/*` |
| R15 | Table 7, row of the BIRD clients running the preference rounds alone from their local SFT (4.7.3) | `bird_local_k2/*` |

R16 (20 clients) is parked. The 69-client pilot is a diagnostic.
R15 compares end-to-end training in isolation against collaboration across both stages.

## 4. Limits that hold everywhere

1. The label needs the gold SQL. The method is not unlabeled or
   self-supervised training, and execution alone does not show that a
   query is right.
2. The two main BIRD rows (FedAvg SFT, the method) have three training
   seeds (0, 1, 2); every other row one (seed 0). Differences in points;
   the tests are in the extended results ("Statistical tests and the
   gain by database").
3. BIRD results use BIRD dev. Training and evaluation databases are
   disjoint within each benchmark. Warm-up length was chosen on Spider
   dev and Spider test was inspected during development. Distinguish
   unseen databases from an untouched test estimate.
4. The warm-up's EX gain on Spider test is stated by its size (0.18)
   beside its TS gains, never as the larger effect; no EX gain is
   claimed for the warm-up rounds on BIRD dev outside 4 total rounds at
   5 clients, and none for the weights of the average.
5. The first contribution is "to our knowledge" and scoped to federated
   Text-to-SQL methods. Zhang et al. (federated semantic parsing) train
   with SFT; federated DPO (OpenFedLLM) uses fixed preference datasets;
   PubSwap and Fed-GRPO use verifiable rewards for math, medical and code
   tasks; FedAgent (rollouts of the current policy in each client's
   environment, GRPO or PPO) and Fed-SE (likelihood on the client's own
   successful trajectories) are federated work on agent tasks, neither on
   Text-to-SQL nor on preference pairs (fact rows AH, AI); CodeLutra runs
   the sample, label and DPO plus likelihood loop at one site, and PLUM
   builds execution-labeled pairs for code from the policy's own samples
   (fact row AJ). CodeLutra's places are in `AGENTS.md`, Writing (2.4.3,
   and the citation at 1.5, 1.6 and 3.7.2).
6. Privacy is that data stay at the client. No claim about differential
   privacy or about what an adapter reveals.
7. No state-of-the-art claim. Every comparison is inside one setup: the
   same model, prompt, decoding and rounds.
8. "Federated Text-to-SQL" means federated training of the model, said
   once in the Introduction (1.2).
9. The method builds two pairs per question. The paper gives M and the
   other preference-round values (N, temperature and token limit in
   3.4.1; T, T_w, N, M and one local epoch in 3.2.1; beta and lambda in
   3.7.2; learning rate, pairs per update, weight decay and schedule in
   4.3.2) as its own values and names no source and no reason. Seven of
   them were taken from CodeLutra (checked against its Table 5 on
   2026-12-09; the record is in `REBUTTAL_NOTES.md`); LoRA rank (16
   against its 8) and the length normalization of the NLL term differ
   from it. No claim on other numbers of pairs.
10. LoRA's part is stated as adapter against full model in trained
    parameters and upload bytes only (E1). No sentence says that LoRA
    reduces training time or memory (owner, 2026-12-11).

## 5. Scope, limitations and extensions (5.2, 5.3)

1. The method needs a gold SQL query for each training question and
   databases on which the client can execute queries.
2. The benchmarks are SQLite databases with English questions; a label,
   like EX, compares results on one database, so a pair can be noisy
   when an incorrect query matches the gold result.
3. The federations measured have at most ten clients, all of which take
   part in every round. After R14: at most 10 clients and
   partial participation at one rate (5 of 10 clients a round).
4. Generating and executing candidates adds computation at the clients:
   one clause in 5.2, no number (E2 owns the numbers).
5. Privacy is data isolation; adapter updates can leak information and
   the paper uses no differential privacy.
6. Extensions (5.3), none of them run: differential privacy for adapter
   uploads; more clients and a lower participation rate; weighting by
   each client's preference pairs; federated reinforcement learning with
   execution rewards (the federated GRPO baseline dropped on 2026-12-10
   is not named); personalized federated preference optimization;
   continual adaptation as databases change; labels on several versions
   of the local database, on the principle of test-suite evaluation.

Notes only, ready for a reviewer: one training run per model and one
draw of each partition; McNemar covers the evaluation questions, not
training runs; what an adapter or a pair count reveals; model sizes of
0.5B to 1.5B.
