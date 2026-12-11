# Second presentation and voice assessment of the FedExec-SQL manuscript

Read from `build/main.pdf` (version of 2026-12-11, after commit 553546e) as a CMC reviewer who has not seen the project, then section by section against the comparable papers in `.sources/`. Locations are PDF margin line numbers (l. 308-313) and, where useful, the paragraph markers in `sections/*.tex` (P 4.6.1.2). Cells shown as `??` were ignored. Steps 1 to 3 were written before the earlier assessment was opened; step 4 compares against it.

Comparable papers: LESFT, FedCO, FedCCM (CMC); FL4SP (ACL 2023); OpenFedLLM (2402.06954); CodeLutra (2411.05199).

Length (prose plus table text, references excluded): abstract 244 words, Introduction 890, Related Work 910, Methodology 2,180, Section 4 3,720, Conclusion about 210. Total about 8,150, against about 7,400 (FedCCM), 8,840 (FedCO) and 9,500 (LESFT). The paper is now the length of the papers beside it, and the balance across sections matches theirs.

---

## Abstract

### 1. How the comparable papers do it

Four moves in 170 to 260 words. Problem as a limitation of current practice (LESFT: "its effectiveness diminishes ... due to the low data efficiency of conventional supervised fine-tuning"); "we propose X" with the idea in one or two sentences (FedCO names its three components and what they are for); one headline result as level plus gain (FedCO: "achieves 73.64% accuracy, outperforming FedAvg by 7.32%"; FedCCM: one accuracy and one round count); a closing sentence of meaning (LESFT: "These results indicate that LESFT can effectively adapt ..."). They carry one or two numbers, not a list of findings.

### 2. How ours compares

Reads like a published abstract: the problem sentence (l. 2-3, "The model receives no direct feedback on whether its own queries answer the question, even though clients can check them on their databases"), the method in two sentences, level plus gain, and a closing sentence of meaning (l. 14-15). The move order is the same as FedCO's.

Weak spots:

1. **The headline leads with the best seed.** l. 7-10: "At the default seed, FedExec-SQL achieves 48.76% ... gains of 6.19 and 3.49 points ... Across 3 BIRD training seeds, the gain averages 5.02 points." Table 2 shows that seed 0 is the seed with the largest BIRD gain (6.19 against a mean of 5.02). A reviewer who reads Table 2 sees the abstract headline the single best seed and then correct it a sentence later. "At the default seed" is also lab vocabulary that no comparable abstract uses. FedCO and FedCCM give one number per claim. Lead with the 3-seed mean on BIRD (48.65%, +5.02) and the Spider number, and drop the seed-0 BIRD figures from the abstract.
2. **Too many findings.** l. 7-14 carries seven: two levels, two gains, a seed mean, halved errors, partitions, upload parity, beats pooled SFT, matches one-site training. The comparable abstracts stop at one result and one qualitative sentence. The last two findings in one sentence (l. 12-14, "its federated preference rounds achieve accuracy comparable to pooled preference training at one site after a shared federated warm-up") are the hardest for a reader with no Section 4 in hand: "pooled preference training at one site after a shared federated warm-up" is four qualifiers on one noun.
3. **"Samples" and "pairs" arrive undefined.** l. 4-6: "uses local execution to turn correct and incorrect samples into preferences ... clients use DPO to learn from these pairs". The reader has not been told the model samples queries, and "these pairs" has no antecedent (the sentence before says "preferences"). One clause ("pairs the shared model's own correct and incorrect queries, found by executing them locally") fixes both.
4. **"across the evaluated partitions"** (l. 11): "evaluated" is a qualifier that adds nothing a reader needs; the earlier review flagged the same word.
5. BIRD is expanded in full (l. 8-9) and Spider is not. Comparable abstracts name benchmarks bare (GSM8K, CIFAR-10).

### 3. Verdict

Close. Lead with the seed mean, cut to two or three findings, and define the pairs in the method sentence.

---

## 1 Introduction

### 1. How the comparable papers do it

Context and stakes, then the limitation of current practice with its consequence, then what prior work does and leaves open, then the central question or idea, then the method, contributions (3 to 4 bullets), roadmap. FL4SP's first paragraph is a causal chain (parsers are data-hungry, annotation needs experts, institutions cannot share, so small institutions cannot build parsers). CodeLutra's second paragraph names the SFT limitation ("SFT alone cannot leverage the model's own mistakes"), gives a number, and closes on a framed question. FedCCM closes its gap paragraph with "How to optimize momentum ... is the central question we aim to explore." Contribution bullets state what each part achieves. LESFT 740 words, FedCCM 870; ours 890.

### 2. How ours compares

Reads like a published introduction: the limitation is now stated as a limitation (l. 26-28, "No model or gold query is executed as part of this objective"), Fig. 1 makes the signal concrete as CodeLutra's Fig. 1 does, the paragraph at l. 31-34 states the property the design rests on ("Every client can check whether a query returns the gold result on its database, regardless of schema"), the prior-work paragraph ends on a clean gap (l. 39-40), and the contribution bullets now state purposes (bullets 2 and 3).

Weak spots:

1. **Paragraph 1 opens on the gap before the setting.** l. 19-25 (P 1.1-1.2): sentence 1 is the limitation of federated SFT, sentence 2 its consequence for hospitals and banks, sentence 3 "Open Text-to-SQL models are available for local deployment [1,2], and training at 0.5 billion to 1.5 billion parameters has been studied [3]", and only sentence 4 defines the setting ("a setting we call federated Text-to-SQL"). The reader meets the criticism of federated SFT before knowing why anyone runs it. Sentence 3 is a side fact: it reads as a defense of the model size, not a step of the argument. FL4SP and FedCCM go setting, then why it matters, then what falls short. Reordered (organizations hold databases they cannot share, they need a small model they run themselves, so they train it together; federated SFT then uses the databases only as storage for gold SQL), the same content becomes a chain.
2. **The link from scarce annotations to the method is missing.** l. 20-22: "That limits the feedback available to organizations such as hospitals and banks, where annotations can be scarce and difficult to share." The method still needs a gold query for every training question, so a reviewer can ask how it helps when annotations are scarce. The intended reading (each annotation yields more signal, because the model's own queries are checked against it) is never said.
3. **"No model or gold query is executed"** (l. 27-28) parses as "no model is executed". "Neither the model's queries nor the gold SQL is executed" says it.
4. **LoRA is credited with what FedAvg does.** l. 47-48: "Low-rank adaptation (LoRA) [13] lets the server combine what the clients learn by aggregating their adapters". Averaging is what combines; LoRA makes what is exchanged small. A reviewer from federated learning will notice.
5. **The research question carries a promise the limitations withdraw.** l. 40-43: "... while preserving database privacy across heterogeneous schemas and data distributions?" The Conclusion (l. 414-416) says adapter updates "can still reveal training information in the absence of differential privacy". A reviewer can set the two sentences side by side. "While keeping each database at its client" claims what the paper shows. The question also names the solution ("by exploiting ... preference optimization"), which makes RQ1 read as answered by construction; this is the advisor's wording, so it is noted here, not proposed as a change.
6. **Bullet 4 repeats the abstract nearly word for word.** l. 60-63: "... about half as many execution errors as FedAvg SFT on both benchmarks and improves EX in every evaluated client partition" against abstract l. 10-12. Published papers repeat the number (LESFT's 76.04% appears three times) but recast the sentence; CodeLutra's third bullet previews an analysis finding instead.
7. Fig. 1's caption uses N and M (l. 87-89) before Section 3 defines them. The figure itself defines N = 10; M is used only in the caption.

### 3. Verdict

Close. Reorder paragraph 1 into a chain, fix the two logic slips (l. 27-28, l. 47-48), and recast bullet 4.

---

## 2 Related Work

### 1. How the comparable papers do it

One subsection per line of work the method draws on. Inside each, works are grouped by idea, and each subsection closes with a sentence that ties the line to the paper: LESFT 2.1 "Therefore, our proposed LESFT framework leverages model splitting to overcome ..."; FedCCM 2.2.2 "The key difference between our FedCCM and these methods lies in ..."; FL4SP "Compared to FedNova, we use a more direct indicator". The thread of each subsection is a problem the line addresses (FedCCM 2.2: client drift, then the methods grouped by how they address it).

### 2. How ours compares

Reads like published related work: 2.2 and 2.4 are arguments, not lists. 2.2 splits execution at inference from execution in training and closes on what the method does with it (l. 84-86). 2.4 moves from DPO, to rebuilt pairs, to execution-labeled pairs, to federated preference methods, and closes on the method's position (l. 118-119). Zhang et al. now come with their finding (l. 96-98). Table 1 states the combination the method brings without a uniqueness claim.

Weak spots:

1. **2.3, paragraph 1, is still a string of unrelated facts.** l. 88-95: "OpenFedLLM limits the parameters trained and exchanged to LoRA adapters, and LESFT trains adapters on both sides of a split model [11,13,19]. FedAvg weights updates by local dataset size [4], and FedProx penalizes deviation ... Dirichlet partitioning varies the client label mix ... In image classification with such partitions, FedCO corrects for label skew ..." Five topics in five sentences under the heading "Federated Learning for Language Models": adapters, a split model, aggregation weights, a partitioning protocol, an image-classification method. Nothing tells the reader why each is here. The thread the paper needs is available: these methods change what is exchanged, how updates are weighted or how local training is regularized, and all of them keep the gold target as the client's supervision, which is what FedExec-SQL changes. With that thread, FedCO and FedProx become examples of one group, and the Dirichlet sentence moves to 4.2, where the partition is defined.
2. **2.1 closes on a restatement, and its middle sentence misleads.** l. 73: "Centralized training offers another way to adapt the generator." RAT-SQL, in the sentence before, is also trained centrally, so "another way" contrasts nothing. The closing sentence (l. 75-76, "In our setting, clients train the shared model with schemas and examples held locally") states the setting but not what this line of work leaves open (each of these systems trains where the data is pooled).
3. **2.4's middle closing sentence is circular.** l. 110-111: "Each approach uses training data and execution at the site where it builds the pairs." It means "all three train at one site that holds the data and databases"; as written it says pairs are built where they are built.
4. **2.5 does not read Table 1.** l. 121-123 is two sentences, and the second repeats the method description. FedCCM's positioning paragraph says in one sentence what separates the method from each group. One sentence that reads the table (the federated preference methods use fixed pairs and a fixed reference; the verifiable-reward methods use GRPO on math, code or agent tasks; FedExec-SQL rebuilds pairs from execution at the client each round and uses that round's model as reference) would let the table support a stated claim.
5. **A reviewer question Table 1 invites.** The PubSwap and Fed-GRPO rows also train on client-side correctness. A reviewer may ask why neither is a baseline. The table states the difference (GRPO, not pairwise; math, code, agents), so no sentence is needed, but the answer should be ready for the response letter.
6. Table 1 cells are still long ("Pairs from scored model responses or human preference data"); short labels scan faster.

### 3. Verdict

Close. 2.3 needs a rewrite around one thread; 2.1 and 2.5 each need one sentence.

---

## 3 Methodology

### 1. How the comparable papers do it

An opening paragraph on purpose and coverage (LESFT 3, FedCCM 4, CodeLutra 3), problem setup, an overview keyed to a figure, the components each with its reason before its equation (CodeLutra gives the likelihood-decrease argument before the NLL term; OpenFedLLM motivates each stage before its loss), and the algorithm. Values are left to the experimental setup.

### 2. How ours compares

Reads like a published method section, and is the cleanest section of the paper. The opening paragraph (l. 125-128) states the core idea: the current global model is both the source of samples and the shared reference. 3.2 walks through Fig. 2. Each component opens with its reason: sampling (l. 165-166, "exposes the candidate queries it can produce before the clients update it"), M pairs (l. 184, "To give each qualifying question equal weight"), rebuilding (l. 190), the reference (l. 195-197), the NLL term (l. 199-202, the same argument as CodeLutra). Notation is consistent and Algorithm 1 matches the text. All values have moved to 4.3.

Weak spots (all local):

1. **The rows condition has its rule here and its reason elsewhere.** l. 182: "A question qualifies if its database contains rows and both execution labels occur among its samples." The reason (different queries agree on empty results) is in 4.2 (l. 241-242), and there it is stated only for Spider training databases. A reader of 3.6 wonders why the condition exists; a reader of 4.2 wonders whether it applies to BIRD. One clause of reason at Eq. (7) and the Spider fact alone in 4.2 would settle both.
2. **Eq. (10) uses ℓ before Eq. (11) defines it,** and the sentence between (l. 203-204, "The loss ℓ(θ; x, y+, y−) scores full outputs, summing each sequence log-probability over its response tokens") is hard to parse. Defining the pair loss first and then averaging, as CodeLutra and OpenFedLLM do, reads in the natural order.
3. **"neither loss term"** (l. 192) refers to the DPO and NLL terms, which 3.7 introduces after it.
4. **3.3's heading does not match half its content.** "Federated Model Initialization" holds the LoRA definition and the warm-up SFT objective (l. 159-163); the warm-up is a training stage. A reader looking for the warm-up in the headings does not find it. If the heading is fixed by the outline, one opening clause ("The model is initialized in two steps: a shared zero adapter, then Tw rounds of FedAvg SFT") makes the heading true.
5. l. 152: "builds M pairs per question with suitable samples": "suitable" is vague where 3.6 is exact; "with both labels" says it.

### 3. Verdict

Reads like the published papers. Five local fixes.

---

## 4 Experimental Setup and Results

### 1. How the comparable papers do it

Setup: datasets, baselines with the role each plays (LESFT 4.2: centralized SFT "reflects the upper-bound performance"; FL4SP), metrics, implementation in prose. Results: each paragraph opens with a claim, gives one or two numbers (level and gain), and ends with what it indicates (LESFT 4.3.1, "This outcome validates the generalizability of our approach"; FL4SP, "which indicates that training set size is an important factor"; CodeLutra, "This ablation confirms that including negative samples is critical"). A number is stated where its claim is made and not again. When an effect is uneven, they lead with the supported claim and let the table carry the unevenness (FedCO: "Although the performance improvements diminish somewhat at α = 0.1 and α = 0.5, FedCO consistently leads"). Overhead is framed as a trade-off (LESFT; FedCCM 5.6). The Discussion gives the mechanism and closes with a broad statement (FedCCM 5.6: "Overall, FedCCM provides a promising solution ...").

### 2. How ours compares

Reads like published work: the RQ organization; baselines each with a stated role (l. 282-292, as LESFT 4.2 does); the claim-first openings of most results paragraphs (l. 308, l. 322, l. 325, l. 350, l. 363, l. 369, l. 379); the RQ3 trade-off framing (l. 350-351) and the compute-matched comparison (l. 356-359); the one-site comparison read as "accuracy close to that of pooling the data" (l. 382-383); Table 7 with one Δ convention and named groups. The setup subsections are complete and in the order of the comparable papers.

Weak spots, setup:

1. **α is explained in words a reader cannot use.** l. 246-247: "A smaller concentration α makes shares within each tier more uneven in the symmetric Dirichlet." "Shares" of what, held by whom? FedCO says what a small α does to a client ("each client sees only a few classes"). Here: a smaller α concentrates each difficulty tier's databases on fewer clients.
2. **A sentence that reads as a template slip.** l. 262-263: "A warm-up round uses 1 local epoch and a preference round uses 1." Say "Each round trains for 1 local epoch."
3. l. 255: "The Qwen2.5-Coder evaluation prompt adapts the format of ..." implies DeepSeek-Coder uses another prompt; if it does not, drop "Qwen2.5-Coder".
4. l. 278-279 points to an Availability statement that reads "To be completed" (placeholder, noted for submission).

Weak spots, results:

5. **The level is restated in every subsection.** 48.76% appears in the text at l. 309, l. 318, l. 335, l. 357 and l. 394, and 78.20% at four of the same places. FedCO states 73.64% once in its results; later paragraphs carry gains. After l. 309, each paragraph should carry only the comparison it makes (over Centralized SFT, over FedAvg SFT at T + 1, over training on gold SQL).
6. **"At the default seed" leads RQ1.** l. 308-311 gives the seed-0 gain (6.19) before the 3-seed mean (5.02), as in the abstract. Same fix: the mean first, the per-seed significance after it.
7. **A paragraph about the baseline breaks the RQ1 argument.** l. 314-317 (P 4.6.1.2): "On both benchmarks, FedAvg SFT retains nearly all the accuracy of SFT on pooled data ... the shared FedAvg SFT model also improves on every Local SFT model." The paragraph has no sentence about the method and draws no conclusion, so the reader does not know why it is there. Its point is the strongest framing the paper has: pooling the data adds under one point over FedAvg SFT, while execution feedback adds five to six, so the limit is the training signal, not access to data. Merged with the next paragraph (l. 318-321) and stated in that order, it becomes a finding.
8. **"On the same client partitions, FedExec-SQL scores above pooled SFT"** (l. 318). Pooled SFT has no client partitions. "Trained on the same data" is what is meant. The paragraph then ends on a signpost (l. 320-321, "Section 4.7 examines the contributions of correct and rejected samples").
9. **RQ2 opens on a claim the evidence does not carry.** l. 334-335: "the largest gain among the 5-client partitions occurs under the strongest difficulty skew." The gains are 6.19 (α = 0.1), 5.87 (IID) and 4.57 (α = 0.5) at one seed, and the BIRD seed standard deviation in Table 2 is about one point. A 0.32-point lead over IID at one seed, with a non-monotonic middle value, is a sentence a reviewer will quote and refute from the paper's own tables. The supported claim is the stronger one for RQ2 anyway: the gain is 4.6 to 6.2 points on every partition, including the most skewed, so heterogeneity does not erode it. FedCO's pattern ("consistently leads" across α) is the model.
10. **The alignment paragraph does not say why alignment matters, and ends on its weak round.** l. 342-348 reports cosines of 0.31 and 0.27 against near zero, then "Alignment is weaker in the second preference round (Table 5). The first-round results show that updates learned from different databases can move the adapter in similar directions." A reader from Text-to-SQL does not know why a cosine between client updates is evidence about heterogeneous clients; one sentence (aligned updates cancel less when averaged, so the global model keeps more of what each client learned) gives it meaning, as FL4SP's training-loss analysis does ("which means the global model can get close to the client's local optimum more quickly"). Round 4 (0.05 against 0.03) is where the table shows the effect gone; the closing "can move" is a modal that reads as a concession. Either give the reason for the drop (after the first round fewer questions still yield pairs, or the clients' errors have already been corrected; only if the authors can show it) or end on the first-round finding and let the table carry round 4.
11. **Ablation variants are used before they are introduced, under three names.** Table 5 (in RQ2) uses "FedAvg SFT, preference-round settings" and "No preference term", defined only in its caption; the text at l. 345-346 calls the second "training with the NLL term alone"; 4.7 calls it "changing the target from gold SQL to correct samples" (l. 364). Similarly "Centralized SFT", "pooled SFT" and "SFT on pooled data" (l. 314, l. 318), and "one-site training", "Preference rounds at one site", "pooled preference training at one site" (abstract). One name per variant, defined at 4.4 or at first use, removes the decoding.
12. **The warm-up result switches metric to rescue a small effect.** l. 375-378: "leaving gains of 3.06 and 0.18 points for the full method. The benefit on Spider is clearer in TS, which rises on each set evaluated with the official suite (Tables 7 and 3)." Read by a reviewer, "clearer in TS" is metric selection after the fact, and Table 3 shows the no-warm-up variant ahead in EX on Spider-Realistic (71.26 against 70.47). State the two results as results: on BIRD dev the warm-up adds 3.06 points; on Spider it adds 3.2 to 5.1 TS points across the three suite sets. Also, Table 7 places "No warm-up rounds" under "Preference construction", and Table 3 places it in the RQ1 table; the warm-up is neither preference construction nor an RQ1 comparison.
13. **RQ4's paragraphs do not name the components RQ4 asks about.** RQ4 names execution feedback, preference construction and federated aggregation, and Table 7 is grouped by them, but the first paragraph (l. 363) opens "Both sides of the preference pair contribute" and the aggregation paragraph opens with a definition (l. 386, "Pair-count weighting gives each client's update weight in proportion to the number of pairs it trained on", already in 3.8). LESFT's ablation names the component in each opening ("The analysis next isolates the contribution of the core dual-path mechanism"). Also l. 366: "It reduces execution errors" has no clear antecedent.
14. **A dangling paragraph.** l. 384-385 describes a Table 7 row and gives no result. It is waiting on a `??` row, but as written it is the only paragraph in Section 4 without a claim.
15. **RQ3 states the cost without its cause.** l. 353-355: labeling takes 65.6 CPU minutes per client on BIRD and 1.1 on Spider; "The local cost of obtaining the preference signal thus depends strongly on the dataset." A 60-fold difference invites "why?"; one clause (the size of the BIRD databases and the queries that run to the time limit, if that is the cause) answers it. l. 360-361, "The accuracy improvement therefore remains when FedAvg SFT has more communication rounds and, on Spider, a larger GPU budget", is written as an answer to an objection; "At matched or greater GPU time for FedAvg SFT, FedExec-SQL leads by 5.80 points on BIRD dev and 4.28 on Spider test" states it as a result.
16. **The Discussion recaps numbers and ends on a modal.** l. 393-394 restates 5.67/3.12 and the levels a fifth time; l. 396 "Warm-up helps supply correct samples" is a mechanism no printed number shows (the number of qualifying questions with and without warm-up would). The section ends on "show that the global model can learn from these local comparisons" (l. 401-402). LESFT 5 and FedCCM 5.6 give the mechanism without new numbers and close on what the framework provides.
17. **Heading levels.** RQ1 to RQ3 are 4.6.1 to 4.6.3 under "Results"; RQ4 is 4.7 at the level above. A reader scanning the headings sees three RQs inside Results and one outside.
18. Layout: l. 328 is set with wide word spacing before "On Spider test" (the long model names force the line); a rephrase or a line break fixes it.

### 3. Verdict

Close. The setup reads like the published papers; the results need one pass that states each number once, leads with the seed mean, replaces the RQ2 opening claim, and fixes the variant names and the warm-up paragraph.

---

## 5 Conclusion

### 1. How the comparable papers do it

Problem and contribution in fresh words, main result and the analysis findings (LESFT: "Our ablation studies further demonstrate ..."), limitations framed in one or two sentences and tied to future work (FedCCM; FedCO; FL4SP), and a closing statement of what the work opens. LESFT about 260 words, FedCCM about 190.

### 2. How ours compares

Reads like a published conclusion. P 5.1 summarizes the result and the analysis findings (pooled SFT, rejected samples, one-site training). P 5.2 opens with a topic sentence ("The supervision is limited by the data clients can execute against") and groups requirements, cost, scope and privacy, which is the advisor's place for limits. P 5.3 gives extensions, several tied to the limits above.

Weak spots:

1. l. 407: "The advantage extends across the evaluated partitions and over SFT on pooled data." "Extends over" pooled SFT is the wrong verb for "exceeds"; "evaluated" again.
2. l. 418-419: "Checks across several versions of a local database could improve labels as databases change." Two ideas merge: checking a query on several database versions (which addresses the false-positive label at l. 412-413) and adapting to databases that change. As written it ties the fix to the wrong problem.
3. l. 419: "Pair-quality weighting" appears nowhere else in the paper.
4. The closing statement (l. 421-422, "The results establish local query execution as a way for organizations to improve a shared Text-to-SQL model ...") is the last sentence of the extensions paragraph, so the paper's verdict on itself sits after "federated reinforcement learning with execution rewards offer other ways". FedCO gives its summary its own short paragraph; moving the sentence to close P 5.1, or setting it apart, lets it read as the conclusion.

### 3. Verdict

Reads like the published papers. Three sentence fixes and one move.

---

## 4. Status of the earlier assessment's points (2026-12-11_voice_assessment_report.md)

### Resolved

- Abstract: problem sentence (item 1), method at the level of the idea (2), absolute EX values (3), narrow closing sentence (6), length.
- Introduction: SFT limitation stated as a limitation (2), "addressing heterogeneous" removed from the question and the schema-independence property stated at l. 31-34 (3), contribution bullets 2 and 3 now give purposes (4), method paragraph no longer ends flat (5).
- Related Work: three identical scope closings replaced by closings tied to the method (2, mostly), 2.4 ends on the method's position (3), "the only method in Table 1" removed (4), Zhang et al.'s finding given (5).
- Methodology: core idea stated up front (1), 3.2 walks through Fig. 2 (2), values gathered in 4.3 (3), Kaiming moved out (part of 4), Spider rule moved to 4.2 (5), typo fixed (6), reasons for rebuilding and for the round reference given (7).
- Section 4: garbled sequence-limit sentence fixed (2), baseline roles stated (3), significance stated once (5), labeling cost given as numbers in a trade-off (8), FedDPO ablation opening now a clear claim with table cells (9), Table 7 one Δ convention and grouped (10), "rebuild" used consistently (part of 11), 4.7 labeled RQ4 (12), TS explanation removed from the discussion (part of 6).
- Conclusion: summary now includes the analysis findings (1), LoRA sentence gone (2), limitations framed with a topic sentence (3), ending on a broad statement (4, though placed inside the extensions paragraph).

### Remain

- Abstract item 4 (the one-site finding is still a dense noun phrase, l. 12-14) and item 5 ("evaluated", l. 11; also l. 63, l. 407).
- Introduction item 1 (paragraph 1 still not a chain; the 0.5-1.5B sentence remains) and item 6 (bullet 4 still near-verbatim with the abstract).
- Related Work item 1 (2.3 paragraph 1 unchanged in substance), item 6 (2.1 closes flat), Table 1 wordy cells.
- Methodology item 4 (3.3 heading still covers the warm-up stage).
- Section 4 item 1 (partition design now has a reason, but α is still not explained in usable words), item 4 in part (the "training signal is the limit" reading from pooled SFT is still not stated; P 4.6.1.2 states the fact alone), item 6 in part (the Local SFT fact sits in a paragraph of its own), item 7 (the alignment paragraph still gives no reason alignment matters and still turns on round 4), item 11 in part (new drift in variant and baseline names), item 13 in part (the discussion opens with a claim but recaps numbers).

### New problems introduced by the changes

1. **Seed-0 headline.** Adding absolute values (earlier item 3) brought in "At the default seed" and the seed-0 BIRD gain (6.19) ahead of the mean (5.02) in the abstract and in 4.6.1. Seed 0 is the best seed for the gain in Table 2.
2. **Over-correction on levels.** The level was missing before; now 48.76% is stated five times in Section 4 and 78.20% four times.
3. **RQ2 overclaim.** The earlier recommendation "The gain is largest under the strongest heterogeneity" became the opening sentence of RQ2 (l. 334-335). The evidence (6.19 against 5.87 at one seed, 4.57 between them) does not carry it, and it is now the most quotable sentence in the results. The earlier point should have been "the gain does not shrink under the strongest heterogeneity".
4. **Rule and reason split.** Moving the Spider empty-database sentence to 4.2 left Eq. (7)'s rows condition without its reason in Section 3.
5. **Metric switch in the warm-up ablation** ("The benefit on Spider is clearer in TS", l. 377), new with this draft.
6. **New awkward sentences:** "A warm-up round uses 1 local epoch and a preference round uses 1" (l. 262-263); "On the same client partitions, FedExec-SQL scores above pooled SFT" (l. 318); "achieve comparable EX to" (l. 379); "extends ... over SFT on pooled data" (l. 407).
7. **Heading asymmetry:** labeling 4.7 as RQ4 (earlier item 12) left RQ4 one level above RQ1 to RQ3.
8. **"Preserving database privacy"** in the reworded research question (l. 42) now stands against the limitations sentence on adapter leakage (l. 415-416).

---

## The changes that would most improve the paper now, in order of effect

1. **One pass over the results prose of 4.6 to 4.8.** Lead RQ1 (and the abstract) with the 3-seed BIRD mean, state each level once at l. 309 and carry only gains afterwards; merge P 4.6.1.2 into P 4.6.1.3 so the pooled-SFT fact becomes the finding it supports (pooling adds under one point, execution feedback five to six); replace the RQ2 opening with the supported claim (4.6 to 6.2 points on every partition, the most skewed included); state the warm-up result per benchmark without the metric switch; open each RQ4 paragraph with the component it measures; drop the recap numbers from 4.8.
2. **Give the alignment analysis its meaning or move it.** Add the sentence on why aligned client updates matter for averaging, and end the paragraph on the first-round finding; introduce the two ablation variants before Table 5 uses them and give each one name throughout (same for Centralized SFT and the one-site variant).
3. **Rewrite Related Work 2.3 around one thread** (these methods change what is exchanged, how updates are weighted or how local training is regularized; all keep gold-target supervision), move the Dirichlet sentence to 4.2, and add one closing sentence to 2.1 and one reading sentence to 2.5.
4. **Reorder Introduction paragraph 1 into a chain** (setting, need for a small self-run model, federated training, then the SFT limitation), drop or fold in the 0.5-1.5B sentence, fix "No model or gold query is executed" and the LoRA sentence at l. 47-48, and recast bullet 4 so it does not repeat the abstract.
5. **Local sentence fixes** across sections: the rows condition's reason at Eq. (7); Eq. (10)/(11) order; α in usable words; l. 262-263, l. 318, l. 379, l. 407, l. 418-419; the closing statement of the Conclusion out of the extensions paragraph; "evaluated" at l. 11, l. 63, l. 407.
