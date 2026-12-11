# A federated-specific component: what the literature offers, and what could show a gain here

Read 2026-12-11. Question: which published federated mechanism (aggregation,
calibration, server step, drift control, sample sharing, many clients or
partial participation) could become a component of the method that is
specific to the federated setting, fits the story (execution feedback
computed at the clients), and could show a measured gain over the method as
it is.

How the papers were read. 47 papers, opened on arXiv (HTML or PDF), on
the IJCAI proceedings PDF (FedPrism) or the ICLR proceedings PDF (FRLoRA).
Three groups were read in parallel by three readers; two key tables were
opened again here (RoLoRA Table 1, Fed-SE section 5.1). The "Read" column
says how each number was obtained:

- **V**: copied from the paper text (verbatim).
- **S**: from a page-reading tool that summarizes the full HTML; the numbers
  come from the tables it read, but the wording is the tool's. Check before
  quoting in the paper.
- **A**: abstract or search snippet only.

Venues are given only when the paper or its arXiv comment states one;
otherwise "arXiv preprint".

The two survey notes in `research_notes/Federated papers cơ chế tương tự/`
list most of these papers by evaluation design; this note goes into the
mechanisms and the size of their effect.

---

## 1. What the measurements here already settle

| Fact (from `LAB_LOG.md` and `RESEARCH_STATE.md`) | Consequence for a federated component |
|---|---|
| Clients pooled at one site, Spider: 78.95 against 78.20 federated (not separated); BIRD cell running | At 5 clients a component that only repairs averaging can win at most about 0.75 EX on Spider. A larger gain has to come from something pooled training does not have |
| Client weights by pair count, question count or equal: within 0.5 EX | Re-weighting schemes start from a measured spread of 0.5 |
| Averaging B·A and truncating to rank 16: no row moves more than 0.6. The factor average lies 0.027 to 0.032 of the update norm from the mean product in the preference rounds, 0.115 for FedAvg SFT at 10 clients | The aggregation error that FedEx-LoRA, FLoRA, FLoRA-NA, LoRA-FAIR, RoLoRA and FedRot-LoRA remove is small here, also at 10 clients |
| Server learning rate 1.5 and 2 lower the method in every row; 2 raises FedAvg SFT at 10 clients (41.46 to 43.22). Norm of the averaged update over mean client norm: 0.55 (method, 5 clients, round 2), 0.54 and 0.78 (method, 10 clients), 0.40 (FedAvg SFT, 10 clients) | Any extrapolating server step (FedExP, Adam-style server steps, RPCA scaling of the sparse part) helps the baseline more than the method |
| 5 to 10 clients: FedAvg SFT -3.19, the method -2.48 (one seed); the product-space probe at 10 clients changes FedAvg SFT by -0.26 | The 10-client loss is not aggregation error |
| About 28% of BIRD training questions have no correct sample among 10 at the start of the preference rounds (pooled round 1: 2,672 such questions, 5,920 mixed); gold SQL as the chosen side, and NLL on gold for those questions, did not help (42.37 against 43.02) | The largest unused signal sits in the clients' data, not in the averaging. A remedy that feeds them the gold SQL again has already failed |
| Cosine between client updates: 0.31 in preference round 1, 0.05 in round 2 (FedAvg SFT at the same round 0.01). A third preference round adds nothing | Drift arguments (PubSwap, FIRM) apply to round 2 in form, but the pooled comparison says it costs little EX |
| FedProx mu 0.01 on FedAvg SFT: level | Proximal anchors add nothing; in the preference rounds the DPO reference (the round's global model) already anchors each client |

---

## 2. Per-paper facts

### 2.1 Federated LoRA aggregation

| Paper | Mechanism | Problem | Gain over its own FedAvg-LoRA, with setup | Needs | Code | Read |
|---|---|---|---|---|---|---|
| FFA-LoRA, "Improving LoRA in Privacy-preserving Federated Learning", arXiv 2403.12313, ICLR 2024 | A frozen at its random init, only B trained and averaged, so the factor average is exact | Factor average differs from product average under skew and many local steps; DP noise | Table 1, RoBERTa-L, 3 clients, severe label skew, 1000 rounds, 10 local steps: MNLI-m 82.03 to 85.05; iid 86.90 against 87.13 (no gain). LLaMA-7B GSM8K 15.68 to 17.12. Large only under DP. Below FedAvg in other papers' runs (FRLoRA Table 1, RoLoRA Table 1: 87.48 against 88.20 at 3 clients) | nothing; upload halved | not linked | S |
| FLoRA, arXiv 2409.05976, arXiv preprint (NeurIPS 2024 per `LITERATURE.md` 1.2, not rechecked) | Server stacks client A and B, so the product is the exact sum of client products | FedIT cross terms; heterogeneous ranks | Table 1, 10 clients, 1 to 3 rounds, rank 16 on attention: Llama-7B MT-bench 3.07 to 4.21; TinyLlama Dolly MMLU 16.35 to 30.80 (the FedIT value is below chance) | download grows with the sum of client ranks | github.com/ATP-1010/FederatedLLM | S |
| FedSA-LoRA, arXiv 2410.01463, ICLR 2025 | Only A is averaged; B stays at each client | aggregation error and one model under non-IID | Table 1, RoBERTa-L, 3 clients, Dir 0.5, 1000 rounds: GLUE avg 89.33 to 90.43. Table 4, QNLI: 10 clients 91.32 to 91.97, 20 clients 91.23 to 92.54 | per-client B; no single global model | github.com/Pengxin-Guo/FedSA-LoRA | S |
| RoLoRA, "Robust Federated Finetuning of LLMs via Alternating Optimization of LoRA", arXiv 2502.01755, NeurIPS 2025 (earlier workshop version 2409.02346) | Clients train only B in one round, only A in the next, so each round's average is exact | LoRA FedAvg degrades as clients increase | Table 1, RoBERTa-L, rank 4, fixed total samples, all clients each round, GLUE avg: LoRA 88.20 / 78.90 / 70.72 at 3 / 20 / 50 clients; RoLoRA 88.28 / 87.03 / 85.81. Paper: "The decline in LoRA's performance with an increasing number of clients is most likely due to less accurate model aggregation" | nothing; upload halved | not linked | V (Table 1, opened here) |
| FedEx-LoRA, "Exact Aggregation for Federated and Efficient Fine-Tuning of Foundation Models", arXiv 2410.09432, ACL 2025 | Server adds the residual mean(B_i A_i) minus mean(B) mean(A) to the frozen weights | "the average of the products is not equal to the product of the averages" | 3 IID clients, 1 round of a full local epoch, Mistral-7B rank 32: GSM8K 56.94 to 62.62. Deviation "grows with more local epochs" | high-rank residual to every client (FLoRA-NA Table 5: 101.64 M against 0.78 M download) | github.com/RaghavSinghal10/fedex-lora | S |
| LoRA-FAIR, arXiv 2411.14961, ICCV 2025 | Server solves a correction of B so that the product matches the ideal update; clients start from the corrected factors | aggregation bias, initialization lag | ViT-B/16 DomainNet, 6 clients or 18 of 30 per round: 75.75 to 77.07; feature and label skew 73.89 to 74.99. Vision only | server optimization | github.com/jmbian/LoRA-FAIR | S |
| FedRot-LoRA, arXiv 2602.23638, ICML 2026 (v1 read; v3 is newer) | Clients rotate their factors toward the previous global adapter (orthogonal Procrustes) before upload | rotational misalignment of factors | Table 1, RoBERTa-L, Dir 0.5, rank 4, 250 rounds, 20 local epochs: 3 clients 0.8712 to 0.8932, 10 clients 0.8362 to 0.8818. Llama-3-8B, 200 rounds, 30 local epochs: HumanEval 0.2877 to 0.4088. Rank 16: 0.855 to 0.865 | client compute only | anonymous.4open.science/r/FedRot-LoRA | S |
| FedRPCA, arXiv 2506.01194, arXiv preprint | Robust PCA splits client updates into a common low-rank part (averaged) and a sparse client part (averaged and scaled up) | slow FedAvg-LoRA under skew | Table 1, 50 clients, Dir 0.3, rank 4: 20News (GPT-2) 61.73 to 63.78. SVHN by clients: 20 / 50 / 100 clients +0.30 / +0.82 / +1.68. Rank 32: 94.03 against 94.05 | server SVDs, about 1.5x round time | not linked | S |
| FlexLoRA, arXiv 2402.11505, arXiv preprint | Weighted average of products, SVD, top-r_i components per client | heterogeneous client ranks | homogeneous ranks (Table 9): 0.6195 to 0.6211 Rouge-L; gains come from heterogeneous ranks | one server SVD | github.com/alibaba/FederatedScope/tree/FlexLoRA | S |
| LoRA-A2, arXiv 2410.22815, ACL 2025 | Alternating freeze plus per-client rank selection | collapse at low rank under extreme skew | RoBERTa-base, 30 clients, rank 8: Dir 0.5 92.80 to 93.24; Dir 0.01 60.96 to 70.13 | rank masks | "will be released soon" | S |
| SFed-LoRA, arXiv 2603.08058, arXiv preprint | Scaling factor alpha sqrt(N/r) on top of FedSA-LoRA | variance that grows with client count at high rank | no FedIT row; collapse shown at rank 512 | per-client B | not linked | S |
| FRLoRA, "Federated Residual Low-Rank Adaptation of Large Language Models", ICLR 2025 | Clients restart each round from principal components of the weights (PiSSA); the server adds the accumulated global update to the frozen weights, so the global update exceeds rank r | update confined to a rank-r subspace; client drift | Table 2, LLaMA-2-7B, 10 clients, 2 per round, 200 rounds, rank 32: GSM8K 34.95 to 44.27 (baselines copied from another paper). Table 5: PiSSA re-init alone gives GSM8K 36.02 | each client merges the update into its base each round | github.com/IAMJackYan/FRLoRA | V (proceedings PDF) |
| FedExP, arXiv 2301.09604, ICLR 2023 | Server step size from the spread of client updates, eta = max{1, sum of squared client norms / (2M squared norm of the mean)}; final model averages the last two iterates | slow FedAvg | CNNs, 20 participating clients: rounds to target 1.76x fewer on EMNIST. A speed-up, not final accuracy | nothing | none seen | V (PDF) |
| FLoRA-NA, arXiv 2509.26399, arXiv preprint | Server solves mixing coefficients so the product of mixed factors matches the mean product | factor-averaging error without FedEx-LoRA's download | Table 4, MNLI, full participation: 10 clients 71.54 to 81.13, 20 clients 52.62 to 74.40, 100 clients 21.39 to 48.62 | server optimization; FedIT-size communication | not found | S |
| CFLoRA, arXiv 2609.33147, arXiv preprint | Complementary channel sets updated in B or A each round, exact aggregation | exact aggregation that still trains both factors | Table D.7, RoBERTa QNLI, 25 clients: FedIT 85.01 at participation 0.2, 90.02 at 1.0; CFLoRA 88.95, 93.93 | nothing | not linked | S |

Reading. Every large gain in this group comes where FedAvg-LoRA itself
collapses: 20 to 100 clients with rank 2 to 4 (RoLoRA, FLoRA-NA), hundreds
of rounds with 20 to 30 local epochs (FedRot-LoRA), one long local epoch
(FedEx-LoRA), or DP noise (FFA-LoRA). At rank 16 and few clients the gains
are under one point (FedRot-LoRA rank 16 +1.0, FlexLoRA +0.16, FedRPCA at
20 clients +0.30). Here the measured factor-average error is 0.03 of the
update norm and closing it moved nothing.

### 2.2 Federated preference optimization and RL for language models

| Paper | Federated-specific mechanism | Problem | Isolated gain over FedAvg with the same local loss, with setup | Needs | Code | Read |
|---|---|---|---|---|---|---|
| Fed-GRPO, "Reward-Signal-Driven Federated Group Relative Policy Optimization", arXiv 2610.11502, arXiv preprint | (i) client weight = reward std / sum of stds (SWA); (ii) per-prompt weight 1 + lambda tanh((mu_global - r_q)/(sigma_global + eps)) from the gap between the prompt's local reward and the federation's mean (GRC); (iii) sparse uplink | "a large client may be nearly saturated and provide little learning signal, whereas a smaller client with high reward dispersion may produce much more informative policy gradients" | Table 4, Qwen2.5-3B-Instruct, MATH split into 5 clients by difficulty level, 12 rounds of 5 local steps, binary reward: "FedAvg-SW (no component) ... 37.10; SWA 38.01; SWA GRC 39.07; SWA GRC ASC (Fed-GRPO) 39.06". So SWA +0.91, GRC +1.06. Centralized 40.21; Local-Only 37.54. Table 5, 20 clients Dir 0.5: 36.05 to 38.02 | two scalars per client per round; the server broadcasts mu_global, sigma_global | github.com/HKU-HealthAI/Fed-GRPO | V |
| FGRPO, "Federated GRPO with Adaptive Aggregation on Non-IID Data", arXiv 2606.03094, arXiv preprint | Server weights clients by relative progress gain (mean reward over an EMA baseline, divided by volatility), softmax; Adam-style server step | advantages normalized locally are not comparable across clients | Table 3: with RPG 41.86 against 40.66 without (Open-R1), 40.76 against 38.66 (GEOQA); whether "without" keeps the server Adam step is not stated. 5 clients, Dirichlet 0.05 over difficulty tiers. Fed-GRPO's re-implementation: FGRPO 38.49 against FedAvg 37.10 | one scalar per client; server state per client | none stated | V (Table 3), S (rest) |
| FedMOA, arXiv 2602.00453, arXiv preprint | Client hypergradient weights over reward terms; server weights clients inside a task cluster by how far accuracy is from convergence | heterogeneous multi-objective rewards | Table 2, Qwen2.5-1.5B-Instruct, 15 clients, 3 rounds: 62.6 to 64.0 (aggregation alone) to 64.8. "aggregation by itself provides only limited benefit under heterogeneous reward signals" | weight vector per client | none | V |
| PubSwap, arXiv 2604.12160, arXiv preprint | At the end of each swap period a GRPO step on shared public prompts, where a client "replaces up to [k] responses with correct responses drawn from the globally collected pool, excluding its own generations" | drift with many local steps | 4 clients, Dir 0.3, LoRA r 32: Qwen3-1.7B DeepMath 48.9 / 52.7 / 50.4 / 50.7 to 51.1 / 53.0 / 53.3 / 55.8 at tau 10 / 40 / 90 / 120 local steps; Qwen3-1.7B MATH 77.9 to 77.0 at tau 10; Llama-3.2-3B medical 58.7 to 57.5 at tau 10. Gain grows with tau and with skew (Table 4, alpha 0.1) | public data at server and clients; responses on public prompts uploaded | "supplementary material" | V (mechanism), S (numbers) |
| Fed-SE, arXiv 2512.08870, arXiv preprint | Clients train on successful rollouts of the global policy; a per-client buffer "merges historical data with newly discovered successful trajectories", seeded with expert demonstrations; unweighted mean at the server | knowledge transfer across environments | Section 5.1, Llama2-7B-Chat, 5 environment clients: full 66.1%, "w/o History (64.1%)" (Maze 40.0 against 80.0), "w/o Filtering" 40.5%, "Weighted averaging (59.8%) underperforms simple averaging" (weights by number of successes) | per-client buffer across rounds | github.com/Soever/Federated-Agents-Evolution | V (opened here) |
| Lorar, in "Federated Learning for Semantic Parsing", arXiv 2305.17221, ACL 2023 | Client weight proportional to data size times training-loss reduction in the round | heterogeneous Text-to-SQL clients | Table 2, T5-base, 8 single-domain SQL datasets as clients, 60 rounds: FedAvg 40.03 to 60.16 macro EM; FedOPT 58.32 to 62.55. Table 3: "FedOPT equal 61.04 68.13; FedOPT lorar 62.55 69.39": equal weights recover most of it | one scalar per client | github.com/OSU-NLP-Group/FL4SemanticParsing | V |
| FewFedWeight, arXiv 2212.08354, arXiv preprint | Energy-weighted pseudo outputs from the global model; client weight proportional to its training loss | few-shot multi-task clients | Table 2, BART-base, 4 clients: APIR 27.0% without dynamic aggregation, 30.5% with | one scalar; much more client compute | none | V |
| FedBiscuit, arXiv 2407.03038, ICLR 2025 | Clients train preference selectors; server clusters clients, labels its own generations, runs DPO at the server | preference heterogeneity, reward hacking | no same-pipeline FedAvg control; win rate FedDPO 49.03, FedBis 86.69 | server prompts | github.com/HarliWu/FedBiscuit | S |
| FedGRPO (Zhu et al.), arXiv 2602.12014, AAAI 2026 oral | Clients score server samples; server picks expert clients per question; server-side GRPO | learning from client expertise without training clients | no same-loss FedAvg control | 100 labelled samples at the server | github.com/Liar-Mask/FedGRPO | S |
| FedPDPO, arXiv 2603.19741, arXiv preprint ("under review") | Shared LoRA plus private head, reward head and bottleneck adapter | non-IID preferences | DistilGPT2 IMDB, 10 clients: 76.45 to 85.23 | per-client modules; no single model | "upon acceptance" | S |
| pFedDPO, arXiv 2610.12885, AAAI Fall Symposium 2026 | Base averaged, LoRA kept local | personalization | gradient norm lower, reward accuracy about 0.80 against 0.82 (figures) | per-client adapter | none | S |
| FedVPA-GP, arXiv 2605.30873, ICML 2026 | Per-client latent preference with a mixture prior of peers | conflicting preferences | against its naive federated version, Gemma-2B, 10 clients 66.82 to 73.21 win rate | 256 bytes per client per round | none | S |
| FedPrism, IJCAI 2026 | Routing of samples to LoRA experts, routing learned from expert losses | fine-grained preference heterogeneity | Table 3: random routing 75.97 against 89.29 | experts, router | "available at link" (no URL) | V |
| FIRM, arXiv 2511.16992, arXiv preprint | Regularized multi-objective step inside each client | disagreement drift | figures only | none | none | S |
| Distributed DPO, arXiv 2605.20696, arXiv preprint | Convergence analysis of FedAvg + DPO; frozen reference | theory | participation S = 1 / 3 / 5: final gap about 0.56 / 0.29 / 0.10 (figure) | none | github.com/starkjiang/distributed_dpo | S |
| Preference aggregation in federated RLHF, arXiv 2512.08786, NeurIPS 2025 workshop | Server weights lower-reward clients higher (adaptive alpha) | fairness across groups | adaptive identical to average in several blocks | none | none | S |
| "Vision Paper: Why Distributed LLM Post-Training ...", arXiv 2611.05841, arXiv preprint | Synchronized reference update: broadcast the global policy as the DPO reference every T_ref rounds | "reference drift" in federated DPO | toy model only (16 M parameters); loss figures | none | none | S |

The method already uses the round's global model as the DPO reference,
which is the synchronized reference update with T_ref = 1.

### 2.3 Self-labelling, server steps, anchors, participation

| Paper | Mechanism | Problem | Gain over its plain version, with setup | Needs | Code | Read |
|---|---|---|---|---|---|---|
| FedMatch, arXiv 2006.12097, ICLR 2021 | Pseudo-labels from agreement between the client's model and H = 2 helper models of other clients, chosen by similarity; consistency loss to the helpers | few labels at clients | Table 1, CIFAR-10, 100 clients, 5% per round: 52.13 against FedAvg-FixMatch 47.01; consistency-loss ablation in a figure only ("slightly dropped") | server sends other clients' individual models every 10 rounds | github.com/wyjeong/FedMatch | V |
| SemiFL, arXiv 2106.01432, arXiv preprint | Each round the server fine-tunes the global model on its labelled data, then clients pseudo-label with it | unlabelled clients | Table 2, CIFAR-10, non-IID: FedAvg+FixMatch 41.01; global-model labels 48.89; server fine-tune 80.42; both 85.34 | labelled data and training at the server | github (dem123456789/SemiFL...) | V |
| FedCT, arXiv 2310.05696, arXiv preprint (AAAI 2025 per the earlier note, not rechecked) | Clients share hard labels on public unlabelled data; consensus is the pseudo-label | privacy of parameter sharing | level with FedAvg on accuracy; GPT-2 IMDB 0.73 against 0.59 | public data at clients | anonymous.4open.science | S |
| FedCoFiT, "Beyond Parameter Aggregation: Semantic Consensus ...", arXiv 2605.11857, arXiv preprint | Server clusters client responses on public prompts, returns the centroid response as pseudo-label | communication, heterogeneous architectures | Table 1, TinyLlama Dolly IFEval: FedIT 43.82, FedCoFiT 51.19 | public prompts; responses uploaded | anonymous.4open.science | S |
| PPFedIT, arXiv 2403.06131, ACM TIST | Global model generates synthetic data from local examples; local filter; two LoRA sets mixed | few-shot clients | Table 2, LLaMA-2-7B: FedAvg 20.4, SCAFFOLD 20.8, PPFedIT 26.2 average win | +2.9 min per round | none | S |
| FeS, arXiv 2212.05974, MobiCom 2023 | Curriculum pacing of confident pseudo-labels | few-shot mobile NLP | pacing ablated for time only | client inference | github.com/UbiquitousLearning/FeS | S |
| FedDQC, arXiv 2410.11540, arXiv preprint | Clients score data with the global model (instruction-response alignment), drop low scores, train easy to hard | noisy client data | Table 1, LLaMA2-7B, 50% synthetic noise: 0.681 to 0.751 | client inference | none | S |
| FedDF, arXiv 2006.07242, arXiv preprint | Server distils the ensemble of client models into the average on unlabelled data | non-IID fusion | CIFAR-10 alpha 0.1, 40% participation: 62.22 to 71.36; gain grows with local epochs | server data and compute | none | S |
| FedBE, arXiv 2009.01974, ICLR 2021 | Server samples models from a fitted distribution, ensembles, distils | non-IID aggregation | Table 5, 10 of 100 clients per round, Tiny-ImageNet non-IID: 27.5 to 32.4 | server unlabelled data | github.com/hongyouc/FedBE | S |
| MOON, arXiv 2103.16257, CVPR 2021 | Contrastive pull toward the global model's representation | drift | CIFAR-10, 10 clients: 66.3 to 69.1 | previous local model per client | github.com/QinbinLi/MOON | S |
| FedNTD, arXiv 2106.03097, NeurIPS 2022 | Distillation to the global model on not-true classes | forgetting | gain grows as participation drops (Table 10: 0.05 participation 33.06 to 46.99); classification only | none | github.com/Lee-Gihun/FedNTD | S |
| OpenFedLLM, arXiv 2402.06954, arXiv preprint | benchmark of 7 aggregators | none | federated DPO on UltraFeedback, MT-Avg: FedAvg 4.516, FedProx 4.463, SCAFFOLD 4.163; "FedAvg performs the best on UltraFeedback" | none | github.com/rui-ye/OpenFedLLM | V (PDF) |

No paper was found that applies a stale-update memory (MIFA, FedVARP,
FedAU) or loss-based client selection to federated LoRA fine-tuning of a
language model (four searches). The participation evidence for LoRA is one
sweep (CFLoRA, about -5 points for FedIT from full participation to 0.2 at
25 clients) and single rates elsewhere.

---

## 3. Mapping to this method

| Mechanism (papers) | Does its problem exist here? | Fits the story (execution feedback at clients)? | Check without training? | Rough cost |
|---|---|---|---|---|
| Exact or better product aggregation (FedEx-LoRA, FLoRA, FLoRA-NA, LoRA-FAIR, FedRot-LoRA, FlexLoRA) | No at 5 and 10 clients: error 0.03 of the norm, probe moved nothing. Unknown at 20 | No; it is LoRA plumbing and helps FedAvg SFT equally | Yes: the round records already log `overall_relative_product_error`; re-aggregate saved adapters | minutes plus one evaluation per row |
| Alternating or one-factor training (RoLoRA, FFA-LoRA, LoRA-A2, CFLoRA) | Only if 20 clients make FedAvg-LoRA collapse as in RoLoRA Table 1 (rank 4, GLUE) | No | No, needs training | a full line |
| Personal modules (FedSA-LoRA, FedPDPO, pFedDPO, FedVPA-GP, SFed-LoRA) | No: one deployed model, test databases unseen | No | No | out |
| Extrapolating server step (FedExP, FGRPO's Adam step, FedRPCA scaling) | Measured: hurts the method. With the measured norm ratios FedExP's rule gives about 1.65 for the method's round 2 at 5 clients (where 1.5 cost 0.72) and about 3.1 for FedAvg SFT at 10 clients (where 2 gained 1.76) | No | Already done (`server_lr`) | none |
| Client weights from execution statistics (Fed-GRPO SWA, FGRPO RPG, Lorar, FewFedWeight, adaptive alpha) | Weakly: client pass rates and pair counts differ a lot, but measured weights differ by at most 0.5 | Yes: weights come from the clients' execution labels | Yes, for the last preference round only (earlier rounds change the next start) | minutes plus one BIRD dev evaluation per row |
| Per-question calibration against the federation's mean pass rate (Fed-GRPO GRC) | Yes in form: clients differ in difficulty, and the method weights every mixed question the same | Yes: per-question pass rates from execution, two scalars through the server | No, a loss change | one BIRD preference round, 6 to 8 h |
| Correct samples from other models for questions with none (FedMatch helpers, PubSwap swap, Fed-SE buffer) | Yes: 28% of questions give no pair | Yes: execution makes any model's sample checkable at the client | Partly: coverage (how many uncovered questions gain a verified correct sample) needs sampling and labeling only | about 2 h for the coverage probe (estimate), then one preference round |
| Server step on public data between aggregation and broadcast (SemiFL, FedDF, FedBE, PubSwap's public step) | Unclear: pooled is level with federated, and published gains are in vision or at many local steps | Yes in form: the same execution-labelled loss at the server on public databases (the secondary part of `RESEARCH_STATE.md` 3.1) | No; one server step on a saved aggregate is a short training job | 3 to 4 h for one step on Spider train, plus evaluation (estimate) |
| Anchors and drift terms (MOON, FedNTD, FedProx, SCAFFOLD, FIRM, synchronized reference) | No: the DPO reference already is the round's global model; FedProx level; SCAFFOLD below FedAvg for federated DPO in OpenFedLLM | No | No | out |
| Partial-participation memory (MIFA, FedVARP) | Only in a partial-participation run, not queued | No | No | out unless that run exists |

---

## 4. Ranked candidates

### 1. Helper sampling for questions with no correct sample

Mechanism. A client samples 10 SQL per question from the round's global
model, as now. For each question with no correct sample it draws extra
samples from models the federation already gives it at no extra
communication, executes them on its own databases and keeps a verified
correct one as the chosen side of the question's pairs (the rejected side
stays a sample of the global model). Two helpers need nothing new:

- the leave-one-out model, the average of the other clients' adapters,
  which a client can compute from the global factors, its own last factors
  and its weight (A and B are averaged separately, so the subtraction is
  exact per factor; the server sends one more scalar, the client's weight);
- the client's own adapter from the previous round.

A third, stronger helper (the individual adapters of other clients, as in
FedMatch) sends single-client updates to other clients and changes what
leaves a client in practice; it needs the owner's decision.

Sources. FedMatch (helper models of other clients for pseudo-labels),
PubSwap (correct responses from other clients replace a client's incorrect
ones; gain grows with local steps and skew, mixed at few local steps), Fed-SE
(buffer of verified successes: "w/o History" 64.1% against 66.1%, Maze 40.0
against 80.0). The leave-one-out helper was not found in the papers read.

Why it could show a gain. It acts on the 28% of questions that give no pair,
which no server-side change can reach, and it can go beyond pooled
training, which has one model to sample from. It cannot be applied to
FedAvg SFT, so a gain is the method's own. It should matter most where
client models differ: 10 or 20 clients and the second preference round
(cosine 0.05).

Cheapest experiment that settles it (no training). On the questions with no
correct sample in preference round 1 of `bird_k2`, sample 10 SQL from each
helper, label them, and count the questions that gain a verified correct
sample. Compare against 10 and 20 more samples from the global model on the
same questions (equal budget). Also record the log-probability under the
global model of the newly found correct samples and of the gold SQL. The
direction goes on only if the helpers cover clearly more questions than the
same budget from the global model, and their correct samples lie closer to
the global model than gold SQL does. Needs the client adapters of
`bird_sft/round_2` (saved client adapters were used by the re-aggregation
probes; whether this round's are kept was not checked).

Main risk. The client's own adapter was trained on the gold SQL of these
questions, so its correct samples may be near-copies of gold, and gold as the
chosen side has already failed. The leave-one-out model is close to the
global model, so its coverage may equal that of more samples from the global
model, in which case the part is an adaptive sampling budget, not a
federated part.

### 2. Federation-calibrated question weights (with execution-based client weights as a free probe)

Mechanism. Each client sends the mean and spread of its questions' pass
rates (two scalars); the server broadcasts the federation's mean and spread;
each client weights the pairs of a question by
1 + lambda tanh((mu_global - pass_rate_q) / sigma_global), so questions that
are hard for the federation count more. The client-weight half (weight by
the spread of pass rates, by progress between rounds, or by loss reduction)
needs no training.

Sources. Fed-GRPO (Table 4: SWA +0.91, GRC +1.06 on a 5-client
difficulty split with a binary reward, close to this setup), FGRPO (RPG +1.2
and +2.1, control unclear), Lorar (equal weights recover most of its gain),
FewFedWeight.

Why it could show a gain. The setup is the one where Fed-GRPO measured its
effect: clients split by difficulty, a binary verifiable reward, 5 clients.
The signal exists only because clients execute, and it does not transfer to
FedAvg SFT. Where: the second preference round, where many mixed questions
are easy ones the model nearly solves.

Cheapest experiment. First, free: re-aggregate the client adapters of the
last preference round of `bird_k2` (and of the 10-client line) with weights
by pass-rate spread and by loss reduction, evaluate on BIRD dev; expect at
most about 0.5, the measured spread of weights. Then one preference round
with the question weights from `bird_sft/round_2`, against `bird_k2`
round 1 (46.22).

Main risk. Most of the per-question part is a difficulty weighting that a
single site could also apply; the federated part is only the use of the
federation's mean instead of the local one. The weighting has to win against
the measured null of client weights, and Fed-GRPO's +1.06 is one model, one
seed setting.

### 3. Server preference step on public data each round

Mechanism. Between averaging and broadcast, the server runs the method's own
loss (sample, execute, pair, DPO + NLL) on public Text-to-SQL with public
databases (Spider train for the BIRD clients), starting from the averaged
adapter.

Sources. SemiFL (server fine-tune each round carries most of its gain: 41.01
to 80.42 alone, 85.34 with global-model labels, vision with labels only at
the server), FedDF and FedBE (server-side distillation on public data, 62.22
to 71.36 and 27.5 to 32.4 in vision), PubSwap (public step at clients,
mixed at few local steps).

Why it could show a gain. It places the same objective in two places, which
`RESEARCH_STATE.md` 3.1 already names as the secondary part, and it is a
component of the round, not a stage before it. It may matter under partial
participation, where FedBE and FedNTD gain most.

Cheapest experiment. One server step on the aggregate of `bird_k2`
preference round 1 using Spider train, evaluated on BIRD dev against 48.76
at the next round's place. 3 to 4 h (estimate).

Main risk. It lifts FedAvg SFT too (a server SFT step on public data), so the
fair comparison is with the same server step on the baseline, and the
earlier reading (`LITERATURE.md` 1.16) puts gains from public data at about
one point. Spider and BIRD differ in schema style and evidence.

### 4. Exact or alternating LoRA aggregation, only at 20 clients

Mechanism. FedEx-LoRA residual, FLoRA-NA mixing, or RoLoRA alternation.

Sources. RoLoRA Table 1 (LoRA 88.20 / 78.90 / 70.72 at 3 / 20 / 50 clients,
RoLoRA 88.28 / 87.03 / 85.81), FLoRA-NA Table 4 (20 clients 52.62 to
74.40), CFLoRA (participation 0.2).

Why it could show a gain. Only if 20 clients reproduce the collapse.

Cheapest experiment. Read `overall_relative_product_error` from the round
records of a 20-client run; if it stays near 0.03 to 0.12 as at 5 and 10
clients, this direction is closed with no evaluation. The 20-client run is
not queued (`LAB_LOG.md`, 2026-12-11).

Main risk. It is not tied to execution feedback, it helps FedAvg SFT as much
as the method, and the published collapses come with rank 4, hundreds of
rounds or fixed total data spread thinner, none of which holds here.

### Not recommended

Server step-size rules (measured against), personal modules (one deployed
model), anchors and drift terms (the DPO reference already anchors), stale
update memory (no LLM evidence, no run), cross-round buffer of verified
samples on its own (with two preference rounds and a flat third round it
can only help questions that regress, likely few; it fits as a variant of
candidate 1).

---

## 5. Overall reading

No published aggregation-side mechanism is likely to show more than about
0.5 to 0.75 EX at 5 clients with full participation here: the pooled run
bounds what averaging loses, and the three probes (weights, product space,
server step) have already measured the main families. The literature's
large aggregation gains need regimes this setup does not have (20 to 100
clients at rank 2 to 4, hundreds of rounds, long local training).

A federated component with a chance of a measured gain has to change what
the clients learn from, not how updates are averaged: the uncovered
questions (candidate 1) or the weight of hard questions across the
federation (candidate 2). Both use execution at the clients and neither
transfers to FedAvg SFT. Candidate 1 is settled by a sampling probe of about
2 h without training.

If both probes come out null, the implication is that this method in this
setup has no federated-specific part that earns a place by a measured gain.
The paper then keeps its present form: a federated round design (fresh
samples and reference each round, labels made where the databases are)
measured against the federated baselines, with the pooled row and the
agreement of client updates as the evidence that federation costs little.
A component aimed at many clients or partial participation would then need
those runs first, and the literature points there only to LoRA aggregation
fixes that are not tied to execution feedback.

## 6. Not verified

- Numbers marked S come from a page-reading tool and were not copied from
  the text; check each before it enters the paper. RoLoRA Table 1 and Fed-SE
  section 5.1 were opened again here and match.
- FGRPO: whether "w/o RPG" keeps the server Adam step; rounds, local steps
  and participation not found.
- Fed-GRPO trains full weights, not LoRA (6,794.2 MB uplink per round).
- FedRot-LoRA read on v1; v3 numbers may differ.
- FLoRA venue: the arXiv page shows no comment; NeurIPS 2024 comes from
  `LITERATURE.md` 1.2 and was not rechecked. FedCT's AAAI 2025 likewise.
- Not opened: FedFTG, FlowerTune, FedDyn, FSLoRA (2501.19389), FedAttr
  (2605.06596), iFLoRA, Fed-PLoRA, SDFLoRA, FedPA-LoRA.
- The task brief describes the 20-client and partial-participation runs as
  queued; `LAB_LOG.md` (2026-12-11, 10:26) says they are not queued and need
  the owner's yes.
- The FedExP step sizes in section 3 are computed here from the measured
  norm ratios, assuming similar client norms; they are not a run.
- The coverage-probe time is an estimate scaled from the pooled round 1
  times (sampling 1,760 s and labeling 4,967 s for all 9,428 questions).
