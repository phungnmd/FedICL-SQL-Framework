# Table 1 of Related work: fact sheet for four papers

Source for the rows of Table 1 (Section 2). Each cell records what the
paper itself writes. Page numbers are those of the PDF named in the
"Version read" line. A cell may carry two quotations, numbered (1) and
(2), each with its own locator. "Not stated" means the property is not
written anywhere in the sections listed in that cell.

## 1. Zhang et al. 2023, FL4SP (`zhang2023fl4sp`)

Version read: arXiv 2305.17221v1 (only version), PDF, https://arxiv.org/abs/2305.17221v1, read in full on 2026-11-26. The ACL 2023 Anthology copy (https://aclanthology.org/2023.acl-long.678.pdf) was checked for the passages quoted below; they are the same.

| Property | Value | Quotation | Locator |
|---|---|---|---|
| 1. Federated | Yes. 8 clients, one single-domain Text-to-SQL dataset each; all clients take part in every round; 60 rounds. Algorithms: FedAvg, FedOPT, FedProx, each with and without the proposed Lorar re-weighting. The paper's FedAvg uses Adafactor as local optimizer, not SGD. | (1) "we leverage eight clients and a server to learn a global model without sharing each client's local data." (2) "We let all the clients participate in each round and we train the entire process for 60 rounds" | (1) Sec. 5, "Learning Paradigm", p. 6. (2) App. A.1, p. 12. Algorithms: Abstract, p. 1; Adafactor: footnote 2, p. 6. |
| 2. Task | Yes, Text-to-SQL. Eight single-domain datasets as clients: Advising, ATIS, GeoQuery, Restaurants, Scholar, Academic, IMDB, Yelp (Finegan-Dollak et al. 2018 versions, question split). No Spider, no BIRD. | "we re-purpose widely-used single-domain text-to-SQL datasets as clients to form a realistic heterogeneous FL setting" | Abstract, p. 1; dataset list: Sec. 5, "Datasets", p. 5; statistics: Table 1, p. 3. |
| 3. Labels from execution | No. Outputs are scored by exact string match with the gold SQL; nothing is executed, in training or evaluation. The word "execution" does not occur in the paper (whole paper read). | "Exact Match (EM): a prediction is deemed correct only if it is exactly the same as the ground truth (i.e., exact string match)" | Sec. 5, "Evaluation Metrics", p. 6. |
| 4. Pairs of the model's own outputs | No preference pairs. Training is supervised on the gold (question with schema, SQL) examples of each client. | "concatenate the question tokens with the serialized relational table schemas (table names and column names) as the model input and output a sequence of SQL tokens" | Sec. 3, "Evaluation Setup", p. 3; client loss over gold pairs (x, y): App. A, Algorithm 1, line 13, p. 11. |
| 5. Pairs made again during training | Not applicable. No step generates outputs from the model during training; each round trains on the fixed local datasets. | "for each batch b = {x, y} of Di do" | App. A, Algorithm 1, line 18, p. 11. |
| 6. Loss | Objective of Eq. (1): weighted sum over clients of the local loss f_i(w, b); the form of f_i is not stated (no cross-entropy or NLL is named). FedProx adds (mu/2)\|\|w - w^t\|\|^2 (Eq. 5), mu = 0.0001. No preference term, no reference model. | "The local training loss function fi (w, b) is often the same across all the clients, while Di denotes the distribution of the local client data" | Sec. 4.1, "Training Objective", Eq. (1), p. 4; FedProx: Eq. (5), p. 5; mu: App. A.1, p. 12. |
| 7. Model | T5-base, all paradigms. Parameter count: not stated. LoRA or full fine-tuning: not stated; the paper says "finetune" and mentions no adapter or LoRA (whole paper read). | "We use T5-base (Raffel et al., 2020) as the model for text-to-SQL task in all three learning paradigms" | App. A.1, p. 11; also Sec. 3, p. 3. |

## 2. Ye et al. 2024, OpenFedLLM, federated DPO (`ye2024openfedllm`)

Version read: arXiv 2402.06954v1 (only version), PDF, https://arxiv.org/abs/2402.06954v1, read in full on 2026-11-26. The cells below describe the federated value alignment part (FedVA, whose method the paper names FedDPO), Sections 3.3, 4.7 and 4.8, unless a cell says otherwise. The KDD 2024 copy was not opened (ACM page, not needed: arXiv was readable).

| Property | Value | Quotation | Locator |
|---|---|---|---|
| 1. Federated | Yes. Framework follows FedAvg, aggregation weighted by relative dataset size. FedDPO runs: 5 clients, 2 sampled per round, 100 rounds, 10 local steps per round. Compared: FedAvg, FedProx, SCAFFOLD, FedAvgM, and local training. | (1) "During training, we set the client number as 5, where we randomly sample 2 clients to be available for each round." (2) "We run 100 communication rounds of FL." | (1) Sec. 4.7, p. 11, and Sec. 4.8, p. 12. (2) Sec. 4.1, "Training details", p. 8. Aggregation: Sec. 3.1, p. 5. Algorithms: Table 9, p. 12; Table 10, p. 25. |
| 2. Task | No Text-to-SQL. FedDPO is trained on UltraFeedback (helpfulness) and HH-RLHF (harmlessness), evaluated with MMLU, Vicuna Bench, MT-Bench, HHH, AdvBench. Code appears only in instruction tuning (CodeAlpaca, Sec. 4.5). "SQL" does not occur in the paper. | "we report the results of federated value alignment (FedVA) on a helpfulness-preferred dataset and a harmlessness-preferred dataset." | Sec. 4 (opening), p. 7; datasets: Table 2, p. 8; benchmarks: Secs. 4.7 and 4.8, pp. 11 to 13. |
| 3. Labels from execution | No. Preferred and dispreferred sides come from the dataset: highest-scored response of UltraFeedback against a random other one; HH-RLHF holds human preference data. Execution (Pass@1) appears only as an evaluation metric of instruction tuning on code. | "we treat the response with the highest score as the preferred response and randomly assign one of the rest three responses as the dispreferred response." | Sec. 4.7, p. 11; HH-RLHF: Sec. 4.8, p. 12. |
| 4. Pairs of the model's own outputs | No. Both sides are responses already in the dataset: for UltraFeedback, responses of other LLMs; for HH-RLHF, human preference and red-teaming data. | "each sample consists one instruction and four corresponding responses of different LLMs." | Sec. 4.7, p. 11; Sec. 4.8, p. 12. |
| 5. Pairs made again during training | Not stated. Each client holds a preference dataset used for local DPO; no step that generates or relabels responses during the rounds is described (Secs. 3.1, 3.3, 4.1, 4.7, 4.8, App. A read). | "In FedDPO, each client holds a preference dataset, where each sample consists of three elements" | Sec. 3.3, p. 6. |
| 6. Loss | DPO loss of Eq. (2) only; no SFT or NLL term. beta is called a hyper-parameter; its value is not stated (Sec. 4.1, Table 10 read). Reference fixed for the whole FL process, initialised from an instruction-tuned model. | "θ∗ represents the parameters of the reference policy model, which is fixed throughout the FL process and initialized with an instruction-tuned model." | Sec. 3.3, Eq. (2) and the text after it, p. 7. |
| 7. Model | 7B: Wizard-Vicuna-7B-Uncensored (footnote 1), int8 quantised, LoRA rank 8, alpha 16 for FedDPO. (Instruction tuning uses Llama2-7B with LoRA rank 32.) | (1) "We use an uncensored instruction-following model trained on filtered WizardLM dataset [16] as the base model" (2) "The rank of LoRA is 8 with a scalar α = 16." | Sec. 4.1, "Training details", p. 8, and footnote 1, p. 8; LoRA ranks: Table 10, p. 25. |

## 3. Tao et al. 2025, CodeLutra (`tao2024codelutra`)

Version read: arXiv 2411.05199v3 (25 Jun 2025, the TMLR camera-ready, header "Published in Transactions on Machine Learning Research (06/2025)"), PDF, https://arxiv.org/abs/2411.05199v3, read in full on 2026-11-26. The loss was also read in the arXiv HTML of v3 (https://arxiv.org/html/2411.05199v3) to confirm the bracketing of Eq. (3).

| Property | Value | Quotation | Locator |
|---|---|---|---|
| 1. Federated | No. One training set at one site; federated learning is not mentioned (whole paper read). | "We are provided with an initial training set D = {(xi, yi)}n i=1, where each xi is a natural language query" | Sec. 4, "Initialization", p. 5. |
| 2. Task | Yes. "Data query" (Text-to-SQL) on Spider and BIRD; also Python data science on DS-1000 and, in an appendix, MBPP. The split of Spider and BIRD behind Table 1 is not named (Sec. 5.1, Table 1, App. A.2 read). | "two cross-domain datasets for data query, Spider (Yu et al., 2018) and BIRD (Li et al., 2024), and a data science dataset, DS-1000" | Sec. 5.1, "Datasets", p. 6; results: Table 1, p. 8; MBPP: App. B.4, Table 9, pp. 19 to 20. |
| 3. Labels from execution | Yes. Each sampled SQL query is executed and its result compared with the result of the gold query; DS-1000 uses its test cases. A variant without gold labels executable outputs as chosen and non-executable ones as rejected (BIRD). | "For data query tasks, we execute the generated SQL queries against the same database schema as the reference solutions and directly compare execution results" | Sec. 5.1, "Experimental setup", p. 7; Algorithm 1, line 8, p. 7; no-gold variant: Sec. 6, p. 10. |
| 4. Pairs of the model's own outputs | Yes. Both sides are samples of the current model pi_t: one correct and one failed sample per pair, K pairs per question, drawn with replacement when a set has fewer than K. What happens to a question with no correct or no failed sample is not stated (Sec. 4, Algorithm 1 read). | "For each input xi, K preference pairs are created by pairing one correct code ŷick ∈ Yi(c) with one rejected code ŷirk ∈ Yi(r)." | Sec. 4, "Preference dataset construction", p. 5; Algorithm 1, lines 7 and 14 to 17, p. 7. |
| 5. Pairs made again during training | Yes, every iteration from the current model: 10 samples per question at temperature 1.0, K = 10 pairs per question, 1 epoch per iteration, 4 iterations. Sec. 4 instead states a stopping rule (until the gain between iterations is marginal). | (1) "We train 1 epoch per iteration and perform four iterations in total, resulting in models {π1, π2, π3, π4}." (2) "The refinement process continues until the improvement between consecutive iterations πt and πt+1 becomes marginal" | (1) Sec. 5.1, p. 7. (2) Sec. 4, p. 6. Samples: Sec. 5.1, p. 7; K: App. A.1, p. 16. |
| 6. Loss | DPO term plus lambda times the log-likelihood of the chosen (model's own correct) samples, Eq. (3) = Algorithm 1 Eq. (4). lambda = 1.0 (data query), 0.5 (data science); beta = 0.1 and 0.5. Reference of the DPO term is pi_t, the model of the previous iteration, so it changes each iteration. Length normalisation of the likelihood term: not stated. | "where λ is a hyperparameter balancing the contributions of the DPO and SFT losses." | Sec. 4, Eq. (3), p. 6 (reference pi_t in the denominators); Algorithm 1, line 20, Eq. (4), p. 7; values: App. A.1, Table 4, p. 16. |
| 7. Model | Llama-3-8B for the main results; Gemma-7B and StarCoder-7B in Table 3. LoRA rank 8 (Table 4). The checkpoint table (Table 5) lists Llama-3-8B-Instruct and StarCoder-15B, where the text gives the Llama-3-8B base model and StarCoder-7B. | "For main results, we apply our framework to the Llama-3-8B base model (Dubey et al., 2024), denoted as π0" | Sec. 5.1, p. 7; other models: Sec. 5.3, Table 3, p. 10; LoRA: App. A.1, Table 4, p. 16; checkpoints: App. A.5, Table 5, p. 17. |

## 4. Zhai et al. 2025, ExCoT (`zhai2025excot`)

Version read: arXiv 2503.19988v1 (only version), PDF, https://arxiv.org/abs/2503.19988v1, read in full on 2026-11-26. The Findings of ACL 2025 copy (https://aclanthology.org/2025.findings-acl.982.pdf) was checked for the passages quoted below: they are the same, except that the method is called "ExCoT-DPO" there and the title has no "ExCoT:" prefix.

| Property | Value | Quotation | Locator |
|---|---|---|---|
| 1. Federated | No. Training on pooled BIRD and Spider data on one cluster; federated learning is not mentioned (whole paper read). | "All experiments are conducted on 64 NVIDIA H100 GPUs." | Sec. 4.1, "Supervised Fine-Tuning (SFT)", p. 6. |
| 2. Task | Yes, Text-to-SQL. BIRD (dev; test in Table 4) and Spider (test). | "Execution accuracy (EX%) and SQL validity (Valid%) on BIRD (dev set) and Spider (test set)." | Table 1 caption, p. 6; BIRD test: Table 4, p. 8. |
| 3. Labels from execution | Yes. The last SQL block of each output is executed in a local SQLite database and its result compared with the result of the gold query. | "We then compare the query's execution result to the ground-truth query result. Solutions that yield the same result are marked as correct" | Sec. 3.3, "Execution-Based Feedback", p. 4. |
| 4. Pairs of the model's own outputs | Mixed. Off-policy round: both sides are GPT-4o outputs. On-policy rounds: both sides are outputs of the model being trained. Outputs are chain-of-thought text ending in SQL. Pair choice by edit distance: largest off-policy, smallest on-policy. Pairs per question: not stated. | (1) "We first train the model using off-policy preference pairs derived from GPT-4o's outputs." (2) "In the on-policy setting, the model under training itself generates new solutions (also up to 32 per query), which are again verified via execution." | (1) Sec. 3.4, "Multi-Round On-Policy Loop", p. 5. (2) Sec. 4.1, "Chain-of-Thought Generation", p. 6. Edit distance: Sec. 3.3, p. 4; Sec. 3.5, p. 5; Table 3, p. 7. |
| 5. Pairs made again during training | Yes in the on-policy rounds: up to 32 new samples per question from the updated model, relabelled by execution. Default 1 off-policy round, then 2 on-policy rounds, 2 epochs each. Sec. 3.4 says "three or more"; Fig. 2 adds a third on-policy round. | (1) "We conduct 1 round of off-policy DPO, followed by 2 rounds of on-policy DPO." (2) "We repeat on-policy generation and training for multiple rounds (e.g., three or more)." | (1) Sec. 4.1, "Preference Optimization", p. 6. (2) Sec. 3.4, p. 5. Third round: Fig. 2 and text, p. 8. |
| 6. Loss | Not stated as an equation; DPO is described in words. No likelihood term is mentioned in the DPO rounds; SFT is a separate stage before them (GPT-4o outputs verified by execution). beta: not stated. Reference model of the DPO term: not stated (Secs. 3.1 to 3.5, 4.1, 5, App. A read). | "DPO adjusts model parameters so that, for each pair of responses, the likelihood of generating the winning solution is higher than that of generating the losing one." | Sec. 3.3, "Learning with Off-Policy DPO", p. 5; SFT stage: Sec. 4.1, p. 6. |
| 7. Model | Llama-3.1 70B (base) and Qwen-2.5-Coder 32B (base), both first trained on supervised natural-language datasets. LoRA or full fine-tuning: not stated (Sec. 4.1, whole paper read). | "We primarily initialize our models from Llama-3.1 70B-base, a 70B-parameter LLM." | Sec. 4.1, "Model Initialization and Additional Data", p. 5; Qwen: same paragraph. |

## Points for the editor

Against the notes:

- `notes/LITERATURE.md`, line 57 (FL4SP) says "full fine-tuning". The paper does not state it. It says "finetune T5-base" and names no adapter, so a "full" cell for FL4SP has no quotation behind it.
- `notes/LITERATURE.md`, line 59 (OpenFedLLM) gives "Llama2-7B int8, LoRA r=32". That is the instruction-tuning setup. The FedDPO runs use Wizard-Vicuna-7B-Uncensored with LoRA rank 8, alpha 16 (Sec. 4.1, footnote 1, Table 10).
- `notes/DPO_RESEARCH.md`, line 168 (OpenFedLLM) says "every FL algorithm beats local training". That holds for UltraFeedback (Sec. 4.7). On HH-RLHF, FedProx is below local training on harmlessness: HHH 72.41 against 74.14, AdvBench 19.23 against 31.35 (Table 9, p. 12; Sec. 4.8: "it fails to match the harmlessness score of local training"). The paper disagrees with itself here: the abstract says "all FL algorithms outperform local training". The same line describes FedDPO as "DPO inside FedAvg". The framework follows FedAvg, but the FedDPO table also runs FedProx, SCAFFOLD and FedAvgM.
- `notes/DPO_RESEARCH.md`, line 203 (ExCoT) has "5.6k of the 9,428 BIRD train questions". ExCoT itself gives 9.2k for BIRD train (Secs. 3.2 and 4.1). 9,428 does not come from this paper.
- `notes/DPO_RESEARCH.md`, line 56 (CodeLutra) says "base model, no SFT stage". The text says "Llama-3-8B base model" (Sec. 5.1), but the checkpoint table lists `meta-llama/Llama-3-8B-Instruct` (Table 5, p. 17). `notes/LITERATURE.md`, line 525 already records this; line 56 does not.
- `notes/LITERATURE.md`, lines 835 to 837 say federated DPO in OpenFedLLM is "All on human preferences". HH-RLHF is human preference data. For UltraFeedback the paper speaks only of "the highest score" among four LLM responses and does not say who gave the scores.

Disagreements inside the papers:

- CodeLutra says in Related work that it refines outputs "without any reliance on explicit feedback or ground-truth labels" (p. 4), and in App. A.4 "without explicit feedback" (p. 17). Its method labels samples by comparing them with the gold result (Algorithm 1, line 8), and Sec. 6 says "our framework relies on ground truth code" (p. 10). Cell 3 follows the method.
- CodeLutra's checkpoint table (Table 5, p. 17) gives StarCoder-15B (`bigcode/starcoder`), while the text and Table 3 give StarCoder-7B, and Table 1's fine-tuned rows give StarCoder2-7B. App. A.6 lists beta = 0.5 and lambda = 0.5 for the SFT baseline, which has neither term.
- CodeLutra gives two iteration rules: a fixed four iterations (Sec. 5.1) and "until the improvement ... becomes marginal" (Sec. 4).
- ExCoT gives the number of on-policy rounds as "three or more" (Sec. 3.4), as 2 in the default setup (Sec. 4.1, Table 2), and as 3 in Fig. 2. Its conclusion says "this work only applies offline-DPO" (p. 9) even though its rounds are on-policy. The abstract names "LLaMA-3 70B"; Sec. 4.1 names Llama-3.1 70B-base.
- ExCoT's gain on BIRD dev is reported from two starting points: 57.37 to 68.51 from the base model (abstract) and 58.14 to 68.51 from the SFT model (Sec. 4.2).

Where a comparison table would simplify wrongly:

- "Pairs of the model's own outputs" is not a plain yes for ExCoT. Its first DPO round uses GPT-4o pairs, and its SFT stage uses GPT-4o outputs. Only the on-policy rounds use the model's own outputs, and those outputs are chain-of-thought text, not SQL alone.
- "Labels from execution" for CodeLutra needs gold results. The executability-only variant is an ablation (Sec. 6), not the method.
- For OpenFedLLM, "fixed pairs" is our reading. The paper says only that each client holds a preference dataset and describes no step that regenerates pairs. "Not stated" is the cell that has a quotation behind it; the fixed reference model, by contrast, is stated outright.
- FL4SP has no preference stage at all. Its "labels" are exact match at evaluation time, so the cells for pairs and loss are "not applicable", not "no".
- Model size: FL4SP does not print the size of T5-base. ExCoT does not say whether it uses LoRA or full fine-tuning. A size or a "full" entry for either would have no quotation behind it.
- CodeLutra's reference model changes every iteration (pi_t). ExCoT does not state its reference model. OpenFedLLM's reference model is fixed. A single "reference" column would hold three different kinds of entry.


## Fed-SE as a row of Table 1 (added 2026-12-09)

Source: section AI of `02_related_rows.md` (arXiv 2512.08870v2, read in full through a fetch agent). Cells of the row: task, agent environments (BabyAI, WebShop, TextCraft, Maze, Wordle); client supervision, task success of the client's own trajectories (binary, from its local environment); preference pairs, none (failed trajectories are discarded); objective, supervised, maximum likelihood on successful trajectories; reference model, none.

## Table 1 of the new outline (step 2.5.1), cell by cell (2026-12-11)

Six rows and five columns (task, client supervision, preference pair, objective, reference model). Each cell names the fact row it rests on; "--" means the property does not apply. The cells are those of the earlier Table 1 (tag `v5`), checked again against the rows.

| Row | Task | Client supervision | Preference pair | Objective | Reference model |
|---|---|---|---|---|---|
| Zhang et al. (`zhang2023fl4sp`) | Text-to-SQL, eight single-domain datasets (section 1, property 2) | gold SQL of each client (section 1, property 4) | -- (section 1, properties 4 and 5) | supervised on gold SQL; the form of the local loss is not stated in the paper (section 1, property 6) | -- (section 1, property 6) |
| FedDPO (`ye2024openfedllm`) | value alignment: helpfulness and harmlessness (section 2, property 2) | preference dataset held by the client (section 2, properties 3 and 4) | from the dataset, responses of other LLMs or human preference data; no regeneration described (section 2, properties 4 and 5) | DPO only (section 2, property 6) | fixed for the whole run, initialized from an instruction-tuned model (section 2, property 6) |
| PubSwap (`nayak2026pubswap`) | math and medical (rows R and PS below) | correctness of the client's own responses on query-verifiable answer pairs (row PS.1) | -- (GRPO groups, row PS.2) | GRPO (row R, row PS.2) | -- as a preference reference; the GRPO runs carry a KL loss with coefficient 0.0001 (row PS.3) |
| Fed-GRPO (`guo2026fedgrpo`) | math and code (row S) | binary correctness reward (row FG.1) | -- (GRPO groups, row FG.2) | GRPO (row S, row FG.2) | -- as a preference reference; the objective has a KL term to a reference policy, with coefficient 0 in the experiments (row FG.3) |
| Fed-SE (`chen2025fedse`) | agent environments (row AI.3 of `02_related_rows.md`) | task success of the client's own trajectories (row AI.1) | -- (failed trajectories discarded, row AI.1) | maximum likelihood on successful trajectories (row AI.1) | -- (no preference term, row AI.1) |
| FedExec-SQL | Text-to-SQL | gold SQL in warm-up; execution labels computed at the client against the gold result in preference rounds (outline 3.3.2, 3.5.1) | samples of the round's global model, rebuilt each preference round (outline 3.6.1, 3.6.2) | FedAvg SFT warm-up, then DPO term plus NLL term (outline 3.3.2, 3.7.2) | the round's global model (outline 3.7.1) |

Rows added for the two GRPO cells (read 2026-12-11).

PubSwap: arXiv 2604.12160v1, PDF, https://arxiv.org/abs/2604.12160v1, Secs. 3.1 to 3.4 and Table 9 read on 2026-12-11.

| Statement | What the paper says | Quotation | Locator |
|---|---|---|---|
| PS.1 Client supervision | A client holds questions with answers that can be checked; the Balanced rule speaks of correct and incorrect answers, so the reward is the correctness of a response. The reward function itself is written only as r(x, y). | (1) "The local dataset at each client n ∈ [N] consists of query-verifiable answer pairs" (2) "under Balanced, a local answer is replaced by a global correct answer only when the local answer is incorrect." | (1) Sec. 3.2, p. 4. (2) Sec. 3.4, p. 6. |
| PS.2 Objective, pairs | GRPO: group-normalized advantage of K responses to one prompt and the clipped surrogate (Eqs. 1 and 2); no preference pairs. | "the advantage is computed as A_k(x, y_k) := (r(x, y_k) − r̄(x)) / σ(x)" | Sec. 3.1, Eqs. (1) and (2), p. 4. |
| PS.3 Reference model | Eq. (2) has no KL term, but the configuration tables of the runs list a KL loss coefficient of 0.0001 (the reference model of that loss is not named in the sections read). | "KL loss coefficient 0.0001" | Table 9 (Qwen3-1.7B), p. 21; the same value in the other configuration tables of the appendix. |

Fed-GRPO: arXiv 2610.11502v1, PDF, https://arxiv.org/abs/2610.11502v1, Sec. 2 (preliminary on GRPO), Sec. 6.1 and the training details of the appendix read on 2026-12-11.

| Statement | What the paper says | Quotation | Locator |
|---|---|---|---|
| FG.1 Client supervision | Binary correctness reward; in the appendix, a binary accuracy reward on the extracted answer. | (1) "under GRPO with a binary correctness reward" (2) "The reward function is a binary accuracy reward that checks whether the extracted" | (1) Sec. 6.1, p. 8. (2) Appendix, training details, p. 19. |
| FG.2 Objective, pairs | GRPO on groups of rollouts with group-normalized rewards; no preference pairs. | "optimizes the policy πθ by maximizing the following objective" | Sec. 2, Eq. (1), p. 3. |
| FG.3 Reference model | Eq. (1) includes β D_KL(πθ ∥ πref); the experiments set the KL coefficient to 0. | (1) "β controls the KL penalty strength" (2) "KL coefficient βKL = 0" | (1) Sec. 2, p. 3. (2) Appendix, training details, p. 19. |

Points for the editor (2026-12-11):

- Every cell of the six rows has a fact row. The FedExec-SQL row rests on the method as the outline states it, not on a fact row.
- The column "Reference model" reads as the reference of a preference term (the caption of the earlier Table 1 said "preference reference model"). Under that reading "--" holds for PubSwap and Fed-GRPO. If the caption says only "reference model", a reader of PubSwap's configuration finds a KL loss (coefficient 0.0001) against a reference, so the caption should keep "preference" or the PubSwap cell should name its KL term.
- Zhang et al.: "supervised" is our reading of training on gold (question, SQL) pairs; the paper does not name the loss. The cell says "supervised", not "cross-entropy" or "NLL".
