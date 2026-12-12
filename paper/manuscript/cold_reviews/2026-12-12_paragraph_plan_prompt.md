# Paragraph rewrite, step 1: the argument plan

A reviewer read every paragraph of the paper against the model papers: `paper/manuscript/cold_reviews/2026-12-12_paragraph_review_report.md` (the Sections 2 to 5 tables give PDF lines 18 lower than the current build; the `%% P` markers hold). Read it in full. The paragraphs listed below are accepted for a rewrite.

From now on every writing round has two steps. **This message is step 1: write no sentence of the paper and do not edit any `.tex` file.** Write an argument plan into `paper/manuscript/cold_reviews/2026-12-12_paragraph_plan.md`. For each paragraph you will write (the listed ones, plus any neighbor you must change so the text still flows), give:

- its marker and section;
- the point: what the reader should believe after it, in one line;
- the chain: the steps of the argument in order, each linked to the one before (because, so, but, which means), in plain notes, not prose;
- the evidence: the numbers or table cells each step rests on, as macros;
- the links: how it follows from the paragraph before and leads to the one after;
- for a paragraph that changes a lot or leaves: one line on what goes and where it goes.

The main session checks the plan against `CLAIMS.md`, the outline and the sections around it, and sends corrections; then you write the prose from the approved plan (step 2).

## Accepted, with the reason

Introduction and abstract
1. **1.3** (four points in one paragraph). Give the Centralized SFT fact its role in the argument: training on more gold SQL, even all of the clients' gold SQL at one site, adds less than one point to imitation-based training, so more annotated targets are not what the model lacks; the 268 of 1,534 failed predictions show what it does lack. State it in words ("less than one point"); the values 0.72 and 0.32 are printed once, in 4.6.1.2. Claim A5 binds: no sentence that execution labels add more than pooling the gold SQL, none that federated training beats centralized training.
2. **1.4** (the challenges assume the method before it appears). State each challenge as a property of the setting a reader can accept before knowing the method.
3. **1.5** (each line of work gets a clause and no limit; the gap sentence paraphrases the research question; the paragraph repeats Section 2). Three gaps of the advisor, each one line of work with what it leaves open; Section 2 carries the detail. The research question stays word for word and is the paragraph's last sentence.
4. **1.7, bullet 4** reports activity ("We also measure ... and quantify ..."). State findings: the two gains, errors about half, a gain on every client partition, upload equal to FedAvg SFT.
5. **Abstract, second move**: add the result on client partitions (`CLAIMS.md` D3; outline move 5) in one clause. Its last sentence and the last sentence of 5.1 are nearly the same; make them differ.

Section 2
6. **2.3** (facts out of order; "We retain weighted adapter averaging" implies Zhang et al. used adapters, and they fine-tune T5-base fully). Order the facts by the thread the subsection states; say what FedExec-SQL keeps without attributing adapters to Zhang et al.
7. **The method idea restated in the closings of 2.2.2, 2.3.3 and 2.4.4 and again in 2.5.1.** Each closing says what its line of work leaves open; the method's position is stated once, in 2.5. 2.4.4 and 2.5.1 list the same federated methods twice (the Fed-SE clause word for word): 2.4.4 describes them, 2.5.1 reads Table 1 by group.

Section 3
8. **3.0** (a step missing into the method) and **3.5** (the distinctive step, the gold result on the client's own database as the judge, appears only as labeling rules). Lead 3.5 with the idea and the reason for each rule (why truncated outputs stay unlabeled, why a failing gold query removes the question), then the rules.

Section 4
9. **4.4** defines the ablation variants Fixed pairs and reference, No NLL term and No warm-up rounds (not defined now), and **4.4.2** gives the reason FedDPO trains on the method's first-round pairs (so the comparison isolates what the method adds on the same execution-labeled data).
10. **4.6.1.1**: remove "the single-seed comparison"; state the Spider result plainly.
11. **4.6.1.2** (no clear point; "Trained on the same data distributed across clients, FedExec-SQL exceeds Centralized SFT" reads as federated beating centralized). One point: splitting the data costs SFT less than one point (0.72 and 0.32 printed here), and FedExec-SQL is above Centralized SFT by 5.47 and 3.17, stated as a comparison of two models (A5).
12. **4.6.2.1, 4.6.2.2** (RQ2 answered by a fragment and a pointer to rows still running). Answer RQ2 in words with the gains on every partition (4.57 to 6.19 at 5 clients, 5.28 at 10); the 20-client and partial-participation rows (`??`) get a sentence that stays true whatever they show and no comparison. Check 4.6.2.4 as the report says.
13. **4.7.2 and the warm-up paragraph after it** (a row of subtractions that do not add up on Spider). Present the four combinations as `CLAIMS.md` B10 reads them, with printed cells only: on BIRD dev the renewal and the NLL term each cost what they cost alone (2.61 and 0.65, adding to the 3.26 below FedDPO); on Spider test either one alone stays within 1.35 points of the method, while FedDPO, without both, is 4.89 below. Differences between two non-method rows (4.71, 3.54) are not printed; leave them out. The warm-up paragraph states why the warm-up matters for pair construction (a pair needs a correct sample; B5 allows the reason in words), then its gains per benchmark as now. Give it its `%% P` marker.
14. **The 4.7.3 group**: as the report says; the client-only row is still running, so its paragraph stays true whatever the row shows.
15. **4.8.1 to 4.8.3** (the Discussion restates the design and interprets no result). Interpret the results: what the error reduction from rejected samples shows, what the first-round agreement means for averaging, why the federated rounds match Preference rounds at one site. No recap of numbers; end on what the method provides.

## Not accepted

- The training-signal reading of 1.3 and 4.6.1.2 is a reading a reader may draw; the text does not state it (A5).
- 3.8, the factor-wise average of the LoRA factors: stays as it is (owner's earlier decision; the credit for the practice is not checked).
- The comparison with Centralized SFT stays out of the abstract (three findings there).
- Headline numbers in their four usual places stay.

## Limits

Claims within `CLAIMS.md`; citations and fact rows; `TERMS.md`; equations, figures, labels, headings and the RQ wording unchanged; every number a macro printed in a table or figure; no em dashes.

Your last message: the path of the plan and, in a few lines, any accepted point you think is wrong or conflicts with a claim.
