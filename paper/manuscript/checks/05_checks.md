# Checks: Section 5, Results and analysis, Tables 3 to 8

What stays true whatever the draft says: facts and the bounds of claims.
It is read before the section is written and when it is checked; remarks
on the wording of a draft are not kept here.

Section numbers in this file are those of version 1 (1 Introduction, 2 Related work, 3 Method, 4 Experimental setup, 5 Results, 6 Discussion, 7 Conclusion). In version 2 the Method of version 1 is Sections 3 (Preliminaries) and 4 (Method), and Sections 4 to 7 of version 1 are Sections 5 to 8; the subsections of version 2 are in `OUTLINE.md`, section 1. A number already written for version 2 says so.

## 1. Facts about our work

- BIRD dev, execution errors by round of the method: they rise in the second preference round (102 to 128). The transition from round 3 to round 4 (of 723 incorrect results, 56 become correct and 54 become execution errors) is not a macro yet.
- C3 (the form of correct predictions) is not in version 2; its counts stay among the notes of `CLAIMS.md`.
- Cost and the comparison beyond equal rounds (owner, 2026-11-27; `CLAIMS.md`, E2). The rows of the paper are compared at equal rounds. Table 8 prints GPU minutes (sampling, training, total) and the minutes of the label step apart (elapsed time on 16 CPU threads); no figure adds them, and none is called "client time". GPU time of a preference round against an SFT round: 1.8 and 1.3 on BIRD (310 and 223 against 173 min), 1.6 and 0.9 on Spider (201 and 106 against 124), `\fact{cost.<set>.pref<r>.gpu_min}` and `.gpu_ratio`. Label step: 159 and 168 min on BIRD, 3 and 3 on Spider. Over four rounds: BIRD 879 GPU min against 692, Spider 555 against 496. A baseline with more GPU time than the method: on Spider run (5 SFT rounds take 620 min; 78.20 against 73.92); on BIRD 5 SFT rounds would take 865 min, and 4 are run. (v1 A15, C17, C42)
- Cost: as in `01_checks.md`.
- "No training" is the pretrained model; Section 5.3 of version 2 says so. Version 2 tables print differences in points and no p; the tests of the headline comparisons are Table S5, and Section 5.4 is the one place of the main text that points to them (`CLAIMS.md`, shared rules).
- Local SFT and FedProx SFT run on BIRD only; training seeds 1 and 2 on BIRD wait in the queue (`OUTLINE.md`, section 6).
- Second revision (owner, 2026-11-28): each paragraph of Section 5 leads with the finding that supports the method; a non-significant side result, a caveat or a list of non-significant differences that a table shows is printed only where a claim would be false or mislead without it. A finding that holds on one benchmark is stated for that benchmark. Section 5.2 states once, with Fig. 4, that incorrect results do not fall (C2). The per-client result (C6) is three sentences in Section 5.2 with Table S7 (`sections/S10_clients.tex`, label `sup:clients`, `generated/tab_clients`), on the clients' training questions, without a test.
- A5 is a headline claim on both benchmarks (centralized SFT: BIRD 43.29, Spider 75.03, both committed); its test is in Table S5. C7 follows C6 in Section 6.2.2: at Spider client 4, 1,648 of 3,479 questions on databases without rows, 1,098 of its 2,276 mixed questions give no pair, 1,178 yield pairs; client 3 has 111; the other 3 clients and every BIRD client none. B7 is the row "Preference rounds at one site" of Table 5 (Spider only) and is read in Section 7.2.
- No p and no significance word in the text of Section 6 (`CLAIMS.md`, shared rules).

For the ablation study (5.3):

- Table 5 of version 2 (`generated/tab_ablation`): one panel with BIRD dev and Spider test as column pairs (EX, Δ), the first row FedAvg SFT after 2 rounds (BIRD 42.70, Spider 74.10), then the blocks "4 rounds" and "3 rounds"; Δ is the row minus the method after the same number of rounds. Rows at 4 rounds: the method, FedAvg SFT, FedAvg SFT at the preference-round settings, FedDPO, fixed pairs and reference, no NLL term, no preference term, preference rounds at one site (Spider only), no warm-up rounds; at 3 rounds: the method, FedAvg SFT, the control, no NLL term, no preference term. "--" marks a row that waits; an empty cell a row not run on that benchmark. "Without the NLL term" on Spider at 3 rounds (73.59) is below its starting point (74.10).
- Questions without a correct sample on Spider, on databases with rows: 1,016, 557 and 470 with 0, 2 and 3 warm-up rounds (the raw counts of the round records, 1,074, 573 and 483, include questions on databases without rows). BIRD: 4,035 and 2,698.
- Without the preference term (the NLL term alone on correct samples): the round still ends above the model before it (44.39 against 42.70 on BIRD dev; 75.87 against 74.10 on Spider test). Against the round with both terms: fewer execution errors with the preference term, stated as counts without a test (owner, 2026-11-28); a difference in EX is not significant after correction on either dataset. No ranking by "lies between" without a test.
- Warm-up rounds (B5): at 4 rounds on BIRD dev 45.70 without them, 3.06 below the method; on Spider test 78.02, 78.20 and 77.97 for 0, 2 and 3 warm-up rounds. The method at 4 rounds against the variant without warm-up at 2 rounds is a comparison of unequal total rounds and is not printed. On Spider what differs is TS (Table 4) and the number of questions without a correct sample.
- B8 (the gold SQL query as the correct side) is one statement in Section 6.3.2, in the text only (owner, 2026-12-06); B7 is read in Section 7.2; the variants of the server average are one sentence (B6) in Section 6.2.2.
- Not run: 3 warm-up rounds on BIRD dev. Waiting (`generated/missing.txt`): no NLL term after 4 rounds on BIRD dev and Spider test, no preference term after 4 rounds on Spider test.

## 2. Facts about cited papers

None beyond the baselines' sources in Section 4.

Section 5 quotes no number of another paper: the published results on a likelihood term beside the DPO term are in `02_checks.md` and belong to Section 2 (main session, 2026-11-28; CodeLutra has its fixed places, and three of the four results without it would be a partial list).

## 3. Claims: strength, scope, what waits

- A1: above FedAvg SFT at the same number of rounds on both datasets, in points; the headline is BIRD dev.
- A2: FedAvg SFT does not improve after round 3 (Table S4). Not "degrades" and not "has converged".
- A5: above centralized SFT on both benchmarks.
- 7 rows wait (`generated/missing.txt`); a sentence on a waiting number leaves the direction to the number, which prints ?? until the row is committed.

For the ablation study (6.3):

- Pairs and reference renewed against those of the first preference round (B1): 2.61 points on BIRD dev; level on Spider test (78.20 against 78.02).
- The preference term over training on correct samples (B4): at 4 rounds on BIRD dev 3.52 points and execution errors 228 against 128; at 3 rounds 1.83 (BIRD) and 1.59 (Spider).
- The control (B9): the method is 3.06 and 5.67 points above it on BIRD dev at 3 and 4 rounds, 2.01 and 3.12 on Spider test.

## 4. What the section carries for other sections

- The counts of the two kinds of incorrect prediction (execution error, incorrect result) of the method and FedAvg SFT at 4 rounds are reported here, without a test (owner, 2026-11-28); Section 6 interprets them.

For the ablation study (5.3):

- Section 3 points to 5.3 for the method without warm-up rounds and with other numbers of them (owner, 2026-11-29); Section 2.2 points to 5.3 for the choices varied.

## 5. Labels, floats and formulas

Other sections and the generated tables refer to these labels. `make inventory` lists the macros and
citation keys by section.

### `sections/06_results.tex` (version 2)

Headings and labels (titles provisional, set when the section is written):

- `\section{Results}` `sec:results`
- 6.1 `sec:main`; 6.2 `sec:breadth`; 6.3 `sec:ablation`; 6.4 `sec:cost`

Floats, in the order of first mention:

- table `tab:main`, from `generated/tab_main` (Table 2; its last column is the execution errors of each row, since 2026-12-09 in place of Fig. 4)
- figure `fig:rounds`, `figures/fig_rounds.pdf` (Fig. 3)
- table `tab:federated` with `tab:models`, from `generated/tab_federated` and `generated/tab_models` (Table 3)
- table `tab:robust`, from `generated/tab_robust` (Table 4)
- table `tab:ablation`, from `generated/tab_ablation` (Table 5)
- table `tab:cost`, from `generated/tab_cost` (Table 6, moved from the Supplementary Materials)

In the Supplementary Materials: `tab:rounds` (Table S4, `sections/S8_rounds.tex`, `sup:rounds`), with the incorrect predictions by round (`figures/fig_errors_rounds.pdf`, label `fig:errors-rounds`, Fig. S2); `tab:tests` (Table S5, `sup:tests`); `tab:clients` (Table S6, `sup:clients`).
