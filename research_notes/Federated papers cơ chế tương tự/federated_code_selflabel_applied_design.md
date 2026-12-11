# Evaluation design of federated code / self-labelling / applied LoRA papers

Read 2026-12-11. Sixteen papers in three groups: G1 federated fine-tuning for code, SQL and structured generation (5); G2 federated learning where clients make their own supervision from the global model or a model (6); G3 "known method, federated, with LoRA" application papers (5). Federated preference optimization and RL papers are covered elsewhere and left out.

Source status. Every paper below was read in its full text: arXiv PDFs converted with pdftotext, the CMC and Applied Sciences papers from the publisher's HTML. Quotes are copied from that text; line-break hyphens lost in conversion were restored (e.g. "time-to-accuracy"). Venues were read on the paper itself, on the publisher page, or in Crossref (DOI given); "arXiv only" means neither the PDF nor a Crossref title search showed a venue. Heterogeneity details already in `research_notes/Non IID trong federated LLM/` are pointed to, not repeated.

Field numbers: 1 reference, 2 mechanism and novelty, 3 client training signal, 4 questions asked, 5 data/models/clients, 6 heterogeneity, 7 baselines, 8 ablations, 9 cost, 10 main claim, 11 verification.

## G1. Federated fine-tuning for code, SQL and structured generation

### G1.1 FL4SP: Federated Learning for Semantic Parsing
1. Zhang, Liu, Lee, Su, Sun. "Federated Learning for Semantic Parsing: Task Formulation, Evaluation Setup, New Algorithms". ACL 2023 (venue from the existing note's ACL Anthology check; arXiv v1 read). https://arxiv.org/abs/2305.17221
2. FedAvg/FedOPT/FedProx on eight text-to-SQL datasets as clients, plus Lorar, a server re-weighting of clients by their training-loss reduction. New aggregator component plus a new benchmark setup.
3. Gold SQL (supervised fine-tuning of T5-base).
4. No numbered RQs. Contribution bullets: "To the best of our knowledge, we are the first to study federated learning for semantic parsing"; "We propose an evaluation setup to simulate a realistic heterogeneous FL setting where different participating institutions have very different data"; "We propose a novel re-weighting mechanism, which uses the training loss reduction of each client to adjust its contribution to the global model update during each round." Results headings: 6.1 "Main Results" (paragraphs "Centralized vs. Finetuning", "Effectiveness of Lorar in FL", "FL vs. Finetuning/Centralized"), 6.2 "Training Loss Analysis", 6.3 "Alternative Weighting Mechanisms", 6.4 "Impact from Dataset Heterogeneity"; Appendix "Comparison of FL Baselines", "Communication Rounds".
5. Eight single-domain text-to-SQL datasets (Advising, ATIS, GeoQuery, Restaurants, Scholar, Academic, IMDB, Yelp); T5-base; 8 clients, all every round; 60 rounds (existing note).
6. One dataset per client, presented as the realistic setting; no IID control or sweep; Lorar is the component aimed at heterogeneity. Detail: `federated_text2sql_code.md`, Q2.
7. Per-client finetuning (local), centralized, FedAvg, FedOPT, FedProx, each with and without Lorar. Full fine-tuning only (no PEFT).
8. Alternative weightings for FedOPT (Table 3: loss-reduction vs equal vs data-size weights).
9. None reported; convergence speed by round in the appendix.
10. Conclusion: "By applying Lorar to FedAvg, FedOPT and FedProx, we observe their performance can be improved substantially on average, and clients with smaller datasets enjoy larger performance gains."
11. Read in the paper text.

### G1.2 Federated program repair
1. Luo, Keung, Yang, Ye, Le Goues, Bissyandé, Tian, Le. "When Fine-Tuning LLMs Meets Data Privacy: An Empirical Study of Federated Learning in LLM-Based Program Repair". ACM TOSEM (Crossref, DOI 10.1145/3733599, issued 2026); arXiv v1 read. https://arxiv.org/abs/2412.01072
2. QLoRA fine-tuning of code LLMs with FedAvg (and other FL algorithms). Known method applied; empirical study.
3. Gold fixed programs (supervised fine-tuning); evaluation by test execution (Pass@k).
4. Numbered RQs: RQ1 "Can federated learning enhance LLM fine-tuning in repairing programs while protecting data privacy?"; RQ2 "How do data distributions in federated learning environments affect the repairing capabilities of LLMs?"; RQ3 "How do different federated learning algorithms perform in fine-tuning LLMs for program repair?" Headings: "RQ1: Effectiveness of Federated Fine-tuning", "5.2 RQ2: Impact of data heterogeneity", "RQ3: Impact of federated algorithms"; each opens with "[Experiment Goal for RQn]" and "[Experiment Design for RQn]" and closes with boxed Findings 1 to 9; then Discussion ("Impact of Dataset Size", "Impact of Code Features", "Federated Algorithms", "Personalized learning") and Threats to Validity.
5. TutorCode (1,239 programs) for training, EvalRepair-Java for evaluation; six code LLMs (CodeLlama-13B/7B, DeepSeekCoder-7B, WizardCoder-15B, Mistral-7B, CodeQwen-7B); K = 100 clients in RQ1; FederatedScope-LLM.
6. Feature skew by coding style, complexity and embedding clusters, IID/mild/medium/extreme; no non-IID component. Detail: `federated_text2sql_code.md`, Q3.
7. Original model, local fine-tuning, federated, centralized (RQ1); FedAvg, FedProx, FedSWA, FedOPT, pFedMe (RQ3, ranked by Borda count). PEFT only.
8. None in the ablation sense; models and FL algorithms are varied instead.
9. None reported (hardware only: "4 Nvidia RTX 4090 GPUs").
10. Abstract: "Our evaluation reveals that federated fine-tuning can effectively enhance program repair capabilities, with a maximal increase of 16.67% and 18.44% on Top@10 and Pass@10, respectively."
11. Read in the paper text.

### G1.3 Federated code translation
1. Kumar, Janapati, Tanguturi, Chimalakonda. "I Can't Share Code, but I need Translation - An Empirical Study on Code Translation through Federated LLM". arXiv only. https://arxiv.org/abs/2501.05724
2. LoRA adapters per client aggregated by FedAvg or FLoRA (stacking). Known methods applied.
3. Gold translations.
4. Numbered RQs: RQ1 "Does an individually fine-tuned model outperform the Vanilla Model?"; RQ2 "Is a collaboratively trained federated model superior to an individual model?"; RQ3 "Can an FL-trained model (using model weight sharing) perform comparably to a centrally trained model (built with full data access)?" Each closes with an "RQn Summary" box. Sections: Introduction, Background, Experimental Design, Evaluation, Discussion, Threats to Validity, Related Work, Conclusion.
5. CodeXGLUE Java<->C#; CodeLlama-7B, LoRA r = 64; 2 clients (1,800 vs 8,993 points); 20 rounds, best round chosen; BLEU, METEOR, ROUGE, CodeBLEU.
6. By-project split asserted heterogeneous; no IID control, no component. Detail: `federated_text2sql_code.md`, Q5.
7. Vanilla model, individual client models, FedAvg, FLoRA, central model. PEFT only.
8. None.
9. None measured; the FL environment is simulated "to mitigate communication, latency, and system limitations".
10. Abstract: "This study demonstrates that participants can collaboratively develop a FedLLM for efficient code translation (particularly C# to Java and vice-versa) with superior results (more than 40% improvement in CodeLLaMA's CodeBLEU score) compared to individual client models."
11. Read in the paper text.

### G1.4 Federated multi-task code review
1. Kumar, Chimalakonda. "Code Review Automation Via Multi-task Federated LLM - An Empirical Study". arXiv only. https://arxiv.org/abs/2412.15676
2. LoRA + FedAvg on LLaMA-3 8B for three code-review sub-tasks, then five ways to train one multi-task federated model (sequential, parallel, cumulative). Known methods applied and compared.
3. Gold labels, comments and refined code.
4. Numbered RQs: RQ1 "Does federated fine-tuning with private code samples help build better models for each sub-task in Code Review Automation? (Homogeneous task)"; RQ2 "Can we build a single multi-task model that performs well across all three sub-tasks of Code Review Automation? (Heterogeneous tasks)". Each RQ lists Motivation, Experiment, Key findings, Potential implication. Methodology starts with "RQ0: Hyper-parameter Search" (target modules and rank).
5. CodeReviewer dataset; LLaMA-3 8B; 2 clients with a 3:1 ratio (19,500 vs 6,500); 20 rounds, best round chosen.
6. Size imbalance only; tasks as the "heterogeneous" axis; no component.
7. Vanilla pre-trained LLM, per-client models, a centralized "Non-federated approach baseline", task-wise FedLLMs.
8. RQ0 search over LoRA target modules and rank.
9. Stated once in the text: "The study consumed 2600+ wall-clock hours on a server equipped with NVIDIA A100 40GB GPU"; the abstract calls sequential multi-task training "less efficient in terms of time, computation, and performance metrics".
10. Conclusion: "Our results indicate that the FedLLM outperforms the vanilla pre-trained LLM, achieving an 18% improvement in F1 score for RNP, a 3% increase in ROUGE-L for RCG, and an impressive 53% enhancement in ROUGE-L for CR."
11. Read in the paper text.

### G1.5 FederatedScope-LLM (code task Fed-CodeAlpaca)
1. Kuang et al. "FederatedScope-LLM: A Comprehensive Package for Fine-tuning Large Language Models in Federated Learning". KDD 2024 (Crossref, DOI 10.1145/3637528.3671573). https://arxiv.org/abs/2309.00363
2. A package and benchmark for federated PEFT (LoRA, P-tuning, prompt tuning, offsite-tuning) with FedAvg. Framework/benchmark, no new algorithm.
3. Gold instruction responses.
4. No numbered RQs; Table 1 states a goal question per dataset, e.g. Fed-CodeAlpaca: "How much can a federated fine-tuning algorithm improve the performance of an LLM with heterogeneous data on an in-domain task (coding)?" Contribution bullet on experiments: "We perform extensive experiments based on FS-LLM and investigate the empirical performances of federated fine-tuned LLMs." Experiment headings: 6.1 "Effectiveness of PEFT algorithms in FS-LLM", 6.2 "Efficiency of PEFT algorithms in FS-LLM", 6.3 "Fine-tuning LLMs without accessing the full model in FL", 6.4 "Personalized federated learning for LLMs", 6.5 "Study of the FedHPO for LLMs".
5. Fed-CodeAlpaca (9 clients by language), Fed-Dolly, Fed-GSM8K-3; LLaMA-7B; HumanEval; 3 seeds.
6. Language per client; Dirichlet sweep only in 6.4; no component. Detail: `federated_text2sql_code.md`, Q4.
7. Global (centralized), fed, local scenarios for each PEFT method; pFL methods (pFedMe) vs FedAvg.
8. None as removal; PEFT method, pFL and HPO are varied.
9. Section 6.2: "we focus on their GPU memory consumption, message size, and computation time in the federated fine-tuning process"; Table 4 compares LoRA, P-tuning, prompt tuning (message size 21.40 / 256.48 / 0.17 MB). Against other PEFT methods, not full fine-tuning.
10. Section 6.1: "All algorithms with federated fine-tuning can significantly outperform those under the local scenario, and they all show very competitive results against those under the global scenario. This suggests that it is feasible and effective to federated fine-tuning LLMs with PEFT algorithms".
11. Read in the paper text.

## G2. Clients create their own supervision from the global model or a model

### G2.1 FedMatch
1. Jeong, Yoon, Yang, Hwang. "Federated Semi-Supervised Learning with Inter-Client Consistency & Disjoint Learning". ICLR 2021 (stated on the PDF). https://arxiv.org/abs/2006.12097
2. Federated semi-supervised learning with an inter-client consistency loss (helper models from other clients) and parameter decomposition for labelled vs unlabelled data. New algorithm.
3. A few gold labels (at clients or only at the server) plus agreement-based pseudo-labels: "We discard instances with low-confident predictions below confidence threshold τ when generating pseudo-labels."
4. No numbered RQs. Bullets: "We introduce a practical problem of federated learning with deficiency of supervision, namely Federated Semi-Supervised Learning (FSSL)"; "We propose a novel method, Federated Matching (FedMatch)"; "We show that our method, FedMatch, significantly outperforms both local SSL and the naive combination of FL with SSL algorithms under the conventional labels-at-client and the novel labels-at-server scenario, across multiple clients with both non-i.i.d. and i.i.d. data." Results: "Results on Batch-IID & NonIID Tasks", "Results on Streaming-NonIID Task", "Effectiveness of Inter-Client Consistency", Figure 6 "Ablation Study and Additional Analysis".
5. CIFAR-10 (100 clients, F = 0.05, 200 rounds) and Fashion-MNIST streaming (10 clients); ResNet-9; 3 runs, mean and std.
6. Tasks named Batch-IID, Batch-NonIID (class-imbalanced) and Streaming-NonIID; no component named for non-IID (helpers are credited as "good at, in particular, class-imbalanced tasks").
7. Local-SL, Local-UDA, Local-FixMatch, FedAvg-SL and FedProx-SL (full labels, "upper bounds"), FedAvg/FedProx + UDA, FedAvg/FedProx + FixMatch.
8. Without the inter-client consistency loss; without parameter decomposition; inter-task interference; number of labels per class.
9. Communication cost columns in Tables 1-2 ("S2C Cost", "C2S Cost") against all baselines; appendix B.1 curves.
10. Conclusion: "Through extensive experimental validation, we show that FedMatch significantly outperforms both local semi-supervised learning methods and naive combinations of federated learning algorithms with semi-supervised learning on diverse and realistic scenarios."
11. Read in the paper text.

### G2.2 SemiFL
1. Diao, Ding, Tarokh. "SemiFL: Semi-Supervised Federated Learning for Unlabeled Clients with Alternate Training". NeurIPS 2022 (stated on the PDF). https://arxiv.org/abs/2106.01432
2. Server holds a few labels, clients are unlabelled; each round the server fine-tunes the global model on labelled data, then clients "generate pseudo-labels with the global model" and train on them for several local epochs. New algorithm built from known SSL parts.
3. Pseudo-labels from the round's global model (thresholded), with strong augmentation; no client labels.
4. No numbered RQs. Bullets: "We propose SemiFL in which clients have completely unlabeled data and can train multiple local epochs to reduce communication costs, while the server has a small amount of labeled data"; "We develop a theoretical analysis on strong data augmentation for SSL methods"; "we propose the first communication efficient SSFL method alternate training". Experiment paragraphs: "Experimental setup", "Comparison with SSL methods", "Comparison with FL and SSFL methods", "Ablation studies", 4.1 "Quality of Pseudo Labeling".
5. CIFAR-10, SVHN, CIFAR-100; Wide ResNet; 100 clients, activity rate 0.1; four seeds with standard errors.
6. IID, balanced non-IID (K = 2 classes per client) and Dirichlet alpha 0.1 and 0.3; no non-IID component; the text says performance degrades as clients become more label-skewed.
7. Fully supervised and partially supervised (server labels only) baselines; centralized SSL methods (Pi-Model to FixMatch); FL (HeteroFL); SSFL (FedMatch, FedRGD).
8. Table 2: each component of alternate training ("Fine-tune global model with labeled data", "Generate pseudo-labels with global model"); appendix: static BN, local epochs, Mixup, global momentum; pseudo-label quality (accuracy, thresholded accuracy, label ratio).
9. Framed as "communication-efficient" (multiple local epochs) but no cost table.
10. Conclusion: "Extensive experimental studies demonstrate that our communication-efficient method can significantly improve the performance of a labeled server with unlabeled clients."
11. Read in the paper text.

### G2.3 FedCT (federated co-training)
1. Abourayya, Kleesiek, Rao, Ayday, Rao, Webb, Kamp. "Little is Enough: Boosting Privacy by Sharing Only Hard Labels in Federated Semi-Supervised Learning". AAAI 2025 (copyright line on the PDF). https://arxiv.org/abs/2310.05696
2. Clients share only hard labels on a public unlabelled set; the consensus becomes pseudo-labels for local training. New algorithm.
3. Consensus pseudo-labels from the clients' models on public unlabelled data, plus local gold labels.
4. No numbered RQs. Contributions: "(i) An investigation of the privacy-utility trade-off between sharing model parameters, soft labels, and hard labels via a novel federated co-training approach (FedCT); (ii) A novel sensitivity bound on sharing hard labels ...; (iii) A theoretical analysis of the convergence and sensitivity, and an extensive empirical evaluation of FedCT." Experiment paragraphs: "Privacy-Utility-Trade-Off", "Privacy-Utility Trade-Off With Differential Privacy", "Heterogeneous Data Distributions", "Interpretable Models", "Fine-Tuning Large Language Models".
5. CIFAR10, FashionMNIST, SVHN, two medical image sets, five tabular sets; LLM part: GPT-2 (124M) on IMDB and Twitter, m = 10 clients, T = 100 rounds.
6. IID by default; Dirichlet mild/medium/pathological in one paragraph; a qualified-majority consensus variant "remedies" the pathological case.
7. FedAvg, DP-FedAvg, distributed distillation, PATE, FedMD (appendix), centralized.
8. Appendix: size of the unlabelled set; FedCT vs local training without communication; number of clients.
9. "Communication Complexity" paragraph: on FashionMNIST FedCT "transmits only ≈ 12.2KB bits in each round, whereas FedAvg transmits ≈ 2.6MB".
10. Conclusion: "We show that FedCT matches the model quality of FedAvg and DD while significantly improving privacy over both FedAvg and DD, as well as DP-FedAvg."
11. Read in the paper text.

### G2.4 FewFedWeight
1. Dong, Wu, Li, Wu, Bian, Xiong. "FewFedWeight: Few-shot Federated Learning Framework across Multiple NLP Tasks". arXiv only. https://arxiv.org/abs/2212.08354
2. The server's global model produces pseudo samples for each client; an energy-based weight down-weights noisy pseudo samples; client aggregation weights follow client performance. New framework.
3. Few-shot gold labels plus pseudo-labels predicted by the global model on client data.
4. No numbered RQs. Bullets: "We propose a federated learning framework for multi-task learning in the few-shot and private setting, which is equipped with two components: an energy-based weighting algorithm for updating the weights of pseudo examples generated by the global model and a dynamic aggregation method based on the performance of client models"; "We conduct experiments on 118 open-source tasks". Headings: 4.2 "Overall Performance", 4.3 "Ablation Study", 4.4 "Varying the Number of Clients", 4.5 "Training Cost", 4.6 "Analysis on the Impact of Dynamic Aggregation".
5. 118 tasks in text-to-text format; BART-Base; 4 clients by default (29-31 tasks each); 5 few-shot seeds; metric APIR over Data Silo.
6. Different tasks per client; no non-IID component.
7. Data Silo, Data Silo DA, centralized training, FedAvg, Ditto, Meta Weighting.
8. Table 2: data augmentation alone, + energy weighting, + dynamic aggregation, all three.
9. 4.5 "Training Cost": "The training time is twice as long as FedAvg because the size of total training data is doubled"; "The communication cost of FewFedWeight is almost the same as FedAvg or Ditto".
10. Abstract: "Experiments on 118 NLP tasks show that FewFedWeight can significantly improve the performance of client models on 61% tasks with an average performance improvement rate of 30.5% over the baseline and substantially outperform FedAvg and other decentralized learning methods."
11. Read in the paper text.

### G2.5 FeS (federated few-shot learning for mobile NLP)
1. Cai, Wang, Wu, Lin, Xu. "Federated Few-Shot Learning for Mobile NLP". ACM MobiCom 2023 (stated on the PDF). https://arxiv.org/abs/2212.05974
2. Pseudo-labelling plus prompt learning in FedAvg (the "algorithmic foundation"), with system designs: curriculum pacing of pseudo-labels, representational-diversity selection of what to label, and co-planning of training depth and capacity. Known algorithms combined; new system design.
3. Tens of gold labels plus pseudo-labels produced on clients by the global model.
4. Numbered evaluation questions: "We evaluate FeS to answer the following key questions: 1) How much performance improvement (in terms of time-to-accuracy and relative model accuracy) does FeS achieve? 2) How much performance improvement does FeS achieves across different number of gold labels? 3) How much performance improvement does each component of FeS contribute? 4) How much resource does FeS save?" Headings: 4.2 "End-to-end Performance", 4.3 "Impacts of Initial Gold Labels", 4.4 "Significance of Key Designs", 4.5 "Client Resource Cost".
5. AGNEWS, MNLI, YELP-F, YAHOO; RoBERTa-large and -base; 5 clients per round; on-device timing on Jetson TX2 and Raspberry Pi 4B.
6. Gold labels skewed across clients by default; no non-IID component.
7. FedCLS (vanilla federated fine-tuning on gold labels), FedFSL (pseudo-labelling and prompts without system optimizations), FedFSL-BIAS; relative accuracy against full-label fine-tuning.
8. With and without each key design (Figure 11).
9. Central to the paper: "Client Resource Cost" with energy, network traffic and memory; abstract: "these designs reduce the training delay, client energy, and network traffic by up to 46.0×, 41.2× and 3000.0×".
10. Abstract: "Through algorithm/system co-design, FeS demonstrates that FL can apply to challenging settings where most training samples are unlabeled."
11. Read in the paper text.

### G2.6 PPFedIT (earlier titles FedPIT, FewFedPIT)
1. Zhang, Zhang, Huang, Wang, Yu, Zhang, Zhou, Qu, Xu. "PPFedIT: Towards Privacy-Preserving Federated Instruction Tuning with Few-shot Local Examples". ACM TIST 17(5), 2026 (stated on arXiv v3, DOI 10.1145/3806196). https://arxiv.org/abs/2403.06131
2. Each client uses the current global LLM with its few local examples as demonstrations to generate synthetic instructions, filters them, trains global parameters on synthetic data and local parameters on real data, and mixes them before upload. New algorithm.
3. Few-shot gold examples plus synthetic data generated locally by the global model and filtered by an instruction-following score.
4. No numbered RQs. Bullets: "It is the first study to enhance FedIT performance and counter data extraction attacks within a real-world and challenging federated few-shot setting"; "We introduce a novel algorithm, termed PPFedIT, validated through extensive experiments across three datasets." Headings: 4.2 "Utility Experiment", 4.3 "Privacy Experiment", 4.4 "Further Analysis" with 4.4.1 "Contribution of Local Data to Self-generation", 4.4.2 "Can PPFedIT Discard FL?", 4.4.3 "Performance under different Non-IID Settings", 4.4.4 "Impact of Different Synthetic Data Selection Methods", 4.4.5 "Impact of demonstration size and synthetic data volume", 4.4.6 "Additional computational overhead".
5. Alpaca, MedInstruct, MedAlpaca (few-shot by k-means clusters); LLaMA-2-7B with LoRA r = 16; 50 cross-device and 10 cross-silo clients, 2 sampled per round; GPT-4 as judge.
6. Dirichlet 1.0 over clusters throughout; alpha sweep in 4.4.3; no component aimed at non-IID (robustness attributed to synthetic data).
7. Centralized ("skyline"), FedAvg, FedProx, SCAFFOLD, FedOPT, FewFedWeight; privacy: FedAvg, FedMIT (synthetic and real data mixed, no isolation), pre-trained model.
8. Synthetic data replaced by out-of-domain, domain-similar or ideal data; local-only with and without self-generation; selection score (IFS, PPL, IFD, random); demonstration size and synthetic volume; mixing weight beta.
9. 4.4.6: "compared to the standard FedIT, our method incurs an average additional time cost of 2.9 minutes per round"; closes "we argue that these additional computational costs can be deemed acceptable".
10. Abstract: "Extensive experiments on three open-source datasets demonstrate PPFedIT significantly enhances model performance (averaging 8.4%) and reduces the risk of data extraction attacks (approximately 20%) in practical and challenging federated few-shot scenarios."
11. Read in the paper text.

## G3. Known method, federated, with LoRA: applied papers

### G3.1 LESFT (CMC)
1. Huang, Wang, et al. (corresponding author Min Chen). "Unlocking Edge Fine-Tuning: A Sample-Efficient Language-Empowered Split Fine-Tuning Framework". Computers, Materials & Continua 87(1), 2026, DOI 10.32604/cmc.2025.074034 (publisher page). https://www.techscience.com/cmc/v87n1/66082
2. Split federated LoRA fine-tuning combined with a token-weighted loss from two reasoning paths. A framework of published parts adapted to the setting.
3. Reasoning chains from a teacher (Llama-3-8B-Instruct), keeping only samples "correctly answered by the teacher model", plus the dataset's own solutions as reference input.
4. No RQs. Bullets "Problem Identification", "Framework Design", "Comprehensive Empirical Validation". Headings: 4.3.1 "Comparative Analysis of Accuracy and System Overhead", 4.3.2 "Analysis of the Impact of Varying the Model Split Point", 4.3.3 "... Varying the Number of Samples", 4.3.4 "... Varying the Number of Clients", 4.3.5 "Ablation Study"; 5 Discussion.
5. GSM8K, CommonsenseQA, AQUA_RAT (800 training samples each); Qwen2.5-0.5B/1.5B/3B; 4 clients, varied 1 to 5.
6. None tested; non-IID robustness is future work.
7. Base, centralized SFT, FedAvg (LoRA), split learning, SplitLoRA, SplitFrozen.
8. SFL vs SL vs FL architecture; dual path vs single paths; token weighting vs uniform values; split point.
9. Table 2: average latency and communication volume per epoch against all baselines: "Our LESFT framework, however, incurs notably higher client latency and communication volume compared to other baselines like SplitFrozen ... We exchange a moderate, acceptable system overhead for the significant task accuracy improvements".
10. Abstract: "LESFT consistently outperforms strong baselines on GSM8K, CommonsenseQA, and AQUA_RAT, with the largest gains observed on Qwen2.5-3B."
11. Read in the paper text (publisher HTML).

### G3.2 FedAPILLM (Applied Sciences)
1. Authors from Zhejiang University and two companies (initials J.W., L.C., S.F., C.W. in the contribution statement). "An Application Programming Interface (API) Sensitive Data Identification Method Based on the Federated Large Language Model". Applied Sciences 14(22), 10162, 2024 (publisher page). https://www.mdpi.com/2076-3417/14/22/10162
2. LoRA instruction tuning of Qwen2.5/Llama3 inside FL with a continual-learning term, for classifying sensitive data in API traffic. Known method applied to a domain.
3. Gold labels from a constructed domain corpus.
4. No RQs. "The innovative aspects of this paper are as follows": "Enhanced accuracy and generalization for API sensitive data identification"; "A solution is provided for the issue of computational resource depletion in the integrated application of federated learning and large models"; "A solution is provided for the issue of API privacy data protection." Headings: 4.1 "Experimental Environment", 4.2 "Experiment on the Impact of Training Epochs on Model Performance", 5 Discussion (number of fine-tuning samples).
5. Own API dataset; Llama3 8B, Llama3 8B 4-bit, Llama3.1 8B Instruct (and 4-bit), Qwen2.5 14B; client count not stated in the text (searched).
6. Not tested.
7. Original model without fine-tuning only; no federated, local or centralized baseline.
8. None; training epochs and number of samples are varied.
9. Training time per model ("4.5 h, 2.6 h, 4.8 h, 2.8 h, and 6.5 h"), "considered acceptable".
10. Abstract: "The results demonstrate that Qwen2.5 14B can achieve similar or better performance levels compared to the Llama3.1 8B model with fewer training iterations."
11. Read in the paper text (publisher HTML).

### G3.3 FedMentor
1. Sarwar, Dipta. "FedMentor: Domain-Aware Differential Privacy for Heterogeneous Federated LLMs in Mental Health". arXiv only (v3). https://arxiv.org/abs/2509.14275
2. LoRA + FedAvg with per-domain DP noise and server-side noise reduction when utility drops. Known parts combined for a domain.
3. Gold responses.
4. No RQs. Bullets: "Domain-aware private adaptation for mental health"; "Robustness to non-IID heterogeneity"; "Practical efficiency via adapters". Result paragraphs: "Main results", "Utility under Heterogeneity", "Practical Efficiency", then "Ablation Studies".
5. Dreaddit, IRF, MultiWD, one dataset per client (3 clients); five backbones 350M to 1.7B (MobileLLM-ParetoQ-350M, SmolLM2-360M/1.7B, Qwen3-0.6B/1.7B); 8 rounds.
6. Domain per client; the non-IID claim is a contribution bullet, but no component targets it.
7. Centralized LoRA ("optimistic upper bound"), federated LoRA without DP; zero-shot.
8. Uniform privacy budget, static noise, epsilon sweep.
9. Table 2 per backbone: adapter size, communication per round, peak GPU memory, time per round ("With three clients, this translates to about 49.7 MB, 110.0 MB, and 172.9 MB communicated per-round, since only adapters, not full weights, are exchanged"). No full fine-tuning row.
10. Abstract: "we show that FedMentor improves safety over standard Federated Learning (FL) without privacy, raising safe output rates by up to three points and lowering toxicity, while maintaining utility (BERTScore F1 and ROUGE-L) within 0.5% of the non-private baseline and close to the centralized upper bound."
11. Read in the paper text.

### G3.4 Flow of Knowledge (healthcare QA)
1. Chen, Ji, Wang, Shi, Zeng, Zhang. "Flow of Knowledge: Federated Fine-Tuning of LLMs in Healthcare under Non-IID Conditions". arXiv only. https://arxiv.org/abs/2510.00543
2. LoRA + FedAvg on a Ray-based multi-machine system, with a blockchain identity scheme. Known method applied; system contribution.
3. Gold answers (multiple-choice medical QA).
4. No RQs. Bullets "System implementation", "Heterogeneous setup", "Empirical findings". Headings: 3.1 "Federated Dataset Setup", 3.2.3 "Performance and Comparison" (A "Cross-client transfer of Single-client LoRA", B "Fairness improvement with Federated LoRA", C "Cross-model consistency"), 3.3 "Multi-round Aggregation Dynamics", 4 "Future Directions".
5. MedQA-CN, MedQA-EN, MedMCQA-IN, one per client (3 clients); Qwen3-1.7B, Qwen3-8B, LLaMA-3.1-8B; 3 rounds, 1 local epoch.
6. Dataset per client, called "extreme non-IID"; no component; a PCA figure of client LoRA updates explains a first-round dip.
7. Base model, single-client LoRA, federated LoRA. No centralized row.
8. None.
9. None measured (adapter-only aggregation argued to reduce communication).
10. Conclusion: "We show that knowledge acquired through local LoRA adaptation can flow across institutions via federated aggregation, improving fairness by boosting the weakest client while preserving strong ones, and ensuring stable convergence despite heterogeneous data."
11. Read in the paper text.

### G3.5 Edge-FIT (smart home)
1. Venkatesh, Kamanuru, Kumar, Kothari. "Edge-FIT: Federated Instruction Tuning of Quantized LLMs for Privacy-Preserving Smart Home Environments". IEEE IEMCON 2025 (Crossref, DOI 10.1109/iemcon67450.2025.11381090); arXiv v1 read. https://arxiv.org/abs/2510.03284
2. 4-bit QLoRA + FedAvg in Flower for IoT instruction tuning. Known method applied.
3. Gold responses, with 2,500 extra pairs generated by Llama 2 via Self-Instruct before training.
4. No RQs. Bullets: a framework "integrating FL with QLoRA"; "a novel two-tiered hardware simulation"; "near-centralized performance". Headings: V "Results and Discussion" (A "Model-Size and VRAM Performance Trade-off", B "Discussion"), VI "Advantages and Tradeoffs".
5. Dolly-15k filtered to IoT (about 7,000 samples); Llama 2 7B and Phi-3-mini; 10 clients, 5 per round, 50 rounds, 3 local epochs.
6. Dirichlet 0.3 label skew; no component; non-IID convergence listed as a limitation.
7. Base zero-shot, local-only average, centralized fine-tuning, Edge-FIT.
8. None.
9. Table IV client VRAM (24 GB vs 8 GB); communication reduction ">99.9%" cited, not measured.
10. Contribution bullet: "We demonstrate that this approach achieves near-centralized performance (e.g., 0.80 F1 vs. 0.81 for Phi-3)".
11. Read in the paper text.

## Synthesis

### (a) Questions these papers ask (16 papers)

| Question | Papers | Count |
|---|---|---|
| Does federated training beat each client training alone (collaboration benefit)? | FL4SP, program repair, code translation, code review, FS-LLM, FedMatch, SemiFL (server alone), FedCT, FewFedWeight, PPFedIT ("Can PPFedIT Discard FL?"), Flow of Knowledge, Edge-FIT | 12 |
| How close does it get to centralized or fully supervised training? | FL4SP, program repair, code translation, code review, FS-LLM, FedMatch, SemiFL, FedCT, FewFedWeight, FeS, PPFedIT, LESFT, FedMentor, Edge-FIT | 14 |
| Does fine-tuning beat the untuned base model? | program repair, code translation, code review, LESFT, FedAPILLM, FedMentor, Flow of Knowledge, Edge-FIT | 8 |
| Does the proposed method beat federated baselines? | all 9 method papers: FL4SP, FedMatch, SemiFL, FedCT, FewFedWeight, FeS, PPFedIT, LESFT, FedMentor | 9 |
| What does heterogeneity do (level varied)? | program repair, FS-LLM, FedMatch, SemiFL, FedCT, PPFedIT | 6 |
| Which FL algorithm or aggregation works best? | program repair (RQ3), code translation (FedAvg vs FLoRA), FL4SP, FS-LLM (pFL vs FedAvg) | 4 |
| What does it cost (communication, compute, memory, time)? | FS-LLM, FedMatch, FedCT, FewFedWeight, FeS, PPFedIT, LESFT, FedMentor, Edge-FIT, FedAPILLM (code review states total hours only) | 10 |
| What does each component contribute? | the 9 method papers | 9 |
| Privacy against an attack or under DP | FedCT, PPFedIT, FedMentor | 3 |

Numbered research questions: 4 of 16, all empirical studies or a systems paper: program repair (RQ1-RQ3), code translation (RQ1-RQ3), code review (RQ0-RQ2), FeS (four numbered "key questions"). FS-LLM states one goal question per dataset in a table; PPFedIT puts one question in a heading. The 9 method papers in ML venues use contribution bullets and subsection headings instead. The RQ papers word their questions as yes/no or "how do X affect Y" about the federated setting itself (federated vs individual, vs central, effect of distribution, effect of algorithm), not about a named method.

### (b) Experiments nearly all run, and those only some run

Nearly all: a main table with a centralized or fully supervised anchor (14 of 16) and a local or no-collaboration anchor (12 of 16); several base models or several datasets (all but FL4SP and FewFedWeight have more than one model or more than one dataset, most both). Every method paper (9 of 9) has a component ablation.

Only some: a graded heterogeneity sweep (6 of 16); a comparison of FL algorithms (4); a client-count sweep (FewFedWeight, LESFT, FedCT appendix: 3); a sweep of labelled or training data size (FedMatch, FeS, LESFT, PPFedIT, FedAPILLM: 5); pseudo-label or synthetic-data quality analysis (SemiFL, PPFedIT, FewFedWeight: 3); per-round curves or best-round selection (FL4SP appendix, code translation, code review, Flow of Knowledge, FedMatch: 5); privacy attacks (3). Seeds or repeated runs are stated in FS-LLM (3 seeds), FedMatch (3 runs), SemiFL (4 seeds), FewFedWeight (5 few-shot seeds), FeS (3 few-shot settings); the five G3 papers report one run.

### (c) Non-IID: component vs test only

One paper of 16 proposes a component aimed at heterogeneity (FL4SP, Lorar). FedCT adds a qualified-majority consensus variant for pathological splits in one paragraph. The other 14 only set up or test non-IID data. How the test-only papers word it:

- As a question: program repair RQ2 "How do data distributions in federated learning environments affect the repairing capabilities of LLMs?", heading "Impact of data heterogeneity"; FS-LLM "How much can a federated fine-tuning algorithm improve the performance of an LLM with heterogeneous data on an in-domain task (coding)?".
- As a heading: PPFedIT "Performance under different Non-IID Settings"; FedCT "Heterogeneous Data Distributions"; FedMentor "Utility under Heterogeneity"; FedMatch task names "Batch-NonIID", "Streaming-NonIID".
- As the setting only: Flow of Knowledge ("under Non-IID Conditions" in the title, "Heterogeneous setup" bullet), code translation ("a heterogeneous data distribution for clients was crafted"), Edge-FIT (Dirichlet 0.3, non-IID in its limitations), FeS (skewed labels by default), FewFedWeight (tasks per client).
- Not tested: LESFT (future work), FedAPILLM, code review (size ratio only).

The claim made under non-IID is about the method's gain holding (PPFedIT, FedMentor) or the federated model's benefit holding (program repair, Flow of Knowledge), not about a mechanism that handles non-IID.

### (d) Cost

Ten papers measure a cost; five measure none (FL4SP, program repair, code translation, SemiFL, Flow of Knowledge). Three kinds:

- Cost of the added mechanism against plain FedAvg or the base pipeline, reported in its own subsection and closed as acceptable: FewFedWeight "4.5 Training Cost" ("twice as long as FedAvg", communication "almost the same"), PPFedIT "4.4.6 Additional computational overhead" (+2.9 min per round; "can be deemed acceptable"), LESFT "Comparative Analysis of Accuracy and System Overhead" ("a deliberate trade-off ... moderate, acceptable system overhead").
- Savings as a result: FeS "Client Resource Cost" (energy, traffic, memory; and its question 4 "How much resource does FeS save?"), FedMatch communication columns, FedCT "Communication Complexity" (KB vs MB per round against FedAvg).
- Footprint of LoRA itself: FS-LLM "Efficiency of PEFT algorithms" (memory, message size, step time across PEFT methods), FedMentor "Practical Efficiency" (adapter MB, MB per round, peak memory, minutes per round per backbone), Edge-FIT VRAM per device, FedAPILLM hours per model.

No paper among the 16 measures full fine-tuning next to LoRA for communication or memory; the LoRA saving is argued from parameter counts (FedMentor, Flow of Knowledge) or cited (Edge-FIT ">99.9%").

### (e) Not verified

- Code summarization (Kumar and Chimalakonda, EASE 2024, DOI 10.1145/3661167.3661210): no open full text found; not read.
- F-CodeLLM (IEEE Transactions on Services Computing 2026), FlowerTune, OpenFedLLM's code task: not read in this pass.
- "Privacy preserving federated fine tuning of LLMs for Autonomous Aerial Vehicles command generation" (Computers & Electrical Engineering, ScienceDirect S004579062600443X): search snippet only.
- FL4SP venue taken from the existing note (ACL Anthology); the arXiv text was read here.
- Total client counts for FeS and round counts for SemiFL and PPFedIT were not extracted; FedAPILLM states no client count.
- Venues of code translation, code review, FewFedWeight, FedMentor and Flow of Knowledge: arXiv only (no Crossref match on title).
- No paper from IEEE Access, Information Sciences, Expert Systems with Applications or Knowledge-Based Systems was read; their federated LoRA papers found by search are aggregator methods or paywalled.
