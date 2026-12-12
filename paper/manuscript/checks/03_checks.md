# Checks: Section 3, Methodology, including Fig. 2 and Algorithm 1

What stays true whatever the draft says: facts and the bounds of claims.
It is read before the section is written and when it is checked; remarks
on the wording of a draft are not kept here.

The current five-section manuscript follows `OUTLINE.md`. Older section and paragraph numbers below refer to the eight-section draft. See `CLAIMS.md` for current locations.

## 1. Facts about our work

- Section 3.6. In `fedls_sql/preference/pairs.py`, lines 202–208, the client draws from the correct and incorrect pools separately. Each draw of M entries uses `sample` without replacement when the pool is large enough and `choices` with replacement otherwise. The two sequences are zipped in order.
- What leaves a client in a round: the adapter and one integer, its aggregation weight (the number of questions in a warm-up round, the number of pairs in a preference round), and nothing else. Questions, databases, gold SQL, samples, execution results, labels and preference pairs stay at the client (4.7, P 4.7.2; `CLAIMS.md`, contribution 2).
- The NLL term is averaged over the tokens of the correct sample (Eq. 11 divides by $\lvert y^{+} \rvert$). With the same lambda it weighs less against the preference term than a summed log-likelihood would, by a factor of the length of the sample.
- An empty sample is an incorrect sample under the general rule (4.4: an execution error when SQL extraction fails); it needs no rule of its own in the text.
- The reason for warm-up rounds, in counts: questions without a correct sample when the first preference round samples are, on BIRD, 4,035 of 9,428 with the pretrained model and 2,698 after 2 warm-up rounds. On Spider, of the questions on databases with rows: 1,016, then 557. "More questions yield pairs" holds on BIRD only (4,857 to 5,877); on Spider the questions that yield pairs fall (4,454 to 4,013). The fall on Spider comes from the questions whose samples are all correct (databases with rows): 1,427 with the pretrained model, 2,327 after 2 warm-up rounds; on BIRD 156 and 416. The pretrained-model counts of questions that yield pairs and of all-correct questions have no macro and are not printed (round records of the first preference rounds, `pair_stats`).
- The four kinds of question at the first preference round are macros by number of warm-up rounds (`\fact{warmup.<set>.k<n>.paired|all_correct|no_correct|no_label}`, databases with rows; the generator stops if they do not add up). Section 4.2 gives the reason for warm-up on BIRD (questions without a correct sample, among those with at least one labeled sample, 4,035 to 2,698); there is no Spider sentence, and no sentence says that warm-up raises the number of pairs in general. $T_w$ is a setting; the case $T_w = 0$ is the row "No warm-up rounds" of Tables 4 and 5, and $T_w = 3$ is in the extended results only.
- Samples cut at the token limit, not executed: BIRD 37 and 112 of 94,280 in the two preference rounds of the main row, Spider 18 and 38 of 86,590; under the pretrained model 8,947 on BIRD and 1,663 on Spider (`\fact{train.*.truncated.pref*}`, `\fact{warmup.*.truncated}`). 4.4 (P 4.4.1) leaves truncated samples unlabeled.
- A question of BIRD train counts as over the time limit on its gold SQL query when the gold alone meets the 30 s budget or takes more than half of it (`sql_exec.run_question`: `2 * gold_seconds > budget`). The half-budget test uses the elapsed time of a completed run, with no second run, so the count depends on the load of the machine (30, 87 and 92 in three label steps). The paper states only that a question whose gold SQL fails or times out is left unlabeled (4.4, P 4.4.1); the half-budget rule and the counts are in the extended results, "Execution labels and time limits".
- The adapter has 18,464,768 parameters (rank 16 on the seven projection matrices of 28 layers) and is stored in 32-bit floats: 73.9 MB. The frozen model is in bfloat16.
- The adapter starts at the PEFT default (`get_peft_model` with `LoraConfig`, `fedls_sql/training/lora_trainer.py`): its update is zero, so the model with the initial adapter is the pretrained model; a preference round without warm-up samples from the pretrained model, and its clients start from one shared new adapter (`fedls_sql/federated/pref_rounds.py`). 5.5 says "a shared LoRA initialization".
- The log-probabilities of the reference model are computed once per pair, before the first update of a round (`fedls_sql/training/dpo.py`).
- Local training on the pairs is not an added cost in every round: the second preference round on Spider takes 0.9 of the GPU time of a FedAvg SFT round. What a preference round adds in kind is sampling and execution (4.7, P 4.7.2).
- Two pairs per question: the reason the text gives is that M pairs per qualifying question give each question equal weight in a local epoch (4.5, P 4.5.1); the paper has no ablation over M.
- Fig. 2 (the overview of the framework), as committed: the server box reads "FedAvg, weighted by number of questions (warm-up) or of pairs (preference)"; the arrows carry "Global model θ^{t-1}" down and "Adapter θ_k^t and count" up; a warm-up box (prompt, NLL to gold SQL, "as in FedAvg SFT: gold SQL is the training target"); a preference box with four steps (Sample, "N = 10 samples per question, from θ^{t-1}"; Execute, "execution label"; Pair, "correct over incorrect"; Train, "ℓ = L_DPO + λ L_NLL", "reference = θ^{t-1}"); the footer "Questions, gold SQL and databases never leave the client". The number of warm-up rounds is not typed in the figure.
- Counts of questions without a correct sample (4,035, 2,698; Spider 1,016, 557) are the questions whose labeled samples are all incorrect. Questions without labels (gold SQL query fails or exceeds the time limit) are not among them: on BIRD 380 for the pretrained model and 437 at the first preference round of the main row (350 that fail, 30 and 87 over the limit). BIRD, first preference round: 416 all correct + 5,877 with both labels + 2,698 all incorrect + 437 without labels = 9,428.
- "No query is executed on the database" is false on Spider: the prompt builder reads up to three rows per table with `SELECT * FROM t LIMIT 3` (`fedls_sql/data/spider.py`, `_ddl_rows`), and the printed prompt shows that statement. True on both datasets: FedAvg SFT executes neither the gold SQL query nor a query of the model, and no execution result enters its loss. (claim audit, 2026-11-28)
- Time limit of the labels on BIRD: one 30 s budget for the sample followed by the gold SQL query; the gold runs once per question and its seconds count in every pair. Budget reached while the sample runs: execution error, incorrect. Sample completed and budget reached while the gold runs: no label (`fedls_sql/preference/sampling.py`, `is_gold_timeout`). Spider: 60 s for each query.
- The number of pairs of a client is M times the number of its questions that yield pairs, after the exclusion of the databases without rows: Spider, first preference round, 5,192 questions with both labels, 8,026 pairs = 2 x 4,013. Identical samples are not merged before the draw; a question with one sample of a label has it in both pairs.
- A question without pairs is not trained on in that preference round (neither term; 4.5, P 4.5.1): 3,551 of the 9,428 BIRD questions at the first preference round (416 all correct, 2,698 all incorrect, 437 without labels).
- A client without pairs neither trains nor uploads (`fedls_sql/federated/pref_rounds.py`); Algorithm 1 shows it (the test on $\mathcal{P}_k^{t} \neq \emptyset$, "otherwise send no update", weight $p_k^{t} = 0$) and 4.7 (P 4.7.1) states it; no client was without pairs in any committed round.

## 2. Facts about cited papers

- Sections 3 and 4 state no fact about CodeLutra: they cite it once, at the objective (4.6, P 4.6.1, with Pang et al.), and compare nothing. The facts about it are in `02_checks.md` and `04_checks.md`.
- The NLL term of Pang et al. is also length-normalized (fact row K.1 of `02_related_rows.md`).
- OpenFedLLM on pairs and the reference model: as in `02_checks.md`.

## 3. Claims: strength, scope, what waits

- Position of the method (owner, 2026-11-27): the framework and each component are motivated against federated SFT and federated DPO as published (FedAvg SFT learns from the gold SQL query alone and never executes a query on the client's databases, which enter only the prompt (on Spider with up to three rows per table); FedDPO keeps the pairs and the reference model of its first round and has no NLL term). No section compares the method with CodeLutra or presents a component as a difference from it; the settings of the preference rounds are given by value in 4.1, 4.3, 4.6 and 5.5, with no source named.
- Evidence of each component (Sections 3 and 4 report no result of a trained model; the one count is the warm-up count of 4.2): client-side execution labeling with the preference objective, A1 and A4 (+6.19 and +3.49 over FedAvg SFT at seed 0; one preference round against one more SFT round); the preference term, B4 (at 4 rounds -3.52 EX on BIRD dev and -1.26 on Spider test without it; execution errors 228 against 128 and 126 against 84); the NLL term, B3 and B10 (+0.65 on BIRD dev with either pairs; +4.71 on Spider test with fixed pairs and reference); renewal of pairs and reference, B1 (+2.61 on BIRD dev, level on Spider test); warm-up, B5 (+3.06 EX on BIRD dev, TS on the three Spider sets, Spider test EX level); aggregation weights, B6 (no difference; not in the paper). The ablation rows carry no test. A component is given the property its definition confers; a gain is attributed to it only at the strength of its row.
- "First" and "to our knowledge" belong to Section 1.

## 4. What the section carries for other sections

- Section 3.1 defines EX and the comparison rule ("under the benchmark's comparison rule"); 4.4 labels samples by extracting the SQL and executing it under the same rule. How the SQL is extracted is in the extended results ("Execution labels and time limits", SQL extraction) and in the repository.
- The two time limits of evaluation are in 5.4 (P 5.4.1); 4.4 says that a timeout is an execution error and that a gold timeout leaves the question unlabeled. The mechanics of the time limit of the labeling step (BIRD: one budget for the sample and the gold SQL query; Spider: one limit per query) are in the extended results only. The adapter configuration and the settings of local training are in 5.5.
- That a client must be able to execute SQL on its databases is said in Section 7 (P 7.4).

## 5. Labels, floats and formulas

Other sections and the generated tables refer to these labels. `make inventory` lists the macros and
citation keys by section.

### `sections/03_preliminaries.tex`

Headings and labels:

- `\section{Preliminaries}` `sec:preliminaries`
- `\subsection{Problem formulation}` `sec:formulation`
- `\subsection{Federated averaging with LoRA}` `sec:fedavg-lora`
- `\subsection{Direct preference optimization}` `sec:dpo`

Equations: (1) `eq:goal`, the adapter that maximizes expected EX; (2) `eq:round-obj`, $F^{t}$; (3) `eq:aggregation`, $\theta^{t} = \sum_k p_k^{t} \theta_k^{t}$; (4) `eq:sft`, the token-normalized NLL on gold SQL; (5) `eq:dpo`, $L_{\mathrm{DPO}}$.

### `sections/04_method.tex`

Headings and labels:

- `\section{Method}` `sec:method`
- `\subsection{Overview}` `sec:overview`
- `\subsection{Warm-up rounds}` `sec:warmup`
- `\subsection{Sampling from the global model}` `sec:sampling`
- `\subsection{Execution labeling}` `sec:labeling`
- `\subsection{Pair construction}` `sec:pairs`
- `\subsection{Local objective}` `sec:objective`
- `\subsection{Aggregation and communication}` `sec:aggregation`

Floats:

- figure `fig:overview`, from `figures/fig_method_overview.pdf` (Fig. 2)
- algorithm `alg:method` (Algorithm 1; declared at the head of 4.5)

Equations: (6) `eq:sample`, $Y(x)$; (7) `eq:label`, $c(y)$; (8) `eq:label-sets`, $Y^{+}(x)$ and $Y^{-}(x)$; (9) `eq:qualifying`, $\mathcal{Q}_k^{t}$; (10) `eq:pairs`, $\mathcal{P}_k^{t}$; (11) `eq:loss`, $\ell = L_{\mathrm{DPO}}(\cdot, \pi_{\theta^{t-1}}) - (\lambda / \lvert y^{+} \rvert) \log \pi_\theta(y^{+} \mid x)$; (12) `eq:client-obj`, the mean of $\ell$ over $\mathcal{P}_k^{t}$.

Algorithm 1 has: the broadcast of $\theta^{t-1}$; local training on $\mathcal{D}_k$ with Eq. (4) in warm-up rounds, upload of $\theta_k^{t}$ and $n_k$; in preference rounds, $N$ samples from $\pi_{\theta^{t-1}}$, labeling by execution, $M$ pairs per question of $\mathcal{Q}_k^{t}$, and, when $\mathcal{P}_k^{t}$ is not empty, local training with Eq. (12) and $\pi_{\mathrm{ref}} = \pi_{\theta^{t-1}}$, upload of $\theta_k^{t}$ and $\lvert\mathcal{P}_k^{t}\rvert$; normalized weights $p_k^{t}$ from the uploaded counts ($0$ for clients without pairs) and the average of Eq. (3).

The equations and the algorithm agree with the code facts of part 1 (token mean of the NLL per sequence, reference log-probabilities computed once per pair before the first update, weights by question count or pair count, no upload from a client without pairs). The present forms of Eqs. (1) to (12) were not re-read line by line against the code after the rewrite of the prose.
