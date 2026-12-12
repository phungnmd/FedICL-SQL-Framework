# Paragraph argument plan

Step 1 for main-session review. Notes for the rewrite. All references use the source markers, and the evidence lists distinguish numbers intended for prose from numbers that stay in a float.

## Abstract

### 00, move 2

- **Point** Better EX across the measured BIRD partitions, fewer execution errors on both benchmarks, and the same upload as FedAvg SFT.
- **Chain** From the SFT gap in move 1, locally check broadcast-model samples against the gold result → pair correct with incorrect samples of the same question → use the broadcast model as reference so the contrasts concern the current model, with the likelihood term reinforcing correct samples → BIRD mean and Spider test EX gains at equal rounds → fold the measured BIRD partition result into the accuracy finding → about half the execution errors and unchanged per-client, per-round upload → close on learning to avoid execution errors within the existing upload budget.
- **Evidence** Table 2, BIRD: `\fact{seeds.k2.mean}`, `\fact{seeds.fedavg.mean}`, `\fact{seeds.n}`, `\fact{seeds.gap.mean}`. Spider: `\ex{spider}{k2}{4}`, `\ex{spider}{fedavg}{4}`, `\gap{spider}{fedavg}{4}{k2}{4}`. Table 2 Err cells `\nerr{bird}{fedavg}{4}`, `\nerr{bird}{k2}{4}`, `\nerr{spider}{fedavg}{4}`, `\nerr{spider}{k2}{4}`; Table 4 completed comparisons in 4.6.2.1/2 below (D3/D6); Table 6 `\fact{cost.bird.adapter_mb}`, `\fact{cost.spider.adapter_mb}` for the common adapter. Partitions, error reduction, and upload use words.
- **Links** Takes up move 1's uncorrected queries and previews the motivation in 1.3. Keep 5.1's broader closing on data isolation, with the abstract closing on the practical result.
- **Move** Replace the separate likelihood sentence and generic closing. Centralized SFT stays in the Introduction and results.

## 1. Introduction

### 1.3, SFT comparison

- **Point** FedAvg SFT is close to Centralized SFT on the same training set, while execution errors remain a concrete problem.
- **Chain** 1.2's sites can train together → both SFT objectives still imitate gold SQL → check whether the distributed setup costs EX: pooled Centralized SFT gains less than one point on each benchmark → FedAvg SFT still leaves many BIRD dev execution errors → training loss offers no direct correction for these outputs because neither the model's generated queries nor gold SQL are executed for that loss.
- **Evidence** Table 2, `\gap{bird}{fedavg}{4}{central}{3}`, `\gap{spider}{fedavg}{4}{central}{3}` establish the verbal bound and print as prose values only in 4.6.1.2. BIRD dev at `\setting{rounds.total}`: `\nerr{bird}{fedavg}{4}` of `\fact{questions.bird}`. The count is Table 2 Err; the denominator is currently in 4.2.1. For the float rule, put that existing denominator macro in the Table 2 caption in step 2 if approved. SFT protocol in 01_checks and Eq. (3); retain both benchmark citations.
- **Links** From 1.2's reason to federate → to the Figure 1 example of what a client could learn by running a query.
- **Move** Split off the figure example and move the exact EX gaps out of the Introduction. A5 compares pooling with distributing the same gold SQL, so the SFT objective establishes the missing feedback and the error count establishes its practical relevance.

### 1.3, Fig. 1 example

- **Point** A query that runs can still answer a different question, and its result exposes that distinction to the client.
- **Chain** Residual execution errors motivate checking outputs → use the other failure mode in Fig. 1: the candidate counts matching rows while the gold query retrieves the stored page total → same database gives the comparison a meaning.
- **Evidence** Fig. 1, panel B, SQL 2 and the gold-result row. No result values transcribed into prose.
- **Links** From the aggregate SFT evidence → to 1.4's setting-level constraints on obtaining and learning from these comparisons.
- **Move** Give the example its own paragraph within 1.3. Figure, caption, and label stay.

### 1.4

- **Point** The setting constrains where feedback can be obtained and how a shared model can use it.
- **Chain** Schemas, questions, and results can be sensitive → keep checks local → successful execution alone leaves correctness unresolved → evaluating the returned result requires the appropriate database and expected answer → schemas, workloads, and question distributions differ → local objectives can give different updates → if learning from query comparisons, combine learning across sites without pooling the underlying evidence.
- **Evidence** Fig. 1 for execution versus correctness; 4.2.1/4.2.2 for the data roles and heterogeneity in the study; CLAIMS limits 1 and 6. No result numbers.
- **Links** Generalizes from the example in 1.3 → gives the constraints used to assess the three research lines in 1.5.
- **Move** Pair construction and the reference stay in 1.6 and Section 3. No observed drift or claimed heterogeneity mechanism here.

### 1.5

- **Point** Existing lines cover parts of the problem and leave a specific research question for federated Text-to-SQL.
- **Chain** Centralized execution-based preference training addresses how to form a comparison but assumes colocated data and databases → federated Text-to-SQL relaxes colocation but still trains on local gold SQL; federated preference learning presupposes an available preference dataset → the cited execution-guided methods use outcomes for inference or centralized rewards, leaving the training use of execution when database access is local unresolved → end directly on the advisor's verbatim question.
- **Evidence** Centralized preference: `rafailov2023dpo`, `zhai2025excot`, `tao2024codelutra`. Federated training: `zhang2023fl4sp`, `ye2024openfedllm`. Execution-guided Text-to-SQL: `ni2023lever`, `papicchio2025think2sql`, `yao2026arctic`. Use the supported facts in 01_checks and 02_related_rows. No numerical claims or universal absence claim.
- **Links** Apply 1.4's constraints to prior work → 1.6 answers the resulting question.
- **Move** Per-paper descriptions and FedDPO's fixed reference belong in Section 2. Drop the gap sentence that rephrases the research question.

### 1.7, bullet 3 (adjacent)

- **Point** The federated schedule gives clients feedback tied to the same round's global model.
- **Chain** Shared warm-up → round-specific pair and reference renewal from the same broadcast model → local preference optimization → server combines the returned adapters.
- **Evidence** Fig. 2, Algorithm 1, Sections 3.4, 3.7 and 3.8; contribution 3 in CLAIMS. No values.
- **Links** From bullet 2's supervision source → to bullet 4's empirical findings.
- **Move** Put upload parity in bullet 4 once. This changes the placement recorded in CLAIMS, within the same E1 bound.

### 1.7, bullet 4

- **Point** Higher EX on both benchmarks and across the completed BIRD partitions, fewer execution errors on the main comparisons, and unchanged upload size.
- **Chain** Headline EX gains against FedAvg SFT at equal rounds → fewer execution errors on the same benchmark comparisons → gain on each BIRD partition with a completed comparison → equal per-client, per-round upload.
- **Evidence** Table 2 `\fact{seeds.gap.mean}` (mean over `\fact{seeds.n}` BIRD dev seeds) and `\gap{spider}{fedavg}{4}{k2}{4}`; same Err cells as the abstract. Table 4 completed rows (D3/D6); Table 6 common adapter upload (E1). Only the two EX gain values in the bullet.
- **Links** Outcome of bullets 1–3's design → roadmap and the evidence in Section 4.
- **Move** Replace the account of what was measured. Computation stays in RQ3.

## 2. Related Work

### 2.2.2

- **Point** Execution can train the generator when the training site can run candidates on the relevant databases.
- **Chain** 2.2.1 uses execution to select or revise outputs with a fixed generator → Think2SQL, Arctic-Text2SQL-R1, and Reasoning-SQL turn execution into GRPO rewards → running the candidates requires access to the training databases → under this centralized setup the reward computation assumes access a single site lacks when databases stay with different organizations.
- **Evidence** Existing three GRPO citations and their 02_related_rows facts. No numbers.
- **Links** From inference-time use in 2.2.1 → why the location of training matters in 2.3; leave how to construct preferences to 2.4.
- **Move** Remove the method comparison here. Its position belongs in 2.5.1.

### 2.3.1 / 2.3.2

- **Point** Federated methods make separate choices about local updates, their aggregation, and the parameters trained and exchanged.
- **Chain** FedAvg establishes dataset-size weighting → heterogeneous client data make the local update and its weight separate design choices → FedProx constrains local deviation, and FedCO corrects both local training and aggregation in its image-classification setting → for language models, update size is another concern → OpenFedLLM trains and exchanges LoRA adapters, and LESFT also uses adapters within a split client/server model.
- **Evidence** `mcmahan2017fedavg`, `li2020fedprox`, `wu2026fedco`, `hu2022lora`, `ye2024openfedllm`, `huang2026lesft`; fact rows on dataset weighting, proximal penalty, FedCO label/feature correction and aggregation, and the two uses of LoRA. Dirichlet partitions only in describing FedCO here; 4.2.2 owns the split used by this study.
- **Links** From 2.2.2's centralized access assumption → to 2.3.3's case of federated supervision on SQL.
- **Move** Put FedAvg before the variants. Keep both of FedCO's changes. Reserve the gold-target consequence for Zhang et al., since the whole subsection does not share a Text-to-SQL gold target.

### 2.3.3

- **Point** In Zhang et al., changing client weights improves exact match while supervision remains the local gold SQL.
- **Chain** Apply the update-weight distinction to their single-domain clients → loss-reduction reweighting narrows the centralized exact-match gap → the local target is still gold SQL → their objective leaves the model's own query results unevaluated as supervision.
- **Evidence** `zhang2023fl4sp`, 02_related_rows T and the Zhang et al. row in Table 1. Qualitative result in exact match, no inherited adapter claim or prior-paper numbers.
- **Links** Makes 2.3.1/2's distinction concrete → 2.4 examines objectives that can learn from a comparison of outputs.
- **Move** Remove the existing method sentence. In 2.5.1, attribute weighted averaging to FedAvg and treat LoRA as this method's update representation.

### 2.4.4, existing-preference group

- **Point** These federated preference methods depend on preferences the clients already hold.
- **Chain** FedDPO uses the client-held data with a fixed reference → FedPDPO and pFedDPO change which parts are personalized with fixed datasets → FedBiscuit learns selectors at clients and uses them for server-side DPO → access to preferences remains a prerequisite, so this group does not explain how SQL clients would obtain comparisons from their databases.
- **Evidence** Existing fact rows for `ye2024openfedllm`, `zhu2026fedpdpo`, `jiang2026pfeddpo`, `wu2025fedbiscuit`. Fixed reference specifically for FedDPO; server-side DPO specifically for FedBiscuit.
- **Links** After 2.4.3's execution-labeled pairs at one site → to federated methods that can obtain feedback from outcomes.
- **Move** Separate the first group into its own paragraph under 2.4.4 as in the outline.

### 2.4.4, verifiable-outcome group

- **Point** Verifiable outcomes provide federated supervision in other tasks, with objectives that do not use query pairs.
- **Chain** When the outcome itself can be checked, PubSwap and Fed-GRPO use correctness as GRPO rewards → Fed-SE instead trains on successful local trajectories by maximum likelihood → those studies address math, medicine, code, or agent tasks and leave pairwise training from verified SQL outcomes open.
- **Evidence** `nayak2026pubswap`, `guo2026fedgrpo`, `chen2025fedse`; 02_related_rows and Table 1 fact rows. No numbers.
- **Links** Alternative to the stored preferences in the preceding paragraph → both groups can now be compared with the Text-to-SQL rows in Table 1.
- **Move** Delete the method recap. Keep the Fed-SE description here alone.

### 2.5.1

- **Point** Table 1 places FedExec-SQL at the intersection of federated Text-to-SQL and locally verified preference supervision.
- **Chain** Read by groups: local gold targets for existing federated Text-to-SQL, existing comparisons for federated DPO, and rewards or successful trajectories for verifiable-outcome work → the Text-to-SQL comparison identifies the change in supervision while weighted averaging remains the aggregation principle → within these rows, FedExec-SQL is the Text-to-SQL method using client execution labels and building pairs and a common reference around each round's broadcast model.
- **Evidence** Table 1 task, supervision, objective, pair, and reference columns; 02_related_table1_rows. Limit 5 applies; no numbers.
- **Links** Resolves the gaps closing 2.2–2.4 → Section 3 explains how the execution label becomes part of a federated update.
- **Move** Replace the row-by-row list with a group reading. No second Fed-SE description and no new priority claim.

## 3. Methodology

### 3.0

- **Point** A local database turns the shared model's own outputs into training comparisons for the next global model.
- **Chain** Warm-up uses gold SQL as target and helps supply correct candidates → the broadcast model then produces the candidate queries clients can judge on their own databases → correct and incorrect results for a question become a training comparison → the sampling model also anchors the preference change for every client in that round → aggregate the local changes into the next global adapter.
- **Evidence** Fig. 2 and Eqs. (3)–(12), with B5 only for the verbal rationale. No hyperparameters or results here.
- **Links** Expands 2.5.1's position into the method's logic → 3.1 defines the client data and the criterion used by the checks.
- **Move** Fill the sample-to-pair step and preview the warm-up. Leave the precise reference definition in 3.7.1.

### 3.5.1

- **Point** The gold result on the client's database is the test for a usable execution label.
- **Chain** Candidates from 3.4 can express the same answer with different SQL → judge execution by the benchmark's result comparison on the local database → run read-only to protect the data → require an executable gold query within the limit because otherwise the comparison has no gold result → exclude a truncated completion because it is an incomplete output → a match is correct; a different result or extraction/execution failure or timeout on a complete candidate is incorrect → express the label with the existing EX indicator.
- **Evidence** Fig. 1, Eq. (5) `eq:label`, benchmark rules in 4.5.1, 03_checks and CLAIMS limit 1. No new counts or settings. Correct refers to the label under this test.
- **Links** From the sample multiset in 3.4.1 → to the labeled multisets in 3.5.2.
- **Move** Put the test and the reasons before the rules. Pair eligibility and the empty-database rule stay in 3.6.1.

### 3.5.2

- **Point** Only labeled draws enter the two candidate multisets that pairing can use.
- **Chain** Apply the EX label to each usable draw → collect defined positives and negatives, preserving multiplicity → questions with both kinds of labeled sample can be considered for pairing.
- **Evidence** Eq. (6) `eq:label-sets` and Eq. (7) `eq:qualifying`; no counts.
- **Links** From the label rule in 3.5.1 → gives 3.6.1 its input and leaves that paragraph to give the full eligibility rule.
- **Move** Keep the existing equation and notation.

## 4. Experimental Setup and Results

### 4.4.2

- **Point** FedDPO starts with the same execution-labeled data so the comparison tests the preference schedule and objective.
- **Chain** Local training datasets supply gold SQL rather than a separate preference dataset → feed the actual first-round execution-labeled pairs to both setups → common warm-up model, first-round pairs, reference and hyperparameters → first round differs by omitting NLL; later FedDPO keeps that initial pair set and reference and still uses its DPO-only loss → later re-pairing is part of the comparison.
- **Evidence** A6/B10, Table 7 FedDPO and shared-start rows; `\setting{rounds.warmup}` and `\setting{rounds.total}` already carried by the comparison. Existing OpenFedLLM citation for the objective and fixed-reference design.
- **Links** From 4.4.1's control conditions → defines the baseline against which 4.4.3 removes one component at a time.
- **Move** Add the reason and distinguish identical first-round data from later renewal. Published FedDPO's input data stay described in 2.4.4.

### 4.4.3, ablation controls

- **Point** Each Table 7 comparison has a defined change and starting condition.
- **Chain** Execution-feedback block: same federated start and preference-round settings → FedAvg SFT at the preference-round settings uses gold SQL; No preference term uses NLL on correct paired samples → construction block: Fixed pairs and reference keeps first-round pairs/reference and retains NLL; No NLL term still renews both; No warm-up rounds begins preference training directly from the pretrained model at equal total rounds → aggregation block: one site pools only the preference stage after the shared warm-up; each BIRD client alone instead starts with local SFT and has no aggregation; weighting alternatives re-average the same first-preference-round adapters.
- **Evidence** Table 7 block and row names, B4/B5/B6/B7/B9/B10/B11 and R15 setup. `\setting{rounds.total}`, `\setting{onesite.epochs}`, and \(T-T_w\) where needed; no outcome values.
- **Links** Uses the FedDPO definition just above → gives 4.5 the scoring protocol to apply and 4.7 named controls to interpret.
- **Move** Replace the blanket shared-warm-up statement with group-specific starts. Put full definitions here and leave the results to 4.7.

### 4.6.1.1

- **Point** The method improves EX on both benchmarks at equal round counts.
- **Chain** Give the verbal RQ1 answer → lead the evidence with the BIRD dev mean → state the Spider test result directly → tie the main BIRD setting in the round plot and later comparisons to the matching Table 2 row → close on gains across difficulty levels and the headline significance.
- **Evidence** Same BIRD mean and Spider EX and gain macros as the abstract. Table 2 and Fig. 3 `\gap{bird}{fedavg}{4}{k2}{4}` for the main BIRD row if needed to bridge the seed mean; `\setting{seed}` belongs in the float convention. Table 2 difficulty columns, A1/A3 and the Holm-adjusted tests in the extended results; keep significance qualitative here.
- **Links** Applies 4.5's metric to the headline comparison → 4.6.1.2 checks the SFT pooling comparison and the separate method comparison.
- **Move** Drop the single-seed phrasing. Keep the headline evidence and its existing scope.

### 4.6.1.2

- **Point** Splitting the training data leaves FedAvg SFT within one point of Centralized SFT, and FedExec-SQL scores above Centralized SFT on both benchmarks.
- **Chain** Same gold-SQL dataset, pooled Centralized SFT versus distributed FedAvg SFT → small difference on each benchmark → separately compare model EX, FedExec-SQL versus Centralized SFT → both gains at the tested settings. No attribution of either gap to a source of supervision in isolation.
- **Evidence** Table 2 `\gap{bird}{fedavg}{4}{central}{3}`, `\gap{spider}{fedavg}{4}{central}{3}`, `\gap{bird}{central}{3}{k2}{4}`, `\gap{spider}{central}{3}{k2}{4}`. A5 supports significance here if kept, with the tests in the existing extended-results table.
- **Links** Adds the pooling comparison to RQ1 → 4.6.1.3 examines what happens with another round of SFT from the warm-up.
- **Move** Local SFT clause to 4.6.2.3. The FedDPO comparison already has its numbers in 4.7.2; leave FedProx SFT in Table 2. Keep the existing Table 2 caption as the carrier of the FedExec-SQL versus Centralized SFT gaps.

### 4.6.2.1 / 4.6.2.2, combined

- **Point** The method improves BIRD dev EX in each completed varying-skew and client-count comparison.
- **Chain** Answer RQ2 in words → positive gains across IID and both Dirichlet skews at the smaller client count, with the range → gain also on the larger full-participation partition with the same weaker skew → describe the additional settings by what they vary, partial participation on the same partition and a further client count at the same concentration. No direction assigned to those rows.
- **Evidence** Table 4 `\gap{bird}{fedavg_a05}{4}{k2_a05}{4}` to `\gap{bird}{fedavg}{4}{k2}{4}` at `\fact{split.bird.a0.1.k5.clients}` clients; IID's internal cell `\gap{bird}{fedavg_iid}{4}{k2_iid}{4}`; `\gap{bird}{fedavg_a05k10}{4}{k2_a05k10}{4}` at `\fact{split.bird.a0.5.k10.clients}`. Partition concentrations from `\fact{split.bird.a0.1.k5.alpha}` and `\fact{split.bird.a0.5.k5.alpha}`. Additional settings only: Table 4 Clients and In a round, including `\fact{split.bird.a0.5.k20.clients}`. D3/D6.
- **Links** RQ1's main-partition result → test across the BIRD partitions → then assess the shared model against separate local models and look at the updates.
- **Move** Merge the two short paragraphs. Drop the repeated Centralized SFT claim. No ordering of gains by skew or inference about participation.

### 4.6.2.3 (moved comparison)

- **Point** On the main BIRD partition, the shared FedAvg SFT model exceeds the EX of every Local SFT model.
- **Chain** RQ2 has compared shared models across partitions → add the within-partition comparison with training separately → compare FedAvg SFT with the upper end of the Local SFT range.
- **Evidence** A7, Table 2, `\ex{bird}{fedavg}{4}` and the maximum in the Local SFT EX range. Verbal comparison only.
- **Links** From the effectiveness of shared training in 4.6.2.1/2 → examine agreement among client updates in 4.6.2.4.
- **Move** Take this one observation from 4.6.1.2. Keep it distinct from the pending client-only preference-training row.

### 4.6.2.4

- **Point** On the main partitions the method's updates align more than the controls' in the first preference round, with weaker alignment in the next.
- **Chain** Lead with the measured first-round result from the shared warm-up → contrast with another FedAvg SFT round and the weaker alignment of both controls → one clause on cosine as a directional measure → close the observation with weaker agreement in the next round. Put the meaning for averaging in 4.8.2.
- **Evidence** Table 5. First round `\fact{agree.bird.k2.r3}`, `\fact{agree.spider.k2.r3}` against `\fact{agree.bird.sft.r3}`, `\fact{agree.spider.sft.r3}` (near zero) and the SFT-at-preference-settings and No preference term cells. Second `\fact{agree.bird.k2.r4}`, `\fact{agree.spider.k2.r4}` (weaker). Use those later cells for a verbal follow-up per D5's placement; the review requests both exact values, which the table already supplies.
- **Links** From the heterogeneous-partition findings to the direction of local updates → leaves their interpretation for the Discussion and cost for RQ3.
- **Move** Remove the opening geometry explanation. No claim that non-IID data cause the pattern, that the cosines explain EX, or that these comparisons cover FedDPO.

### 4.7.2

- **Point** Renewal and the NLL term account for the FedDPO gap differently on the two benchmarks.
- **Chain** Read the four combinations defined in 4.4.2/3, with the shared start → BIRD dev: the loss from dropping renewal and the loss from dropping NLL add to the gap when both are absent → Spider test: with either component present, the result is within the larger of the single-removal gaps, while the row lacking both is much farther below → the components' marginal gaps depend on which component is present in these runs.
- **Evidence** Table 7 preference-construction block, B1/B3/B10. BIRD `\gap{bird}{k2}{4}{fixed}{4}` (renewal), `\gap{bird}{k2}{4}{nonll}{4}` (NLL), `\gap{bird}{k2}{4}{feddpo}{4}` (both). Spider corresponding `\gap{spider}{k2}{4}{fixed}{4}`, `\gap{spider}{k2}{4}{nonll}{4}`, `\gap{spider}{k2}{4}{feddpo}{4}`; use the larger single-removal gap as the bound in prose. No numerical differences between non-method rows and no general interaction claim.
- **Links** 4.7.1 established the role of bringing rejected samples into training → this paragraph asks how the pair schedule and NLL affect that training → the next paragraph tests the start before pair construction.
- **Move** Read all four combinations together. Keep each numeric gap relative to the method.

### 4.7.2, warm-up (new distinct marker 4.7.2.1)

- **Point** Warm-up helps supply the correct samples that pairing requires and improves EX and official Spider TS in the specified comparisons.
- **Chain** A question without a correct sample cannot give a pair → warm-up makes that failure mode less common → at equal total rounds, give the EX gain on each main benchmark → TS gains on the three official-suite sets supply a separate result.
- **Evidence** Eq. (7) and 3.3.2 for pair eligibility, B5 for the design rationale in words. Table 7 `\setting{rounds.total}`, `\gap{bird}{k2}{4}{k0}{4}`, `\gap{spider}{k2}{4}{k0}{4}`. Table 3 caption `\tsgap{spiderdev}{k0}{4}{k2}{4}`, `\tsgap{syn}{k0}{4}{k2}{4}`, `\tsgap{realistic}{k0}{4}{k2}{4}`; state the TS direction in prose and keep the values in that caption once.
- **Links** Completes preference construction after the component comparison → 4.7.3 asks what happens when preference updates are combined differently.
- **Move** Add the marker. Leave interpretation of the TS evidence and its distinction from EX in 4.8.3. Fewer questions without correct samples does not imply more qualifying pairs on Spider.

### 4.7.3, shared-warm-up comparison and weights

- **Point** Federated preference rounds reach similar EX to preference training at one site from the same warm-up; the first-round result changes little under alternative weights.
- **Chain** Compare the two ways of running the preference stage with the same federated starting model → small gaps in opposite directions across the benchmarks → under this setup weighted adapter averaging keeps EX close to the pooled preference-stage comparison → separately hold the first-round client adapters fixed and change only the averaging weights → small EX changes indicate low sensitivity to the default weighting for those adapters.
- **Evidence** Table 7, B7 `\gap{bird}{k2}{4}{pooled}{4}` (federated higher) and `\gap{spider}{k2}{4}{pooled}{4}` (one site higher); B6 first preference round `\fact{weights.bird.ex_max}`, `\fact{weights.spider.ex_max}`. Give the two stage-comparison gaps; read the weights qualitatively and let the cells give the sizes.
- **Links** From how each client learns in 4.7.2 → to how the resulting global model compares under different aggregation choices → then the setup for training without aggregation.
- **Move** Fold the old weights paragraph here. Keep the pooled-stage comparison separate from the A5 comparison and from the reweighting check.

### 4.7.3, client-only (unmarked neighbor)

- **Point** The client-only row characterizes what sites achieve independently, from their own local starts.
- **Chain** Introduce the independent BIRD run and its evaluation on the common BIRD dev set → identify the row as a mean and range over clients → no result, direction, or attribution while R15 has no values.
- **Evidence** Table 7 caption and R15 setup in CLAIMS; local SFT start `\setting{onesite.epochs}` and \(T-T_w\) preference rounds, with no unprinted metric.
- **Links** Follows the two comparisons using a shared model → closes RQ4 without implying the independent runs share its starting adapter.
- **Move** Keep the paragraph true after the row fills. Definition in 4.4.3; here the evaluation scope and what the row represents. Different starting conditions prevent a pure effect-of-averaging reading.

### 4.8.1

- **Point** The execution-error result shows what the rejected side adds beyond learning from the correct samples.
- **Chain** Interpret the ladder: training on reachable correct outputs can account for higher EX from the middle step → on BIRD this step leaves aggregate execution errors unchanged, while on Spider it already reduces them → the drop when rejected samples are added on both benchmarks suggests that learning the contrast addresses failures that imitation of correct samples alone leaves behind.
- **Evidence** B11/B4, Table 7 `\ex{bird}{fedavgp}{4}`, `\ex{bird}{rft}{4}`, `\ex{spider}{fedavgp}{4}`, `\ex{spider}{rft}{4}`; Err ladders `\nerr{bird}{fedavgp}{4}`, `\nerr{bird}{rft}{4}`, `\nerr{bird}{k2}{4}` and the same three Spider cells. Evidence for the interpretation only; no numerical recap in the Discussion.
- **Links** Interprets RQ4's first block → 4.8.3 explains what the timing of the supervision contributes.
- **Move** Drop the design recap. Keep executability distinct from the whole EX gain or the number of incorrect results.

### 4.8.3, after 4.8.1

- **Point** The schedule helps supply correct candidates at the start and keeps later comparisons focused on errors the current model makes.
- **Chain** Warm-up makes correct candidates available more often → interpret higher official Spider TS as evidence that the trained queries more often keep matching when database contents vary, even where the EX comparison tells a different story → renewal's larger marginal gain with NLL on BIRD suggests value in continuing to target mistakes the current model still makes. The results do not isolate a cause for the benchmark difference.
- **Evidence** Tables 3 and 7, B5/B1/B10. TS and renewal macros in the 4.7.2 plans; Table 3's Realistic EX cells `\ex{realistic}{k0}{4}` and `\ex{realistic}{k2}{4}` bound the interpretation. No numbers repeated here.
- **Links** Extends 4.8.1's interpretation of what the signal contributes → 4.8.2 considers whether that kind of signal can be combined across sites.
- **Move** Split this from the paragraph that currently shares the 4.8.1/4.8.3 marker. No reason proposed for why the BIRD renewal effect is larger.

### 4.8.2, closing

- **Point** A common correctness criterion gives clients a usable basis for learning one model across separate databases.
- **Chain** Interpret the first-round agreement: despite disjoint schemas, each client checks query results against its own gold result under the same benchmark rule → alignment means less cancellation of update directions under averaging, within that round → pooled preference training from the same warm-up uses the same kind of feedback, so the close EX is consistent with clients supplying that supervision locally → close on useful preference supervision for one shared model with separate client databases.
- **Evidence** D5/Table 5 first-round cosines and B7/Table 7 pooled-stage comparison, with their macros in 4.6.2.4 and 4.7.3. No values repeated here.
- **Links** Moves from what local comparisons teach in 4.8.1/3 to what their combination provides → leaves the Conclusion to summarize results and scope.
- **Move** Replace the general recap with a bounded interpretation. Alignment does not establish the cause of the EX gain or the one-site proximity, and B7 covers only the preference stage.

## Items for the main session to reconcile

- A5: the two SFT rows use the same annotations in aggregate and have different training schedules. Keep the sub-point gap as a comparison of the two SFT setups. The training objective establishes the missing feedback; the error count motivates using it.
- The requested BIRD dev denominator is correct and already a macro, but the current float carrying the error count does not carry the denominator. Table 2 caption is the proposed place for it in step 2.
- Use B7 for the actual one-site setup. The older outline entry 4.4.3 describes a centralized start from scratch, which was not run. No result from a pending row is needed by the plan.

## Follow-up

### 1.5, Introduction

- **Point** The cited execution-guided and federated approaches leave different parts of local preference construction unresolved.
- **Chain** Execution at inference → rerank generated SQL. Execution during centralized training → obtain rewards or label pairs for DPO because the training site can run queries on the databases it holds. Federated training keeps databases local → Zhang et al. use gold SQL targets and FedDPO starts from client-held preferences → neither federated example derives its supervision from running candidate SQL at the clients → advisor's question verbatim as the final sentence.
- **Evidence** Reranking: §2.2.1 and `ni2023lever`. Centralized rewards: §2.2.2 and `papicchio2025think2sql`, `yao2026arctic`. DPO and centralized execution-labeled pairs: §2.4 and `rafailov2023dpo`, `zhai2025excot`, `tao2024codelutra`. Federated supervision: §2.3.3, §2.4.4, Table 1, `zhang2023fl4sp` and `ye2024openfedllm`. No quantitative claim.
- **Links** From the client-side constraints in 1.4 → identify where the cited approaches get supervision → 1.6 answers the resulting question.
- **Move** Bring reranking and centralized rewards forward alongside centralized pair construction. Close the prior-work part with a single gap scoped to the cited methods' supervision. Leave the question itself to state the full research problem.

### 00, results move in the Abstract

- **Point** Higher EX at equal rounds across BIRD and Spider, a gain across the tested BIRD partitions, unchanged upload size, and fewer execution errors.
- **Chain** Headline EX on BIRD dev across training seeds and on Spider test → separate clause for the EX gain across BIRD partitions with completed comparisons → independent clause for upload parity with FedAvg SFT per client per round → close with the approximately halved error counts on both benchmarks as evidence that the model produces more runnable queries.
- **Evidence** A1/Table 2: BIRD `\fact{seeds.k2.mean}`, `\fact{seeds.fedavg.mean}`, `\fact{seeds.n}`, `\fact{seeds.gap.mean}`; Spider `\ex{spider}{k2}{4}`, `\ex{spider}{fedavg}{4}`, `\gap{spider}{fedavg}{4}{k2}{4}`. For the verbal findings, D3/D6/Table 4 completed rows, E1/Table 6 common upload block (`\fact{cost.bird.adapter_mb}`, `\fact{cost.spider.adapter_mb}`), and C1/Table 2 Err cells (`\nerr{bird}{fedavg}{4}`, `\nerr{bird}{k2}{4}`, `\nerr{spider}{fedavg}{4}`, `\nerr{spider}{k2}{4}`).
- **Links** From the method's use of local results → measured gains and executability. This closing stays on the observed errors; 5.1 closes on shared learning with data kept at each site.
- **Move** Give the partition and upload findings separate predicates. Keep the headline macros and avoid attributing the whole EX gain to the error reduction.

### 4.6.1.1, RQ1 headline and comparison convention

- **Point** The headline BIRD result is a multi-seed mean, while the round plot and later BIRD comparisons use the main single-seed convention.
- **Chain** Equal-round EX gain on both benchmarks → BIRD dev mean first, then Spider test → retain the significance and difficulty-level results within their existing scope → transition to the subsequent BIRD comparisons by naming the seed used in Fig. 3 and identifying the corresponding main-partition gain in Table 2.
- **Evidence** A1/A3 and Table 2: the BIRD mean and Spider result macros in the abstract entry above. Fig. 3 and the later BIRD comparison captions use `\setting{seed}`; Fig. 3 and the main-partition row in Table 2 carry `\gap{bird}{fedavg}{4}{k2}{4}`. Holm-adjusted tests in the extended results.
- **Links** From 4.5's EX definition → headline findings → establish which BIRD comparison 4.6.1.2 and the following results use.
- **Move** Replace the isolated figure-gain statement with the seed bridge. Keep the instance gain tied to the main partition so it is distinct from both the seed mean and the later partition-specific gains.

### 4.6.1.2, RQ1 SFT and model comparisons

- **Point** FedAvg SFT gives up less than one EX point relative to pooled SFT in this setup, and FedExec-SQL on that client split exceeds the pooled SFT model.
- **Chain** Compare SFT with the same annotations distributed among clients or pooled → quantify the small EX difference on both benchmarks → use that close pooled SFT result as a model reference alongside FedAvg SFT → compare FedExec-SQL, trained on the FedAvg SFT client split, directly against Centralized SFT → report both model-level gains. A5 bounds the interpretation to the tested setups with their respective training objectives and schedules.
- **Evidence** A5/Table 2: `\gap{bird}{fedavg}{4}{central}{3}` and `\gap{spider}{fedavg}{4}{central}{3}` in the SFT comparison; `\gap{bird}{central}{3}{k2}{4}` and `\gap{spider}{central}{3}{k2}{4}` in the model comparison. Both sets of macros stay in this paragraph; Table 2 caption stays as printed.
- **Links** From the equal-round FedAvg SFT comparison in 4.6.1.1 → put that baseline in context → 4.6.1.3 compares an additional SFT round with a preference round from a shared starting point.
- **Move** Make the same-split connection explicit with FedAvg SFT. Keep the two comparisons separate in the reasoning, with no isolated effect attributed to supervision or federation.

### 4.6.2.3, folded into 4.6.2.1–4.6.2.2 in RQ2

- **Point** On the main BIRD partition, the shared SFT baseline already exceeds independently trained client models, and FedExec-SQL further improves on shared SFT across the BIRD settings with results.
- **Chain** Set the RQ2 baseline using the main-partition comparison → FedAvg SFT exceeds the best Local SFT model on the common BIRD dev set → use FedAvg SFT as the reference when varying the client partition → retain the range of gains across the smaller federations and the gain with more clients and full participation. Keep additional table settings as setup only.
- **Evidence** A7/Table 2: `\ex{bird}{fedavg}{4}` and `\fact{local.bird.max}` (support the verbal comparison). D3/D6/Table 4: `\gap{bird}{fedavg_a05}{4}{k2_a05}{4}`, `\gap{bird}{fedavg}{4}{k2}{4}`, `\gap{bird}{fedavg_a05k10}{4}{k2_a05k10}{4}` with the current client-count setting macros.
- **Links** From RQ1's comparisons of shared models → establish why shared SFT is the relevant baseline on BIRD → compare shared methods across partitions → 4.6.2.4 examines the updates clients contribute to a shared model.
- **Move** Eliminate the standalone paragraph by merging its clause into the opening argument in RQ2. Scope the Local SFT finding to the main BIRD partition and retain the marker in the combined block.
