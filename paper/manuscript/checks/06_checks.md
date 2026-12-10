# Checks: Sections 7 and 8, Discussion, Conclusion

What stays true whatever the draft says: facts and the bounds of claims.
It is read before the section is written and when it is checked; remarks
on the wording of a draft are not kept here.

Section numbers are those of the present paper (7 Discussion, 8 Conclusion; neither has subsections). Paragraph ids (`%% P 7.1` to `%% P 7.4`, `%% P 8.1`) are comment markers in the `.tex`, not headings. Section 7 has four paragraphs: the hypothesis and the preference term (P 7.1); the two roles of gold SQL, warm-up and renewal (P 7.2); the relation to Zhai et al. (centralized) and to pooled gold SQL (P 7.3); scope and future work (P 7.4). It does not repeat the one-site comparison (6.3 and Table 5 only). Section 8 has two paragraphs.

## 1. Facts about our work

- The method has 2 preference rounds among its T = 4 rounds and is not trained further; only the variant without warm-up rounds has more.
- Against FedAvg SFT at 4 rounds, the paper states the counts of execution errors (Table 2, last column; 6.1, P 6.1.4) without a test; incorrect results are not stated (owner, 2026-11-28). Notes only: execution errors, BIRD dev 182 questions fail only with FedAvg SFT and 42 only with the method (p = 5.8e-22), Spider test 118 and 29 (p = 6.2e-14); incorrect results, BIRD dev p = 0.007 (156 and 111), Spider test p = 0.37 (111 and 97). (owner, A31)
- Cost: as in `01_checks.md`.
- The counts of pairs by kind of incorrect sample are in `generated/results.md` (`pairs`), not in a table of the paper or of the extended results.

- From the reviewer's reads of Sections 3 to 5, for the limitations (notes only, not printed): the generated suite of BIRD dev is compared with an official suite on Spider dev only, since BIRD has none; each row is one training run (the two main BIRD rows have three seeds), so the tests do not cover the variation between runs; a gold SQL query over the time limit leaves a question without labels, and that count differs between runs (30 to 92 of 9,428 on BIRD); a comparison at more GPU time for the baseline exists on Spider only; with two preference rounds the pairs and the reference are renewed once.

## 2. Facts about cited papers

- Zhai et al. (ExCoT) is the one paper Section 7 cites (P 7.3): a centralized result, DPO on pairs of reasoning traces labeled by executing each trace's final SQL, stated as their report with no number and no ranking against the method. Its facts are in `02_checks.md` and `02_related_table1_rows.md`, section 4.

## 3. Claims: strength, scope, what waits

- The preference term is compared at equal rounds after 4 rounds (Table 5, row "No preference term": both preference rounds without it) and after 3 rounds in the extended results. P 7.1 reads it as reducing execution errors on both benchmarks (B4); what the second preference round changes is not attributed to its pairs.
- The last paragraph of the Discussion (P 7.4) is a statement of scope and future work (owner, 2026-11-28): gold SQL for each training question and a database on which queries can run at each client; a label, like EX, compares results on one database; English questions and SQLite databases; at most ten clients, all participating in every round; questions, databases and execution results stay local. Future work: partial participation, differential privacy for adapter uploads, aggregation that accounts for differences in the clients' pairs. One training run, one draw of the partition, chance matches of execution labels and the measure of the training labels are notes for a reviewer, not printed.
- P 7.1 opens with the two roles of gold SQL and reads the gain over FedAvg SFT on both benchmarks as support for the hypothesis of Section 1 (P 1.4). P 7.2 gives the reading of warm-up (more questions with a correct sample; the higher Spider TS with warm-up interpreted as answers that stay correct across test-suite variants, marked "we interpret") and of renewal (the training signal tied to the current errors), and names the BIRD dev ablations.
- The conclusion states what the method lets clients do (with the same upload size), the two gains (5.02 on BIRD dev, mean of 3 seeds; 3.49 on Spider test), the halving of execution errors, the finding on local execution labels against pooled gold SQL, and closes with one next step: checking candidate queries against the gold result on several versions of the local database (the principle of test-suite evaluation). It does not name partial participation or differential privacy (they are in P 7.4), and it states neither incorrect results nor one training run.
- C3 (correct predictions by form of query) is not in the paper.
- P 7.3 reads A5 on both benchmarks: the EX gain from local execution labels is larger than the gain from pooling the gold SQL for centralized SFT (owner, 2026-11-28; centralized SFT rows committed on both benchmarks).
- Model size is not stated as a limitation (owner, 2026-11-28): the models are named in 5.5, and the smaller gain of the 0.5B model is in 6.2 (P 6.2.3) and Table 3.
- Section 7 does not read the control (B9); 6.3 (P 6.3.1) states it at 4 rounds.

## 4. What the section carries for other sections

Nothing.

## 5. Labels, floats and formulas

Other sections and the generated tables refer to these labels. `make inventory` lists the macros and
citation keys by section.

### `sections/07_discussion.tex`

Headings and labels:

- `\section{Discussion}` `sec:discussion` (no subsections (owner, 2026-11-28))

### `sections/08_conclusion.tex`

Headings and labels:

- `\section{Conclusion}` `sec:conclusion`
