# Checks: Sections 4.1 to 4.5, Experimental setup

What stays true whatever the draft says: facts and the bounds of claims.
It is read before the section is written and when it is checked; remarks
on the wording of a draft are not kept here.

The current five-section manuscript follows `OUTLINE.md`. Older section and paragraph numbers below refer to the eight-section draft. See `CLAIMS.md` for current locations.

## 1. Facts about our work

- Questions that yield no pair. Two classes yield none in any round: questions on databases without rows, and questions whose gold SQL query fails or exceeds the time limit (the two BIRD counts of gold SQL queries over the time limit, 87 and 92, are in the extended results, "Execution labels and time limits"; 4.4 states the two rules). Questions whose samples are all correct or all incorrect yield none in that round only; the two classes are not all the questions without pairs.
- Spider train, 8,659 questions: 1,759 on databases without rows, 3 with a failing gold SQL query; of the 6,900 on databases with rows, after 2 warm-up rounds 4,013 yield pairs, 2,327 have correct samples only and 557 have no correct sample.
- The Spider test-suite parser: the share of queries it cannot read was measured on BIRD dev (85%). BIRD train was not measured (its databases are not on the Mac); a count of queries with syntax outside the Spider grammar gives 2,319 of 9,428, a lower bound. "Most queries of BIRD train" is not supported; "many queries of BIRD" is, and 5.2 (P 5.2.2) says "many of them".
- The generated suite of BIRD dev stays in the notes (`AGENTS.md`, The project); the paper prints TS under the official suite alone, on Spider dev, Spider-Syn and Spider-Realistic (5.4, Table 5). The facts below are kept for a reviewer. The suite and its agreement with the official suite on Spider dev are macros (`\fact{suite.*}`, from the two committed summaries): 100 variants of 11 databases; 1,452 of 1,534 questions with a variant that counts; on Spider dev 99.54% agreement over 29,986 predictions (29 files), 96.65% of the 2,267 official rejections rejected, 62 predictions rejected by ours only.
- SQL extraction, the same for evaluation and for the labels (`fedls_sql/prompts/builder.py`, `extract_sql`): cut at the first semicolon, body of a fenced block when there is one, text before the first SELECT dropped, a WITH clause kept; an output without SELECT is executed as it is. In the extended results, "Execution labels and time limits", SQL extraction.
- The server averages the two LoRA factors separately (`aggregate_round`, factor-wise FedAvg), not their product. 5.5 (P 5.5.2) states it; the remark that this does not average their product is not printed (owner, 2026-11-28).
- Training details a reader needs to repeat the runs: an update is the mean of 16 examples (SFT) or 16 pairs (preference rounds) through gradient accumulation (5.5 prints the two numbers), and the token mean of the NLL is taken per sequence (`lora_trainer.py`, `dpo.py`); weights are in bfloat16 on the GPU (`fedls_sql/models/student.py`; not printed); the log-likelihoods of the reference model are computed by the training code on the same model class, not by the sampling engine, and LoRA dropout is 0 in a preference round (5.5 prints it), so the two log ratios of Eq. (5) are zero at the first update.
- The 350 BIRD training questions whose gold SQL query fails are the same in every run; the gold SQL queries over the time limit differ by run (30 under the pretrained model, 87 and 92 in the two preference rounds of the main row), since the limit is elapsed time.
- Time limit and the load of the machine (`fedls_sql/eval/sql_pool.py`, `sql_exec.CPU_SHARE` 0.8): a run that meets its budget on less than 0.8 of the elapsed time in CPU time is run once more alone; the labels of the main BIRD rounds were made under this rule (`LAB_LOG.md`, the table of second runs). One committed BIRD evaluation predates the rule (the row without training, 2026-11-19); the scoring of the generated suite ran every row again and reproduced each committed EX. Predictions that reach the limit at 4 rounds on BIRD dev: 2 for FedAvg SFT, 6 for the method; Spider test none (`\fact{timeouts.*}`; extended results, "Execution labels and time limits").
- Databases are opened read-only (`mode=ro` and `PRAGMA query_only`, `sql_exec._connect`); 4.4 says "the read-only database".
- The seven databases without rows are training databases of Spider (academic, geo, imdb, music_2, restaurants, scholar, yelp); no database of an evaluation set is without rows (all 206 databases of the Spider release and the 11 of BIRD dev counted on 2026-11-28).
- Agreement of the generated suite with the official one on Spider dev is stated among the predictions correct under EX (99.34% of 20,977), not over all predictions (99.54% of 29,986, which counts the predictions both suites reject because EX rejects them).
- IID setup: the 69 databases of BIRD train over 5 clients, 13 to 14 each (extended results, "Federated setups"): "an equal share", not "the same number"; 5.2 says "an equal share of the databases to each client at random".
- Where the settings were fixed (owner, 2026-12-06; `RESEARCH_STATE.md`, "Answers ready"): every setting was fixed on Spider (T_w on Spider dev; rounds and settings read on Spider test, as the setup allows) before the BIRD rows were read; none was searched on BIRD dev. Section 4.3 describes the development sequence. Databases are disjoint within each benchmark. Spider test was inspected during development. See R13 in `REBUTTAL_NOTES.md`.
- Table 2 and extended S8 use paired predictions on the same questions at round 4. Wins, ties and losses must agree across seeds for the shared caption numbers. At seed 0, the wrong-table or alias counts are a subset of execution errors, not the number of newly correct answers.
- The seed determines the order of the training examples, the sampling, the initialization of the adapter and the pairing; the extended results ("Settings") list the four. 5.5 (P 5.5.3) gives training seed 0 by default, seeds 0, 1 and 2 for the main BIRD dev comparison, and split seed 42.
- Section 5 has no sentence that only apologises for a choice; the values a reader needs to repeat the work stay (owner, 2026-11-28). The paper does not say that the test covers the variation over evaluation questions and not between training runs (a note for a reviewer, `CLAIMS.md`, last paragraph).
- The main comparison uses T = 4. FedAvg SFT round 5 on both benchmarks gives the additional GPU time comparison in 4.6.3.
- Settings whose values were taken from CodeLutra (arXiv 2411.05199v3; main text: 10 samples at temperature 1.0, 1 epoch per iteration; App. A.6 and Table 4: beta 0.1, learning rate 5e-5, batch 16, weight decay 1e-4): number of samples, temperature, beta, learning rate, pairs per update, epochs, weight decay. Lambda is not among them: the NLL term here is averaged over tokens. The paper prints the values (4.1, 4.3, 4.6, 5.5) and names no source (owner, 2026-12-09: a sentence that lists seven settings from one paper points the reviewer at it; the values are common ones). The source is in `REBUTTAL_NOTES.md` for a question on how the settings were chosen.
- Four training settings of the preference rounds differ from those of the SFT rounds (learning rate, weight decay, learning-rate warm-up, LoRA dropout; 5.5 gives both sets). The control row "FedAvg SFT, preference-round settings" (`fedavgp`) trains FedAvg SFT rounds 3 and 4 from round 2 at them; it is described in 6.3 (P 6.3.1) with Table 6, not in Section 5. Its rows at 3 and 4 rounds are committed (B9).
- Table 7 prints, per main setup and method, the mean minutes of one client over 4 rounds (the five clients run one after another on one GPU): GPU minutes (sampling and training) and, apart, labeling minutes (elapsed time of SQL execution on 16 CPU threads in the two preference rounds, not CPU time). The rows by round are in the extended results ("Execution labels and time limits", Computation cost by round).
- The prompt: 5.5 (P 5.5.1) describes it (CREATE TABLE statements; evidence on BIRD, three example rows per table on Spider; the Qwen2.5-Coder evaluation prompt in the format of Chang and Fosler-Lussier); one prompt of each benchmark is printed in the extended results ("The prompt"); the repository holds the prompts and the chat template (5.5, P 5.5.3).
- Two difficulty scales. BIRD dev carries the benchmark's label per question (simple 925, moderate 464, challenging 145; field `difficulty` of `dev.json`), and the results on BIRD dev are reported by it (5.4, Table 2). BIRD train has no such field (`train.json`: question, evidence, SQL, db_id; counted 2026-11-30), so the partition uses the criteria of the Spider evaluation script on the sqlglot parse (`fedls_sql/data/hardness.py`; 5.2, P 5.2.2). Spider's four levels come from its evaluation script for train and test alike.
- Local SFT trains 3 epochs with the recipe of centralized SFT (queue `bird_local`); the generator has one constant for both (`EPOCHS`), and the text uses `\setting{central.epochs}` for both (5.3).
- Scope of model size: every experiment uses a model of 0.5B to 1.5B parameters (the main model `\setting{model.size}`; the others `\setting{models.other}`), with LoRA. No larger model is evaluated. The Introduction (1.1) states the range; 5.5 names the models.

## 2. Facts about cited papers

Current citation map for the setup. Model and package names identify what was used. Versions and training settings come from `generated/settings.tex`.

| Location | Source keys | Scope |
|---|---|---|
| 4.2 | `gan2021spidersyn`, `deng2021realistic` | Synonyms and omission of column names in the two Spider dev variants. See the source notes below. |
| 4.3 | `hui2024qwen25coder`, `guo2024deepseekcoder`, `chang2023prompt` | Qwen2.5-Coder and DeepSeek-Coder model families and the prompt format adapted for this study. |
| 4.3 | `loshchilov2019adamw`, `kwon2023vllm` | AdamW for optimization, vLLM for sampling and evaluation. |
| 4.5 | `zhong2020testsuite` | Test-suite accuracy using the official Spider dev suite. |
| 4.5 | `mcnemar1947note`, `holm1979simple` | Paired exact tests by question and adjustment across the 11 comparisons of Table S10. |

- NIID-Bench (`li2022niidbench`) is the source of the partition protocol (A10); 5.2 (P 5.2.2) cites it ("Following NIID-Bench").
- The two variant sets built from Spider dev that the paper uses, from the abstracts (read 2026-11-28): Spider-Syn, "NL questions in Spider-Syn are modified from Spider, by replacing their schema-related words with manually selected synonyms" (https://arxiv.org/abs/2106.01065); Spider-Realistic, "based on Spider dev set with explicit mentions of column names removed" (https://arxiv.org/abs/2010.12773). The abstract of Spider-Syn does not name the split. Spider-DK is neither evaluated nor cited in the paper.
- The number of variants of the generated suite (100) was chosen among 10, 20, 50 and 100 for the highest agreement with the official suite on the same Spider dev predictions (99.03, 99.33, 99.53, 99.54); notes only, like the suite itself.
- CodeLutra constructs ten pairs per question; a fact of the cited paper, not printed in the paper.
- SPFT-SQL (`zhang2025spftsql`), appendix A.4 (https://arxiv.org/html/2509.03937v2, read 2026-11-26 and again 2026-11-30): LoRA through LLaMA-Factory, AdamW, batch 64, learning rate 2e-4, "fine-tuning for three epochs on each training set", Qwen2.5-Coder-1.5B among its models. Not cited, and not the source of any setting (owner, 2026-12-01): the learning rate of the SFT rounds and the 3 epochs of centralized and local SFT are the owner's own choice, and this paper was found afterwards to use the same two values. Not from it: the batch size (16 here), the schedule (here each epoch of centralized SFT and each round starts the optimizer and the schedule anew). No number of that paper is quoted (owner, 2026-11-20). The paper does not say how the epoch count was arrived at; the record is in `LAB_LOG.md` (2026-11-20, centralized SFT ends at 3 epochs).
- CodeLutra, Eq. (3), writes the log-likelihood of the whole response. The paper says nothing about normalization by length, and its released code was not checked. "CodeLutra sums it" is our reading of the formula, not a statement of the paper; a sentence keeps to the formula.

## 3. Claims: strength, scope, what waits

- FedProx SFT and Local SFT run on BIRD only (committed, A6, A7). Training seeds 1 and 2 of FedAvg SFT and the method on BIRD are committed; 5.5 (P 5.5.3) says the main BIRD dev comparison uses three seeds, and Table 2 prints their means.

## 4. What the section carries for other sections

- Four research questions in 5.1, each with a pointer to its subsection of Section 6.
- 5.4 (P 5.4.1) points back to 4.4 for what counts as an execution error and adds outputs cut at the evaluation token limit; 4.4 (P 4.4.2) states the rule for databases without rows. Sections 3 and 4 hold no forward pointer to Section 5.
- "IID" is expanded in 2.3.1; Section 5 uses "IID partition" and "non-IID partitions" (5.2) without expanding them again.
- The statistical protocol is defined in 5.4 (P 5.4.2): paired outcomes on the same questions, two-sided exact McNemar test, Holm correction across the tested comparisons, with citations of McNemar and Holm. The table of tests is in the extended results ("Statistical tests and the gain by database"); the paper does not point to it. A comparison that is not among the tested rows has no significance word (owner, 2026-11-28).

## 5. Labels, floats and formulas

Other sections and the generated tables refer to these labels. `make inventory` lists the macros and
citation keys by section.

### `sections/05_setup.tex`

- FedProx SFT (5.3, P 5.3.1; owner, 2026-11-30): FedAvg SFT on the BIRD clients with the proximal term `mu / 2 * ||w - w_global||^2` over the trainable LoRA parameters, `\setting{fedprox.mu}` 0.01, "from the OpenFedLLM implementation". That value is the default of its code: `prox_mu: Optional[float] = field(default=0.01, ...)` in https://raw.githubusercontent.com/rui-ye/OpenFedLLM/main/config.py, and its client adds `self.mu / 2 * torch.norm(param - self.global_state[name]) ** 2` for every trainable parameter (https://raw.githubusercontent.com/rui-ye/OpenFedLLM/main/federated_learning/fed_local_sft.py), both read 2026-11-30. Table 10 of the paper (arXiv 2402.06954, Appendix A.1), which lists the chosen coefficients, was not read verbatim. The row runs on BIRD only and is committed (A6).

Headings and labels (the extended results refer to `sec:fed-setups`):

- `\section{Experimental setup}` `sec:setup`
- `\subsection{Research questions}` `sec:rqs`
- `\subsection{Datasets and federated partitions}` `sec:datasets`, `sec:fed-setups`
- `\subsection{Baselines}` `sec:baselines`
- `\subsection{Metrics}` `sec:metrics`
- `\subsection{Implementation}` `sec:implementation`
- Section 6 subsections that the setup and the extended results refer to: `sec:main` (6.1), `sec:breadth` (6.2), `sec:ablation` (6.3), `sec:cost` (6.4)

Floats: none in Section 5. The extended results hold `tab:setups` ("Federated setups", from `generated/tab_setups`) and `tab:settings`, `tab:settings-2` ("Settings").
