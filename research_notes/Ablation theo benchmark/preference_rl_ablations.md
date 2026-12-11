# Component ablations across datasets: federated preference and RL papers

Question: in published federated method papers, do ablations show components whose effect holds on one dataset or setting only (absent, negative, or much smaller elsewhere), and how is it written up?

Reading: the ten arXiv papers were read in full from their arXiv HTML on 2026-12-11 (tables parsed from the HTML). Figures that carry the ablation numbers were downloaded as SVG and rendered: FedVPA-GP Figure 4 and Fed-SE Figure 4 print their values on the bars; FedGRPO Figures 3 and 4 have no printed values, so numbers from them are marked "read from plot, approximate". OpenFedLLM was read from the local LaTeX source (`paper/manuscript/.sources/2402.06954/main.tex`). Venues are the arXiv comment field or the paper's front matter; nothing else was checked. Differences are computed from the paper's own cells ("pts" = absolute points of the paper's metric). Quotes are copied verbatim; math markup is written plainly (U=3, r=8).

"Non-uniform" below means: on at least one dataset, setting, model or benchmark the component's effect is absent (within about 0.5 pts or the paper's own reported std), negative, or much smaller than elsewhere.

---

## 1. FedBiscuit / FedBis (arXiv 2407.03038)

- Venue: ICLR 2025 (arXiv comment "ICLR'25").
- Component compared: FedBiscuit (clustered, multiple binary selectors, U=3 or U=5) against FedBis (one selector). Section 7.4 "Ablation Study" is this comparison. Two tasks (TL;DR summarization, Table 1; QA on AlpacaEval 2.0, Table 2), two policy LLMs (Gemma-2B, LLaMA-2-7B), three selector models in Table 1 (Qwen-2 0.5B, Gemma 2B, LLaMA-2 7B), three prompt sources in Table 2; Table 6 (appendix) adds a Qwen-2 1.5B selector.

Effect of FedBiscuit (U=3) minus FedBis:

| Table | Setting | Gemma-2B policy | LLaMA-2-7B policy |
|---|---|---|---|
| 1 (summ., win rate %) | Qwen-2 0.5B selector | 78.45 vs 86.69 = **-8.24** | 83.29 vs 89.63 = **-6.34** |
| 1 | Gemma selector | 83.81 vs 77.34 = +6.47 | 91.32 vs 86.22 = +5.10 |
| 1 | LLaMA-2 selector | 81.90 vs 82.56 = -0.66 | 90.84 vs 91.87 = -1.03 |
| 6 | Qwen-2 1.5B selector (Gemma-2B policy) | 80.18 vs 82.45 = -2.27 | n/a |
| 2 (QA, LC win rate %, std about 0.25 to 0.35) | Reddit, 2 completions | 3.70 vs 3.85 = -0.15 | 5.04 vs 5.06 = -0.02 |
| 2 | Reddit, 4 completions | 4.14 vs 3.66 = +0.48 | 5.34 vs 5.08 = +0.26 |
| 2 | SafeRLHF | 4.03 vs 4.58 = **-0.55** | 5.63 vs 5.25 = +0.38 |

U=5 is lower than FedBis in Table 1 with every selector except Gemma (for example Qwen-2 selector, Gemma-2B: 73.97 vs 86.69 = -12.72).

Non-uniform: yes. The component is negative on summarization with two of three selectors, positive with the Gemma selector; on QA every difference is within about 0.5 pts and the sign changes with prompt source and model.

Text:
- Section 7.2: "Different training methods on different binary selectors may lead to different effects. For instance, training Qwen-2 and LLaMA-2 with FedBis is always better than that of FedBiscuit, while training the Gemma selector with FedBiscuit (U=3) would achieve the best performance."
- Section 7.4: "Considering both tasks, the results reveal that the performance of FedBis and FedBiscuit varies across datasets. In the summarization task (Table 1), FedBis outperforms FedBiscuit across most binary selectors [...]. This is because preference heterogeneity is not critical in the summarization task. As described in Stiennon et al. (2020), the dataset is collected from a group of labelers who have a meeting from time to time to ensure they reach a consensus."
- Section 7.4: "Although FedBis shows strength in some QA scenarios, such as the Gemma model with a 4.58% win rate, FedBiscuit demonstrates superior overall performance in the QA task. Therefore, FedBis is more effective in the summarization task, while FedBiscuit excels in the QA task."
- The 7.4 text quotes FedBis at "86.73% for Gemma-2B and 89.67% for LLaMA-2-7B"; Table 1 prints 86.69% and 89.63%.

Kept: both are kept as the paper's two methods. Argument: the component targets preference heterogeneity, which the summarization data lacks. Conclusion: "FedBis provides a framework to train a single selector, while FedBiscuit ensembles multiple selectors to address preference heterogeneity and reward hacking." The QA claim ("superior overall") rests on differences inside the reported std; the text does not say so.

---

## 2. FedPDPO (arXiv 2603.19741)

- Venue: arXiv comment "under review"; no venue named.
- Ablation (Section 5.3, Table 3): one setting only, IMDB with 10 clients, reward-margin non-IID split, DistilGPT2. The method is evaluated on five settings and two backbones (Tables 1 and 2), but the component ablation uses one.

| Variant (Table 3) | Accuracy % |
|---|---|
| A1 w/o bottleneck adapter | 82.44 ± 0.18 (-2.79) |
| A2 w/o reward head | 81.94 ± 0.21 (-3.29) |
| A3 full | 85.23 ± 0.14 |

Non-uniform: cannot be seen; one dataset. Hyperparameter tables (D.4.1, Tables 6 to 9) run over all five settings and show dataset-dependent best values: beta=0.50 beats the default 0.10 on Code-3 (97.33 vs 96.92) and Code-11 (94.12 vs 92.80); rank 32 and 64 beat the default rank 8 on average (88.39, 88.56 vs 87.16).

Text: "The full FedPDPO (A3) consistently achieves the best accuracy, confirming the complementary benefits of the bottleneck adapter and the explicit reward correction." On beta: "too large beta (0.50) leads to overfitting on training preferences, hurting cross-domain generalization (-1.68%) and IMDB-10 (-1.77%), though showing gains on Code datasets". Defaults are justified as "prioritizing cross-domain robustness and communication efficiency [...] over marginal in-domain accuracy gains that come at significant computational cost."

Kept: all components; no negative ablation result exists to argue about.

---

## 3. pFedDPO (arXiv 2610.12885)

- Venue: "AAAI Fall Symposium Series 2026" (arXiv comment).
- Component: private per-client LoRA adapter (pFedDPO) against vanilla FedDPO; plus rank r and participation S sweeps. Two datasets: SHP (main text) and hh-rlhf (appendix, "Figures 7-11 correspond directly to Figures 2-6"). DistilGPT-2, 5 agents, 120 pairs each, single seed for ablations.

| Dataset | Reward accuracy FedDPO vs pFedDPO | Gradient norm FedDPO vs pFedDPO | kappa^2 reduction |
|---|---|---|---|
| SHP (Table 3) | ~0.82 vs ~0.80 (**-0.02**) | ~0.2 vs ~0.02 | ~85 to 90% |
| hh-rlhf (text, Fig. 7) | ~0.92 vs ~0.95 (+0.03) | ~0.4 to 0.6 vs ~0.2 | ~45 to 55% |

Non-uniform: yes. On the accuracy metric the component is slightly negative on SHP and positive on hh-rlhf; on gradient norm it helps on both, by less on hh-rlhf. The best rank and the best participation level differ by dataset (SHP: r=4 best accuracy, r=8 lowest gradient norm; hh-rlhf: gradient norm falls monotonically to r=16; S=5 best on SHP, S=3 lowest gradient norm on hh-rlhf).

Text:
- Main text (SHP): "pFedDPO attains a lower gradient norm than vanilla FedDPO with comparable loss and accuracy."
- Appendix: "Vanilla FedDPO attains the lowest training loss (0.05) and highest reward accuracy (0.82). pFedDPO attains the lowest gradient norm (0.02), with training loss (0.06) and accuracy (0.80) close to vanilla FedDPO."
- Appendix (hh-rlhf): "The qualitative findings are broadly consistent with SHP, with several notable quantitative differences that we highlight below." and "This is notably smaller than the 85–90% reduction observed on SHP, and reflects two factors: (i) lower initial kappa^2 leaves less room for absolute reduction; (ii) the adapters may be further from stationarity after E=3 local steps".
- Rank: "Unlike SHP, where r=8 attained the lowest gradient norm, the gradient-norm benefit on hh-rlhf has not saturated by r=16 [...]. Since accuracy is essentially flat across ranks, we keep r=8 as the default. On both datasets, rank affects gradient norm more than accuracy, and the best rank appears to be dataset-dependent."
- Participation: "With a single seed, the S = 3 vs. S = 5 difference is within run-to-run variation."
- Limitations: "The rank ablations show that the best rank is dataset-dependent."

Kept: yes. The argument is the metric choice: r=8 because "it achieves the best gradient norm, which is the primary metric in our theoretical analysis"; the abstract claims gradient norm ("consistently attains a lower gradient norm") and calls accuracy "competitive".

---

## 4. FedVPA-GP (arXiv 2605.30873)

- Venue: "Accepted to ICML 2026" (arXiv comment).
- Ablation (Section 5.4, Figure 4): one dataset (HH-RLHF, helpful/harmless split), two models (Qwen-2 0.5B, Gemma-2B), one client count (the full-method values equal the 10-client column of Table 1). Variants: FedVPL, +Ortho, +GB Prior, full. No error bars.

| Model | Metric | FedVPL | +Ortho | +GB Prior | Full |
|---|---|---|---|---|---|
| Qwen-2 0.5B | Harmless | 84.56 | 85.70 (+1.14) | 86.00 (+1.44) | 89.21 |
| Qwen-2 0.5B | Helpful | 63.24 | 64.10 (+0.86) | 64.50 (+1.26) | 66.45 |
| Gemma-2B | Harmless | 89.15 | 90.20 (+1.05) | 90.80 (+1.65) | 96.34 |
| Gemma-2B | Helpful | 66.82 | 67.80 (+0.98) | 68.20 (+1.38) | 75.21 |

Non-uniform: no sign change; every single-component gain is +0.86 to +1.65, which is inside the stds Table 1 reports for the same 10-client runs (±1.12 to ±2.41). Figure 4 differs from Table 1 in two cells: FedVPL Qwen helpful 63.24 (Table 1: 62.24) and FedVPA-GP Gemma helpful 75.21 (Table 1: 73.21).

Text: "Adding the Orthogonal Loss (FedVPL+Ortho) consistently improves both metrics by preventing latent overlap, thereby mitigating posterior collapse. Meanwhile, the Federated Mixture Prior (FedVPL+GB Prior) stabilizes training against data sparsity". The size of the single-component gains relative to noise is not mentioned in the text.

Kept: all components.

---

## 5. FedMOA (arXiv 2602.00453)

- Venue: arXiv only (no venue in comment or front matter).
- Ablation (Table 2): one dataset and setting, MATH under Heter+Heter, Qwen2.5-1.5B-Instruct. Rows: both off (= FedGRPO), aggregation alpha on only, both on. There is no "weighting lambda on, alpha off" row.

| lambda | alpha | Global acc (client avg) | Reward (client avg) |
|---|---|---|---|
| off | off | 62.6 (58.74) | 0.775 (0.760) |
| off | on | 64.0 (58.91) | 0.776 (0.760) |
| on | on | 64.8 (59.99) | 0.827 (0.761) |

Non-uniform: yes, within the one setting: aggregation alone leaves the reward unchanged (+0.001) and client-level accuracy +0.17. In the main comparison (Table 1, full method vs FedGRPO) the gain is absent in several cells: HumanEval Homo+Homo 54.88 vs 54.88 (0.0), GSM8K Heter+Heter 72.4 vs 72.3 (+0.1), GSM8K Homo+Homo 73.7 vs 73.3 (+0.4); client-level accuracy is lower than FedGRPO in four cells (for example GSM8K Homo+Heter 71.97 vs 72.36).

Text:
- Ablation: "Enabling accuracy-aware aggregation alone (alpha ON, lambda OFF) improves global accuracy to 64.0% but leaves aggregated reward of essentially unchanged (0.776), suggesting that aggregation by itself provides only limited benefit under heterogeneous reward signals." and "These results suggest that client-side reweighting helps mitigate local objective interference, allowing accuracy-aware aggregation to more effectively prioritize high-quality updates under heterogeneous data-reward settings."
- Main results: "Table 1 shows that FedMOA improves the global model's accuracy over FedGRPO across all reported data-reward settings on GSM8K, MATH, and HumanEval." The HumanEval Homo+Homo tie is not mentioned. The Homo+Homo case is framed as: "These results indicate that the proposed adaptive objective weighting and progress-aware aggregation do not degrade performance in the absence of heterogeneity."

Kept: both components; the argument is complementarity (the aggregation works once the weighting is on).

---

## 6. FedGRPO (arXiv 2602.12014)

- Venue: "Accepted by AAAI 2026 as Oral" (arXiv comment).
- Ablation (Section 4.5, Appendix C): no on/off component ablation; the dual-evaluation mechanism is not ablated. Two sweeps: client number K (Figure 3) and number of selected experts M in {1,2,4,6,8} (Figure 4), each on two models (Qwen2.5-Math-1.5B, Qwen2.5-3B). The training set is not named; the 1.5B value at M=2 (about 0.34) equals the Math-benchmark row of Table 1 (0.338).
- M sweep (read from plot, approximate): 1.5B average about 0.327 (M=1), 0.338 (M=2), 0.306 (M=4); 3B average about 0.162 (M=1), 0.160 (M=2), 0.138 (M=4).

Non-uniform: M=2 is the best value on 1.5B; on 3B M=1 and M=2 are level on the average (M=2 is higher on AMC and Olympiad).

Text: "Figure 4 indicates that selecting a moderate number of experts (e.g., M=2) strikes the best balance between capturing heterogeneous client expertise and avoiding noisy or redundant signals." The 3B tie is not mentioned in the text.

Kept: M=2 as default.

---

## 7. PubSwap (arXiv 2604.12160)

- Venue: arXiv only.
- Ablations: swap period (Section 4.4, Tables 5 and 6) on DeepMath only, two models (Qwen3-1.7B, Qwen2.5-Math-1.5B). Balanced vs Random response aggregation is discussed in the text without a table. The main tables (whole method vs FedAvg-GRPO) cover MATH, DeepMath, a medical set, three local-step values tau and four models.

Whole method minus FedAvg-GRPO (Tables 1 to 3, final checkpoint):

| Model, dataset | tau=10 | tau=40 | tau=90 | tau=120 |
|---|---|---|---|---|
| Qwen3-1.7B, MATH | **-0.9** | +1.1 | +1.4 | +0.7 |
| Qwen3-1.7B, DeepMath | +2.2 | +0.3 | +2.9 | +5.1 |
| Qwen2.5-Math-1.5B, MATH | **-1.1** | **-0.7** | +0.6 | +0.8 |
| Qwen2.5-Math-1.5B, DeepMath | +1.4 | +0.8 | +0.3 | +3.8 |
| Qwen3-4B, DeepMath | +3.1 | **-1.1** | +3.2 | +3.1 |
| Llama3.2-3B, medical | **-1.2** | +1.2 | +0.6 | +2.1 |

Swap period (best per column): Qwen3-1.7B tau=80 and tau=90: period 4 (54.3); tau=120: period 2 (55.8). Qwen2.5-Math-1.5B tau=90 and tau=120: period 4 (52.3, 53.6). The default used everywhere else is period 2.

Non-uniform: yes. The method is negative in 5 of 24 cells and smaller on MATH than on DeepMath; the best swap period depends on model and tau.

Text:
- "Across both model sizes, our proposed PubSwap method with Balanced response aggregation outperforms both FedAvg+GRPO and FedProx for most choices of the local step parameter. [...] Notably, the gains are larger at higher values of the local step (tau) parameter."
- Qwen3-4B: "PubSwap outperforms FedAvg+GRPO at three out of four local-step settings and is broadly consistent with our main results."
- Balanced vs Random: "we find that under the PubSwap method, Random can outperform Balanced response aggregation scheme when the number of local steps is small (10 or 40). This advantage does not persist at larger local-step values (90 or 120) [...]. One possible explanation is that as client models drift farther apart, responses generated by other clients become increasingly off-policy for the local model."
- Swap period: "Thus, smaller PubSwap periods are not necessarily always beneficial." and "Nevertheless, across settings and models and for PubSwap periods of 2, 4, and 8, the proposed PubSwap method with Balanced aggregation consistently outperforms the baselines."
- The MATH vs DeepMath difference is not mentioned. Abstract: "Across mathematical and medical reasoning benchmarks and models, our method consistently improves over standard baselines."

Kept: Balanced and period 2 as default; the argument is the regime: large tau is "particularly important in practice, since larger tau reduces synchronization frequency and hence communication overhead."

---

## 8. FGRPO (arXiv 2606.03094)

- Venue: arXiv only.
- Ablation (Appendix D.4, Table 3): RPG-based aggregation on vs off, on two datasets (Open-R1, GEOQA), one model (Qwen2.5-3B), for three algorithms (FGRPO, FGSPO, FDAPO). Hyperparameter sensitivity (D.5) on Open-R1 only.

| Algorithm | Open-R1 total, w/ vs w/o RPG | GEOQA total, w/ vs w/o RPG |
|---|---|---|
| FGRPO | 41.86 ± 1.21 vs 40.66 ± 1.21 (+1.20) | 40.76 ± 0.74 vs 38.66 ± 1.88 (+2.10) |
| FGSPO | 40.76 ± 0.92 vs 40.00 ± 1.26 (**+0.76**) | 36.55 ± 0.84 vs 33.80 ± 0.54 (+2.75) |
| FDAPO | 42.18 ± 0.24 vs 40.84 ± 0.99 (+1.34) | 44.50 ± 0.96 vs 39.45 ± 1.82 (+5.05) |

Non-uniform: yes, by size. On Open-R1 the gains are inside the reported std for FGRPO and FGSPO; on GEOQA they are 2 to 4 times larger. Within subsets RPG is negative in places: FGRPO Simple 48.11 vs 49.01, Circles 46.65 vs 47.22.

Text: "The improvement is more significant on GEOQA." and "Although the underlying objectives lead to different absolute performance levels, incorporating RPG consistently improves accuracy on both Open-R1 and GEOQA". No reason is given for the size difference; the subset decreases are not mentioned.

Kept: yes (RPG is the method).

---

## 9. Fed-GRPO (arXiv 2610.11502)

- Venue: arXiv only.
- Ablation (Section 6.4, Table 4): one training set (MATH, 5 clients split by difficulty), one model (Qwen2.5-3B-Instruct), components added in sequence (SWA, then GRC, then ASC), five evaluation benchmarks reported separately.

| Step | GSM8K | MATH-500 | AIME24 | AIME25 | AMC | Avg |
|---|---|---|---|---|---|---|
| + SWA | +1.69 | +1.89 | +0.46 | **+0.03** | +0.50 | +0.91 |
| + GRC | +1.51 | +2.53 | +0.24 | **+0.08** | +0.91 | +1.06 |
| + ASC (B=1.0) | +0.46 | **-0.44** | **-0.18** | -0.01 | +0.15 | -0.01 |

Non-uniform: yes, per benchmark. SWA and GRC add under 0.1 pts on AIME25. ASC is meant to be accuracy-neutral (it is "mathematically lossless" at B=1.0). Across models the whole method's margin over FedAvg-SW is +1.96 on Qwen2.5-3B (Table 1) and +0.69 on Qwen3-4B (Table 2); over FGRPO +0.57 and +0.52.

Text: "signal-weighted aggregation (SWA) lifts the average to 38.01% (+0.91) with consistent gains across all five benchmarks"; "Adding global reward calibration (GRC) further improves the average to 39.07% (+1.06), with the largest gains on harder benchmarks (e.g., MATH-500: 58.73 to 61.26)"; "Overall, SWA and GRC drive the accuracy gains, while ASC contributes orthogonal communication savings." Section 6.3: "The results show that Fed-GRPO consistently outperforms all other federated methods across different base models and tasks". The AIME25 near-zero steps and the smaller Qwen3-4B margin are not mentioned. (Table 3, the coding results, carries the column labels "GSM8K" and "MATH-500".)

Kept: all three.

---

## 10. Fed-SE (arXiv 2512.08870, v2)

- Venue: arXiv only.
- Ablation (Section 5.1, Figure 4): one model (Llama2-7B-Chat), one federation of five environments (one client per environment), reported per environment. Variants: w/o History, w/o Filtering, w/ Weighted Avg.

| Environment | Full | w/o History | w/ Weighted Avg | w/o Filtering |
|---|---|---|---|---|
| BabyAI | 92.2 | 88.9 (full +3.3) | 93.3 (full **-1.1**) | 50.0 |
| Maze | 80.0 | 40.0 (+40.0) | 52.0 (+28.0) | 28.0 |
| Wordle | 16.0 | 12.0 (+4.0) | 0.0 (+16.0) | 0.0 |
| TextCraft | 52.0 | 58.0 (full **-6.0**) | 56.0 (full **-4.0**) | 35.0 |
| WebShop | 66.0 | 65.5 (**+0.5**) | 55.0 (+11.0) | 45.5 |
| Average bar in Figure 4 | 61.2 | 52.9 | 51.3 | 31.7 |
| Average in the text | 66.1 | 64.1 | 59.8 | 40.5 |

The text averages match the Llama2-7B row of Table 1 (66.1), not the unweighted mean of the bars.

Non-uniform: yes. History accumulation hurts TextCraft by 6 pts and is null on WebShop; its whole average effect in the text is 2.0 pts, carried by Maze (+40). Unweighted averaging loses to weighted averaging on BabyAI and TextCraft. Only success filtering helps in every environment.

Text:
- "While w/o History (64.1%) achieves a competitive average, this masks critical deficiencies in complex long-horizon tasks. Specifically, when evaluated on Maze (Figure 5(a)), performance plateaus at 40.0%, far below Fed-SE's 80.0%."
- "Weighted averaging (59.8%) underperforms simple averaging, suggesting that under highly heterogeneous distributions, trajectory quantity does not correlate with gradient quality (e.g., BabyAI generates abundant simple samples)."
- The TextCraft decreases and the BabyAI gain of weighted averaging are not mentioned.
- For the whole method (Section 4.2): "On Wordle, where successful experiences are difficult to obtain in early stages, the improvement remains limited." (Table 1: Fed-SE equals FedIT on Wordle for Llama2-7B (16.0) and Qwen3-1.7B (4.0), and on TextCraft for Qwen3-1.7B (46.0).)

Kept: all components; history is argued from the long-horizon environment where it matters.

---

## 11. OpenFedLLM (arXiv 2402.06954)

- Venue: arXiv comment "28 pages, 3 figures, 16 tables"; no venue in the comment or the LaTeX source.
- No component ablation: the paper is a framework and benchmark that compares local training and seven FL algorithms (FedAvg, FedProx, SCAFFOLD, FedAvgM, FedAdagrad, FedYogi, FedAdam) per domain.
- Relevant pattern: the best algorithm changes with the dataset. FedYogi is best or tied on 4 of 9 general-domain metrics and on MT-Bench (8.031), but in finance it is below every other FL method (Avg:4 F1 0.758 vs SCAFFOLD 0.807).
- Text: "Though no FL algorithm can consistently achieve the best on every metric, FedAdam achieves the best on 4 out of 9 metrics, making it a relatively better algorithm for this scenario." (medical); "There is no an FL algorithm that can consistently perform the best across different evaluation metrics, emphasizing the need for future works to propose new FL algorithms for this scenario." (code); "FedAvg might perform worse than the expert client in a specific domain." (diverse domains).

---

## Synthesis

Ablation scope (10 papers with an ablation or sweep; OpenFedLLM has none):
- On more than one training dataset or task: 3 (FedBiscuit, pFedDPO, FGRPO).
- On one training set but broken out per evaluation benchmark or environment: 2 (Fed-GRPO, five benchmarks; Fed-SE, five environments).
- On one dataset or setting only: 5 (FedPDPO, FedVPA-GP, FedMOA, FedGRPO, PubSwap's swap period). FedVPA-GP, FedGRPO and PubSwap vary the model instead (two models each).

Components that do not help everywhere: 8 of 10 show at least one (FedBiscuit, pFedDPO, FedMOA, FedGRPO, PubSwap, FGRPO, Fed-GRPO, Fed-SE). All 5 papers whose ablation spans datasets or reports per-benchmark results show one. The two papers without one (FedPDPO, FedVPA-GP) ablate on one dataset. No paper removes a component because of a non-uniform result.

Patterns of write-up:
1. Stated openly, with a reason tied to the data: FedBiscuit ("This is because preference heterogeneity is not critical in the summarization task"; "FedBis is more effective in the summarization task, while FedBiscuit excels in the QA task"); pFedDPO (hh-rlhf differences explained by initial heterogeneity and adapter stationarity; "the best rank is dataset-dependent" also in Limitations); PubSwap for Random vs Balanced and the swap period (off-policy drift); Fed-SE for the whole method on Wordle.
2. Stated, no reason: FGRPO ("The improvement is more significant on GEOQA"), followed by "consistently improves accuracy on both".
3. Stated within one setting, kept on complementarity: FedMOA ("aggregation by itself provides only limited benefit"), kept because it works with the weighting on.
4. Average first, then argued from the benchmark where the component matters: Fed-SE ("achieves a competitive average, this masks critical deficiencies in complex long-horizon tasks"); Fed-GRPO reports averages and calls per-benchmark gains of +0.03 "consistent gains across all five benchmarks".
5. Silent, or the text claims more than the table: FedMOA ("across all reported data-reward settings" with a 0.0 cell), PubSwap abstract ("consistently improves"), Fed-SE (TextCraft), FGRPO (subset decreases), FedGRPO (M=2 not best on 3B), Fed-GRPO (Qwen3-4B margin).
6. Ablated on one dataset only, so the question does not arise: FedPDPO, FedVPA-GP, FedMOA, and PubSwap's swap period.

Closest to "component X helps on benchmark A, not on B": FedBiscuit (ICLR 2025) states it in the ablation section, names the data property that explains it, and keeps both variants; pFedDPO (AAAI Fall Symposium 2026) states it and repeats it as a limitation; FGRPO states the size difference without a reason; Fed-SE argues from the environment where the component matters.
