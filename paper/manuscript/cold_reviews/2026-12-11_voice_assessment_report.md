# Presentation and voice assessment of the FedExec-SQL manuscript

Read from `build/main.pdf` (version of 2026-12-11) as a CMC reviewer who has not seen the project, then section by section against the comparable papers in `.sources/`. Locations are given as PDF page and margin line number (p. 12, l. 312-316). Cells shown as `??` were ignored.

Comparable papers used:

- CMC federated method papers: LESFT (`examples/lesft.txt`), FedCO (`examples/fedco.txt`), FedCCM (`examples/fedccm.txt`).
- Federated semantic parsing, ACL 2023: FL4SP (`examples/fl4sp.txt`).
- OpenFedLLM (`2402.06954/main.tex`).
- CodeLutra (`2411.05199/*.tex`).

Approximate prose length (tables, figures and references excluded): abstract 290 words, Introduction 640, Related Work 750 plus Table 1, Methodology 1,560, Experiments 2,130 plus 6 tables and 1 figure, Conclusion 280. The three CMC papers run about 9,000 to 11,000 words in total. Our paper is shorter than all three. The difference is almost entirely in the Results and Discussion prose, which here is the most compressed part.

---

## Abstract

### How the comparable papers do it

The three CMC abstracts all use the same four moves. (1) The problem, given as a limitation of current practice: LESFT says "its effectiveness diminishes in few-shot reasoning scenarios due to the low data efficiency of conventional supervised fine-tuning", and FedCCM says "Federated learning often experiences slow and unstable convergence". (2) "To address this, we propose X", with the core idea in one or two sentences at the level of the idea, not the steps. FedCO: "incorporates a label-skew-aware correction loss and neural feature distribution regularization ... Combined with an adaptive global aggregation mechanism". (3) The headline result, stated as an absolute value with the gain: FedCO says "FedCO achieves 73.64% accuracy, outperforming FedAvg by 7.32%", and FedCCM says "reaches 55% accuracy with 37 fewer rounds and achieves a competitive final accuracy of 65.46%". (4) A closing sentence on what the result means: LESFT says "These results indicate that LESFT can effectively adapt large language models for reasoning tasks under the computational and communication constraints of edge environments". FedCO and FedCCM also give the code link. Lengths are about 190 (LESFT) to 250 (FedCO) words. The verbs are "consistently outperforms", "significantly improves" and "the results confirm the effectiveness".

### How ours compares

What reads like a published abstract: the opening line on federated Text-to-SQL, the comparison with FedAvg SFT at equal rounds, and the results stated in the active voice with the method as subject ("FedExec-SQL improves", "achieves higher EX than centralized SFT"). The claim that the method beats Centralized SFT on pooled data is a strong result, and it is well placed.

Weak spots:

1. **No problem sentence.** l. 2-4: "Federated supervised fine-tuning (SFT) uses annotated queries as targets. Clients can also use the annotations to identify correct model outputs by comparing query results on their own databases." Both sentences are neutral observations. The reader is not told what federated SFT misses or why that matters, so "We propose" (l. 4) does not answer any stated problem. Every comparable abstract names a limitation before its "we propose" (LESFT, FedCO, FedCCM, FL4SP: "As standard FL algorithms suffer from the high client heterogeneity ... we further propose").
2. **The method is told as a procedure.** l. 5-11 has six sentences of steps: warm-up, sampling, pairing, DPO plus a likelihood term, the reference model, "Each updating client sends a count and a low-rank adaptation (LoRA) adapter, a small fraction of the full model's size in bytes", and server averaging. The upload detail and the reference-model detail are side facts at abstract level. FedCO and LESFT give their method in two sentences that name the components and what each one is for.
3. **Results without absolute values, with seed bookkeeping inside the claim.** l. 11-14: "improves execution accuracy (EX) over FedAvg SFT by a mean of 5.02 points across 3 training seeds on the development set of the Big Bench for Large-Scale Database Grounded in Text-to-SQL (BIRD)". The benchmark's full name in the middle of the result, together with "across 3 training seeds", buries the number. The reader never learns the level that is reached (48.76 or 78.20). FedCO and FedCCM state the absolute accuracy and then the gain.
4. **A convoluted sentence about a strong result.** l. 15-17: "Its federated preference rounds achieve nearly the same EX as the same rounds trained at one site on pooled client data, after the same federated warm-up." "The same" appears three times, and "nearly the same" reads like a concession. What this finding shows for the reader is that federating the preference rounds loses no accuracy compared with pooling the data. The sentence does not say that.
5. **A qualifier that sounds like a hedge.** l. 14: "improves EX across the evaluated client partitions and counts". "Evaluated" adds nothing a reader needs.
6. **The closing sentence is narrow.** l. 17-18: "Local execution thus improves the shared model with the same per-client, per-round upload as FedAvg SFT." Ending on upload size closes on a cost property that every LoRA baseline shares. The comparable abstracts close on what the method makes possible.

At 290 words, the abstract is the longest of the comparison set. Items 2 and 3 account for the extra length.

### Verdict

Close. The results are presented well. The abstract needs a problem sentence, a method told at the level of the idea, absolute EX values, and a closing sentence of meaning.

---

## 1 Introduction

### How the comparable papers do it

The usual order is: application and stakes → why the current paradigm falls short, with its consequence → how existing approaches handle it and what remains open → the central question or idea → the method in one paragraph → contributions (3 to 4 bullets) → roadmap. Some examples:

- FL4SP, paragraph 1, builds a causal chain: parsers are data-hungry, annotation needs experts, institutions cannot share, so small institutions cannot build parsers. Each sentence follows from the one before.
- CodeLutra, paragraph 2, names the SFT limitation and its consequence: "SFT alone cannot leverage the model's own mistakes, limiting its ability to adapt and improve", and backs it with a number (Pass@1 rises only from 28.2 to 30.0). It closes the paragraph with a framed question.
- FedCCM closes its gap paragraph with "remains a critical challenge ... and serves as the foundation of this work. How to optimize momentum ... is the central question we aim to explore."
- Contribution bullets say what each part achieves, not what it does step by step. FedCO: "introduces a loss function ... to address label and feature skew issues". CodeLutra's third bullet previews the analysis: "the contribution of failed attempts and likelihood regularization ... reveal CodeLutra improves the performance via reducing syntax errors".
- LESFT and OpenFedLLM give the headline numbers in the introduction, either in a bullet or as a list of key observations.

Length: LESFT about 740 words, FedCCM about 870, FedCO about 1,670.

### How ours compares

What reads like a published introduction: the Fig. 1 example (p. 2) is a real asset. It does what CodeLutra's Fig. 1 and FL4SP's Fig. 1 do and makes the training signal concrete. The related-work paragraph l. 40-45 is compact and ends on a clear gap: "This leaves client-side execution feedback unused in federated training." The first bullet claims priority the way FL4SP does ("To our knowledge ... the first"). The roadmap is standard.

Weak spots:

1. **The opening paragraph is a list of facts, not a chain.** l. 22-27: "Open models are available for the task [1,2], and training methods have been studied for models with 0.5 billion to 1.5 billion parameters [3]. Hospitals and banks may have few annotated questions ..." The sentence about 0.5B to 1.5B models gives the reader no reason to care: it does not say that an organization deploys a small model because it has to run the model itself. FL4SP's first paragraph shows the alternative, where each sentence causes the next.
2. **The SFT limitation is described but never stated as a limitation.** l. 28-31: "Clients minimize the negative log-likelihood (NLL) of those queries without generating model queries or executing the gold SQL. The database can provide a further signal ..." The reader has to infer what is lost: the model is never trained on its own failing queries. CodeLutra says this in one sentence and gives its consequence. Here, the one idea the paper rests on is left implicit.
3. **The central question promises more than the method offers.** l. 45-48: "How can multiple clients collaboratively improve a shared Text-to-SQL model ... while preserving database privacy and addressing heterogeneous schemas and data distributions?" Section 3 has no component named for heterogeneity. A reviewer can quote "addressing heterogeneous schemas" against the method. The paper does have an answer: the execution-match label means the same thing on every schema, and Table 5 shows that client updates align (Section 4.8, l. 379-381). However, that argument appears only in the discussion. Either the introduction or Section 3 has to state it as a property of the design, or the question has to be worded without "addressing".
4. **Contribution bullets 2 and 3 are steps of the algorithm.** l. 58-62: "Clients pair correct and incorrect queries sampled for the same question, using execution labels computed on their own databases." and "Clients rebuild their pairs each preference round and use that round's broadcast model both to sample queries and as the shared reference." Neither bullet says what the design achieves or why it is built that way. "Preference round" and "broadcast model" are used here before the text defines them. FedCO's bullets name the purpose of each component.
5. **The method paragraph ends weakly.** l. 54: "We evaluate the resulting model against FedAvg SFT across client partitions." This is a flat closing sentence. The contribution bullets carry the numbers, which is fine, but the analysis findings (the rejected samples halve execution errors; the federated rounds match one-site training; the method beats pooled SFT) are not previewed. CodeLutra's third bullet and OpenFedLLM's list of key observations show how to preview analysis findings.
6. **The headline sentence is repeated word for word.** Bullet 4 (l. 63-66) repeats the abstract's sentence nearly verbatim ("by a mean of 5.02 points across 3 training seeds on BIRD dev and by 3.49 points on Spider test ... about half as many execution errors"). The same sentence returns in Section 4.6.1 and in the Conclusion. Published papers repeat the headline number (FedCO's 73.64% appears in the abstract and the results), but they vary the sentence around it. Four identical renderings read as mechanical.

Length (640 words) is within the range of the comparable papers. The paragraph that argues the problem (items 1 and 2) is the one that is too thin.

### Verdict

Close. The structure and Fig. 1 are right. The limitation of federated SFT needs to be stated as a problem with a consequence, the central question needs to fit the method, and the contribution bullets need to state purposes rather than steps.

---

## 2 Related Work

### How the comparable papers do it

The subsections follow the lines of work the method draws on. Each one surveys its line and then closes with a sentence that connects it to the paper. LESFT 2.1 ends with "Therefore, our proposed LESFT framework leverages model splitting to overcome ...", and LESFT 2.2 ends with "Our work ... is motivated by the need to overcome this very challenge". FedCCM 2.2.2 ends with "The key difference between our FedCCM and these methods lies in the fact that ...". FL4SP ends each paragraph with what it takes or does differently ("we choose T5-base"; "Compared to FedNova, we use a more direct indicator"). Inside a subsection, works are grouped by idea, and each group is followed by a sentence on what that group leaves open (LESFT: "While this reduces communication, it fails to solve the local training bottleneck"). Length: LESFT about 780 words, FedCCM about 1,460, FL4SP about 400.

### How ours compares

What reads like published related work: the subsection topics fit the method, the citations are placed at the right sentences, and 2.4 is the best-developed subsection. It moves from DPO, to rebuilt pairs, to execution-labeled pairs, to federated preference optimization, which is a real line of argument. Table 1 is a useful device that none of the CMC examples has.

Weak spots:

1. **Subsection 2.3 is a string of unrelated facts.** l. 90-97: "OpenFedLLM trains and exchanges LoRA adapters, and LESFT trains adapters on both sides of a split model [11,13,19]. FedAvg weights client updates by local dataset size [4]. FedProx adds a penalty ... Dirichlet partitioning varies the label mix across clients ... In image classification with such partitions, FedCO addresses label skew ..." The heading is "Federated Learning for Language Models", but half the paragraph is about aggregation rules, a partitioning protocol and an image-classification method. The sentences do not connect, and nothing tells the reader why each one is there. FedCCM 2.2 shows the alternative: it states the problem the line addresses (client drift), then groups the methods by how they address it.
2. **Each subsection closes on the same flat scope sentence.** l. 79: "These pipelines train using data at one site." l. 87-88: "These studies train models centrally on benchmark data." l. 113-114: "These methods construct and use pairs at one site." Three near-identical closing sentences state a fact about scope and stop. The reader is left to work out the relevance. The comparable papers close with what the paper does with that gap. One sentence that connects each subsection to FedExec-SQL (what it does where these works stop), without rating the prior work, would close the loop the way FedCCM and FL4SP do.
3. **2.4 ends on a side detail.** l. 120-122: "... PubSwap and Fed-GRPO use correctness rewards for GRPO [30,31], and Fed-SE trains on successful trajectories in agent environments [32]." These are the nearest federated works, and the paragraph stops on the last one without saying what this group shares or what it leaves open. That reading is deferred to Table 1.
4. **The positioning claim is relative to the paper's own table.** l. 124-125: "FedExec-SQL is the only method in Table 1 that uses client-side execution labels to train a shared Text-to-SQL model." The table is the authors' selection, and only one other row is Text-to-SQL. A reviewer can read this as a claim made true by the choice of rows. The introduction already states the stronger and checkable claim ("To our knowledge, ... the first federated Text-to-SQL method to use execution at clients"). The positioning paragraph would read better if it said what combination the method brings, with the table as support, instead of "only method in Table 1".
5. **The Zhang et al. paragraph is too short to tell the reader what that work found.** l. 98-100 is two sentences on setup and aggregation. FL4SP's finding (heterogeneity hurts standard FL, and loss-reduction reweighting recovers part of the loss) is the one prior result in federated Text-to-SQL, and the reader is not told it.
6. **2.1 is a catalogue.** l. 74-79 gives one clause per system. This is acceptable (LESFT 2.1 is similar), but without a closing sentence on what the paper takes from this line, the subsection does not explain why it is there.

Table 1 has wordy cells ("Pairs from scored model responses or human preference data"). A table of short labels is easier to scan.

### Verdict

Close. The topics and Table 1 are right. Subsection 2.3 needs a rewrite around one thread, and every subsection needs a closing sentence that connects it to the method.

---

## 3 Methodology

### How the comparable papers do it

The section opens with a paragraph that states the framework's purpose and what the section will cover (LESFT 3, FedCCM 4, CodeLutra 3). There are three or four subsections: setup or problem formulation, the overall workflow keyed to a figure, the core components, and the algorithm. Each component is given a reason as well as a definition. CodeLutra explains why the NLL term is there ("DPO ... tendency to decrease the likelihood of both correct and rejected code") before giving the equation. Each paper names its core idea explicitly: LESFT says "LESFT's core innovation, which sets it apart from existing methods, is ...", and FedCCM says "the core idea of FedCCM is to decompose the single momentum". Hyperparameter values go in the experimental setup (LESFT 4.3; FedCO Table 1). CodeLutra defines λ in the method and sets it in the experiments.

### How ours compares

This is the strongest section, and it reads like a careful method paper. The notation is consistent. The problem formulation (Eqs. 1 and 2) is cleaner than LESFT's. The labeling rules and pair construction are precise. 3.6 gives the reason for M pairs per question ("To give each qualifying question equal weight in the local epoch"). The last paragraph of 3.7 (l. 214-218) explains the two loss terms in the same way CodeLutra does. Algorithm 1 matches the text.

Weak spots:

1. **The core idea is never stated.** The section opens with the pipeline (l. 129-131) and then defines it step by step. Nowhere does it say which design choice is the contribution and why it is built that way: labels are computed where the data lives, and in each round the broadcast model is both the sampler and the shared reference, so every client compares against the same model. A reviewer looking for novelty in Section 3 finds a careful pipeline, plus a citation to [9,12] at the objective (l. 208), and may conclude that the loss is borrowed and the federation is FedAvg. LESFT 3.3 and FedCCM 4.1 state their core idea before the components.
2. **The overview subsection holds hyperparameter values instead of the overview.** 3.2, l. 154-158: "The default schedule has 4 rounds (T), beginning with 2 supervised warm-up rounds (Tw) of 1 local epoch each ... 10 samples per question (N) ... 2 pairs per qualifying question (M). Once the database checks are complete ..." Writing the values followed by the symbols in parentheses is awkward. "Qualifying question" is used here before 3.6 defines it. The paragraph does not walk the reader through Fig. 2's four client steps or its two stages. LESFT 3.3 uses its overview to describe the phases shown in its figure.
3. **The values are spread over three sections.** T, Tw, N and M are in 3.2. Temperature, top-p, top-k and the token limit are in 3.4 (l. 172). β and λ are in 3.7 (l. 212-213). The optimizer and LoRA settings are in 4.3. A reader who wants to reproduce the work has to collect them from all three places. FedCO puts all of its settings in one table.
4. **Nine subsections, several of them three or four sentences long.** 3.2, 3.4 and 3.9 are each one short paragraph. 3.3, "Federated Model Initialization", contains the LoRA definition, the Kaiming initialization (an implementation default, and a side detail here), and the warm-up SFT objective, which is training rather than initialization. The comparable papers use three or four subsections. Merging 3.4 to 3.6 into one subsection on building preferences at the client, and putting the warm-up under the workflow, would read more like them. This matters less if the headings must follow an outline, but the content inside each heading still needs to match the heading.
5. **A dataset-specific rule sits in the method.** l. 185-187: "Some Spider training databases provide a schema but contain no rows ... we exclude questions on those databases from pair construction." The general rule (a database must contain rows) is already in Eq. (7). The sentence about Spider belongs in 4.2.
6. **There is a typo a reviewer will see.** l. 172: "at temperature temperature 1".
7. **The reasons for two design choices are thin.** The only reason given for the round-wise reference is that it is "the shared reference" (l. 204). The only reason given for rebuilding the pairs is that "the questions used for training can change with the model" (l. 198-199). The reader is not told what the choice prevents, for example training against a reference the model has already moved away from. The ablation in 4.7 shows that this choice is worth 2.61 points on BIRD, so the method section should give the reason that the ablation then confirms.

### Verdict

Close, and the best-written section. It needs the core idea stated up front, an overview that walks through Fig. 2, the values gathered in one place, and the typo fixed.

---

## 4 Experimental Setup and Results

### How the comparable papers do it

The setup is datasets, baselines, metrics and implementation, each briefly motivated. FedCO explains what α means ("a smaller α yields more imbalanced label proportion distribution"). FL4SP and LESFT say what role each baseline plays ("The centralized paradigm ... can serve as a useful reference to help validate how effective an FL algorithm is"). In the results, each paragraph follows the same pattern: the claim, then one or two numbers (absolute and gain), then what the result indicates.

- LESFT 4.3.1: "LESFT achieves 76.04% accuracy on GSM8K ... a 36.1% relative gain over FedAvg". It then interprets the baselines: "This indicates that architectural optimizations alone are insufficient".
- FedCO 3.1.1, on its ablation: "demonstrating the benefit of dynamic weight adjustment ... confirming their complementarity".
- FL4SP, on alternative weights: "which indicates that training set size is an important factor".
- CodeLutra 4.3: "This ablation confirms that including negative samples is critical".
- When a curve flattens, they give the reason (CodeLutra: "can be attributed to model convergence").
- When they report their own overhead, they frame it as a trade-off (LESFT: "This design represents a deliberate trade-off. We exchange a moderate, acceptable system overhead for the significant task accuracy improvements").
- None of them reports significance tests. A Discussion section then gives the mechanism behind the results (LESFT 5; FedCCM 5.6: "These results can be attributed to ...").

### How ours compares

What reads like published work: the organization by research question (4.6.1 to 4.6.3) is clearer than in any CMC example. The setup subsections are complete. The baseline definitions are exact, and the FedDPO definition (l. 294-296) is especially good. The ablation paragraph on execution feedback (l. 352-357) follows the CodeLutra pattern well: claim, then numbers, then the contrast that supports the claim. The RQ3 paragraph comparing accuracy against cost (l. 347-350) is a good argument.

Weak spots in the setup:

1. **The partition design has no reason and no reading.** l. 254-262: "We rate gold queries using Spider's difficulty criteria, parsing BIRD queries with sqlglot, and rank databases by their share of hard and extra-hard questions. We divide the ranking into 4 tiers ..." A reader will ask why difficulty tiers serve as the labels, and what α = 0.1 means for a client: how many tiers each client holds, and how unequal the clients are. FedCO and FedCCM both explain α in words and show the resulting distribution.
2. **A garbled sentence.** l. 270-271: "The sequence limit is 7,168 tokens; no sequence is truncated for the main model and 8,704 tokens for DeepSeek-Coder-1.3B-Instruct." The clauses are scrambled.
3. **Baselines are defined without their roles.** l. 288-291 defines Local SFT and Centralized SFT but does not say what each one tests. The reader is not told why centralized training uses 3 epochs while federated training uses 4 rounds. Centralized SFT is usually read as an upper bound, so beating it needs one sentence of framing: it pools the data but keeps the same gold-SQL signal. FL4SP and LESFT both state the role of each baseline.

Weak spots in the results (4.6 to 4.8). These are the main problem of the paper as a read.

4. **Numbers with no reading.** Almost no results paragraph says what its numbers indicate. 4.6.1 has no sentence of the form "this shows" or "this indicates", and neither does 4.6.2 apart from the cosine paragraph, which gives no reason why alignment matters. The meanings that the tables support are never stated:
   - l. 318-319: "Pooling the data for Centralized SFT raises EX by less than one point over FedAvg SFT on each benchmark." Combined with the 5 to 6 point gain from execution feedback, this is the paper's strongest point: the limit comes from the training signal, not from data isolation. The text states the fact and moves on.
   - l. 323-324: "At equal rounds, the method also produces about half as many execution errors (Table 2)." This is appended to a paragraph about rounds. It is a separate finding (268 → 128 on BIRD, 173 → 84 on Spider), and the ablation explains it (the rejected samples do this). CodeLutra gives the same finding a named paragraph.
   - l. 330-333 (RQ2): the gain is largest at α = 0.1 (6.19), compared with 5.87 for IID and 4.57 for α = 0.5. So the gain does not shrink under the strongest heterogeneity, and that answers RQ2. The text gives a range, "4.57 to 6.19 points across the measured client counts", and never states the answer to RQ2 in a sentence. FedCO turns the same kind of table into "particularly under the more challenging α = 0.05 setting".
   - l. 370-371: "Re-averaging the first preference-round adapters with question counts or equal weights changes EX by less than one point on either benchmark (Table 7)." RQ4 ends on a null result with no reading. The reader then wonders why the method weights by pair count. FL4SP interprets its weighting comparison.
5. **Results told as accounting.** l. 312-316: "On BIRD dev the gain averages 5.02 points across 3 training seeds, with a gain of 6.19 points at seed 0. On Spider test the gain is 3.49 points. At that seed, the method improves EX at every difficulty level on both benchmarks. The overall gains on Spider test and at each BIRD dev seed are significant at the 0.05 level after Holm correction (Table 2)." "At that seed" is ambiguous, since Spider has only one seed. The reader never sees the level reached: 48.76 and 78.20 appear in no sentence of the paper. Significance at the 0.05 level after Holm correction is stated three times (l. 315-316, l. 320, l. 327). None of the comparison papers reports a test. Stating it once (or marking it in the table) gives the information, while three mentions read as defensive.
6. **Side facts inside paragraphs about other things.** l. 332-333: "and the shared FedAvg SFT model exceeds every Local SFT model (Tables 4 and 2)". This is a fact about the baselines, placed in the RQ2 paragraph about the method. l. 376-377, in the discussion: "Its TS gain shows that more predictions return the gold result across the database variants in the Spider suite." This explains the metric inside a discussion of mechanism.
7. **A paragraph that ends on an unexplained weakness.** l. 340: "Client updates align less in the second preference round (Table 5)." The paragraph stops there. A reviewer will quote it as "the alignment is transient". Published papers either give the reason (CodeLutra on its plateau: "can be attributed to model convergence") or give the observation without letting it close the paragraph.
8. **The cost is given in vague words where the table has a large number.** l. 345-346: "SQL labeling runs on the CPU and takes longer on BIRD (Table 6)." Table 6 shows 65.6 labeling minutes on BIRD against 1.1 on Spider, which is more than the 37-minute GPU difference. "Takes longer" for a factor of 60 looks evasive once the reader checks the table. LESFT states its overhead plainly and frames it as a trade-off. That is the stronger stance, and the paragraph after it (l. 347-350) already provides the trade-off argument.
9. **The opening of the ablation on preference construction reads as a mixed result.** l. 358-363: "Renewing the pairs and reference model and adding the NLL term improve on FedDPO in different ways across the two benchmarks." This is followed by six numbers. Two of them (4.71 and 3.54) are not cells of Table 7; the reader has to compute them from pairs of rows. The supported claim is stronger and simpler: each change improves on FedDPO on both benchmarks, and together they add 3.26 points on BIRD and 4.89 on Spider. The interaction detail can follow in one sentence.
10. **Table 7 is hard to read.** It has three Δ conventions (relative to the previous row, to FedExec-SQL, and to FedAvg SFT) and a nine-sentence caption that explains them. It mixes baselines (FedAvg SFT, Centralized SFT) with ablation rows. Rows named for an absence ("No preference term") or for a setting ("FedAvg SFT, preference-round settings") have to be decoded from the caption. FedCO's ablation table uses one baseline and component checkmarks, and CodeLutra's contrasts "Ours" with "L_DPO".
11. **Terms drift.** Section 3 says "rebuild". 4.7 says "renewing", "renewal" and "fixed pairs and reference". "Broadcast model", "global model" and "shared model" are used interchangeably, so a reader may wonder whether they are different objects.
12. **4.7 has no RQ label.** 4.6.1 to 4.6.3 carry (RQ1) to (RQ3), but 4.7 does not say that it answers RQ4.
13. **The discussion recaps rather than synthesizes.** l. 373-383 gives one mechanism per ablation. The section would read more like LESFT 5 and FedCCM 5.6 if it opened with the answer to the paper's question: the gain comes from the model's own rejected queries, not from more data or another aggregation rule. The supporting evidence would follow.

### Verdict

The setup is close. 4.6 to 4.8 need a rewrite, keeping the RQ structure and the tables: each paragraph should open with the claim, give the absolute value and the gain, and say what the result shows.

---

## 5 Conclusion

### How the comparable papers do it

The conclusion has three parts. (1) A restatement of the problem and the contribution in fresh words (LESFT: "This paper addresses the incompatibility between ..."). (2) The main result, then the analysis findings (LESFT: "Our ablation studies further demonstrate the framework's robustness"). (3) Limitations and future work, either merged or as two short paragraphs. Limitations are framed in a sentence or two (FedCCM: "Nevertheless, the computational overhead of cloud-side clustering and the reliance on associated hyperparameters remain notable limitations."), and each is tied to the future direction that addresses it (FedCO; FL4SP's Limitations). The last sentence is a broad statement (LESFT: "this work ... demonstrates a promising direction for overcoming resource constraints through the co-design of learning paradigms and system architectures"). Length: LESFT about 260 words, FedCCM about 190.

### How ours compares

What reads like a published conclusion: the first two sentences (l. 385-387) state the contribution clearly, and the length is right.

Weak spots:

1. **The summary repeats the abstract and leaves out the analysis findings.** l. 388-391 is the fourth copy of the headline sentence. The findings that give the paper its meaning (it beats Centralized SFT on pooled data, the federated preference rounds match one-site training, and the rejected samples halve execution errors) are absent. LESFT's conclusion summarizes both the main result and the ablations.
2. **A sentence on LoRA in the summary.** l. 387-388: "LoRA limits the parameters clients train and the bytes they upload to a small fraction of the full model." This is true of every baseline, so in a summary of the contribution it is a side fact.
3. **The limitations paragraph is six bare statements.** l. 392-397: "Clients need gold SQL for each training question and databases they can query. Generating and executing candidates adds local computation. An incorrect query can earn a correct label if it happens to return the gold result on a database. The benchmarks use English questions and SQLite databases. The federated settings cover up to 20 clients and one partial-participation rate (5 of 10 clients per round). Data stay at the clients, and shared adapter updates without differential privacy can reveal training information." There is no topic sentence and no grouping, and each statement stands alone, so the paragraph reads as a list of concessions. It is also longer in concessions than any comparable paper's conclusion. FedCCM covers its limitations in one framed sentence. FL4SP frames its limitations and ties each one to a direction. Grouped under two or three headings (what the method requires, what it costs, the scope of the evaluation) and linked to the next paragraph, the same content would read as the authors' own assessment rather than a checklist.
4. **The ending is a narrow detail.** l. 401-403: "Clients could also adapt their models as databases change and use a test suite to check each candidate against the gold result on several versions of a local database." The paper ends on a mechanism detail. Every comparable conclusion ends with a sentence about the direction the work opens.

### Verdict

Close. It needs a fresh summary that includes the analysis findings, a framed limitations paragraph, and a closing sentence.

---

## Writing issues that would make a CMC reviewer doubt the work

These concern how the paper is written, not the results.

- Typos and a broken sentence in the setup: "temperature temperature 1" (l. 172), and the scrambled sentence about the sequence limit (l. 270-271). Careless setup sentences make a reviewer doubt that the setup itself was done carefully.
- The central question promises "addressing heterogeneous schemas and data distributions" (l. 47-48), but the method has no part named for it (see Introduction, item 3).
- "The only method in Table 1" (l. 124) is a uniqueness claim relative to a table the authors chose.
- The results give numbers without saying what they show (Section 4, item 4). A reviewer then has to write "the authors should discuss why ..." comments that the paper could have pre-empted.
- The labeling cost is described vaguely ("takes longer") while the table shows a large figure (Section 4, item 8).
- The limitations paragraph lists six concessions without framing. One of them ("An incorrect query can earn a correct label") is a sentence a reviewer can quote back as a doubt about the label quality.
- The front matter and statements still have placeholders ("First Author", "Department, Organization", "To be completed", a sample DOI). These need to be filled in before submission.

---

## Overall: the changes that would most improve how the paper reads, in order of effect

1. **Rewrite the results prose of 4.6 to 4.8 using claim → number → meaning.** Open each paragraph with the claim, state the absolute EX together with the gain, and end with what the result shows. Spell out the implications the tables already support:
   - The training signal is the bottleneck, not access to data: pooling adds less than 1 point, while execution feedback adds 5 to 6.
   - Execution errors are halved because of the rejected samples.
   - The gain is largest under the strongest heterogeneity.
   - Federated rounds lose nothing compared with one-site training.
   - The weighting rule does not matter, which shows the gain is robust.

   Also: state significance once, give the labeling cost as a number inside a trade-off, keep one term for rebuilding the pairs, label 4.7 as RQ4, and simplify Table 7 to one Δ convention per block.
2. **State the problem and the idea in the abstract and the Introduction.** Give the limitation of federated SFT as a problem with a consequence: the model is never trained against its own failing queries. Then give the method in two sentences at the level of the idea, the absolute EX, and a closing sentence of meaning. Make the central question fit the method, either by stating in Section 3 that the execution-match label gives every schema the same objective (with Table 5 as evidence) or by dropping "addressing". Rewrite contribution bullets 2 and 3 as purposes, and vary the headline sentence instead of repeating it four times.
3. **State the core idea in Section 3 before the components.** Make 3.2 an overview that walks through Fig. 2 and gives the reason for each design choice that the ablations later confirm (round-wise pairs and reference, the NLL term, the warm-up). Move all values to one place in 4.3, move the Spider empty-database rule to 4.2, merge the thinnest subsections, and fix the typo.
4. **Make Related Work an argument rather than a catalogue.** Rewrite 2.3 around one thread. Close each subsection with a sentence that connects it to what FedExec-SQL does, and tell the reader what Zhang et al. found. Replace "the only method in Table 1" with the combination the method brings.
5. **Rebuild the Conclusion.** Write a fresh summary that includes the analysis findings, group the limitations under two or three framed headings linked to future work, and end with a closing statement.
