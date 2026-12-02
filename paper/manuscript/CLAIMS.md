# FedExec-SQL: what the paper claims

Each claim, the evidence behind it and the strongest wording it carries
(Ceiling). A sentence of the paper states a claim at that strength, in
its own words, not above it. Values are those of `generated/numbers.md`
(one training seed) and print through their macros; the facts behind a
claim are in `checks/NN_checks.md`. This file is corrected when a value
changes or a truer or better wording exists. Section and float numbers
are those of `OUTLINE.md` (version 2). Rebuilt on 2026-12-03 from the
earlier version (commit `a314656`), which also holds the history of each
row.

Shared rules: the paper states differences in points and prints no p
and no significance word in a result table or in the text; the exact
McNemar tests of the headline comparisons (the method after 4 rounds
against FedAvg SFT, FedDPO, centralized SFT and FedProx SFT, and the two
other models against FedAvg SFT), Holm-corrected over their one table,
are Table S5, and one sentence of Section 6.1 points to it. "Notes only"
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
   adapter and its pair count (Section 4). It does not claim the
   renewal of pairs and reference as a design of its own.
3. The evidence: above FedAvg SFT, FedDPO and centralized SFT on BIRD
   dev and Spider test at the same number of rounds; the gain over
   FedAvg SFT holds under test-suite accuracy on Spider dev; the
   contribution of each component; the cost to a client (Section 6).
   The code, the client splits and the predictions of every row are
   released.

## 3. Claims

### A. Effectiveness (RQ1; Section 6.1, Table 2, Fig. 3)

| # | Claim | Evidence | Ceiling |
|---|---|---|---|
| A1 | Above FedAvg SFT at 4 rounds | BIRD dev 48.76 against 42.57, `\gap{bird}{fedavg}{4}{k2}{4}` 6.19; Spider test 78.20 against 74.71, 3.49 | "above FedAvg SFT at the same number of rounds on both benchmarks"; the BIRD gain is the headline number |
| A2 | More FedAvg SFT rounds do not reach it | FedAvg SFT by round: BIRD 38.85, 42.70, 43.68, 42.57; Spider 72.43, 74.10, 74.71, 74.71, 73.92 (round 5). The method is 5.08 above the best BIRD round and 4.28 above Spider round 5 (Table S4) | "FedAvg SFT does not improve after its third round on either benchmark". Never "degrades" or "has converged" |
| A3 | The gain is on every difficulty level | BIRD simple, moderate, challenging 56.00, 39.66, 31.72 against 51.35, 29.96, 26.90; Spider easy to extra 91.91, 81.91, 71.06, 60.50 against 90.64, 78.18, 66.74, 55.74 | "higher on every level; largest on the moderate questions of BIRD and the extra-hard of Spider"; no test per level |
| A4 | One preference round adds more than a further SFT round | From FedAvg SFT round 2: BIRD +3.52 against +0.98; Spider +3.36 against +0.61 | in points (Fig. 3) |
| A5 | Above centralized SFT on the pooled data of the clients | BIRD 48.76 against 43.29 (3 epochs), 5.47; Spider 78.20 against 75.03, 3.17. Centralized SFT is 0.72 (BIRD) and 0.32 (Spider) above FedAvg SFT | "above SFT on the pooled data of the clients". It reads as: execution labels at the clients give more than pooling their gold SQL. Never "federated training beats centralized training" in general (B7 is the method at one site) |
| A6 | Above FedDPO and FedProx SFT | FedDPO at 4 rounds: BIRD 45.50, 3.26 below the method; Spider 73.31, 4.89 below. FedDPO against FedAvg SFT: BIRD +2.93 EX (TS +0.91, notes only), Spider -1.40. FedProx SFT (mu 0.01) on BIRD: 42.76, 6.00 below the method, level with FedAvg SFT | "above FedDPO on both benchmarks"; FedDPO is named with its pairs (the method's first execution-labeled pairs) where it is defined and first compared. Never "FedDPO is above FedAvg SFT" alone |
| A7 | No client reaches FedAvg SFT alone | Local SFT on BIRD dev, 3 epochs at each client: 34.81, 37.68, 38.98, 34.16, 39.50, against FedAvg SFT 42.57 | "SFT at any single client is below FedAvg SFT" (Table 2); on BIRD only |
| C1 | Execution errors fall by about half | At 4 rounds, FedAvg SFT against the method: BIRD 268 against 128; Spider 173 against 84 | "about half as many execution errors", in counts |
| C2 | Incorrect results do not fall | BIRD 613 against 658; Spider 370 against 384 | Section 6.1 only, with Fig. 4. Never "fewer incorrect results" |
| C5 | Where the removed errors go | Of the execution errors of FedAvg SFT: BIRD 75 correct, 107 incorrect result, 86 stay; Spider 67, 51, 55 | counts, no causal word |
| C6 | The labels improve at every client | From the samples of the first to those of the second preference round, the share of correct samples rises at each client by 18.0 to 22.9 points on BIRD and 10.5 to 13.8 on Spider; execution errors fall by 23.5 to 29.4 and 7.5 to 12.3 (Table S6). Without the preference term (BIRD): correct +8.8 to +9.9 | "at every client", as a measure of the labeling step, not as EX |
| C7 | What execution can label differs by client | Spider client 4: 1,648 of 3,479 training questions on databases without rows; 1,178 of its questions yield pairs. Client 3: 111 such questions; the others none; BIRD none | counts and their meaning: a client contributes pairs where execution informs, and its pair count weights it |
| D4 | The gain holds on Spider dev and its variants, under EX and TS | EX gain at 4 rounds: dev +2.51, Syn +3.87, Realistic +2.75, DK +3.92. TS gain: dev +2.42, Syn +3.67, Realistic +3.34 (Table 5) | "above FedAvg SFT on all four sets and under both metrics". Never "robust": both models lose about 15 points from Spider dev to Spider-Syn |

### B. Components (RQ3; Section 6.3, Tables 3 and 5)

| # | Claim | Evidence | Ceiling |
|---|---|---|---|
| B1 | Pairs and reference renewed each round beat those of the first preference round | BIRD at 4 rounds 46.15, 2.61 below the method. Spider 78.02 against 78.20 | stated for BIRD; never "on both benchmarks", never "essential" |
| B2 | The second preference round adds | BIRD +2.54; Spider +0.74 (Table S4) | stated for BIRD |
| B3 | Without the NLL term the preference round lowers accuracy on Spider | Spider at 3 rounds 73.59, 3.87 below the method and below its start (74.10); with the pairs and reference of the first round at 4 rounds the term adds 4.71 on Spider and 0.65 on BIRD. BIRD at 3 rounds 1.24 below, and above its start by 2.28 | Spider stated; on BIRD the effect is not separated. Never "needed on both benchmarks" |
| B4 | The preference term removes execution errors that training on the correct samples alone leaves | BIRD at 4 rounds without it 45.24, 3.52 below; that row is itself 2.67 above FedAvg SFT; execution errors 228 against 128; incorrect results 612 against 658, more with the method. At 3 rounds: BIRD 248 against 102 errors, Spider 153 against 99 | the error counts carry the claim; at 4 rounds on BIRD "3.52 lower without it"; the incorrect results stand beside the error counts |
| B5 | Without the warm-up rounds the method is lower after 4 rounds | BIRD dev EX 45.70, 3.06 below. TS on Spider dev, Syn, Realistic 3.20, 4.16, 5.11 below (Table 5), where EX is level (Spider test 78.02, 78.20, 77.97 with 0, 2, 3 warm-up rounds). Spider-DK EX is higher without them (67.10 against 63.55). Notes only: BIRD at 3 rounds 0.91 below | "3.06 EX points lower on BIRD dev and 3.20 TS points lower on Spider dev", always after 4 rounds; no EX claim on Spider. Never from rows of unequal total rounds, never "at every round" |
| B6 | The weights of the server average do not matter | Weights by questions or equal instead of by pairs move EX after one preference round by at most 0.20 on BIRD and 0.52 on Spider | one sentence, in points |
| B7 | Aggregation loses little against the preference rounds at one site | Spider test 78.95 at one site against 78.20 federated (97 questions against 81) | "close to the preference rounds run at one site on Spider test"; never "equal" or "matches"; no reading beyond Spider test |
| B9 | The training settings of the preference rounds do not account for the gain | FedAvg SFT at those settings: BIRD 43.16 and 43.09 at 3 and 4 rounds, the method 3.06 and 5.67 above; Spider 75.45 and 75.08, the method 2.01 and 3.12 above | "the settings do not account for the gain", with Table 3 |

Notes only: pairs of the gold SQL with an incorrect sample for
questions without a correct sample lower EX (BIRD, from the pretrained
model, one round: 39.24 against 41.85). The generated suite of BIRD dev:
the method 41.59 TS against FedAvg SFT 36.70 (4.89), and without warm-up
rounds 37.87 (3.72 below the method). Correct predictions on other
tables or columns than the gold SQL: BIRD 191 against 136 under EX.

### D. Partitions and models (RQ2; Section 6.2, Table 4)

| # | Claim | Evidence | Ceiling |
|---|---|---|---|
| D1 | A smaller model | Qwen2.5-Coder-0.5B on Spider test: 66.19 against 64.09, +2.10 | "also above FedAvg SFT"; no claim on how the gain scales |
| D2 | A model of another family | DeepSeek-Coder-1.3B on Spider test: 76.20 against 70.80, +5.40 | "also above FedAvg SFT with a model of another family" |
| D3 | Other partitions of BIRD train | IID over databases: 48.37 against 42.50, +5.87 on BIRD dev. Alpha 0.5 with 5 and with 10 clients: waits | stated for each partition with a committed row |

### E. Cost (RQ4; Section 6.4, Table 6)

| # | Claim | Evidence | Ceiling |
|---|---|---|---|
| E1 | No added communication | the same adapter in both kinds of round, 73.9 MB per client per round; samples, labels and pairs stay at the client. The adapter against the full model: to add as a `\fact` from the parameter counts | "communication per round is that of FedAvg SFT" |
| E2 | The cost is client computation | Five clients of a round on one RTX A5000. GPU time (sampling and training): an SFT round 173 min on BIRD, 124 on Spider; preference rounds 310 and 223 on BIRD (1.8 and 1.3 times), 201 and 106 on Spider (1.6 and 0.9). Over 4 rounds 879 against 692 GPU minutes on BIRD (+27%), 555 against 496 on Spider (+12%). Labeling on 16 CPU threads: 159 and 168 min on BIRD, 3 and 3 on Spider. Pairs: BIRD 11,754 then 7,066; Spider 8,026 then 3,354 | GPU time and label time stated apart, never added and never called "client time"; the times are five clients one after another on one card, not the wall-clock time of a federation |

## 4. Wording that holds everywhere

1. The label needs the gold SQL. Never "without gold SQL",
   "unlabeled", "self-supervised", or "execution shows whether an
   answer is right".
2. One training seed; differences in points; the tests in Table S5.
3. BIRD numbers are on BIRD dev; no number is called held-out.
4. No EX gain is claimed for the warm-up rounds on Spider, and none for
   the weights of the average.
5. "To our knowledge" on the first contribution, scoped to federated
   training for Text-to-SQL. Zhang et al. (federated semantic parsing)
   train with SFT; federated DPO (OpenFedLLM) uses fixed preference
   datasets; PubSwap and Fed-GRPO use verifiable rewards for math,
   medical and code tasks; CodeLutra runs the sample, label and DPO plus
   likelihood loop at one site. CodeLutra's places are in `AGENTS.md`,
   Writing.
6. Privacy is that data stay at the client. No claim about differential
   privacy or about what an adapter reveals.
7. No "state of the art". Every comparison is inside one setup: the same
   model, prompt, decoding and rounds.
8. "Federated Text-to-SQL" means federated training of the model, said
   once in the introduction.
9. The method builds two pairs per question; the reason, given in
   Section 4.5, is that the number of pairs sets the length of local
   training. No claim on other numbers of pairs. Section 4.1 states the
   share of BIRD questions that yield pairs in the first preference
   round (62.3%).

## 5. Scope and future work (Discussion, one paragraph)

1. The method needs a gold SQL query for each training question and
   databases on which the client can execute queries.
2. The benchmarks are SQLite databases with English questions; a label,
   like EX, compares results on one database.
3. The federations studied have at most ten clients, all of which take
   part in every round; partial participation is future work.
4. Privacy is data isolation; differential privacy for the uploaded
   adapters is future work.

Notes only, ready for a reviewer: one training run per model and one
draw of each partition; McNemar covers the evaluation questions, not
training runs; what an adapter or a pair count reveals; model sizes of
0.5B to 1.5B.

## 6. Lab words

The paper never uses these; `TERMS.md` holds the paper's terms.

| Lab word | Paper |
|---|---|
| student, base student | the model, the pretrained model |
| small model | small language model (SLM), with its parameter count at first use |
| right, wrong, wrong result | correct, incorrect, incorrect result |
| DPO round, DPO + NLL round | preference round |
| k2, FedPref | `\method` |
| fedavg, bird_sft | FedAvg SFT |
| SFT stage, k | warm-up rounds |
| err, wr | execution error, incorrect result |
| I1 | on-policy pairs |
| RFT | the method without the preference term |
| arm, line | a row of a table |
