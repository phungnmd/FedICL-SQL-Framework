# Citation audit, 2026-12-01

> **Record of an earlier version.** This file describes the manuscript of 2026-12-01 (42 cited entries, main text and a supplement). It is a record and is not updated: its statements about the paper (pages, sections, tables, Supplementary Materials, quoted sentences) may no longer hold. The present state of the paper is in `paper/manuscript/OUTLINE.md`, section 1.

Scope: the 42 entries of `paper/manuscript/references.bib` that the text
cites (sections and supplement; the supplement cites none). The 20
uncited entries are not printed and are not audited. Reference numbers
below are those of `build/main.pdf`.

## 1. The standard

### What CMC asks

Author instructions (https://www.techscience.com/cmc/info/auth_instru):

- Vancouver style, "strictly adhered to"; abbreviated journal names; the
  first six authors, then "et al.".
- "Include the digital object identifier (DOI) for all references where
  available."
- "It is not recommended to cite more than 5 consecutive references."
- Citations in numerical order of first use; none in the abstract; none
  as "[xx]" inside figures.
- Supplementary material may cite only works that are in the main list.
- Nothing on preprints, on the age of references, on their number, or
  on citing the journal itself.

### What CMC publishes

Five CMC papers of 2026 on neighbouring topics, reference lists read in
full from the HTML pages. "Preprint" means an arXiv record with no
venue. "Recent" means 2023 or later.

| Paper | Topic | Refs | Preprints | Recent | CMC cited | Findings or workshop | With DOI |
|---|---|---|---|---|---|---|---|
| FedCO, 89(1), doi:10.32604/cmc.2026.083715 ([page](https://www.techscience.com/cmc/v89n1/68400/html)) | FL, non-IID | 32 | 9 (28%) | 18 (56%) | 0 | 0 | 6 |
| FedCCM, 86(3), doi:10.32604/cmc.2025.072909 ([page](https://www.techscience.com/cmc/v86n3/65485/html)) | FL, non-IID | 35 | 3 (9%) | 13 (37%) | 0 | 0 | 18 |
| TinySecGPT, 87(2), doi:10.32604/cmc.2025.073979 ([page](https://www.techscience.com/cmc/v87n2/66574/html)) | LoRA on small LLMs | 20 | 4 (20%) | 9 (45%) | 0 | 0 | 4 |
| LLM agents for SQL, 88(2), doi:10.32604/cmc.2026.078330 ([page](https://www.techscience.com/cmc/v88n2/67604/html)) | Text-to-SQL | 30 | 4 (13%), plus 6 web pages | 26 (87%) | 0 | 2 Findings (NAACL 2025, EMNLP 2024) | 16 |
| FL meets LLMs (survey), 88(2), doi:10.32604/cmc.2026.079321 ([page](https://www.techscience.com/cmc/v88n2/67615/html)) | Federated LLMs | 119 | 3 (3%) | 109 (92%) | 1 | 3 workshop papers | 29 |
| **This paper** | Federated Text-to-SQL | 42 | 10 (24%) | 30 (71%) | 0 | 5 Findings | 25 |

What the sample shows:

- Preprints are common in CMC and are not policed. Three of the five
  papers cite works as arXiv that had a peer-reviewed version (LoRA,
  ICLR 2022, in the survey; FedBN and Adaptive Federated Optimization,
  ICLR 2021, in FedCO). The share runs from 3% to 28%.
- Citing CMC itself is not expected: four of five papers cite no CMC
  paper, the survey cites one.
- Findings papers, workshop papers and web pages all appear.
- DOIs are given for 19% to 53% of entries. CMC also prints arXiv DOIs
  (10.48550/arXiv.*) in some lists.

### Norm in ML and NLP

The ACL citation policy
(https://www.aclweb.org/adminwiki/index.php/ACL_Policies_for_Review_and_Citation):
"For citation, refereed publications take priority over preprints." When
a refereed version exists, it is cited "in addition to or instead of"
the preprint. Reviewers are told to give authors "the benefit of the
doubt" for recent preprints. Model technical reports (Qwen, DeepSeek,
Llama) exist only on arXiv and are cited that way everywhere.

### Recommended standard

The rule depends on the role of the citation.

1. **Load-bearing** (a definition, a dataset, a metric, a baseline, a
   setting taken from it, a number quoted as support): peer-reviewed and
   archival. Main track, Findings, TMLR and journals all qualify. A
   model technical report is the one exception, since it is the only
   source for the model.
2. **Positioning against the closest work** (Table 1 and Section 2.3):
   cite whatever exists, preprints included. Recent federated work is
   mostly on arXiv, and leaving it out would be the larger weakness.
3. **Passing mention** (one of several examples): prefer a peer-reviewed
   source. A preprint is a weakness only when a peer-reviewed paper says
   the same thing.
4. **Always**: when a published version exists, cite it. A referee who
   finds a stale arXiv entry for a published paper reads it as a
   careless list.

Against the CMC sample, a preprint share of 15% to 20% is ordinary.
24% is within the range but at its high end. The fixes below bring it to
7 of 42 (17%).

## 2. Per-entry table

Kind of venue, in plain words:

- **Main track**: the main proceedings of a large conference (NeurIPS,
  ICLR, ICML, ACL, EMNLP, NAACL, KDD, AISTATS, MLSys, ICDE) or the
  NeurIPS Datasets and Benchmarks track.
- **Findings**: an archival ACL Anthology volume with a DOI. Its papers
  went through the same review as the main conference and were judged
  sound but not selected for the main track. It is peer-reviewed and
  ranks below the main track.
- **TMLR**: Transactions on Machine Learning Research, a peer-reviewed
  journal reviewed on OpenReview. It accepts on correctness and on
  interest to the community, not on novelty or significance. It is well
  regarded in ML, has no DOIs, and some of its papers are presented at
  NeurIPS ("J2C" certification).
- **Journal**: a journal article with a DOI (PACMMOD, PVLDB, IEEE TCSS,
  Psychometrika, Scand J Stat).
- **Symposium**: a short paper in the Proceedings of the AAAI Symposium
  Series. Archival, with a DOI, lightly reviewed.
- **Preprint**: arXiv only.

Weight, in plain words: **core** (a definition, tool, dataset, metric or
baseline the paper uses); **setting** (a value we take from it);
**number** (a figure from it that we quote); **Table 1** (a row in the
related-work table); **context** (one of several examples, or one
sentence of related work).

Recommendations: **keep**; **update** (to the published version);
**fix** (a field); **add** (a stronger source next to it); **replace**;
**drop**.

| # | Key | Venue as verified | Kind | Role (file:line) | Weight | Recommendation | URL checked |
|---|---|---|---|---|---|---|---|
| 1 | yu2018spider | EMNLP 2018, pp. 3911-3921 | Main track | Task (01_intro:5), dataset (01_intro:83, 04_setup:8) | Core | Keep | https://doi.org/10.18653/v1/D18-1425 (Crossref) |
| 2 | li2023bird | NeurIPS 2023 Datasets and Benchmarks, 36:42330-42357, 17 authors | Main track (D&B) | Task (01_intro:5), dataset (01_intro:82, 04_setup:5) | Core | Keep | https://doi.org/10.52202/075280-1835 (Crossref) |
| 3 | pourreza2023dinsql | NeurIPS 2023, 36:36339-36348 | Main track | Prompting of proprietary LLMs is common (01_intro:7) | Context | Keep | https://doi.org/10.52202/075280-1577 (Crossref) |
| 4 | gao2024dailsql | PVLDB 17(5):1132-1145, 2024 | Journal | Same sentence (01_intro:7) | Context | Keep | https://doi.org/10.14778/3641204.3641221 (Crossref) |
| 5 | li2024codes | PACMMOD 2(3):1-28, 2024 (SIGMOD 2024) | Journal | Local fine-tuning avoids sending data out (01_intro:11); related work (02_related:7) | Context | Keep | https://doi.org/10.1145/3654930 (Crossref) |
| 6 | sheng2025slmsql | Findings of IJCNLP-AACL 2025, pp. 1497-1512, DOI 2025.findings-ijcnlp.92 | Findings | SLMs suit edge deployment (01_intro:13); sizes, 916K samples, 64-sample voting (02_related:12-15) | Context, number | **Fix**: the booktitle prints the main IJCNLP-AACL proceedings title, so the PDF (ref 6) reads as a main-track paper. The ACL Anthology itself gives that title to the Findings volume, but the DOI says Findings. Set booktitle to "Findings of the Association for Computational Linguistics: IJCNLP-AACL 2025" and keep the DOI | https://aclanthology.org/2025.findings-ijcnlp.92/ ; https://aclanthology.org/volumes/2025.findings-ijcnlp/ |
| 7 | mcmahan2017fedavg | AISTATS 2017, PMLR 54:1273-1282 | Main track | Federated learning, FedAvg SFT (01_intro:18,25; 03_method:21; 04_setup:88) | Core | Keep | https://proceedings.mlr.press/v54/mcmahan17a.html |
| 8 | zhang2023fl4sp | ACL 2023 long, pp. 12149-12163 | Main track | Term "federated Text-to-SQL" (01_intro:22); T5-base, 8 clients, 62.55 vs 70.32 macro EM (02_related:88-92); Table 1 row (02_related:114) | Table 1, number | Keep. Numbers checked in its Table 2: 70.32 is centralized, 62.55 is FedOPT with the authors' Lorar reweighting | https://doi.org/10.18653/v1/2023.acl-long.678 (Crossref, PDF) |
| 9 | hu2022lora | ICLR 2022 | Main track | LoRA adapter (01_intro:24; 03_method:9) | Core | Keep | https://mlanthology.org/iclr/2022/hu2022iclr-lora/ |
| 10 | ye2024openfedllm | KDD 2024, pp. 6137-6147 | Main track | FedAvg SFT and FedDPO baselines (01_intro:25,33; 03_method:21,157; 04_setup:88,98); FedProx mu default (04_setup:97); related work (02_related:70); Table 1 row (02_related:115) | Core, setting, Table 1 | Keep | https://doi.org/10.1145/3637528.3671582 (Crossref) |
| 11 | rafailov2023dpo | NeurIPS 2023, 36:53728-53741 | Main track | DPO (01_intro:34; 02_related:22; 03_method:187) | Core | Keep | https://doi.org/10.52202/075280-2338 (Crossref) |
| 12 | tao2024codelutra | TMLR 2025 | TMLR | Execution feedback (01_intro:40); closest work, 76.6% vs 17.2% (02_related:57-65); NLL term (03_method:188); preference-round settings (04_setup:134) | Setting, number | Keep (owner's limit) | https://mlanthology.org/tmlr/2025/tao2025tmlr-codelutra/ ; arXiv comment "TMLR 2025" |
| 13 | zhai2025excot | Findings of ACL 2025, pp. 19206-19218; published title has no "ExCoT:" prefix, as in the .bib | Findings | Execution feedback (01_intro:40); on-policy DPO rounds (02_related:42) | Context | Keep | https://doi.org/10.18653/v1/2025.findings-acl.982 (Crossref) |
| 14 | papicchio2025think2sql | Cited as arXiv 2504.15077 (v5 title "Reinforce LLM Reasoning Capabilities for Text2SQL"). Published version: TMLR 2026, "Think2SQL: Blueprinting Reward Density and Advantage Scaling for Effective Text-to-SQL Reasoning", same four authors, J2C certification (also a NeurIPS 2026 poster) | Preprint, published as TMLR | Execution feedback by RL (01_intro:40); GRPO with execution rewards (02_related:33) | Context | **Update**: Papicchio S, Rossi S, Cagliero L, Papotti P. Think2SQL: Blueprinting Reward Density and Advantage Scaling for Effective Text-to-SQL Reasoning. Trans Mach Learn Res. 2026. https://openreview.net/forum?id=NxU1KWnpOG. The TMLR version trains Qwen3 models with DAPO, a GRPO variant (arXiv 2504.15077v3 text: "The RLVR models are trained with DAPO"). At 02_related:31-33, write "GRPO or a variant of it", or keep the preprint for that sentence | https://jmlr.org/tmlr/papers/bib/NxU1KWnpOG.bib ; https://mlanthology.org/tmlr/2026/papicchio2026tmlr-think2sql/ ; https://neurips.cc/virtual/2026/poster/156768 ; arXiv API comment |
| 15 | yao2026arctic | Findings of ACL 2026, pp. 26966-26995, 9 authors | Findings | Execution feedback (01_intro:40); GRPO with execution rewards (02_related:33) | Context | Keep | https://doi.org/10.18653/v1/2026.findings-acl.1345 (Crossref) |
| 16 | hui2024qwen25coder | arXiv 2409.12186 (technical report, v3 2024-11-12); no peer-reviewed version | Preprint (tech report) | The main model (01_intro:82; 04_setup:74) | Core | Keep. Optional: add doi 10.48550/arXiv.2409.12186 | arXiv API; Semantic Scholar |
| 17 | zhong2020testsuite | EMNLP 2020, pp. 396-411 | Main track | TS metric (01_intro:96; 04_setup:35) | Core | Keep | https://doi.org/10.18653/v1/2020.emnlp-main.29 (Crossref) |
| 18 | li2025omnisql | PVLDB 18(11):4695-4709, 2025 | Journal | 7B-32B models, about 2.5M synthetic samples (02_related:9-12) | Context, number | Keep | https://doi.org/10.14778/3749646.3749723 (Crossref) |
| 19 | ni2023lever | ICML 2023, PMLR 202:26106-26128 | Main track | Execution at inference (02_related:30) | Context | Keep | https://proceedings.mlr.press/v202/ni23b.html |
| 20 | kulkarni2025reinforcing | arXiv 2506.06093 v1 only; comment "Under review at EMNLP 2025"; no published version found | Preprint | Third example of GRPO with execution rewards (02_related:33); its benchmark is TEMPTABQA-C, not BIRD or Spider | Context | **Replace** with Ma P, Zhuang X, Xu C, Jiang X, Chen R, Guo J. SQL-R1: Training Natural Language to SQL Reasoning Model By Reinforcement Learning. NeurIPS 2025 (poster; arXiv 2504.08600). It trains with GRPO on a reward that includes execution and result correctness, on Spider and BIRD. Or **drop**: two peer-reviewed sources remain for the sentence | https://neurips.cc/virtual/2025/poster/116624 ; https://arxiv.org/html/2504.08600v4 |
| 21 | liu2025cotdpo | ACL 2025 long, pp. 21223-21261 | Main track | 16 samples, DPO for 8 epochs, lower EX for 6 of 10 models (02_related:34-39); limited gain from SFT term (02_related:52) | Number | Keep | https://doi.org/10.18653/v1/2025.acl-long.1031 (Crossref) |
| 22 | zhang2025exesql | Findings of EMNLP 2025, pp. 24305-24326 | Findings | Dialect adaptation with execution pairs (02_related:40) | Context | Keep | https://doi.org/10.18653/v1/2025.findings-emnlp.1320 (Crossref) |
| 23 | yuan2023rft | arXiv 2308.01825 v2 (2023-09-13), comment "Working in Progress"; no published version found | Preprint | Rejection sampling fine-tuning (02_related:44); names the NLL-only ablation (05_results:223) | Context, names an ablation | Keep (it coined the term). **Add** a peer-reviewed source for training on the model's own correct samples: Singh A, Co-Reyes JD, Agarwal R, et al. Beyond Human Data: Scaling Self-Training for Problem-Solving with Language Models (ReST^EM). Trans Mach Learn Res. 2024. https://openreview.net/forum?id=lNAyUngGFK | arXiv API; https://mlanthology.org/tmlr/2024/singh2024tmlr-beyond/ |
| 24 | pang2024irpo | NeurIPS 2024, 37:116617-116637 | Main track | NLL term (03_method:188); 73.1 vs 61.8 on GSM8K (02_related:49-52) | Setting, number | Keep | https://doi.org/10.52202/079017-3702 (Crossref) |
| 25 | lanchantin2025bridging | arXiv 2506.21495 v1 only; no published version found (Semantic Scholar, web, NeurIPS/ICLR/COLM searches) | Preprint | No benefit from an added NLL term with Llama-3.1-8B (02_related:53-55) | Context (the counter-example of the sentence) | Keep. Without it, "none in others" rests on Liu et al., who report a limited gain, not none. Check again before submission | arXiv API; Semantic Scholar |
| 26 | kuang2024fsllm | KDD 2024, pp. 5260-5271 | Main track | Federated LLM frameworks (02_related:69) | Context | Keep | https://doi.org/10.1145/3637528.3671573 (Crossref) |
| 27 | zhu2026fedpdpo | arXiv 2603.19741 v1, comment "under review"; no published version found | Preprint | Personalized federated DPO on fixed datasets (02_related:76) | Positioning | Keep (owner's limit) | arXiv API; Semantic Scholar; web search |
| 28 | jiang2026pfeddpo | Published: Proceedings of the AAAI Symposium Series 10(1):1040-1044, 2026-11-06 (AAAI Fall Symposium 2026) | Symposium | Same sentence (02_related:76) | Positioning | **Update**: Jiang Z, Sarkar S. Personalized Federated Direct Preference Optimization via LoRA Adapters. Proc AAAI Symp Ser. 2026;10(1):1040-4. doi:10.1609/aaaiss.v10i1.43524 | https://doi.org/10.1609/aaaiss.v10i1.43524 (Crossref; resolves to ojs.aaai.org) ; arXiv comment |
| 29 | wu2025fedbiscuit | ICLR 2025 | Main track | Federated preference with selectors (02_related:78) | Positioning | Keep | https://mlanthology.org/iclr/2025/wu2025iclr-federated/ ; DBLP key conf/iclr/WuLWW0025 via Semantic Scholar |
| 30 | nayak2026pubswap | arXiv 2604.12160 v1. Also a poster at an ICML 2026 workshop ("Decision-Making from Offline Datasets to Online Adaptation: Black-Box Optimization to Reinforcement Learning"), not the main conference | Preprint (workshop poster) | Federated RLVR (02_related:84); Table 1 row (02_related:116) | Table 1 | Keep (owner's limit). Optional **fix**: add note = {Poster at the ICML 2026 Workshop on Decision-Making from Offline Datasets to Online Adaptation}, and doi 10.48550/arXiv.2604.12160 | https://icml.cc/virtual/2026/83641 |
| 31 | guo2026fedgrpo | arXiv 2610.11502 v1 (2026-10-08); no published version found | Preprint | Federated GRPO (02_related:85); Table 1 row (02_related:117) | Table 1 | Keep (owner's limit) | arXiv API; Semantic Scholar; web search |
| 32 | xu2024kgrfl | IEEE TCSS 11(1):1035-1045, 2024 | Journal | Federated question to SPARQL (02_related:92) | Context | Keep | https://doi.org/10.1109/TCSS.2023.3246795 (Crossref) |
| 33 | gan2021spidersyn | ACL-IJCNLP 2021 long, pp. 2505-2515 | Main track | Spider-Syn (04_setup:14) | Core | Keep | https://doi.org/10.18653/v1/2021.acl-long.195 (Crossref) |
| 34 | deng2021realistic | NAACL 2021, pp. 1337-1350 | Main track | Spider-Realistic (04_setup:15) | Core | Keep | https://doi.org/10.18653/v1/2021.naacl-main.105 (Crossref) |
| 35 | gan2021spiderdk | EMNLP 2021, pp. 8926-8931 | Main track | Spider-DK (04_setup:17) | Core | Keep | https://doi.org/10.18653/v1/2021.emnlp-main.702 (Crossref) |
| 36 | li2022niidbench | ICDE 2022, pp. 965-978 | Main track | Label-skew partition of clients (04_setup:62) | Setting | Keep | https://doi.org/10.1109/ICDE53745.2022.00077 (Crossref) |
| 37 | guo2024deepseekcoder | arXiv 2401.14196 (technical report); no peer-reviewed version | Preprint (tech report) | Breadth model (04_setup:76) | Core | Keep. Optional: add doi 10.48550/arXiv.2401.14196 | arXiv API; Semantic Scholar |
| 38 | li2020fedprox | MLSys 2020, 2:429-450 | Main track | FedProx baseline (04_setup:93) | Core | Keep | https://proceedings.mlsys.org/paper_files/paper/2020/hash/1f5fe83998a09396ebe6477d9475ba0c-Abstract.html |
| 39 | loshchilov2019adamw | ICLR 2019 | Main track | AdamW (04_setup:115) | Core | Keep | https://mlanthology.org/iclr/2019/loshchilov2019iclr-decoupled/ |
| 40 | zhang2025spftsql | Findings of EMNLP 2025, pp. 1092-1110 | Findings | SFT learning rate and epochs (04_setup:130) | Setting | Keep (owner's limit). Optional **add** for the learning rate only: Dettmers T, Pagnoni A, Holtzman A, Zettlemoyer L. QLoRA: Efficient Finetuning of Quantized LLMs. NeurIPS 2023 (arXiv 2305.14314), which uses lr 2e-4 for LoRA at 7B and 13B. No peer-reviewed Text-to-SQL paper with LoRA, lr 2e-4 and 3 epochs on a small code model was found | https://doi.org/10.18653/v1/2025.findings-emnlp.59 (Crossref); arXiv comment "EMNLP 2025 Findings" |
| 41 | mcnemar1947note | Psychometrika 12(2):153-157, 1947 | Journal | McNemar test (05_results:83) | Core | Keep | https://doi.org/10.1007/BF02295996 (Crossref) |
| 42 | holm1979simple | Scand J Stat 6:65-70, 1979. The JSTOR DOI 10.2307/4615733 returns 404 at doi.org (checked today) | Journal | Holm correction (05_results:84) | Core | Keep. Optional **fix**: add number = {2}, as the paper is usually cited (6(2):65-70); OpenAlex gives no issue and the JSTOR page did not load, so this is not confirmed | OpenAlex W2121044470; doi.org |

Counts after the recommended actions: preprints 10 to 7 (17%):
Think2SQL and pFedDPO move to their published versions, Kulkarni and
Srikumar is replaced or dropped. The seven left are three Table 1 or
Section 2.3 works the owner keeps (PubSwap, Fed-GRPO, FedPDPO), two
model reports (Qwen2.5-Coder, DeepSeek-Coder), and two related-work
results (Yuan et al., Lanchantin et al.).

## 3. List-level findings

Judged against the five CMC papers, not against a stricter bar.

- **Share of preprints**: 24% now, 17% after the fixes. The sample runs
  from 3% to 28%. Not a problem; after the fixes no load-bearing
  citation is a preprint except the two model reports.
- **Stale preprints**: two entries (Think2SQL, pFedDPO) have published
  versions. This is the one point a careful referee would note, because
  the .bib header says published versions are preferred.
- **Findings labelled as main proceedings**: SLM-SQL (ref 6). A referee
  who checks the DOI sees "findings". Fix the booktitle.
- **Self-citation of CMC**: none. Four of five sampled CMC papers cite
  none either. Not expected. If a CMC paper fits a sentence on its
  merits, the federated-LLM survey (doi:10.32604/cmc.2026.079321) could
  sit next to FederatedScope-LLM and OpenFedLLM at 02_related:69; it is
  not needed.
- **Age**: 30 of 42 (71%) are from 2023 or later. The five older than
  2020 are canonical (McNemar 1947, Holm 1979, FedAvg 2017, Spider 2018,
  AdamW 2019). Not a problem.
- **Consecutive citations**: the longest run is four (01_intro:40). The
  journal's limit is five. Not a problem.
- **DOIs**: 25 of 42 carry one, more than any sampled CMC paper. The
  rest are ICLR, ICML, AISTATS, MLSys and TMLR papers, which have no
  DOI, the ten preprints, and Holm. "Where available" covers arXiv DOIs
  (10.48550/arXiv.<id>), and CMC prints them in some lists. Adding them
  to the remaining preprints is cheap and optional; the PDF already
  prints each arXiv id.
- **Typesetting** (seen in `build/main.pdf`): refs 16, 23, 25 and 37
  (the @misc entries with more than six authors) print "et al.." with
  two periods. This comes from `Definitions/vancouver.bst`; fix it there
  or in the .bib, or leave it to the copyeditor if the .bst is the
  journal's own file. Journal names are printed in full ("Proceedings of
  the VLDB Endowment"), while Vancouver and the CMC papers use NLM
  abbreviations ("Proc VLDB Endow", "Adv Neural Inf Process Syst",
  "Trans Mach Learn Res"). The copyeditor usually does this; doing it
  first follows the "strictly adhered to" wording.

## 4. What was not verified

- DBLP and OpenReview refused automated access (bot challenge). Venue
  checks used Crossref, the arXiv API, Semantic Scholar, the ACL
  Anthology, PMLR, MLSys, ML Anthology, conference pages and web search.
- Google Scholar was not searched.
- No published version was found for Yuan et al., Lanchantin et al.,
  Kulkarni and Srikumar, FedPDPO or Fed-GRPO. A version accepted but not
  yet listed would not show up.
- Whether the ICML 2026 workshop of PubSwap publishes proceedings was
  not checked.
- Whether the TMLR Think2SQL paper has its own arXiv id was not checked
  (arXiv 2504.15077 v3 and v4 carried the TMLR title; v5 went back to
  the old title and points to the TMLR paper).
- The NeurIPS 2026 listing of Think2SQL and the NeurIPS 2025 listing of
  SQL-R1 do not state the track. Think2SQL's TMLR record carries "J2C
  Certification", which is consistent with a TMLR paper presented at
  NeurIPS.
- The issue number of Holm (1979) is not confirmed.
- Quoted numbers: FL4SP (62.55, 70.32) was checked in its PDF. CodeLutra
  (76.6, 17.2), IRPO (73.1, 61.8), SLM-SQL (916K) and OmniSQL (2.5M) were
  checked against `LITERATURE.md` only, not in the papers again. Liu et
  al. (16 samples, 8 epochs, 6 of 10 models) was not re-checked.
- The 2023 cut-off for "recent" in the CMC sample was counted from the
  year printed in each reference; web pages without a date count by
  their access year.
