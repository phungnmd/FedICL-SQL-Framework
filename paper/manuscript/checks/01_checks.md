# Checks: abstract, keywords and Section 1, Introduction

What stays true whatever the draft says: facts and the bounds of claims.
It is read before the section is written and when it is checked; remarks
on the wording of a draft are not kept here.

Section numbers are those of the present paper (1 Introduction, 2 Related work, 3 Preliminaries, 4 Method, 5 Experimental setup, 6 Results, 7 Discussion, 8 Conclusion; subsections in `OUTLINE.md`, section 1). Paragraph ids (`%% P 1.3`) are comment markers in the `.tex`, not headings.

What the two parts carry now: the abstract has the two gains over FedAvg SFT (5.02 on BIRD dev, mean of 3 training seeds; 3.49 on Spider test), the halving of execution errors, the comparison with FedDPO, and one closing sentence on local execution supervision against pooled gold SQL. Section 1 gives the motivation numbers (268 of 1,534 BIRD dev predictions fail to execute after FedAvg SFT; pooling gold SQL for centralized SFT adds less than one point), states the gap as an open question (end of P 1.3), and lists three contributions: client-side execution supervision, federated preference rounds, empirical evaluation (the same two gains; in words, about half the execution errors, above centralized SFT and FedDPO, gains across partitions, base models and Spider evaluation sets, the same per-round upload).

## 1. Facts about our work

- Cost, as GPU time and label time apart (owner, 2026-11-27; `CLAIMS.md`, E2). A single preference round does not always take more GPU time than an SFT round: the ratios are 1.8 and 1.3 on BIRD, 1.6 and 0.9 on Spider (`\fact{cost.spider.pref2.gpu_ratio}` prints 0.9). The label step is SQL executed on the CPU: 159 and 168 min on BIRD, 3 on Spider. No figure adds the two. True: no communication beyond that of FedAvg SFT; over the four rounds the method takes more GPU time on both datasets (BIRD 879 against 692 min, Spider 555 against 496). Section 1 and the abstract state only the upload; the cost is in 6.4.
- The headline BIRD number of the abstract, contribution 3 and Section 8 is the mean gain over three training seeds (5.02); 6.1 and Table 2 also give the seed-0 gain (6.19). The gain over the best FedAvg SFT round (5.08) is not stated in the paper.
- Fig. 1 as drawn (paper commit 91f372f; example file `fedicl-sql/audits/protocol_v2/figure_examples/fedpref_bird_sftr2_p2_ddl_alpha01_s0_r1_dpo.json`, code 4ff3eb02): BIRD train question `train:5744` of client 5, database `language_corpus` ("How many Catalan-language Wikipedia pages are there overall?"), with its evidence line; the ten samples are those of the global model in the first preference round, after two warm-up rounds (temperature 1, 256 new tokens); 8 correct, 1 incorrect result, 1 execution error. The figure prints the samples of the two pairs the round built: the two chosen samples are two different correct samples with the same SQL text (7 of the 8 correct samples share it), against the incorrect result and the execution error. The figure draws no server, adapter or aggregation.
- FedAvg SFT, true on both datasets: the model generates no query during training, so no loss term is computed on a query of its own; neither the gold SQL query nor a model query is executed; no execution result enters the loss. "Without query execution" for the database as a whole is false on Spider (three rows per table read with a SELECT query, `fedls_sql/data/spider.py`). NLL on the gold query lowers the probability of every other continuation, so "no supervision penalizes incorrect queries" reads as overstated. (claim audit and cold read, 2026-11-28)
- Warm-up: questions of BIRD train whose ten samples are all incorrect, 4,035 of 9,428 under the pretrained model, 2,698 after two warm-up rounds (`\fact{warmup.bird.k0.no_correct}`, `\fact{warmup.bird.k2.no_correct}`; stated in 4.2, not in Section 1). Not "correct samples across client questions".
- The p-values are exact McNemar tests on the paired predictions of one training run (one per seed for the BIRD seed comparison), Holm-adjusted across the rows of the one table of tests in the extended results (`CLAIMS.md`, shared rules). The paper prints no p, and Section 1 and the abstract use no significance word.

## 2. Facts about cited papers

- Zhang et al. do not call their work FL4SP; the paper is cited by its authors. Their re-weighting is named Lorar.
- FedDPO (OpenFedLLM): "preference datasets for helpfulness and harmlessness". Not "human preferences": for UltraFeedback the paper says only "the response with the highest score" among four responses of LLMs.
- OpenFedLLM states that the reference model is "fixed throughout the FL process". It does not describe any step that constructs pairs again; "constructed once" is our reading of "each client holds a preference dataset".
- FedDPO (OpenFedLLM) has no Text-to-SQL task and executes nothing; "SQL" does not occur in the paper. Among federated training approaches for Text-to-SQL the record holds Zhang et al. (federated SFT) only. (claim audit, 2026-11-28)
- Zhang et al. do not name the form of their local loss; no row gives it for OpenFedLLM. The token-averaged NLL is this paper's Eq. (4).
- DIN-SQL and DAIL-SQL prompt GPT-4 and reported the best Spider results when published (85.3 and 86.6 on Spider test). Open fine-tuned models have reported higher since (Arctic-Text2SQL-R1 7B 88.8 on Spider test, `bib/report.md`; CodeS claims new state of the art on most benchmarks). "The highest-accuracy systems rely on prompting proprietary LLMs" in the present tense is not supported. Neither DIN-SQL nor DAIL-SQL is cited in the present paper.
- CodeS states the privacy motive and local deployment. SLM-SQL states the 0.5B to 1.5B range, inference speed and suitability for edge deployment; nothing on privacy or schemas.

## 3. Claims: strength, scope, what waits

- "First" holds with "to our knowledge" and in the scope of federated Text-to-SQL methods (`CLAIMS.md`, limit 5); the paper says it once, in contribution 1.
- Execution errors fall by about half against FedAvg SFT at 4 rounds, as counts (notes: BIRD dev p = 5.8e-22, Spider test p = 6.2e-14; no table prints the test). The abstract, contribution 3 and Section 8 state it in words, 6.1 (P 6.1.4) with the counts of Table 2. Incorrect results are stated nowhere in the paper (`CLAIMS.md`, C2).
- Since 2026-12-10 the Introduction names no ablation result: contribution 2 rests on the result by client (C6, Table 4: at each of the ten clients of the two main partitions the share of correct samples rises and the share of execution errors falls from the first preference round to the second). The two ablations (warm-up 3.06, renewal 2.61 on BIRD dev; level in EX on Spider test, Table 6) stay in Section 6.3.
- Against FedDPO (A6): above it at 4 rounds on both benchmarks, +3.26 EX on BIRD dev and +4.89 on Spider test, significant after correction (extended results, tests); at 3 rounds 1.24 higher on BIRD dev, not significant (notes). The baseline is named with its pairs (abstract: "fixed execution-labeled pairs from the first preference round"; contribution 3: "FedDPO, which uses fixed execution-labeled pairs"): FedDPO's training (pairs and reference of the first preference round fixed, no NLL term) on the method's own first execution-labeled pairs, not on external pairs. FedDPO's EX gain over FedAvg SFT on BIRD (+2.93) appears only as the Δ of Table 2; no sentence states it, and on the generated BIRD suite it is +0.91 (p 0.42, notes only).
- Three contributions: client-side execution supervision (the source, with "to our knowledge ... first"), federated preference rounds (the schedule, with the BIRD dev ablation of warm-up and renewal), empirical evaluation. The release is not a contribution; 5.5 points once to the repository of the Availability statement.
- Small models (owner, 2026-11-27). Section 1 gives the reason for the setting: an organization runs the model on its own hardware to keep questions and schemas on premises, models of 0.5B to 1.5B parameters fit there (`\setting{models.size.min}` to `\setting{model.size}`, 1.1), and they still need task-specific training. The term "small language model" appears only in Section 2 (2.1 on SLM-SQL, and 2.3.2), and "SLM" is not used as an abbreviation. Three bounds. The method is not presented as specific to small models: no model above 1.5B parameters was run, and on the smallest model (0.5B) the gain on Spider test is smaller (+2.10 against +3.49 at 1.5B). No claim on deployment efficiency (latency, edge devices): nothing of the kind is measured. The paper is not positioned as a small-model Text-to-SQL system: its comparisons are inside one federated setup, not against the levels of centralized systems, which use voting and more data (reviewer question C40).
- No sentence gives a shared cause for the limits of FedAvg SFT and FedDPO: the fixed pairs, fixed reference and DPO-only loss of FedDPO are choices of its design, and centralized SFT has no execution term either. Supported: the labels need the database, and in the federated setting only the client holds it, so supervision from execution can be produced only at the client (`CLAIMS.md`, contribution 1). (claim audit and cold read, 2026-11-28)
- One preference-optimization iteration and one renewal of the reference model per communication round holds for the preference rounds; warm-up rounds are FedAvg SFT rounds.
- A5 on both benchmarks: the abstract (last sentence), 1.2 (pooling gold SQL for centralized SFT adds less than one point over FedAvg SFT), contribution 3 ("higher EX than centralized SFT"), 6.1 (P 6.1.2: 5.47 on BIRD dev and 3.17 on Spider test, both significant), 7 (P 7.3) and Section 8. The tests are in the extended results (BIRD padj 8.2e-7, Spider padj 7.1e-5).
- Contribution 2 is the federated schedule: the preference rounds start from FedAvg SFT warm-up rounds, a communication round is one step of sampling, labeling and training for all clients, the broadcast global model of the round supplies every client's samples and is their common reference, and only the LoRA adapter and its count leave a client. The local step (pairs labeled by execution, a DPO term plus an NLL term) has published centralized counterparts: Section 1 cites CodeLutra and ExCoT in P 1.3 among the single-site uses of execution, and CodeLutra with IRPO at the sentence "DPO term ... NLL term" of the proposal paragraph (P 1.4), with no word that ranks or likens. No setting is named as taken from a paper. Renewal as such is credited to earlier work in 2.4.1 (Lanchantin et al., IRPO); the paper claims the round-wise renewal of the federated schedule.
- C3 (correct predictions on other tables or columns than the gold SQL) is not stated in the paper. Its counts stay in the notes: on BIRD a large part of the net gain (55 of 95 questions under EX, 46 of 75 under the generated suite), not on Spider (20 of 75); the suite rejects 30.9% of the method's correct answers on other tables or columns, and 110 of its 748 predictions correct under EX (C4).
- 1.1 says that the clients' data differ in schemas and in question difficulty and that a federated method has to remain effective under this heterogeneity. The evidence is the gain on four BIRD partitions (D3; IID, Dirichlet alpha 0.1 and 0.5, 5 and 10 clients, partitioned by the share of hard questions) and on the one Spider partition; no partition by schema is studied apart from the assignment of whole databases to clients.
- The "fixed pairs and reference" row keeps the NLL term; it is not FedDPO as published, and its effect is stated for BIRD (B1).
- Position (owner, 2026-11-27). The gap and the contributions are stated against federated SFT and federated DPO as published: a client holds databases that federated fine-tuning leaves unused. The Introduction makes no comparison with CodeLutra and never names it (two numbered citations, P 1.3 and P 1.4); its one neutral description is in 2.4.2.

## 4. What the section carries for other sections

- SFT, FedAvg, NLL and EX (1.2), DPO and FedDPO (1.3) and LoRA (1.4) in full at first use (the abstract expands SFT, FedAvg and DPO on its own); Spider and BIRD named as the benchmarks and cited at first mention (1.2); "execution label", "global model", "warm-up", "preference round", "NLL term", "reference model" each understandable where first used.
- Why several organizations train one model together (1.1).
- "Federated Text-to-SQL" means federated training of the model, said once (1.1).
- "IID" is expanded in 2.3.1 (Related work); "non-IID" first appears in 5.2. Section 1 says nothing on how client data are split.

## 5. Labels, floats and formulas

Other sections and the generated tables refer to these labels. `make inventory` lists the macros and
citation keys by section.

### `sections/01_intro.tex`

Headings and labels:

- `\section{Introduction}` `sec:intro`

Floats:

- figure `fig:idea`, from `figures/fig_idea.pdf` (Fig. 1)
