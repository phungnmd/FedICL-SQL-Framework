# Checks: Section 2, Related work, Table 1

What stays true whatever the draft says: facts and the bounds of claims.
It is read before the section is written and when it is checked; remarks
on the wording of a draft are not kept here.

Section numbers are those of the present paper (2.1 Text-to-SQL, 2.2 Execution-guided Text-to-SQL, 2.3 Federated fine-tuning of language models, 2.4 Preference optimization, 2.5 Positioning; `OUTLINE.md`, section 1). Paragraph ids (`%% P 2.4.2`) are comment markers in the `.tex`, not headings.

## 1. Facts about our work

- Table 5 holds the pairs and the reference fixed together in one row ("Fixed pairs and reference", NLL term kept); the DPO loss alone with renewed pairs and reference is the row "No NLL term", and FedDPO (both choices) is a third row. Section 2 does not point to the ablation.
- Section 2 does not define the scale beta of the preference term; Section 3.3 does.

## 2. Facts about cited papers

Every cell of Table 1 and every sentence about a cited paper has its row and locator in `02_related_table1_rows.md` and `02_related_rows.md`. Where the lab's notes differ from the papers, the papers hold:

| Paper | The notes say | The paper says |
|---|---|---|
| Zhang et al. (FL4SP in the notes) | "full fine-tuning" | only "finetune T5-base"; neither full nor adapter, no model size printed. The paper never uses the name FL4SP. No preference stage: the cells on pairs and reference model are a dash ("does not apply") |
| OpenFedLLM | Llama2-7B int8, LoRA r=32 | that is the instruction-tuning setup; FedDPO uses Wizard-Vicuna-7B-Uncensored, LoRA rank 8, alpha 16 |
| OpenFedLLM | "every FL algorithm beats local training"; FedDPO is "DPO inside FedAvg" | on HH-RLHF, FedProx is below local training on harmlessness (Table 9); the FedDPO table also runs FedProx, SCAFFOLD, FedAvgM |
| OpenFedLLM | FedDPO "all on human preferences" | true for HH-RLHF; for UltraFeedback the paper does not say who scores |
| OpenFedLLM | pairs "constructed once" | "each client holds a preference dataset"; no step that constructs pairs again is described; the reference model is "fixed throughout the FL process". Table 1 says what the paper states: pairs "Held by client", reference "Fixed for all rounds" |
| ExCoT | "5.6k of the 9,428 BIRD train" | 9.2k. Only the on-policy rounds use the model's own outputs (the first DPO round and SFT use outputs of GPT-4o); the loss is not written as a formula |
| CodeLutra | "base model" | the checkpoint table gives Llama-3-8B-Instruct |
| CodeLutra | the gain over SFT | the text says "16.9% after four iterations"; its Table 1 gives 76.6 (iteration 3) against 67.9 for SFT, 8.7 points |
| Liu et al. | "SQL-only DPO lowers EX for 6 of 10 models" | true for greedy and Maj@16; with Pass@1 all 10 rise (Table 1). Pairs constructed once from the SFT model, 8 epochs of DPO, no NLL term |
| Lanchantin et al. | offline, semi-online, online | the paper also reports that an added NLL term did not help (Sec. 4.2) |
| Think2SQL | "GRPO with EX or partial rewards" | the best model uses a partial reward (weight 0.85) plus two format terms; arXiv v5 points to a newer TMLR paper under another title; our entry is the preprint |
| Arctic-Text2SQL-R1 | reward 1 and 0.1 | correct; its abstract says "solely execution correctness"; the final model starts from an OmniSQL checkpoint |
| SPFT-SQL | "verified synthesis plus self-play" | execution checks the model's output against the synthesized SQL; the paper does not say the synthesized SQL is executed before use; the self-play loss is of the SPIN kind, not DPO |
| CodeLutra | NLL term "token-normalized" | Eq. (3)/(4) sums the log-likelihood with no length normalization, and no code is released; only Pang et al. normalize. A sentence that says "length-normalized" cites Pang et al. for it (2.4.1 does) |
| Pang et al. | "DPO alone degrades the model" | plain DPO (61.8) is above the starting model (55.6) and below DPO + NLL (73.1): a gap to the full loss, not a fall below the start. CodeLutra's DPO-only model (17.2) is below its base model (59.3) |
| Lanchantin et al. | "no benefit on their tasks" | the NLL term is tested on the verifiable math task only (Sec. 4.2) |
| ExCoT | "DPO plus a likelihood term" | no likelihood term in its DPO rounds; its first round is off-policy on GPT-4o outputs |
| NIID-Bench | the rule that a client holding its equal share receives none of a tier | the rule is in the released code (`utils.py`), not in the paper |
| Test suite | "Spider test has no official suite" | a hidden suite served the leaderboard and was never released: "no released suite" |
| KGRFL | "an RL-based fusion weights client models" | so the abstract; it does not state that the BART parser is the model trained federatedly |

Table 1 lists federated methods only (owner, 2026-11-28): Zhang et al., FedDPO as in OpenFedLLM, PubSwap, Fed-GRPO, Fed-SE and the method, in Section 2.5 (P 2.5.1). Its columns describe what each method does, not yes or no answers to properties of our method: task; client supervision (what a client trains on); preference pairs (where they come from); objective; reference model of the preference objective ("Fixed for all rounds" for FedDPO, stated outright by OpenFedLLM; "Global model of the round" for the method). A cell that does not apply is an en dash. For FedDPO the pairs cell says what the paper states ("Held by client"); no cell or note argues what a paper leaves out. For PubSwap and Fed-GRPO the rows record a reward on the correctness of a response ("Correctness reward") and not how it is computed. Every cell of the five rows has its fact row: Zhang et al. and FedDPO in `02_related_table1_rows.md`, sections 1 and 2; PubSwap and Fed-GRPO in `02_related_rows.md`, R and S; Fed-SE in `02_related_rows.md`, AI, and the closing block of `02_related_table1_rows.md` (checked 2026-12-09). Liu et al., ExCoT, CodeLutra and PLUM are described in the text of 2.4.2 and are not rows; of their reference models, CodeLutra's is renewed each iteration, Liu et al.'s is the SFT model, and ExCoT does not state its own.

The NLL term of CodeLutra: its Eq. (3) writes the log-likelihood of the whole response, and the paper does not say whether it is normalized by length; its code was not checked. The NLL term of Pang et al. is length-normalized, as ours is. A sentence on CodeLutra's term keeps to the formula; 2.4.2 says "a likelihood term on the correct outputs".

SKT-SQL (`yi2025sktsql`) could not be read (the publisher blocks it; only an abstract of a preprint under another title).

SLM-SQL (`sheng2025slmsql`, arXiv 2507.22478v1) uses "small language models (SLMs) ranging from 0.5B to 1.5B parameters" for five models, three of which this paper also uses (Qwen2.5-Coder-0.5B-Instruct, DeepSeek-Coder-1.3B-Instruct, Qwen2.5-Coder-1.5B-Instruct). Its inference votes over 64 samples and its SFT uses 916K synthetic rows. Section 2.1 says only that it adapts small language models by reinforcement learning with execution rewards and, with CodeS and OmniSQL, assumes questions, gold SQL and databases at one site; it sets no level of SLM-SQL (67.08% on BIRD dev) against ours (owner, 2026-11-28).

Works cited in Section 2 and works not cited (present text):

- RAT-SQL (`wang2020ratsql`) and RESDSQL (`li2023resdsql`) are cited in 2.1, in two sentences on schema linking only (RAT-SQL: relation-aware self-attention encoding question and schema jointly; RESDSQL: schema linking separated from generation of the SQL skeleton). RESDSQL's execution-guided selector (fact row Z, statement 2) is not mentioned in the paper.
- Not cited anywhere in the paper: PICARD (`scholak2021picard`), DIN-SQL (`pourreza2023dinsql`), execution-guided decoding of Wang et al. 2018 (`wang2018egd`), MBR-EXEC (`shi2022mbrexec`), RLHF in InstructGPT (`ouyang2022instructgpt`). Their fact rows stay for a reviewer. Spider-DK is neither evaluated nor cited.

## 3. Claims: strength, scope, what waits

- "To our knowledge" is in Section 1 only (contribution 1), scoped to federated Text-to-SQL methods (`CLAIMS.md`, limit 5). 2.5 (P 2.5.1) limits its "only" to the federated methods of Table 1. A wider wording, "no earlier method combines federated training with execution labels and renewed pairs of the model's own outputs", which the fact rows support for the works read (FedDPO: pairs from a dataset; Wu et al.: pairs generated once at the server; PubSwap, Fed-GRPO: a reward, no pairs; Fed-SE: likelihood on successful trajectories, no pairs), is not used: our search covered federated fine-tuning of language models, not all federated work on code.
- Liu et al.: 2.4.2 describes what they do (pairs built once from an SFT model, plain DPO) and reports no result; a result of theirs, if reported, goes with their decoding and model sizes, not explained (owner, A20).
- CodeLutra is named once, in 2.4.2, with one neutral description among PLUM, ExCoT and Liu et al. (repeatedly samples from the current model, labels outputs by execution, trains with a DPO term and a likelihood term on the correct outputs). It is cited by number, without description, in Section 1 (P 1.3, among single-site uses of execution; P 1.4, at the DPO term plus NLL term) and at the objective (4.6, P 4.6.1); Section 5 does not name or cite it. No sentence calls it "closest" or compares the method with it, and it is not a row of Table 1. Its ten samples, its reference model and its pairs per question are not printed. What CodeLutra does with questions that yield no pair is not stated in its paper and is not written. 2.4.2 ends with what the line of work assumes ("the training data and the means to execute model outputs are available at one site") and holds no sentence on the method.
- 2.5 (P 2.5.1) positions the paper from its own federated design, with Table 1, and lists no difference from CodeLutra (owner, 2026-12-08): among the federated methods of Table 1 only the method trains a shared Text-to-SQL model on execution labels computed at the clients, and each preference round uses the broadcast global model to rebuild every client's pairs and as their common reference. Not there: warm-up, the aggregation weights (no gain is claimed for them, `CLAIMS.md`, limit 4), an ownership phrase, the claim of being first, and a pointer to Section 4.

## 4. What the section carries for other sections

- Section 2 uses the abbreviations and terms that Section 1 introduces; it expands only those Section 1 does not use: GRPO (2.2) and IID (2.3.1).
- The four published results on a likelihood term beside the DPO term (end of this file) are not printed: 2.4.1 describes IRPO's length-normalized NLL term without its numbers, and Section 6 quotes no number of another paper.

## 5. Labels, floats and formulas

Other sections and the generated tables refer to these labels. `make inventory` lists the macros and
citation keys by section.

### `sections/02_related.tex`

Headings and labels:

- `\section{Related work}` `sec:related`
- `\subsection{Text-to-SQL}` `sec:rel-t2s`
- `\subsection{Execution-guided Text-to-SQL}` `sec:rel-exec`
- `\subsection{Federated fine-tuning of language models}` `sec:rel-fed`
- `\subsection{Preference optimization}` `sec:rel-pref`
- `\subsection{Positioning}` `sec:positioning`

Floats:

- table `tab:related` (Table 1)

## Published results on a likelihood term beside the DPO term

Four published results on a likelihood term in DPO (locators in `02_related_rows.md`); two support the term and two do not; the paper prints none of them:

- CodeLutra, Table 2: Spider 17.2 with the DPO term alone, 76.6 with the full loss.
- Pang et al., Table 1: GSM8K 61.8 against 73.1, one round.
- Liu et al., App. A, table "DPO Tricks" (Qwen2.5-7B-Instruct, BIRD dev, greedy): the SFT model is 58.8, plain DPO 59.0 (Table 1), DPO with an added SFT term 60.0; they call the gain limited. The effect of the added term is 59.0 to 60.0; 58.8 is the SFT model, not DPO alone (citation audit of 2026-12-08, read in the full text).
- Lanchantin et al., Sec. 4.2: an added NLL term did not help in their task.
