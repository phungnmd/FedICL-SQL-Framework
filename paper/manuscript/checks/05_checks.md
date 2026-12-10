# Checks: Section 6, Results, Tables 2 to 6, Fig. 3

What stays true whatever the draft says: facts and the bounds of claims.
It is read before the section is written and when it is checked; remarks
on the wording of a draft are not kept here.

Section numbers are those of the present paper (6.1 RQ1, 6.2 RQ2, 6.3 RQ3, 6.4 RQ4; `OUTLINE.md`, section 1). Paragraph ids (`%% P 6.3.4`) are comment markers in the `.tex`, not headings: Section 6 has no sub-subsections.

## 1. Facts about our work

- BIRD dev, execution errors by round of the method: they rise in the second preference round (102 to 128). The transition from round 3 to round 4 (of 723 incorrect results, 56 become correct and 54 become execution errors) is not a macro.
- C3 (the form of correct predictions) is not in the paper; its counts stay among the notes of `CLAIMS.md`.
- Cost and the comparison beyond equal rounds (owner, 2026-11-27; `CLAIMS.md`, E2). The rows of the paper are compared at equal rounds. Table 7 prints the mean GPU minutes of one client over 4 rounds (sampling and training) and, apart, the mean labeling minutes (elapsed time on 16 CPU threads); no figure adds them, and none is called "client time". GPU time of a preference round against an SFT round (five clients, notes and extended results): 1.8 and 1.3 on BIRD (310 and 223 against 173 min), 1.6 and 0.9 on Spider (201 and 106 against 124), `\fact{cost.<set>.pref<r>.gpu_min}` and `.gpu_ratio`. Label step: 159 and 168 min on BIRD, 3 and 3 on Spider. Over four rounds: BIRD 879 GPU min against 692, Spider 555 against 496. A baseline with more GPU time than the method: on Spider run (5 SFT rounds take 620 min; 78.20 against 73.92), stated in 6.4 (P 6.4.2) without the minutes; on BIRD 5 SFT rounds would take 865 min, and 4 are run.
- Cost: as in `01_checks.md`.
- "No training" is the pretrained model; 5.3 (P 5.3.1) says so. The tables of Section 6 print differences in points and no p; the tests of the headline comparisons are in the extended results ("Statistical tests and the gain by database"), and 5.4 (P 5.4.2) defines them (`CLAIMS.md`, shared rules).
- Local SFT and FedProx SFT run on BIRD only. Training seeds 1 and 2 of FedAvg SFT and the method on BIRD are committed; Table 2 prints the two rows "mean of 3 seeds" (EX as mean ± sample standard deviation), and 6.1 (P 6.1.1) gives the mean gain 5.02, the range 4.18 to 6.19 and the two standard deviations.
- Each paragraph of Section 6 leads with the finding that supports the method; a non-significant side result, a caveat or a list of non-significant differences that a table shows is printed only where a claim would be false or mislead without it (owner, 2026-11-28). A finding that holds on one benchmark is stated for that benchmark. Incorrect results (C2) are not stated. The per-client result (C6) is one sentence in 6.2 (P 6.2.1 6.2.2), on the clients' training questions, with no number and no table (owner accepted this exception); the table by client is in the extended results ("Labels at each client", `sections/S10_clients.tex`, label `sup:clients`, `generated/tab_clients`).
- A5 is a headline claim on both benchmarks (centralized SFT: BIRD 43.29, Spider 75.03, both committed); 6.1 (P 6.1.2) gives 5.47 and 3.17 and says both are significant. C7 is not in the paper (at Spider client 4, 1,648 of 3,479 questions on databases without rows, 1,098 of its 2,276 mixed questions give no pair, 1,178 yield pairs; client 3 has 111; the other 3 clients and every BIRD client none; extended results, "Labels at each client"). B7 is the row "Preference rounds at one site" of Table 6 (Spider only), stated in 6.3 (P 6.3.5) and not read in Section 7.
- No p in the text or the tables of Section 6. The word "significant" is used only for the tested comparisons: 6.1 (P 6.1.1: FedAvg SFT and FedDPO on both benchmarks, FedProx SFT on BIRD dev, FedAvg SFT at each BIRD dev training seed; P 6.1.2: centralized SFT on both) and 6.2 (P 6.2.3: the two other base models).
- Two numbers stated in Section 6 have no table (owner accepted both): the per-client sentence of 6.2 and the execution errors of the row "No preference term" in 6.3 (P 6.3.3: 228 to 128 on BIRD dev, 126 to 84 on Spider test).

For the ablation study (6.3):

- Table 6 (`generated/tab_ablation`): one panel with BIRD dev and Spider test as column pairs (EX, Δ), the first row FedAvg SFT after 2 rounds (BIRD 42.70, Spider 74.10), then the block "4 rounds"; Δ is the row minus the method after 4 rounds. Rows: the method, FedAvg SFT, FedAvg SFT at the preference-round settings, FedDPO, fixed pairs and reference, no NLL term, no preference term, preference rounds at one site (Spider only), no warm-up rounds. An empty cell marks a row not run on that benchmark. The rows after 3 rounds are in the extended results (ablation after 3 rounds); there "No NLL term" on Spider (73.59) is below its starting point (74.10), the same model as FedDPO after its first preference round, whose fall 6.1 (P 6.1.1) states with Fig. 3.
- Questions without a correct sample on Spider, on databases with rows: 1,016, 557 and 470 with 0, 2 and 3 warm-up rounds (the raw counts of the round records, 1,074, 573 and 483, include questions on databases without rows). BIRD: 4,035 and 2,698.
- Without the preference term (the NLL term alone on correct samples): at 3 rounds the round still ends above the model before it (44.39 against 42.70 on BIRD dev; 75.87 against 74.10 on Spider test), and its EX difference from the round with both terms is not significant after correction on either dataset (notes). After 4 rounds 6.3 (P 6.3.3) states the EX gains of the preference term (3.52, 1.26) and the execution errors as counts, without a test (owner, 2026-11-28). No ranking by "lies between" without a test.
- Warm-up rounds (B5): at 4 rounds on BIRD dev 45.70 without them, 3.06 below the method; on Spider test 78.02, 78.20 and 77.97 for 0, 2 and 3 warm-up rounds (3 warm-up rounds in the extended results only). The method at 4 rounds against the variant without warm-up at 2 rounds is a comparison of unequal total rounds and is not printed. On Spider what differs is TS (Table 5), the gap between EX and TS (larger without warm-up on all three sets, 6.3, P 6.3.2) and the number of questions without a correct sample.
- B8 (the gold SQL query as the correct side), B6 (the variants of the server average) and D5 (agreement of client updates) are not in the paper; they are in the extended results. B7 is stated in 6.3 (P 6.3.5).
- Not run: 3 warm-up rounds on BIRD dev. No row waits (`generated/missing.txt`: none).

## 2. Facts about cited papers

None beyond the baselines' sources in Section 5.

Section 6 quotes no number of another paper: the published results on a likelihood term beside the DPO term are in `02_checks.md`, and the paper prints none of them.

## 3. Claims: strength, scope, what waits

- A1: above FedAvg SFT at the same number of rounds on both datasets, in points; the headline is BIRD dev, as the mean over three seeds (5.02) in the abstract, Section 1 and Section 8, and at seed 0 (6.19) beside it in 6.1.
- A2: FedAvg SFT does not improve after round 3 (6.1, P 6.1.3, Fig. 3; values by round in the extended results). Not "degrades" and not "has converged".
- A5: above centralized SFT on both benchmarks.
- No row waits; every number of Section 6 is committed.

For the ablation study (6.3):

- Pairs and reference renewed against those of the first preference round (B1): 2.61 points on BIRD dev; level on Spider test (78.20 against 78.02).
- The preference term over training on correct samples (B4): at 4 rounds on BIRD dev 3.52 points and execution errors 228 against 128; on Spider test 1.26 points and 126 against 84; at 3 rounds 1.83 (BIRD) and 1.59 (Spider), notes only.
- The control (B9): the method is 3.06 and 5.67 points above it on BIRD dev at 3 and 4 rounds, 2.01 and 3.12 on Spider test; the paper states the 4-round values (6.3, P 6.3.1).

## 4. What the section carries for other sections

- The execution errors of every main row are the last column of Table 2; 6.1 (P 6.1.4) states the halving against FedAvg SFT, without a test (owner, 2026-11-28). Incorrect results are not reported. Section 7 (P 7.1) reads the fall in execution errors with the preference term.
- Sections 2 to 4 hold no pointer to the ablation; 5.1 (RQ3) points to `sec:ablation`.

## 5. Labels, floats and formulas

Other sections and the generated tables refer to these labels. `make inventory` lists the macros and
citation keys by section.

### `sections/06_results.tex`

Headings and labels:

- `\section{Results}` `sec:results`
- 6.1 "Execution accuracy and execution errors (RQ1)" `sec:main`; 6.2 "Client heterogeneity and extent of gains (RQ2)" `sec:breadth`; 6.3 "Component analysis (RQ3)" `sec:ablation`; 6.4 "Communication and computation cost (RQ4)" `sec:cost`

Floats, in the order of first mention:

- table `tab:main`, from `generated/tab_main` (Table 2: EX overall and by difficulty, Δ against FedAvg SFT, execution errors; BIRD dev block with the rows at seed 0 and two rows "mean of 3 seeds"; Spider test block)
- figure `fig:rounds`, `figures/fig_rounds.pdf` (Fig. 3)
- table `tab:federated` with `tab:models`, from `generated/tab_federated` and `generated/tab_models` (Table 3: partitions of BIRD train left, base models on Spider test right)
- table `tab:robust`, from `generated/tab_robust` (Table 5: Spider dev, Spider-Syn, Spider-Realistic, EX and TS, a bottom row of differences against FedAvg SFT)
- table `tab:ablation`, from `generated/tab_ablation` (Table 6)
- table `tab:cost`, from `generated/tab_cost` (Table 7)

In the extended results (`extended.tex`, not part of the submission): section "Results by round, ablations, and test-suite analysis" (`sections/S8_rounds.tex`, `sup:rounds`) holds `tab:rounds`, the incorrect predictions by round (`figures/fig_errors_rounds.pdf`, `fig:errors-rounds`), `tab:causes`, `tab:ablation-earlier` and `tab:schedules`; "Statistical tests and the gain by database" (`sections/S11_tests.tex`, `sup:tests`) holds `tab:tests` and `tab:seeds`; "Labels at each client" (`sections/S10_clients.tex`, `sup:clients`) holds `tab:clients`, `tab:weights` and `tab:agreement`; "Execution labels and time limits" (`sections/S7_labeling.tex`, `sup:labeling`) holds `tab:labels` and `tab:cost-rounds`.
