# Checks: Section 4, Experimental setup, Appendices A and B

What stays true whatever the draft says: facts and the bounds of claims.
It is read before the section is written and when it is checked; remarks
on the wording of a draft are not kept here.

Section numbers in this file are those of version 1 (1 Introduction, 2 Related work, 3 Method, 4 Experimental setup, 5 Results, 6 Discussion, 7 Conclusion). In version 2 the Method of version 1 is Sections 3 (Preliminaries) and 4 (Method), and Sections 4 to 7 of version 1 are Sections 5 to 8; the subsections of version 2 are in `OUTLINE.md`, section 1. A number already written for version 2 says so.

## 1. Facts about our work

- Questions that yield no pair. Two classes yield none in any round: questions on databases without rows, and questions whose gold SQL query fails or exceeds the time limit (Section 4.2 prints the two BIRD counts of gold SQL queries over the time limit, 87 and 92). Questions whose samples are all correct or all incorrect yield none in that round only; the two classes are not all the questions without pairs.
- Spider train, 8,659 questions: 1,759 on databases without rows, 3 with a failing gold SQL query; of the 6,900 on databases with rows, after 2 warm-up rounds 4,013 yield pairs, 2,327 have correct samples only and 557 have no correct sample.
- The Spider test-suite parser: the share of queries it cannot read was measured on BIRD dev (85%). BIRD train was not measured (its databases are not on the Mac); a count of queries with syntax outside the Spider grammar gives 2,319 of 9,428, a lower bound. "Most queries of BIRD train" is not supported; "many queries of BIRD" is. (open, A39)
- The generated suite of BIRD dev stays in the notes (`AGENTS.md`, The project); the paper prints TS under the official suite alone. The facts below are kept for a reviewer. The suite and its agreement with the official suite on Spider dev are macros (`\fact{suite.*}`, from the two committed summaries): 100 variants of 11 databases; 1,452 of 1,534 questions with a variant that counts; on Spider dev 99.54% agreement over 29,986 predictions (29 files), 96.65% of the 2,267 official rejections rejected, 62 predictions rejected by ours only.
- SQL extraction, the same for evaluation and for the labels (`fedls_sql/prompts/builder.py`, `extract_sql`): cut at the first semicolon, body of a fenced block when there is one, text before the first SELECT dropped, a WITH clause kept; an output without SELECT is executed as it is.
- The server averages the two LoRA factors separately (`aggregate_round`, factor-wise FedAvg), not their product. Section 4.4 states the setup value only; the remark that this does not average their product is not printed (owner, 2026-11-28).
- Training details a reader needs to repeat the runs, for Section 4.5 or Appendix B: weights in bfloat16 on the GPU (`fedls_sql/models/student.py`); an update is the mean of 16 examples (SFT) or 16 pairs (preference rounds) through gradient accumulation, and the token mean of the NLL is taken per sequence (`lora_trainer.py`, `dpo.py`); the log-likelihoods of the reference model are computed by the training code on the same model class, not by the sampling engine, and LoRA dropout is 0 in a preference round, so $m_\theta = 0$ holds at the first update.
- The 350 BIRD training questions whose gold SQL query fails are the same in every run; the gold SQL queries over the time limit differ by run (30 under the pretrained model, 87 and 92 in the two preference rounds of the main row), since the limit is elapsed time.
- Time limit and the load of the machine (`fedls_sql/eval/sql_pool.py`, `sql_exec.CPU_SHARE` 0.8): a run that meets its budget on less than 0.8 of the elapsed time in CPU time is run once more alone; the labels of the main BIRD rounds were made under this rule (`LAB_LOG.md`, the table of second runs). One committed BIRD evaluation predates the rule (the row without training, 2026-11-19); the scoring of the generated suite ran every row again and reproduced each committed EX. Predictions that reach the limit at 4 rounds on BIRD dev: 2 for FedAvg SFT, 6 for the method; Spider test none (`\fact{timeouts.*}`).
- Databases are opened read-only (`mode=ro` and `PRAGMA query_only`, `sql_exec._connect`).
- The seven databases without rows are training databases of Spider (academic, geo, imdb, music_2, restaurants, scholar, yelp); no database of an evaluation set is without rows (all 206 databases of the Spider release and the 11 of BIRD dev counted on 2026-11-28).
- Agreement of the generated suite with the official one on Spider dev is stated among the predictions correct under EX (99.34% of 20,977), not over all predictions (99.54% of 29,986, which counts the predictions both suites reject because EX rejects them).
- IID setup: the 69 databases of BIRD train over 5 clients, 13 to 14 each (Table S1): "an equal share", not "the same number".
- Where the settings were fixed (owner, 2026-12-06; `RESEARCH_STATE.md`, "Answers ready"): every setting was fixed on Spider (T_w on Spider dev; rounds and settings read on Spider test, as the setup allows) before the BIRD rows were read; none was searched on BIRD dev. The paper prints no sentence on where settings were chosen (owner, 2026-12-07, replacing the 2026-12-06 decision): T and T_w are stated as the fixed budget (Section 4.1), every row reports the global model after the last round, and Table S4 prints EX per round. The account above is for a reviewer (`REBUTTAL_NOTES.md`, R13).
- The seed determines the order of the training examples, the sampling, the initialization of the adapter and the pairing; Appendix B lists the four.
- Second revision (owner, 2026-11-28): a sentence of Section 4 that only apologises for a choice is not printed; the values a reader needs to repeat the work stay. Section 4.5 no longer says that the test covers the variation over evaluation questions and not between training runs (a note for a reviewer, `CLAIMS.md`, section 5); Section 4.4 keeps the seed as a setting.
- Every federated row has T = 4. FedAvg SFT has a fifth round on Spider only, used in the comparison at more GPU time for the baseline (Fig. 3, Table S4); Section 5.3 of version 2 says so.
- Settings whose values were taken from CodeLutra (arXiv 2411.05199v3; main text: 10 samples at temperature 1.0, 1 epoch per iteration; App. A.6 and Table 4: beta 0.1, learning rate 5e-5, batch 16, weight decay 1e-4): number of samples, temperature, beta, learning rate, pairs per update, epochs, weight decay. Lambda is not among them: the NLL term here is averaged over tokens. Since 2026-12-09 the paper prints the values and does not name the source (owner: a sentence that lists seven settings from one paper points the reviewer at it; the values are common ones). The source is in `REBUTTAL_NOTES.md` for a question on how the settings were chosen.
- Four training settings of the preference rounds differ from those of the SFT rounds (learning rate, weight decay, learning-rate warm-up, LoRA dropout). The control row "FedAvg SFT, preference-round settings" (`fedavgp`) trains FedAvg SFT rounds 3 and 4 from round 2 at them; in version 2 it is described in Section 6.3.1 with Table 5, not in Section 5. Its rows at 3 and 4 rounds are committed (B9).
- The times of Table 8 are totals of the clients run one after another on one card: GPU minutes (sampling, training, their total) and, apart, the minutes of the label step (elapsed time of SQL execution on 16 CPU threads, not CPU time).
- Appendix A prints the shortened prompt; Appendix B goes to the supplementary file first if the pages run over (owner, A8).
- Two difficulty scales. BIRD dev carries the benchmark's label per question (simple 925, moderate 464, challenging 145; field `difficulty` of `dev.json`), and the results on BIRD dev are reported by it. BIRD train has no such field (`train.json`: question, evidence, SQL, db_id; counted 2026-11-30), so the partition uses the criteria of the Spider evaluation script on the sqlglot parse (`fedls_sql/data/hardness.py`). Spider's four levels come from its evaluation script for train and test alike.
- Local SFT trains 3 epochs with the recipe of centralized SFT (queue `bird_local`); the generator has one constant for both (`EPOCHS`), and the text uses `\setting{central.epochs}` for both.
- Scope of model size: every experiment uses a model of 0.5B to 1.5B parameters (the main model `\setting{model.size}`; the others `\setting{models.other}`), with LoRA. No larger model is evaluated. In version 2 the Introduction (1.1) states the range; Section 5 names the models.

## 2. Facts about cited papers

- NIID-Bench (`li2022niidbench`) is the source of the partition protocol (A10).
- The three sets built from Spider, from the abstracts (read 2026-11-28): Spider-Syn, "NL questions in Spider-Syn are modified from Spider, by replacing their schema-related words with manually selected synonyms" (https://arxiv.org/abs/2106.01065); Spider-Realistic, "based on Spider dev set with explicit mentions of column names removed" (https://arxiv.org/abs/2010.12773); Spider-DK, "NL questions in Spider-DK are selected from Spider, and we modify some samples by adding domain knowledge" (https://arxiv.org/abs/2109.05157). The abstracts of Spider-Syn and Spider-DK do not name the split.
- The number of variants of the generated suite (100) was chosen among 10, 20, 50 and 100 for the highest agreement with the official suite on the same Spider dev predictions (99.03, 99.33, 99.53, 99.54); Section S6.2 of the Supplementary Materials says so in one sentence (owner, 2026-11-28).
- CodeLutra constructs ten pairs per question; a fact of the cited paper, typed, not a setting macro. Section 4.5 names it beside the two pairs of the method (owner, 2026-11-27: moved from Section 3).
- SPFT-SQL (`zhang2025spftsql`), appendix A.4 (https://arxiv.org/html/2509.03937v2, read 2026-11-26 and again 2026-11-30): LoRA through LLaMA-Factory, AdamW, batch 64, learning rate 2e-4, "fine-tuning for three epochs on each training set", Qwen2.5-Coder-1.5B among its models. Not cited, and not the source of any setting (owner, 2026-12-01): the learning rate of the SFT rounds and the 3 epochs of centralized and local SFT are the owner's own choice, and this paper was found afterwards to use the same two values; until 2026-12-01 Section 4.4 named it as their source, which was wrong. Not from it: the batch size (16 here), the schedule (here each epoch of centralized SFT and each round starts the optimizer and the schedule anew). No number of that paper is quoted (owner, 2026-11-20). The paper does not say how the epoch count was arrived at; the record is in `LAB_LOG.md` (2026-11-20, centralized SFT ends at 3 epochs).
- CodeLutra, Eq. (3), writes the log-likelihood of the whole response. The paper says nothing about normalization by length, and its released code was not checked. "CodeLutra sums it" is our reading of the formula, not a statement of the paper; a sentence keeps to the formula (`REVIEW_NOTES.md`, A38).

## 3. Claims: strength, scope, what waits

- FedProx SFT runs on BIRD only (committed, A6); training seeds 1 and 2 on BIRD wait in the queue (`OUTLINE.md`, section 6), so the text states one training run with seed 0 until they are committed. Local SFT is a baseline on BIRD only.

## 4. What the section carries for other sections

- Version 2 states four research questions in Section 5.1 (`OUTLINE.md`, section 3).
- Section 3.5 points to Section 4.1 for how the time limit of each benchmark applies to a sample and the gold SQL query, and Section 3.6 to Section 4.2 for the questions on databases without rows.
- "IID" and "non-IID" in full at first use, in Section 5.2 of version 2 (datasets and federated partitions).
- The statistical protocol (exact McNemar test, Holm correction over the rows of Table S5, what "significant" means) is defined in Section S6 of the Supplementary Materials; Section 5.4 of version 2 is the one place of the main paper that points to it and cites McNemar and Holm. There is no family of the text: a comparison that no table prints has no p and no significance word (owner, 2026-11-28).

## 5. Labels, floats and formulas

Other sections and the generated tables refer to these labels. `make inventory` lists the macros and
citation keys by section.

### `sections/04_setup.tex`

- FedProx SFT (Section 4.3; owner, 2026-11-30): FedAvg SFT on the BIRD clients with the proximal term `mu / 2 * ||w - w_global||^2` over the trainable LoRA parameters, `\setting{fedprox.mu}` 0.01. "The default of OpenFedLLM" is the default of its code: `prox_mu: Optional[float] = field(default=0.01, ...)` in https://raw.githubusercontent.com/rui-ye/OpenFedLLM/main/config.py, and its client adds `self.mu / 2 * torch.norm(param - self.global_state[name]) ** 2` for every trainable parameter (https://raw.githubusercontent.com/rui-ye/OpenFedLLM/main/federated_learning/fed_local_sft.py), both read 2026-11-30. Table 10 of the paper (arXiv 2402.06954, Appendix A.1), which lists the chosen coefficients, was not read verbatim. The row runs on BIRD only and is committed (A6).

Headings and labels (version 2, `sections/05_setup.tex`; the Supplementary Materials refer to `sec:fed-setups`):

- `\section{Experimental setup}` `sec:setup`
- `\subsection{Research questions}` `sec:rqs`
- `\subsection{Datasets and federated partitions}` `sec:datasets`, `sec:fed-setups`
- `\subsection{Baselines}` `sec:baselines`
- `\subsection{Metrics}` `sec:metrics`
- `\subsection{Implementation}` `sec:implementation`
- Section 6 subsections the setup and the Supplementary Materials refer to: `sec:main` (6.1), `sec:breadth` (6.2), `sec:ablation` (6.3), `sec:cost` (6.4)

Floats: none in Section 5; Table S1 is `tab:setups`, from `generated/tab_setups`.
