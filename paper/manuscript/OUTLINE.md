# Paper outline

The sections, what each carries, and the floats. Claim ids (A1 to E2)
are those of `CLAIMS.md`. This is the structure of version 2, set after
the advisor's feedback on version 1 (`paper/notes/MENTOR_FEEDBACK_V1.md`);
version 1 is at commit `a314656`. It holds no word budget.

## Structure

| # | Section | Subsections | Floats | Claims |
|---|---|---|---|---|
| 1 | Introduction | motivation; the challenges and the gap in one passage; the method in brief with Fig. 1; headline results; 3 to 4 contributions, each pointing to its section | Fig. 1 | A1, A5, A6, C1, D4, B5 (headline only) |
| 2 | Related work | 2.1 Text-to-SQL (neural parsers, pretrained and LLM-based methods, small models, schema linking); 2.2 Execution-guided Text-to-SQL (decoding, verification, self-correction, execution rewards); 2.3 Federated fine-tuning of language models (FedAvg, PEFT and LoRA in FL, non-IID data); 2.4 Preference optimization (RLHF, DPO, execution-feedback preference learning, the closest work, federated preference optimization); 2.5 Positioning | Table 1 | limit 7 of `CLAIMS.md`, section 4 |
| 3 | Preliminaries | 3.1 Problem formulation; 3.2 Federated averaging with LoRA (FedAvg SFT, Eqs. of the SFT loss and the average); 3.3 Direct preference optimization | none | none |
| 4 | Method | 4.1 Overview (Fig. 2; the two kinds of round); 4.2 Warm-up rounds (initialization); 4.3 Sampling from the global model; 4.4 Execution labeling; 4.5 Pair construction; 4.6 Local objective; 4.7 Aggregation and communication; 4.8 Training algorithm | Fig. 2, Algorithm 1 | E1 in kind; the share of questions with a pair (limit 9) |
| 5 | Experimental setup | 5.1 Research questions; 5.2 Datasets and federated partitions; 5.3 Baselines; 5.4 Metrics; 5.5 Implementation | none | none |
| 6 | Results | 6.1 RQ1, effectiveness; 6.2 RQ2, client partitions and models; 6.3 RQ3, components; 6.4 RQ4, cost | Table 2, Fig. 3, Fig. 4, Table 3, Table 4, Table 5, Table 6 | see below |
| 7 | Discussion | the readings of the two kinds of round; comparison with earlier results on the same measure (the likelihood term, preference training from execution at one site); where the findings apply; one paragraph of scope and future work | none | section 5 of `CLAIMS.md` |
| 8 | Conclusion | what the work shows and what is left; not a restatement of the abstract | none | headline only |

Every section opens with a preamble before its first subsection.

## Problem formulation (3.1)

- K clients; client k holds D_k of n_k triples (question q, database d,
  gold SQL y*), with d among the databases of client k. Nothing of D_k
  leaves the client. The gold SQL is required.
- exec(y, d), the result of query y on d, can be computed only at the
  client that holds d. The label of a sample y of question q is correct
  when exec(y, d) = exec(y*, d) and incorrect otherwise.
- The model pi_theta is the frozen pretrained model with a LoRA adapter
  theta; only theta is trained, sent and averaged.
- Objective: theta* = argmin over theta of sum_k p_k L_k(theta). In a
  warm-up round L_k is the token-averaged NLL of the gold SQL and
  p_k = n_k / sum_j n_j. In preference round t, L_k^t(theta; theta^{t-1})
  is the DPO + NLL loss over the pairs P_k^t built from samples of the
  global model theta^{t-1}, which is also the reference model, and
  p_k^t = |P_k^t| / sum_j |P_j^t|.

Notation as in version 1 (q the question, x the prompt), so that the
equations keep their form.

## Research questions (5.1) and results (6)

| RQ | Question | Section, floats | Claims |
|---|---|---|---|
| RQ1 | Does training on client-side execution labels raise accuracy over federated SFT and federated DPO at the same number of rounds, and where does the gain come from? | 6.1; Table 2 (main rows, centralized, local SFT, FedProx SFT), Fig. 3 (EX by round), Fig. 4 (incorrect predictions by kind) | A1 to A6, C1, C2, C5 to C7, D4 (TS on Spider dev, Table 5) |
| RQ2 | Does the gain hold across client partitions (IID, alpha 0.5 with 5 and 10 clients) and across models? | 6.2; Table 4 (other models on top, other partitions below) | D1 to D3 |
| RQ3 | What does each component contribute: the warm-up rounds, the preference term, the NLL term, pairs and reference renewed each round, the weights of the average, aggregation itself? | 6.3; Table 3 (ablation), Table 5 (TS with and without warm-up rounds) | B1 to B9 |
| RQ4 | What does the method cost a client in computation and communication against FedAvg SFT? | 6.4; Table 6 (cost; with the adapter size against the full model) | E1, E2 |

## Floats

Numbered in the order of first mention.

| Number | Content | File |
|---|---|---|
| Fig. 1 | one question, two ways of training | `fig_idea` |
| Fig. 2 | framework overview: warm-up and preference rounds | `fig_method_overview` |
| Algorithm 1 | the training procedure | `sections/S3_algorithm.tex`, moved into Section 4.8 |
| Table 1 | federated methods closest to ours, by property | written with Section 2 |
| Table 2 | main rows, BIRD dev and Spider test | `tab_main` |
| Fig. 3 | EX by round | `fig_rounds` |
| Fig. 4 | incorrect predictions by round | `fig_errors` |
| Table 3 | ablation, BIRD dev and Spider test | `tab_ablation` |
| Table 4 | other models (Spider test); other partitions (BIRD dev) | `tab_models`, `tab_federated` |
| Table 5 | EX and TS on Spider dev, Syn, Realistic, DK | `tab_robust` |
| Table 6 | cost per round and in total | `tab_cost`, moved back from the Supplementary Materials |

Supplementary Materials (`supplement.tex`): S1 the prompt (Fig. S1); S2
the federated setups (Table S1); S3 settings and software (Tables S2,
S3); S4 execution labeling and time limits; S5 EX by round (Table S4);
S6 the tests of the headline comparisons (Table S5); S7 the labels at
each client (Table S6).

## Open

1. Table 4, bottom: the two partitions with alpha 0.5 wait for their
   rows (`generated/missing.txt`); the IID partition is committed.
2. Fig. 2 keeps the warm-up rounds and names the loss as in Eq. (4);
   the advisor's illustration is not used (`MENTOR_FEEDBACK_V1.md`).
3. Length: at most 22 pages for now (owner, 2026-12-03; the fee covers
   15, USD 100 for each page above). The prompt, the settings and the
   table of federated setups stay in the Supplementary Materials.
4. Before submission: first citations of tables in order; no line
   numbers in the supplement; the author block, the DOI placeholder and
   the footer text of the template; the four statements that read "To
   be completed" (left empty for now, owner); the location of the
   released code.
