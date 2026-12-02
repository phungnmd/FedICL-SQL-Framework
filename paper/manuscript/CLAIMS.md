# FedExec-SQL: what the paper claims

Approved by the owner on 2026-11-26, with the decisions of section 7.
A section states a claim at the strength its row carries, in its own
words, not above it and not below it (owner, 2026-11-27). The Ceiling
column gives the strongest wording the evidence carries; the facts
behind it are in the checks file of the section
(`checks/NN_checks.md`). Values are those of
`generated/numbers.md` (one training seed); a claim whose rows are not
committed is marked "waits" and gets its values when the rows are in.

Test-suite accuracy (owner, 2026-12-01): the paper prints it under the
official suite alone, on Spider dev, Spider-Syn and Spider-Realistic.
The suite generated for BIRD dev left the paper with every number
under it: the BIRD columns of Table 7 and of the table of rejected
shares, Table S6 (TS on BIRD dev), Table S7 with C3 (the form of the
correct predictions), and the section of the Supplementary Materials
on the suite. BIRD dev is reported under EX alone. Wherever a row
below gives a BIRD figure under the suite, or names Table S6, Table S7
or S7.4, that part is notes only, ready for a reviewer with the audit
of 100 predictions (`paper/notes/audits/bird_form_audit_2026-12-01/`).
The second finding stands on the three Spider sets (D4, B5): the gain
over FedAvg SFT holds under TS, and without the warm-up rounds TS is
lower there while EX is level; on BIRD dev the warm-up rounds are
stated under EX (3.06 points). FedDPO against FedAvg SFT on BIRD dev
is stated under EX. The table of the labels at each client is Table S6.

Compact build (owner, 2026-12-01: 18 pages, one voice for the journal).
The main paper has 18 pages (23 before). Where a row below names a
place, a table number or a sentence that this paragraph changes, this
paragraph holds. Moved to the Supplementary Materials: Algorithm 1
(Algorithm S1, Section S2), the cost table (Table S7, Section S9; the
text of Section 5.6 keeps the totals, the ratios and the label times),
and the counts of C7 (Section S8, with one sentence in Section 5.2).
Removed: the table of rejected shares (its ranges stay in the text of
Section 5.5; a share is (EX - TS) / EX of Table 5), the counts of
subqueries on Spider-Syn and Spider-Realistic and for FedAvg SFT and
the pretrained model, the references LEVER, KGRFL and ExeSQL (37 references),
the numbers of FL4SP. The tables of the other models and of the other
setups are one float (Table 4, top and bottom), so the main paper has
Tables 1 to 5 and Figs. 1 to 4: Table 2 main, Table 3 ablation, Table
5 EX and TS on the Spider dev sets. Each headline number is stated in
the abstract, once in the introduction (against FedAvg SFT, and the
two numbers of the warm-up rounds), in its results subsection and in
the conclusion; the Discussion gives the readings without numbers, and
neither it nor the conclusion repeats the results of the other models,
of centralized SFT against FedAvg SFT or of the rounds at one site.
The introduction gives the two numbers of the warm-up rounds without
the rejected share, which Section 5.5 defines.

## 1. Thesis

In federated Text-to-SQL a client holds two things, questions with gold
SQL and the databases to run SQL on; FedAvg SFT learns from the first
alone, and FedExec-SQL also learns from the second, by running the model's
own queries at the client and training on which of them return the gold
result.

## 2. Contributions

1. A source of supervision. The paper points out that a client's
   databases are supervision that federated fine-tuning leaves unused:
   execution turns the one gold SQL of a question into many right and
   wrong queries of the model's own, and this can be done only at the
   client. To our knowledge it is the first federated Text-to-SQL
   training method that uses it.
2. The framework (owner, 2026-11-27: the paper names FedExec-SQL a
   framework where it introduces it; the method and its default
   configuration are unchanged). FedExec-SQL: warm-up rounds of FedAvg SFT, then preference
   rounds in which each client samples queries from the current global
   model, labels them by execution, pairs right with wrong ones and
   trains with a DPO term plus an NLL term. A federated round is one
   re-sampling step, and the round's global model is the reference of
   the DPO term. Only the adapter and the count that weights it (the
   number of pairs) leave a client, as the adapter and the number of
   questions do in FedAvg SFT. The introduction states it as the
   federated design (owner, 2026-11-28): the preference rounds start from FedAvg
   SFT warm-up rounds, a communication round is one step of sampling,
   labeling and training for all clients, the global model of the round
   is their common reference model, and only the LoRA adapter and its
   integer weight leave a client. It does not claim the renewal of pairs
   and reference as a design of its own, and does not say or imply that
   parts come from another paper.
3. The evidence. On BIRD dev and Spider test, at the same number of
   rounds, the model is 6.19 and 3.49 EX points above FedAvg SFT, and
   FedAvg SFT does not improve after its third round on either
   benchmark (BIRD dev 43.68 then 42.57; Spider test 74.71, 74.71, then
   73.92 at round 5; reworded on 2026-12-01, since BIRD has no FedAvg SFT
   round beyond the fourth); on BIRD dev it is
   3.26 above FedDPO trained on the same first pairs, and on Spider test
   4.89 above it. It is
   also above centralized SFT on the pooled data of the clients, 5.47 on
   BIRD dev and 3.17 on Spider test (A5; contribution 3 reads "We show
   that it is above FedAvg SFT and FedDPO at the same number of rounds
   and above centralized SFT on the pooled data of the clients; ..."). The paper shows where
   the gain comes from (execution errors fall by half; more answers are
   right with other tables or columns than the gold SQL's), what each
   part adds, and what a client pays in compute.
4. The release: code, client splits, and the predictions of every row.

## 3. Claims

Macro arguments are `{set}{line}{round}`; lines: `fedavg` FedAvg SFT,
`k2` the method, `fedavgp` FedAvg SFT rounds 3 and 4 continued from
FedAvg SFT round 2 at the four training settings of the preference
rounds (the control; owner, 2026-11-28), `fixed` pairs and reference of
the first preference round, `rft` without the preference term, `feddpo`
federated DPO as published (no NLL term, the pairs and reference of the
first preference round, which are the method's: at 3 rounds it is the
method without the NLL term), `k0` and `k3` no and three warm-up rounds.
Owner, 2026-11-29: the paper states every difference in points and
prints no p and no significance word in a result table or in the text.
The tests of the headline comparisons (the method after 4 rounds
against FedAvg SFT, FedDPO and centralized SFT, and the two other
models against FedAvg SFT) stand in one table of the Supplementary
Materials (`tab:tests`: exact McNemar, Holm over that table), and one
sentence of Section 5.1 points to it; this is the only place where the
paper says "significant". In the rows below, p is the exact McNemar p
and padj the Holm-adjusted value of the per-table families used until
2026-11-29: a record for a reviewer's question, not printed, and a
wording such as "significantly" in the last column now reads as the
difference in points. The raw p and the discordant counts of every
pair are in `generated/numbers.md`. Section numbers are those of the
paper (5.4 holds the other models, setups and perturbed questions, 5.5
the cost). Table numbers of the paper are those of `OUTLINE.md`: the
PDF prints each one lower (Table 3 here is Table 2 in the PDF), since
the table of setups is Table S1. In the Supplementary Materials: Table
S4 EX by round, Table S5 the tests of the headline comparisons
(owner, 2026-11-29), Table S6 the labels at each client (owner,
2026-11-28; Table S8 until 2026-12-01, when the tables of TS on BIRD
dev and of the form of the correct predictions were removed).

### A. Against FedAvg SFT (Section 5.1; Table 3, Fig. 3)

| # | Claim | Values and macros | Holds on | Ceiling |
|---|---|---|---|---|
| A1 | At 4 rounds the method is above FedAvg SFT | BIRD dev `\ex{bird}{k2}{4}` 48.76 against `\ex{bird}{fedavg}{4}` 42.57: `\gain{bird}{fedavg}{4}{k2}{4}` +6.19, `\nfix` 153 questions against `\nbrk` 58, `\pval` 4.6e-11, `\padj` 2.7e-10 in Table 3 (8 tests since the FedDPO row of Spider, `9f9aeb37`). Spider test 78.20 against 74.71: `\gain{spider}{fedavg}{4}{k2}{4}` +3.49, p 6.4e-7, padj 3.2e-6 | BIRD dev, Spider test | "above FedAvg SFT at the same number of rounds on both datasets", significant after correction. The headline number is the BIRD gain |
| A2 | More FedAvg SFT rounds do not reach it | BIRD: FedAvg SFT is highest at round 3 (43.68); the method is `\gap{bird}{fedavg}{3}{k2}{4}` 5.08 above that (padj 1.9e-7, Table S4). Spider: FedAvg SFT is 74.71 at rounds 3 and 4 and 73.92 at round 5; the method is `\gap{spider}{fedavg}{5}{k2}{4}` 4.28 above round 5 (padj 1.2e-8, Table S4). Owner, 2026-11-28: Table S4 prints these tests (A2 is a main claim) | BIRD dev (4 rounds), Spider test (5 rounds) | "FedAvg SFT does not improve after round 3 on both datasets"; the method is significantly above its best round (Table S4). Its falls (BIRD round 4 -1.11, Spider round 5 -0.79) are tested in no table and are not stated: not "degrades", not "has converged" |
| A3 | The gain is on every difficulty level | BIRD simple / moderate / challenging `\lvl{bird}{k2}{4}{...}` 56.00 / 39.66 / 31.72 against 51.35 / 29.96 / 26.90. Spider easy / medium / hard / extra 91.91 / 81.91 / 71.06 / 60.50 against 90.64 / 78.18 / 66.74 / 55.74 | BIRD dev, Spider test | "higher on every level; largest on the moderate questions of BIRD and the extra-hard of Spider." No test per level |
| A4 | One preference round adds more than a further SFT round from the same model | From FedAvg SFT round 2: BIRD `\gap{bird}{fedavg}{2}{k2}{3}` 3.52 against `\gap{bird}{fedavg}{2}{fedavg}{3}` 0.98; Spider 3.36 against 0.61 (points, no test: owner, 2026-11-28). The two models at 3 rounds, tested directly in the block of 3 rounds of Table 4 (FedAvg SFT row, owner, 2026-11-28): BIRD `\gap{bird}{fedavg}{3}{k2}{3}` 2.54, `\padj` 0.052 (raw p 0.0087), not significant after correction; Spider 2.75, `\padj` 6.2e-4 (the family of Table 4 has 16 tests since the FedDPO and pooled rows of Spider, 2026-11-29; it was 0.044 with 14) | BIRD dev, Spider test | "adds more than one further round of FedAvg SFT" in points (Fig. 3); after three rounds the gap on each benchmark is given in points beside the two steps, with no significance word for BIRD (the test is in Table 4; its adjusted p moves with the family) |
| A5 | Above centralized SFT on the pooled data of the clients: a headline claim (owner, 2026-11-28, third revision) | Spider test: the method `\ex{spider}{k2}{4}` 78.20 against centralized SFT (3 epochs on the union of the clients' data) `\ex{spider}{central}{3}` 75.03, `\gap{spider}{central}{3}{k2}{4}` 3.17 (`\nfix` 161 questions against `\nbrk` 93, `\pval` 2.4e-5, `\padj{spider}{central}{3}{k2}{4}` 9.5e-5 in Table 3, the row "the method against centralized SFT" of each block); centralized SFT is level with FedAvg SFT (+0.32, padj 0.69, Table 3). BIRD dev (`fbef1fc5`, 2026-12-02): the method 48.76 against centralized SFT `\ex{bird}{central}{3}` 43.29, `\gap{bird}{central}{3}{k2}{4}` 5.47 (167 questions against 83, p 1.2e-7, padj 5.9e-7 in Table S5); centralized SFT 0.72 above FedAvg SFT (110 against 99, p 0.49). Epochs 1 and 2 were 43.68 and 43.81; the paper prints epoch 3 on both benchmarks. Place: the abstract (one clause), the results paragraph of the Introduction, contribution 3, its own sentence in Section 5.1, and the Discussion, where it supports the reading of the training signal | BIRD dev and Spider test | "Significantly above centralized SFT on both benchmarks, which does not differ significantly from FedAvg SFT." May read it as: training on execution at the clients gives more than pooling their gold SQL queries. Not "federated training beats centralized training" in general: the centralized row is SFT on gold SQL, not the method run on pooled data (that is B7) |
| A6 | Against FedDPO (federated DPO as published), and against local SFT on BIRD. Since 2026-11-30 (owner) also against FedProx SFT on BIRD dev (`bird_prox`, 4 rounds from the pretrained model, mu `\setting{fedprox.mu}` 0.01, the default of the OpenFedLLM code; read 2026-12-02, `08669404`): `\ex{bird}{fedprox}{4}` 42.76, `\gap{bird}{fedprox}{4}{k2}{4}` 6.00 below the method (155 questions against 63, p 3.9e-10, `\padj` 2.4e-9 in Table S5, 9 tests), level with FedAvg SFT at 4 rounds (+0.19, 61 against 58, p 0.85). Notes only: rounds 1 to 3 are 38.07, 41.66, 42.57, 0.78 to 1.11 below FedAvg SFT (p 0.09 to 0.20); the method at 3 rounds is 3.65 above FedProx SFT round 3 (p 1.8e-4) | FedDPO trains on the method's first preference pairs (the same samples, labels, start and $M$), with the pairs and reference of that round fixed and no NLL term. BIRD at 4 rounds: `\ex{bird}{feddpo}{4}` 45.50 against 48.76, `\gap{bird}{k2}{4}{feddpo}{4}` 3.26 (`\nfix{bird}{k2}{4}{feddpo}{4}` 59 questions against `\nbrk` 109, `\pval` 1.4e-4, `\padj` 0.0014 in Table 4, where FedDPO is a row of the block of 4 rounds; owner, 2026-11-28); test-suite accuracy `\ts{bird}{feddpo}{4}` 37.61 against 41.59, `\tsgap{bird}{k2}{4}{feddpo}{4}` 3.98 (`\tspadj` 4.1e-5 in Table S6). At 3 rounds `\ex{bird}{feddpo}{3}` 44.98, 1.24 below the method (padj 0.50, Table 4). The second round adds `\gap{bird}{feddpo}{3}{feddpo}{4}` 0.52 to FedDPO, 2.54 to the method (points). Against FedAvg SFT at 4 rounds, FedDPO is `\gap{bird}{fedavg}{4}{feddpo}{4}` 2.93 above under EX (padj 0.022 in Table 3) and `\tsgap{bird}{fedavg}{4}{feddpo}{4}` 0.91 above under test-suite accuracy (points; no table prints this test). Notes only: 121 of its EX-correct predictions fail the suite, against 110 for the method and 90 for FedAvg SFT. Spider test at 4 rounds (`9f9aeb37`; round 2 on the 8,026 pairs and the reference of round 1, no NLL term): `\ex{spider}{feddpo}{4}` 73.31 against 78.20, `\gap{spider}{k2}{4}{feddpo}{4}` 4.89 (`\nfix` 61 against `\nbrk` 166, `\pval` 2.1e-12, `\padj` 3.3e-11 in Table 4); against FedAvg SFT `\gap{spider}{fedavg}{4}{feddpo}{4}` 1.40 below (146 against 176, padj 0.21 in Table 3). Notes only: its round 2 is 0.28 below its round 1 (73.59, p 0.70), and both are below the start (74.10); Spider dev 72.05 against 77.66 for the method (p 3.7e-7) and 75.15 for FedAvg SFT (`cfa7dfd8`). No test suite on Spider test. Local SFT on BIRD waits. FedProx SFT and local SFT on Spider are not run (owner, 2026-11-28) | FedDPO: BIRD dev, Spider test. Local SFT: BIRD dev, waits | "Above FedDPO at 4 rounds on both benchmarks", significant after correction (Table 4), and on BIRD also under test-suite accuracy (Table S6). On Spider test FedDPO is below FedAvg SFT, "not significantly". At 3 rounds "the difference is not significant". The baseline is named with its pairs (FedDPO's protocol on the method's own first execution-labeled pairs, not on external pairs) in its definition (Section 4.3) and where a reader first meets the comparison (abstract, introduction); elsewhere "FedDPO" alone (owner, 2026-11-29: the rule of naming it with its pairs everywhere is relaxed, after the reviewer's point on repetition). FedDPO's gain over FedAvg SFT is stated under EX with its test-suite difference beside it in points; never "FedDPO is above FedAvg SFT" alone. No sentence on local SFT until its rows are in |

### B. The parts (Section 5.3; Table 4)

| # | Claim | Values and macros | Holds on | Ceiling |
|---|---|---|---|---|
| B1 | Pairs sampled again each round, with the round's global model as reference, are better than the pairs and reference of the first preference round | BIRD at 4 rounds: `\ex{bird}{fixed}{4}` 46.15, `\gap{bird}{k2}{4}{fixed}{4}` 2.61, p 5.7e-4, padj 0.0051 (Table 4). Spider test: 78.02 against 78.20, padj 0.78 | BIRD dev | Stated for BIRD. Never "on both datasets", never "essential". On Spider test "the difference is not significant" |
| B2 | The second preference round still adds | BIRD `\gap{bird}{k2}{3}{k2}{4}` 2.54 (padj 4.1e-4, Table S4); Spider 0.74 (padj 0.093, Table S4) | BIRD dev | "significantly on BIRD dev only" (Table S4) |
| B3 | The NLL term is needed on Spider; on BIRD its effect is not separated | Spider at 3 rounds: without it `\ex{spider}{feddpo}{3}` 73.59, `\gap{spider}{k2}{3}{feddpo}{3}` 3.87 below (padj 1.1e-7, Table 4), and below the model it started from (74.10; no test). BIRD at 3 rounds, the same start and pairs: without it `\ex{bird}{feddpo}{3}` 44.98, 1.24 below (padj 0.50 in Table 4), test-suite accuracy 0.13 below (padj 0.94 in Table S6); the round without it still rises over its start, `\gap{bird}{fedavg}{2}{feddpo}{3}` 2.28 (points). With the pairs and reference of the first round at 4 rounds the term adds `\gain{bird}{feddpo}{4}{fixed}{4}` +0.65 on BIRD and `\gain{spider}{feddpo}{4}{fixed}{4}` +4.71 on Spider (154 questions against 53; points, no p printed; the rows FedDPO and "Fixed pairs and reference" of Table 4). Notes only: the exact McNemar p on Spider is 1.3e-12. Section 5.3 states the Spider figure in points (owner, 2026-11-29). Notes only: more execution errors without it on BIRD (133 against 102) and more outputs cut at the token limit (19 against 11). The row without the NLL term at 4 rounds with pairs sampled again (`nonll`) is not in the paper (owner, 2026-11-28) | Spider test, one and two preference rounds; BIRD dev, one preference round | "Without the NLL term the preference round lowers accuracy" on Spider, significantly; at 4 rounds on the fixed pairs, 4.71 lower without it, in points with no significance word. On BIRD: "does not differ significantly", and the round without it is not below its start. Never "needed on both datasets" |
| B4 | The preference term removes execution errors that training on the model's correct samples alone leaves, and on BIRD at 4 rounds it raises accuracy | At 4 rounds on BIRD, without it (samples drawn again from its own round 1): `\ex{bird}{rft}{4}` 45.24, `\gap{bird}{k2}{4}{rft}{4}` 3.52 below (`\pval` 5.2e-5, `\padj` 6.2e-4 in Table 4); the row without the term is itself `\gap{bird}{fedavg}{4}{rft}{4}` 2.67 above FedAvg SFT (points), so a part of the gain over FedAvg SFT comes from training on the samples that execution labels correct; test-suite accuracy 3.39 below (`\tspadj` 4.5e-4 in Table S6); execution errors `\nerr{bird}{rft}{4}` 228 against 128; incorrect results 612 against 658, more with the method. At 3 rounds, without it: BIRD `\nerr{bird}{rft}{3}` 248 execution errors against `\nerr{bird}{k2}{3}` 102, EX 1.83 lower (padj 0.23); Spider 153 against 99, EX 1.59 lower (padj 0.077). Owner, 2026-11-28: the tests on execution errors and on incorrect results are printed in no table and leave the paper; the counts stay. Notes only: BIRD at 3 rounds p 1.1e-24 (errors) and 1.0e-12 (incorrect results, more with the method); at 4 rounds 1.6e-14 and 0.0028; Spider at 3 rounds 4.2e-6 and 0.13 | BIRD dev at 3 and 4 rounds, Spider test at 3 rounds. The row at 4 rounds on Spider is not run (owner, 2026-11-28) | The error counts carry the claim at 3 rounds, stated as counts; for EX there "does not differ significantly on either benchmark". At 4 rounds on BIRD: "3.52 lower without it, significant after correction" (Table 4; under test-suite accuracy in Table S6), and the method has more incorrect results than the row without the term (658 against 612), said beside the error counts, without a significance word |
| B5 | After 4 rounds the warm-up rounds raise EX on BIRD dev (3.06 points) and test-suite accuracy on every set with a suite (BIRD dev 3.72, notes only since 2026-12-01; Spider dev, Spider-Syn, Spider-Realistic 3.20, 4.16, 5.11); on the Spider sets EX is level with and without them, and there the gain over FedAvg SFT holds under the suite only with them. Read 2026-11-30, 12:50 (`bird_k0/round_4`); before it, no EX gain of the warm-up rounds was claimed | The warm-up rounds are a component read in the ablation study, Section 5.3 (owner, 2026-11-29; before, a setting read in Section 5.4). BIRD dev, equal rounds. At 2 rounds, without warm-up `\ex{bird}{k0}{2}` 43.02 against FedAvg SFT 42.70, `\gap{bird}{fedavg}{2}{k0}{2}` 0.32 above (133 questions against 128; points, no p printed; notes only: p 0.80, test-suite accuracy 35.27 against 36.11). At 3 rounds: `\ex{bird}{k0}{3}` against the method `\ex{bird}{k2}{3}` 46.22, the row "No warm-up rounds" of Table 4 with its test (Table S6 under test-suite accuracy); read 2026-11-30 (`fedicl-sql` `6e216115`, suite scores `df934cc4`): 45.31, `\gap{bird}{k2}{3}{k0}{3}` 0.91 below the method (122 questions against 136; notes only: p 0.42) and 1.63 above FedAvg SFT at 3 rounds (43.68; notes only: p 0.15); under test-suite accuracy 36.83, `\tsgap{bird}{k2}{3}{k0}{3}` 2.22 below the method (39.05; 105 against 139; notes only: p 0.034) and 0.39 below FedAvg SFT at 3 rounds (37.22). Round 4 (read 2026-11-30, 12:50; `fedicl-sql` `f95ac4f1`, suite scores `68a66c87`, audit `qwen15b_bird_dev_k0_r4`): `\ex{bird}{k0}{4}` 45.70, `\gap{bird}{k0}{4}{k2}{4}` 3.06 below the method (48.76; 89 questions against 136; notes only: p 0.0021) and `\gap{bird}{fedavg}{4}{k0}{4}` 3.13 above FedAvg SFT (42.57; 163 against 115; p 0.0047); under test-suite accuracy 37.87, `\tsgap{bird}{k0}{4}{k2}{4}` 3.72 below the method (41.59; 82 against 139; p 0.00015; on the questions with a counted variant 4.27, p 1.9e-5) and `\tsgap{bird}{fedavg}{4}{k0}{4}` 1.17 above FedAvg SFT (36.70; 140 against 122; p 0.29). Table 4 and Table S6 carry the row "No warm-up rounds" in their block of 4 rounds, on both benchmarks in Table 4; the values at 2 and 3 rounds are notes only since then. Notes only, never printed as a gain of the warm-up rounds, since the total rounds differ: the method at 4 rounds against the line without warm-up at 2 rounds, +5.74 EX (p 2.4e-8) and +6.32 test-suite accuracy (p 6.1e-10); with one warm-up round at 2 rounds +1.24 over none (p 0.19). Spider test at 4 rounds with 0, 2 and 3 warm-up rounds: `\ex{spider}{k0}{4}` 78.02, `\ex{spider}{k2}{4}` 78.20, `\ex{spider}{k3}{4}` 77.97, against FedAvg SFT 74.71 (the gain over FedAvg SFT is there for each value; no test printed, no significance word). Test-suite accuracy at 4 rounds (Table 7), no warm-up `\ts{...}{k0}{4}` / two warm-up rounds `\ts{...}{k2}{4}` / FedAvg SFT: Spider dev 67.21 / 70.41 / 67.99; Spider-Syn 51.35 / 55.51 / 51.84; Spider-Realistic 57.09 / 62.20 / 58.86. The method against itself without warm-up, `\tsgain{...}{k0}{4}{k2}{4}`: +3.20 (p 0.010, padj 0.10), +4.16 (p 0.0014, padj 0.017), +5.11 (p 0.0067, padj 0.073); the table prints the differences of its rounded cells, per question they are 3.19 and 5.12. Notes only, ready for a reviewer: the three sets share the 20 dev databases and the questions of Spider dev (one pair of adapters, one seed); on Spider dev by round the line without warm-up is above FedAvg SFT under test-suite accuracy at rounds 1 to 3 (+2.22, +1.06, +3.09) and 0.77 above the method at 3 rounds (p 0.58), so the finding is one of 4 rounds (`audits/protocol_v2/test_suite/k_by_round_spider_dev`) | BIRD dev at 4 rounds (2 and 3 rounds in the notes; three warm-up rounds on BIRD are not run). Spider test at 4 rounds. Spider dev, Syn, Realistic at 4 rounds | On BIRD dev after 4 rounds: "3.06 EX points and 3.72 TS points lower without warm-up rounds", in points; no p is printed for it, so no significance word. No verb of gain for it ("the warm-up rounds raise EX") while no test of the row is printed (reviewer, 2026-11-30): the text gives the points, with BIRD dev and 4 rounds; at 3 rounds the difference is 0.91 (p 0.42). On BIRD dev the line without warm-up rounds keeps 1.17 of its 3.13 EX points over FedAvg SFT under the suite (the method 4.89 of 6.19): "most of the EX gain is lost under the suite", not "all". No claim that warm-up raises EX on Spider: on these sets EX is level with and without it, and on Spider-DK, which has no test suite, EX is higher without it (67.10 against 63.55; p 0.032, padj 0.19 printed in Table 7; stated in Section 5.5 since 2026-12-01, with the 0.79 on Spider-Realistic, as what EX does not show of the difference under the suite). "After 4 rounds, without warm-up the method's EX gain over FedAvg SFT does not carry over to test-suite accuracy on the Spider dev sets; with two warm-up rounds it does", always with the rounds and the sets. After correction the difference is significant on Spider-Syn |
| B6 | The weights of the server average do not matter | One sentence, no rows (owner, 2026-11-28): weights by questions or equal instead of by pairs move EX after one preference round by at most `\fact{weights.bird.ex_max}` 0.20 on BIRD and `\fact{weights.spider.ex_max}` 0.52 on Spider | BIRD dev, Spider test, at 3 rounds | one sentence, in points |
| B7 | The preference rounds at one site (row "Preference rounds at one site" of Table 4; "Clients pooled" until 2026-11-30, renamed so that "pooled" names centralized SFT only) | Back in Table 4 (owner, 2026-11-28, third revision), Spider test only, 4-round block: the two preference rounds of the method on the union of the clients' data, without aggregation (line `pooled`, rounds 3 and 4). Spider test at 4 rounds (`06b493cb`): `\ex{spider}{pooled}{4}` 78.95 against 78.20, the method `\gap{spider}{k2}{4}{pooled}{4}` 0.75 below (`\nfix` 97 against `\nbrk` 81, `\pval` 0.26, `\padj` 0.52 in Table 4). Notes only: at 3 rounds 77.08 against 77.46 (p 0.63); Spider dev 76.98 and 78.34 against 75.05 and 77.66 (p 0.075, 0.52; `a4a12250`); pairs 8,024 and 3,238 (federated: 8,026 and 3,354) | Spider test, 4 rounds | "the method does not differ significantly from it" (Section 5.3, the sentence that says what the row is), and in the Discussion one sentence (owner, 2026-11-29, after the reviewer's point): running the preference rounds at the clients and averaging their adapters "loses no significant accuracy against one site" on Spider test. Not "equal to", not "matches"; no reading beyond Spider test |
| B8 | For the questions without a correct sample, pairs of the gold SQL with an incorrect sample inside the preference round do not help | Not in the paper (owner, 2026-11-28: a variant outside the method, with a negative result); notes only. BIRD dev, without warm-up rounds, one preference round on the same samples and labels; the variant adds $M$ = 2 such pairs for each of the 4,035 questions without a correct sample: 39.24 against 41.85, -2.61, p 0.0073; execution errors 219 to 105, incorrect results 673 to 827. Spider: its run changed three things at once (76.67 against 75.87 at round 1, p 0.21, lower at round 2; `LAB_LOG.md`, 2026-11-21) | BIRD dev, from the pretrained model, one round | |
| B9 | The training settings of the preference rounds do not account for the gain (owner, 2026-11-28) | FedAvg SFT rounds 3 and 4 from FedAvg SFT round 2 at the learning rate, weight decay, learning-rate warm-up and LoRA dropout of the preference rounds (`fedavgp`, "FedAvg SFT, preference-round settings" in Table 4). At 3 rounds: BIRD `\ex{bird}{fedavgp}{3}` 43.16, `\gap{bird}{fedavg}{3}{fedavgp}{3}` 0.52 below FedAvg SFT (38 questions against 46; Spider 75.45, 0.74 above it, 51 against 35. No table prints these tests and the generator gives them no p; notes only, the exact McNemar p from these counts is 0.45 and 0.11). The method is above the control: BIRD `\gap{bird}{k2}{3}{fedavgp}{3}` 3.06 (128 against 81, `\padj{bird}{k2}{3}{fedavgp}{3}` 0.011 in Table 4), Spider 2.01 (126 against 83, padj 0.025; 16 tests in the family since 2026-11-29). At 4 rounds: waits (`\ex{bird}{fedavgp}{4}`, `\ex{spider}{fedavgp}{4}` print the placeholder); when its two tests at 4 rounds and FedDPO on Spider enter the family of Table 4 (12 to 16 tests with the pooled row of B7), the padj at 3 rounds change (the Spider value, 0.021, is the nearer to the level) | BIRD dev, Spider test, at 3 rounds; 4 rounds waits | At 3 rounds the control does not differ significantly from FedAvg SFT on either benchmark and the method is above it on both. The paper states the difference from FedAvg SFT in points (0.52 below, 0.74 above), since no table prints that test, and the method "significantly above it on both benchmarks" (Table 4). At 4 rounds on Spider test (`3a4a9a32`): the control `\ex{spider}{fedavgp}{4}` 75.08, 0.37 above FedAvg SFT (66 questions against 58, no test printed), the method `\gap{spider}{k2}{4}{fedavgp}{4}` 3.12 above it (`\padj` 7.5e-5, Table 4): "significantly above it" on Spider test. At 4 rounds on BIRD dev (`a87eea60`): the control `\ex{bird}{fedavgp}{4}` 43.09, 0.52 above FedAvg SFT (57 questions against 49, no test printed), the method `\gap{bird}{k2}{4}{fedavgp}{4}` 5.67 above it (`\padj` 2.9e-8, Table 4): "significantly above it" on both benchmarks at 4 rounds, and "the settings do not account for the gain of the preference rounds". Test-suite accuracy on BIRD dev (`83c9c658`, Table S6): the control 36.96 and 36.83, the method 2.09 above at 3 rounds (`\tspadj` 0.091, not significant: no significance word for it) and 4.76 above at 4 rounds (`\tspadj` 2.0e-6). The control stands in Section 5.3 with Table 4, not in the Introduction: a reader of Section 1 does not yet know the settings of the two kinds of round (2026-11-29) |

### C. What changes in the answers (Section 5.2; Fig. 4)

| # | Claim | Values and macros | Holds on | Ceiling |
|---|---|---|---|---|
| C1 | The preference rounds halve the execution errors | At 4 rounds, FedAvg SFT against the method: BIRD `\nerr{bird}{fedavg}{4}` 268 against `\nerr{bird}{k2}{4}` 128; Spider 173 against 84. Owner, 2026-11-28: the exact test on the execution errors is printed in no table and leaves the paper; notes only: BIRD p 5.8e-22 (182 questions fail only with FedAvg SFT, 42 only with the method), Spider 6.2e-14 (118 and 29) | BIRD dev, Spider test | "about half as many execution errors", in counts, without a significance word |
| C2 | Queries that run and return a wrong result do not become fewer (stated in Section 5.2 only, with Fig. 4: not in the abstract, the introduction, the Discussion or the conclusion; owner, 2026-11-28) | BIRD `\nwr{bird}{fedavg}{4}` 613 against `\nwr{bird}{k2}{4}` 658; Spider 370 against 384. Notes only (no table prints the test, owner, 2026-11-28): BIRD p 0.007 (156 questions only with the method, 111 only with FedAvg SFT); Spider 0.37 (111 and 97) | BIRD dev, Spider test | "incorrect results do not fall", with the counts. Never "fewer wrong results than FedAvg SFT". Inside the method the second preference round lowers them on BIRD (723 to 658) |
| C3 | Not in the paper since 2026-12-01 (owner); notes only. The method finds right answers that are not written like the gold SQL, and FedAvg SFT does not; on BIRD this holds under test-suite accuracy (owner, 2026-11-27) | Right answers that read other tables or columns than the gold SQL, under EX: BIRD, FedAvg SFT 136, 135, 136 at rounds 2, 3, 4, the method 174 at round 3 and 191 at round 4; Spider test at 4 rounds 83 against 103 (83 without training). Right answers on the gold SQL's tables and columns at 4 rounds: BIRD 517 against 557, Spider 1,521 against 1,576. The same answers that are also correct under the generated test suite of BIRD dev (C4): other tables or columns, FedAvg SFT 84, 81, 86 at rounds 2, 3, 4, the method 117 at round 3 and `\fact{form.bird.k2.4.other_right_ts}` 132 at round 4; the gold SQL's tables and columns at 4 rounds 477 against 506. The suite rejects `\fact{form.bird.k2.4.other_ts_fail_pct}` 30.9% of the method's right answers on other tables or columns and 36.8% of those of FedAvg SFT, against `\fact{form.bird.k2.4.gold_ts_fail_pct}` 9.2% and 7.7% of those on the gold SQL's (without training 33.6% and 11.1%). Place and size (owner, 2026-11-28, fourth revision): the Supplementary Materials only, Section S7.4 with Table S7 (the counts at 4 rounds under EX and the suite, the Spider count, the counts by round and the shares the suite rejects); no sentence in Section 5.2 | BIRD dev (EX and the generated suite), Spider test (EX; it has no test suite) | Macros `\fact{form.<set>.<line>.<round>.other_right}` and `.gold_right` (with `.other`, `.gold` for the group sizes), and on BIRD `.other_right_ts`, `.gold_right_ts`, `.other_ts_fail_pct`, `.gold_ts_fail_pct`, from the committed predictions and test-suite scores. On BIRD 55 of the 95 questions of net gain under EX and 46 of the 75 under the suite, on Spider 20 of 75: "a large part of the gain on BIRD, under EX and under test-suite accuracy", never "the gain sits there". Where the paper gives the EX count of these answers on BIRD it gives the test-suite count beside it. May say that a right answer on other tables or columns fails the suite more often than one on the gold SQL's (about a third against about a tenth). No claim that the method's fail less often than those of FedAvg SFT (30.9% against 36.8%, no test). A prediction that does not parse counts with the others |
| C4 | Not in the paper for BIRD dev since 2026-12-01 (owner): the gain under test-suite accuracy is stated on the Spider dev sets (D4); the BIRD figures of this row are notes only. The gain on BIRD dev holds under test-suite accuracy (owner, 2026-11-27). Since 2026-11-30 (owner) this, D4 and B5 together are the second finding of the paper: the gain holds under test-suite accuracy, and after 4 rounds the warm-up rounds raise it on every set with a suite (on BIRD dev they raise EX as well, B5). Places: one sentence in the abstract, in the introduction (and the third contribution) and in the conclusion; Section 5.5 with Table 7, which has BIRD dev on the generated suite beside the Spider sets; the form of the correct predictions with and without warm-up rounds in Section S7.4 (Table S7). EX stays the headline metric. The effect of the warm-up rounds is stated after 4 rounds, the rounds of every result of the paper (BIRD dev too since the read of `bird_k0/round_4`, 2026-11-30, 12:50), never "at every round": on Spider dev after 3 rounds the line without warm-up rounds is 5.03 higher under EX (80.08 against 75.05) and 0.77 higher under test-suite accuracy (69.25 against 68.47; `LAB_LOG.md`, 2026-11-24). What holds at every round scored, on every set, is the share of the predictions correct under EX that the suite rejects, and since 2026-11-30 (about 06:20) the finding on the warm-up rounds is stated on it (Section 5.5, the table of rejected predictions, `\fact{ts.<set>.<line>.<round>.rejected_pct}`): on the four sets printed (BIRD dev, Spider dev, Spider-Syn, Spider-Realistic) the pretrained model 15.4% to 21.5%; FedAvg SFT at 4 rounds 9.5% to 13.8%; without warm-up rounds 13.0% to 19.9% (BIRD dev 17.1% at 4 rounds and 18.0% to 19.9% at rounds 1 to 3, above the 17.0% of the pretrained model: "close to that of the pretrained model", never "the largest"); the method 9.3% to 14.7% (above FedAvg SFT on BIRD dev, below it on the three Spider dev sets: "close to", never "below"; no size of the distance is printed). By round: Spider test 12.1 to 13.8 without warm-up rounds (rounds 1 to 4) against 10.4 and 10.6; Spider dev 13.0 to 15.3 against 8.8 and 9.3; BIRD dev 17.1 to 19.9 (rounds 1 to 4) against 14.7 and 15.5. Notes only, not printed (decided in the same session: the paper prints test-suite accuracy on BIRD dev and on the sets of the official suite; on Spider test the gain over FedAvg SFT keeps 59% of its size under the generated suite, against 79% on BIRD dev and 96% on Spider dev, and the row of centralized SFT is not separated from the method there): Spider test has test-suite accuracy under a suite generated as the one of BIRD dev (40 databases, 100 variants each, 2,117 of 2,147 questions with a variant that counts; `fedicl-sql` `ee0e8a1b`): the method 70.10 against FedAvg SFT 68.05 at 4 rounds, `\tsgap{spider}{fedavg}{4}{k2}{4}` 2.05 (121 questions against 77; notes only: p 0.0022), against 3.49 under EX; with against without warm-up rounds `\tsgap{spider}{k0}{4}{k2}{4}` 1.54 at 4 rounds (152 against 119; notes only: p 0.052) and `\tsgap{spider}{k0}{3}{k2}{3}` 1.58 at 3 rounds (155 against 121; p 0.047), EX within 0.23; without warm-up rounds the gain over FedAvg SFT is 3.31 under EX and 0.51 under the suite (p 0.56). The rejected predictions by kind (the audit `lucky_sql`, official suite, 4 rounds): joins of the gold SQL query written as a subquery are 43 of 104 without warm-up rounds, 16 of 75 with them, 7 of 74 for FedAvg SFT on Spider dev (Syn 27, 11, 3; Realistic 23, 9, 7). Notes only, not printed: under the generated suite on Spider test the method is 1.02 above centralized SFT (70.10 against 69.07; 147 against 125, p 0.20) against 3.17 under EX (p 2.4e-5), since centralized SFT has the smallest rejected share (7.9%); the paper makes no statement on centralized SFT under test-suite accuracy, and the sentences on it are under EX; FedDPO is 5.59 below the method under the suite (p 1.7e-15), fixed pairs 0.98 (p 0.064), the pooled preference rounds 0.37 above (p 0.62). Not claimed: that on BIRD dev the line without warm-up rounds is not above FedAvg SFT under test-suite accuracy (0.39 below at 3 rounds, 1.17 above at 4 rounds with p 0.29: printed in points, Section 5.5); a mechanism beyond the counts (the reading of the Discussion is marked as ours: a preference round reinforces the forms of the model's own correct queries, and the warm-up rounds on gold SQL change these forms first; not a matter of the label, since labels checked on 10 variants moved neither metric, `LAB_LOG.md`, 2026-11-24) | BIRD has no official test suite; a suite of 100 variants of each database was generated (`LAB_LOG.md`, 2026-11-27). `\ts{bird}{fedavg}{4}` 36.70 against `\ts{bird}{k2}{4}` 41.59: `\tsgap{bird}{fedavg}{4}{k2}{4}` 4.89 (131 questions against 56, `\tspval` 4.2e-8, `\tspadj` 2.9e-7), against 6.19 under EX. Predictions correct under EX that the suite rejects: 90 for FedAvg SFT, 110 for the method. Place and size (owner, 2026-11-28): one sentence in Section 5.1, with FedDPO beside it; the test in Table S6 of the Supplementary Materials, which gives TS on BIRD dev for the BIRD rows of Table 4 and forms its own Holm family (7 tests with the rows committed on 2026-11-28); the description of the suite and its agreement with the official one on Spider dev in Section S7; Section 4.1 keeps one sentence that points there | BIRD dev | "4.89 points above FedAvg SFT under the generated suite", significant (Table S6). Not "robust", and no claim for Spider test under a test suite: it has no official one, and its numbers under the suite generated for it stay in the notes (2026-11-30). The suite is ours: the Supplementary Materials say how it was generated and how far it agrees with the official suite on Spider dev (`\fact{suite.calib.agreement_ex_correct}` 99.34% of the `\fact{suite.calib.ex_correct}` 20,977 predictions correct under EX, at 100 variants; 99.54% over all 29,986 is not the figure to print) |
| C5 | Where the removed execution errors go (main session, 2026-11-28) | Outcome of each question with FedAvg SFT and with the method at 4 rounds, `\fact{moved.<set>.<with FedAvg SFT>.<with the method>}`. BIRD dev: of the 268 execution errors of FedAvg SFT, 75 become correct, 107 run and return an incorrect result, 86 stay; Spider test: of 173, 67 become correct, 51 return an incorrect result, 55 stay. Notes only: of the 153 questions only the method answers correctly on BIRD, 75 were execution errors and 78 incorrect results; on Spider of 150, 67 and 83. Place and size (owner, 2026-11-28): one sentence in Section 5.2 | BIRD dev, Spider test | Counts, no causal word: "of the execution errors of FedAvg SFT, N are answered correctly by the method and M execute and return an incorrect result". It reads C1 and C2 together and is no claim of its own on accuracy |
| C6 | The change holds at every client (owner, 2026-11-28) | On the samples of the labeling step, which each client draws for its own training questions (`audits/protocol_v2/<root>/<arm>/round_<r>/client_<c>_pairs_stats.json`; `samples_correct` and `samples_exec_error` over `samples`). From the samples drawn from the FedAvg SFT model after the warm-up rounds (`dpo/round_1`) to those drawn after one preference round (`dpo/round_2`), the share of correct samples rises at each client by `\fact{clients.bird.correct_gain_min}` 18.0 to `\fact{clients.bird.correct_gain_max}` 22.9 points on BIRD (clients 1 to 5: 37.9, 29.2, 33.5, 30.0, 31.3 to 59.0, 47.9, 56.4, 48.0, 51.8) and 10.5 to 13.8 on Spider (74.5, 75.2, 67.9, 71.0, 71.5 to 85.0, 85.9, 81.7, 84.4, 84.4); the share of execution errors falls by `\fact{clients.bird.error_fall_min}` 23.5 to 29.4 points on BIRD (31.1, 37.4, 36.8, 38.4, 29.8 to 6.3, 10.0, 8.2, 9.0, 6.3) and 7.5 to 12.3 on Spider (12.7, 11.0, 14.1, 18.9, 13.7 to 4.3, 3.5, 4.3, 6.6, 5.6). On BIRD, after one round without the preference term (`rft/round_2`, whose round 1 has the same samples): correct 47.7, 38.0, 43.4, 38.8, 40.1, a rise of `\fact{clients.bird.rft.correct_gain_min}` 8.8 to 9.9; execution errors 20.0, 27.1, 25.7, 26.2, 20.1, a fall of 9.7 to 12.2. The ranges are taken from the shares as Table S8 prints them; the generator stops if a client does not rise, does not fall, or gains less with the preference term than without it. Spider has no committed `rft/round_2`, and its cells stay blank. Place: three sentences in Section 5.2 and Table S8 (Section S8 of the Supplementary Materials) | BIRD train and Spider train, the clients of the two main setups, at the first preference round | "at every client", on the clients' training questions, stated as a measure of the labeling step, not as EX. No test, so no significance word. Not "the gain is the same at every client", and nothing about evaluation EX per client. The cosine of the client updates and the share of questions without a correct sample are not printed |
| C7 | What execution can label differs by client (owner, 2026-11-28, third revision) | From the samples of the first preference round on Spider train (`fedpref_sftr2_ddlrows_alpha01_s0/dpo/round_1/client_<c>_pairs_stats.json`): client 4 has `\fact{clients.spider.4.no_rows}` 1,648 of its `\fact{clients.spider.4.questions}` 3,479 training questions on databases without rows; of its `\fact{clients.spider.4.mixed}` 2,276 questions with correct and incorrect samples, `\fact{clients.spider.4.mixed_no_rows}` 1,098 are on such databases and give no pair, so `\fact{clients.spider.4.paired}` 1,178 yield pairs. Client 3 has `\fact{clients.spider.3.no_rows}` 111 such questions (81 of its 1,205 mixed ones), and the other `\fact{clients.spider.no_rows_none}` 3 clients none; no client of BIRD train has any (the generator stops if one has). Place: two sentences in Section 5.2 after C6 | Spider train, BIRD train, first preference round | Stated as counts and as what it means for the method: a client contributes pairs where execution informs, and its weight in the server average, its pair count, reflects this. Section 3 states that a question on a database without rows gives no pair. No claim on accuracy per client |

### D. Breadth (Section 5.4; Tables 5, 6, 7)

| # | Claim | Values and macros | Holds on | Ceiling |
|---|---|---|---|---|
| D1 | A smaller model | Qwen2.5-Coder-0.5B: `\ex[qwen05]{spider}{k2}{4}` 66.19 against 64.09, `\gain[qwen05]{spider}{fedavg}{4}{k2}{4}` +2.10, padj 0.0056 (Table 5) | Spider test | "also above FedAvg SFT, by a smaller margin", significant |
| D2 | A model of another family (DeepSeek-Coder-1.3B) | `\ex[dsc13]{spider}{k2}{4}` 76.20 (`64187e79`) against FedAvg SFT 70.80 (`04a21ef1`), `\gain[dsc13]{spider}{fedavg}{4}{k2}{4}` +5.40 (184 questions against 68, padj 3.2e-13, Table 5). Notes only: at 3 rounds 75.08 against 70.80 (+4.29, p 2.0e-9); FedAvg SFT round 4 equals round 3 (58 questions against 58). Not run on BIRD (owner, 2026-11-28): Table 5 is a Spider table (writer's choice, 2026-11-28: its BIRD block would hold one row that repeats Table 3) | Spider test | "also above FedAvg SFT with a model of another family", significant; Section 5.4 gives its gap in points beside that of the 0.5B. No claim that the gain grows or shrinks with the model: three models, one seed each |
| D3 | Other federated setups on BIRD train (IID, alpha 0.5 with 5 and with 10 clients), each read on BIRD dev (owner, 2026-11-29: the setups run on the main dataset) | waits | BIRD dev | until then the paper has two setups, both at alpha 0.1 with 5 clients |
| D4 | The gain holds on perturbed questions and under test-suite accuracy | EX gain at 4 rounds: Spider dev `\gain{spiderdev}{fedavg}{4}{k2}{4}` +2.51 (p 0.021), Syn +3.87 (p 6.3e-4), Realistic +2.75 (p 0.10), DK +3.92 (p 0.017). Test-suite accuracy: dev `\tsgain{spiderdev}{fedavg}{4}{k2}{4}` +2.42 (p 0.027), Syn +3.67 (p 4.2e-4), Realistic +3.34 (p 0.036) | Spider dev, Syn, Realistic, DK | "Above FedAvg SFT on all four sets and under both metrics"; significant after correction on Spider-Syn only. Not "robust": both models lose about 15 points from Spider dev to Spider-Syn |

### E. Cost (Section 5.5; Table 8)

| # | Claim | Values and macros | Ceiling |
|---|---|---|---|
| E1 | No added communication | The same adapter in every round of either kind: `\fact{cost.bird.adapter_mb}` 73.9 MB per client per round. Samples, labels and pairs stay at the client | as stated |
| E2 | The cost is client compute, printed as GPU time and label time apart (owner, 2026-11-27) | Minutes for the five clients of a round on one RTX A5000. GPU time is sampling and training. BIRD: a FedAvg SFT round `\fact{cost.bird.sft.train_min}` 173; the preference rounds 28 + 282 = `\fact{cost.bird.pref1.gpu_min}` 310 and 28 + 195 = 223, `\fact{cost.bird.pref1.gpu_ratio}` 1.8 and 1.3 times an SFT round. Spider: 124; 18 + 183 = 201 and 18 + 88 = 106, 1.6 and 0.9 times. The label step is SQL executed on the CPU; its figure is the elapsed time of the step on `\setting{pref.label_threads}` 16 threads, not CPU time: `\fact{cost.bird.pref1.label_min}` 159 and 168 min on BIRD, 3 and 3 on Spider. Over the four rounds the method takes 879 GPU minutes on BIRD against 692 for FedAvg SFT (5 SFT rounds: 865), and 555 against 496 on Spider (5 SFT rounds: 620). Pairs fall from the first preference round to the second (BIRD 11,754 to 7,066; Spider 8,026 to 3,354) | "A preference round takes 1.3 to 1.8 times the GPU time of an SFT round on BIRD and 0.9 to 1.6 times on Spider; executing the sampled queries on 16 CPU threads adds 159 and 168 minutes on BIRD and 3 on Spider." No figure adds the label step to the GPU time, and none is called "client time". The times are the five clients one after another on one card, not the wall-clock time of a federation. The rows are compared at equal rounds, that is, equal communication; A2 is the answer to "FedAvg SFT with more rounds", and on Spider the fifth FedAvg SFT round is a comparison at more GPU time for the baseline |

## 4. Wording that has to survive revision

Owner, 2026-11-28: the paper presents what supports the method; finding
weaknesses is the reviewer's work. Everything it prints stays true, no
number changes, and no claim goes above its ceiling (the "never"
wordings below and in section 3 still hold). A caveat, a non-significant
side result, an untested reading or an unfavourable number from outside
is printed only where a claim would be false or would mislead without
it. Where a Ceiling of section 3 says that such a result is "said
beside" a claim, it now stays in the tables and the notes: the 3-round
EX tests of A4 on BIRD, A6 and B4, the Spider rows of B1 and B2, B3 on
BIRD and the +0.65 of the NLL term with fixed pairs, the incorrect
results of B4, "by a smaller margin" of D1, the fall from Spider dev to
Spider-Syn of D4, the Spider-DK row of B5, and C2 outside Section 5.2.

1. The label needs the gold SQL: a sampled query is correct when its
   result equals the result of the gold SQL on the client's database.
   Never "without gold SQL", "unlabelled", "self-supervised", or
   "execution shows whether an answer is right".
2. One training seed. The paper states differences in points; the
   exact McNemar tests of the headline comparisons, Holm-corrected over
   their one table, are in the Supplementary Materials (owner,
   2026-11-29). The paper has no
   rows of another seed so far, and Section 6 states one run as a
   limitation. Seeds 1 and 2 of the two main BIRD rows are queued
   (owner, 2026-12-01); this limit and Section 6 are revised when they
   are read.
3. BIRD numbers are on BIRD dev; its test set is not public. No number
   is called held-out, on either dataset.
4. B1 and B2 are stated for BIRD.
5. No EX gain is claimed for the warm-up rounds on Spider, and none
   for the weights of the average. The effect of the warm-up rounds is
   stated after 4 rounds, as every result of the paper (B5, C4), never
   from rows of unequal total rounds: under test-suite accuracy on the
   four sets with a suite, under EX on BIRD dev, and on the share of
   EX-correct predictions that a suite rejects. Since 2026-11-30,
   12:50 (the read of `bird_k0/round_4`) the abstract and the
   conclusion state it in points ("without the warm-up rounds,
   test-suite accuracy is 3.72 and 3.20 points lower" on BIRD dev and
   Spider dev), and the introduction gives the same two numbers with
   the share as their reason; before, these places carried the share
   alone ("the warm-up rounds keep the share close to that of FedAvg
   SFT"), which still holds on every set and after every round scored.
   Since 2026-12-01 (owner) these places give EX on BIRD dev and TS on
   Spider dev: "3.06 EX points lower on BIRD dev and 3.20 TS points
   lower on Spider dev".
   No sentence there says that EX is unchanged (owner, 2026-11-30: no
   defensive writing, `AGENTS.md`, Writing). The paragraph of
   Section 5.3 gives EX on BIRD dev after 4 rounds in points,
   Section 5.5 defines the "rejected share" (the share of the
   predictions correct under EX that the test suite rejects; the one
   name for it, used from there on) and gives it and then TS at 4
   rounds, and the Discussion names both differences without their
   numbers and gives the reading. The shares by round are notes only
   since the reviewer's read of 2026-11-30, 13:04 (no table prints them).
6. C2: wrong results do not fall against FedAvg SFT.
7. "To our knowledge" on the first contribution, and its scope is
   federated training for Text-to-SQL. FL4SP is the earlier federated
   Text-to-SQL work (SFT). Verifier-driven federated training exists
   for math and code, federated DPO on fixed preference datasets
   (OpenFedLLM),
   and the same sample, label and DPO + NLL loop centrally (CodeLutra):
   the paper says so once, in the text of Section 2.2, cites CodeLutra
   at the objective in the Method section, and names in the
   implementation subsection (4.4 in the PDF) the settings of the
   preference rounds that follow it. The paragraph of Section 2.2 credits
   it without a step-by-step account (owner, 2026-11-28, third revision): it
   is named the closest work and cited; one sentence says what it does
   (at one site, execution-labeled samples of the current model, a DPO
   term and a likelihood term, several iterations) with its reported
   finding on the likelihood term, which the paragraph before needs; one
   sentence states the method in federated terms (labels at each client
   on databases the server never sees, a communication round as one
   iteration for all clients with the global model as common reference,
   the server average by pair counts, the start from FedAvg SFT warm-up
   rounds). Its sample count, its reference model, the renewal at every
   iteration and the small differences (pairs per question, the token
   mean of the NLL) are not printed there, and Section 2.2 no longer
   points to Section 4.4. Table 1 lists federated methods
   only (Zhang et al., FedDPO, PubSwap, Fed-GRPO and the method) and
   stands in Section 2.3 (owner, 2026-11-28); Liu et al., ExCoT and CodeLutra
   are described in the text of Section 2.2 and are not rows of it. No other section
   compares the method with CodeLutra: its novelty is stated against
   FedAvg SFT and federated DPO as published, and the paper does not
   say that the method takes its parts from CodeLutra (owner,
   2026-11-27).
8. Privacy is that data stay at the client. No claim about differential
   privacy or about what an adapter reveals.
9. No "state of the art". Every comparison is inside one setup: the
   same model, prompt, decoding and rounds.
10. "Federated Text-to-SQL" means federated training of the model, said
    once in the introduction.
11. The cost figures are sums over five clients run on one card.

## 5. Limitations the paper states (Discussion)

Owner, 2026-11-28 (second revision): the last paragraph of the
Discussion states the scope and future work, three items, each once.

1. The method needs a gold SQL query for each training question and
   databases on which the client can execute queries.
2. The federations studied have at most ten clients, all of which take
   part in every round; partial participation is future work.
3. Privacy is data isolation; differential privacy is future work.

Notes only, ready for a reviewer (not printed as limitations): each
model comes from one training run (Section 4.4 gives the seed as a
setting) and each setup from one draw of the partition; an execution
label, like EX, is a match of results on one database, and test-suite
accuracy measures this at evaluation, not for the training labels; the
McNemar test covers the variation over evaluation questions, not
between training runs; what an adapter or a pair count reveals; client
compute (a result of Section 5.5, E2); model sizes of 0.5B to 1.5B with
LoRA and SQLite benchmarks in English; the number of warm-up rounds as
a setting, and the smaller gain of the 0.5B model (stated in Section
5.4 as a result, D1).

## 6. Term sheet and notation

The terms and the notation of the paper are in `TERMS.md`, a glossary
that holds no lab word, date or decision; those are here. The owner
revised the terms on 2026-11-26 to the terms of the field: the labels are
"correct" and "incorrect", the two kinds of incorrect query are
"execution error" and "incorrect result", the model generates a query,
a client samples and executes. Sections 1 to 5 above keep the words
they were approved in; the paper states them in the terms of `TERMS.md`.

Lab words, which the paper never uses, and what stands for each:

| Lab word | Paper |
|---|---|
| student | the model |
| base student | the pretrained model |
| small model | small language model (SLM), with its parameter count at first use; not in the title or the name of the method |
| right, wrong | correct, incorrect |
| wrong result | incorrect result |
| DPO round | preference round |
| k2, FedPref | `\method` |
| fedavg, bird_sft | FedAvg SFT |
| SFT stage, k | warm-up rounds |
| DPO + NLL round | preference round |
| err, wr | execution error, incorrect result |
| I1 | on-policy pairs |
| feddpo | FedDPO |
| RFT | the method without the preference term |
| arm, line | a row of a table (no term) |
| bird, spider, syn, ... | the evaluation sets by name |

## 7. Decided (owner, 2026-11-26)

1. Owner, 2026-11-29: no result table prints a p, and Section 4 has no
   subsection on the test (the papers of the journal report differences
   in points). One table of the Supplementary Materials (`tab:tests`)
   holds the exact McNemar tests of the headline comparisons, with the
   Holm correction over its rows as the one family; one sentence of
   Section 5.1 points to it. Every other comparison is stated in points
   and counts, without a p and without a significance word. This
   replaces the per-table families of 2026-11-26 and 2026-11-28.
2. Table 4 keeps a BIRD block and a Spider block until the BIRD rows of
   B3, B4 and B5 are read. B1 is worded for BIRD either way.
3. Table 7 has a row for the method without warm-up rounds and its test
   against the method, on every set of the table. Table 4 has the row
   "No warm-up rounds" in its block of 4 rounds, on BIRD dev and Spider
   test (2026-11-30, after `bird_k0/round_4`; before, on BIRD dev at
   3 rounds, owner, 2026-11-29).
4. (Removed on 2026-12-01, owner: C3 and Table S7 left the paper.)
   C3 is a result of the paper, written by `paper_numbers.py` from the
   committed predictions; it stands in Section 5.2 in two sentences,
   with its counts under the test suite, and its counts by round in
   Table S7 (owner, 2026-11-28).
5. The names of section 6 stand: "warm-up round", "preference round",
   "FedDPO" for the published baseline. The labels and the verbs
   were revised the same day (`TERMS.md`).
6. The first contribution is worded as in section 2.
7. The second contribution names what leaves a client exactly: the
   adapter and the count that weights it.
8. The method constructs two pairs per question, and the paper gives
   the reason in Section 3.6: the number of pairs sets the length of
   local training. The ten pairs of CodeLutra are named beside it in
   Section 4.4, not in the Method section (owner, 2026-11-27). No claim
   on accuracy at other numbers of pairs; none was run.
9. The numbers of questions that yield pairs and of pairs per round are
   columns of Table 8 (E2) and are read in Section 5.5. Changed with
   the outline of 2026-11-27 (owner): Section 3.2 states once the share
   of questions that yield preference pairs at the first
   preference round (`\fact{cost.bird.pref1.paired_pct}` 62.3% on
   BIRD); the counts by round stay in the cost table.
