# FedExec-SQL: shortening plan (not yet carried out)

Owner, 2026-12-08: noted for later; the content of the paper is being
read again first. Source: the full read of the complete draft by an
Opus agent on 2026-12-08 (all 27 pages and the supplement). Page and
line numbers are those of the build before the correction commit
`dd152c1` and before any rewrite of the abstract and the Introduction:
find a passage by its quotation, not by its line. This file is deleted
when the plan has been carried out.

## State on 2026-12-08, after the rewrite of the day

The abstract, the Introduction and Sections 2, 4, 5, 6 and 7 were
written again to a new outline, which carried out most of Tiers A and B
below (contributions, Section 5 detail to the supplement, Results as
findings, the SQL example to Section S5, the Discussion whole, one place
for each shared point). The main paper went from 27 to 25 pages. Not
done: every item of Tier C (Algorithm 1, Fig. 4, Table 1 cells, the
duplicated row of Table 3), B4 (the neural parsers stay cited), B6 and
B7 (the list of research questions and the roadmap stay). A further cut
needs the owner's choice of cap.

## Added by the second full read (2026-12-08, owner: at trimming time)

Report: `paper/manuscript/cold_reviews/2026-12-08_full_read_2_report.md`,
part E and findings F12, F18, F33.

- Introduction, step 1.3 (the sentences on centralized uses of
  execution): they repeat 2.2 and 2.4. The Introduction has about 1,200
  words against 720 to 840 in three CMC papers (LESFT, LEAF, FedCCM).
  Keep the gap sentence and the federated sentences; shorten the
  centralized ones.
- Subsection 4.8 has one sentence (the same item as A16 below).
- References: sentence-case titles, abbreviated venues and no arXiv id
  where a DOI exists, as in the CMC papers; about half a page. A matter
  of the build and `references.bib`, done when the submission copy is
  prepared.
- Other candidates the report names: the three-round block of Table 5
  to Table S5, the per-round rows of Table 6, the subquery paragraph
  6.3.2.1 to Section S5. The report advises against cutting Table 1,
  Table 4, Figs. 1 to 4 and Algorithm 1.

## Open before it runs

- The cap. 22 pages (`OUTLINE.md`, section 1) needs Tier C with at
  least one float moved (Algorithm 1 or Fig. 4) and the references of
  the neural parsers dropped. Tiers A and B with the small Tier C items
  (compact Algorithm 1, Table 1 cells, one duplicated row of Table 3)
  give about 23.5 pages. The choice is the owner's; the main session
  proposed 23.5.
- Items not to apply as written (main session, gate of 2026-12-08):
  A15, the pointer to the tests in 6.1.1 and the FedDPO qualifier were
  added the same day because both cold readers asked for them; A11, the
  outline keeps one closing sentence per subsection of Section 2 (2.2
  and 2.3 may shorten theirs, not drop them); A12 and A1, the paragraph
  of 2.5 and the warm-up paragraph of 7.1 answer points both cold
  readers raised (shorten, keep the statement); C1 and C2, Algorithm 1
  and Fig. 4 stay in the main paper unless the owner chooses the cap of
  22; B4, the neural parsers stay cited (advisor's feedback on
  version 1).
- Contribution 3, the opening paragraphs and the abstract are handled
  first, in the rewrite of the abstract and the Introduction; A6 and
  A10 fall under it.
- Voice and wording items of the same read (Results that read as table
  readouts, overloaded sentences, lab words) are in sections 2 and 3 of
  the report, kept beside the manuscript until this plan runs:
  `paper/manuscript/cold_reviews/2026-12-08_full_read_report.md` (not
  committed).

## The plan as reported


### 4.1 Size of the problem

- Build: 27 pages; page 27 is about 60% full, so the content is about 26.6 pages. Cap: 22. To cut: about 4.6 pages.
- Measured density of this template: a full text page carries 37 to 40 numbered lines (p.2: 40; p.4: 37; p.5: 39), not 45, because of headings and paragraph spacing. 4.6 pages is therefore about 185 to 205 numbered-line equivalents.
- Where the overrun is, against `OUTLINE_EN.md` section 1 (pages, estimated from line counts and float heights): Related work about 2.8 (budget 2.0); Experimental setup about 2.6 (1.8); Results about 6.4 with floats (5.5); Discussion about 1.2 (0.7); Introduction, Preliminaries and Method are on budget. By the CMC sample of `JOURNAL_BAR.md` section 3b, the setup prose (about 1,350 words) is above the 150-900 range and the Discussion (about 800 words) above 70-600; related work (about 1,150 words) is at the top of 400-1,200.

### 4.2 The plan, ordered by lines saved per risk

Line counts are PDF numbered lines (float heights estimated from the page images). "Risk" is the chance that a reader or reviewer misses something.

**Tier A: repetition, nothing lost (risk: none)**

| # | Cut | Where the point already stands | Lines |
|---|---|---|---|
| A1 | Discussion paragraph 2 (warm-up), p.22 l.586-589 (restated EX/TS directions per set) and p.22 l.593 to p.23 l.597 ("Warm-up rounds train on the gold SQL queries first ... EX is higher without warm-up", including "As noted in Section 5.4, TS tests ..."). Keep l.584-586 (opening) and l.589-593 (the interpretation), plus one clause "which TS detects and EX does not". | Section 6.3 p.19 l.505-512 and Table 4; TS defined in 5.4 p.14 l.381-384 | 8 |
| A2 | Discussion paragraph 1, p.22 l.573-579 ("With the NLL term alone ... (Section 6.1 gives where the execution errors of FedAvg SFT go)"). Keep the measured share (l.570-573) and the mechanism (l.580-583). | 6.3 p.20 l.526-538; 6.2 p.18 l.480-482; 6.1 p.16 l.460-463 | 5 |
| A3 | Discussion paragraph 3, p.23 l.598-600 ("Comparing FedExec-SQL with centralized baselines ... add more") and l.606-607 ("Removing the NLL term lowers EX on both benchmarks (Section 6.3, Table 5)"). Start the paragraph at the one-site comparison. | 6.1 p.16 l.444-446; 6.3 p.20 l.526-527 | 3.5 |
| A4 | Software list in 5.5, p.15 l.419-423 ("We run training and SQL parsing with Python 3.11.15 ... vLLM 0.33.0 ... [51]"). Keep "vLLM [51] for sampling and evaluation" in one clause. | Table S3, "Software and hardware" | 4 |
| A5 | Optimizer details in 5.5, p.15 l.402-409 (weight decay, schedules, learning-rate warm-up, dropout, examples per update, optimizer re-initialization). Keep one sentence: both kinds of round use AdamW with a cosine schedule, with learning rates 2e-4 (SFT) and 5e-5 (preference), Tables S2-S3. (`OUTLINE_EN.md` cut 2 proposes this.) | Tables S2 and S3; Table 5 caption names the four settings that differ | 5 |
| A6 | Contribution 3, p.3 l.69-82: drop the FedDPO parenthetical (l.72-73), the breadth list (l.74-76, replace by "and the gain over FedAvg SFT holds across partitions, models and evaluation sets"), and the cost numbers (l.78-82, replace by "at the same communication and 27% (BIRD) more GPU time"). Fixes 1.1 at the same time. | 5.3 (FedDPO), 6.2, 6.4, Table 6 | 6 |
| A7 | Section 6.4 paragraph 1, p.21 l.550-554: keep one sentence (73.9 MB adapter against 3,087.4 MB for the full model). Cut the last sentence of the Table 6 caption ("In every round, each client uploads ..."). | 4.7 p.12 l.297-304 | 3.5 |
| A8 | Section 6.4, p.22 l.562-565 (labeling minutes per round and "All reported durations are sums over the 5 clients processed sequentially ... where clients run in parallel"). | Table 6 (labeling column, caption "summed over the 5 clients run sequentially on one GPU"); 5.5 p.15 l.419 | 3.5 |
| A9 | Section 6 preamble, p.15 l.426-429: replace by "We answer RQ1 to RQ4 in order." | 5.1 p.12 l.314 to p.13 l.324 | 3 |
| A10 | Contribution 2, p.2 l.61-65 ("The federated design places FedAvg SFT warm-up rounds before preference rounds so more questions have a correct sample. Each preference communication round is one cycle ... against the same model."): keep only the upload sentence and the forward reference. | Intro paragraph 4 p.2 l.50-53; 4.1-4.2 | 3 |
| A11 | Gap sentences that restate the Introduction at the end of each related-work subsection: 2.2 p.4 l.119-121 ("Thus, inference-time methods ... rather than across clients."), 2.3 p.5 l.138-140 ("Existing federated semantic parsing therefore leaves ... nothing is executed."). Keep the one in 2.4 (l.180-182). | Intro p.2 l.40-44 | 4 |
| A12 | Section 2.5 text, p.6 l.184-191: keep the Table 1 pointer and "the local step follows the centralized work of Section 2.4; FedExec-SQL carries it into federated training". Cut the list of what the federated design adds (l.188-191). | Intro paragraph 4 and contribution 2; Table 1 | 4 |
| A13 | Section 2.1 paragraph 2, p.4 l.100-105 (closed-source services, open fine-tuned models, 0.5B-1.5B small models): keep only the last sentence ("All of these fine-tuning approaches assume ... pooled in one place") with its citations. | Intro p.1 l.21-24 says the same with the same citations [3], [4], [5] | 3 |
| A14 | Section 6.2.2, p.18 l.474-485: keep C6 (share of correct samples rises at every client, 18.0-22.9 and 10.5-13.8 points, Table S8), one sentence for C7 ("the supply of pairs varies by client: on Spider train, databases without rows remove most pairs at client 4, Section S7") and one for B6. (`OUTLINE_EN.md` cut 1.) | Section S4.4 and S7 hold the client-4 counts | 6 |
| A15 | Pointers and parentheticals: 6.2.4 p.19 l.494-495 ("Table 4 also lists FedExec-SQL without warm-up rounds ..."), 6.3.1 p.19 l.500-501 ("Every variant in Table 5 is compared against FedExec-SQL at the same total number of rounds."), 6.1 p.15 l.432-433 (McNemar pointer) and l.438-439 (FedDPO parenthetical). The CLAIMS A6 row asks for the FedDPO qualifier in 6.1; Section 5.3 and the abstract carry it, so the row should be relaxed. | Table 4 and 5 captions; 5.4 p.14 l.387-390; 5.3 p.14 l.366-373 | 4.5 |
| A16 | Subsection 4.8 (heading plus one sentence, p.12 l.307-308): move "Algorithm 1 gives the full procedure" to the end of 4.1. Section 3.1 p.8 l.214 ("Clients start from the global adapter ... into theta^t."). | 4.1; 3.2 p.8 l.217-219 | 3.5 |
| A17 | Partition procedure in 5.2, p.13 l.339-346: keep one sentence (Dirichlet alpha = 0.1 over four tiers of databases by their share of hard questions, following NIID-Bench [31], details in Section S2) and the list of the three other partitions. | Section S2 | 3 |
| A18 | Captions: Table 2 last sentence ("Empty cells mark ..."), Table 5 "(discussed in Section 7)" and "An empty cell marks a row not run on that benchmark", Table 4 "'No training' is the pretrained model" (defined in Tables 2 and 3). | Table structure, Section 5.3 | 4 |
| A19 | Conclusion, p.23 l.623-624 ("at the cost of additional client computation and no added communication") and l.626-627 (future work). | 6.4; Discussion scope paragraph p.23 l.615-619 | 2.5 |
| | **Tier A total** | | **about 79** |

**Tier B: content the argument does not use (risk: low)**

| # | Cut or move | Why the reader loses nothing | Lines |
|---|---|---|---|
| B1 | Section 2.4 paragraph 2, p.5 l.158 to p.6 l.167: reduce Liu et al. to one clause ("build execution-labeled pairs once from an SFT model and train with plain DPO") and drop CodeDPO and self-consistency preference optimization; refs [37], [38] go. | No later section uses the 6-of-10 result, CodeDPO or ScPO; the likelihood-term results the Discussion uses (l.167-171) stay | 6 text + 7 refs = 13 |
| B2 | Scalar-subquery paragraph, p.19 l.517 to p.20 l.525: move the counts (43 of 104 against 16 of 75) and the SQL example to Section S5 next to Table S6; the Discussion keeps one sentence with the counts. | Interpretation belongs to the Discussion (WRITING_GUIDES); the example is illustrative | 7 |
| B3 | Section 6.3.3, p.21 l.539-541 (the derived "Fixed pairs and reference against FedDPO" comparison) and l.541-543 (restates Table 5 deltas -0.65 and -1.35): keep one clause for the Spider 4.71 (CLAIMS B3). Fixes wording item 15. | Table 5 | 3 |
| B4 | Section 2.1 paragraph 1, p.4 l.94-99 (neural parsers and DIN-SQL): one sentence. Dropping refs [21]-[24] would save about 13 more reference lines, but `OUTLINE_EN.md` cut 3 keeps the neural parsers; my reading is that the argument never returns to them and one sentence with two citations is enough. | Not used after Section 2.1 | 3 (up to 13 more) |
| B5 | Section 2.3 p.5 l.128-131 (OpenFedLLM "implements seven federated learning algorithms ... across general and code tasks") to one clause; Section 2.4 p.6 l.175-178 (personalized extensions, FedBiscuit) to one clause with the same citations. | Table 1 and the closing sentence of 2.4 carry the positioning | 3.5 |
| B6 | Section 5.1 RQ bullets (p.12 l.314 to p.13 l.324) as one paragraph. | Same content | 3 |
| B7 | Roadmap paragraph, p.3 l.83 to p.4 l.86. WRITING_GUIDES section 3 keeps a short roadmap "as CMC papers do"; the contribution bullets already carry the forward references, and each section opens with a preamble. Optional. | Contribution bullets; section preambles | 4 |
| | **Tier B total** | | **about 37 (up to 50 with refs [21]-[24])** |

**Tier C: floats (risk: medium; needed to reach the cap)**

| # | Change | Lines |
|---|---|---|
| C1 | Move Algorithm 1 (p.11) to the supplement and keep Fig. 2 plus the text of 4.1-4.7, which give the same procedure step by step; or, at lower risk, compact it (merge lines 6-7 and 13-14, drop "Ensure") | 19 (compact: 4) |
| C2 | Move Fig. 4 (p.17) into the supplement beside Fig. S2 (same encoding, per round). Its eight numbers are printed in 6.1 (p.16 l.458-460). Against `OUTLINE_EN.md` ("Fig. 4 keeps its two panels"); the error shift is a main finding, so this is the cut I would make last. | 14 |
| C3 | Table 1: widen the "Client supervision" and "Preference pairs" columns or shorten cells ("Response correctness reward" appears twice) so rows wrap to two lines | 4 |
| C4 | Table 3: drop the duplicated Spider/1.5B row (top or bottom); Table 4: drop the "No training" row (not used in the text) | 2 |
| | **Tier C total** | **about 39 (24 without C2)** |

**Totals.** Tiers A and B: about 116 lines (about 2.9 pages at 40 lines a page), giving about 23.7 pages. Adding Tier C: about 155 lines, about 3.9 pages, giving about 22.7 pages before the layout pass; dropping refs [21]-[24] (B4) adds about 0.3 page. On these estimates the cap of 22 is reached only with Tier C including at least one of C1 and C2 and with B4's references; float placement after the cuts decides the last half page. I did not find enough pure repetition to reach 22 pages without moving a float.

### 4.3 Points the paper states more than once

| Point | Places | Keep |
|---|---|---|
| Federated SFT never executes a query; client databases unused | Abstract l.3-4; Intro p.2 l.29-32; Fig. 1 panel A and caption; 2.1 p.4 l.105-107; 2.3 p.5 l.138-140; Conclusion p.23 l.621-622 | Intro and Fig. 1; Conclusion as the lesson |
| Only the adapter and one count leave a client; same communication as FedAvg SFT | Abstract l.11-12; contribution 2 p.2 l.65-67; contribution 3 p.3 l.81-82; 3.1 p.7 l.200-201; 4.7 p.12 l.303-304; Fig. 2; Table 6 caption; 6.4 p.21 l.550-554; Conclusion p.23 l.623-624 | 4.7 (design) and 6.4 (measured size); abstract |
| The round's global model is the common source of samples and the reference | Intro p.2 l.51-53; contribution 2 p.2 l.63-65; 2.5 p.6 l.189-191; 4.1 p.8 l.234-238; 4.6 p.11 l.282-283; Table 1; Fig. 2 | Intro paragraph 4 once; 4.6 |
| Warm-up gives more questions a correct sample | Intro p.2 l.50-51; contribution 2 p.2 l.61-62; 4.2 p.9 l.241-245; 6.3 p.19 l.512-513; Discussion p.22 l.584-585 | 4.2 (with the numbers); Intro once |
| FedDPO as published: fixed pairs, fixed reference, no NLL term | Intro p.2 l.42-44; contribution 3 p.3 l.72-73; 2.4 p.6 l.172-175; Table 1; 5.3 p.14 l.366-373; 6.1 p.15 l.438-439; abstract l.14-15; Table 5 caption | 2.4 (the published method), 5.3 (how it is run here), abstract qualifier |
| Execution errors halve, incorrect results do not fall | Abstract l.16; 6.1 p.16 l.456-460; Fig. 4; Discussion p.22 l.567-569; Conclusion p.23 l.624-626 | 6.1 (with Fig. 4); abstract; Conclusion as the lesson |
| Questions on databases without rows are excluded, and why | 4.4 p.10 l.264-265; 4.5 l.267-268 and Eq. 9; 6.2 p.18 l.476-480; S4.4; S7; Table S3; Table S4 caption | 4.4 (one sentence) and S4.4 |
| Client 4 counts (1,648 of 3,479; 1,098 of 2,276; 1,178) | 6.2 p.18 l.476-479; S4.4 (1,098); S7 (all) | S7 |
| TS checks across database variants | 5.4 p.14 l.381-384; Discussion p.23 l.594-596 | 5.4 |
| Warm-up on Spider: TS higher, EX mixed | 6.3 p.19 l.505-512; Table 4; Discussion p.22 l.586-589 and p.23 l.596-597 | 6.3 with Table 4 |
| Centralized SFT adds little over FedAvg SFT; the method is above it | Abstract l.15; contribution 3 l.73-74; 6.1 p.16 l.444-446; Discussion p.23 l.598-600 | 6.1 |
| Without the NLL term, the first preference round on Spider falls below its start | 6.3 p.20 l.530-532; Discussion p.23 l.607-609 | 6.3; Discussion cites it in a clause |
| Future work: partial participation, differential privacy | Discussion p.23 l.615-617; Conclusion p.23 l.626-627 | Discussion (scope paragraph) |
| Clients run sequentially on one GPU; durations are not wall-clock | 5.5 p.15 l.419; Table 6 caption; 6.4 p.22 l.564-565 | Table 6 caption |
| Software versions | 5.5 p.15 l.419-423; Table S3 | Table S3 |
| Optimizer, learning rates, warm-up, dropout, batch | 5.5 p.15 l.402-409; Tables S2-S3; Table 5 caption | Tables S2-S3, one summary sentence in 5.5 |
| Partition construction (tiers, Dirichlet, NIID-Bench) | 5.2 p.13 l.339-346; S2 | S2, one sentence in 5.2 |
| Pointer to the McNemar tests | 5.4 p.14 l.387-390; 6.1 p.15 l.432-433 | 5.4 |
| The four research questions | 5.1 p.12 l.314 to p.13 l.324; 6 preamble p.15 l.426-429 | 5.1 |
| Small open models on premises, 0.5B-1.5B | Intro p.1 l.21-24; 2.1 p.4 l.100-105 | Intro |
| "None of these methods" gap statements | Intro p.2 l.44; 2.2 p.4 l.119-121; 2.3 p.5 l.138-140; 2.4 p.6 l.180-182; 2.5 p.6 l.187-191 | Intro and 2.4 |
| Local training and averaging round | 3.1 p.8 l.214; 3.2 p.8 l.217-219; 4.1 p.8 l.234-235; Algorithm 1 | 3.2 |
| Fifth FedAvg SFT round on Spider | 5.3 p.13 l.360-362; 6.1 p.16 l.454-455; 6.4 p.22 l.560-562; Fig. 3, Table S5 and Fig. S2 captions | 6.1 (accuracy) and 6.4 (GPU minutes) |
| Headline gains 6.19 and 3.49 | Abstract; contribution 3; 6.1; Fig. 3 bracket; Table 2; Table 3 (twice) | All but the second Table 3 row; these are the headline |
| Preference term +3.52 EX and 228 to 128 errors | Contribution 3 l.77-78; 6.3 p.20 l.534-536 | Both, or drop from contribution 3 (A6) |
| GPU +27% / +12% and labeling 327 / 6 min | Contribution 3 l.79-81; 6.4 p.22 l.556-557, l.562-564; Table 6 | 6.4 and Table 6 |

### 4.4 What can move to the Supplementary Materials

In order of preference: the scalar-subquery example and its counts (B2, to S5); the client-4 counts of 6.2.2 (A14, already in S7); the optimizer and software details of 5.5 (A4, A5, already in Tables S2-S3); the partition procedure of 5.2 (A17, already in S2); Algorithm 1 (C1); Fig. 4 (C2, beside Fig. S2). The by-database analysis already in S6 should get one pointer from Section 5.4 or 6.1 if it is kept.
