# How federated preference-optimization and federated RL papers for LLMs set up and write their client-heterogeneity experiments

Scope: 11 papers (2024 to 2026) not in the already-read list (FedPDPO, Fed-GRPO, FGRPO, OpenFedLLM, FedBiscuit, FedAgent project page, PubSwap, FedMOA), plus one supporting FL paper. FedAgent is included again because its full PDF (not the project page) was read here; it carries the setup and write-up closest to our finding. Everything is read from full text unless marked "(abstract)" or "(search snippet)". "FL" = the paper's plain FedAvg baseline; "pp" = percentage points. Remedy numbers are kept short (secondary).

## Q0. Per paper: how the heterogeneity experiment is set up and how it is written

### Takeaway
None of the papers numbers a research question about heterogeneity; they carry it as an intro question (FedAgent "(Q2) Is FedAgent robust when clients are heterogeneous?"), a section title that states the finding (FedGD "A Single Federated Model Suffices, Until Group Imbalance"; FedAgent "5.2 Impact of Task-Level Heterogeneity" / "5.3 Impact of Environment-Level Heterogeneity"), or a run-in paragraph under main results (FedVPA-GP "Robustness to Heterogeneity and Data Sparsity"; FedGRPO-AAAI "Client Number."). The best-built one (FedAgent) states the question, anchors it with a uniform-split section against centralized and local training first, then varies one skew axis at a time with the global mixture fixed, and writes the null result as a finding with a mechanism.

### Cited Findings

**1. FedAgent, "Is Decentralized LLM Agent RL Robust to Heterogeneity? An Asymmetric Tale" (Chen, Zhu et al., NeurIPS 2026, full PDF)** — [FedAgent PDF](https://fed-agent.github.io/pdf/FedAgent.pdf); [GitHub](https://github.com/sunblaze-ucb/FedAgent)
- Setup.
  - Task: LLM agent RL (GRPO main, PPO appendix) on WebShop and ALFWorld; Qwen2.5-1.5B/3B/7B-Instruct, Llama-3.2-3B-Instruct; 3 seeds.
  - Clients: 100 clients x 100 task instructions each, M = 2 clients per round, E = 3 local epochs, T = 70 rounds (Sec. 5.1).
  - Skews, one axis at a time, global mixture held fixed (design properties D1 to D4, Sec. 3.2):
    - Preference (task type): client category distribution from Dirichlet(p0 (1 - omega)/omega), omega = 0.01 (near uniform) to 0.99 (one or two categories per client).
    - Coverage (pool size): Beta-shaped, xi = 256 (near uniform) to xi = 1.
    - Hardness: tasks pre-labeled by the success rate of the pretrained checkpoint; per-client success quotas Beta-shaped, xi' = 256 to xi' = 1, equal pool size. Motivation in the text: "a client whose tasks the policy almost never solves yields few positive samples and hence little learning signal".
    - Environment-level: five per-client WebShop variants (Catalog Split, Field-Subset Index, BM25 Reweighting, Lookalike Injection, Rank Wrapper), task split uniform (Sec. 5.3).
  - Each skew is quantified by a dispersion measure (Delta_pref = mean squared L2 deviation of category marginals, Delta_cov = squared CV of pool sizes, Delta_hard = variance of client success rates).
  - Anchors: centralized (pooled, matched at 210 epochs) and local training on three random clients (21, 42, 84). Metric: success rate (ALFWorld, WebShop) and WebShop task score.
- Write-up.
  - Questions in the Introduction: "(Q1) Is FedAgent effective under a uniform client distribution, i.e., does it match centralized agent training?" and "(Q2) Is FedAgent robust when clients are heterogeneous?"
  - Section order: 3 "Two-Level Agent Heterogeneity" (definitions and partition algorithms, Fig. 3 shows client compositions at omega = 0.01 and 0.99); 4 "Asymmetric Robustness Mechanism" (theorems, then 4.4 "Four Empirical Patterns Explained by the Mechanism", A/B/C/D curve shapes predicted before the results); 5 "Empirical Results": 5.1 "FedAgent under Uniform Client Distribution" (Table 1, Fig. 4), 5.2 "Impact of Task-Level Heterogeneity" (Fig. 5, six panels, extreme vs near-uniform curves only), 5.3 "Impact of Environment-Level Heterogeneity" (Fig. 6).
  - Claim sentences: abstract "FedAgent is robust to task-level heterogeneity but non-robust to environment-level heterogeneity"; Sec. 5.2 "FedAgent remains robust even under extreme task-level heterogeneities, across all three sub-types"; "Moving each axis from near-uniform (grey) to its extreme (blue) shifts the converged plateau only marginally, and in several panels the extreme-heterogeneity curve even converges above the near-uniform one"; "The extreme-vs-uniform spread therefore lies within this training-noise floor rather than reflecting a systematic penalty"; "the converged plateau is indistinguishable from the near-uniform baseline up to this training noise".
  - What they say when the baseline does not drop: they explain it (Theorem 1: "the federated objective equals the centralized objective on the mixture task distribution"; "the loss landscape faced by the optimizer is invariant to how tasks are split across clients", because the task descriptor is in the prompt) and immediately contrast it: "This stands in sharp contrast to environment-level heterogeneity (§5.3): there, the same federation can degrade far beyond the noise floor, up to collapse".
  - Noise yardstick used for "no effect": validation curves "can vary by 10-20 points from one round to the next".
- Numbers.
  - Table 1 (uniform split, GRPO): ALFWorld All, Qwen2.5-1.5B: FedAgent 63.0 +/- 2.4, centralized 56.2 +/- 5.6, local 12.5 to 35.9. WebShop success, Llama-3.2-3B: 57.8 vs 56.8 vs 26.6 to 39.1. Text: gap "within +/-2.6 pp on both WebShop columns, and between +0.5 and +6.8 pp on the noisier ALFWorld All column".
  - Fig. 6 (environment-level, GRPO): Catalog Split about 40% (PPO about 60%, equal to uniform); Field-Subset Index and BM25 about 15 to 35%; Lookalike about 34%; Rank Wrapper about 10 to 13% "with round-to-round oscillation and no learning progress".

**2. FedLLM-Bench (Ye et al., NeurIPS 2024 Datasets and Benchmarks)** — [FedLLM-Bench](https://arxiv.org/html/2406.04845)
- Setup.
  - Natural splits only, no Dirichlet and no IID row. Fed-ChatbotPA (DPO): 747 clients (users of Chatbot-Arena), 9,508 pairs, 13 +/- 21 per client. Fed-Aya 38 clients (671 +/- 815), Fed-ChatbotIT 237 (26 +/- 33), Fed-WildChat 100 (527 +/- 477) (Table 1).
  - Fed-ChatbotPA: 10 clients per round, 200 rounds.
  - Anchors: base model and local training (Table 5).
  - Compared aggregators: FedAvg, FedProx, SCAFFOLD, FedAvgM, FedYogi, FedAdagrad, FedAdam.
  - Metrics: MT-Bench-1, Vicuna, AdvBench, MMLU.
- Write-up.
  - No RQs. Heterogeneity is shown descriptively before any training, in 3.3 "Analysis of training datasets": per-client length (Fig. 1b), root verbs (Fig. 2), IFD quality (Fig. 3), t-SNE of embeddings (Fig. 4), quantity (Fig. 5), language (Fig. 1a), and for the DPO set per-client length preference and quality-preference gap (Figs. 1c, 1d). Then 4.1 "Benchmark results", one table per dataset (Tables 2 to 5).
  - Claim sentences: "FedAvg is a robust method in this scenario." (Table 4 caption); "the other baseline methods are shown to be effective in tackling data heterogeneity in other tasks"; "training from pre-trained model itself benefits tackling the issue of data heterogeneity"; "which could make some model-level optimization techniques not as effective as before"; "with a small number of local steps (e.g., 10), reducing the risk of overfitting on local datasets".
  - When heterogeneity-specific aggregators do not beat FedAvg, the paper states it and gives the two reasons above. It does not call this a weakness of the benchmark.
- Numbers. Table 5 (Fed-ChatbotPA, average of MT-Bench-1 and Vicuna): base 5.14, local 5.37, FedAvg 5.75, FedProx 5.78, SCAFFOLD 5.77, FedAvgM 5.79, FedYogi 5.48, FedAdagrad 5.60, FedAdam 5.52.

**3. FedGD, "Rethinking Personalized Reward Modeling for LLMs under Preference Heterogeneity via Group-Debiased Federated Learning" (arXiv 2608.01556)** — [FedGD](https://arxiv.org/html/2608.01556v1)
- Setup.
  - Synthetic data: 52K UltraFeedback and p-Soups prompts with GPT-4o-mini response pairs on two style axes. 40 clients with 650 samples per axis, 4 ground-truth groups (Elementary/PhD x Humorous/Non-humorous). Skew = group size only: balanced 10/10/10/10 vs imbalanced 15/15/5/5. Per client, 50 validation and 50 test samples.
  - Real-world data: Reddit TL;DR, 34 annotators as clients, 144,502 samples, natural imbalance.
  - Anchors: Local, FL (FedAvg), CL (pooled), Multi-CL (one centralized model per true group, oracle).
  - Model: Qwen2-0.5B, LoRA r = 8, 5 clients per round.
  - Metric: personalized accuracy after k local steps (acc^0, acc^10).
- Write-up.
  - No RQs. The heterogeneity analysis is its own section placed before the method results, with a heading that states the finding: "3. A Single Federated Model Suffices, Until Group Imbalance", with 3.1 "FL Suffices Under Balanced Groups" and 3.2 "Group-Debiased Sampling Restores FL Under Imbalance". Then 5 "Experiments and Results": 5.1 "Main Results", 5.2 "Robustness to the Choice of K".
  - Intro question: "what makes a good initialization for personalized reward modeling under preference heterogeneity?"
  - Table and figure order: Table 1 (diagnostics, balanced), Fig. 2 (group-wise accuracy over local steps, balanced), Table 2 (imbalanced diagnostics), Fig. 3 (group-wise accuracy, imbalanced), Table 3 ("PFL accuracy comparison over clients from a single seed"), Table 4 (real world, other models), Table 5 and Fig. 4 (K).
  - Claim sentences: abstract "a single FedAvg model, despite starting at nearly random accuracy, surpasses reward models trained separately" and "Group imbalance breaks this effect as the cancellation becomes asymmetric"; Sec. 3.2 "imbalanced FL commits to the majority side".
  - When the baseline recovers, they say so in 5.1: "indicating that group imbalance slows rather than prevents federated optimization"; "On the synthetic datasets, FL eventually catches up after sufficient personalization".
- Numbers. Tables 1 and 2 (200 rounds): FL acc^10 93.45 (balanced) vs 61.75 (imbalanced). Table 3 (400 rounds): FL 92.45 +/- 3.76 balanced, 90.55 +/- 5.20 imbalanced, 63.00 +/- 9.10 real world; FedGD 94.55, 92.35, 64.41.

**4. FedVPA-GP, "Federated Variational Preference Alignment with Gumbel-Softmax Prior for Personalized User Preferences" (Koo, Kim, Jang, Ok; arXiv 2605.30873)** — [FedVPA-GP](https://arxiv.org/html/2605.30873)
- Setup.
  - HH-RLHF, 80/10/10 split. "strict Non-IID partition where clients are divided into two disjoint groups": 50% of clients hold only helpfulness pairs, 50% only harmlessness pairs. No IID or centralized anchor; rows per client not reported.
  - K in {10, 50, 100}; 5 clients per round at K = 10, 10 per round at K = 50 and 100.
  - Ratio stress test: 70/30, 30/70, 80/20, 20/80 at N = 10. Unseen-client test: 20 clients, 5 seen and 5 unseen per cluster.
  - Models: Qwen-2 0.5B and Gemma-2B, LoRA.
  - Baselines: FedDPO, FedBiscuit, FedVPL. Metric: GPT-4(o) win-rate for helpfulness and harmlessness.
- Write-up.
  - No RQs. "5.2 Personalized Preference Alignment", with run-in paragraphs "Overcoming the Limits of Monolithic Reward Models" and "Robustness to Heterogeneity and Data Sparsity". Then 5.3 "Analysis" ("Generalization to Unseen Clients"), 5.4 "Ablation Study" ("Robustness to Client Population Ratios").
  - Table order: Table 1 (main results over N in {10, 50, 100}), Table 2 (unseen clients), Fig. 3 (latent distributions), Fig. 4 (ablation), Table 3 (population ratios).
  - Heterogeneity is told through client count, not through a skew level: "As the number of clients increases, the amount of data each local client possesses becomes increasingly sparse"; "the performance of baselines, and even the naive FedVPL, deteriorates notably under these conditions"; "While monolithic approaches struggle to maintain performance amidst this increased noise, FedVPA-GP exhibits robustness".
  - The partition is called "an idealized symmetric case", which motivates Table 3.
- Numbers. Table 1 (Qwen-2): FedDPO helpful/harmless 48.12 / 77.34 at 10 clients vs 41.48 / 67.15 at 100 clients; FedVPA-GP 66.45 / 89.21 vs 55.18 / 82.31, so the method also drops by about 11 helpful points.

**5. FedGRPO, "Privately Optimizing Foundation Models with Group-Relative Rewards from Domain Clients" (AAAI; arXiv 2602.12014)** — [FedGRPO](https://arxiv.org/html/2602.12014)
- Setup.
  - Clients act as reward models for a server policy.
  - Data: 2,000 training samples per experiment. Dir(beta = 0.1) "to simulate data heterogeneity"; what the Dirichlet is over is not stated.
  - Clients: 4 to 20, up to 320 rounds.
  - Anchor: Central-GRPO (upper bound). Baselines: Fedpetuning, DPSDA-FL. Metric: Pass@1.
- Write-up.
  - No RQs. 4.2 "Comparison with Baselines", 4.3 "Performance Without Answers" (the only part labeled non-IID), 4.4 "Communication Efficiency", 4.5 "Ablation Study" with run-in "Client Number.".
  - Says "FedGRPO is assessed under both IID and Non-IID conditions", but no table is labeled IID, and no beta is varied.
  - Client-count claim: "FedGRPO demonstrates consistent performance improvements as more clients participate."
- Numbers.
  - Table 1 (7B): OpenR1-Math 0.388 vs Central-GRPO 0.379.
  - Table 2 (non-IID): Qwen2.5-Math-1.5B 0.310 vs 0.323; Qwen2.5-Math-7B 0.327 vs 0.369.
  - Fig. 3: about 0.29 at 4 clients to 0.36 at 20 clients.

**6. pFedDPO, "Personalized Federated Direct Preference Optimization via LoRA Adapters" (arXiv 2610.12885)** — [pFedDPO](https://arxiv.org/html/2610.12885)
- Setup.
  - Data: SHP (main) and HH-RLHF (appendix). N = 5 agents "holding 120 disjoint non-IID preference pairs"; the Limitations section says "120 randomly partitioned pairs per agent".
  - Model and schedule: DistilGPT-2, 80 rounds.
  - Anchors: centralized DPO, vanilla FedDPO. Metrics: gradient norm, DPO loss, reward accuracy, gradient diversity kappa^2.
- Write-up.
  - No RQs and no numbered subsections; section 5 "Experiments" uses run-in labels "Comparative study.", "LoRA Rank Ablation.", "Gradient Diversity and Participation Ablation.".
  - Heterogeneity evidence: per-client accuracy (Fig. 3, Fig. 9) and kappa^2 curves (Fig. 5, Fig. 8). Claim: "consistent with heterogeneous preferences across agents rather than a single dominant agent driving the average".
  - Federated above centralized is explained away: "This is not a failure of centralized training in principle, but a consequence of the experimental regime"; "Centralized DPO is therefore not an oracle in this setup."
  - Limitation: "domain-based partitions ... are important future work".
- Numbers. Table 3 (SHP, round 80): reward accuracy, centralized about 0.75, FedDPO about 0.82, pFedDPO about 0.80.

**7. Distributed DPO (Jiang, arXiv 2605.20696)** — [Distributed DPO](https://arxiv.org/pdf/2605.20696)
- Setup.
  - Data and model: SHP and HH-RLHF, DistilGPT-2. 5 agents x 120 disjoint pairs; Appendix E says each slice creates "a heterogeneous (non-IID) data partition representative of the federated setting".
  - Anchors and variants: centralized DPO ("oracle, pooled data"), FedDPO with S = 5 and S = 3, and decentralized DPO.
  - Ablations: local steps E, participation S, staleness, graph topology. No heterogeneity sweep.
- Write-up.
  - Theory paper; experiments in "7. Numerical Results" serve to "validate the theoretical claims". The partition is described only as what makes "the non-IID heterogeneity kappa required for theoretical bounds to manifest empirically".
  - Fig. 6 text: "Centralized DPO (blue) performs worst", explained by effective batch size ("FedDPO full aggregates across S = 5 agents (effective batch 5x4=20)"). On participation, "the dominant residual gap is the variance floor rather than heterogeneity drift".

**8. FedRLHF (Fan et al., arXiv 2412.15538)** — [FedRLHF](https://arxiv.org/html/2412.15538)
- Setup.
  - MovieLens: K = 10 randomly chosen users as clients, "each with unique viewing histories and preferences", simulated feedback, local reward models.
  - IMDb: 50,000 reviews over K = 5 clients, about 10,000 each, framed as separate platforms "introducing natural data heterogeneity"; split method not given. Per-client reward weight lambda_k from 0.1 to 0.9.
  - Anchor: centralized (IMDb). Seeds: 5 runs (MovieLens), single seed (IMDb).
- Write-up. Experiments are organized by dataset (6.1 MovieLens, 6.2 IMDb) with no heterogeneity section. Evidence is per-client Spearman (0.0613 to 0.6126, Figs. 2 and 3) and a federated-vs-centralized curve (Fig. 4b: FedRLHF above centralized "after approximately 1500 samples"). Being above centralized is read as "leverag[ing] diverse client data".

**9. PluralLLM (Srewa, Zhao, Elmalaki, arXiv 2503.09925)** — [PluralLLM](https://arxiv.org/html/2503.09925v1)
- Setup. Pew Global Attitudes survey; groups (countries) as clients, 60% training groups and 40% evaluation groups; FedAvg on a preference predictor; anchor: centralized GPO; 4 seeds. No skew levels.
- Write-up. Results in 4.5 to 4.7: convergence (Fig. 2), alignment score (Fig. 4), fairness index across groups (Fig. 5). Claims: "46% faster" convergence (round 634 vs 1180 epochs); about 4% higher alignment (Sec. 5 says 44%, inconsistent with the abstract); Fig. 5 caption: does "Not result in significant disparities among groups".

**10. Federated RLHF with PluralLLM reward predictors (arXiv 2512.08786)** — [arXiv 2512.08786](https://arxiv.org/html/2512.08786v2)
- Setup. Each country is a client; the server aggregates group rewards by Avg, Min, Max or an adaptive Alpha; PPO. No centralized anchor and no heterogeneity sweep.
- Write-up. Fairness index and average plus minimum alignment score per aggregator (Table 1). Claim: Alpha "consistently achieves superior fairness". Table 1 shows ties: cosine Avg AS 0.90, 0.91, 0.90, 0.91 for Alpha, Min, Avg, Max vs 0.82 for SFT.

**11. Federated KTO vs DPO (Spadea and Seneviratne, arXiv 2502.14187) (search snippet)** — [arXiv 2502.14187](https://arxiv.org/html/2502.14187)
- Setup: KTO and DPO under FedAvg, FedProx and others. In the "redistributed" setting, good and bad responses to the same prompt are on different clients, "a scenario where DPO cannot be applied". KTO is reported above DPO on MT-Bench-1, Vicuna and AdvBench. Tables not read.

**Supporting, not preference/RL: "Where to Begin? On the Impact of Pre-Training and Initialization in Federated Learning" (Nguyen et al., arXiv 2210.08090) (abstract).** "starting federated learning from a pre-trained initialization reduces the effect of both data and system heterogeneity". — [arXiv 2210.08090](https://arxiv.org/abs/2210.08090)

### Inferences
- The write-up forms in use, from strongest to weakest:
  1. The question asked in the Introduction, then answered in a section whose title names the factor ("Impact of Task-Level Heterogeneity").
  2. A section title that states the finding ("A Single Federated Model Suffices, Until Group Imbalance").
  3. A run-in paragraph inside main results ("Robustness to Heterogeneity and Data Sparsity").
  4. A single sentence in the setup ("assessed under both IID and Non-IID conditions") with no labeled result.
  Our RQ2 is fixed in wording by the advisor, so form 1 fits: the RQ is asked, and the answer section is titled by the factor.
- FedAgent's order is the template that matches our data: uniform/IID anchor against centralized and local first; then skew levels with the global mixture fixed, the partition shown as a figure of client compositions; then the factor that does change the result. For us that is IID vs alpha 0.5 vs alpha 0.1 (no change), then 5 vs 10 clients (FedAvg -3.19), with the method's gain on every row.

### Gaps
- No paper in the set gives a numbered RQ on heterogeneity; the wording of a numbered RQ answer section could not be taken from a federated preference paper.
- FedAgent Fig. 5 gives curves only; the appendix (K.3) with any per-level final numbers was not read.

## Q1. Which papers find that their skew barely lowers the federated baseline, and how do they write it up?

### Takeaway
FedAgent finds the same as us (Dirichlet task-type skew and base-model hardness skew leave federated GRPO at the near-uniform plateau) and writes it as a headline finding with a theorem and a noise yardstick. FedLLM-Bench writes "FedAvg is a robust method" and gives the pre-trained start and PEFT as reasons. FedGD writes "slows rather than prevents". The remaining papers run one partition only, so a missing drop is never shown.

### Cited Findings
- FedAgent: "shifts the converged plateau only marginally, and in several panels the extreme-heterogeneity curve even converges above the near-uniform one"; mechanism: Theorem 1 (mixture equivalence), framed against environment-level collapse. — [FedAgent PDF](https://fed-agent.github.io/pdf/FedAgent.pdf)
- FedLLM-Bench: "FedAvg is a robust method in this scenario."; "training from pre-trained model itself benefits tackling the issue of data heterogeneity"; Table 5 server-adaptive optimizers below FedAvg on the DPO set (5.48 to 5.60 vs 5.75). — [FedLLM-Bench](https://arxiv.org/html/2406.04845)
- FedGD: imbalance drop of 31.7 points at 200 rounds (93.45 to 61.75) shrinks to 1.9 at 400 rounds (92.45 vs 90.55); "group imbalance slows rather than prevents federated optimization". — [FedGD](https://arxiv.org/html/2608.01556v1)
- pFedDPO and Distributed DPO: FedDPO is above centralized DPO, explained by effective batch size; "Centralized DPO is therefore not an oracle in this setup." — [pFedDPO](https://arxiv.org/html/2610.12885); [Distributed DPO](https://arxiv.org/pdf/2605.20696)
- FedGRPO-AAAI, FedVPA-GP: no IID row, so no skew-vs-IID comparison exists. — [FedGRPO](https://arxiv.org/html/2602.12014); [FedVPA-GP](https://arxiv.org/html/2605.30873)
- Nguyen et al.: pre-trained initialization "reduces the effect of both data and system heterogeneity" (abstract). — [arXiv 2210.08090](https://arxiv.org/abs/2210.08090)

### Inferences
- Our null result (FedAvg SFT 42.50 IID vs 42.57 at alpha 0.1, skew over database difficulty) is FedAgent's hardness and preference case. FedAgent's argument transfers: schema and question are in the prompt and the executor and gold-result check are shared, so database skew is task-level heterogeneity (observable in the input), and the federated objective is the centralized one on the mixture.
- The papers that report a null result and are credible do three things: run the IID or uniform row, give a noise yardstick (FedAgent: seed spread and round-to-round variation), and give a reason. Our write-up needs the seed spread of the IID row to make 42.50 vs 42.57 read as "no effect".
- The client-count drop we see (5 to 10 clients, -3.19) has a parallel in FedVPA-GP Table 1 (FedDPO -6.64 helpful and -10.19 harmless win-rate from 10 to 100 clients, my subtraction), written as data sparsity. Our server-learning-rate result (>1 did not help) is consistent with FedLLM-Bench Table 5.

### Gaps
- FedPDPO (already read) is the DPO paper reported to find a large IID-to-non-IID drop; not re-checked here.

## Q2. What heterogeneity constructions produce a visible drop for federated preference/RL training?

### Takeaway
Two kinds of skew did not hurt: skew over which tasks a client holds, and skew over how hard they are. What hurt was: (a) per-client environments or rewards that give different correct answers to the same visible input (FedAgent Rank Wrapper about 10 to 13% vs about 60% uniform), (b) conflicting preference labels with imbalanced group sizes, mainly as slower convergence (FedGD), and (c) more clients with less data each (FedVPA-GP).

### Cited Findings
- FedAgent's condition for harm (Sec. 4.3) needs all three of: (a) the optimal trajectory visits the region where client dynamics differ; (b) optimal actions there disagree across clients; (c) the client's environment is not recoverable from the input or history. If any one fails, robustness returns (Theorem 5). — [FedAgent PDF](https://fed-agent.github.io/pdf/FedAgent.pdf)
- Task-level skews with no drop: task-type Dirichlet up to omega = 0.99, pool-size skew, and hardness skew (Fig. 5). Natural user split with 747 clients (FedLLM-Bench Table 5: FedAvg 5.75 vs local 5.37). — [FedAgent PDF](https://fed-agent.github.io/pdf/FedAgent.pdf); [FedLLM-Bench](https://arxiv.org/html/2406.04845)
- Group imbalance under conflicting labels: FedGD Tables 1 to 3 (numbers in Q0). — [FedGD](https://arxiv.org/html/2608.01556v1)
- Client count at fixed data: FedVPA-GP Table 1 (numbers in Q0). — [FedVPA-GP](https://arxiv.org/html/2605.30873)
- Chosen and rejected responses split across clients make DPO inapplicable (search snippet). — [arXiv 2502.14187](https://arxiv.org/html/2502.14187)

### Inferences
- In Text-to-SQL, the counterpart of environment-level heterogeneity would be clients whose execution or labeling differs for the same visible input (for example, different SQL dialects or engines, or schema conventions not visible in the prompt). Dirichlet skew over databases or difficulty is the task-level case.
- Label conflict does not arise in our setting: correctness is the gold execution result, so clients cannot disagree on it.

### Gaps
- No federated Text-to-SQL or code-generation paper with execution feedback turned up in these searches.

## Q3. How do papers present a heterogeneity question when the method is not an aggregator?

### Takeaway
They use four presentation forms, often combined:
- The anchor rows first, then the skew levels.
- The method's gain reported at each level or client count.
- Per-client spread or worst-client numbers.
- An update-agreement measure as supporting evidence.

### Cited Findings
- Anchor rows first: FedAgent 5.1 (uniform split vs centralized and three local clients, Table 1) before 5.2 and 5.3. Its per-client wording: local training "varies by 23-31 pp across the three client indices", while "every participant in FedAgent receives the same aggregated model, removing this source of variance entirely". — [FedAgent PDF](https://fed-agent.github.io/pdf/FedAgent.pdf)
- Gain at each level: FedVPA-GP Table 1 (FedDPO and the method at N = 10, 50, 100 on two models); FedGD Table 3 (balanced, imbalanced, real world). — [FedVPA-GP](https://arxiv.org/html/2605.30873); [FedGD](https://arxiv.org/html/2608.01556v1)
- Per-client or worst group:
  - FedRLHF: per-client Spearman.
  - pFedDPO: per-client accuracy band (Fig. 3), about 0.75 to 0.85.
  - PluralLLM and its follow-up: fairness index and minimum-group alignment score.
  - FedAgent: defines harm as the "worst-client gap" (Theorem 3).
  — [FedRLHF](https://arxiv.org/html/2412.15538); [pFedDPO](https://arxiv.org/html/2610.12885); [arXiv 2512.08786](https://arxiv.org/html/2512.08786v2); [FedAgent PDF](https://fed-agent.github.io/pdf/FedAgent.pdf)
- Update agreement: pFedDPO's gradient diversity kappa^2, used as supporting evidence; the authors say it "alone does not separate the adapter effect from training progress". — [pFedDPO](https://arxiv.org/html/2610.12885)
- Descriptive heterogeneity before training: FedLLM-Bench Figs. 1 to 5 (per-client length, quality, quantity, preference); FedAgent Fig. 3 (client compositions at both ends of omega). — [FedLLM-Bench](https://arxiv.org/html/2406.04845); [FedAgent PDF](https://fed-agent.github.io/pdf/FedAgent.pdf)

### Inferences
- A setup that fits our RQ2 and our numbers:
  - A figure of client compositions (difficulty mix per client) at IID, alpha 0.5 and alpha 0.1, as FedAgent Fig. 3 does.
  - One table with FedAvg SFT, federated DPO and our method at IID, alpha 0.5, alpha 0.1 and 10 clients, showing the gain on each row.
  - Per-client or worst-client EX on each client's own databases.
  - One mechanism sentence for the null effect of difficulty skew, citing the mixture argument (FedAgent Theorem 1) and the pre-trained-start argument (FedLLM-Bench; Nguyen et al.).

### Gaps
- None of the papers read reports per-client results for a preference method under Dirichlet skew, together with an IID row.
