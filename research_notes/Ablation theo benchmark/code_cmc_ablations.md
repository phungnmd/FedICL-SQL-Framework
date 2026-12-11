# Ablations by dataset in published method papers (CMC, CodeLutra, federated LLM/SSL papers)

Question: in method papers of our kind, do ablations show components whose effect holds on one
dataset or setting only (null, negative or much smaller elsewhere), and how is it written up?

Sources (all read in full text, 2026-12-11):
- LESFT, FedCO, FedCCM, FL4SP: local text and PDF in `paper/manuscript/.sources/examples/`
  (figures read from the PDF where the numbers are only in a figure).
- CodeLutra: local LaTeX in `paper/manuscript/.sources/2411.05199`, plus the current arXiv PDF
  (TMLR 06/2025 version) for figure contents and appendix tables.
- The other seven: arXiv PDFs (latest version on 2026-12-11), converted to text; figures checked
  in the rendered PDF where needed.

"Null" below means within about 0.5 points or within the paper's own reported deviation.
Differences are computed from the paper's numbers (later minus earlier, in points).

---

## 1. LESFT (CMC 87(1), 2026; split federated fine-tuning of Qwen2.5 for reasoning)

- Venue: Comput Mater Contin. 2026;87(1):66.
- Main comparison: 3 datasets (GSM8K, CommonsenseQA, AQUA_RAT) x 3 model scales (Table 1).
- Ablation: GSM8K only, 3 model scales. Components: architecture (SFL vs SL vs FL, Fig. 6),
  dual-path input (Fig. 7), token weighting (Table 3). The figure captions do not name the dataset;
  the "Ours" values (40.94 / 61.49 / 76.04) are the GSM8K row of Table 1, and Table 3's caption says
  GSM8K. Split point, sample count and client count (Figs. 3 to 5) are also GSM8K only.

| Component (removed) | 0.5B | 1.5B | 3B |
|---|---|---|---|
| Split design (Ours vs FL framework, Fig. 6) | 40.94 vs 38.74 (+2.20) | 61.49 vs 59.36 (+2.13) | 76.04 vs 66.11 (+9.93) |
| Aggregation (Ours vs SL framework, Fig. 6) | 40.94 vs 30.48 (+10.46) | 61.49 vs 51.55 (+9.94) | 76.04 vs 61.03 (+15.01) |
| Dual path (Ours vs Reference Input Only, Fig. 7) | 40.94 vs 39.58 (+1.36) | 61.49 vs 58.23 (+3.26) | 76.04 vs 68.46 (+7.58) |
| Dual path (Ours vs Base Input Only, Fig. 7) | 40.94 vs 39.20 (+1.74) | 61.49 vs 56.33 (+5.16) | 76.04 vs 60.16 (+15.88) |
| Token weighting (Ours vs uniform 0, Table 3) | +8.87 | +15.85 | +24.18 |

- Flag: the dual-path gain is 1.4 to 1.7 points at 0.5B against 7.6 to 15.9 at 3B; the split-design
  gain is about 2.2 at 0.5B and 1.5B against 9.9 at 3B. All positive, much smaller at small scale.
- Wording: the text quotes only the 3B numbers: "The results on the Qwen2.5-3B model are
  particularly illustrative." (4.3.5). Fig. 7 caption: "LESFT consistently outperforms both
  single-path variants using only the base input or the reference input across different model
  scales". The small 0.5B gap is not mentioned in the text.
- Conclusion generalizes from the one-dataset ablation: "Our ablation studies further demonstrate
  the framework's robustness, showing its performance is stable against variations in network split
  points and data distribution" (Section 6).
- Kept: all components.

## 2. FedCO (CMC 89(1), 2026; label-skew loss LASA, aggregation ACA, feature regularizer FeSA)

- Venue: Comput Mater Contin. 2026;89(1):63.
- Ablation: Table 3, all 8 on/off combinations of the 3 components, on 3 datasets (CIFAR-10,
  CIFAR-100, TinyImageNet), one heterogeneity level (alpha = 0.05). Fig. 3: ACA vs FedAvg vs FedExp
  on 3 datasets x 4 alpha. No deviations in Table 3; the main tables report about +-0.1 to 0.2.
- Table 3 (FedAvg = no component; Full = all three):

| | CIFAR-10 | CIFAR-100 | TinyImageNet |
|---|---|---|---|
| FedAvg | 66.32 | 59.45 | 35.16 |
| Full | 73.64 | 62.78 | 37.45 |
| Drop ACA from Full (vs LASA+FeSA) | -1.99 | -0.36 | -0.91 |
| Drop LASA from Full (vs ACA+FeSA) | -2.89 | -0.21 | -0.67 |
| Drop FeSA from Full (vs ACA+LASA) | -1.06 | -0.44 | -0.58 |
| FeSA added to LASA alone (69.83 / 62.08 / 36.53 to LASA+FeSA) | +1.82 | +0.34 | +0.01 |

- Flags: on CIFAR-100 each component adds 0.21 to 0.44 points to the other two (null by our
  threshold), against 1.06 to 2.89 on CIFAR-10. On TinyImageNet, FeSA on top of LASA adds 0.01.
  Fig. 3 (read from the figure labels): ACA is below FedExp on TinyImageNet at alpha = 0.5
  (47.27 vs 47.53) and alpha = 1.0 (48.92 vs 48.98); its gain over FedAvg there is 0.33 and 0.36,
  against 6.82 on CIFAR-10 at alpha = 0.05.
- Wording (3.1.1): "Although the absolute gains are smaller due to the increased task difficulty,
  the consistent improvement trend across all datasets confirms that FedCO's three components
  synergistically address label skew, feature drift, and client heterogeneity under extreme non-IID
  conditions." On Fig. 3: "our ACA consistently achieves superior accuracy across all datasets and
  heterogeneity levels." Summary: "each of the three proposed components contributes positively
  [...] and their combination yields the most robust performance across different datasets under
  extreme non-IID conditions." The ACA-below-FedExp cells are not mentioned.
- Other facts about the write-up: the single-component rows of Table 3 carry the checkmark for FeSA
  on 70.31 and ACA on 68.14, while the text reads them as ACA 70.31 and FeSA 68.14; the pair rows
  agree. Table 3 and Tables 5 and 6 give different numbers for the same configuration (Full on
  CIFAR-100: 62.78 vs 62.63; TinyImageNet: 37.45 vs 37.82). In Table 6 at alpha = 0.05 FedProc
  (37.96) is above FedCO (37.82), while the text says "at alpha = 0.05, FedCO surpasses FedProc
  (37.96%)".
- Kept: all three components, on the argument of a consistent trend and the best full-model score.

## 3. FedCCM (CMC 86(3), 2026; clustered client momentum on top of FedACG)

- Venue: Comput Mater Contin. 2026;86(3):72.
- No component ablation. FedCCM extends FedACG ("Under these conditions, FedCCM decouples into K
  independent FedACG processes, one per cluster."), so the FedACG row of Table 2 is the only
  with/without comparison for the clustering. Section 5.5 sweeps 3 hyperparameters (clusters,
  clustering interval, warm-up rounds) in Fig. 4 on a dataset the caption and text do not name
  (curves end near 65%, which matches CIFAR-100); the curves overlap and no numbers are given.
- FedCCM minus FedACG (Table 2; accuracy at 500 / 1000 rounds, rounds to the two targets):

| | Acc 500R | Acc 1000R | Rounds to target 1 | Rounds to target 2 |
|---|---|---|---|---|
| CIFAR-10 | +0.63 | +1.25 | 279 vs 319 (faster) | 386 vs 450 (faster) |
| CIFAR-100 | +1.39 | +2.95 | 195 vs 260 (faster) | 372 vs 409 (faster) |
| Tiny-ImageNet | -0.34 | +0.26 | 272 vs 245 (slower) | 372 vs 347 (slower) |

- Flag: on Tiny-ImageNet the added part is null or negative on three of four columns (FedACG is
  bold there).
- Wording: "FedCCM consistently outperforms them across all three datasets, particularly on the more
  complex and heterogeneous settings." and "On CIFAR-100 and Tiny-ImageNet, the required rounds were
  195 and 372, respectively, much lower than most other methods." (5.2). Conclusion: "Experimental
  results show that FedCCM outperforms multiple baselines, including the original FedACG, in both
  convergence speed and final accuracy." The Tiny-ImageNet cells are not mentioned.
- Warm-up (relevant to our warm-up rounds): treated as a hyperparameter; "we set the warm-up rounds
  to 200, aiming to balance training speed and stability" (5.5), with no number.
- Kept: everything.

## 4. FL4SP (ACL 2023; federated Text-to-SQL, loss-reduction re-weighting Lorar)

- Venue: ACL 2023 (arXiv 2305.17221).
- Ablation: one benchmark of 8 client datasets; Lorar on/off for 3 FL algorithms (Table 2), and
  alternative weightings for FedOPT only (Table 3). Results are printed per client test set.
- Lorar minus base algorithm, Table 2 (points):

| | Advising | ATIS | GeoQuery | Restaurants | Scholar | Academic | IMDB | Yelp | MacroAvg | MicroAvg |
|---|---|---|---|---|---|---|---|---|---|---|
| FedOPT | +1.22 | +1.12 | -1.43 | 0.00 | -1.83 | +18.42 | +3.84 | +12.50 | +4.23 | +0.90 |
| FedAvg | -1.75 | -0.22 | +8.96 | +25.68 | +14.22 | +63.16 | +38.46 | +12.50 | +20.13 | +6.02 |
| FedProx | -1.40 | -0.90 | +1.43 | +17.57 | +9.64 | +52.63 | +42.30 | +12.50 | +16.72 | +3.58 |

- Flags: negative on the two large clients (Advising, ATIS) under FedAvg and FedProx, and on
  GeoQuery and Scholar under FedOPT; on the strongest base algorithm (FedOPT) the MicroAvg gain is
  0.90 against 6.02 for FedAvg. Table 3: full Lorar is not best on ATIS, GeoQuery, Scholar or Yelp;
  it is best on MacroAvg (62.55) and MicroAvg (69.39).
- Wording, stated in part: "for FedOPT, our proposed FedOPTlorar performs substantially better or
  similarly on all clients, except for a slight drop on GeoQuery and Scholar." (6.1). The FedAvg and
  FedProx drops on Advising and ATIS are not mentioned ("For FedAvg and FedProx, in addition to these
  three datasets, Lorar also brings substantial improvements on two medium-sized clients: Restaurants
  and Scholar."). Reason given for the small FedOPT gain (App. A.3): "FedOPTlorar performs slightly
  better than FedOPT. We hypothesize the small gap between FedOPT and the centralized paradigm limits
  the room for Lorar to show a large gain over FedOPT." Conclusion: "we observe their performance can
  be improved substantially on average, and clients with smaller datasets enjoy larger performance
  gains." Limitations: "further studying under what kind of conditions, Lorar can make a huge
  difference for FL would be interesting future work to pursue."
- Kept: Lorar, on the average gain and the gain on small clients.

## 5. CodeLutra (TMLR 06/2025, arXiv 2411.05199; centralized execution-feedback DPO + SFT for SQL and code)

- Venue: Transactions on Machine Learning Research (06/2025), per the arXiv PDF header.
- Main results: Spider, BIRD, DS-1000 with Llama-3-8B (Table 1); Spider and DS-1000 with Gemma-7B
  and StarCoder-7B (Table 3).
- Ablations, each on one or two of the three benchmarks, none on all three:
  - Negative samples (DPO vs SFT on own correct samples), Fig. 3(a): one dataset, not named in the
    text; the curves start at 22.3, the BIRD base score. With negatives about 43 at iteration 3,
    without about 24 to 25 (read from the plot; no table).
  - SFT (NLL) term, Table 2: Spider and DS-1000 only, not BIRD. L_DPO alone 17.2 vs 76.6 on Spider,
    12.4 vs 48.6 on DS-1000. "In Table 2, we ablate the effect of SFT regularization on both the
    Spider and DS-1000 datasets."
  - Training-set size 1K vs 9K, Fig. 3(b): BIRD only; peaks 42.4 vs 43.1.
  - Ground truth vs executability labels, Fig. 3(c): BIRD only; 30.9 vs 43.1.
  - Appendix B: self-debug (Spider only), GPT-4 preferences (DS-1000 only), MBPP (one benchmark).
- Flags: the number of iterations. Iteration 4 is below iteration 3 on all three benchmarks in
  Table 1 (Spider 76.3 vs 76.6, BIRD 42.6 vs 43.1, DS-1000 48.2 vs 48.6); in Table 3, Gemma-7B on
  DS-1000 is 44.0 at iteration 4 vs 44.4 at iteration 3 (44.0 is in bold), while Gemma on Spider
  gains 1.3 and StarCoder gains 0.3 and 0.6. The method components themselves (negatives, SFT term,
  ground truth) show large effects wherever they are run.
- Wording: "The similar performance observed between iterations 3 and 4 can be attributed to model
  convergence, as the model approaches its optimal state with no further gains in later iterations."
  (5.2). On the backbones: "Notably, the iterative refinement process of CodeLutra continues to
  improve the accuracy and correctness of generated code" (the Gemma DS-1000 drop is not mentioned).
  On 1K vs 9K: "This minor difference suggests that CodeLutra does not heavily rely on large volumes
  of training data".
- Kept: four iterations in the protocol; headline numbers are iteration 3 (bold in Table 1).
- Fact relevant to our NLL result: CodeLutra reports its SFT-term ablation on Spider and DS-1000 and
  not on BIRD, so no published number shows what the term does on BIRD.

## 6. PPFedIT (ACM TIST 17(5), 2026; arXiv 2403.06131; federated few-shot instruction tuning with synthetic data)

- Venue: ACM Transactions on Intelligent Systems and Technology 17(5), 2026 (stated in the arXiv v3
  PDF).
- Main comparison: Alpaca, MedInstruct, MedAlpaca (Table 2).
- Ablations: mostly MedInstruct only. Synthetic-data source (Fig. 5a, MedInstruct), dropping FL
  (Fig. 5b, MedInstruct), parameter isolation and the mixing weight beta (Fig. 4a-b, MedInstruct,
  privacy setup). Data selection (IFS vs Rand / PPL / IFD, Fig. 6) on two datasets.
- Fig. 6 (Win + Tie): MedInstruct IFS 84.0, PPL 80.2, Rand 78.2, IFD 76.9; MedAlpaca IFS 45.7,
  PPL 43.3, Rand 41.0, IFD 39.9. IFS is best on both (by 3.8 and 2.4 over PPL). No reversal.
- beta: the text states the trade-off openly: "FedMIT produces results comparable to FedAvg but
  falls short of our method with beta = {0.5, 0.7}." (4.3), i.e. at beta = 0.0 and 0.3 the method does
  not exceed the mixed-training variant in utility; beta = 0.5 is chosen "as it provides the best
  trade-off between privacy loss and model utility" (4.1).
- Verdict: no component that fails on a second dataset is shown, but only one ablation is run on
  more than one dataset.
- Kept: all components.

## 7. FedMatch (ICLR 2021; arXiv 2006.12097; federated semi-supervised learning)

- Venue: ICLR 2021.
- Ablation: inter-client consistency loss (ICCL) and parameter decomposition, Fig. 6(a-b): one
  setting only (CIFAR-10, Batch-IID, labels-at-client, 100 clients); curves, no numbers. Table 5
  (appendix): decomposition on/off at 1, 5, 10, 20 labels per class, CIFAR-10.
- Table 5, FedMatch minus FedMatch (w/o decomposition): 1 label 37.65 vs 37.7 (-0.05), 5 labels
  +6.99, 10 labels +9.50, 20 labels +3.40.
- Flags: decomposition is null at 1 label per class. ICCL effect is small by the paper's own words.
- Wording: ICCL: "when we remove our inter-client consistency loss, we observe that the performance
  has slightly dropped (Pink line) from one with the loss term (Red line). This gap clearly tells us
  that our inter-client consistency loss improves model consistency across multiple models while
  keeping reliable knowledge." (6.2). Table 5: "with the decomposition technique, our method shows
  consistent performance improvement" (B.2); the 1-label null is not mentioned.
- Kept: both.

## 8. SemiFL (NeurIPS 2022; arXiv 2106.01432; semi-supervised FL with alternate training)

- Venue: NeurIPS 2022.
- Ablation: CIFAR-10 only (main results also on SVHN and CIFAR-100). Settings: Non-IID K=2 and IID
  (Table 2, Table 5); 250 and 4000 labels (Table 3).
- Table 2 (alternate-training parts): fine-tune with labeled data, with global pseudo-labels on:
  +36.45 (Non-IID), +46.07 (IID). Global pseudo-labels, with fine-tuning on: +4.92 (Non-IID, 85.34 vs
  80.42) vs +11.40 (IID, 93.10 vs 81.70).
- Table 5 (training techniques, 4000 labels): global momentum 0.5 vs 0: -0.1 Non-IID (85.3 vs
  85.4), +0.7 IID (93.1 vs 92.4). Mixup: +1.1 Non-IID, +1.8 IID. Local epochs 5 vs 1: +1.9, +4.2.
- Table 3 (sBN statistics, server only vs server and clients): 250 labels IID 86.3 vs 88.2 (-1.9,
  outside the reported 0.2 / 0.3 deviation); the other three cells within 0.2.
- Flags: global momentum null or slightly negative in Non-IID; global pseudo-labels gain halves in
  Non-IID; server-only sBN loses 1.9 in one cell.
- Wording (C.3): "The global momentum marginally improves the result." and "The Mixup data
  augmentation has around 2% Accuracy improvement for the CIFAR10 dataset." Table 3 caption: "The
  alternative way of using the server data to update the global sBN statistics does not degrade the
  performance."; text: "updating the sBN statistics with both server and clients does not provide
  significant improvements." The Non-IID momentum result and the 250-label IID cell are not
  mentioned. The paper does state a separate limit openly: "A limitation of our work is that as the
  supervised data size decreases, the performance of SemiFL degrades more than the centralized SSL
  methods."
- Kept: global momentum 0.5 in the final configuration (Table 4).

## 9. FedCT (AAAI 2025; arXiv 2310.05696; co-training by sharing hard labels)

- Venue: AAAI 2025 (copyright line in the arXiv PDF).
- Ablations: collaboration vs no communication on 5 datasets (Table 10); unlabeled-set size on
  Pneumonia only (Fig. 12); qualified majority (QM) vs majority vote on 3 heterogeneity settings
  (Table 2; dataset not named in the caption; an appendix figure for the same alpha setting uses
  FashionMNIST).
- Table 10, FedCT minus no-communication: CIFAR10 +0.04, FashionMNIST +0.05, Pneumonia +0.10,
  MRI +0.21, SVHN +0.15 (accuracy as a fraction). All positive; the text averages it ("on average by
  0.11").
- Table 2, QM minus majority vote: mild (alpha1 = 100, alpha2 = 2) 0.7968 vs 0.7975 (-0.07 points),
  medium (alpha2 = 0.01) 0.7808 vs 0.7905 (-0.97 points), pathological (alpha1 = alpha2 = 0.01)
  0.7358 vs 0.6252 (+11.06 points).
- Flag: QM is null or negative outside the pathological setting.
- Wording, stated openly with a mechanism (App. D.6): "For medium heterogeneity (alpha1 = 100,
  alpha2 = 0.01), using a qualified majority does not improve performance over majority voting.
  Fig. 11 shows that in this case the quality of the qualified majority is similar to that of normal
  majority voting, yet the number of examples with a consensus label is substantially smaller when
  using a qualified majority, as seen in Fig. 10. In this case, the disadvantage of QM taking fewer
  examples is not outweighed by the quality improvement on the labels." The component is scoped to
  the setting where it helps (Introduction): "We propose using a qualified majority as a consensus for
  pathological distributions which improves the performance substantially". Discussion: "on
  pathological non-iid data [...] soft label sharing and hard label sharing with majority voting are
  outperformed by FEDAVG. Using a qualified majority vote as consensus remedies this issue."
- Kept: QM as the consensus for pathological distributions, with the reason above.

## 10. FewFedWeight (arXiv only; arXiv 2212.08354; few-shot multi-task FL)

- Venue: none stated in the arXiv PDF (v1, Dec 2022); not checked elsewhere.
- Ablation: one benchmark (118 tasks over 4 clients), one model (BART-base), Table 2. The metric is
  APIR, the average relative improvement over all tasks, plus Win / Lose / Tie task counts.
- Table 2: FedAvg + DA 11.5% (W43 L33); + pseudo-data weighting 27.0% (W74 L6); + dynamic
  aggregation 21.0% (W64 L16); full 30.5% (W72 L7).
- Flag: adding dynamic aggregation on top of weighting raises APIR by 3.5 but lowers Win by 2 and
  raises Lose by 1. Per-task ablation results are not reported.
- Wording (4.3): "The three components together achieve further improvements over both the data
  augmentation + pseudo data weighting and data augmentation + dynamic aggregation." The Win / Lose
  counts are not discussed.
- Kept: all three.

## 11. FeS (ACM MobiCom 2023; arXiv 2212.05974; federated few-shot NLP on devices)

- Venue: ACM MobiCom '23.
- Ablation: Fig. 11, cumulative (DC, DC+RF, DC+RF+CP) on 4 datasets (AGNEWS, MNLI, YAHOO, YELP-F);
  the measure is training time to reach the baseline's accuracy, not accuracy.
- Effects as reported: DC 8.0x to 62.3x, RF 1.2x to 3.5x, CP 1.6x to 3.5x faster, across datasets.
  All positive; the RF gain varies about threefold across datasets.
- Wording (4.4): "we find each of them significantly contributes to the results", with each
  component's range across datasets given in numbers; no dataset-level explanation.
- Kept: all three. No component fails on any dataset.

## 12. FedMentor (arXiv only; arXiv 2509.14275; domain-aware DP for federated LLMs in mental health)

- Venue: none stated in the arXiv PDF (v3, Jan 2026); not checked elsewhere.
- Ablation: one model (ParetoQ-350M), 3 datasets as 3 clients, reported as global summaries with
  per-client min / max / spread (Table 3); IRF budget sweep on 3 models (Table 4).
- Table 3: domain-specific budgets (method) TSR mean 97.33, spread 6; uniform budget (component
  removed) 99.67, spread 1; static noise (adaptive noise removed) 87.33, spread 18.
- Flags: removing the domain-specific budgets improves the safety and fairness measures. In Table 4,
  Qwen3-0.6B gives identical numbers at all three IRF budgets (83.7 / 69.4 / 82.2), and Qwen3-1.7B is
  identical at 0.1 and 0.5.
- Wording: Section 6 states it openly: "In Figure 4a-b and Table 3, this choice markedly improves
  fairness in safety: with a uniform ϵ=1.0, the TSR concentrates at ∼99-100% and the client spread
  contracts to 1% (vs. 6% under the domain-specific baseline)." and "BERTScore F1 and REL remain
  close to the baseline across settings, indicating that the fairness gains from a uniform budget
  come with only modest utility change." The Conclusion then says the opposite: "Ablations confirm
  that domain-specific budgets and adaptive noise are essential, since removing either reduces
  accuracy and amplifies client disparities." The identical Qwen3-0.6B rows are not mentioned.
- Kept: domain-specific budgets (the method's name), with no argument that addresses the uniform
  result.

---

## Synthesis

Ablation over more than one dataset. Five of twelve run at least one component ablation on two or
more datasets: FedCO (3, all components), FeS (4, all components), FedCT (5, one ablation),
CodeLutra (2 of 3, SFT term only), PPFedIT (2 of 3, data selection only). FL4SP reports one
benchmark split into 8 client test sets. The other six ablate on one dataset, sometimes across
models or partitions: LESFT (GSM8K, 3 scales), FedMatch (CIFAR-10), SemiFL (CIFAR-10, 2 partitions),
FewFedWeight (one benchmark, averaged), FedMentor (one model, global summary), FedCCM (no component
ablation). None of the three CMC papers ablates every component on every dataset of its main table
except FedCO.

A component that does not help everywhere. Ten of twelve show at least one: FedCO, FedCCM, FL4SP,
FedMatch, SemiFL, FedCT and FedMentor (null or negative in some dataset or setting); LESFT (much
smaller at 0.5B); CodeLutra (iteration 4 below iteration 3 on all three benchmarks; its method
components are large wherever run); FewFedWeight (APIR up, Win count down). PPFedIT and FeS show
none, and PPFedIT runs only one ablation on a second dataset. Every paper keeps every component.

Patterns of write-up:
- Stated openly with a reason: FedCT (QM does not help at medium heterogeneity; fewer pseudo-labels
  outweigh better ones; the component is scoped to pathological data), FL4SP (small gain on FedOPT,
  "We hypothesize the small gap [...] limits the room"; drops on GeoQuery and Scholar named), CodeLutra
  (iteration 4 put down to "model convergence"), FedCO ("absolute gains are smaller due to the
  increased task difficulty"), FedMatch ("slightly dropped"), FedMentor in its ablation section.
- Averaged or summarized away: FewFedWeight (APIR), FL4SP ("improved substantially on average"),
  FedCT collaboration ("on average by 0.11"), FedCO ("consistent improvement trend across all
  datasets").
- Ablated on one dataset only: LESFT, FedMatch, SemiFL, PPFedIT (mostly), FedMentor; CodeLutra runs
  each ablation on one or two benchmarks and its SFT-term ablation leaves out BIRD.
- Silent, or text against the table: FedCO (ACA below FedExp on TinyImageNet; FedProc above FedCO
  in Table 6), FedCCM (Tiny-ImageNet vs FedACG), FL4SP (FedAvg / FedProx drops on Advising and ATIS),
  SemiFL (Non-IID momentum; sBN 250-label cell), FedMatch (1-label null), LESFT (0.5B gaps), FedMentor
  (Conclusion contradicts its Table 3).

## One-line verdicts

1. LESFT (CMC): ablation on GSM8K only; dual-path gain 1.4 to 1.7 at 0.5B vs 7.6 to 15.9 at 3B; text quotes only 3B.
2. FedCO (CMC): 3-dataset ablation; each component adds 0.2 to 0.4 on CIFAR-100 and ACA is below FedExp on Tiny at alpha 0.5 / 1.0; text claims consistency, with "smaller due to task difficulty".
3. FedCCM (CMC): no component ablation; vs its base FedACG it is null or worse on Tiny-ImageNet; text silent.
4. FL4SP: per-client results; Lorar negative on large clients for FedAvg / FedProx and small on FedOPT; FedOPT case explained with a hypothesis, others silent.
5. CodeLutra: each ablation on one or two benchmarks, SFT term on Spider and DS-1000 only (not BIRD); iteration 4 below 3 everywhere, put down to convergence.
6. PPFedIT: ablations mostly on MedInstruct; data selection consistent on two datasets; beta trade-off stated.
7. FedMatch: one setting; decomposition null at 1 label per class (silent); ICCL "slightly dropped".
8. SemiFL: CIFAR-10 only; global momentum -0.1 Non-IID vs +0.7 IID, called "marginally improves".
9. FedCT: QM null or negative except on pathological data; stated openly with a mechanism and scoped to that setting.
10. FewFedWeight: one benchmark, averaged APIR; last component raises APIR but lowers Win count; silent.
11. FeS: 4 datasets, every component positive everywhere (time gains with stated ranges).
12. FedMentor: removing the domain-specific budgets improves its safety and fairness measures; ablation section says so, Conclusion says the opposite.
