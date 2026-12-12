# Main paper, Sections 1 to 5

The abstract establishes the headline comparison. Keep the advisor's
five sections, the questions in OUTLINE §3, the figures and the notation.

## 1. Motivation

- **1.1–1.2** Local deployment of a small model → need for annotated
  questions on private schemas → opportunity to share updates. Use the
  checked model sizes and open model references. Define SQL in the body.
- **1.3–1.4** Same SFT objective whether pooled or federated → small EX
  difference in Table 2 → remaining failures (268/1,534 at seed 0) and
  the executable but wrong count in Fig. 1 → need for a common local
  check across schemas. Distinguish the two error types (A5, C1).
- **1.5–1.6** Execution at inference, training rewards or pair labels
  versus existing federated training targets → advisor's question →
  warm-up, fresh pairs and shared reference. Preserve the four contributions.

## 2. Prior work

- **2.0–2.1** Link question-to-schema mapping with training supervision.
  Separate inference strategies from the models that require training data.
- **2.2–2.3** Fixed generator versus training rewards → who can execute
  queries → what heterogeneous clients optimize and exchange. Keep the
  scope of FedCO distinct from the language model examples.
- **2.4–2.5** Contrast preference sources and refresh schedules across
  the existing fact rows → locate the missing combination in Table 1.
  Avoid an extra method summary before Section 3.

## 3. Method

- **3.0–3.2** Local definitions of correctness and shared reference →
  evaluation objective versus round losses → question and pair counts.
- **3.3–3.4** Zero initial LoRA change → supervised local loss in Eq. 3
  as a local term of Eq. 2 → sample before the local update. Fig. 1
  shows why repeated SQL strings remain distinct observations.
- **3.5–3.6** Separate missing labels from failed candidate executions
  → require both labels on a populated database → sample each side
  without replacement if large enough, otherwise with replacement.
  Use Fig. 1 to connect the positive sample to the two failure types.
  Checked against preference/pairs.py, draw and zip, lines 202–208.
- **3.7–3.9** Relative preference versus absolute likelihood → local
  objective for a nonempty pair collection → only contributing clients
  enter FedAvg. Preserve the algorithm and all equations.

## 4. Evaluation

- **4.0–4.2** Keep RQs intact. Explain the database-level draw and
  introduce IID before its first use. Keep the split roles separate.
- **4.3–4.4** Separate prompts and optimization settings. Distinguish
  the matched warm-up comparisons from fully independent training.
- **4.5** Define scope of Holm correction and significance using the
  same family as S10. Separate question-level tests from timing.
- **4.6.1** Lead with average gain, then default seed. A1, A1b, A3–A6:
  10/11 database wins with one tie per seed, pooled SFT comparison,
  FedDPO gap (3.26/4.89), early gain and execution failures. Keep Table 2
  readable. Use Table 3 for transfer across base models and question forms.
- **4.6.2** D3, D6, A7, D5: 4.57–6.19 at five clients, lower absolute
  EX for both at ten but a 5.28 gain. Separate cosine comparisons with
  SFT and positive-only learning from EX and FedDPO. R14 pending.
- **4.6.3** E1–E3: same adapter upload → GPU and CPU cost reported
  separately → extra SFT round at comparable or greater GPU time.
- **4.7** B11/B4: selected correct targets then rejected examples.
  B1/B3/B10: renewed pairs and reference together versus likelihood.
  B5: warm-up EX versus test-suite gains. B7/B6: pooled preference
  stage and weighting controls. R15 pending, no local result inferred.
- **4.8** Table 7: equal error counts with higher EX on BIRD → more
  correct results among executable queries. Table 2: dominant error
  category. Table 3: distinguish question variants and database instances.
  Tables 5/7: common criterion and measured outcomes under aggregation.

## 5. Conclusion

- **5.1** From one local annotation to the shared model → main gains
  (5.02/3.49), rejected candidates and communication (A1, C1, D3, B4, E1).
- **5.2–5.3** Execution on a single instance → risk of coincidental
  matches → multi-instance checks. Link the measured scale, local cost
  and data-isolation limits to the most direct future tests.
