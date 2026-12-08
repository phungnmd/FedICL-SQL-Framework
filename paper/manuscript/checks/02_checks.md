# Checks: Section 2, Related work, Table 1

What stays true whatever the draft says: facts and the bounds of claims.
It is read before the section is written and when it is checked; remarks
on the wording of a draft are not kept here.

Section numbers in this file are those of version 1 (1 Introduction, 2 Related work, 3 Method, 4 Experimental setup, 5 Results, 6 Discussion, 7 Conclusion). In version 2 the Method of version 1 is Sections 3 (Preliminaries) and 4 (Method), and Sections 4 to 7 of version 1 are Sections 5 to 8; the subsections of version 2 are in `OUTLINE.md`, section 1. A number already written for version 2 says so.

## 1. Facts about our work

- Section 5.3 holds the pairs and the reference model fixed together, in one row; the DPO loss alone is a separate row. A sentence of Section 2 that points to Section 5.3 says "varies these choices", not "all three".
- The scale of the preference term, beta, is described in the same words here and in Section 3.

## 2. Facts about cited papers

Every cell of Table 1 and every sentence about a cited paper has its row and locator in `02_related_table1_rows.md` and `02_related_rows.md`. Where the lab's notes differ from the papers, the papers hold:

| Paper | The notes say | The paper says |
|---|---|---|
| Zhang et al. (FL4SP in the notes) | "full fine-tuning" | only "finetune T5-base"; neither full nor adapter, no model size printed. The paper never uses the name FL4SP. No preference stage: the cells on pairs are "not applicable" |
| OpenFedLLM | Llama2-7B int8, LoRA r=32 | that is the instruction-tuning setup; FedDPO uses Wizard-Vicuna-7B-Uncensored, LoRA rank 8, alpha 16 |
| OpenFedLLM | "every FL algorithm beats local training"; FedDPO is "DPO inside FedAvg" | on HH-RLHF, FedProx is below local training on harmlessness (Table 9); the FedDPO table also runs FedProx, SCAFFOLD, FedAvgM |
| OpenFedLLM | FedDPO "all on human preferences" | true for HH-RLHF; for UltraFeedback the paper does not say who scores |
| OpenFedLLM | pairs "constructed once" | "each client holds a preference dataset"; no step that constructs pairs again is described; the reference model is "fixed throughout the FL process". Table 1 keeps "no" for "pairs constructed anew" with this reason in the cell or a table note |
| ExCoT | "5.6k of the 9,428 BIRD train" | 9.2k. Only the on-policy rounds use the model's own outputs (the first DPO round and SFT use outputs of GPT-4o); the loss is not written as a formula |
| CodeLutra | "base model" | the checkpoint table gives Llama-3-8B-Instruct |
| CodeLutra | the gain over SFT | the text says "16.9% after four iterations"; its Table 1 gives 76.6 (iteration 3) against 67.9 for SFT, 8.7 points |
| Liu et al. | "SQL-only DPO lowers EX for 6 of 10 models" | true for greedy and Maj@16; with Pass@1 all 10 rise (Table 1). Pairs constructed once from the SFT model, 8 epochs of DPO, no NLL term |
| Lanchantin et al. | offline, semi-online, online | the paper also reports that an added NLL term did not help (Sec. 4.2) |
| Think2SQL | "GRPO with EX or partial rewards" | the best model uses a partial reward (weight 0.85) plus two format terms; arXiv v5 points to a newer TMLR paper under another title; our entry is the preprint |
| Arctic-Text2SQL-R1 | reward 1 and 0.1 | correct; its abstract says "solely execution correctness"; the final model starts from an OmniSQL checkpoint |
| SPFT-SQL | "verified synthesis plus self-play" | execution checks the model's output against the synthesized SQL; the paper does not say the synthesized SQL is executed before use; the self-play loss is of the SPIN kind, not DPO |
| CodeLutra | NLL term "token-normalized" | Eq. (3)/(4) sums the log-likelihood with no length normalization, and no code is released; only Pang et al. normalize. A sentence that says "token-normalized" cites Pang et al. for it |
| Pang et al. | "DPO alone degrades the model" | plain DPO (61.8) is above the starting model (55.6) and below DPO + NLL (73.1): a gap to the full loss, not a fall below the start. CodeLutra's DPO-only model (17.2) is below its base model (59.3) |
| Lanchantin et al. | "no benefit on their tasks" | the NLL term is tested on the verifiable math task only (Sec. 4.2) |
| ExCoT | "DPO plus a likelihood term" | no likelihood term in its DPO rounds; its first round is off-policy on GPT-4o outputs |
| NIID-Bench | the rule that a client holding its equal share receives none of a tier | the rule is in the released code (`utils.py`), not in the paper |
| Test suite | "Spider test has no official suite" | a hidden suite served the leaderboard and was never released: "no released suite" |
| KGRFL | "an RL-based fusion weights client models" | so the abstract; it does not state that the BART parser is the model trained federatedly |

Table 1 lists federated methods only (owner, 2026-11-28): Zhang et al., FedDPO as in OpenFedLLM, PubSwap, Fed-GRPO and the method, in Section 2.5.1 of version 2 (positioning). Its cells describe what each method does and are not yes or no answers to properties of our method (both sessions of the cold read of 2026-12-08 read a table of such columns as built so that only our row says yes): task; the supervision a client trains on; where its preference pairs come from; the objective; the reference model of the preference objective ("Fixed for all rounds" for FedDPO, stated outright by OpenFedLLM; the global model of the round for the method). A cell that does not apply is a dash. For FedDPO the pairs cell says what the paper states (each client holds a preference dataset); no cell or note argues what a paper leaves out. For PubSwap and Fed-GRPO the rows record a reward on the correctness of a response and not how it is computed. Liu et al., ExCoT and CodeLutra are described in the text of Section 2.4 and are not rows; of their reference models, CodeLutra's is renewed each iteration, Liu et al.'s is the SFT model, and ExCoT does not state its own.

The NLL term of CodeLutra: its Eq. (3) writes the log-likelihood of the whole response, and the paper does not say whether it is normalized by length; its code was not checked. The NLL term of Pang et al. is length-normalized, as ours is. A sentence on CodeLutra's term keeps to the formula.

SKT-SQL (`yi2025sktsql`) could not be read (the publisher blocks it; only an abstract of a preprint under another title).

SLM-SQL (`sheng2025slmsql`, arXiv 2507.22478v1) uses "small language models (SLMs) ranging from 0.5B to 1.5B parameters" for five models, three of which this paper also uses (Qwen2.5-Coder-0.5B-Instruct, DeepSeek-Coder-1.3B-Instruct, Qwen2.5-Coder-1.5B-Instruct). Its inference votes over 64 samples and its SFT uses 916K synthetic rows. Section 2.1 says what this line of work relies on (synthetic data at scale, reinforcement learning, voting) and that it trains on data held in one place; it sets no level of SLM-SQL (67.08% on BIRD dev) against ours (owner, 2026-11-28).

## 3. Claims: strength, scope, what waits

- "To our knowledge" in Section 2.3: the approved scope is federated training of Text-to-SQL models (`CLAIMS.md`, rule 7). A wider wording, "no earlier method combines federated training with execution labels and renewed pairs of the model's own outputs", which the fact rows support for the works read (FedDPO: pairs from a dataset; Wu et al.: pairs generated once at the server; PubSwap, Fed-GRPO: a reward, no pairs), but our search covered federated fine-tuning of language models, not all federated work on code. Open with the owner (`REVIEW_NOTES.md`, A33).
- Liu et al.: their result may be reported with their decoding and model sizes, not explained (owner, A20).
- CodeLutra is described in this section and nowhere else, once, in 2.4.2 of version 2 (preference from execution, at one site), in neutral words; it is also cited, without description, where the Introduction names the shared local step as prior work, at the objective (Section 4.6) and in the implementation subsection (owner, 2026-12-06 and 2026-12-08). The description is short, without a step-by-step account: named the closest centralized work to the local training step and cited; what it does (at one site, execution-labeled samples of the current model, a DPO term and a likelihood term over several iterations). Its ten samples, its reference model, our pairs per question and the token mean of our NLL term are not printed there; it is not a row of Table 1. What CodeLutra does with questions that yield no pair is not stated in its paper and is not written. 2.4.2 ends with what the line of work lacks for the problem (every method runs where all the data and databases are held); it holds no sentence on \method.
- 2.5.1 positions the paper from its own federated design, with Table 1, and lists no difference from CodeLutra (owner, 2026-12-08). It says once, briefly, what the method does to carry the local step into federated training: the labels are computed at each client on databases the server never sees; the preference rounds start from FedAvg SFT warm-up rounds; in a preference round every client samples from, and takes as reference, the round's global model. The full design is Section 4, and the paragraph points to it. Not there: the aggregation weights (no gain is claimed for them, `CLAIMS.md`, limit 4), an ownership phrase ("the federated design is ours") and the claim of being first, which the Introduction makes once with a pointer to this subsection (both sessions of the cold read of 2026-12-08: the repeated claim and the ownership phrase read as defence). This is where the reader sees what the federated design adds to the local step (cold read of Section 5, 2026-12-06, `OUTLINE.md`, Open 6).

## 4. What the section carries for other sections

- Section 2 uses the abbreviations and the terms that Section 1 introduces; it expands none.
- The four published results on a likelihood term in DPO (end of this file) are for Section 2.4.1 of version 2 (the likelihood term beside DPO): all four or none; Section 5 quotes no number of another paper.

## 5. Labels, floats and formulas

Other sections and the generated tables refer to these labels. `make inventory` lists the macros and
citation keys by section.

### `sections/02_related.tex`

Headings and labels (version 2):

- `\section{Related work}` `sec:related`
- `\subsection{Text-to-SQL}` `sec:rel-t2s`
- `\subsection{Execution-guided Text-to-SQL}` `sec:rel-exec`
- `\subsection{Federated fine-tuning of language models}` `sec:rel-fed`
- `\subsection{Preference optimization}` `sec:rel-pref`
- `\subsection{Positioning}` `sec:positioning`

Floats:

- table `tab:related`

## Published results on a likelihood term beside the DPO term (moved from the checks of Section 5)

Four published results on a likelihood term in DPO (locators in `02_related_rows.md`); two support the term and two do not; Section 2.4.1 of version 2 carries all four or none:

- CodeLutra, Table 2: Spider 17.2 with the DPO term alone, 76.6 with the full loss.
- Pang et al., Table 1: GSM8K 61.8 against 73.1, one round.
- Liu et al., App. A, table "DPO Tricks" (Qwen2.5-7B-Instruct, BIRD dev, greedy): the SFT model is 58.8, plain DPO 59.0 (Table 1), DPO with an added SFT term 60.0; they call the gain limited. The effect of the added term is 59.0 to 60.0; 58.8 is the SFT model, not DPO alone (citation audit of 2026-12-08, read in the full text).
- Lanchantin et al., Sec. 4.2: an added NLL term did not help in their task. (Cited only here.)
