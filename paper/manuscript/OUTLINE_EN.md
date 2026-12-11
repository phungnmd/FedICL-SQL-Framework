# FedExec-SQL paper outline

English version of `OUTLINE.md`; the Vietnamese file is the source and the two change in the same commit.

Outline of the new text, in the advisor's 5-section frame
(`mentor-guideline-feedback/1-FedExec-SQL-Outline.pdf`; approved by the
owner on 2026-12-11). The paper is written new from this outline, not
assembled from the earlier text: each section is written in one pass from
its goal and its steps. The earlier text (8-section frame, tag `v5`) is
only a source of checked facts (numbers, citations, definitions,
settings), not a source of structure, paragraph order or wording; where
to look them up is in section 8. Claim ids (A1 to E3) are those of
`CLAIMS.md`. The outline says which steps each section takes the reader
through and what each step uses; it is not the wording of the paper.
Where the paper differs from the advisor's outline: section 7.

## 0. Phases

The paper goes through four phases; each phase makes the content one
level clearer. A status is one of: done, awaiting approval, in progress,
not started.

| # | Phase | Content of the phase | Status |
|---|---|---|---|
| 1 | Paper frame | What the paper says: the advisor's research problem and four research questions, four contributions, problem formulation, the 5-section frame and page counts | done |
| 2 | Line of argument | Each section: goal, the argument steps the reader goes through and what each step uses (float, claim, citation), points that must be kept | done |
| 3 | Writing each paragraph | The text of each paragraph, written new from its argument step | awaiting approval |
| 4 | Laying out the paper | The laid-out paper: figures, tables, equations, CMC format; the four statements and the author block | not started |

What writing new means in phase 3.

Owner, 2026-12-11: the paper is written now from this outline; the rows
that wait on results (section 6) are `??`, and the parts they touch are
fixed or written again when the numbers are in.

- The writer receives the outline of the whole section, the generated
  tables and macros, and the claim rows; writes that section in one pass
  from start to end.
- The wording of the earlier text is given along as a source of facts for
  what the outline mentions. The writer does not keep the paragraph
  order, opening sentences, transition sentences or paragraph split of
  the earlier text, and copies no sentence.
- Writing order: Section 3, then Section 4, then Section 2, then Section
  1, Section 5 and the abstract (the last three summarize the earlier
  parts, so they are written last).
- Each paragraph in `sections/*.tex` carries one comment line `%% P <id>`
  right before it, with the id of the argument step the paragraph does
  (for example `%% P 3.4.1`, `%% P A` for the abstract). A paragraph that
  does two steps carries both ids; a step split into two paragraphs gives
  each paragraph the same id. The writing page
  (`paper/notes/tools/writing_page.py`) uses the marker to match text to
  steps.

## Story

In federated Text-to-SQL, each client holds its questions, gold SQL and
databases. Federated SFT learns from gold SQL; the model generates no
query during training and no execution result enters the loss. The
databases at a client can check queries the model generates: running
them locally gives correct and incorrect samples that the client labels
itself. FedExec-SQL brings that source of supervision into federated
training: after warm-up, in each round a client samples from the global
model, executes, builds pairs and trains with preference optimization;
the server averages the LoRA adapters. The paper answers four questions:
whether this beats federated SFT, how effective it is when clients are
heterogeneous, how much communication and computation LoRA saves, and
what each component contributes.

## 1. Structure and page budget

The advisor's frame, 5 sections. Column v1 gives the page count of the
matching content in the earlier text (tag `v5`, 21 pages); column v2 is
the budget of the new paper. The status of a section: outline, being
written, written, checked.

| # | Section | Subsections | Floats | v1 | v2 | Status |
|---|---|---|---|---|---|---|
|   | Title, abstract, keywords | | | page 1 | page 1 | written |
| 1 | Introduction | not divided | Fig. 1 | 2 | 2 | written |
| 2 | Related Work | 2.1 Natural Language to SQL Generation; 2.2 Execution-Guided Text-to-SQL Learning; 2.3 Federated Learning for Language Models; 2.4 Preference Optimization for Language Models; 2.5 Research Positioning | Table 1 | 2 | 2 | written |
| 3 | Methodology | 3.1 Problem Formulation; 3.2 Overall Architecture; 3.3 Federated Model Initialization; 3.4 Client-Side SQL Generation; 3.5 Client-Side SQL Execution and Feedback Evaluation; 3.6 Execution-Based Preference Pair Construction; 3.7 Local Preference Optimization; 3.8 Federated Aggregation of Client Updates; 3.9 Training Algorithm | Fig. 2, Algorithm 1 | 6 | 5.5 | written |
| 4 | Experimental Setup and Results | 4.1 Experimental Research Questions; 4.2 Datasets and Federated Data Partitioning; 4.3 Implementation Details; 4.4 Baseline Methods; 4.5 Evaluation Metrics; 4.6 Results; 4.7 Ablation Studies; 4.8 Analysis and Discussion | Table 2 to 8, Fig. 3, Fig. 4 | 7 | 7.5 | written |
| 5 | Conclusion | not divided | | page 18 | 0.5 | written |
|   | Statements, references | | | 4 | 3.5 | outline |
|   | Total | | | 21 | 21 |  |

- The title stays: "FedExec-SQL: A Federated Learning Framework for
  Text-to-SQL with Preference Optimization from Client-Side Execution".
- Section 4.6 is divided by RQ: 4.6.1 (RQ1), 4.6.2 (RQ2), 4.6.3 (RQ3);
  4.7 answers RQ4.
- 12 numbered equations, Eq. 1 to 12, all in Section 3.
- The new paper stays within 21 pages. If it runs over: Fig. 4 merges
  into Fig. 3 as a second row, then Table 6 merges into Table 4.
- No Supplementary Materials and no pointer to another document for
  results; the paper points to the code repository for code and
  reproduction (4.3 and the Availability statement). What the paper does
  not print is in `extended.tex` (section 5).
- Tags: `v4` is the version sent to the advisor (evening of 2026-12-09);
  `v5` is the 8-section version right before this rewrite.
- Each section opens with a short lead paragraph before its first
  subsection.

Fees: CMC sets no page limit; the fee covers 15 pages, each extra page
costs 100 USD. The writing page draws this mark with the label Trần 15
trang; it is the page count the fee covers, not a limit.

## 2. Problem formulation (3.1)

- K clients; client k holds D_k of n_k triples (question q, database d,
  gold SQL y*). A client can hold several databases; all training data
  stays at the client. Gold SQL is required.
- The prompt x holds the question, a text representation of the database
  and the benchmark's evidence if there is any (BIRD's evidence). One
  prompt format is shared by training, sampling and evaluation.
- The model `π_θ` is a frozen pretrained model plus a LoRA adapter θ;
  only θ is trained and sent by clients.
- exec(y, d) is the result of query y on d; `ŷ_θ(x)` is the decoded
  output. EX(y, y*; d) is 1 when the SQL extracted from y returns the
  same result as the gold SQL under the benchmark's comparison rule, and
  0 otherwise. Goal: `θ⋆ = argmax_θ E[EX(ŷ_θ(x), y⋆; d)]`, the
  expectation over the distribution `D_new` of databases not used in
  training (Eq. 1).
- The same comparison, applied at a client on its database, gives a
  sample label 1 (correct) or 0 (incorrect).
- Decoding and EX are discrete, so training uses a differentiable loss.
  The objective of round t is `F^t(θ) = sum_k p_k^t L_k^t(θ)` with
  normalized weights (Eq. 2). In a warm-up round, `L_k^t` is the NLL of
  gold SQL normalized by token length and `p_k^t = n_k / sum_j n_j`. In a
  preference round, `L_k^t` is a DPO term plus an NLL term on the pairs
  `P_k^t` built from samples of the global model at the start of the
  round, which is also the reference model, and
  `p_k^t = |P_k^t| / sum_j |P_j^t|`.

The notation table is in `TERMS.md`.

## 3. Research questions (4.1)

Research problem (the advisor's words, without the phrase "and execution
environments"): "How can multiple clients collaboratively improve a
shared Text-to-SQL model by exploiting locally generated SQL execution
feedback and preference optimization, while preserving database privacy
and addressing heterogeneous schemas and data distributions?" The paper
states it at the end of the gap part of Section 1.

Four RQs of the advisor, in his order; RQ1 and RQ4 in his exact words.
RQ2 drops "handling"; RQ3 asks for the overhead of the framework
instead of the reduction through LoRA (owner, 2026-12-11; section 7).
The paper answers each question as it is asked; when the evidence does not yet answer one, the
missing evidence is named and run, and the question is not rewritten.
These four topics are the kinds of question that 30 federated papers of
the same kind answer most often: better than the federated baselines,
with centralized and local training as anchors; heterogeneity; the cost
of the framework; the contribution of each component (`LAB_LOG.md`,
2026-12-11; `research_notes/Federated papers cơ chế tương tự/`).

| RQ | Question | Answered in | Claims | Still pending |
|---|---|---|---|---|
| RQ1 | Does execution-guided preference optimization improve Text-to-SQL generation performance compared with conventional federated SFT? | 4.6.1; Table 2, Fig. 3, Table 3 | A1 to A6, C1, D1, D2, D4 | R12, R13, R17 |
| RQ2 | How effective is the proposed framework when clients hold heterogeneous, non-IID database distributions? | 4.6.2; Table 4, 5, 6 | D3, D6, A7, C6, D5 | R14, R16 |
| RQ3 | What communication and computational overhead does LoRA-based federated preference optimization incur? | 4.6.3; Table 7, Fig. 4 | E1, E2, E3 | none |
| RQ4 | What are the contributions of client-side execution feedback, preference construction, and federated aggregation to the overall performance? | 4.7; Table 8 | B9, B11, B4, B1, B3, B10, B5, B7, B6 | R6, R15 |

New claims of this rewrite (D6, E3, B11) and claims whose scope
changes (D5, B6, E1, now stated in the paper) go into `CLAIMS.md` before
writing (section 6).

## 4. Line of argument

Each section has three parts.

- Goal: what the reader understands after the section.
- The steps the reader goes through, one line per step with an id: what
  the reader understands after that step, then what it uses (float,
  claim, citation key). Numbers are written here to show which step
  carries which number; in the paper numbers go through macros.
- Must keep: structural requirements, claims and their limits (pointing
  to `CLAIMS.md` and the files in `checks/`, not copied), required
  numbers or figures.

The writer's editorial rights, shared by all sections:

- Merge or split paragraphs, move minor details and write own transition
  sentences. One paragraph can do two steps; one step can need two
  paragraphs.
- To change a goal, change the point of a step or widen a claim, propose
  it here before writing.

Where each point is stated. A point the paper needs in several sections
has one place where it is stated in full; the other places use only one
clause.

| Point | Stated in full in | Other places |
|---|---|---|
| Federated SFT does not execute gold SQL, the model generates no query during training | 1.3, Fig. 1 (a) | abstract (one clause) |
| Research problem | 1.5 | abstract (setting and gap); 5.1 |
| Upload of one LoRA adapter and one count, the same as FedAvg SFT | 3.8.2 (design), 4.6.3.1 (measured size) | abstract; 1.6; contribution 3; 5.1 |
| The round's global model is the shared source of samples and reference | 3.4.1 (sample), 3.7.1 (reference) | abstract; 1.6; contribution 3; 2.5.1 and Table 1; 3.2.1 |
| Warm-up gives more questions a correct sample | 3.3.2, with numbers | 1.6; 4.8.3 |
| What FedDPO is | 2.4.4 (as published), 4.4.2 (as run here) | 1.5; 4.6.1.2 (fixed pairs with execution labels) |
| Execution errors drop by about half | 4.6.1.4, execution error column of Table 2 | abstract; contribution 4; 5.1; 4.8.1 interprets |
| Method above centralized SFT | 4.6.1.2, with numbers | abstract |
| Client heterogeneity of the setting | 1.4 (challenge), 4.2.2 (partition) | 4.6.2 (results); contribution 4 |
| Client updates point the same way in the first preference round | 4.6.2.4, Table 6 | 4.8.2 interprets |
| What earlier studies measured about non-IID data when training starts from a pretrained model | 2.3.4 | nowhere else (4.6.2 states this paper's numbers, without a citation) |
| Databases without rows give no pairs | 3.5.3 | 3.6.1 (qualifying condition) |
| What TS checks | 4.5.1 | 4.6.1.5; 4.7.2; 4.8.3 |
| Test of the main comparisons | 4.5.2 (how tested) | 4.6.1.1, 4.6.1.2, 4.6.1.5 (results, in words) |
| Fifth round of FedAvg SFT | 4.4.1 | 4.6.1.3 and Fig. 3 (EX); 4.6.3.3 and Fig. 4 (cost) |
| Method compared with preference rounds at one site | 4.7.3, Table 8 | 4.8.2 (one clause) |
| Extra computation of the preference round | 3.8.2 (what work), 4.6.3.2 (measured) | 5.2 (one clause in the limitations) |
| Limitations and extensions | 5.2, 5.3 | nowhere else |
| The example of Fig. 1 | 1.3 | 3.4.1, 3.5.1, 3.6.1 point to the figure |

### Abstract (one paragraph, page 1, no citation)

Goal: in one paragraph, the reader knows the problem, the approach and
the paper's answer on four axes: accuracy, client heterogeneity,
communication, computation.

1. Setting: organizations that cannot share databases or annotated
   questions still train one small Text-to-SQL model together by
   federated fine-tuning.
2. Gap: federated SFT trains on gold SQL (defined at first mention)
   without using execution results; each client's databases are one more
   source of supervision, because the client can check whether the
   model's queries return the gold result.
3. Method: FedExec-SQL. After warm-up rounds of FedAvg SFT, in each
   preference round a client samples queries from the broadcast global
   model, executes them locally, pairs correct with incorrect samples of
   the same question and trains with DPO with the broadcast model as the
   shared reference, plus a term that raises the likelihood of correct
   samples; the server averages the LoRA adapters.
4. Accuracy results: after 4 rounds with Qwen2.5-Coder-1.5B-Instruct, the
   EX gain over FedAvg SFT is 5.02 points on BIRD dev (mean of 3 training
   seeds) and 3.49 on Spider test; execution errors drop by about half on
   both benchmarks; EX is above centralized SFT on pooled data. Uses: A1,
   C1, A5.
5. Federated-setting results: the gain holds across client partitions
   and client counts; each client uploads one LoRA adapter, a small
   fraction of the full model, the same upload as FedAvg SFT. Uses: D3,
   E1.

Must keep:

- One paragraph, no citation, 200 to 400 words (CMC); each abbreviation
  spelled out at first use.
- The two gain numbers (5.02 mean of three seeds, 3.49) and "about half"
  in words; no other result numbers.
- Do not write that the method reduces computation compared with FedAvg
  SFT.

### 1 Introduction (2 pages, with Fig. 1)

Goal: the reader follows the advisor's order exactly: background and
motivation, research challenges, research gaps ending with the research
problem, objectives, contributions; and understands that each client's
databases can check model-generated SQL, a source of supervision that
federated SFT does not use.

- 1.1 Background: Text-to-SQL and small language models. Text-to-SQL lets
  users query databases in natural language; fine-tuned open models are
  available, and models of 0.5 to 1.5 billion parameters run on one
  organization's hardware but still need training for the task. Uses:
  `li2024codes`, `li2025omnisql`, `sheng2025slmsql`.
- 1.2 Background: privacy and federated learning. Centralized training
  requires pooling questions, gold SQL and databases, which organizations
  such as hospitals or banks cannot share; and each organization has few
  annotated questions. Federated learning lets organizations train one
  shared model by exchanging model updates while data stays local;
  "federated Text-to-SQL" is defined once here. Uses:
  `mcmahan2017fedavg`.
- 1.3 Background: limits of SFT, with Fig. 1. Federated SFT minimizes the
  NLL of gold SQL; the model generates no query during training and gold
  SQL is not executed, so no execution result enters the loss. Two facts:
  pooling gold SQL for centralized SFT adds under one EX point over
  FedAvg SFT; after 4 rounds of FedAvg SFT, 268 of 1,534 BIRD dev
  predictions still fail to run. The example of Fig. 1 on a BIRD train
  question: a sample runs without error but returns a result different
  from the gold SQL, and the client detects this by comparing the two
  results on its own database. Uses: Fig. 1, `li2023bird`,
  `yu2018spider`; A5, C1.
- 1.4 Research challenges, one paragraph, four points in the advisor's
  order. Data privacy: schemas, questions and execution results can be
  sensitive, so they do not leave the client. Execution-based
  supervision: a generated query can be syntactically correct but
  semantically wrong, and only execution on the database can tell them
  apart. Client heterogeneity: each client has its own schemas, SQL
  workload and question distribution. Federated preference optimization:
  preference learning has to run across many clients without pooling
  preference datasets or execution records.
- 1.5 Research gaps, ending with the research problem. The advisor's
  three gaps, one sentence each, tied to its line of research:
  centralized preference optimization needs training data and pairs at
  one site; existing federated learning averages SFT updates and does not
  use execution feedback at clients; execution-guided approaches to
  Text-to-SQL do not yet handle preference learning that keeps data local
  across heterogeneous clients. FedDPO is stated as training on an
  existing preference dataset with a fixed reference model. The
  paragraph ends with the research problem (section 3). Uses:
  `ni2023lever`, `papicchio2025think2sql`, `yao2026arctic`,
  `zhai2025excot`, `tao2024codelutra`, `rafailov2023dpo`,
  `zhang2023fl4sp`, `ye2024openfedllm`.
- 1.6 Research objectives and FedExec-SQL. The advisor's five objectives
  written as prose, each followed by how FedExec-SQL meets it: a federated
  framework that keeps databases at clients; clients generate pairs from
  their own execution feedback (samples from the broadcast global model,
  labeled against the gold result); a small language model optimized by
  local preference learning (DPO term on pairs and NLL term on correct
  samples, credited by citation), after FedAvg SFT warm-up because a
  question needs a correct sample before it has a pair; the global model
  improves under non-IID client distributions; communication and the
  number of parameters a client has to train are reduced through
  parameter-efficient fine-tuning (a client trains and sends only one
  LoRA adapter). Uses: `tao2024codelutra`,
  `pang2024irpo`, `hu2022lora`.
- 1.7 Contributions. Four bullets with bold labels, following the
  advisor's four contributions, no pointer to sections:
  1. Federated Text-to-SQL framework: clients jointly optimize one model
     without sharing databases or execution records; "to our knowledge",
     the first federated Text-to-SQL method that uses execution at
     clients as a source of supervision.
  2. Execution-based preference construction: clients generate preferred
     and rejected candidates themselves from local execution feedback,
     with no existing preference dataset needed.
  3. Federated preference optimization: local DPO combined with server
     aggregation; a federated schedule that opens with warm-up and then
     refreshes pairs and reference in each communication round, with the
     broadcast model as the shared source of samples and reference for
     all clients, upload the same as FedAvg SFT.
  4. Comprehensive evaluation on four axes: accuracy (exactly two
     numbers: 5.02 on BIRD dev, mean of 3 training seeds, and 3.49 on
     Spider test; execution errors cut to about half, in words),
     robustness to client heterogeneity, communication efficiency,
     computational cost. Uses: A1, C1, D3, E1, E2.
- 1.8 Roadmap. The remaining sections in order, one sentence.

Must keep:

- The advisor's order: background, challenges, gaps, objectives,
  contributions; written as prose, not as lists (except contributions).
  Gaps come before objectives; the research problem is the last sentence
  of 1.5.
- "First" only in contribution 1, with "to our knowledge", within the
  scope of federated Text-to-SQL (limit 5 of `CLAIMS.md`).
- Numbers of the section: 268 of 1,534 and "under one point" in 1.3;
  exactly two numbers in contribution 4; "about half" in words. No cost
  or ablation numbers.
- Client heterogeneity is a challenge of the setting that RQ2 measures;
  the paper claims no separate mechanism that handles it and does not
  write that the method overcomes non-IID.
- The fifth objective is about parameter-efficient fine-tuning: the
  reduction in communication and in the number of trained parameters;
  no sentence writes that LoRA reduces training time or memory, or that
  the method reduces computation compared with FedAvg SFT (section 7).
- No gap about naive aggregation (section 7).
- CodeLutra is cited (by number) only in 1.5 and in the DPO term plus NLL
  term clause of 1.6; no sentence calls a prior paper "closest", or
  writes "as in", "follows", "builds on" about it.
- The sentence on federated SFT says the model generates no query during
  training and gold SQL is not executed; do not write that no query is
  executed (the Spider prompt reads three sample rows per table,
  `checks/01_checks.md`, section 1).
- Fig. 1 caption: N = 10 samples, 8 correct (7 of them are SQL 1, the
  remaining correct sample is a different query, not drawn in the
  figure), 1 incorrect result (SQL 2), 1 execution error (SQL 3); SQL 1
  is the correct sample in both of the M = 2 pairs.

### 2 Related Work (2 pages, with Table 1)

Goal: the reader sees four lines of work in the advisor's order
(Text-to-SQL, execution-guided learning, federated learning for language
models, preference optimization), what each does and assumes, and where
FedExec-SQL sits in Table 1.

- 2.0 Lead paragraph. Four lines of work relate to clients training one
  Text-to-SQL model together with execution feedback; preference
  optimization joins them by turning assessments of the model's outputs
  into training pairs.
- 2.1.1 From neural parsers to pretrained models. Spider and BIRD
  evaluate parsers on databases unseen in training; schema linking
  connects words in the question with tables and columns of an unseen
  schema; RAT-SQL (relation-aware self-attention encodes question and
  schema together) and RESDSQL (pretrained model, separates schema
  linking from generating the SQL skeleton). Uses: `yu2018spider`,
  `li2023bird`, `wang2020ratsql`, `li2023resdsql`.
- 2.1.2 LLMs and small language models. One sentence on methods that
  prompt large LLMs for Text-to-SQL (the advisor's point); CodeS and
  OmniSQL fine-tune open language models; SLM-SQL adapts small language
  models with reinforcement learning with an execution reward. Closing
  point: these methods assume questions, gold SQL and databases at one
  site. Uses: `pourreza2023dinsql`, `gao2024dailsql`, `li2024codes`,
  `li2025omnisql`, `sheng2025slmsql`.
- 2.2.1 Execution at inference. Execution-guided decoding and
  self-correction use execution results to discard or fix candidates (the
  advisor's point); verifiers or outcome reward models trained on
  execution labels rerank candidates; in these approaches the generator
  does not change. Uses: `wang2018egd`, `chen2024selfdebug`,
  `ni2023lever`, `tritto2026gradesql`.
- 2.2.2 Execution supervises the generator. GRPO-based methods combine an
  execution reward with terms on format, syntax or partial credit;
  ExeSQL combines iterative generation, execution-based filtering and
  preference training for SQL dialects beyond SQLite. Closing point, also
  the limit of centralized training: training at one site that has the
  databases used to execute. Uses: `papicchio2025think2sql`,
  `yao2026arctic`, `pourreza2025reasoningsql`, `zhang2025exesql`.
- 2.3.1 FedAvg and non-IID. FedAvg weights updates by the number of
  training examples; client data is not IID; Dirichlet partitions create
  label skew to study heterogeneity; FedProx (proximal penalty) and FedCO
  (label skew in image classification under Dirichlet partitions). Uses:
  `mcmahan2017fedavg`, `li2022niidbench`, `li2020fedprox`, `wu2026fedco`.
- 2.3.2 Federated fine-tuning with PEFT and LoRA. How many parameters
  clients need to update and exchange; OpenFedLLM uses LoRA so clients
  train and exchange only adapters; LESFT uses LoRA in a split federated
  architecture for small Qwen2.5 models; the opening sentence cites a
  survey on federated learning with LLMs. Uses: `hu2022lora`,
  `ye2024openfedllm`, `huang2026lesft`, `jiang2026fedllmsurvey`.
- 2.3.3 Federated Text-to-SQL. Zhang et al.: eight single-domain datasets
  for eight clients, fine-tune T5-base on local gold SQL, FedAvg, FedOPT
  and FedProx with loss-reduction reweighting, evaluated by exact string
  match. Uses: `zhang2023fl4sp`.
- 2.3.4 Non-IID data when training starts from a pretrained model. The
  reader learns what earlier studies measured about the effect of
  non-IID client data when federated training starts from a pretrained
  model. Nguyen et al.: pretrained initialization narrows the gap
  between IID and non-IID client data (image classification and
  next-word language modeling). Weller et al.: with pretrained
  multilingual models, a partition with one language per client changes
  the result little. Luo et al.: in federated fine-tuning of code LLMs
  for program repair, heterogeneous client code has a negligible effect
  compared with IID. FedAgent: reinforcement learning of LLM agents
  keeps its level when clients differ in their task distribution, and
  degrades when the clients' environments respond differently. Each
  finding is stated with its task; the paragraph only describes and
  says nothing about the setup or the results of this paper. Uses:
  `nguyen2023where`, `weller2022pretrained`, `luo2026fedrepair`,
  `chen2026fedagent`; fact rows AW, AX, AY, AH.
- 2.4.1 RLHF and DPO. One sentence on RLHF (the advisor's point); DPO
  learns from preferred and dispreferred responses with a reference
  model, with no reward model needed. Uses: `ouyang2022instructgpt`,
  `rafailov2023dpo`.
- 2.4.2 Building and refreshing pairs. The pair set can be updated as the
  model changes: Lanchantin et al. (regenerate pairs periodically or
  continuously from the current model); iterative reasoning preference
  optimization (new samples each iteration, pairs by correctness of the
  final answer, reference is the previous iteration's model,
  length-normalized NLL term on preferred responses). Uses:
  `lanchantin2025bridging`, `pang2024irpo`.
- 2.4.3 Preferences from execution, at one site. PLUM (sampled code run
  on generated tests); CodeLutra (iterative sampling from the current
  model, execution labels, DPO term plus a likelihood term on correct
  outputs); the later rounds of ExCoT (Text-to-SQL outputs sampled from
  the model, checked by execution); Liu et al. (pairs built once from the
  SFT model, plain DPO). Closing point: data and the means to execute
  outputs at one site. Uses: `zhang2024plum`, `tao2024codelutra`,
  `zhai2025excot`, `liu2025cotdpo`.
- 2.4.4 Federated preference optimization, two paragraphs. Paragraph
  one: FedDPO of OpenFedLLM (existing pairs at clients, fixed reference,
  DPO loss only); personalized versions (fixed preference datasets,
  client-specific heads or LoRA adapters); FedBiscuit (the federated part
  learns to choose between responses by human preference, the server
  trains DPO on pairs generated once). Paragraph two: federated methods
  for verifiable tasks: PubSwap and Fed-GRPO (correctness reward, GRPO),
  FedAgent (rollouts of the current policy in client environments, GRPO
  or PPO), Fed-SE (successful trajectories as maximum likelihood targets,
  averaged LoRA adapters). Closing point: these tasks are outside
  Text-to-SQL. Uses: `ye2024openfedllm`, `zhu2026fedpdpo`,
  `jiang2026pfeddpo`, `wu2025fedbiscuit`, `nayak2026pubswap`,
  `guo2026fedgrpo`, `chen2026fedagent`, `chen2025fedse`.
- 2.5.1 Research positioning, with Table 1. Following the advisor's
  positioning paragraph: FedExec-SQL differs from existing federated
  Text-to-SQL methods in using SQL execution at clients as a source of
  preference supervision, so clients improve SQL generation by local
  preference optimization while still taking part in federated training.
  Among the federated methods of Table 1, only FedExec-SQL trains a shared
  Text-to-SQL model on execution labels computed at clients; each
  preference round uses the global model the server broadcasts to rebuild
  the pairs of all clients and as the shared reference. Table 1 has six
  rows (Zhang et al., FedDPO, PubSwap, Fed-GRPO, Fed-SE, FedExec-SQL) and
  five columns: task, client supervision, preference pair, objective,
  reference model. Uses: Table 1; `checks/02_related_table1_rows.md`;
  limit 5.

Must keep:

- The names of the five subsections are the advisor's. The points the
  advisor lists that the earlier text did not have (LLM-based methods,
  execution-guided decoding, self-correction, RLHF) go in with one
  sentence each, once there is a fact row.
- CodeLutra is described once, in 2.4.3, with one neutral sentence among
  PLUM, ExCoT and Liu et al. Table 1 has only federated methods.
- Each sentence about a paper has a fact row (`checks/02_related_rows.md`,
  `checks/02_related_table1_rows.md`); no word that ranks a prior paper
  against the method.
- 2.5 does not repeat the "first" claim (contribution 1 holds it).

### 3 Methodology (5.5 pages, with Fig. 2 and Algorithm 1, Eq. 1 to 12)

Goal: the reader has the problem and notation, then follows the framework
through the advisor's nine steps exactly, from initialization to the full
algorithm; each piece of background (LoRA, FedAvg, DPO) is defined at the
step that uses it, enough to reproduce without opening another document.

- 3.0 Lead paragraph. Clients use local databases to turn queries
  generated by the shared model into supervision, train locally and send
  the server an adapter update.
- 3.1.1 Setting. K clients, D_k of n_k triples (q, d, y*) with gold SQL;
  a client can hold several databases; all training data stays; prompt x
  holds the question, a text representation of the database and the
  benchmark's evidence; one prompt format for training, sampling and
  evaluation; `π_θ` is a frozen pretrained model plus a LoRA adapter θ.
- 3.1.2 Correctness and goal. exec(y, d) and `ŷ_θ(x)`; EX(y, y*; d)
  under the benchmark's comparison rule; `θ⋆` maximizes expected EX on
  databases not used in training (Eq. 1); the same comparison gives each
  client a sample label 1 or 0 on its database.
- 3.1.3 Objective of the round. Decoding and EX are discrete, so training
  uses a differentiable loss; `F^t(θ)` is the weighted mean with weights
  `p_k^t` of the client losses `L_k^t` (Eq. 2); the two kinds of round
  differ in `L_k^t` and `p_k^t`.
- 3.2.1 Overall architecture, with Fig. 2. The server holds the global
  adapter and broadcasts it at the start of each round; clients hold data
  and databases. The first T_w rounds are warm-up; later rounds are
  preference rounds with four steps at the client (sample, execute, pair,
  train) and then aggregation at the server. Defaults T = 4, T_w = 2, 1
  local epoch per round, N = 10, M = 2. Sampling and execution happen at
  the start of the round, so the client trains on a fixed pair set
  without accessing the databases again. Uses: Fig. 2.
- 3.3.1 Initialization with LoRA. LoRA adds low-rank matrices to chosen
  linear layers, pretrained weights frozen; all clients start from the
  same initial adapter; the adapter is the only part trained and
  exchanged. Uses: `hu2022lora`.
- 3.3.2 Warm-up rounds. A question needs at least one correct sample
  before it has a pair, so the first T_w rounds run FedAvg SFT: clients
  minimize the NLL of gold SQL normalized by token length (Eq. 3), the
  server averages by the rule of 3.8. Numbers: samples for all 9,428 BIRD
  train questions at five clients; among questions with at least one
  labeled sample, 4,035 have no correct sample with the pretrained model,
  2,698 after 2 warm-up rounds. Uses: `mcmahan2017fedavg`; B5.
- 3.4.1 Client-side SQL generation. Samples from the round's global model
  expose the errors it makes at the start of that round (Fig. 1); for
  each question the client draws N outputs at temperature 1, at most 256
  new tokens, keeping repeated outputs in the multiset Y(x) (Eq. 4).
  Uses: Fig. 1.
- 3.5.1 Execution and feedback. The gold result is the target of
  comparison; for samples not truncated, the client extracts the SQL and
  executes it on d opened read-only; a sample is correct when the two
  results match under the benchmark's EX rule; execution error when SQL
  extraction fails, the query does not run or times out; execution errors
  and incorrect results both get the incorrect label (Fig. 1). Uses: Fig.
  1.
- 3.5.2 Samples without a label. Truncated samples are not labeled; if
  the gold SQL does not run or times out, no sample of that question is
  labeled; label c(y) splits samples into two multisets `Y+(x)` and
  `Y−(x)` (Eq. 5, 6).
- 3.5.3 Databases without rows. Some Spider train databases have a schema
  but no rows; different queries can return the same empty result, so
  questions on these databases do not enter pairing.
- 3.6.1 Pair construction. A question qualifies when its database has
  rows and its samples carry both labels; the client draws M samples
  uniformly from each multiset, with replacement only when the multiset
  has fewer than M samples, then pairs them in draw order (Fig. 1); M
  pairs per question give every question equal weight in a local epoch;
  a question with no pair enters no loss term in that round; notation
  `Q_k^t` and `P_k^t`, `|P_k^t| = M |Q_k^t|` (Eq. 7, 8). Uses: Fig. 1.
- 3.6.2 Rebuilding pairs each round. In each preference round the client
  samples every question again from `π_{θ^{t−1}}`; as the global model
  changes, questions that gave no pair in the previous round can qualify,
  with no extra communication.
- 3.7.1 DPO with a shared reference. DPO compares the relative likelihood
  of the preferred output y+ and the rejected output y− under `π_θ` with
  that under `π_ref`, with scale β and sigmoid σ (Eq. 9). The global
  model is the shared point of comparison of all clients: the client
  starts from `θ^{t−1}` and freezes `π_ref = π_{θ^{t−1}}` for round t.
  Uses: `rafailov2023dpo`.
- 3.7.2 Local objective. The objective is the DPO loss (preference term)
  plus an NLL term on correct samples (credited by citation); the loss of
  each pair uses the sequence log-probability summed over tokens and is
  averaged over the round's pairs (Eq. 10, 11); the second term is λ
  times the NLL of Eq. 3 with y+ in place of y*, normalized by |y+|;
  β = 0.1, λ = 1; the preference term is computed on both full outputs,
  while the execution label comes from the extracted SQL. Uses:
  `tao2024codelutra`, `pang2024irpo`.
- 3.7.3 What the two terms do. The preference term uses y− so the model
  prefers correct samples over samples with an execution error or an
  incorrect result; because it depends on the difference of two
  log-ratios, the loss can fall even when the likelihood of y+ falls; the
  NLL term pushes the likelihood of y+ up directly.
- 3.8.1 Aggregation. A client sends `θ_k^t` and one count; the server
  averages the adapters with weights `p_k^t` (Eq. 12): the number of
  questions n_k in warm-up, the number of pairs `|P_k^t|` in preference
  rounds; a client with no pair sends no update and has `p_k^t = 0`.
  Uses: `mcmahan2017fedavg`.
- 3.8.2 What is exchanged, what stays. Each client with an update sends
  one adapter and one count, the same update size as FedAvg SFT;
  questions, databases, gold SQL, samples, execution results, labels and
  pairs stay at the client; a preference round adds local work: generate
  N n_k samples, execute SQL to label, then 1 epoch of training on
  `P_k^t`. Uses: E1, E2.
- 3.9.1 Training algorithm, with Algorithm 1. The whole procedure in one
  algorithm: initialization, T_w warm-up rounds, then preference rounds
  with the steps of 3.4 to 3.8; the text walks through the algorithm in
  one short paragraph, without repeating the definitions. Uses:
  Algorithm 1.

Must keep:

- The names of the nine subsections are the advisor's. The section has no
  separate "Preliminaries" part: LoRA in 3.3.1, FedAvg SFT in 3.3.2, DPO
  in 3.7.1, the averaging rule in 3.8.1, each defined once.
- Each step in order: what it does, why, then the equation. The example
  of Fig. 1 is told in 1.3; 3.4 to 3.6 point to the figure.
- The four numbered steps on Fig. 2 (Sample, Execute, Pair, Train) match
  3.4 to 3.7.
- CodeLutra is cited only at the objective (3.7.2), together with
  `pang2024irpo`.
- What belongs to the paper is the federated design: the communication
  round is the unit of refresh, the broadcast global model is the shared
  source of samples and reference. No sentence presents refreshing pairs
  from the current model, by itself, as new (`CLAIMS.md`, section 2;
  `checks/01_checks.md`, section 3).
- Do not write that the prompt "has only the schema" (the Spider prompt
  has three sample rows per table, `checks/01_checks.md`, section 1).
  Notation follows `TERMS.md` (q is the question, x is the prompt). Code
  words ("execution reuse", "the labeler") do not appear.
- 12 numbered equations: Eq. 1 goal, Eq. 2 round objective, Eq. 3 SFT,
  Eq. 4 sample, Eq. 5 and 6 label, Eq. 7 and 8 pair, Eq. 9 DPO, Eq. 10
  and 11 local objective, Eq. 12 aggregation.
- Extra computation of the preference round: what work in 3.8.2, the
  measured numbers in 4.6.3.

### 4 Experimental Setup and Results (7.5 pages, Table 2 to 8, Fig. 3 and 4)

Goal: the reader knows the four RQs, a setup sufficient to reproduce,
then gets the answer to each RQ in words, readable without opening the
tables; the tables carry the numbers. 4.6 answers RQ1 to RQ3, 4.7
answers RQ4, 4.8 interprets.

- 4.0 Lead paragraph. Compare the federated methods on BIRD and Spider at
  the same number of communication rounds; results after T = 4 rounds
  unless a comparison states another round.
- 4.1.1 Research questions. The advisor's four RQs, worded as in the table of section 3, as a list
  (table in section 3 of this file); each RQ comes with a clause saying
  what measures it.
- 4.2.1 Datasets. BIRD for all baselines, partitions and ablations;
  Spider for base models and extra evaluation sets; the number of
  questions and databases of BIRD train and Spider train; BIRD dev (1,534
  questions) because the BIRD test set is not public; Spider test (2,147
  questions); train and evaluation databases are disjoint. Models trained
  on Spider train are also evaluated on Spider dev (1,034) and two
  variants: Spider-Syn (schema-related words replaced by hand-picked
  synonyms, 1,034) and Spider-Realistic (explicit column names removed
  from questions, 508). Uses: `li2023bird`, `yu2018spider`,
  `gan2021spidersyn`, `deng2021realistic`.
- 4.2.2 Federated partition. Each database with all its questions sits
  at one client, so client schemas are disjoint in every partition,
  including IID; each question of the two train sets is rated easy,
  medium, hard or extra-hard by the criteria of the Spider script (BIRD
  parsed with sqlglot); databases fall into four tiers by their share of
  hard and extra-hard questions; following NIID-Bench, the tier is the
  partition label and a client's share of databases in each tier is drawn
  from a Dirichlet; smaller α gives more different difficulty across
  clients. Main non-IID partition α = 0.1, 5 clients for each train set;
  for RQ2, BIRD train also has α = 0.5 with 5, 10 or 20 clients, and an
  IID partition that splits databases evenly at random; all clients take
  part in every round, except in one partial-participation setup on the
  10-client partition, where 5 clients are drawn at random in each round.
  Uses: `li2022niidbench`.
- 4.3.1 Model and prompt. Main model Qwen2.5-Coder-1.5B-Instruct; for RQ1
  also Qwen2.5-Coder-0.5B-Instruct and DeepSeek-Coder-1.3B-Instruct
  (another family); the prompt presents the schema as `CREATE TABLE`,
  plus the question's evidence (BIRD) or three sample rows per table
  (Spider); it is the evaluation prompt of Qwen2.5-Coder, adapted from
  the format of Chang and Fosler-Lussier. Uses: `hui2024qwen25coder`,
  `guo2024deepseekcoder`, `chang2023prompt`.
- 4.3.2 Training. LoRA rank 16, alpha 32, on attention and feed-forward
  modules (q, k, v, o, gate, up, down projection); the server averages
  the two LoRA factors separately; dropout 0.05 in SFT rounds and 0 in
  preference rounds; sequence limit 7,168 tokens for the main model.
  AdamW; learning rate 0.0002 for SFT (including local and centralized
  SFT) and 5e-05 in preference rounds; SFT 16 examples per update, weight
  decay 0.01, cosine schedule, learning-rate warm-up 0.03 of the updates;
  preference rounds 16 pairs per update, weight decay 0.0001, cosine
  schedule, warm-up 0.1 of the updates. Uses: `loshchilov2019adamw`.
- 4.3.3 Evaluation, seeds, hardware and software. Greedy decoding, at
  most 256 new tokens, no repetition penalty; training seed 0 by default,
  FedAvg SFT and the method add seeds 1 and 2 for the main comparison on
  BIRD dev; seed 42 for the client partitions. Clients run one after
  another on one GPU (NVIDIA RTX A5000, 24 GB), labeling uses 16 CPU
  threads; vLLM for sampling and evaluation; Python, PyTorch,
  Transformers and PEFT with versions; the repository in the Availability
  statement holds the code, the prompt with its chat template, the client
  partitions and the training and evaluation settings. Uses:
  `kwon2023vllm`.
- 4.4.1 SFT baselines. Same base model, LoRA configuration, prompt and
  evaluation decoding as the method. No training; Local SFT (one
  adapter per client, 3 epochs); Centralized SFT (pooled data, 3 epochs);
  FedAvg SFT, the conventional federated SFT of RQ1, trains T rounds and
  shares the first T_w rounds with the method, plus a fifth round on both
  benchmarks; FedProx SFT on the main non-IID partition of both train
  sets, μ = 0.01 from the OpenFedLLM implementation. Uses: `mcmahan2017fedavg`,
  `zhang2023fl4sp`, `li2020fedprox`, `ye2024openfedllm`.
- 4.4.2 FedDPO. The OpenFedLLM scheme: fixed pairs, fixed reference, DPO
  loss only. Clients have no preference dataset, so FedDPO receives the
  pairs of the method's first preference round: the two methods share
  the warm-up model, samples, execution labels and M in round T_w + 1,
  and in that round differ only in the NLL term; after that FedDPO keeps
  those pairs and that round's global model as reference; uses the
  preference-round settings, T rounds in total including warm-up. Uses:
  A6.
- 4.4.3 The method at one site. A reference row, not a baseline:
  centralized SFT for 2 epochs on pooled data, then two preference rounds
  on pooled data, with the settings of the method; it tells what the
  federation costs the whole method.
- 4.5.1 Accuracy. EX on greedy predictions, time limit 30 s on BIRD
  (query and gold SQL together) and 60 s on Spider (per query); a
  prediction is an execution error when it does not run by the criteria
  of 3.5 or is truncated at the evaluation token limit; difficulty levels
  by the labels of BIRD dev and the Spider script. TS, because a wrong
  query can match the gold result on one database; TS requires results to
  match across variants of the database content; Spider dev, Spider-Syn
  and Spider-Realistic share the databases of Spider dev, so all three
  use the official test suite of Spider dev. Uses: `zhong2020testsuite`.
- 4.5.2 Tests. Pair the outcomes of two methods on the same questions,
  two-sided exact McNemar test for each main comparison, Holm correction
  across the tested comparisons. Uses: `mcnemar1947note`,
  `holm1979simple`.
- 4.5.3 Cost. Communication: bytes one client uploads per round.
  Computation: GPU time of sampling and training, labeling time on CPU,
  peak VRAM during training.

RQ1 (4.6.1). Does execution-guided preference optimization improve
Text-to-SQL generation performance compared with conventional federated
SFT?

- 4.6.1.1 The answer, with Table 2. Yes. At seed 0 the method is above
  FedAvg SFT by 6.19 EX points on BIRD dev and 3.49 on Spider test, at
  every difficulty level; three training seeds on BIRD dev: mean EX from
  43.63 to 48.65, mean gain 5.02, from 4.18 to 6.19, standard deviation
  1.04 (FedAvg SFT) and 0.25 (method); the gain is significant at the
  0.05 level on both benchmarks and at each seed (exact McNemar, Holm).
  Uses: Table 2; A1, A3.
- 4.6.1.2 The remaining baselines of Table 2. FedProx SFT is close to
  FedAvg SFT on BIRD dev and the method is above both; against FedDPO
  (fixed pairs of the first preference round) the method is higher by
  3.26 and 4.89; centralized SFT on pooled data adds under one point over
  FedAvg SFT and the method is above it by 5.47 and 3.17 (a comparison of
  two models, not of two sources of supervision); these gains are
  significant. On Spider test, the FedProx SFT row and the local SFT row
  wait on R12 and R13 (`??`); once they are in, the sentence on FedProx
  SFT and local SFT is stated for both benchmarks. The row of the method
  at one site (4.4.3) waits on R17 (`??`) on both benchmarks; the step
  states the distance between the federated method and that row with the
  measured values. Uses: Table 2; A5, A6.
- 4.6.1.3 By round, with Fig. 3. From the same warm-up adapter, one
  preference round raises EX more than one more SFT round (BIRD dev 3.52
  versus 0.98); FedAvg SFT gains nothing more after round 3 and at round
  5 is still below the method after 4 rounds on both benchmarks; the gain
  does not come from training longer. Uses: Fig. 3; A2, A4.
- 4.6.1.4 Execution errors, with the execution error column of Table 2.
  About half: 268 down to 128 (BIRD dev), 173 down to 84 (Spider test);
  stated as an observation. Uses: Table 2; C1.
- 4.6.1.5 Other base models and evaluation sets, with Table 3. The gain
  on Spider test holds with two other base models: 2.10 with
  Qwen2.5-Coder-0.5B-Instruct, 5.40 with DeepSeek-Coder-1.3B-Instruct;
  both significant. The gain holds on Spider dev and the two variants,
  under both EX and TS; smallest on Spider dev (2.51 EX, 2.42 TS),
  largest on Spider-Syn (3.87 EX, 3.67 TS). Uses: Table 3; D1, D2, D4.

RQ2 (4.6.2). How effective is the proposed framework when clients
hold heterogeneous, non-IID database distributions?

- 4.6.2.1 Across partitions, with Table 4. The method is above FedAvg SFT
  on all four BIRD train partitions (IID; α = 0.5 with 5 and 10 clients;
  α = 0.1 with 5 clients), by 4.57 to 6.19 EX points on BIRD dev, and
  above centralized SFT in every partition. Table 4 gains two rows that
  are waiting (`??`): α = 0.5 with 20 clients (R16) and the 10-client
  partition with 5 clients per round (R14); the number of setups and the
  range of the gain in this sentence are updated when the numbers are in.
  Uses: Table 4; D3.
- 4.6.2.2 Skew, client count and participation. The gain holds as the skew grows and as
  the number of clients grows: at the same 5 clients, the EX of both
  methods is nearly the same at IID and at α = 0.1 (FedAvg SFT 42.50 and
  42.57; method 48.37 and 48.76); at α = 0.5, going from 5 to 10 clients
  the method stays 5.28 points above FedAvg SFT (FedAvg SFT 44.65 and
  41.46, method 49.22 and 46.74). The text states the values of Table 4
  and gives no cause for the lower level at 10 clients. Two points are
  added when the numbers are in: the 20-client row beside 5 and 10
  clients at the same α (R16); on the 10-client partition, the row with
  5 clients per round beside the row where all clients take part (R14).
  The opening sentence of the step stays only if the two new rows show
  it; otherwise the step states the measured values. Uses: Table 4; D3,
  D6.
- 4.6.2.3 By client, with Table 5. No client training alone reaches the
  level of the shared model (local SFT 34.16 to 39.50 on BIRD dev; Spider
  test waits on R13). At
  every client of the two main partitions, the share of correct samples
  is higher and the share of samples with an execution error is lower in
  the second preference round than in the first, although the clients
  differ widely in number of questions and number of pairs; the text
  gives no per-client numbers, the table carries them. Uses: Table 5; A7,
  C6.
- 4.6.2.4 Client updates, with Table 6. In the first preference round,
  client updates point the same way: mean cosine 0.31 on BIRD and 0.27
  on Spider, while FedAvg SFT in the same round is 0.01 and 0.00, SFT in
  the preference-round setting 0.09 and 0.07, and the NLL term alone 0.08
  and 0.04; in the second preference round the value of the method is
  0.05 and 0.04. The text states only the numbers of Table 6 (the two
  main setups); the range across the other setups stays in the notes.
  Uses: Table 6; D5.

RQ3 (4.6.3). What communication and computational overhead does
LoRA-based federated preference optimization incur?

- 4.6.3.1 Communication, with Table 7. Clients train and send only the
  adapter: 18.5 million of 1.54 billion parameters, 73.9 MB versus
  3,087.4 MB for the full model per upload (2.4%); the upload equals that
  of FedAvg SFT in both kinds of round, so the preference rounds add no
  communication; samples, labels and pairs do not leave the client.
  Uses: Table 7; E1.
- 4.6.3.2 Extra computation of the preference round, with Table 7. The
  preference round adds local sampling and labeling; over 4 rounds GPU
  time rises 27% (BIRD) and 12% (Spider) over FedAvg SFT; CPU labeling
  averages 65.6 and 1.1 minutes per client across the two preference
  rounds, on BIRD mostly queries that hit the time limit. Uses: Table 7;
  E2.
- 4.6.3.3 Accuracy by cost, with Fig. 4. With a fifth round, the GPU time
  of FedAvg SFT is close to the method's on BIRD (173.0 versus 175.8
  minutes per client) and above the method's on Spider (123.5 versus
  110.8), as Fig. 4 draws and Table 7 prints for the method, while its
  EX is
  still lower by 5.80 and 4.28 points; by upload volume, the method after
  3 rounds reaches 46.22 on BIRD dev, FedAvg SFT after 5 rounds 42.96.
  Uses: Fig. 4, Fig. 3; E2, E3.

RQ4 (4.7). What are the contributions of client-side execution
feedback, preference construction, and federated aggregation to the
overall performance?

- 4.7.1 Client-side execution feedback and the preference term, with
  Table 8. Three steps in the same training setting, from the same round
  2 adapter, each step adding one thing: FedAvg SFT in the
  preference-round setting (43.09 BIRD dev, 75.08 Spider test); add
  execution labels, NLL only on correct samples (45.24, +2.15; 76.94,
  +1.86); add the preference term, that is the method (48.76, +3.52;
  78.20, +1.26). On BIRD dev execution errors stay flat at the middle
  step (228 and 228) and drop only with the preference term (128). Uses:
  Table 8; B9, B11, B4.
- 4.7.2 Preference construction, with Table 8 and Table 3. Refreshing
  pairs and reference each round (BIRD dev 2.61, with or without the NLL
  term) and the NLL term (0.65, with refreshed or fixed pairs) add up to
  the gap to FedDPO on BIRD dev; the Spider test results of the four
  combinations are in the table. Warm-up, two separate results: on BIRD
  dev, at the same total number of rounds, warm-up raises EX by 3.06
  points; on Spider the effect is in TS, up 3.20 to 5.11 points on the
  three sets with an official test suite (the no-warm-up row of Table 3).
  Uses: Table 8, Table 3; B1, B3, B10, B5.
- 4.7.3 Federated aggregation, with Table 8. Federated preference rounds
  versus the same preference training on pooled data at one site: 0.75
  EX points apart on Spider test; the BIRD dev cell waits on R6 (`??`).
  The row without aggregation: each BIRD client runs the two preference
  rounds alone, from its own local SFT; the mean and range over the 5
  clients on BIRD dev wait on R15 (`??`), beside the federated row and
  the one-site row. With centralized SFT and FedAvg SFT, the table has all four cells (SFT
  or preference, federated or one site). Changing the weights of the
  server average to question counts or equal weights, after the first
  preference round, shifts EX by at most 0.20 points on BIRD dev and 0.52
  on Spider test. Uses: Table 8; B7, B6.
- 4.8.1 Why execution feedback helps. Gold SQL is the target in warm-up
  and provides the result for labeling in preference rounds; the gain
  over FedAvg SFT on both benchmarks supports that clients can improve
  the shared model with local labels; by the ladder of 4.7.1 (execution
  error column of Table 8), on BIRD execution errors fall only when
  rejected samples enter through the preference term (228, 228, then
  128), while on Spider they fall at both steps (175, 126, then 84).
  Uses: A1, B4, B11.
- 4.8.2 Why averaging suffices with heterogeneous clients. The paper's
  interpretation, stated as interpretation: clients with disjoint schemas
  still receive the same kind of signal from execution labels, consistent
  with updates pointing the same way in the first preference round and
  with the small gap to preference training at one site. Uses: D5, B7.
- 4.8.3 The two roles of gold SQL, warm-up and refresh. The gold query
  answers the question when rows change, while labels at the client check
  queries on the rows the client holds; warm-up gives more questions a
  correct sample; interpretation, stated as interpretation: higher TS on
  Spider with warm-up suggests early training helps the model generate
  queries that are correct across the test-suite variants; refreshing
  pairs around the round's global model keeps the signal on its current
  errors. Uses: B5, B1.
- 4.8.4 Relation to centralized results. Zhai et al. report higher EX
  with DPO on reasoning-trace pairs with execution labels, at one site;
  here the gain over FedAvg SFT comes when clients compute their own
  labels and train a shared model on them. Uses: `zhai2025excot`.

Must keep:

- 4.1 prints the four RQs as worded in the table of section 3; each subsection of 4.6 and 4.7 opens
  with the answer to its RQ.
- Each paragraph opens with the finding, in words. The text states only
  numbers that a table or figure of the paper carries.
- RQ1: execution errors are an observation, do not write that they are
  the whole gain; do not set the method next to filtering queries at
  inference (the execution filter table is in the notes, C28).
- RQ2: the paper states that the gain holds across partitions and client
  counts, and the measured cosine values; do not write that the method
  overcomes non-IID, that the agreement explains the EX gain, or that it
  is a consequence of non-IID (limit of D5); give no cause for the lower
  level at 10 clients. Partial participation is measured at one rate (5
  of 10 clients) and stated at that rate. The server learning-rate and product-space
  averaging probes do not enter the paper.
- RQ3: the answer is the overhead of the framework over FedAvg SFT:
  equal upload, the extra computation of the preference rounds, then
  accuracy by cost. LoRA's part is only the adapter versus the full
  model in number of parameters and upload bytes (4.6.3.1). Do not
  write that LoRA reduces training time or memory, or that the method
  reduces computation compared with FedAvg SFT. The measurement of LoRA
  versus full fine-tuning is in the notes, not in the paper.
- RQ4: Table 8 is arranged by the advisor's three components. The
  comparison of preference rounds at one site from the same federated
  warm-up is only in 4.7.3 and Table 8; 4.8.2 uses one clause. The row
  of the method at one site from the start (R17) is a different row, in
  Table 2 and 4.6.1.2; the text does not merge the two rows into one
  sentence. Aggregation weights are stated only for the first preference
  round (limit of B6); no EX gain is claimed for the weights. The row of
  clients running alone starts from each client's local SFT, not from
  the federated warm-up; the caption says so.
- Tested comparisons (4.6.1.1, 4.6.1.2, 4.6.1.5) are stated in words, no
  p-values printed; ablations (4.7) read as observed differences.
- 4.2 to 4.5 hold only setup facts: no sentence tells how a setting was
  chosen; a baseline is stated as what it is. CodeLutra is not named;
  preference-round settings are stated by value
  (`checks/04_checks.md`). Enough to reproduce: every run parameter with
  its value, how difficulty is rated and partitions are split, the two
  time limits, seeds; values already given in Section 3 (T, T_w, N,
  sampling temperature and token limit, β, λ) are not repeated.
- FedDPO receives the pairs of the method's first preference round, said
  in 4.4.2 (limit of A6).
- 4.8 has no numbers beyond those given in 4.6 and 4.7, no "(Section x)"
  pointers, no limitations (limitations are in Section 5).
  Interpretations are stated as interpretations, not as proven causes.
- Not stated: incorrect results, causes of schema-binding errors,
  federated GRPO, client 4 of Spider, Spider-DK, how a setting was
  chosen; that content is in `extended.tex` or the notes.
- Captions name what the float shows and explain the symbols.

### 5 Conclusion (half a page, three short paragraphs)

Goal: the reader gets back the four points the advisor asks to
summarize, then the limitations and extensions of the paper.

- 5.1 Summary. A federated Text-to-SQL framework; clients build
  preference pairs from execution on their own databases; federated DPO
  with the round's shared reference; at the same number of rounds the EX
  gain over FedAvg SFT is 5.02 (BIRD dev, mean of 3 training seeds) and
  3.49 (Spider test), execution errors drop by about half; the gain holds
  across partitions and client counts; with LoRA, a client trains and
  uploads a small fraction of the full model. Uses: A1, C1, D3, E1.
- 5.2 Limitations, one paragraph, following the advisor's points. Needs
  gold SQL for each training question and databases at clients that can
  run queries; the label compares results on one database, so a pair can
  be noisy when a wrong query matches the gold result; the benchmarks are
  SQLite databases with English questions, at most 20 clients, partial
  participation at one rate (after R14 and R16; before them: at most 10
  clients and all clients take part in every round); generating candidates and executing
  them add computation at clients (one clause); adapter updates can leak
  information and the paper does not use differential privacy.
- 5.3 Extensions, one paragraph. Differential privacy for adapter
  uploads; more clients and a lower participation rate; weighting by
  each client's preference pairs; federated reinforcement learning with execution rewards;
  personalized federated preference optimization; continual adaptation
  as databases change; labels on several versions of the local database,
  on the principle of test-suite evaluation.

Must keep:

- Two EX numbers, no others.
- Computation: 5.1 speaks of what LoRA trains and uploads versus the
  full model, not of training time; 5.2 states the extra cost of the
  preference round in one clause, no number.
- Limitations and extensions only here, written as prose; no sentence in
  other sections concedes or downplays the results.
- No claim beyond the limits of `CLAIMS.md`. Privacy means data stays at
  the client; no claim about differential privacy.

## 5. Floats

Numbered in order of first mention.

| No. | Content | File |
|---|---|---|
| Fig. 1 | one BIRD train question at client k: (a) federated SFT trains on gold SQL without executing; (b) first preference round: 10 samples, labels by execution, 2 pairs | `fig_idea`, drawn in `paper/figures/fig_idea.svg`, rendered with `render.py` |
| Table 1 | related federated methods by task, client supervision, preference pair, objective, reference model | written in the Related Work section |
| Fig. 2 | overall architecture: warm-up rounds (FedAvg SFT on gold SQL) and preference rounds with four steps Sample, Execute, Pair, Train, then aggregation | `fig_method_overview`, drawn in `paper/figures/fig_method_overview.svg` |
| Algorithm 1 | the whole training procedure | written in the Methodology section, in 3.9 |
| Table 2 | BIRD dev and Spider test: EX, EX by difficulty level, Δ over FedAvg SFT, number of execution errors; two rows with the mean of 3 seeds on BIRD dev; the Spider test block gains a Local SFT row and a FedProx SFT row (R12, R13); each block gains a row for the method at one site (R17) | `tab_main`, generated by `tools/paper_numbers.py` |
| Fig. 3 | EX by round on BIRD dev and Spider test, centralized SFT level, gap to FedAvg SFT after 4 rounds | `fig_rounds`, generated by `tools/charts.py` |
| Table 3 | stacked top and bottom (side by side does not fit the page width); top: three base models (Spider test); bottom: EX and TS on Spider dev, Spider-Syn, Spider-Realistic (FedAvg SFT, method without warm-up, method, Δ) | `tab_models`, `tab_robust` |
| Table 4 | the BIRD train partitions on BIRD dev: FedAvg SFT, method, Δ; centralized SFT level; plus a row for α = 0.5 with 20 clients (R16) and a row for 10 clients with 5 clients per round (R14) | `tab_federated` |
| Table 5 | by client of the two main partitions: number of train questions, local SFT EX (BIRD; Spider after R13), number of pairs in the two preference rounds, share of correct samples and share of samples with an execution error in those two rounds | `tab_clients_main`, plus a local SFT column |
| Table 6 | mean cosine between client updates, BIRD and Spider: FedAvg SFT, SFT in the preference-round setting, NLL term only, method in the first and second preference rounds | `tab_agreement_main` (generated) |
| Table 7 | cost: upload bytes per client per round (adapter and full model); GPU time and labeling time per client over 4 rounds, and peak VRAM in training, of FedAvg SFT and the method | `tab_cost`, plus the upload-bytes block and a peak VRAM column (from the records of the rounds already run) |
| Fig. 4 | EX by cumulative client GPU time, BIRD dev and Spider test, FedAvg SFT (to round 5) and the method | new, `tools/charts.py` |
| Table 8 | ablation on BIRD dev and Spider test after 4 rounds, arranged by three components: execution feedback and preference term (ladder), preference construction, federated aggregation (the one-site rows, the row of clients running alone (R15) and the weights) | `tab_ablation`, rearranged |

The paper has no Supplementary Materials. What the paper does not print
is in `extended.tex` ("FedExec-SQL: Extended Results and Reproduction
Details", built to `build/extended.pdf`, copied to
`fedicl-sql/docs/extended_results/` by `make repo-docs`), not part of the
submission.

## 6. Open

1. Before submission: fill in the four statements (Funding, Author
   Contributions, Availability of Data and Materials, Conflicts of
   Interest) and the author block; put the address of the code
   repository in Availability of Data and Materials; the repository
   public at submission.
2. One sentence on federated self-training in 2.3: add it or not.
3. The paragraph of step 2.3.4 is not written yet (step added on
   2026-12-11, owner): the writer's prompt is
   `cold_reviews/2026-12-11_rel234_prompt.md`, to be sent after the
   Section 2 fix of the shortening pass is done.

Waiting on results.

| # | Goes into | What the reader needs to understand | Waiting on |
|---|---|---|---|
| R6 | 4.7.3, BIRD cell of the one-site row (Table 8) | the federated aggregation part of RQ4 on BIRD; all four cells SFT or preference, federated or one site | `bird_pooled_k2` (running; round 1: 45.89 against 46.22 federated on BIRD dev) |
| R12 | 4.6.1.2, FedProx SFT row of the Spider test block (Table 2) | the second federated SFT baseline on both benchmarks | `prox/*`: FedProx SFT on Spider, 4 rounds (queued 2026-12-11) |
| R13 | 4.6.1.2 and 4.6.2.3, Local SFT row of the Spider test block (Table 2), local SFT column for Spider (Table 5) | the local anchor on both benchmarks: does a client training alone reach the shared model | `local/client_c`: local SFT of the 5 Spider clients, 3 epochs (queued 2026-12-11) |
| R14 | 4.6.2.1, 4.6.2.2, partial-participation row (Table 4) | the gain when only half of the clients take part in a round | `bird_a05k10part5_sft`, `bird_a05k10part5_k2`: the 10-client partition of BIRD, 5 clients per round, FedAvg SFT 4 rounds and the method (queued 2026-12-11) |
| R15 | 4.7.3, row of clients running alone (Table 8) | the federated aggregation part of RQ4: preference training without aggregation against federated | `bird_local_k2` (queued 2026-12-11) |
| R17 | 4.4.3, 4.6.1.2, row of the method at one site (Table 2), both benchmarks | the centralized anchor of the method itself: what the federation costs the whole method (the one-site row of Table 8 pools only the preference rounds, from the federated warm-up) | `central_k2`, `bird_central_k2`: centralized SFT epoch 2, then two pooled preference rounds (queued 2026-12-11) |
| R16 | 4.6.2.1, 4.6.2.2, 20-client row (Table 4) | a third number of clients at the same α | `bird_a05k20_sft`, `bird_a05k20_k2`: the α = 0.5 partition of BIRD with 20 clients, FedAvg SFT 4 rounds and the method (queued 2026-12-11); the split is built with at least 2 databases per client (the other splits: 3) |

Each new row enters the paper with its measured value, also when it is
lower than hoped; its claim (with its limit) enters `CLAIMS.md` when the
number is in. The writing does not wait for these rows: their cells are
`??` until the results are committed.

Not put in the paper (kept in the notes for the rebuttal): the execution
filter table (`tab_filter`); the rows at server learning rate 1.5 and 2
and with product-space averaging (probes of 2026-12-11; server learning
rate 2 raises FedAvg SFT at 10 clients from 41.46 to 43.22, and the
method stays 3.52 above that row); the measurement of LoRA versus full
fine-tuning on the 0.5B model (probe `fullft_cost`, 2026-12-11: upload
28 times smaller, 56 times fewer trained parameters, peak allocated
memory 35 to 47% lower, training time 1.5 to 1.6 times as long; none of
the 30 papers surveyed measures this); the sentence on how the number
of warm-up rounds was chosen; the federated GRPO baseline (dropped on 2026-12-10);
FedPref, FedTOPS, the vision paper on reference reset, FedDePO.

## 7. Differences from the advisor's outline

The paper follows the advisor's outline in frame, order, section names,
research problem, four RQs and four contributions. The other points,
with reasons:

| Point of the outline | What the paper does | Why |
|---|---|---|
| The phrase "execution environments" in the research problem | drops this phrase | the paper runs only SQLite and every client can run queries; the outline itself places SQL dialect differences in Limitations |
| Research Gap 4: naive aggregation cannot handle differences in preference distribution across clients | not stated | the measurements do not support it: changing aggregation weights shifts EX by at most 0.20 and 0.52 points; FedProx SFT is 0.19 points above FedAvg SFT; the paper uses FedAvg weighted by pair count |
| Objective 5 ("reduce communication and computational overhead through parameter-efficient fine-tuning") and the closing phrase "improvements in computational efficiency" | the paper states the reduction of LoRA versus the full model in communication and in the number of trained parameters; it does not state training time or memory (owner, 2026-12-11) | federated papers of the same kind argue LoRA's saving from parameter counts and upload size, and none of the 30 papers measures full fine-tuning; our measurement on the 0.5B model (in the notes) shows no reduction in training time; the method also costs more computation than FedAvg SFT (Table 7) |
| RQ2: "in handling heterogeneous clients with non-IID database distributions" | changed to "when clients hold heterogeneous, non-IID database distributions" (owner, 2026-12-11; the advisor to be told); answered with what the numbers show: the gain holds across partitions and client counts, client updates point the same way | "handling" implies a part of the method for non-IID data, which the method does not have; the constructed skew does not lower FedAvg SFT, only client count lowers it, and it lowers both methods. The new wording asks how effective the framework is when clients differ, as the program-repair study in ACM TOSEM does (its RQ2 on the effect of data distribution, section "Impact of data heterogeneity") and as PPFedIT's section "Performance under different Non-IID Settings" does; of the 16 papers in the code, self-labelling and applied group, 14 only test under non-IID and claim that the gain holds |
| RQ3: "How much communication and computational overhead can be reduced through LoRA-based federated preference optimization?" | changed to "What communication and computational overhead does LoRA-based federated preference optimization incur?" (owner, 2026-12-11; the advisor to be told); answered with the overhead of the framework over FedAvg SFT (equal upload, the extra computation of the preference rounds) and accuracy by cost | the original wording asks for a reduction, and the reduction is LoRA's: every federated baseline has it. Among 30 federated papers of the same kind none asks "how much can be reduced"; a paper that adds a step at the client reports the overhead of that step (PPFedIT, ACM TIST 2026: section "Additional computational overhead"; LESFT, CMC 2026). The new wording keeps the advisor's words "communication and computational overhead" and "LoRA-based federated preference optimization" |
| Challenges, gaps, objectives, limitations, extensions as lists | written as prose, in the advisor's order; contributions stay a list | the paper is 21 pages; lists are longer without adding content |
| Extension "Multi-agent SQL generation and verification" | not stated | not tied to any evidence of the paper; the other five extensions are stated |
| Subsections of 4.6 | divided by RQ1 to RQ3; 4.7 is RQ4 | the outline does not divide 4.6; dividing by RQ gives each question one place where it is answered |
| Roadmap at the end of the Introduction | one sentence added | journal convention; the outline does not forbid it |

## 8. Sources of facts in the earlier text

The earlier text is at tag `v5`
(`git show v5:paper/manuscript/sections/<file>`). Used to look up
checked numbers, citations, definitions and settings; not used as a
frame or a source of wording. Fact rows of the cited papers: `checks/02_related_rows.md`,
`checks/02_related_table1_rows.md`. Numbers: `generated/results.md` and
the macros.

| Part of the new paper | Facts in the earlier text |
|---|---|
| Abstract, 1 Introduction | `00_abstract.tex`, `01_intro.tex` (motivation, two facts, Fig. 1 example, old contributions) |
| 2 Related Work | `02_related.tex` (every sentence on cited papers, Table 1) |
| 3.1 | `03_preliminaries.tex`, 3.1 |
| 3.2, 3.3 | `04_method.tex`, 4.1 and 4.2; `03_preliminaries.tex`, 3.2 (LoRA, FedAvg SFT) |
| 3.4 to 3.6 | `04_method.tex`, 4.3 to 4.5 |
| 3.7 | `03_preliminaries.tex`, 3.3 (DPO); `04_method.tex`, 4.6 |
| 3.8, 3.9 | `04_method.tex`, 4.7 and Algorithm 1; `03_preliminaries.tex`, 3.2 (aggregation) |
| 4.1 to 4.5 | `05_setup.tex` (5.2 dataset and partition, 5.5 implementation, 5.3 baseline, 5.4 metric) |
| 4.6.1 | `06_results.tex`, 6.1; 6.2 (base model, evaluation sets) |
| 4.6.2 | `06_results.tex`, 6.2 (partition, by client); `extended.tex` (agreement table) |
| 4.6.3 | `06_results.tex`, 6.4 |
| 4.7 | `06_results.tex`, 6.3; `extended.tex` (aggregation weights) |
| 4.8, 5 | `07_discussion.tex`, `08_conclusion.tex` |
