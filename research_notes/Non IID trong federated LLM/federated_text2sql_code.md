# Federated Text-to-SQL, semantic parsing and code LLMs: how heterogeneity experiments are set up and written

Search date 2026-12-11. Sources: arXiv HTML/PDF full texts, ACL Anthology, Crossref, publisher pages. ScienceDirect, ACM DL and IEEE CSDL full texts returned 403 or empty pages; items from them are marked "snippet only". FL4SP Table 2 averages and FedParsing were known before and appear only where new detail is added. Quotes marked "(truncated)" were cut by the fetch tool at about 125 characters; the rest of the sentence is not reproduced.

Focus, per the owner: for each paper, (1) the setup of the heterogeneity experiment (partition recipe, client count, rows per client, IID / centralized / local anchors, baselines, metric) and (2) the write-up (section heading, structure and order of tables and figures, claim sentences, and what is said when the baseline barely drops or collapses). Remedy numbers are secondary.

## Q1. Which federated Text-to-SQL / semantic parsing / code papers exist (2022-2026)?

### Takeaway

Only one federated Text-to-SQL paper with a heterogeneity study was found: FL4SP (ACL 2023, T5-base). No federated Text-to-SQL paper with an LLM backbone, and none in a journal (Springer, Elsevier, IEEE, MDPI, Tech Science/CMC), turned up. The federated code-LLM papers with a written heterogeneity experiment are FederatedScope-LLM (code generation, KDD 2024) and the program repair study (ACM TOSEM 2025); a code translation study has a two-client "heterogeneous" split without a controlled heterogeneity comparison. "FedHRQS" (Springer s12083-026-02306-7) is not a Text-to-SQL paper.

### Cited Findings

- DOI 10.1007/s12083-026-02306-7 is "Efficient federated LoRA with heterogeneous ranks for VLMs via dual QR–SVD aggregation", Peer-to-Peer Networking and Applications, published 2026-11-05 (authors' family names Zhang, Zhang, Chen); no abstract in Crossref. — [Crossref](https://api.crossref.org/works/10.1007/s12083-026-02306-7)
- Eight differently worded searches ("federated text-to-SQL non-IID", "federated NL2SQL journal", "cross-silo text-to-SQL", "federated semantic parsing 2024 2025 ACL EMNLP", "federated LLM text-to-SQL LoRA BIRD Spider", publisher-restricted queries) returned FL4SP as the only federated Text-to-SQL paper; other hits were centralized privacy work such as MaskSQL (arXiv 2509.23459) and schema inference attacks (Findings of NAACL 2025). — [FL4SP](https://arxiv.org/html/2305.17221); [MaskSQL](https://arxiv.org/pdf/2509.23459); [NAACL 2025 Findings](https://aclanthology.org/2025.findings-naacl.386.pdf)
- Adjacent, federated instruction tuning: FedDCA (Findings of EMNLP 2025) states that "cross-client domain coverage, rather than data heterogeneity, is the pivotal factor" (snippet only). — [FedDCA](https://aclanthology.org/2025.findings-emnlp.388.pdf)

### Inferences

- The heterogeneity write-ups worth modelling are four: FL4SP, program repair, FederatedScope-LLM, code translation. Sections Q2 to Q5 take them one by one.
- FedHRQS belongs, if anywhere, with federated LoRA aggregation under heterogeneous ranks, not with federated Text-to-SQL.

### Gaps

- No abstract or full text of s12083-026-02306-7 was retrieved; the name "FedHRQS" was not seen in any source (the title fits it, which is an inference).
- Google Scholar was not queried directly.

## Q2. FL4SP (Zhang et al., ACL 2023): setup and write-up

### Takeaway

FL4SP makes heterogeneity the premise of the paper, not an experiment: one single-domain dataset per client is introduced as "a more realistic setup", the client differences are documented in a statistics table, the baseline collapse is shown in the main results table, and the paper's own method is the answer. Its section titled "Impact from Dataset Heterogeneity" is an analysis by client size (large, medium, small), not an IID vs non-IID comparison. There is no IID anchor; the anchors are per-client finetuning and centralized training.

### Cited Findings

- Setup, partition: eight single-domain text-to-SQL datasets re-purposed as eight clients (Advising, ATIS, GeoQuery, Restaurants, Scholar, Academic, IMDB, Yelp); all clients in every round (footnote 3: "We use all clients in our experiments"); T5-base, Adafactor, 60 rounds, evaluation every 5 rounds. — [FL4SP, Sections 3 and 5](https://arxiv.org/html/2305.17221)
- Setup, rows per client (Table 1, train/dev/test): Advising 2629/229/573, ATIS 4347/486/447 (large, >1000 train); GeoQuery 549/49/279, Restaurants 228/76/74, Scholar 499/100/218 (medium, 200-1000); Academic 120/38/38, IMDB 78/26/26, Yelp 78/26/24 (small, <200). Table 1 also gives per-client SQL diversity (pattern count), redundancy (questions per unique SQL) and complexity (tables and SELECTs per query). — [FL4SP Table 1, Section 3](https://arxiv.org/html/2305.17221)
- Setup, anchors and baselines: "Finetuning" (each client alone) and "Centralized" (all data pooled, described as impractical for privacy); FL baselines FedAvg, FedProx, FedOPT, each with and without the proposed Lorar. — [FL4SP Sections 5-6](https://arxiv.org/html/2305.17221)
- Setup, metric: exact match ("deemed correct only if it is exactly the same as the ground truth"); MacroAvg, "The arithmetic mean of EM across all clients, which treats each client equally"; MicroAvg, all correct predictions over all test examples. — [FL4SP Section 5](https://arxiv.org/html/2305.17221)
- Write-up, terms and framing: Section 3 says the datasets "demonstrate high heterogeneity in terms of dataset sizes, domains, language usage, database structures" (truncated) and "The clients differ significantly in terms of dataset sizes"; Section 2 says "Here our FL for semantic parsing can be regarded as a cross-silo setting"; the Introduction contrasts prior work that uses synthetic data or Dirichlet splits "to simulate the non-IID federated learning setting" and describes "a realistic scenario where eight clients with very different data participate". The paper says "heterogeneous" throughout and "non-IID" only for prior work. — [FL4SP Sections 1-3](https://arxiv.org/html/2305.17221)
- Write-up, structure: 1 Introduction; 2 Motivation and Task Formulation; 3 Evaluation Setup (Table 1, client statistics); 4 FL for Semantic Parsing (4.1 Background, Figure 2 FL procedure; 4.2 Our Proposed Re-weighting Mechanism, Figure 3 training-loss curves for Restaurants and Yelp); 5 Experiments; 6 Results and Analysis (6.1 Main Results, Table 2 per-client EM; 6.2 Training Loss Analysis, Figure 4 per-client loss FedOPT vs FedOPT+Lorar; 6.3 Alternative Weighting Mechanisms, Table 3; 6.4 Impact from Dataset Heterogeneity); 7 Related Work; 8 Conclusions; Limitations; Appendix (A.2 Comparison of FL Baselines; A.3 Performance Variation under Varying Communication Rounds, Figure 5 dev performance by round, Figure 6 weighting ablation on dev). — [FL4SP](https://arxiv.org/html/2305.17221)
- Write-up, collapse sentences: Introduction, "As standard FL algorithms suffer from the high client heterogeneity in our realistic setup" (truncated, followed by the proposal of Lorar); Section 4.2, heterogeneity "usually leads to performance degradation for clients"; Section 6.4, small datasets are "harder to learn in general due to lack of data"; Appendix A.2, "FedAvg and FedProx have similar performances, and both of them have a large gap with FedOPT". Gains are written by client-size group: Lorar "brings much larger performance gains" on "the three smaller datasets: Academic, IMDB and Yelp" and "also brings substantial improvements on two medium-sized clients"; Conclusion, "clients with smaller datasets enjoy larger performance gains". — [FL4SP](https://arxiv.org/html/2305.17221)
- Numbers behind the collapse (Table 2, test EM, FedAvg vs centralized vs finetuning-alone): Academic 2.63 / 65.79 / 57.89; IMDB 7.69 / 61.54 / 26.92; Yelp 12.5 / 41.67 / 33.33; Advising 76.44 / 85.51 / 84.47; ATIS 50.11 / 56.38 / 53.91; MacroAvg 40.03 / 70.32 / 62.78; MicroAvg 57.89 / 74.21 / 71.47. FedAvg is below finetuning-alone on every client. — [FL4SP Table 2](https://arxiv.org/html/2305.17221)
- Not done: no IID split, no subset of clients, no varying client count; cross-device (many small clients) left as "interesting future work". — [FL4SP](https://arxiv.org/html/2305.17221)

### Inferences

- FL4SP's template when the baseline collapses: present the natural split as the realistic setting, document client differences in a statistics table before any result, put all anchors and baselines per client in one main table with both macro and micro averages, then explain the damage by client size group. The heterogeneity "analysis" is a reading of the same table by size group, not a new run.
- The collapse sits in clients of 78-120 training rows (about 276 of 8,528 training rows, about 3%, my arithmetic from Table 1), and the MacroAvg drop (-30.29) is about twice the MicroAvg drop (-16.32) because macro averaging gives those tiny clients equal weight. A BIRD-plus-Spider federation with clients of a thousand or more rows each is a different regime.

### Gaps

- FL4SP does not separate size skew from domain skew (no balanced-size or IID control).

## Q3. Program repair study (Luo et al., arXiv 2412.01072; ACM TOSEM 2025): setup and write-up

### Takeaway

This is the clearest published template for a heterogeneity research question whose answer is "the baseline barely moves". It asks the question as a neutral RQ, builds IID and three graded non-IID levels on three different features, shows one table per feature in the same layout with the original model as an extra column, adds a significance-test table, and states the null result as a boxed finding framed as good news for collaboration and explicitly "contrary to" prior federated learning work. One model that does drop is named in its own finding.

### Cited Findings

- Setup, RQs (Section 4.1): RQ1 "Can federated learning enhance LLM fine-tuning in repairing programs while protecting data privacy?"; RQ2 "How do data distributions in federated learning environments affect the repairing capabilities of LLMs?"; RQ3 "How do different federated learning algorithms perform in fine-tuning LLMs for program repair?" — [arXiv 2412.01072](https://arxiv.org/html/2412.01072v1)
- Setup, data and models: fine-tune on TutorCode (1,239 buggy C++ programs, 427 programmers, 35 problems), evaluate on EvalRepair-Java (163 samples); six code LLMs (CodeLlama-13B/7B, DeepSeekCoder-7B, WizardCoder-15B, Mistral-7B, CodeQwen-7B), QLoRA rank 32, FederatedScope-LLM, 10 global rounds; metrics Top@5, Top@10, Pass@1, Pass@5, Pass@10. RQ1 uses K = 100 clients with anchors original, local, federated, centralized. — [arXiv 2412.01072, Sections 4.2-4.5, 5.1](https://arxiv.org/html/2412.01072v1)
- Setup, partition (Section 5.2): feature skew built from three code features: coding style (23 attributes, Bisecting K-means, 40 clusters, 40 clients), code complexity (number of modified hunks, 10 clients, 10+ hunks merged into one level), and CodeBERT code embedding (45 clusters, 45 clients). Each client's cluster-probability vector is drawn from a Dirichlet; α→∞ is "the IID scenario", α = 0.1 mild, α = 0.01 medium, α→0 extreme (one cluster per client). Label skew is excluded because program repair "lacks fixed and explicit labels"; quantity skew is set aside because it "typically does not exist in isolation". Rows per client are not stated. — [arXiv 2412.01072, Section 5.2](https://arxiv.org/html/2412.01072v1)
- Write-up, structure of 5.2 "RQ2: Impact of data heterogeneity": design text with Table 3 (coding style attributes), Figure 3 (SSE drop rate by cluster count), Figure 4 (distribution of coding styles and code complexity), Figure 5 a-d ("Different degrees of Data Heterogeneity"); Figures 6-8 (examples of heterogeneous code by style, complexity, embedding); Tables 4, 5, 6 ("Experimental results of different coding style / code complexity / code embedding distributions on EvalRepair-Java", columns IID, mild, medium, extreme per model); Table 7 ("Experimental results of Wilcoxon Signed-Rank Test and Cliff's Delta Measurement across different data distributions", each non-IID level vs the original model and vs IID); then Findings 4-6. — [arXiv 2412.01072, Section 5.2](https://arxiv.org/html/2412.01072v1)
- Write-up, claim sentences: abstract, "the impact of heterogeneous code on LLM fine-tuning is negligible"; Introduction, heterogeneous code has "no significant impact"; Finding 4, "Federated fine-tuning with different data distributions, including the most extreme Non-IID scenario," (truncated; improves repair about as much as IID, framed as industries benefiting from collaboration regardless of distribution); Finding 5, "Different degrees of data heterogeneity from mild Non-IID to extreme Non-IID have negligible impact" (truncated); analysis, "contrary to most previous studies regarding federated learning on traditional DL tasks" and Non-IID fine-tuning is "overall negligibly affected" and sometimes beats IID; Discussion, "Since we found that different degrees of Non-IID data on each type of code feature could barely affect" (truncated). — [arXiv 2412.01072](https://arxiv.org/html/2412.01072v1)
- Write-up, the exception: Finding 6, WizardCoder-15B "remains more susceptible to heterogeneous code compared to other models"; it "only achieves the best performance with the IID data distribution across all code features" (Table 4, coding style Top@10: IID 76.07, mild 67.48, medium 68.10, extreme 68.10). CodeQwen-7B is described as stable. — [arXiv 2412.01072, Table 4, Finding 6](https://arxiv.org/html/2412.01072v1)
- Write-up, why heterogeneity matters little: no mechanism is given in RQ2; in RQ1 the paper argues the centralized advantage "does not apply to fine-tuning models like LLMs since they have already been pre-trained with massive corpora". — [arXiv 2412.01072, Section 5.1](https://arxiv.org/html/2412.01072v1)
- Write-up, threats: "The code features used to construct the Non-IID data distributions may not fully capture the heterogeneity" (truncated), answered by "We construct data heterogeneity based on three different code features to mitigate this issue." — [arXiv 2412.01072, Section 7](https://arxiv.org/html/2412.01072v1)
- Example spread in the tables (Top@10, IID / mild / medium / extreme): code embedding, DeepSeekCoder-7B 55.83 / 47.85 / 68.10 / 74.23; complexity, CodeLlama-7B 73.01 / 66.26 / 75.46 / 69.94; centralized reference DeepSeekCoder-7B 82.21. Differences run both ways without a monotone trend. — [arXiv 2412.01072, Tables 2, 5, 6](https://arxiv.org/html/2412.01072v1)

### Inferences

- When the baseline barely drops, this paper's pattern is: (a) several skew types rather than one, so the null is not tied to one partition; (b) graded levels with an IID anchor; (c) a significance table so "negligible" rests on a test, not on eyeballing; (d) the result phrased positively for collaboration; (e) a named contrast with prior federated work; (f) a threats-to-validity sentence on whether the constructed skew is realistic.
- The project's difficulty-tier result (FedAvg SFT 42.50 IID vs 42.57 at alpha 0.1) fits the same pattern; the program repair paper is a published precedent for reporting it as a finding.

### Gaps

- Rows per client and the exact Table 7 p-values were not extracted.

## Q4. FederatedScope-LLM (Kuang et al., KDD 2024; arXiv 2309.00363): setup and write-up

### Takeaway

FederatedScope-LLM builds heterogeneity into its benchmark datasets by a natural attribute (programming language per client), frames each dataset's evaluation as a question about "heterogeneous data", and anchors federated results between "global" (centralized) and "local" in one table. Graded heterogeneity appears only in a personalized-FL subsection, as a Dirichlet over language with a figure and one sentence of trend.

### Cited Findings

- Setup, partition: Fed-CodeAlpaca splits CodeAlpaca by language into nine clients, one language each (C, C#, C++, Go, Java, PHP, Pascal, Python, Scala; x86-64 assembly dropped as "very scarce"), about 8.0k samples in total (Table 6); Fed-CodeSearchNet likewise splits CodeSearchNet into six clients by language. Motivation (Section 3.1): "the code base of some clients may mainly consist of Jave, while the code bases of other clients may contain a substantial portion of Python." Rows per client are not given. — [FederatedScope-LLM, Section 3.1, Appendix A.1.1](https://arxiv.org/pdf/2309.00363)
- Setup, framing table (Table 1, "Federated fine-tuning dataset and its corresponding evaluation task"): the goal for Fed-CodeAlpaca & HumanEval is "How much can a federated fine-tuning algorithm improve the performance of an LLM with heterogeneous data on an in-domain task (coding)?"; Fed-GSM8K-3 is the i.i.d. counterpart ("Math questions with independent and homogeneous distribution"). — [FederatedScope-LLM Table 1](https://arxiv.org/pdf/2309.00363)
- Setup, anchors (Section 6.1): "global (centralized fine-tuning), fed (federated fine-tuning), and local (separated fine-tuning)"; global "can be regarded as fine-tuning LLMs with one client who holds the whole fine-tuning dataset"; LLaMA-7B, FedAvg, 500 rounds, 30 local steps, three seeds, mean ± std; metric HumanEval Pass@1. — [FederatedScope-LLM Section 6.1](https://arxiv.org/pdf/2309.00363)
- Write-up, main table (Table 2, Pass@1 % on Fed-CodeAlpaca, global / fed / local): LoRA 13.54±0.24 / 13.29±0.10 / 10.99±0.77; P-tuning 10.24 / 9.71 / 7.78; prompt tuning 9.80 / 9.63 / 7.18. Claim: "All algorithms with federated fine-tuning can significantly outperform those under the local scenario, and they all show very competitive results against those under the global scenario. This suggests that it is feasible and effective to federated fine-tuning LLMs with PEFT algorithms". — [FederatedScope-LLM Table 2, Section 6.1](https://arxiv.org/pdf/2309.00363)
- Write-up, graded heterogeneity (Section 6.4 "Personalized Federated Learning for LLMs"): "We use the programming language of the code samples as the label and split the fine-tuning dataset into nine clients by Latent Dirichlet Allocation (i.e., Dirichlet splitter)", α from 0.05 to 50.0 plus the original split, three seeds. Shown only in Figure 5a ("the higher α, the lower the data heterogeneity among clients. Global stands for fine-tuning LLMs under the global scenario, and Base stands for the original model"). Claim: "the performance of fine-tuning with FedAvg gradually approaches that under the global scenario as data heterogeneity decreases"; pFedMe "does not outperform FedAvg under any data distribution", explained by half-precision loss. — [FederatedScope-LLM Section 6.4, Figure 5a](https://arxiv.org/pdf/2309.00363)

### Inferences

- With one language per client, FedAvg loses 0.25 Pass@1 to centralized (13.29 vs 13.54), and the paper writes it as "very competitive"; the heterogeneity trend is told in one sentence over a figure. This is the light-weight way to report a small baseline gap.

### Gaps

- Per-α values in Figure 5a were not read off (figure only; axis about 10 to 15 Pass@1).

## Q5. Code translation (arXiv 2501.05724, "I Can't Share Code, but I need Translation"): setup and write-up

### Takeaway

A two-client, by-project split called "heterogeneous", with no IID control; heterogeneity is asserted from the data allocation and figures of data distribution, and the results are written as three yes/no RQs (individual vs vanilla, federated vs individual, federated vs central). It is the one code paper where FedAvg clearly trails centralized training, and the paper writes that gap plainly next to a better aggregation.

### Cited Findings

- Setup: CodeLlama-7B, LoRA rank 64, CodeXGLUE Java↔C#; two clients, "a 1,800 to 8,993 data-points ratio" (client 0: Lucene, POI, JGit, Antlr4; "the second client received all the data-points from the remaining projects"); 1,000 test points; aggregation FedAvg and FLoRA; metrics BLEU, METEOR, ROUGE, CodeBLEU. — [arXiv 2501.05724, Section 3](https://arxiv.org/html/2501.05724v1)
- Write-up, RQs: RQ1 "Does an individually fine-tuned model outperform the Vanilla Model?"; RQ2 "Is a collaboratively trained federated model superior to an individual model?"; RQ3 "Can an FL-trained model (using model weight sharing) perform comparably to a centrally trained model (built with full data access)?" — [arXiv 2501.05724](https://arxiv.org/html/2501.05724v1)
- Write-up, heterogeneity wording: "a heterogeneous data distribution for clients was crafted from the CodeXGLUE dataset"; "This allocation approach ensures a diverse and heterogeneous dataset structure suitable for FL"; Figures 2-3 show train and test data distributions. — [arXiv 2501.05724](https://arxiv.org/html/2501.05724v1)
- Write-up, structure: Figure 1 overview; Figures 2-3 data distribution; Table 1 vanilla vs individual; Figure 4 performance by round (FedAvg, FLoRA, both directions); Table 2 individual vs federated; Table 3 federated vs central; Tables 4-5 example outputs. — [arXiv 2501.05724](https://arxiv.org/html/2501.05724v1)
- Write-up, claims: "In both translation tasks, the central model outperformed both FedAvg and FLoRA models as shown in Table 3"; "In summary, while FLoRA performed comparably to the central model, FedAvg exhibited greater difference in performance"; "FLoRA achieves better performance in fewer rounds by learning more effectively from heterogeneous data." Numbers (CodeBLEU, Java→C# / C#→Java): FedAvg 62.007 / 64.219, FLoRA 75.888 / 79.687, centralized 83.18 / 83.26 (Tables 2-3). — [arXiv 2501.05724](https://arxiv.org/html/2501.05724v1)

### Inferences

- Without an IID control, the paper can only assert that the split is heterogeneous; the FedAvg gap here is confounded with the 1:5 size imbalance of two clients.

### Gaps

- None material to this note.

## Q6. Other federated code papers (snippet only)

### Takeaway

Three further code papers exist but their full texts were not accessible; none is known to contain a graded heterogeneity experiment.

### Cited Findings

- F-CodeLLM, "A Federated Adaptive Large Language Model Fine-Tuning Framework for Software Development", IEEE Transactions on Services Computing 2026: reports performance comparable to centralized fine-tuning (snippet only). — [IEEE CSDL](https://www.computer.org/csdl/journal/sc/2026/01/11214287/2b1fizH8oU0)
- Code summarization, EASE 2024 (Llama2, PEFT): federated close to centralized (snippet only). — [ACM 10.1145/3661167.3661210](https://dl.acm.org/doi/fullHtml/10.1145/3661167.3661210)
- Code summarization journal follow-up, ScienceDirect pii S0164121226002438 (LoRA/QLoRA, LLaMA2-7B and CodeLlama, Python and Java): ROUGE gains of 7%-24% (Python) and 6%-27% (Java) (snippet only; the snippet named Information and Software Technology, while the pii prefix S0164-1212 belongs to the Journal of Systems and Software). — [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0164121226002438)
- FedSmoothLoRA (arXiv 2605.29460): its HumanEval experiment uses an IID split over three clients (snippet only). — [FedSmoothLoRA](https://arxiv.org/pdf/2605.29460)

### Gaps

- Splits and heterogeneity write-ups of these papers are unknown. FedPA-LoRA (arXiv 2608.15381) was said by one aggregator to use six language-partitioned CodeSearchNet clients; not confirmed.

## Q7. Patterns across papers, and what they mean for RQ2 and a mixed BIRD+Spider federation

### Takeaway

Two write-up templates exist. When the baseline collapses (FL4SP), the natural split is presented as the realistic setting, client statistics come first, one per-client table carries all anchors with macro and micro averages, and the analysis reads that table by client group. When the baseline barely moves (program repair, FederatedScope-LLM), the question is asked neutrally, graded skew levels sit next to an IID anchor and a centralized anchor, a test or standard deviation backs "negligible", and the null is written as good news for collaboration and contrasted with prior federated work.

### Cited Findings

- Natural split, collapse template: FL4SP, sections 3 (setup with Table 1) then 6.1 (Table 2) then 6.4 "Impact from Dataset Heterogeneity". — [FL4SP](https://arxiv.org/html/2305.17221)
- Graded split, null template: program repair, Section 5.2 "RQ2: Impact of data heterogeneity", Tables 4-6 (IID, mild, medium, extreme per feature) and Table 7 (Wilcoxon and Cliff's delta), Findings 4-6. — [arXiv 2412.01072](https://arxiv.org/html/2412.01072v1)
- Natural split with anchors, light template: FederatedScope-LLM, Table 2 (global / fed / local) with "very competitive results against those under the global scenario", Section 6.4 Figure 5a for graded α. — [FederatedScope-LLM](https://arxiv.org/pdf/2309.00363)
- Partition recipes in use: dataset per client (FL4SP); language per client and Dirichlet over language (FederatedScope-LLM); Dirichlet over style, complexity or embedding clusters with α levels named mild / medium / extreme (program repair); project per client (code translation). — sources as above.

### Inferences

- The project's splits (IID, Dirichlet 0.1 and 0.5 over four difficulty tiers, 10 clients) are within published practice; the program repair paper's graded-skew layout (one table, columns IID / α levels, an extra centralized or no-training reference, a test of difference) is the closest template for writing the difficulty-skew result, which barely moves FedAvg SFT.
- A mixed BIRD+Spider federation would be the Text-to-SQL analogue of FL4SP's dataset-per-client and FederatedScope-LLM's language-per-client splits: a natural partition rather than a constructed one, which is how both papers justify realism. Following FL4SP, it would be reported per benchmark (per client group) next to the average, since FL4SP's macro and micro averages diverge; following the code papers, it needs a centralized anchor (pooled BIRD+Spider) and, if possible, the single-benchmark federations as the reference.
- The client-count result (-3.19 EX with 10 clients) has no counterpart in these papers: none varies the number of clients with the partition fixed. FL4SP's collapse is a size effect (78-120 rows per small client), which the client-count axis is closer to than the difficulty axis is.
- What the literature predicts for a mixed federation with clients of a thousand rows or more and a pretrained code LLM is a small FedAvg penalty (code papers), not FL4SP's collapse; this is inferred across different tasks and backbones, not measured.

### Gaps

- No published federated experiment mixes Spider, BIRD, WikiSQL, CoSQL, SParC, KaggleDBQA or Spider-DK across clients, so the size of the FedAvg drop for such a mix is unknown.
