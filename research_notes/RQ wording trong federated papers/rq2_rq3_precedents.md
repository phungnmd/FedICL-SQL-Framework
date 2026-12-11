# Precedents for the wording of RQ2, RQ3 and Objective 5

Scan of 2026-12-11. Question: how published federated papers word (A) the
heterogeneity question when the method has no non-IID component, (B) a
question or analysis about the framework's own cost, and (C) what LoRA/PEFT
saves and what it does not.

How quotes were checked: each paper's text was downloaded (arXiv HTML or
PDF, publisher PDF, MDPI HTML) and the quote was found by text search in that
file. PDF extraction sometimes interleaves figure text; where a sentence was
broken by a figure, only the unbroken part is quoted. Venues were checked
in Crossref, the proceedings page, the publisher page or the arXiv comment
field, as stated per row.

Verification levels: "read in the paper text" (quote found in the full
text), "abstract only", "from a secondary source".

## A. Heterogeneity question (point 1)

| Paper | Venue, where checked | URL | Verbatim quote | Where | Level |
|---|---|---|---|---|---|
| Luo et al., *When Fine-Tuning LLMs Meets Data Privacy: An Empirical Study of Federated Learning in LLM-Based Program Repair* | ACM TOSEM, published online 2026-02-13 (Crossref, DOI 10.1145/3733599); text read is arXiv v1 | https://arxiv.org/html/2412.01072v1 | RQ: "RQ2: How do data distributions in federated learning environments affect the repairing capabilities of LLMs?" Answer heading: "5.2. RQ2: Impact of data heterogeneity". Goal: "We aim to further investigate the impact of various data distributions on LLM-based federated fine-tuning for program repair." Finding 5: "Different degrees of data heterogeneity from mild Non-IID to extreme Non-IID have negligible impact on the performance of LLM fine-tuning compared to IID data distribution, indicating that it is feasible for real-world industries holding datasets with either similar or distinct data distributions to collaborate in the context of LLM fine-tuning in federated learning." Finding 4: "Federated fine-tuning with different data distributions, including the most extreme Non-IID scenario, is able to improve the repairing capabilities as significantly as the IID scenario, providing the insight that real-world industries can benefit from collaborative learning regardless of diverse data distributions." | RQ list in 4.1; Section 5.2; Findings 4 and 5 | read in the paper text (arXiv v1; TOSEM version not opened) |
| Zhang, Yang et al., *FedPETuning: When Federated Learning Meets the Parameter-Efficient Tuning Methods of Pre-trained Language Models* | Findings of ACL 2023, pp. 9963-9977 (read in the ACL Anthology PDF) | https://aclanthology.org/2023.findings-acl.632.pdf | Heading "4.5 Impact of Data Heterogeneity": "As data heterogeneity is a fundamental challenge in FL, we also evaluate the performance of FedPETuning and FedFT under different data heterogeneity." Flat case: "Another noteworthy phenomenon is the performance of FedPETuning and FedFT do not change much when increasing α from 1.0 to 10.0." | Section 4.5, Figures 5 and 6 | read in the paper text |
| Kuang, Qian et al., *FederatedScope-LLM: A Comprehensive Package for Fine-tuning Large Language Models in Federated Learning* | KDD 2024 (Crossref, DOI 10.1145/3637528.3671573); text read is arXiv v1 | https://arxiv.org/abs/2309.00363 | Table 1, "Goal of Evaluation Task": "How much can a federated fine-tuning algorithm improve the performance of an LLM with heterogeneous data on an in-domain task (coding)?" and "How much can a federated fine-tuning algorithm improve the performance of an LLM with heterogeneous data on generic language capabilities?" | Table 1 (Section 3.1 of arXiv v1) | read in the paper text (arXiv v1) |
| Ye, Ge et al., *FedLLM-Bench: Realistic Benchmarks for Federated Learning of Large Language Models* | NeurIPS 2024 Datasets and Benchmarks Track (proceedings.neurips.cc page) | https://arxiv.org/abs/2406.04845 | Table 4 caption: "FL methods perform consistently better than local training. FedAvg is a robust method in this scenario." Reason given after Table 4: "(1) training from pre-trained model itself benefits tackling the issue of data heterogeneity [38, 39], which could make some model-level optimization techniques not as effective as before [30, 31]. (2) We are fine-tuning with parameter-efficient fine-tuning technique [58] with a small number of local steps (e.g., 10), reducing the risk of overfitting on local datasets [31, 60]." | Table 4 and the paragraph after it | read in the paper text (arXiv v1) |
| Zhou, Hu et al., *An Empirical Study of Vulnerability Detection using Federated Learning* (VulFed) | arXiv only (template marked "Preprint"; no venue found) | https://arxiv.org/abs/2411.16099 | "RQ2: How effective is FL-based vulnerability detection on data heterogeneity scenarios?" Heading "5.2 RQ2: Performance on Non-IID Scenarios". Answer: "VulFed is a robust framework against non-IID problems, exhibiting strong resistance to data heterogeneity issues. The performance of the model in non-IID scenarios is already close to that in IID scenarios." | Section 3 (RQ list), Section 5.2 | read in the paper text. Note: Fig. 1 prints a different wording of the same RQ, and RQ2 also compares FL algorithms built for non-IID data (FedCross, MOON, FedMut) |
| Chen, Zhu et al., *Is Decentralized LLM Agent RL Robust to Heterogeneity? An Asymmetric Tale* (FedAgent) | arXiv preprint 2026: the project page's BibTeX says `journal = {arXiv preprint}`; the PDF has no venue line | https://fed-agent.github.io/pdf/FedAgent.pdf | "(Q2) Is FedAgent robust when clients are heterogeneous?" (PDF renders the name in small caps). Answer: "The extreme-vs-uniform spread therefore lies within this training-noise floor rather than reflecting a systematic penalty." | Introduction; Section 5.2 | read in the paper text |

Reading for point 1. Two published papers ask the question as the effect of
heterogeneous or non-IID data on the method's performance, not as handling it:
the TOSEM program-repair study ("How do data distributions ... affect") and
FS-LLM ("improve the performance of an LLM with heterogeneous data").
FedPETuning words the analysis as evaluating performance "under different
data heterogeneity". The closest wording to the proposed RQ2 ("How effective
is ... on data heterogeneity scenarios?") is VulFed, which is arXiv only.
When the baseline does not move, the TOSEM paper writes it as a finding
("negligible impact ... compared to IID"), FedLLM-Bench writes "FedAvg is a
robust method in this scenario" and gives the pre-training and PEFT reasons,
and FedPETuning says the methods "do not change much".

Counter-evidence: FedPETuning found that PEFT degrades more than full
fine-tuning at α = 0.1 ("FedPETuning degrades more dramatically compared to
FedFT"), so heterogeneity is not flat in every published setup.

Correction to earlier notes: `paper/notes/RQ2_HETEROGENEITY.md` and the
report give FedAgent as "NeurIPS 2026 (theo PDF)". The PDF does not state a
venue and the authors' own BibTeX lists it as an arXiv preprint.

## B. Cost as a question or a named analysis (point 2)

| Paper | Venue, where checked | URL | Verbatim quote | What is reported, against what | Where | Level |
|---|---|---|---|---|---|---|
| Ke, Ma, Zhou, Yang, *FedSTIP-Tuning: Federated Black-Box Prompt Tuning with Aggregate-Only Feedback and Common-Candidate Optimization* | Applied Sciences 16(21) 10446, 2026 (MDPI page, DOI 10.3390/app162110446) | https://www.mdpi.com/2076-3417/16/21/10446 | RQ list: "whether the protected forward is correct and efficient (RQ3)". Heading: "6.2.4. Protected Forward: Correctness and Measured Cost (RQ3)". Result: "Figure 4 and Table 7 show that the protected warm path required 0.314 s, compared with 0.2894 s for plain inference, corresponding to approximately 8.6% overhead." Metrics: "System measurements include median wall time, GPU count, aggregate GPU-seconds, peak allocated memory, device occupancy, inter-server bytes, and interaction rounds." | Added time of the method's own component over the plain path; also bytes, GPU-seconds, peak allocated memory | Section 6.2, 6.2.1, 6.2.4 | read in the paper text |
| Wu, Li, Li et al., *FedBiOT: LLM Local Fine-tuning in Federated Learning without Full Model* | KDD 2024 (Crossref, DOI 10.1145/3637528.3671897); text read is arXiv v1 | https://arxiv.org/abs/2406.17706 | Table 5 caption: "Computation and communication costs of different methods under different dropout rates at client side." Paragraph heading "Discussion on Computation and Communication Overhead": "Table 5 presents the computation and communication overhead of different methods under different dropout rates." and "However, our proposed method may require more communication overhead than the baselines." and "However, the overall cost is trivial, compared to the full LLM transmission at a cost of 28GB." | Trainable parameters (M), GFLOP/token, MB/round, against offsite-tuning and FedOT; states where its own method costs more | End of Section 4, Table 5 | read in the paper text (arXiv v1) |
| Kuang, Qian et al., FederatedScope-LLM | KDD 2024 (Crossref); text read is arXiv v1 | https://arxiv.org/abs/2309.00363 | Heading "6.2 Efficiency of PEFT algorithms in FS-LLM": "In this section, we evaluate the efficiency of various PEFT algorithms in FL. Among all the metrics, we focus on their GPU memory consumption, message size, and computation time in the federated fine-tuning process." Result: "(1) fine-tuning with different PEFT algorithms has negligible impact on the GPU memory consumption." Table 4 caption: "Efficiency comparisons among different PEFT algorithms when fine-tuning LLaMA-7B in FL." | GPU memory (model only), message size per communication, time of one training step (batch 1), on A100 and V100; LoRA 13,450 MB, 21.40 MB, 0.16 s on A100; compared across PEFT methods, not against full fine-tuning | Section 6.2, Table 4 | read in the paper text (arXiv v1) |
| Zhang, Yang et al., FedPETuning | Findings of ACL 2023 | https://aclanthology.org/2023.findings-acl.632.pdf | Heading "4.4 Resource Costs": "We next show the resource cost by different tuning methods under FL settings, including communication budget and client storage overhead." Result: "The experimental results show that FedPETuning renders federated training remarkably efficient by significantly reducing the communication overhead as opposed to FedFT." and "FedPETuning lowers the storage cost to entry by 12~190 times." | Communication budget (MB) and storage, against full fine-tuning (FedFT); no GPU memory or training-time measurement | Section 4.4, Figures 3 and 4 | read in the paper text |
| Xu, Cai, Wu, Li, Wang, *FwdLLM: Efficient Federated Finetuning of Large Language Models with Perturbed Inferences* | USENIX ATC 2024 (read in the USENIX PDF) | https://www.usenix.org/system/files/atc24-xu-mengwei.pdf | Heading "5.3 System Cost": "We analyze the resource cost during FedLLM, including the peak memory footprint, total energy and network (both uplink and downlink) expenditure on all participant devices." | Peak memory, energy, uplink and downlink, against full fine-tuning and PEFT baselines | Section 5.3, Figure 15 | read in the paper text |
| Liu, Wen et al., *EcoLoRA: Communication-Efficient Federated Fine-Tuning of Large Language Models* | EMNLP 2025 main (ACL Anthology PDF) | https://aclanthology.org/2025.emnlp-main.1046.pdf | Heading "3.6 Analysis of Computational Overhead": "We now analyze the additional computational overhead introduced by our proposed method." and "the additional overhead remains minimal compared to the cost of forward and backward propagation." | Added computation of its own steps, analytically, against forward and backward propagation | Section 3.6 | read in the paper text |
| Babakniya, Elkordy et al., *SLoRA: Federated Parameter Efficient Fine-Tuning of Language Models* | arXiv only (no journal_ref or comment on arXiv) | https://arxiv.org/abs/2308.06522 | Paragraph heading "Cost of FLoRA": "However, in terms of the training cost, the communication and computation cost of training at this stage is the same as full fine-tuning." | Cost of one stage of its own method stated plainly; Tables 3 and 5 give time per epoch; Tables 6 and 7 give trainable parameters, training time and communication (Gbits) | Section 4.1, Appendix tables | read in the paper text |

"How much can be reduced" wording, for the honest picture. Papers whose
contribution is a cost reduction word it as a reduction:

- EcoLoRA, Introduction: "Under practical network conditions, it reduces
  communication time by up to 79% and total training time by 65%." (read in
  the paper text)
- FedPETuning, Introduction: "FedPETuning can reduce the considerable
  resource costs in FL settings while still achieving acceptable performance
  (e.g., FedAP reduces 97.4% of communication with only 0.7% performance
  degradation compared with FedFT)". (read in the paper text)

No paper found asks "How much ... can be reduced" as a numbered RQ. In every
paper above that frames a reduction, the reduction is that paper's own
contribution (EcoLoRA's compression, FedPETuning's benchmark of PEFT against
FedFT). Papers that add a component to a federated pipeline report its
added cost: FedSTIP-Tuning ("approximately 8.6% overhead"), FedBiOT ("may
require more communication overhead than the baselines"), EcoLoRA 3.6
("additional computational overhead"), SLoRA ("the same as full
fine-tuning").

## C. What LoRA/PEFT saves, and what it does not (points 2 and 3)

| Paper | Venue, where checked | URL | Verbatim quote | Where | Level |
|---|---|---|---|---|---|
| Hu et al., *LoRA: Low-Rank Adaptation of Large Language Models* | ICLR 2022 (as cited in the reference lists of FS-LLM and others; OpenReview page could not be opened) | https://arxiv.org/abs/2106.09685 | Abstract: "Compared to GPT-3 175B fine-tuned with Adam, LoRA can reduce the number of trainable parameters by 10,000 times and the GPU memory requirement by 3 times." "Practical Benefits and Limitations": "The most significant benefit comes from the reduction in memory and storage usage. For a large Transformer trained with Adam, we reduce that VRAM usage by up to 2/3 if r ≪ d_model as we do not need to store the optimizer states for the frozen parameters." Speed: "We also observe a 25% speedup during training on GPT-3 175B compared to full fine-tuning as we do not need to calculate the gradient for the vast majority of the parameters." Footnote 5: "For GPT-3 175B, the training throughput for full fine-tuning is 32.5 tokens/s per V100 GPU; with the same number of weight shards for model parallelism, the throughput is 43.1 tokens/s per V100 GPU for LoRA." | Abstract; Section 4.2, footnote 5 | read in the paper text (arXiv v2). The "≪" is lost in extraction and restored from the formula |
| Sung, Cho, Bansal, *LST: Ladder Side-Tuning for Parameter and Memory Efficient Transfer Learning* | NeurIPS 2022 (arXiv comment) | https://arxiv.org/abs/2206.06522 | Abstract: "Although recently proposed parameter-efficient transfer learning (PETL) techniques allow updating a small subset of parameters (e.g. only using 2% of parameters) inside a pre-trained backbone network for a new task, they only reduce the training memory requirement by up to 30%. This is because the gradient computation for the trainable parameters still requires backpropagation through the large pre-trained backbone model." Related work: "However, parameter efficiency does not necessarily mean memory efficiency." Result: "Under the same parameter usage, LST can save 69% of memory cost to fully fine-tune the model, while Adapter and LoRA only save 26% of that" | Abstract; Section 2; Section 4 (GLUE results) | read in the paper text |
| Xu, Cai, Wu, Li, Wang, FwdLLM | USENIX ATC 2024 | https://www.usenix.org/system/files/atc24-xu-mengwei.pdf | "PEFTs like adapter and bitfit methods cannot fundamentally reduce memory footprint as illustrated in Figure 1. They bring only 21.2%-35.2% memory savings across different models" and "It explains why reducing trainable parameters cannot bring as significant memory saving: the activations generated during forward pass take up most of the memory usage". Related work: "However, in §2 we show that PEFT-based FedLLM only mitigates the network bottleneck, but cannot significantly optimize the memory or speed of on-devce training." (sic) | Section 2.2; Section 6 | read in the paper text |
| Babakniya, Elkordy et al., SLoRA | arXiv only | https://arxiv.org/abs/2308.06522 | Table 3 caption: "The training time (i.e., computation time) of different methods and the number of training rounds with the server for the Albert model on the 20news dataset." Values, computation time (sec/epoch): FFT 0.39, LoRA 0.43. Table 5 (DistilBERT): FFT 0.19, LoRA 0.20. Measured "on a single GPU" (A100). | Section 5, Table 3; Appendix Table 5 | read in the paper text. Note: Appendix Tables 6 and 7 give total "Training Time (min)" with LoRA far below FFT (203 against 3407), which the per-epoch tables do not explain; read the source before citing either |
| Kuang, Qian et al., FederatedScope-LLM | KDD 2024; arXiv v1 read | https://arxiv.org/abs/2309.00363 | Introduction, gap (ii): "Fine-tuning LLMs in FL is still computationally expensive on the client side, even with the parameter-efficient fine-tuning (PEFT) algorithms." Counter, Section 4: "Compared to full-parameter fine-tuning, these PEFT algorithms significantly reduce memory consumption, training time, and communication cost for fine-tuning LLMs." | Section 1; Section 4 | read in the paper text (arXiv v1) |
| Mao et al., *UniPELT: A Unified Framework for Parameter-Efficient Language Model Tuning* | ACL 2022 (arXiv comment) | https://arxiv.org/abs/2110.07577 | Counter-evidence: "Due to parameter efficiency, all PELT methods train 30%~50% faster than fine-tuning". Table 4 caption: "Number of trainable parameters and Training/Inference time relative to fine-tuning." LoRA: training time 53% of fine-tuning, inference time 105%. Base model: "We use BERTbase (Devlin et al., 2019) as the base model in the experiments." | Section 4.4, Table 4 | read in the paper text |
| Malladi, Gao et al., *Fine-Tuning Language Models with Just Forward Passes* (MeZO) | NeurIPS 2023 (arXiv comment and the paper's footer) | https://arxiv.org/abs/2305.17333 | "... but still need to cache many activations, because the tuned parameters are scattered throughout the model. In our tests, fine-tuning an OPT-13B model with full parameter tuning or PEFT requires 12× and 6× more memory than inference respectively." | Section 1 | read in the paper text; the opening words of the first sentence are broken by a figure in the extracted text and are not quoted |

Reading for points 2 and 3. Every source states the LoRA/PEFT saving first in
trainable parameters, communication and storage. On memory, the sources agree
there is a saving but a partial one (LoRA paper: up to 2/3 of VRAM on GPT-3
from optimizer states; LST: 26% for LoRA on T5; FwdLLM: 21.2% to 35.2%; MeZO:
6x against 12x of inference memory), because activations and backpropagation
through the frozen model remain. On training time the evidence splits: LoRA's
own paper reports a 25% speedup on GPT-3 175B and UniPELT reports LoRA at 53%
of fine-tuning time on BERT-base, while SLoRA measures LoRA slightly slower
per epoch than full fine-tuning on Albert and DistilBERT, and FwdLLM states
that PEFT "cannot significantly optimize the memory or speed of on-devce
training". FS-LLM contains both claims (still expensive; reduces training
time) without a full fine-tuning timing.

## Not verified

- Published versions not opened: TOSEM version of the program-repair study,
  KDD versions of FS-LLM and FedBiOT. Section numbers and quotes are from the
  arXiv versions named above.
- LoRA venue: ICLR 2022 is taken from other papers' reference lists; the
  OpenReview page refused automated access.
- FedAgent and VulFed have no confirmed venue (arXiv only).
- SLoRA's Tables 6 and 7 (total training time) conflict with its per-epoch
  Tables 3 and 5; not resolved.
- Not used: "LoRA Is Slower Than You Think" (arXiv 2507.08833, single-author
  preprint marked "Under review"), which reports LoRA forward and backward
  times above full fine-tuning on GPT2-medium, GPT2-xl and TinyLlama on an
  A100 (Table 1); read in the paper text but too weak to cite. LoRA-FA
  (arXiv 2308.03303 v3, 2026, "Preprint") was read but its system-efficiency
  figure did not extract cleanly.
- No paper found poses cost as a numbered RQ in a federated LLM fine-tuning
  paper other than FedSTIP-Tuning (prompt tuning, black-box). Searches for an
  RQ worded "What overhead does X incur" returned none.
