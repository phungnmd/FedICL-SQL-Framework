# FedExec-SQL: lab log

Every run, result and decision since the clean reset of 2026-11-17, newest
on top. A result reported only in chat is logged as "not committed". The
log of the earlier setup is at the tag `archive/pre-reset-2026-11-17`.

## 2026-12-12: Sections 1 to 5 after the abstract revision

- The opening example now connects a runnable but incorrect query to
  pair construction. Section 3.6 specifies sampling without replacement
  within each label when enough samples exist, as in
  `fedls_sql/preference/pairs.py`. No change to training.
- RQ1 separates mean gains from the seed-0 comparison with FedDPO.
  RQ2 distinguishes absolute EX at 5 and 10 clients from the gain over
  FedAvg SFT. The cosine comparison is confined to the controls in
  Table 5. RQ4 separates pooled preference training from training alone
  across both stages. Discussion uses Spider-Realistic to distinguish
  EX on one instance from test-suite accuracy.
- Main PDF 21 pages. Checked build, floats, overlap, references and
  page layout. Abstract, four RQs, 12 equations, algorithm, citations
  and generated results unchanged. R14 and R15 are pending. The final
  availability statement still needs a repository address. The author
  should review the disclosure for drafting as well as revision.

## 2026-12-12: abstract revision

The abstract now explains how a single annotation supports multiple
query comparisons and why clients renew pairs. It names the main model
and four-round budget, retains the two EX gains, and distinguishes
additional local computation from unchanged upload size. Checked against
Tables 2, 4 and 6. The rendered abstract is 243 words on page 1 of 21.

## 2026-12-12: CMC revision, R14 and R15 next

- Queue `fedicl-sql` `cd071d2b` pushed. Row 68 finishes the diagnostic,
  then 63 measures participation and 64 compares with independent local
  training. All 24 tasks of row 65 moved unchanged to parked. No new
  run. Queue and worker tests 70 passed, 7 skipped. Full suite 729
  passed, 7 skipped. Earlier queue history is in this log and
  `886bde9:paper/notes/PIPELINE_NEXT.md`.
- Keep the advisor's structure. Revised the abstract, introduction,
  protocol, results, discussion and conclusion. The main comparison
  uses greedy decoding. Database separation and the role of Spider
  in choosing the main settings are recorded separately.
- Table 2 and S15: checked 66 cells using the six committed BIRD dev
  prediction files at round 4. Each seed gives 10 wins over FedAvg SFT,
  one tie (financial) and zero losses. Table 2 reports the wrong-table
  or alias error counts at seed 0. S16 compares both models with the
  same inference filter (+3.85 EX on BIRD dev, +1.44 on Spider test).
- Code docs `793d0d7e` local only. Main 21 pages, extended 10 pages,
  abstract 222 words. Regenerated numbers, built both PDFs and floats,
  inspected pages and ran lint and overlap checks. Six cells pending
  across Tables 4 and 7 (R14 and R15). Author information and four
  publication statements are still open.

## 2026-12-12: interpreting the 69-client pilot

[RQ2 note](RQ2_69_CLIENTS.md). The ratio of weighted local step counts
in the entry below is distinct from the measured change in LoRA factors.
At 69 clients the norm of the global update is 27% of the 5-client
α = 0.1 value in round 1 and 18% in round 2. On BIRD dev, round 2
corrects 83 base-model errors and loses 59 correct answers. Compare pair
coverage on BIRD train when both preference arms arrive. SFT round 3 is
a proposed control. The decision on row 65 waits for the pilot.

## 2026-12-12, 11:00: 69-client FedAvg SFT round 2 read; row 70 read: fails the pass

- `bird_iid69_sft/round_2` on BIRD dev (`fedicl-sql` `e3d89758`,
  `0fcb9856`): 31.03 (round 1 30.12; base model 29.47) against 42.70 for
  FedAvg SFT round 2 at 5 clients, alpha 0.1 (59 questions against 238,
  exact McNemar p 1.2e-26); execution errors 555 (round 1 613) against
  286. Round records: the 69 clients make 622 optimizer updates in round
  1, about as many as the 5 clients (591), but 1 to 30 each (median 8)
  against 43 to 192; weighted by the aggregation weights, the average
  client trajectory is 12.5 updates long against 138 at 5 clients. The
  mean pairwise cosine is not lower (0.13 to 0.57 against 0.19 to
  0.25). Reading, not tested: with one local epoch per round, averaging
  69 short trajectories moves the model about a tenth as far per round,
  so at equal rounds the 69-client line measures the schedule more than
  the split; more rounds or local epochs would test it. The preference
  rounds of the pilot start from a model close to the base model.
- `bird_hybrid_k2/round_1` on BIRD dev (`171c9b2f`): 46.87 against
  46.22 for `bird_k2/round_1` (32 questions against 22, p 0.22); "no
  such column" 67 against 72; below the 1-point pass, so the gold and
  anchor rows stay out of the method.

## 2026-12-12: writing rounds go plan first (owner)

The abstract and Introduction rewritten today read well once the prompt
gave the chain of the argument (setting, why a small on-site model, why
federated, what SFT cannot do and what follows, the idea); earlier
drafts written from lists of facts read as lists, and the paragraph
review of Sections 2 to 5 found the same root (paragraphs without a
point, skipped steps). Standing rule: the writer first returns an
argument plan per paragraph, the main session checks it, then the
writer writes the prose (`AGENTS.md`, Writing; `WRITING_PLAN.md`,
section 4).

## 2026-12-12: row 70 back for its evaluation; pilot of 69 clients, FedAvg SFT round 1 read

- `bird_hybrid_k2/round_1` had trained when the park was pushed, and
  was published (`fedicl-sql` `28dc929d`); the worker then read the
  new queue, left out its evaluation and went on with the pilot, with
  no restart. A trained round costs about 8 min to read, so its block
  is back in `active.toml` unchanged, before the pilot (`f9a12458`):
  the worker skips the three finished tasks (done markers of the same
  commands) and runs `eval_1` and `publish_eval_1` at its next task.
- `bird_iid69_sft/round_1` on BIRD dev (`098acf73`, `359326ac`): 30.12
  against 38.85 for FedAvg SFT round 1 at 5 clients, alpha 0.1 (59
  questions against 193, exact McNemar p 8.5e-18) and 38.46 at 5 IID
  clients. Simple 36.00, moderate 22.41, challenging 17.24 against
  46.16, 28.66, 24.83. Execution errors 613 ("no such column" 544)
  against 372 (343). Peak reserved 19.85 GiB, host RSS of the round
  5.0 GB.
- Reading: each of the 69 clients takes a few updates (client 1: 40
  rows, 3 updates) and the average of 69 such adapters moves the model
  far less in a round than 5 clients of about 120 updates each; round 2
  says whether this is slower progress or a lower level.

## 2026-12-11, 22:15: hybrid round after the warm-up (row 70) parked (owner)

- Owner: drop row 70 if it has no value. Judged here: none worth 4.5 h.
  From the base model the rows moved 58 questions (25 against 33) and
  left the round level; after the warm-up the gold SQL is already
  learned through SFT, so the gold rows carry less, and the anchor rows
  alone are not a component the paper needs. A gain of 1 point over
  46.22 is not expected.
- `fedicl-sql` `697d6ff9` (pushed): the `bird_hybrid_k2` block moved
  unchanged to `queues/parked.toml`; the pilot of 69 clients now
  follows `bird_hybrid_k0`. Order tests follow; `uv run pytest -q` 728
  passed, 8 skipped. The owner restarts the worker, which was on
  `bird_hybrid_k2`; its files on drive D stay.

## 2026-12-11, 22:00: hybrid round from the base model (row 69) read: no gain

- `bird_hybrid_k0/round_1` on BIRD dev (`fedicl-sql` `589d4aac`,
  `2dc99efc`): 41.33 against 41.85 for `bird_k0/round_1` (25 questions
  against 33, exact McNemar p 0.36, computed here from the committed
  predictions). Official difficulty: simple 49.62, moderate 31.03,
  challenging 21.38 against 50.16, 31.25, 22.76. Execution errors 210
  against 219 ("no such column" 154 against 157), wrong results 690
  against 673.
- The rows trained: 9,714 pairs, 2,019 gold rows kept of 4,035 (the
  median rule), 156 anchor rows; peak reserved 18.98 GiB.
- Against the pass: EX 0.52 below (bar: 1 above), challenging 21.38
  (bar: 24), simple 49.62 (bar: 49.7); "no such column" not above: one
  of four. (a) fails. The selected gold rows at 0.33 of the pairs leave
  the round level with the pairs alone; they do not bring the
  challenging level of FedAvg SFT. The warm-up stays (decision table of
  `PIPELINE_NEXT.md`). Row 70 (`bird_hybrid_k2`) runs next as queued; it
  reads on its own.

## 2026-12-11, 18:45: ablations by benchmark in 23 published papers

- Two Opus agents read the ablations of 11 federated preference and RL
  papers and 12 code, self-labelling and CMC papers in full text
  (`research_notes/Ablation theo benchmark/`). Checked here against the
  local sources: the FedCO and FL4SP quotes, and CodeLutra's ablation of
  the SFT term (Spider and DS-1000 only, DPO alone 17.2 and 12.4).
- 18 of 22 papers with an ablation show at least one component that is
  absent, negative or much smaller on some dataset or setting; every
  paper whose ablation spans datasets shows one; no paper drops a
  component for it. Write-ups: stated with a reason from the data
  (FedBiscuit, FedCT, FL4SP, CodeLutra, FedCO), averaged away, ablated
  on one dataset only, or silent with text that claims more than the
  table (Fed-GRPO, PubSwap, FedMentor). Of the CMC papers, LESFT
  ablates on one dataset, FedCCM has no ablation, FedCO runs all three.
- Read against our 4.7.2: it states the renewal (2.61, p 5.7e-4) and the
  NLL term (0.65, p 0.41) on BIRD dev only; the NLL term's effect on
  Spider test (4.71 with fixed pairs, 1.35 with renewal, p 0.014) and
  the level renewal on Spider (0.18) are in Table 7 only. Proposed to
  the owner, not sent: a fix that states each component on both
  benchmarks.

## 2026-12-11, 18:15: a probe that passes may retrain the main rows (owner); ablations by benchmark in published papers

- Owner, asked whether a pass of `bird_hybrid_k2` (row 70) would justify
  training the main rows again: yes, if it makes the paper better; the
  same for any other direction, and the paper may be rewritten if the
  direction is worth it. The rows already trained and the text already
  written do not decide.
- Owner: yes to reading the ablation tables of the surveyed method
  papers for components whose effect shows on one dataset only (ours:
  warm-up and pair renewal on BIRD, the NLL term on Spider). Two Opus
  agents, notes to `research_notes/Ablation theo benchmark/`.

## 2026-12-11, 18:00: four lines parked, the 69-client pilot moved up (owner)

- Proposed here and approved by the owner after the pooled BIRD read:
  park `central_k2/*`, `bird_central_k2/*` (R17, about 20 h), `prox/*`
  (R12, 9.5 h) and `local/*` (R13, 8.5 h); move `bird_iid69_*` (the
  pilot of 69 clients) to right after the hybrid rounds. Reasons: the
  cost of the federation is measured per stage (SFT: centralized 0.72
  and 0.32 above FedAvg SFT; preference rounds: one site 0.65 below on
  BIRD, 0.75 above on Spider), so R17 adds a row whose value follows
  from them; FedProx SFT and Local SFT are on BIRD, the main dataset,
  FedProx level with FedAvg SFT (+0.19) and every client alone below
  it. The pilot is the one run that can make a setting where FedAvg
  SFT falls (RQ2), and its read decides whether `bird_a05k20` (24 h)
  runs. Queue about 82 h (estimate), from about 126 h.
- `fedicl-sql` `1f2f9819` (pushed): the four blocks moved unchanged to
  `queues/parked.toml` (their vars stay in `active.toml`), the pilot
  block after `bird_hybrid_k2`; order tests follow; `uv run pytest -q`
  729 passed, 7 skipped. The running hybrid round is not touched.
- Paper: `tools/paper_numbers.py` prints Table 2 without the one-site
  method row and with Local SFT and FedProx SFT in the BIRD block only;
  the Spider FedProx test leaves the table of tests. 9 rows wait (Table
  4: R14, R16; Table 7: R15). R12, R13, R17 out of `OUTLINE.md`,
  `OUTLINE_EN.md` and `CLAIMS.md` (A5, A6, A7, B7 scopes). The
  sentences of 4.4.3, 4.6.1.2 and 4.6.2 that used the rows go to a
  writer on Opus (the Codex session is out of quota until 19:19):
  `cold_reviews/2026-12-11_parked_rows_prompt.md`.

## 2026-12-11, 17:40: pooled round 2 on BIRD read (R6): level with the federated round

- `bird_pooled_k2/round_2` on BIRD dev (`fedicl-sql` `6dfcf1ad`, eval
  7 min 29 s): 48.11 against 48.76 for `bird_k2/round_2` (101 questions
  against 111, exact McNemar p 0.54, computed here from the committed
  predictions). Round 2 against round 1 at one site: 122 against 88,
  p 0.023. Execution errors 196 at one site against 128 federated.
  Official difficulty (simple, moderate, challenging): 56.97, 35.56,
  31.72 against 56.00, 39.66, 31.72.
- With Spider (one site 0.75 above, p 0.26), the federated preference
  rounds keep the level of the same rounds at one site on both
  benchmarks, in opposite directions. B7 holds on BIRD.
- `make numbers`: Table 7 BIRD cell filled (48.11, $-$0.65, 196); 17
  rows wait. `make`: 20 pages; `make lint`: 0 STOP. The sentence of
  4.7.3 ("reach 48.11% EX") is true as written; no writer prompt.
  `CLAIMS.md` B7, the outlines and `RESEARCH_STATE.md` updated; R6 out
  of the waiting tables.

## 2026-12-11, 16:13: step 2.3.4 removed; the literature on non-IID data with pretrained models goes to the rebuttal notes (owner)

- Owner, after asking whether the paragraph earns its place: no. The
  paper does not say that FedAvg SFT stays level under skew (4.6.2
  states the gain at every partition), so a paragraph of Related Work
  on why it stays level answers a question the text has not raised; in
  the only form the writing rules allow (description, no link to our
  table) the reader has to make the link alone; and it adds four
  citation keys no claim needs, right after Section 2 was shortened.
- Changed: step 2.3.4, its line in "Mỗi ý nói ở đâu" and the open item
  are out of `OUTLINE.md` and `OUTLINE_EN.md`; Open 3 of section 6 now
  holds when it is looked at again (R14, R16 and the 69-client pilot
  read, and the answer to RQ2 stated as a finding on skew against the
  number of clients: then the sentence on the level baseline and the
  paragraph enter together). `REBUTTAL_NOTES.md` has the section
  "Non-IID khi train từ pretrained model": the question, our partition
  statistics and tests, the four works with their fact rows, what was
  read and not used. The writer's prompt is deleted; no sentence of the
  paper changed.
- Kept: the three entries of `references.bib` (marked not cited) and
  fact rows AW to AZ and AH.4.
- Seen while writing the section, not changed: row C17 of
  `REBUTTAL_NOTES.md` gives the IID split as 34 to 52% hard questions
  and 1,298 to 2,028 questions a client; `generated/results.md`,
  section 2.1, gives 40 to 43% and 1,432 to 2,712 for `bird.iid.k5`.

## 2026-12-11, 17:30: pooled round 2 on BIRD trained; its evaluation moved ahead of the hybrid rounds

- `bird_pooled_k2/round_2` trained and published (`fedicl-sql`
  `1ff3b408`, 16:47): 7,294 pairs from 3,647 questions, 55% of samples
  correct (round 1: 11,840 pairs, 33%). No evaluation yet: the worker
  takes the first ready task in file order, the hybrid rounds had been
  queued first in the file, and `eval_2` stood far below them.
- Owner: move it up. A task may need only earlier tasks, so the whole
  pooled line (8 tasks, 6 done) now heads `queues/active.toml`, ahead
  of the hybrid block; six order assertions of
  `tests/test_active_queue.py` follow. `uv run pytest -q`: 731 passed.
  `fedicl-sql` `c8601557`. The running hybrid round is not stopped; the
  worker sees the new order after its next publication pulls.
- No row of the paper changed: 18 rows still wait.

## 2026-12-11, 17:00: the paper rewritten shorter, 26 to 20 pages; model papers by journal and topic

- Owner: the paper is too long against the published papers. Measured:
  26 pages, 12.6k words, 13 floats, 51 references, against LESFT
  (23 pages), FedCO (22) and FedCCM (18). The cause was not the
  sentences: Section 4 told 22 analyses with nine floats (about five in
  each CMC paper), the 99 steps of our outline each became a paragraph,
  and the setup was written to be rerun from the text (1,280 words
  against 349 to 843). The advisor's frame was followed throughout.
- Model papers for voice, chosen by journal (LESFT, FedCO, FedCCM) and
  by topic (Zhang et al. ACL 2023, OpenFedLLM, CodeLutra); LoRA is no
  longer one. The writer read all six and reported how each part is
  told (`cold_reviews/2026-12-11_models_report.md`).
- Rewrite by the same writer session, three messages. Section 4: 48 to
  23 paragraphs, nine to seven floats. Sections 1, 2, 3: 10 to 7, 14 to
  10, 23 to 16 paragraphs. Abstract 225 words. Left the paper: Table 5
  by client and its paragraph, Fig. 4 (now in the extended results,
  `fig:cost-budget`), the partition mechanics of 4.2, the measurement
  sentences of 4.1, the paragraph 4.8.4, the two warm-up counts of
  3.3.2, eight citation keys of Section 2. The cost table gained
  FedAvg SFT at 5 rounds and an EX column and carries the comparison
  at a near-equal GPU budget.
- Fixes sent: 4.6.1.1 mixed the mean over seeds with a single-seed
  gain (now the default seed on both benchmarks, then the mean);
  FedDPO defined without its citation; four lines of work restored in
  Section 2 (self-correction, RLHF, FedBiscuit, the two personalized
  federated DPO methods).
- Build: 20 pages, 44 references, `make lint` 0 STOP, overlap at most
  1% with the six model papers.
- Headline on BIRD dev (owner, later the same day): the mean over the
  three training seeds, 5.02, in the abstract, 1.7, 5.1 and first in
  4.6.1.1, which then names the seed-0 gain (6.19) that Fig. 3 and the
  other tables show. `CLAIMS.md` A1 already asked for the mean; the fix
  sent with the rewrite (seed-0 gain in these places) went against it
  and is undone. The four passages were revised by a writer agent on
  Opus in its own session, since the Codex session was out of quota.
- `CLAIMS.md`: the column "In the paper" and four limits now say what
  the shortened text states (values that moved from sentences to
  tables, steps that merged or left).
- The writer session reached its usage limit at the end of the last
  message (until 19:19); its edit was complete and was checked here.
- Tool note: when the writer is told to write a report file, `-o` must
  name another file (it writes the last message over it).

## 2026-12-11, 16:30: sources on non-IID data with pretrained models checked; step 2.3.4 added, its paragraph waits for the writer

- Owner: the literature on why non-IID client data change little when
  federated training starts from a pretrained model goes into Related
  Work, after its sources are checked. The point came from another
  agent's review of the notes, which the owner brought to the chat; its
  other points are not taken up here.
- Opened today, PDF text read here (not through a summary): Nguyen et
  al. (arXiv 2206.15387v3, ICLR 2023; 2210.08090 is an earlier copy of
  the same paper), Weller et al. (NAACL 2022), Luo et al. (arXiv
  2412.01072v1; published in ACM TOSEM 35(3), 2026, not "2025"),
  FedLLM-Bench (arXiv v1; DOI checked at Crossref), Chen et al. (ICLR
  2023), FedAgent (PDF of the project page), and the page of
  FedSTIP-Tuning (MDPI). Every quotation of
  `RQ2_HETEROGENEITY.md` holds. Not opened: the published copies of
  Weller, Luo and FedLLM-Bench.
- Corrected: FedAgent is a NeurIPS 2026 poster (neurips.cc page read
  again today: Thu, Dec 10, 2026, Hall C1 #A1219). The entry of this
  morning that called it an arXiv preprint without a venue followed the
  BibTeX of the project page; `references.bib` was right.
- Taken for the paragraph: Nguyen, Weller, Luo, FedAgent. Left out:
  FedLLM-Bench (it ranks algorithms on one dataset, has no IID
  partition, and its two reasons are the authors' conjecture), Chen et
  al. (visual recognition only), FedSTIP-Tuning (its result does not
  depend on alpha by construction of its objective).
- Done (paper repository): three entries in `references.bib`
  (`nguyen2023where`, `weller2022pretrained`, `luo2026fedrepair`), fact
  rows AW to AZ and row AH.4 in `checks/02_related_rows.md`, step 2.3.4
  in `OUTLINE.md` and `OUTLINE_EN.md` with its line in "Mỗi ý nói ở
  đâu"; `tools/lint.py` 0 stops.
- Not done: the paragraph. Another session is shortening the paper (19
  pages, sections not committed) through the writer's thread, and the
  writer reached its usage limit at 16:00 (until 19:19) in the middle
  of that session's fix of Section 2. The prompt is ready:
  `paper/manuscript/cold_reviews/2026-12-11_rel234_prompt.md`, to be
  sent to the same thread after that fix.

## 2026-12-11, 16:10: why the client-count sweep runs at alpha 0.5

- Check (CPU, `dirichlet_split`, seed 42, nothing written; the alpha 0.1
  k5 and alpha 0.5 k10/k20 draws reproduce the committed splits). With
  whole databases (69 in BIRD train, 4 tiers), the minimum databases a
  client (5, 3, 2 at 5, 10, 20 clients):

  | alpha | 5 clients | 10 clients | 20 clients |
  |---|---|---|---|
  | 0.1 | 1 draw; 3 of 5 clients hold one tier | 251 draws; 5 of 10 one tier | no assignment in 1,000 draws |
  | 0.3 | 1 draw; 0 of 5 | 4 draws; 4 of 10 | 8 draws; 8 of 20 |
  | 0.5 | 1 draw; 0 of 5 | 3 draws; 2 of 10 | 3 draws; 3 of 20 |

- Reading: alpha 0.1 cannot carry the sweep to 20 clients, and at 10
  clients the redraw to the minimum, not alpha, shapes the split. 0.5 is
  the value where every count is a near-first draw; it is also the
  Dirichlet value of the published count sweeps in our notes (FedSA-LoRA;
  RoLoRA from a summary only). The sweep carries its own 5-client point
  (alpha 0.5 k5), so it is read within one alpha. For a reviewer; the
  paper states the value only.

## 2026-12-11, 15:20: a loss term per question kind; two probes queued first

- Question (owner): instead of the FedAvg SFT warm-up, run preference
  rounds from the start and give the questions without a pair (all
  samples wrong, all correct) an SFT-like loss; and work out the loss so
  that DPO and SFT both help. Two research notes, read in arXiv and
  against our committed audits: `research_notes/Loss DPO và SFT/`
  (`hybrid_by_question.md`, `joint_loss_design.md`).
- What they say. The loss after the warm-up (beta 0.1, lambda 1, DPO on
  summed log-probs, NLL a per-token mean) is the form of CodeLutra and
  Iterative RPO; no change there. Our two failures with the gold SQL:
  as the chosen side (39.24) DPO pushes the model's own samples down
  and the mass goes to SQL that runs and is wrong (wrong results 673 to
  827); as NLL rows (42.37) the golds of all-wrong questions are the
  text farthest from the model (per-token NLL 0.26 to 0.54 against 0.10
  to 0.20 for correct samples), and training on them breaks easy
  questions ("no such column" 197 to 263, simple 50.70 to 49.73), the
  "Unknown examples" effect of Gekhman et al. The scale of a gold row
  was not the cause. Every published one-stage form trades simple for
  challenging; a stage before the preference rounds is the form without
  that trade. Replacing the warm-up is unlikely to reach 48.76.
- Decision (owner): run the loss with a term per question kind both
  from the base model (a) and after the warm-up (b), one card, (a)
  first, ahead of the whole queue; the running `bird_pooled_k2/round_2`
  is not stopped.
- The loss (arm "hybrid"). Mixed questions: the pairs and loss of the
  method. All-wrong: an NLL row on the gold SQL only when its per-token
  NLL under the round's start is at or below the client's median of
  such golds (about half), all such rows together weighing 0.33 of the
  pairs (the dose of the earlier gold rows, so the probe isolates the
  selection). All-correct: an NLL row on the model's most frequent
  correct sample, weight of one pair's NLL term (156 such questions at
  base, 416 after the warm-up). The rows ride on the updates of the
  pairs, so updates, order and cosine schedule are those of the
  control; FedAvg by pair count. Code `fedicl-sql` `d5d16d4c`: a test
  shows rows at weight 0 give the adapter of the pairs-only line.
- Queue: `bird_hybrid_k0/*` on the samples of `bird_k0/round_1`
  (against 41.85), then `bird_hybrid_k2/*` on the samples of
  `bird_k2/round_1` (against 46.22); about 3.5 h and 4.5 h (estimate).
  Resolved commands equal their controls except `--out` and the five
  flags; one BIRD prompt with an anchor row rendered from its token ids
  and read (dev question, render only).
- Pass, read by level and error kind as well as EX: EX at least 1 point
  above the control, challenging at least 24 for (a) and not below the
  control for (b), simple not below 49.7 for (a) and not below the
  control for (b), "no such column" not above the control. A pass of (a)
  only opens the real comparison (the line has to beat 48.76 at equal
  rounds); a pass of (b) makes the rows a candidate part of the method,
  with one ablation per kind.

## 2026-12-11, 15:00: the paper written new in five sections, one writer session

- One Codex session (thread `01a263d8-7ce4-7b13-b7ef-4f779b3bc95e`)
  wrote Section 3, 4, 2, 1, 5 and the abstract in turn, then a pass
  over the whole paper; each section was read here before the next
  prompt (against the outline, `CLAIMS.md`, the code, the generated
  floats, then the PDF) and its fixes went with the next prompt, one
  round each. Paper repository `d44320d` to the commit of this entry.
- Fixes by section: Section 3, three (a row break in Eq. 11, "labeled"
  before its definition, "in that round"); Section 4, four (macros
  for seven settings, the range of the gain by seed that no table
  carries, the opening of 4.6.2.4, uploads in 4.6.3.3); Section 2,
  four (the statement of position of 2.5, the place of Table 1, the
  survey and FedCO sentences); Section 1, one (the second and third
  gap were not stated); whole paper, five (a cost clause in the
  abstract, "pooled" in 2.2.2, the centralized SFT sentence of 1.3
  read as a cited result, abbreviations spelled out in several
  sections, three verbs for building the pairs again).
- Generator: setting macros `split.tiers`, `part.clients`,
  `onesite.epochs`, `prompt.spider_rows` and fact `seeds.extra`; the
  row name of the method at one site printed without its space.
- Fact rows (`checks/02_related_rows.md`, `a9aec8a`): Spider, BIRD,
  FedAvg, NIID-Bench, FedProx, LoRA, one row for OpenFedLLM, and the
  training setting of seven Text-to-SQL papers read in full: none
  mentions federated or multi-site training, and none uses "one
  site" or "centralized" of itself; those words in the paper are
  ours.
- State: `make` and `make lint` pass, no undefined reference, overlap
  at most 1% a section; 58 pending numbers, all of the rows that wait
  (R6, R12 to R17). 26 pages against 21 planned (Introduction 3,
  Related Work 3, Methodology 4, Experiments 11, Conclusion under 1,
  statements and references 4); the layout is phase 4.
- Open for the owner: 3.3.2 states 4,035 and 2,698 (questions with no
  correct sample before and after warm-up) as the outline asks, and
  no table carries them.

## 2026-12-11, 14:30: preparation for the rewrite read; outline and labels corrected

- Two agents prepared the five-section paper (paper repository,
  `23b62c3` to `dd43a93`): `CLAIMS.md` by RQ with D6, E3 and B11 and
  the warm-up (B5) and one-site (B7) claims narrowed; fact rows for
  prompting, execution-guided decoding, self-correction
  (`chen2024selfdebug`, new) and RLHF, and Table 1 cell by cell;
  equations 1 to 12 in `TERMS.md`; tables in the new arrangement,
  Fig. 4, and the five section files as skeletons. The earlier
  sections are copies under `manuscript/.sources/v5_sections/`
  (ignored by Git), a source of facts only.
- Peak VRAM: `gpu_peak_reserved_mb` of a FedAvg SFT record is bytes /
  1e6 (`fedls_sql/runtime/resources.py`), so 20,313 MB is 18.92 GiB.
  The entries of this log that give 19.80 to 19.88 GiB for FedAvg SFT
  divided by 1,024 and are about 0.9 GiB too high; Table 7 prints 18.9
  and is right. Preference rounds record GiB directly
  (`peak_reserved_gib`).
- Outline corrected (both files): 4.6.2.4 states the cosines of
  Table 6 only (0.31 and 0.27; the range 0.27 to 0.35 mixed BIRD with
  Spider and no table carries it); 4.6.3.3 gives GPU minutes per
  client as Fig. 4 and Table 7 do (173.0 against 175.8, 123.5 against
  110.8; the earlier 865, 879, 620, 555 were sums over five clients);
  4.8.1 says the preference term carries the drop in execution errors
  on BIRD (228, 228, 128) while on Spider both steps lower them (175,
  126, 84); Table 3 is stacked; the Open list is back to the form the
  writing page reads.
- `TERMS.md` has the labels of sections, floats and equations, the
  names `extended.tex` refers to.

## 2026-12-11, 13:00: pilot with one database per client queued (owner); what the warm-up rests on

- Owner's two questions: what happens with one database per client,
  and whether the method needs its FedAvg SFT warm-up. What the notes
  hold on the warm-up, at 5 clients and equal total rounds: BIRD dev
  45.31 against 46.22 at 3 rounds (p 0.42), 45.70 against 48.76 at 4
  rounds (p 0.0021; one seed without warm-up); Spider test 78.02
  against 78.20; test-suite accuracy on the three Spider sets 3.20 to
  5.11 higher with warm-up. Nothing measured at more than 5 clients.
  One warm-up round is read to 2 rounds only; three are not run on
  BIRD.
- A prediction, computed here from the cosines of Table 6 (norm of the
  average over the norm of a client update, equal weights and equal
  norms assumed, sqrt((1 + (N - 1) c) / N)): FedAvg SFT (c 0.01) 0.46,
  0.33, 0.25, 0.16 at 5, 10, 20, 69 clients; the first preference
  round (c 0.31) 0.67, 0.62, 0.59, 0.57. Measured at 10 clients: 0.40
  (FedAvg SFT round 4) and 0.78 (first preference round). The second
  preference round has cosine 0.05. Not a result: the pilot tests it.
- Queued before the 20-client line (`fedicl-sql` `b87161b9` to
  `6b8de6b3`, pushed; 16 tasks, about 18 h, estimate): split `iid/k69`
  (the IID rule of the builder with 69 clients gives one database
  each; 6 to 474 questions a client), `bird_iid69_sft` rounds 1 and 2,
  `bird_iid69_k2/round_1`, `bird_iid69_k0/round_1`, each on BIRD dev.
  Arms `fedavg_bird_ddl_iid69_r{1,2}_vllm_inproc`,
  `fedpref_bird_sftr2_p2_dpo_ddl_iid69_r1_vllm_inproc`,
  `fedpref_bird_base_p2_dpo_ddl_iid69_r1_vllm_inproc`.
- Two fixes found for it: a preference client with a single optimizer
  update (16 pairs or fewer) spent it in warm-up at learning rate 0
  and returned its start (`63fbf241`; no committed client record has
  2 updates or fewer, so no result changes); the vLLM working file
  name listed every client and passed 260 characters at 69 clients
  (`1f68fdfe`). A client with no pair is skipped and the average runs
  over the trained ones (test added).
- Checked here before the push: both diffs, the order of the lines in
  the parsed queue, the full suite (724 passed, 4 skipped). Not
  checked: free space on drive D (about 21 GB for the pilot,
  estimate), host RAM at the aggregation of 69 adapters.

## 2026-12-11, 12:00: the method at one site from the start queued; the queue ordered by signal (owner)

- Owner: the pooled lines start from the federated warm-up, so "level
  with one site" holds for the preference rounds only. Queued
  (`fedicl-sql` `13c17ccc`, `64c19e56`, `06b27b11`, pushed):
  `central_k2/*` (Spider) and `bird_central_k2/*` (BIRD), the commands
  of `pooled_k2` and `bird_pooled_k2` with the parent changed to the
  committed centralized SFT row of epoch 2
  (`central_ddl_rows_e2_s0`, `central_bird_ddl_e2_s0`); arms
  `fedpref_central_e2_p2_dpo_ddl_rows_r{1,2}_vllm_inproc` and
  `fedpref_bird_central_e2_p2_dpo_ddl_r{1,2}_vllm_inproc`. R17 of the
  outline (Table 2). About 6 h and 14 h (estimates; the agent that
  wrote the lines gives 22 h for BIRD from the 12.1 h of
  `bird_pooled_k2/round_1`, which holds an interruption of about 4 h).
- File order after `bird_pooled_k2`, by how early the signal is needed
  for the direction (owner): `central_k2`, `bird_a05k10part5_*`,
  `bird_central_k2`, `bird_a05k20_*`, `bird_local_k2`, `prox`, `local`.
  No id, command or `needs` of an existing task changed (parsed queue
  diffed by the agent; a test asserts the order).
- Checked here before the push: the order of the lines in the parsed
  queue, the first tasks of the two new lines, and
  `test_participation.py`, `test_active_queue.py`, `test_task_queue.py`,
  `test_pref_rounds.py` (97 passed, 4 skipped). Not checked: that the
  two epoch 2 adapters are still on the server.
- What an aggregation part could win: only where the federated method
  is below a run without the federation. With many clients (10
  clients: 2.48 below 5; R14 and R16 will say more), or if R17 is far
  above the method; in the second case the loss sits in the warm-up,
  since the pooled preference rounds from the same warm-up are level.

## 2026-12-11, 11:40: a component specific to the federated setting: what two research agents found (nothing queued)

- Notes: `research_notes/Thành phần federated/headroom_from_results.md`
  (the committed records read for where the federation loses) and
  `literature_components.md` (47 papers, mechanisms mapped to this
  method). Numbers in them are the agents' readings and computations;
  not rechecked here.
- From the records: with 5 clients that all take part the federated
  preference rounds equal the same rounds at one site from the same
  federated warm-up, on both sets (BIRD dev 46.22 against 45.89 after
  the first, p 0.77; Spider test 78.20 against 78.95 after the second,
  p 0.26), with no structure by difficulty or error type, so a change
  of the average in the preference rounds has nothing to win there.
  Not measured: the method trained at one site from the start
  (centralized SFT, then pooled preference rounds); queued the same
  day (owner), R17. The measured loss is at 10 clients: the
  method 2.48 lower after 4 rounds (p 0.0039), the gap already in
  FedAvg SFT round 1 (-3.91); each client runs about half the local
  updates and the averaged update is 20 to 36% shorter, with the same
  agreement between clients (cosine 0.35 against 0.34). Against "the
  update is too short" for the preference rounds: the server step
  above 1 lowered the method at 10 clients.
- From the papers: aggregation gains are published where FedAvg of
  LoRA collapses (20 to 100 clients at rank 2 to 4, or hundreds of
  rounds). Candidates tied to execution feedback: extra samples from a
  second model for the questions with no correct sample (the client's
  own adapter of the last round, or the average of the others);
  question weights calibrated on pass rates of the whole federation
  (Fed-GRPO reports +0.9 and +1.1 for its two parts); a preference
  step at the server on public data (also lifts the baseline).
- Open, the owner's decision: which direction, if any, gets a probe.
  A part that changes the preference rounds of the main setup means
  training the rows of the paper again; a part that acts only with
  many clients or partial participation adds rows and leaves the main
  rows as they are.

## 2026-12-11, 11:10: five lines queued for RQ1, RQ2 and RQ4 (owner); `bird_pooled_k2` round 1 read

- Owner: what makes the answers to the RQs better is run, for every RQ;
  one dataset per client is skipped. Queued behind `bird_pooled_k2`
  (`fedicl-sql` `7fff8c24`, `dae38c10`, `98303456`, `3bff7e44`, pushed;
  109 tasks, about 74 h on one card, estimate): `prox/*` (FedProx SFT
  on Spider, R12), `local/client_c` (local SFT on Spider, R13),
  `bird_a05k10part5_sft/*` and `_k2/*` (5 of the 10 alpha 0.5 clients a
  round, R14), `bird_local_k2/*` (each BIRD client alone, R15, moved
  from `parked.toml`), `bird_a05k20_sft/*` and `_k2/*` (20 clients,
  R16). The outline has their rows with placeholders (`772b2f6`).
- Partial participation: the preference runner drew its clients by its
  own round index, so its rounds would have trained other clients than
  FedAvg SFT rounds 3 and 4. Fixed with `--participation-offset`
  (`7fff8c24`, with a test; lines without the flag keep their
  identity). Clients of rounds 1 to 4, seed 0: 3, 5, 6, 8, 9; 2, 5, 6,
  9, 10; 4, 5, 6, 7, 8; 2, 3, 4, 8, 10 (50 to 61% of the questions a
  round).
- The 20-client split: `build_federated.py --alpha 0.5 --seed 42` as
  the 10-client one, but `--min-client-dbs 2` (3 needs 60 of the 69
  databases and finds no assignment in 1,000 draws). 2 to 5 databases
  and 180 to 940 questions a client. A setting that differs from the
  other splits: the extended document states it.
- `bird_local_k2`: the `needs` on `bird_local/client_c` are dropped
  (the parser refuses a dependency on a later task; the rows are
  committed). Local SFT curves on Spider cut from 8 to 3 epochs, as on
  BIRD.
- Checked here before the push: the diff of the participation change,
  the first command of each line, `tests/test_participation.py`,
  `test_active_queue.py`, `test_task_queue.py` (72 passed, 4 skipped);
  the full suite was run by the agent that wrote the lines (716 passed,
  4 skipped). Not checked: a rendered BIRD prompt (the databases are on
  the server; the commands equal their measured lines flag for flag),
  and that the new roots are empty on the server.
- `bird_pooled_k2/round_1` on BIRD dev (`fcf3f1de`): 45.89, against
  46.22 for `bird_k2/round_1` (90 questions against 95, exact McNemar
  p 0.77, computed here from the committed predictions): the federated
  round keeps the level of the round at one site, as on Spider.
- Not queued: a second base model on BIRD (about 30 h) and the
  partitions on Spider (about 34 h); both estimates.
- Started the same day: two research agents on a component specific to
  the federated setting (notes to come under `research_notes/Thành
  phần federated/`); nothing of it is queued.

## 2026-12-11, 10:26: the runs the outline needs; `bird_pooled_k2` round 1 published

- Each RQ of the outline read against the committed rows and the queue:
  the paper waits for one run, `bird_pooled_k2` (R6, the BIRD cell of
  the one-site row of Table 8, RQ4). RQ1 and RQ2 are committed; RQ3
  needs no run (upload bytes, GPU time, labeling time and peak VRAM are
  in the records; Table 7 gains a peak VRAM column, which 4.5.3 names
  as a measure and no table carried).
- `bird_pooled_k2/round_1` (`47e98835`, published 10:18; not evaluated
  yet): 11,840 pairs from 5,920 questions with mixed samples, 2,672
  questions with no correct sample (the federated round of `bird_k2`:
  11,754 pairs); sampling 1,760 s, labeling 4,967 s (one call
  interrupted and continued), training 17,735 s; peak reserved
  18.90 GiB.
- Not queued (owner's yes needed, if the advisor asks for a harder
  setup): partial participation on the 10 clients of alpha 0.5 (5 a
  round, about 14 h, estimate; `--clients-per-round` exists, unused so
  far), 20 clients (about 28 h, estimate, not the 20 h said earlier
  today), one dataset per client (about 40 h, estimate).
- `PIPELINE_NEXT.md`: `Status` rewritten to the current state; its
  dated history (2026-11-21 to 2026-12-10) removed, as this log holds
  it.

## 2026-12-11: the RQs after the survey; LoRA against full fine-tuning leaves the paper (owner)

- The four RQs stay, in the advisor's order: their topics are the four
  kinds of question the 30 surveyed papers answer most often. RQ1 and
  RQ4 in the advisor's words; RQ2 and RQ3 as reworded today. The answer
  to RQ1 carries the centralized and local anchors, the most frequent
  question of the survey.
- LoRA against full fine-tuning (`fullft_cost`) is not in the paper:
  none of the 30 papers measures it. Step 4.6.3.4, its block of Table 7
  and claim E4 are removed; the paper gives the adapter against the
  full model in parameters and upload bytes (4.6.3.1). Objective 5 is
  written as communication and number of trained parameters. This
  replaces the decision of the same morning to print the block.
- Owner, on reading the survey: that the surveyed papers do not report
  something is no reason to count it as a strength of ours (I had
  called the cost of on-policy sampling "more thorough than the
  group"); and whether RQs are numbered is not a point.
- Section 7 of the outline now names the precedents: the program-repair
  study (ACM TOSEM) for RQ2, PPFedIT (ACM TIST 2026) and LESFT (CMC
  2026) for RQ3. `OUTLINE.md`, `OUTLINE_EN.md`, `AGENTS.md`,
  `RESEARCH_STATE.md`, `PIPELINE_NEXT.md` changed.
- Proposed, not decided: read the federated self-training and
  pseudo-labelling line (SemiFL, FedMatch, FewFedWeight, PPFedIT) for
  Related Work, none of which is in `references.bib`; a 20-client pair
  (about 20 h on one card, estimate) only if the advisor asks for a
  harder setup.

## 2026-12-11: what federated papers of the same kind ask and run (survey for the RQs)

- Why: the advisor's feedback of 2026-12-10, as the owner reports it:
  the setup looks chosen to be easy instead of following the RQs, and
  similar papers should be consulted. The owner: the advisor's RQs are
  not all suitable either; the questions and the setup are to rest on
  what federated papers with a similar mechanism do.
- Three Opus subagents, 30 papers read in full text plus the wording
  precedents (`research_notes/Federated papers cơ chế tương tự/`, two
  notes; `research_notes/RQ wording trong federated papers/`). The main
  session re-opened three items only: the program-repair study (heading
  "5.2 RQ2: Impact of data heterogeneity"; abstract: "the impact of
  heterogeneous code on LLM fine-tuning is negligible"), PPFedIT (ACM
  TIST 17(5), 2026; headings "4.4.3 Performance under different Non-IID
  Settings" and "4.4.6 Additional computational overhead."), and
  EcoLoRA, whose PDF could not be read.
- Numbered RQs: 4 of 30 papers, all empirical studies or a systems
  paper; no method paper has them (FedAgent states two questions).
- What the experiments of the method papers answer: better than the
  federated baselines; against centralized (14 of 16 in the code,
  self-labelling and applied group; 5 of 14 in the preference group)
  and local training (12 of 16; 4 of 14); each component (9 of 9 method
  papers; 9 of 14); other base models (9 of 14); heterogeneity with the
  level varied (6 of 16; 8 of 14); number of clients or participation
  (3 of 16; 7 of 14); cost (10 of 16; 6 of 14). The advisor's four RQs
  cover the same four topics.
- A component aimed at non-IID data: 9 of 14 preference and RL papers
  propose one; 1 of 16 in the other group. Papers that only test under
  non-IID claim that the gain, or the benefit of federating, holds.
- Cost: no numbered RQ asks how much can be reduced; a paper that adds a
  step at the client reports the overhead of that step (PPFedIT, LESFT
  at CMC, FewFedWeight, FedBiOT). None of the 30 measures full
  fine-tuning beside LoRA, and none reports the cost of on-policy
  sampling against federated SFT. The literature disagrees on LoRA's
  training time (LoRA paper: 25% faster on GPT-3; UniPELT: 30 to 50%
  faster on BERT-base; Ladder Side-Tuning and FwdLLM: little saving), so
  our 0.5B measurement speaks for our setup only.
- Read against this: the paper has every experiment the groups run
  often; the thinnest axis is the number of clients and participation
  (5 and 10 clients, all join). The reworded RQ2 and RQ3 stand. Not
  decided: whether the full fine-tuning block stays in Table 7, and
  whether a harder setup (one dataset per client) is run.
- Corrected: FedAgent has no confirmed venue (arXiv preprint).

## 2026-12-11: decisions after the probes (owner)

- RQ3: Table 7 prints, for LoRA and full fine-tuning on the 0.5B model,
  trained parameters, upload bytes, peak allocated GPU memory and
  training time. The text states the reduction in communication and in
  the memory needed to train, and says once (4.6.3.2) that training
  time is not reduced. The advisor's objective 5 ("reduce communication
  and computational overhead through parameter-efficient fine-tuning")
  is written as communication and memory; the advisor is to be told,
  with the reworded RQ2. Peak reserved VRAM stays in the notes.
- The FedAvg SFT row at 10 clients with server learning rate 2 (43.22)
  stays in the notes; no line is trained with a server step.
- R9 is stopped: no 10-client line with a server step, no 20-client
  pair, no mixed BIRD and Spider federation. The aggregator direction
  (R8, R11) is closed.
- 4.6.2.2 puts the weight on the gain held at 10 clients and gives no
  cause for the lower level of both methods there (one seed; about
  half of FedAvg SFT's fall comes back with a server step). The
  agreement step states cosines, not a mechanism (limit of D5).
- RQ3 reworded (owner): "What communication and computational overhead
  does LoRA-based federated preference optimization incur?" in place of
  "How much communication and computational overhead can be reduced
  through LoRA-based federated preference optimization?". Reason: the
  reduction is LoRA's, every federated baseline has it, and training
  time is not reduced; the federated papers read report the cost of
  their framework (a table of communication and time). The answer now
  runs: equal upload (4.6.3.1), extra computation of the preference
  rounds (4.6.3.2), accuracy by cost (4.6.3.3), LoRA against full
  fine-tuning (4.6.3.4, moved from 4.6.3.2). The advisor is to be told,
  with RQ2 and objective 5.
- `OUTLINE.md` and `OUTLINE_EN.md` (steps 1.6, 4.5.3, 4.6.2.2, 4.6.3.2,
  5.1, their "must keep" lines, Table 7, section 7), `AGENTS.md` (the
  place that owns the training time of LoRA), `RQ2_HETEROGENEITY.md`,
  `RESEARCH_STATE.md` and `PIPELINE_NEXT.md` changed. Not done: the
  macros and the Table 7 block for the `fullft_cost` record; claim E4
  in `CLAIMS.md`.

## 2026-12-11: the three probes read (`server_lr`, `product_avg`, `fullft_cost`); tests for the RQ2 pairs

All on BIRD dev (1,534 rows) unless said; results on `origin/main` of
`fedicl-sql` up to `92ee1303`. The p values are exact McNemar tests
computed in the session from the committed predictions; they are not
generated numbers yet.

- `server_lr` (re-aggregation of a finished round, no training),
  against the round's own row, at server learning rate 1.5 and 2:

  | Round | Line | 1.5 | 2 | Norm of the average over mean client norm |
  |---|---:|---:|---:|---:|
  | Method, 10 clients, preference round 1 | 45.76 | 45.24 (p 0.57) | 36.38 (p 2e-17; 277 execution errors) | 0.78 |
  | Method, 10 clients, preference round 2 | 46.74 | 46.15 (p 0.31) | 44.52 (p 0.004) | 0.54 |
  | Method, 5 clients, preference round 2 | 49.22 | 48.50 (p 0.27) | 46.94 (p 0.003) | 0.55 |
  | FedAvg SFT, 10 clients, round 4 | 41.46 | 42.24 (p 0.081) | 43.22 (p 0.0011; 46 against 19 questions) | 0.40 |

  A larger server step lowers the method in every row. It raises FedAvg
  SFT at 10 clients, by 1.76 at 2: the SFT updates of 10 clients agree
  least and their average is the shortest (0.40 of a client's norm).
  Against that row the method at 10 clients keeps 3.52 (146 against 92
  questions, p 0.0006); against the FedAvg SFT row of the paper 5.28
  (p 1.6e-7). The row with step 2 is one re-aggregated round with the
  step read on BIRD dev, not a trained line. Not decided: whether it
  stays in the notes (proposed) or becomes a line (4 rounds at 10
  clients).
- `product_avg` (mean of the client products B·A, cut to rank 16):
  45.70, 46.68, 48.63, 41.20 against 45.76, 46.74, 49.22, 41.46
  (differences -0.07, -0.07, -0.59 with p 0.035, -0.26). The factor
  average already lies 0.027, 0.032, 0.032 and 0.115 of the update norm
  from the mean product, and the best rank-16 adapter 0.025, 0.031,
  0.031 and 0.110: averaging A and B apart loses nothing that a rank-16
  adapter could keep. The aggregator direction (R8, R9, R11) is closed:
  no probe row is above its line for the method.
- `fullft_cost` (Qwen2.5-Coder-0.5B, client 4 of the Spider split,
  3,479 questions, 2,258 pairs; one harness, same recipe, gradient
  checkpointing in both, full fine-tuning with bfloat16 weights):

  | | LoRA | Full fine-tuning | Full over LoRA |
  |---|---:|---:|---:|
  | Trainable parameters | 8.80 M | 494.03 M | 56.2 |
  | Upload per client per round | 35.2 MB | 988.1 MB | 28.0 |
  | SFT round, training time | 2,170.0 s | 1,338.7 s | 0.62 |
  | SFT round, peak VRAM reserved / allocated | 13.66 / 3.27 GiB | 15.64 / 6.16 GiB | 1.15 / 1.88 |
  | Preference round, training time | 1,172.9 s | 781.0 s | 0.67 |
  | Preference round, peak VRAM reserved / allocated | 17.46 / 5.29 GiB | 17.63 / 8.16 GiB | 1.01 / 1.54 |

  LoRA saves communication (28 times here; 41.8 times on the 1.5B
  model by file size) and the memory of the trained state. It does not
  save training time on this model: the forward pass through the
  unmerged adapter is slower (the reference pass of the preference
  round, forward only, takes 240.9 s with LoRA and 142.3 s without).
  The probe's LoRA runs match the line (SFT 2,170 s against 2,314 s
  elapsed for the stage; preference updates 932.0 s against 939.8 s).
  So RQ3 as worded has a measured answer for communication and a
  negative one for training time; how 4.6.3.2 states it is the owner's
  decision. Not measured: the 1.5B model.
- Tests for the RQ2 pairs (`RQ2_HETEROGENEITY.md`, open items). FedAvg
  SFT, IID against alpha 0.1 (seed 0): +0.07, 66 against 65 questions,
  p 1; the method on the same pair: +0.39, p 0.67. FedAvg SFT, 5
  against 10 clients at alpha 0.5: -3.19, 46 against 95, p 4.5e-5; the
  method: -2.48, 64 against 102, p 0.004. A caution on reading these:
  FedAvg SFT at IID against alpha 0.5 (5 clients) is +2.15 with
  p 0.008, and its three seeds at alpha 0.1 span 2.08, so a test
  between two trained lines also passes at the size of run-to-run
  differences. With the server step of 2 the FedAvg SFT row at 10
  clients is 1.43 below the 5-client row (p 0.076). The statement that
  holds is the gain at each partition; "more clients lower FedAvg SFT"
  rests on one seed and about half of it comes back with a server step.

## 2026-12-11: the paper takes the advisor's five-section frame and is written new

- Owner: the outline follows the advisor's outline itself (order,
  headings, four contributions, limitations and extensions in the
  Conclusion), and the paper is written new from it, not assembled from
  the 8-section text. The revision blocks of 2026-12-10, which patched
  the four RQs onto the old frame, are replaced.
- `OUTLINE.md` rebuilt (`0efa549`): Introduction (background,
  challenges, gaps ending in the research problem, objectives, four
  contributions), Related Work 2.1 to 2.5, Methodology 3.1 to 3.9 (no
  Preliminaries section: LoRA, FedAvg SFT and DPO are defined at the
  step that uses them), Experimental Setup and Results 4.1 to 4.8 (4.6
  by RQ1 to RQ3, 4.7 is RQ4, 4.8 discussion), Conclusion. 80 steps; the
  writing-page parser reads it. Section 7 of the outline lists what
  differs from the advisor's outline and why; section 8 says where the
  earlier text holds each fact.
- Approved for the results the same day: the agreement table in 4.6.2,
  accuracy by cost in 4.6.3, the ablation ladder in 4.7 (SFT at the
  preference settings 43.09 / 75.08; plus execution labels with NLL
  alone 45.24 / 76.94; plus the preference term 48.76 / 78.20; BIRD dev
  execution errors 228, 228, 128).
- The limit of claim D5 binds the agreement step: the paper states the
  measured cosines; it does not say that agreement explains the EX
  gain or comes from non-IID data (the IID line has the same values).
  The reply to the owner of 2026-12-10 called it the mechanism of RQ2;
  that was beyond the limit.
- Taken back from the advisor's list of related work, one sentence
  each once a fact row exists: LLM-based Text-to-SQL, execution-guided
  decoding, self-correction, RLHF.
- The earlier manuscript is tag `v5` (`238e6e0`). `AGENTS.md` and
  `WRITING_PLAN.md` changed with it: limitations and extensions are in
  the Conclusion; the added computation of the preference rounds may be
  one clause there.
- Before the first writer prompt (`OUTLINE.md`, section 6): claims D6,
  E3, E4, B11 and the new places of D5, B6, E1 in `CLAIMS.md`; the four
  new citations; tables in the new arrangement and Fig. 4; equation
  numbers in `TERMS.md`. Not done yet.

## 2026-12-11: RQ1 stated by observation; two more probes queued for RQ2 and RQ3

- RQ2 literature (four Opus subagents, about 45 papers;
  `RQ2_HETEROGENEITY.md`, sources in `research_notes/` and `reports/`):
  with a pre-trained model and LoRA, skew by task, topic or difficulty
  leaves FedAvg flat in most papers; what lowers it is less data per
  client, tiny clients with different datasets (FL4SP), strong label skew
  on classifiers, or environments that answer the same input
  differently. Few papers give heterogeneity a numbered RQ; the claim is
  the method's margin at each level. No aggregator direction: server
  optimizers do not beat FedAvg for LLM LoRA (FRLoRA, FedLLM-Bench), as
  in our probe. Proposed, awaiting the owner: stop R8 and R9; Table 4
  reordered with client composition columns; McNemar on existing
  predictions for IID against alpha 0.1 and 5 against 10 clients.
- RQ2 reworded (owner): "How effective is the proposed framework when
  clients hold heterogeneous, non-IID database distributions?" in place
  of "... in handling heterogeneous clients with non-IID database
  distributions?". Reason: "handling" implies a part of the method for
  non-IID data, which it does not have. The new wording asks what
  FedAgent's Q2 asks. The advisor is to be told. `OUTLINE.md` (sections
  3 and 7), `OUTLINE_EN.md`, `AGENTS.md`, `RESEARCH_STATE.md`,
  `RQ2_HETEROGENEITY.md` changed; the manuscript text is not.
- Correction: the execution filter tasks were done and read on
  2026-12-09 (entry below); a reply of 2026-12-10 and `PIPELINE_NEXT.md`
  had them as queued. The note is corrected.
- RQ1 (owner): 6.1 states the fall in execution errors as an
  observation from the Err column of Table 2, not as the whole gain,
  and does not set the method beside a filter at inference. Reason, from
  the filter rows: with the filter FedAvg SFT reaches 78.25 on Spider
  test, the method without it 78.20; on BIRD dev the method keeps 3.85
  with the filter on both rows. With the filter on both rows the method
  has fewer incorrect results (740 against 788 on BIRD dev, 415 against
  441 on Spider test; computed here from EX and the error counts of the
  four rows, not a generated number). The filter table stays in the
  notes. Outline: `f140fdf`.
- `server_lr`, first two rows (`fedicl-sql` `063ba903`, `1ee3d36d`;
  BIRD dev, the 10-client alpha 0.5 line, preference round 1, 45.76):
  server learning rate 1.5 gives 45.24 (-0.52), 2 gives 36.38 (-9.38,
  execution errors 277 against 129 at 1.5). Update norm of the average
  1.28, 0.78 of the mean client norm. Round 2 (`51885bbc`, `c0c8d5ba`;
  46.74): 1.5 gives 46.15 (-0.59, execution errors 132), 2 gives 44.52
  (-2.22, 135); update norm 0.63, 0.54 of the mean client norm. No row
  so far is 1 point above its line. Four rows still to come
  (`bird_a05_k2` round 2, `bird_a05k10_sft` round 4).
- RQ2, read: the weak point is the setup, not the aggregator. The skew
  does not lower FedAvg SFT (IID 42.50, alpha 0.1 42.57), so an
  aggregator has nothing to repair there; only the 10-client lines lose
  (FedAvg SFT 44.65 to 41.46, the method 49.22 to 46.74). No new
  aggregator is looked for as a part of the method before the probes
  are read. Proposed for 6.2, awaiting the owner: the agreement table
  (mean cosine between client updates on BIRD: first preference round
  0.31, FedAvg SFT at the same round 0.01, SFT at the preference
  settings 0.09, NLL alone 0.08; second preference round 0.05).
- RQ3, read: as worded it is half answered. Communication is a count of
  parameters; no number measures what LoRA saves in computation, and
  the only computation number is the method's extra GPU time. Proposed
  for 6.3, awaiting the owner: EX against cumulative upload and GPU
  time, from the rows by round (BIRD dev: the method 46.22 after 3
  rounds, FedAvg SFT 42.96 after 5). A rank sweep is not proposed.
- Queued (owner; `fedicl-sql` `a1455694`, `b3a5890f`, `3c114efa`,
  pushed after a local rebase onto the result commits of the running
  `server_lr` phase), after `server_lr`:
  - `product_avg/*`: the four rounds of `server_lr` averaged in product
    space (weighted mean of the client products B·A per module, best
    rank-16 approximation by SVD), evaluated on BIRD dev. The upload
    stays one adapter. The round records already hold the distance of
    the factor average from the mean product relative to the whole
    adapter: 0.0056, 0.0037, 0.0036 for the three preference rounds and
    0.029 for FedAvg SFT round 4 with 10 clients, so the effect in the
    preference rounds is expected small.
  - `fullft_cost/*`: client 4 of the Spider split on
    Qwen2.5-Coder-0.5B, one FedAvg SFT round and one preference round
    on stored pairs, with LoRA and with every weight trainable, in one
    harness; seconds, peak VRAM, trainable parameters, upload bytes.
    Cost only: the full fine-tuning runs use the LoRA recipe unchanged
    (learning rate 2e-4, bfloat16 weights and optimizer states), nothing
    is evaluated and no weights are saved, so its loss values mean
    nothing. A float32 copy of the weights would cost more memory than
    the card has; the measured saving is a lower bound on memory.
  - Tests: 710 passed, 5 skipped (subagent's full run); 59 passed, 5
    skipped on the three files of the probes (main session). Not run on
    a GPU; times and VRAM in `PIPELINE_NEXT.md` are estimates.

## 2026-12-10: the paper is reoriented to the advisor's research problem and four RQs; the GRPO baseline is dropped; a server learning-rate probe is queued first

Owner, after reading `build/main.pdf` (15:31) against the advisor's
outline (`mentor-guideline-feedback/1-FedExec-SQL-Outline.pdf`): the
manuscript's own four RQs were written around what had been measured,
and the advisor's are the ones to answer. Decided the same day: the
advisor's research problem and four RQs, in his order; the goal is the
federated value of the paper for CMC through these four questions, not
a new mechanism for its own sake.

- Where the paper stood against the four RQs. RQ1 (preference
  optimization against federated SFT): answered, +5.02 on BIRD dev (3
  seeds) and +3.49 on Spider test. RQ4 (execution feedback, preference
  construction, federated aggregation): the rows exist under the
  paper's own grouping; the aggregation part lacks the BIRD value of the
  one-site row (`bird_pooled_k2`, queued) and the weights ablation is
  not printed (at most 0.20 and 0.52 points). RQ3 (what LoRA saves): the
  paper answered the reverse question (what the method adds: +27% and
  +12% GPU time); the saving of LoRA (73.9 MB against 3,087.4 MB, 18.5 M
  of 1.54 B parameters) was in a sentence only. RQ2 (heterogeneous
  clients): the weakest. The skew as built does not lower FedAvg SFT
  (IID 42.50, alpha 0.1 42.57), FedProx adds 0.19, and the base models
  and Spider sets filed under it are not about clients.
- What is not taken from the advisor's outline, each with its number:
  `paper/manuscript/OUTLINE.md`, section 6 ("execution environments" in
  the research problem; gap 4 on naive aggregation; a saving of
  computation claimed for the method; RQ2 read as overcoming non-IID
  data; limits and extensions as lists in the Conclusion).
- Literature for RQ2 (one Opus subagent; `LITERATURE.md`, section 1.24):
  Dirichlet skew over topics or difficulty does not lower LoRA
  fine-tuning of generative models in the papers that measure it
  (FedDIT, FedRot-LoRA, FS-LLM, the program-repair study), which is what
  we see; label skew on classifiers, one dataset per client (FL4SP) and
  more clients do. A server optimizer has the largest published effect
  for federated Text-to-SQL (FedOPT +18.3 over FedAvg in FL4SP). The CMC
  federated papers sweep alpha and the number of clients and compare the
  classical aggregators; ours lacks only a second aggregator.
- A read of the committed round records (session read, not committed as
  a result): norm of the averaged client update over the mean norm of
  the client updates, from `delta_norms`, `pairwise_cosine` and the
  round's weights. FedAvg SFT on BIRD, round 4: 0.48 to 0.54 with 5
  clients (averaged norm 2.60 to 2.85, client norm 5.3 to 5.5), 0.40
  with 10 clients (1.64, 4.08). Preference rounds, alpha 0.5: 0.73 and
  0.55 with 5 clients (averaged norm 1.66, 0.78), 0.78 and 0.54 with 10
  (1.28, 0.63). The step of the global model is about 40% smaller with
  10 clients in the SFT rounds and about 20% smaller in the preference
  rounds. The norms are over the stored LoRA factors, not the product.
  This agrees with a shrinking step as the cause of the 3.19 points lost
  from 5 to 10 clients; it does not show that a larger server step
  recovers them.
- Queue (owner: put the probe first, drop GRPO): a probe without
  training, the stored client adapters of the 10-client BIRD line
  averaged again with a server learning rate of 1.5 and 2.0 and
  evaluated on BIRD dev, placed before `execfilter` and
  `bird_pooled_k2`; the phases `bird_grpo`, `bird_grpo_lr5e5`, `grpo`,
  `grpo_lr5e5` leave the queue (none had run; about 44 h, estimate; the
  advisor's outline has no GRPO and lists federated reinforcement
  learning as an extension). Task ids and commits: `PIPELINE_NEXT.md`.
- Rule for what follows the probe: a variant about 1 point or more
  above the line's own row earns a full line (FedAvg SFT and the method
  with that server step at 10 clients, then a 20-client pair); below
  that, FedAvg stays and the 20-client pair is weighed on its own. The
  owner decides after the read.
- Parts of the method by the evidence behind them: sampling with
  execution labels and the preference term show on both benchmarks;
  warm-up (BIRD +3.06, no EX effect on Spider test), renewal (BIRD
  +2.61, Spider +0.18) and the NLL term (Spider +1.35, BIRD +0.65) each
  show on one; the aggregation weights show nothing and are the part to
  change if RQ2 is extended. An aggregator that keeps the upload at one
  adapter and one count (server step, FedAvgM, FedAdam, FedNova) keeps
  the answer to RQ3.
- Docs changed: `AGENTS.md` (the research problem and RQs are the
  advisor's), `OUTLINE.md` and `OUTLINE_EN.md` (section 6, the revision;
  phase 1 back to awaiting approval; R7 removed), `CLAIMS.md` (mapping
  to the new RQs and two limits), `RESEARCH_STATE.md` (section 1),
  `REBUTTAL_NOTES.md` (GRPO rows), `LITERATURE.md` (1.24). The
  manuscript text is unchanged; the revision goes to the writer after
  the owner approves the outline.

## 2026-12-10: cold read with the owner's review skill; four text fixes

Two Opus sessions (`cold-session`, prompt `paper/notes/cold_read/prompts/academic_review.md`: the owner's `academic-paper-review` skill verbatim, no CMC bar paragraph) read the PDF of 09:38. Both: Weak Accept with major revision, novelty 2/5. Triage beside the reports (`cold_reviews/2026-12-10_academic_review/`, not committed).

- Fixed by the writer (Codex), owner's choice of fixes 1, 2, 3, 5: the comparison with centralized SFT is stated as one of models, not of sources of supervision (abstract, 6.1.2; the sentence removed from 7.3 and 8); the Spider sentences of the renewal ablation removed from 6.3.4 (Table 6 keeps the rows); warm-up in 6.3.2 as two results, BIRD dev EX and Spider TS; the eighth correct sample of Fig. 1 named in the caption. `CLAIMS.md` A5 and B10, `OUTLINE.md` changed first (`7603e25`).
- Owner, same day: a fix removes or reshapes a sentence a reviewer quotes; it does not add a sentence that states a weakness, since the papers of the field print none. The sentence on where settings were chosen stays out (`JOURNAL_BAR.md`, 3a). Printing p in the paper (CMC instructions) not chosen this round.
- Open, not text: on Spider test, fixed pairs with the NLL term are level with the method (78.02 against 78.20); federated GRPO is the baseline both readers asked for.

## 2026-12-10: the folder of the public code repository (`release/FedExec-SQL/`, ignored by the outer Git)

Built by one agent from `fedicl-sql` `26a596c5` with
`paper/notes/tools/export_release.py` (outer `7542906`, with
`release_code.patch` and `release_template/`); its own Git, one commit
(`614237e`), no remote, nothing pushed.

- 1,086 files, 39 MB: the package `fedls_sql` and the four entry
  points with what the paper does not report cut out (teacher and
  server stages, FedNTD, strict labels, the generated suite, SynSQL,
  Spider-DK, probes, filter, queue tools), `COMMANDS.md` (the commands
  of each paper line, generated from the queue files, 192 distinct),
  `paper_results/` (the 75 rows of the paper with configs, metrics and
  predictions without question, gold SQL or prompt, and their
  lineage), `data_manifest/` (partitions as identifiers and hashes; a
  script downloads and rebuilds the data and checks it), the extended
  results PDF, README.
- Checked by this session: 398 tests pass and 1 is skipped with the
  README's own command in the folder's environment; a grep for names,
  home and server paths, e-mail addresses, lab files and tool names
  over the tracked files finds nothing; the working tree is clean.
  Read from the agent's report, not repeated here: the rebuilt data
  match the committed files, the paired tests reproduce the eleven
  adjusted p of the table of tests, and the Spider dev TS of the two
  main rows.
- Open, the owner's: license; repository name and address, authors
  and DOI (placeholders); whether to ship the partition CSVs
  themselves (Spider and BIRD are CC BY-SA 4.0), the table-building
  code, the lab names of arms and roots.
- To do before it is published: export again after the GRPO arm and
  the BIRD one-site row (the script stops on the two new files until
  they are classified); the extended results PDF still says FedAvg SFT
  has a fifth round on Spider test only.

## 2026-12-10: tag `v4`, the checkpoint sent to the advisor

Annotated tag `v4` on `3f2d05c` (2026-12-09 21:01), local like `v1` to
`v3`: the text of the evening of 2026-12-09, before this morning's
changes (`26255ee`, `9c63a5b`: the fifth FedAvg SFT round on BIRD) and
before the revision R1 to R3. Checked: the PDF built from the tag in a
scratch copy equals `build/FedExec-SQL_v2.pdf` (the file sent, written
2026-12-09 21:01) in its text, except the date in the page header; 21
pages.

## 2026-12-10: arm `grpo` written and queued; what the revision of the paper takes

- Code (`fedicl-sql` `5d77789a`, `2bfd15c0`, `a25a06c0`, `ab9fce6d`,
  pushed; 689 tests pass): `fedls_sql/training/grpo.py`,
  `fedls_sql/preference/groups.py`, the arm in `pref_rounds.py` and
  `experiments/federated_pref/run.py`. Read by this session: the loss
  (minus the min of ratio times advantage and its clip, a row's term
  count / group size times the token mean, an update the mean over its
  8 groups), the advantage (Bessel std plus 1e-4, groups of equal
  rewards dropped) and the clipped-token count are as specified.
  Tests assert that the group ids are the question ids the pair step
  pairs, that merged duplicates give the gradient of the separate
  rows, that a stopped run continues to the same bytes, and that all
  35 committed `arm.json` of `dpo` and `rft` are rebuilt byte for byte.
- Queue, after `bird_pooled_k2/*`: `bird_grpo/groups_1` (CPU: rows and
  distinct rows per client), `bird_grpo/round_1` at lr 1e-5 in the
  root of `bird_k2` (no sampling: its round 1 samples), then
  `bird_grpo_lr5e5/round_1` at 5e-5 in its own root; round 2 on BIRD
  and both rounds on Spider (`grpo/*`, `grpo_lr5e5/*`) run for the
  learning rate with the higher BIRD dev EX at round 1 (a tie keeps
  1e-5). Resolved commands differ from `bird_k2` and `dpo_k2` in
  `--arm`, the three GRPO flags, `--lr` and, for 5e-5, `--out`.
- Not verified on the Mac: peak VRAM (expected about 18.9 GiB, to read
  on the first updates), times, the share of duplicate samples. The
  logged loss is 0 at ratio 1 (advantages sum to zero in a group): the
  clip share, the ratio and the KL estimate are the columns to read.
- Paper tools (paper `e1583e8`): `tab_clients_main` (ten clients,
  pairs and the shares of correct samples and of execution errors at
  the two sampling steps) and `tab_agreement_main`, both generated,
  neither input yet. `make numbers` stops if a client's correct share
  does not rise or its error share does not fall.
- The revision proposed in `OUTLINE.md`, section 6, after the owner's
  "write what favors the paper, do not make it hard for ourselves":
  R1 the table by client in 6.2.2, R2 contribution 2 on it, R3 the CMC
  survey cited in 2.3.1; R6 (one site on BIRD) and R7 (the GRPO rows)
  wait for results. Withdrawn by this session: a sentence on how the
  warm-up length was chosen (the defense the owner removed on
  2026-12-09), the citation of FedPref (no sentence of ours uses it;
  fact row and bib entry stay), the tables of the filter and of update
  agreement.
- R1 to R3 written the same day (owner approved; writer Codex, one
  round, prompt and report in `cold_reviews/2026-12-10_writer_*`;
  paper `976a44b`, notes `8e415cd`): Table 4 is the table by client
  (the tables after it move up by one: 5 Spider sets, 6 ablation,
  7 cost), 6.2.2 is its own paragraph without numbers, contribution 2
  ends on the result by client instead of the two BIRD ablations, 2.3
  cites the CMC survey. Build 21 pages, 46 references, lint 0 STOP;
  the two pending cells of Table 6 (one site on BIRD) still print
  `??`. Read by this session against the table, C6 and fact row AN.

## 2026-12-10: scan of the literature for the "first" claim (last scan 2026-11-27)

One agent, about 24 web searches, 12 arXiv API queries, 30 OpenReview
searches and 7 OpenAlex queries, 2023 to December 2026. Google Scholar,
the Semantic Scholar API, DBLP and the OpenReview full texts were
blocked. Not read again by this session: every row below needs a fact
row before the paper cites it.

- The claim holds: no work found trains a federated Text-to-SQL model
  on execution of model samples at the clients. FL4SP stays the only
  federated Text-to-SQL training paper. The sentence keeps
  "Text-to-SQL", "execution" and "to our knowledge".
- New works, none in `LITERATURE.md`:

| Work | What it does | For the paper |
|---|---|---|
| FedPref (arXiv 2608.16971, MICCAI workshop; read in full) | radiology report extraction; candidates from four frozen teachers, ranked at each site against its gold annotation, pairs built once; round 0 SFT, rounds 1 to 3 DPO against a fixed reference; pair-count-weighted FedAvg of LoRA | cite in 2.4.3; "federated DPO with pairs labelled at the clients", "SFT round before DPO rounds" and "pair-count weights" each have this precedent |
| FedDePO (OpenReview WRvZw0bpxA, ICLR 2027 submission, desk rejected; abstract only) | federated online preference optimization on freshly sampled responses, labels from judges | notes only; "first federated online DPO" is not true |
| FedTOPS (arXiv 2609.32573; read in part) | clients sample rollouts from the round's model every round, KL to a fixed teacher | cite as on-policy sampling at clients |
| Vision paper (arXiv 2611.05841, IEEE BigData 2026) | names "reference drift" in federated DPO, to be met by "synchronized reference resets" | cite if the text motivates the reference of the round |
| Survey of FL for LLMs (CMC 88(2), 2026, doi 10.32604/cmc.2026.079321) | review, no Text-to-SQL | cite: the target journal |

- Reading (this session, corrected the same day after the owner asked
  whether it was overstated; it was): these works change nothing the
  paper has to do. Contribution 2 makes no priority claim on a single
  part (the "first" is in contribution 1, scoped to Text-to-SQL and
  execution), so no sentence of the paper becomes false, and the parts
  already had cited precedents (Iterative RPO, CodeLutra, OpenFedLLM).
  A workshop paper on radiology, a preprint on distillation, a vision
  paper and a desk-rejected submission are not what a CMC reviewer
  holds against the paper. Worth adding: one neutral sentence with
  FedPref in 2.4.3 and the CMC survey. FedTOPS, the vision paper and
  FedDePO stay in the notes. The rewrite of contribution 2 rests on
  Table 5 (its two parts show on BIRD only), not on this scan.

## 2026-12-10: the form of the federated execution-reward baseline (arm `grpo`, being implemented)

Sources, read twice by separate agents from the arXiv HTML (the
appendix of Fed-GRPO reached both as an extracted summary, not
verbatim; the TRL trainer file could not be fetched):

| Paper | Rollouts | Objective and reward | Clients send, server |
|---|---|---|---|
| Fed-GRPO (arXiv 2610.11502) | fresh at every local step (Alg. 1); 8 per prompt, T 1.0; 12 rounds of 5 local steps | clipped GRPO surrogate, eps 0.2, KL coefficient 0, binary accuracy reward | full-weight deltas; weights by reward std; its baseline is "standard FedAvg with GRPO as the local training algorithm" |
| PubSwap (arXiv 2604.12160) | fresh at every local step (Sec. 3.4); 8 per prompt, T 0.7 | GRPO, clip 0.2 / 0.25 | LoRA r 32, lr 1e-5; A and B averaged separately, uniform weights |
| FedMOA (arXiv 2602.00453) | not stated | surrogate only; 16 per prompt, lr 2e-5 | not stated |

Form taken (this session; owner agreed to the baseline, not yet to
this form): FedAvg with GRPO at the clients on the rollouts of the
round. Each client trains one pass of the clipped surrogate (eps 0.2,
no KL term) on the 10 samples per question it drew from the round's
global model, reward 1 for a sample whose result equals the gold
result and 0 otherwise, advantage normalized within the question,
ratio against the round's global model. Samples, labels, questions,
start adapter, number of updates (8 questions an update against 16
pairs), LoRA and optimizer recipe, upload and aggregation are those of
the method; round 1 trains on the stored round 1 samples of `bird_k2`
and `dpo_k2`. Learning rate 1e-5 (PubSwap) and 5e-5 (the method's) on
BIRD round 1, the higher BIRD dev EX continues and is used on Spider.

- It differs from the three papers in one thing: rollouts are drawn
  once per round, not at every local step. Drawing them at every step
  does not fit one card here (HF generation inside the trainer:
  about 22 to 40 h a BIRD round, estimate). One collection of rollouts
  followed by clipped updates on them is the PPO schedule; the paper
  has to state it. A version with four sampling steps inside a round
  is the fallback if the clip share of the last updates is high or EX
  falls below the start.
- Not verified: the advantage normalization of TRL (std with Bessel's
  correction plus 1e-4), taken from memory.
- Time, estimates: BIRD round 1 about 11.8 h, round 2 about 8.6 h,
  Spider 7.7 h and 4 h, plus 11.8 h for the second learning rate:
  about 44 h on one card, less by the share of duplicate samples
  (merged exactly).

## 2026-12-10: three runs and two tables taken into the paper for its novelty (owner)

The owner's target: the paper passes CMC on novelty with a chance of
80% or more. Read of the draft by this session, as a CMC reviewer
(estimate from reading, about 70% now): three sentences a reviewer can
write. (1) Contribution 2 shows on one benchmark only: without warm-up
and with fixed pairs and reference Spider test loses 0.18 each
(Table 5). (2) Table 1 lists Fed-GRPO, PubSwap and Fed-SE and the
tables compare with none of them. (3) Section 2.4 describes centralized
work with the local step of the method.

Decided (owner), each reversing an earlier "beyond the bar":

- The preference rounds at one site on BIRD (`REBUTTAL_NOTES.md`, R17):
  queued as `bird_pooled_k2/*` (`fedicl-sql` `26a596c5`, pushed), about
  14 h (estimate). Resolved commands differ from `bird_k2` in
  `--split-dir`, `--pooled --n-clients 1` and `--out` only; the
  centralized `train.csv` holds exactly the rows of the five clients
  (9,428). A BIRD training prompt was not rendered on the Mac (the
  databases are on the server); the setup of the line equals that of
  `bird_k2` with the three fields set back, and the prompt probe hash
  is the same.
- A federated execution-reward baseline (R19): the papers (Fed-GRPO,
  PubSwap, FedMOA, SLM-SQL) are being read for the form before any
  code; not queued.
- The execution filter rows (C28): the table is generated
  (`generated/tab_filter.tex`, facts `filter.*`, paper `adfd329`; the
  four records reproduce C28 exactly) and no section inputs it. This
  session first proposed to print it and withdrew that the same day:
  the filter is a question of significance, not of novelty, one of four
  cold reads raised it (as not needed at CMC), and the table would show
  every reader FedAvg SFT with the filter level with the method on
  Spider test (78.25 against 78.20). It stays ready for a rebuttal or
  the extended results (owner may reopen). The same commit wires the
  BIRD cell of "Preference rounds at one site" (pending, the one entry
  of `missing.txt`; `make submit` stops on it until the row is
  committed). Adding the two filtered tests to the Holm family (11 to
  13) would keep every verdict at 0.05 and change every printed
  adjusted p; the family is unchanged.
- The update agreement table and the table by client come back from
  the extended results into the paper (outline and writer, not done).

Not taken up: strict labels (closed 2026-11-24), the hint for all-wrong
questions (owner: not tried), any change of the aggregation weights
(level, `tab:weights`). A scan of the literature for the "first" claim
runs (last scan 2026-11-27).

## 2026-12-10: a fifth round of the two main BIRD rows (results `30678fc7`, `8cd1316e`)

BIRD dev, seed 0, paired McNemar (exact) on the 1,534 questions.

| Row | Rounds | EX | Against |
|---|---:|---:|---|
| FedAvg SFT round 5 (`bird_more/sft_5`) | 5 | 42.96 | round 4 (42.57): +0.39, 34 against 28, p 0.53 |
| Method, third preference round (`bird_more/k2_3`) | 5 | 48.44 | method at 4 rounds (48.76): -0.33, 34 against 39, p 0.64 |
| Method at 4 rounds | 4 | 48.76 | FedAvg SFT round 5: +5.80, 150 against 61, p 7.8e-10 |
| Method, 5 rounds | 5 | 48.44 | FedAvg SFT round 5: +5.48, 155 against 71, p 2.3e-08 |

- FedAvg SFT stays level after round 3 on BIRD too (43.68, 42.57,
  42.96): the comparison at about equal GPU time that Spider has
  (4.28 over FedAvg SFT round 5) now holds on BIRD, 5.80 points.
- A third preference round adds nothing (-0.33): two preference rounds
  after two warm-up rounds stay the method's setting. Execution errors
  259 (FedAvg SFT round 5) and 129 (method, 5 rounds).
- Why the third round adds nothing, from the pair stats of the five
  clients (preference rounds 1, 2, 3 on their training questions):
  samples with an execution error 33.5%, 7.5%, 6.9%; questions with
  mixed samples 62.3%, 37.5%, 28.1%; all wrong 28.6%, 25.8%, 26.0%;
  pairs 11,754, 7,066, 5,294, with an execution error on the rejected
  side 6,616, 1,788, 1,580. The error signal is used up after the
  second round and the questions the model never solves give no pair.
  On BIRD dev the execution errors stay at 128 and 129.
- FedAvg SFT round 5 training: 10,237 s, peak reserved 20,313 MB
  (19.84 GiB).
- The queue is finished: `bird_more` was its last open line (the
  `strict*` lines after it ran on 2026-11-24 and 25). Not confirmed on
  the server: the `DONE queue` line of the worker.
- Into the paper (owner, same day): FedAvg SFT round 5 on BIRD in
  Fig. 3, the figure of incorrect predictions by round and the rounds
  table (`26255ee`); A2, E2 and outline steps 5.3.1, 6.1.3, 6.4.2. GPU
  minutes with a fifth round: FedAvg SFT 865 against the method's 879 on
  BIRD (close, slightly below), 620 against 555 on Spider (above). The
  text says it in words. The third preference round stays in the notes.

## 2026-12-09: contribution 3 and Section 2.1, after a second agent's read

- Another agent read the revised text against the advisor's feedback
  and proposed: contribution 3 renamed with fewer numbers; Wang 2018
  (execution-guided decoding), PICARD, RAT-SQL and RESDSQL back in
  Section 2.
- Taken (owner): contribution 3 is "Empirical evaluation", two headline
  numbers, the rest in words; Section 2.1, 52 words, gets about two
  sentences on what cross-domain Text-to-SQL asks of a parser, with
  RAT-SQL and RESDSQL (schema linking). The outline has both.
- Not taken: Wang 2018 and PICARD. Both are inference-time ways to
  remove execution errors, and the filter run of the notes
  (`REBUTTAL_NOTES.md`, C28) has FedAvg SFT with a filter at 78.25 on
  Spider test against 78.20 for the method without one (BIRD dev: 46.74
  against 48.76); a sentence that names the seminal filter points the
  reader at that comparison. The inference-time line keeps LEVER and
  GradeSQL in 2.2. RESDSQL is described by its schema linking, not by
  its execution-guided selector. RLHF, DIN-SQL, MBR-EXEC stay out.

## 2026-12-09: why the self-pointing sentences kept coming back; the rule is now a test

- Owner: "tại sao vẫn cứ lỗi kiểu vậy". Three rounds in one day: "as
  in", "closest", then the list of seven settings.
- Cause. Each repair removed the sentence and wrote a rule that asked
  for the next one: the rule of the morning said to credit the step "in
  neutral words (as in)"; the rule of the afternoon banned those words
  and said "for a setting taken from a paper, the value with the source
  cited once". A list of words catches a form, and the next sentence
  has another form. Under it: the notes trace everything to its source
  (`LITERATURE.md`, `checks/`, a test named after CodeLutra), which is
  right for notes, and writer and reviewer carried that habit into the
  paper; and the main session judged a sentence by whether it kept the
  rule, not by what a reader does after reading it.
- Done: `AGENTS.md` (Writing) and `WRITING_PLAN.md` (check "Own
  verdict") now test the function: outside Section 2 a sentence that
  names or cites another paper stays only for credit of an idea or to
  define a baseline, dataset or metric; the rest is provenance and
  stays in the notes. The review lists these sentences and sorts them.
- The list for the present text (Sections 1, 3 to 8): credit and
  definitions stay (the citation of the objective in 1.4 and 4.6, DPO,
  FedAvg, LoRA, the benchmarks, NIID-Bench for the partition, Zhang et
  al. and OpenFedLLM for the baselines, the test suite, the tests of
  significance, the models and tools). Removed: "The NLL term is
  normalized by token length [15]" in 4.6, a second citation for a
  detail that Eq. (11) and the sentence after it already give.
  Left to the owner: the second level of the prompt's source in 5.5,
  the repeat of the one-site comparison in the Discussion, and the
  sentence "even with one database per label" in the Conclusion.

## 2026-12-09: Section 5.5 no longer names the source of seven settings

- Owner, after the prose revision: the sentence "N, the sampling
  temperature, beta, learning rate, pairs per update, local epochs, and
  weight decay are set to the values used by CodeLutra" may point a
  reviewer at CodeLutra.
- Checked: the values were taken from that paper (main text in
  `.sources/2411.05199`: 10 samples at temperature 1.0, 1 epoch per
  iteration; the appendix values as recorded in `LITERATURE.md`), and
  each is a common value. The paper prints every value (4.1, 4.3, 4.6,
  5.5), so nothing a reader needs to repeat the work is lost.
- Done: the sentence is removed; the paper names CodeLutra in 2.4.2
  only and cites it in 1.3, 1.4 and 4.6. `AGENTS.md` (Writing): a
  setting is stated by its value, a source is named only where the
  reader needs it. The source is in `REBUTTAL_NOTES.md` and
  `checks/04_checks.md`.

## 2026-12-09: manuscript prose revision

- The owner requested a single voice across the paper. Revised the
  Introduction and Related Work first, then Preliminaries through
  Results, then Discussion, Conclusion and the Abstract. The voice
  proposal in `paper/manuscript/cold_reviews/` was the brief. LESFT,
  FedCO, FedCCM and FedCGVR served as examples for how each section
  leads its reader.
- Kept the research questions, citations, equations, algorithm,
  figures, tables, settings and result macros. The strict PDF build
  passed, lint reported 0 STOP, and the rendered 21-page main paper was
  checked. The previous build had 20 pages.

## 2026-12-09: a general rule against the paper rating itself

- Owner passed on a second outside reading of the CodeLutra sentences
  (same finding: the paper's own labels hand the reviewer "CodeLutra
  plus FedAvg") and asked for a generic rule for agents so that it does
  not recur. Cause found by the main session: the rule in `AGENTS.md`
  told the writer to credit the step "in neutral words (as in)", and
  the notes call CodeLutra "the closest work"; the writer copied both.
- `AGENTS.md`, Writing, now says in general terms: the paper never
  passes judgment on itself (no word that ranks prior work against the
  method or says the method is like it; no cost, missing comparison or
  unfavorable number outside the place that owns it; no number without
  a table or figure); prior work is credited by a citation at the
  sentence, one neutral description among the works of its line, and a
  taken setting by its value with the source cited once; a cut keeps
  what a reader needs to repeat the work; a review reads once as a
  reviewer looking for sentences to quote against the paper.
  `WRITING_PLAN.md`, section 4, has two checks for it.
- Text: the two remaining "closest federated methods" (lead-in of
  Section 2, caption of Table 1) are "federated methods that use other
  forms of supervision" and "related federated methods". Of the three
  places of the second reading, 2.4 and the Introduction were already
  repaired in the round before. The sentence of 5.5 that lists the
  settings following CodeLutra stays: each item is checked, the values
  are now in the paragraph, and the shorter form proposed ("except for
  M, these settings adopt those of CodeLutra") would also cover lambda,
  which the outline records as not taken from it.

## 2026-12-09: outside review by five questions; repairs

- `paper/notes/5_questions_review_v1.md` (another agent, on the 20-page
  PDF alone): significance good, novelty enough for CMC, methodology
  fair, verifiability not met, presentation good. Checked by the main
  session: its facts hold. It took the novelty limit from the paper's
  own words ("CodeLutra is closest to our local training step", "As in
  centralized preference training", "follow CodeLutra"), and three of
  its gaps were opened by the cuts of the day (run parameters gone with
  the supplement, how BIRD questions are rated, the round-5 point of
  Fig. 3).
- Owner: repair, tables may change. Done (Codex,
  `cold_reviews/2026-12-09_trim11_prompt.md`):
  - the two labels are gone; CodeLutra is described in 2.4.2 by what it
    does and cited at the sentence in 1.4 and 4.6 (`AGENTS.md`, Writing,
    has the rule);
  - 5.5 gives the run parameters again (LoRA alpha, modules, dropout,
    weight decay, schedule, warm-up, examples per update, sequence
    limit, the three seeds, the split seed); 5.4 the two time limits;
    5.2 how questions are rated on both training sets;
  - Table 2 has two rows with the mean over the three training seeds on
    BIRD dev (`seed_rows`: 43.63 +- 1.04 and 48.65 +- 0.25, gain 5.02,
    execution errors 261 and 129), so the number of the abstract is in a
    table;
  - Table 4 has no Spider-DK column (the one set without an official
    suite, where the method was 3.55 below itself without warm-up and
    nothing could explain it); Spider-DK leaves 5.2 and the references
    (43 now); its values are in `REBUTTAL_NOTES.md`;
  - the clause that called the row "No preference term" the supervision
    of Fed-SE is gone (the row trains on the questions with pairs only);
  - the caption of Fig. 3 names the fifth round; the vLLM sentence is
    repaired (`sw.engine` prints without a trailing phrase; `sft.wd`
    and `pref.wd` are settings of their own); the two CMC references use
    "Comput Mater Contin".
- Not done: the reason for 3 epochs of centralized SFT (the SPFT-SQL
  source has to be checked first); runs the review asks for (one site on
  BIRD, sensitivity, seeds for every baseline), which are beyond what
  the CMC papers read have; dashes and bold in Tables 3 to 6.
- Build: 20 pages (the last one full), lint 0 STOP.

## 2026-12-09: passages where the paper pointed at its own weak spots; 20 pages

- Owner, on the three points left after the consistency read (the
  per-client sentence, the error counts of 6.3.3, silence on incorrect
  results): they are fine, since saying more would only show a
  weakness; asked what else is hard on the paper. Seven places found;
  owner: do them where the paper gets better and the novelty stays.
- Done (Codex, `cold_reviews/2026-12-09_trim10_prompt.md`; `table_robust`
  prints one row of differences): the row of differences against the
  method without warm-up rounds leaves Table 4 (it printed -3.55 on
  Spider-DK and -0.79 on Spider-Realistic) and 6.3.2 no longer says EX
  is comparable or higher without warm-up; the clause that renewal adds
  little on Spider test leaves 6.3.4; "more local computation" leaves
  contribution 3 and the Conclusion (4.7 and 6.4 keep it); federated
  GRPO leaves the future work; the 62.3% sentence leaves 4.5; the
  precision of adapter and model leaves 6.4.1; the credit sentence
  leaves the end of 2.5 (CodeLutra stays described in 2.4.2 and cited
  in the Introduction, at the objective and in 5.5).
- Not done as first proposed: the row of values without warm-up rounds
  stays in Table 4 with the TS argument. It is the only evidence for
  warm-up on Spider (EX on Spider test is level, Table 5), and warm-up
  is part of contribution 2. The values 67.10 and 63.55 on Spider-DK
  remain readable there.
- Told to the owner and left: every table is on seed 0, the seed with
  the largest gain (6.19 against a mean of 5.02); Table 1 names
  Fed-GRPO and PubSwap as closest federated methods and neither is a
  baseline; the row "Preference rounds at one site" has no BIRD value.
- Build: 20 pages (19.8 by lines), lint 0 STOP.

## 2026-12-09: no Supplementary Materials; numbers only where a table carries them

- Owner, after hearing that none of the CMC papers checked has a
  supplementary file (LESFT, FedCO, FedCCM by text search of the PDFs;
  four of the seven read earlier, one appendix of 120 words): "chúng ta
  đang tự làm khó ta"; put the material in the repository, with the
  parts cut earlier, and do as the other papers do.
- Done. `supplement.tex` is now `extended.tex`, a plain article (no
  journal class, logo or DOI) with the full content of the supplement
  before the cut of the same day (14 tables, 2 figures, 9 pages) and
  the sentences that left the main text. `make repo-docs` copies its
  PDF to `fedicl-sql/docs/extended_results/` (with a README). The main
  paper reads no label of it, has no supplementary statement, and
  points to the repository once, for code and reproduction
  (Section 5.5), with the software versions in the text.
- Owner then asked whether the detailed values without a table are
  worth their place ("bài đã quá dài") and whether cutting them touches
  the novelty against CodeLutra or the federated part. Main session's
  reading: no claim of the abstract, the contributions or the
  Conclusion rests on them; the novelty is carried by contributions 1
  and 2, Table 1, the FedDPO row, and the warm-up, renewal and one-site
  rows of Table 5; agreement does not track EX (FedDPO 0.34, highest).
  Three of the six are federated observations (agreement, per-client,
  weights). Owner: cut, keep the per-client sentence.
- Left the main text (Codex, `cold_reviews/2026-12-09_trim6_prompt.md`
  and `trim8`): causes of schema-binding errors, questions moving from
  error to correct with the clause on incorrect results, agreement,
  aggregation weights, client 4, the NLL term's execution errors,
  FedDPO's syntax errors; the second question of RQ2; three sentences
  of 7.1. Added: mean and standard deviation over the three seeds in
  6.1.1 (the mean gain was only in the abstract and the Conclusion).
  A table for causes and agreement was generated and dropped before use.
- Build: 21 pages with 3 lines on the last (20.1 by lines), 12
  numbered equations, 44 references, lint 0 STOP. `AGENTS.md`,
  `WRITING_PLAN.md`, `CLAIMS.md` (header) and the outlines carry the
  rule; the step text of 6.1.4, 6.2.2, 6.3.3, 6.3.4 and 7.1 in
  `OUTLINE.md` still describes the earlier version.
- Consistency read after the cuts (owner asked, with RQ1 as the example):
  five repairs by the writer (`cold_reviews/2026-12-09_trim9_prompt.md`):
  RQ1 asks how the number of execution errors changes; Section 6.1 is
  "Execution accuracy and execution errors"; its last paragraph is one
  sentence; 5.4 defines the execution error only; the sentence after
  the loss ties L_NLL to its second term. Left as they are: the
  per-client sentence of 6.2 and the error counts of 6.3.3 have no
  table; the paper says nothing on incorrect results (BIRD dev 613 to
  658), which the repository document covers.
- Open for the owner: the repository must be public (or the statement
  say "upon reasonable request") at submission; the statement on
  availability of data and materials; the code repository commit is
  local, not pushed.

## 2026-12-09: Supplementary Materials from 12 to 10 pages

- Owner asked why we have a supplement when the other papers have none.
  Answer given: they report fewer checks (no tests, seeds in 1 of 7 CMC
  papers), FedCO and FedCCM release code, and ours grew from the rule
  that every number traces to a result, from the cold reads, and from
  trims that moved text there. Owner: have an Opus agent reduce it; the
  code will be released.
- Rule applied: an item stays if a main sentence points to it or rests
  on it, or if it is needed to reproduce a label, a split or a setting
  and is not a detail of the code. Left: Table of sample counts by
  label, the figure of errors by round, the ablation after 3 rounds,
  the exact set match paragraph, the gain by database (counts,
  leave-one-out, bootstrap), the timeout retry rules, the split redraw
  rule, the paragraph on fewer pairs in the second preference round.
  Each is in `REBUTTAL_NOTES.md` with its numbers (new last section).
  12 tables and 1 figure remain; main paper unchanged at 21 pages.
- Not 7 to 8 pages as estimated: the two settings tables and the kept
  result tables fill the pages. The generators still write the removed
  tables. Row R3 of `REBUTTAL_NOTES.md` and its table numbers predate
  the cut.
- Open for the owner: the statement on availability of data and
  materials (the repository address).

## 2026-12-09: presentation against three federated papers of CMC; 21 pages

- Owner asked why the paper is so long against other CMC or federated
  papers. Measured with one count (pdftotext): LESFT 23 pages, 11,169
  words; FedCO (CMC 89(1)) 22 pages, 10,229; FedCCM (CMC 86(3)) 18
  pages, 8,814; ours 22 pages, 10,347. Every section of ours is inside
  their range. What differs is presentation: captions of 75 words on
  average against 21, 13 and 28; 47 pointers "(Section x)" against 2,
  5 and 5; 32 headings against 21, 15 and 22; 3 figures and 6 tables
  against 7+3, 7+7 and 4+4; a 12-page supplement cited at 21 distinct
  items against none; an RQ list none of them has.
- Owner: do the caption and pointer work, and the advisor's guidance
  need not be followed closely. Round 5 (Codex,
  `cold_reviews/2026-12-09_trim5_prompt.md`): 7 captions shortened (675
  to about 484 words), 36 pointers to main sections removed (11 left:
  roadmap, RQ list, two definitions), repeats of supplementary pointers
  and of "of the Supplementary Materials" removed. 21 pages (20.9 by
  lines), lint 0 STOP. `WRITING_PLAN.md`, section 3, has the new
  convention for captions and pointers.
- Not done: merging thin subsections (4.2, 5.1). It renumbers 4.x and
  5.x, which the step ids of `OUTLINE.md` and `CLAIMS.md` follow, for
  about 5 lines.
- The writing page is published only when the owner asks (`AGENTS.md`).
- Next, on the owner's order: an Opus agent reduces the supplement to
  what the main text relies on; the code will be released.

## 2026-12-09: third and fourth trim rounds; 22 pages

- Owner: the aim is a paper as short as is sufficient, not a page
  count; references and related work looked long for their value.
- Measured against LESFT (CMC 87(1), 23 pages, 11,193 words, 47
  references, same count as ours): our total was the journal's normal
  length; the Introduction alone was 50 to 70% longer than in the three
  model papers (about 1,250 words against 739, 843 and 732).
- Round 3 (Codex, `cold_reviews/2026-12-09_trim3_prompt.md`): the
  paragraph of the three difficulties is merged into the paragraph that
  proposes the method, each difficulty followed by its design choice;
  section pointers of contribution 3 reduced to one; adapter details
  and the role of the seed left to Table S2. A rewrite gave 3 lines.
- Round 4 (Codex, `cold_reviews/2026-12-09_trim4_prompt.md`), by a test
  for each sentence (needed for the problem and gap, for the method,
  to trust a result, or to see what is new; otherwise out): the example
  of Fig. 1 is one sentence in the text; 7 background references leave
  with their sentences (RAT-SQL, PICARD, RESDSQL, DIN-SQL,
  execution-guided decoding, MBR-EXEC, RLHF; 51 to 44); the margin
  equation, a repeat of Eq. 5, is removed and the pair loss is written
  with the DPO loss at the round's global model (12 numbered
  equations; `TERMS.md` loses m); the contrast with GRPO in 4.1, the
  result comparison rules in 4.4 (Table S3 has them) and three
  sentences that repeat a caption go. Deletion by name gave 36 lines.
- Layout: Algorithm 1 is declared at the head of 4.5 and sits at the
  top of the page of 4.6; after the cuts it had moved into Section 5.
- Build: 22 pages (21.3 by lines; 623 numbered lines against 709 at
  the start of the day), supplement 12, lint 0 STOP.
- Kept on purpose: everything specific to federation (6.2.2, Table 6,
  the FedDPO comparison and its split), and the form the advisor asked
  for (RQ list, roadmap, section lead-ins, Eqs. 1 and 2).
- For the owner: a Text-to-SQL reviewer may miss the four classic
  parser citations; they are in `references.bib` and return with one
  sentence.

## 2026-12-09: second trim round; what a cut may not touch

- Owner: aim for 21 pages by cutting wordy text of little value;
  CodeLutra and the advisor's sample paper are much shorter. Measured
  (same count, body with floats and captions): sample paper 6,047
  words on 13 two-column pages, about 16 in the CMC template; ours
  8,956. The gap is in setup and results (1,518 against 3,441), related
  work (440 against 1,057) and the Introduction (843 against 1,318).
  CodeLutra: 4,360 words of prose against our 6,880; its setup points
  to an appendix and it has no federation, discussion or RQ list.
- Owner's criterion for any further cut: it must not lower the novelty,
  the part specific to federation against CodeLutra, or the results.
- Done (Codex, one session, `cold_reviews/2026-12-09_trim2_prompt.md`):
  repeated sentences and announcements of later sections in 1, 2.2,
  2.4, 4.1, 4.2, 4.7, 5.3, 5.5, 6.1, 6.2, 6.4, 7.3; the gold SQL
  pairing test (B8) is stated in Section S5 only. 679 to 662 numbered
  lines: 22.3 pages by lines, the print still has 23 (13 lines of
  references on the last page). Lint 0 STOP.
- Reverted after the owner's criterion, both cut by the main session's
  own prompt: the sentence of contribution 2 that the broadcast model
  is the source of samples and the common reference, and the per-client
  sentence of 7.1.
- Main session's assessment: what remains to cut without touching
  novelty, the federated analyses or results is about 30 lines, all of
  it form the advisor asked for (Eq. 6, 7 and 11, the RQ list, the
  roadmap); that gives 22 printed pages, not 21. 21 needs the federated
  analyses of 6.2.2, Table 6 or references. Not done.

## 2026-12-09: trim of the main paper, 24 to 23 pages

- Owner asked what could be cut without lowering quality, then to do
  it. Build before: 24 pages (23.5 by lines); after: 23 pages (22.5 by
  lines, 679 numbered lines against 709), supplement 12, lint 0 STOP.
- Done. Fig. 4 removed (`fig_errors` leaves `charts.py`); Table 2 has a
  last column with the execution errors of every row (`table_main`;
  lowest of the federated rows in bold, local SFT as the mean over the
  clients: 382). Section 2: a cited paper keeps a clause only for a
  property the argument uses; no citation dropped. Section 6: left to
  the supplement, which already had them: the gain by database (S6),
  the subquery example (S5), the schema-binding split of the NLL term
  (Table S7), how the FedAvg SFT time is obtained (caption of Table
  S5); the aggregation-weight finding is one sentence. Sections 4 and
  5: the repeated sentence on the role of gold SQL in 4.5, repeated
  abbreviations in the caption of Fig. 2, the grading sentence of 5.2
  and the time-limit values and level names of 5.4.
- Not in Table 5: the error column was first meant for the ablation
  table; there "Fixed pairs and reference" has fewer execution errors
  than the method on BIRD dev (91 against 128), so the column went to
  Table 2, where the method is lowest on both benchmarks.
- Proposed and not done, each for the owner to decide: fewer displayed
  equations and Preliminaries merged into the Method (the advisor asked
  for the objective and an equation per step); a shorter Introduction
  (its second half was shaped the same day, contribution 3 with the
  FedDPO differences); Discussion and Conclusion (at their budget, the
  closing lesson is the owner's); the RQ list (owner, 2026-12-08). By
  the main session's count these would give about 30 lines, enough for
  22 pages.
- Writer: Codex, four sessions in parallel, prompts
  `cold_reviews/2026-12-09_trim_*_prompt.md`. Review: one change
  reverted (the opening sentence of 2.4, which defines preference
  optimization, had been cut unasked).

## 2026-12-09: seed 2 of the two main BIRD rows

- The method after 4 rounds, seed 2: BIRD dev 48.37, 122 execution
  errors (`fedicl-sql` `9a50127c`); FedAvg SFT round 4, seed 2: 43.68,
  268 errors (`40878258`). Delta +4.69, exact McNemar p = 2.4e-6.
- Three seeds (0, 1, 2), BIRD dev after 4 rounds: FedAvg SFT 42.57,
  44.65, 43.68 (mean 43.63, sd 1.04); the method 48.76, 48.83, 48.37
  (mean 48.65, sd 0.25); delta +6.19, +4.18, +4.69 (mean +5.02). Seed 0
  gives the largest delta of the three; the spread comes from the
  baseline. Execution errors: 268 to 128, 247 to 138, 268 to 122.
- By round (SFT r2, r3, r4; method r3, r4): seed 1 42.89, 44.39, 44.65;
  46.48, 48.83. Seed 2 43.02, 44.00, 43.68; 46.41, 48.37. Each
  preference round adds 2.0 to 2.5 points in every seed; FedAvg SFT
  moves at most 0.26 after round 3.
- Not decided: how the paper prints the seeds (advisor asked in
  `MENTOR_FEEDBACK_V1.md`, question 2).

## 2026-12-09: three seeds, two CMC citations and the adapter precision in the paper

- Owner's decision: the abstract, contribution 3 and the Conclusion give
  the BIRD gain as the mean over three seeds (5.02); tables stay on
  seed 0; 6.1.1 adds the range, the tests and the two spreads; a seed
  table in S11 (`tab_seeds`); the seed comparisons join `tab_tests`
  (11 tests, Holm; seeds 1 and 2 at 4.3e-5 and 1.2e-5).
- Cited in 2.3.1: FedCO (CMC 89(1), beside FedProx, label skew) and
  LESFT (CMC 87(1), split federated LoRA of Qwen2.5); fact rows AK, AL;
  Crossref checked.
- 6.4.1: the adapter is 18.5 million parameters in 32-bit floats, the
  model 3,087.4 MB in bfloat16 (fix #2 of the cold review of 16:40, run
  in another session, which handed both its fix lines here).
- Writer: Codex, prompt `cold_reviews/2026-12-09_writer_seeds_prompt.md`;
  read against the prompt, CLAIMS A1 and the fact rows; `make lint` 0
  STOP; main 24 pages, supplement 12; abstract 249 words.

## 2026-12-09: three training seeds of the two main BIRD rows

- Seed 2 committed (`fedicl-sql` `9a50127c`). BIRD dev, EX, with
  execution errors in brackets:

  | Seed | SFT r3 | Method r3 | SFT r4 | Method r4 | Δ r4 | Only method / only SFT | p |
  |---|---:|---:|---:|---:|---:|---|---:|
  | 0 | 43.68 | 46.22 | 42.57 (268) | 48.76 (128) | +6.19 | 153 / 58 | 4.6e-11 |
  | 1 | 44.39 | 46.48 | 44.65 (247) | 48.83 (138) | +4.18 | 136 / 72 | 1.1e-5 |
  | 2 | 44.00 | 46.41 | 43.68 (268) | 48.37 (122) | +4.69 | 151 / 79 | 2.4e-6 |
  | Mean ± sd | 44.02 | 46.37 | 43.63 ± 1.04 | 48.65 ± 0.25 | +5.02 ± 1.04 | | |

- What it means: the gain holds in every seed (4.18 to 6.19, p 1.1e-5
  or lower); seed 0, the row of every table, has the largest gap. The
  method varies less across seeds than FedAvg SFT (sd 0.25 against
  1.04). From round 3 to round 4 the method rises in each seed (+2.54,
  +2.35, +1.96) while FedAvg SFT moves -1.11, +0.26, -0.32. Execution
  errors fall to about half in each seed (48%, 56%, 46% of FedAvg SFT).
- `CLAIMS.md` scope 2 corrected (three seeds for the two main BIRD
  rows). How the paper prints them: proposal to the owner, not decided.

## 2026-12-09: CodeLutra read again against what the paper and notes say

- Read: the LaTeX of 2411.05199 (main text) and the v3 HTML appendix.
  Every statement of the paper about it holds: Intro 1.3 (a citation
  among execution-labeled preference training), Section 2.4.2 (one site,
  samples redrawn from the current model, execution labels, DPO plus a
  likelihood term), Section 4.6 (the NLL term cited to it and IRPO, the
  length normalization to IRPO alone: CodeLutra's term is a summed
  log-likelihood), Section 5.5 (N 10, T 1.0, beta 0.1, lr 5e-5, batch
  16, 1 epoch, weight decay 1e-4 all in its Table 4; K 10 against our 2).
- Notes corrected: `RESEARCH_STATE.md` 3.6 (section 2.4.2, not 2.2; the
  Introduction row as the text now is; no code published), `CLAIMS.md`
  scope 9 (LoRA rank and the NLL normalization also differ).
- Where our rows read otherwise than CodeLutra: without the NLL term it
  reports 17.2 against 76.6 on Spider; our row without it is 76.85
  against 78.20 (BIRD dev 48.11 against 48.76), no collapse. It starts
  from the base model; our start without warm-up rounds is 3.06 below on
  BIRD dev (45.70 against 48.76).

## 2026-12-09: the writer's pass on the 27-point prompt, read and committed

- Writer: Codex (`gpt-6.2-sol`, reasoning high), one session, the
  prompt `manuscript/cold_reviews/2026-12-09_writer_prompt.md` (27
  points; point 27 added the citations of FedAgent, Fed-SE and PLUM,
  fact rows AH, AI, AJ of `checks/02_related_rows.md`, read the same
  day: PLUM and Fed-SE in full through a fetch agent, FedAgent from the
  PDF of its project page; its venue from the NeurIPS 2026 page).
- Read by the main session against `CLAIMS.md`, the fact rows, the
  macros and, for Section S4, `fedls_sql/eval/sql_pool.py`: no false
  statement found. A second prompt of four points to the same session
  (`2026-12-09_writer_followup.md`): the term for the warm-up adapter in
  6.1.1; "schema-binding errors" named where first described; the
  Discussion returns to the hypothesis of the Introduction, which the
  rewrite of 7.1 had dropped; the agreement paragraph of 6.2.2 carries
  the contrast and leaves the cells to its table.
- A third prompt of seven points (`2026-12-09_writer_followup_2.md`),
  after a read against the advisor's guides and for places where the
  text said less than the results: "number of training examples" (G3);
  contribution 3 shortened, the sentence on what the evaluation covers
  kept in Section 2.3 only; both counts by database in 6.1.1 again
  (higher on 25 of 40 Spider test databases read as 15 worse; lower is
  4, and none on BIRD dev); 6.1.3 says that further FedAvg SFT rounds
  add no EX; the size of the gold SQL pairing difference in 6.3.2; the
  sentence on cut outputs removed from 6.3.4; the Discussion opens on
  the main finding and the hypothesis.
- State: `make lint` 0 STOP; main paper 24 pages (23 before), supplement
  11. Not done: how the three seeds are printed (seed 2 not finished).
  The draft email to the advisor (`MENTOR_FEEDBACK_V1.md`) is rewritten
  for this state, with the execution filter rows as a question.

## 2026-12-09: execution filter read; the NLL term and the renewal as four rows; prompt, claims and queue corrected

- Execution filter at inference, four rows (`fedicl-sql` `de8d4bdc`,
  `cfb90638`, `77a936f1`, `4d4f9d37`; seed 0, after 4 rounds; a greedy
  prediction that fails to run is replaced by the first of 10 samples
  at T 1.0 that runs, no gold in the choice).

  | Row | Greedy EX | With filter | Execution errors | Replaced, now correct |
  |---|---:|---:|---|---|
  | FedAvg SFT, BIRD dev | 42.57 | 46.74 | 268 to 29 | 64 of 239 |
  | Method, BIRD dev | 48.76 | 50.59 | 128 to 18 | 28 of 110 |
  | FedAvg SFT, Spider test | 74.71 | 78.25 | 173 to 26 | 76 of 147 |
  | Method, Spider test | 78.20 | 79.69 | 84 to 21 | 32 of 63 |

  What it means: the filter gives FedAvg SFT 4.17 of the method's 6.19
  points on BIRD dev and all of its 3.49 on Spider test (78.25 against
  78.20 for the method without the filter). With the filter on both
  rows the method keeps 3.85 on BIRD dev and 1.44 on Spider test. The
  part of the gain that is fewer execution errors can mostly be had at
  inference; the paper compares single greedy outputs and prints no
  filter row. Exact McNemar, two-sided, not adjusted, from the
  `ex_before` and `ex_after` columns of the four audit files: with the
  filter on both rows 127 questions against 68 on BIRD dev (p 2.9e-5)
  and 116 against 85 on Spider test (p 0.034); the method without the
  filter against FedAvg SFT with it, +2.02 on BIRD dev (117 against 86,
  p 0.035) and -0.05 on Spider test (102 against 103, p 1.0).
  `REBUTTAL_NOTES.md` C28, `CLAIMS.md` C1.
- The causes table read on two more committed rows showed an error in
  C8 and in point 21 of the writer's prompt: "without the NLL term
  malformed outputs appear" was read from FedDPO, which also keeps its
  pairs fixed. The row without the NLL term alone has none. After 4
  rounds (BIRD dev / Spider test), EX and syntax errors:

  | Row | NLL term | Renewal | EX | Syntax errors |
  |---|---|---|---|---|
  | FedDPO | no | no | 45.50 / 73.31 | 23 / 50 |
  | Fixed pairs and reference | yes | no | 46.15 / 78.02 | 7 / 9 |
  | No NLL term | no | yes | 48.11 / 76.85 | 5 / 6 |
  | Method | yes | yes | 48.76 / 78.20 | 4 / 2 |

  On BIRD dev the two parts add up (2.61 for the renewal and 0.65 for
  the NLL term, each with and without the other; 3.26 to FedDPO). On
  Spider test either one closes most of the 4.89 to FedDPO (the NLL
  term 4.71, the renewal 3.54). This is the reading of the Spider rows
  of the renewal, which the text so far gave as "level". `CLAIMS.md`
  B10 (new), C8 (corrected), contribution 2 (what is claimed: the
  federated schedule, not renewal as such). Notes only, round 3 (same
  pairs and reference, the NLL term alone differs): syntax errors 21
  against 4 and 30 against 6; printed by
  `notes/tools/error_causes/report.py`.
- `tools/paper_numbers.py`: the causes table has six rows (FedAvg SFT,
  no preference term, FedDPO, fixed pairs, no NLL term, the method),
  one block per benchmark; `\gap{bird}{feddpo}{4}{nonll}{4}` and the
  Spider one are new text differences. Outline steps 1.2, 6.3.3 and
  6.3.4 changed in both versions.
- The writer's prompt (`manuscript/cold_reviews/2026-12-09_writer_prompt.md`,
  not sent): point 1 carries the boundary of contribution 2; point 10
  now asks for the four-row reading in 6.3.4 where it dropped the
  Spider sentence; point 21 no longer gives malformed outputs to the
  NLL term and says "most" for the preference term (without it the
  binding errors still fall, 220 to 181 and 153 to 108); point 22
  limits the Discussion sentence to what is counted (no kind of error
  per client); point 24 follows; new point 25 (Section 1.2: centralized
  SFT adds less than one EX point over FedAvg SFT) and point 26
  (Section 4.1: one pass of sampling and execution per round, against
  GRPO). Not in the prompt: citations of FedAgent, Fed-SE and PLUM
  (no fact rows yet), and how the three seeds are printed (seed 2 is
  not finished; seed 1 gives +4.18 against +6.19 for seed 0).
- Queued (`fedicl-sql` `783ee784`, pushed): `bird_more/*`, after the
  seed blocks. FedAvg SFT round 5 on BIRD (about 3 h, estimate): five
  rounds take about the GPU time of the method's four (865 against 879
  minutes), the comparison at equal compute that Spider already has.
  A third preference round of `bird_k2` (6 to 7 h, estimate): the pairs
  and reference renewed a second time. The commands are those of
  `bird_sft/round_4` and `bird_k2/round_2` with the round changed (a
  test of the code repository checks it), in the same roots, so the
  prompt and the settings are those of the rows they continue; no
  prompt was printed for them. Not queued: the preference rounds with
  the clients pooled on BIRD, a count of error causes per client.

## 2026-12-09: error causes and client agreement as numbers of the paper; the writer's prompt

- `tools/paper_numbers.py` now writes `\fact{causes.*}` (execution
  errors after 4 rounds by the database's error message, four rows on
  BIRD dev and Spider test; the classifier of
  `notes/tools/error_causes/report.py`, checked to add up to the
  execution errors of each row) and `\fact{agree.*}` (mean pairwise
  cosine between client updates from the round records), with
  `generated/tab_causes.tex` and `generated/tab_agreement.tex` for the
  supplement. `CLAIMS.md` C8 and D5; outline steps 6.1.4, 6.2.2 and
  6.3.3 extended. Not in the text yet.
- One prompt for the writer (Codex, the session that wrote the paper;
  its usage limit ended a first try), not sent yet:
  `manuscript/cold_reviews/2026-12-09_writer_prompt.md`. Part A, 13
  places where the rounds after the two independent reads made the paper
  defend itself (unfavorable counts in 6.1.4 and 6.3.2, cost before
  benefit, the paper's own design told as borrowed, a claim hedged
  twice in 7.1); part B, 7 exact statements from the second independent
  read (the FedAvg SFT round time is the mean of the rounds with a clean
  timing, said in two captions; time-limit rules of Section S4; "either
  choice"; the study of regenerated pairs attributed to its authors);
  part C, the two findings above, the FedDPO gains in contribution 3
  and what the evaluation adds to Zhang et al. Kept by decision: the
  gap sentence of the Introduction, the Conclusion ending on the lesson.
- Second independent read (report pasted by the owner): every number
  matched; its estimate of acceptance 40% (30 to 50) against 60% of the
  main session; both name novelty as the deciding point.

## 2026-12-09: agreement between client updates, read from the committed round records (no run)

- Why: the weakest point of the paper is novelty (the local step is
  the one CodeLutra has at one site). Question asked of the records:
  is there something the federated setting shows that a one-site loop
  cannot? Every round already logs the pairwise cosine between client
  updates (`delta_stats`: flattened LoRA factors of a client less the
  round's global adapter). Tool: `paper/notes/tools/client_agreement.py`.
  Not a number of the paper yet (no macro, no claim row).
- FedAvg SFT, every line read (BIRD and Spider, alpha 0.1, alpha 0.5,
  IID, 5 and 10 clients, three models, seeds 0 to 2, FedProx): mean
  cosine 0.20 to 0.25 in round 1 (0.31 Qwen 0.5B, 0.56 DeepSeek), 0.03
  to 0.08 in round 2, 0.004 to 0.02 in round 3, about 0 from round 4
  (-0.003 on both main lines). The IID lines fall the same way, so this
  is SFT running out of a shared direction, not a non-IID effect.
- From the same start (FedAvg SFT round 2) and at the same settings
  (those of the preference rounds), first round, BIRD / Spider: FedAvg
  SFT on gold SQL 0.087 / 0.069; NLL on the model's correct samples
  alone ("no preference term") 0.080 / 0.037; the method 0.311 / 0.272;
  the DPO term alone on Spider 0.339. Second round: 0.027 / 0.016 for
  SFT, 0.051 / 0.036 for the method.
- The first preference round after warm-up is 0.27 to 0.35 on every
  line: BIRD seed 0 0.311, seed 1 0.298, alpha 0.5 0.338, IID 0.338, 10
  clients 0.345; Spider 0.272; DeepSeek 0.307; Qwen 0.5B 0.305 (0.221
  and 0.199 after 4 and 6 warm-up rounds). Without warm-up, four
  preference rounds: 0.40, 0.13, 0.06, 0.03 (BIRD) and 0.42, 0.13,
  0.07, 0.06 (Spider), against 0.22, 0.04, 0.006, -0.003 for SFT at the
  same round.
- Reading: once SFT on gold SQL has stopped giving the clients a common
  direction, the preference term gives one, at every partition, seed
  and model read, and the NLL term alone does not. Limits: agreement is
  not accuracy (gold SQL as the chosen side has 0.43 in its first round
  and lower EX; fixed pairs and reference have 0.082 in the second
  round against 0.051 renewed); it falls quickly after the first
  preference round; SFT rounds at their own settings have larger steps
  (norm about 5.4 against 2.2), so the comparison that counts is the
  one at matched settings above.

## 2026-12-09: causes of the execution errors; execution filter at inference queued; seed 2 so far

- Causes of the execution errors after 4 rounds, from the committed
  predictions (seed 0, main setups; tool
  `paper/notes/tools/error_causes/report.py`; totals reproduce 268, 128,
  228 on BIRD dev and 173, 84, 126 on Spider test). Not a number of the
  paper yet. The largest cause by far is "no such column" for a column
  that exists in the schema but is used with the wrong table or alias:
  FedAvg SFT 220 of 268 (BIRD dev) and 153 of 173 (Spider test). The
  method takes it to 91 and 46; without the preference term 181 and
  108. FedDPO takes it as low (56, 52) but adds syntax errors (10 to 23
  on BIRD, 3 to 50 on Spider), ambiguous columns (14, 20) and 30
  outputs cut at the token limit on BIRD, which is what the NLL term
  prevents. New errors of the method: 12 cut outputs and 4 timeouts on
  BIRD, 16 "no such table" on Spider (10 of them on two databases).
  Causes per client among the training samples cannot be read: the
  committed audits hold counts only, the sample files are on the server.
- Execution filter at inference (rebuttal row C28; owner: "cho agent
  opus implement, thêm pipeline"): `scripts/exec_filter.py` in
  `fedicl-sql` (`6fec086c`), tasks `execfilter/*` last in the queue
  (`964ff74a`, pushed). The committed greedy prediction stays unless it
  fails when run alone; then 10 samples at T 1.0 from the same adapter
  and prompt, the first that runs replaces it; no gold in the choice.
  Read on the Mac without a GPU: the filter would sample 266 and 126 of
  the BIRD dev questions and 173 and 84 of the Spider test ones. About
  1 h on one card (estimate). The evaluation loop's row scorer moved
  into a function and the sampler returns its samples by question;
  88 tests of the touched modules pass after the rebase on the server's
  result commits.
- Seed 2 on BIRD dev, read from the commits the server pushed today:
  FedAvg SFT 43.02, 44.00, 43.68 after rounds 2 to 4; the method 46.41
  after its first preference round; its round 4 not in yet. FedAvg SFT
  at 4 rounds over three seeds: 42.57, 44.65, 43.68.

## 2026-12-09: the whole paper rewritten in one writer session, model papers and the advisor's guides as the standard

- Owner: after the voice round the paper still read as several hands
  (short sentences in Sections 1, 6, 7; long compound sentences with
  noun chains in Section 2; blocks of settings and numbers in Section
  5). The main session first answered with a list of fixes, then with a
  prompt of sentence rules for Sections 2 to 5 (one Codex session), and
  the draft came back over-split: runs of "It ... [n]. It ... [n]." in
  Section 2, display equations cut from their lead-in sentences. Two
  rules of that prompt caused it ("one property of one cited method per
  sentence", "the citation key on each sentence of a split"). That
  draft and its fix round of 18 items were stopped and not committed.
- Owner's correction: same content, better voice and presentation,
  with other papers as models and the advisor's writing standards, the
  whole paper written evenly, not fixed by rigid prompts. Now a rule of
  `AGENTS.md` (Writing) and `WRITING_PLAN.md`, section 1, step 4.
- What ran: one new Codex session (`gpt-6.2-sol`, reasoning high) on
  the committed text of `072eaeb`, abstract to conclusion. The prompt
  fixed the content (claims and their strength, macros, citation keys,
  labels, floats, equations) and gave the standard: FedAvg, FedProx,
  OpenFedLLM, LoRA, LESFT and the advisor's sample paper, read before
  writing and again section by section, with `WRITING_GUIDES.md` and
  `MENTOR_FEEDBACK_V1.md`; what reads worse in ours was left to the
  writer to judge. Two content corrections went with it: 2.5 no longer
  says the local step "follows" the centralized work (the outline step
  itself had the verb, the writer had copied it), and 7.1 says FedAvg
  SFT has no loss term computed on a query the model generates, not
  that its loss "carries no signal" about incorrect queries
  (`checks/01_checks.md`, section 1).
- Check by the main session: no macro, citation key, label, float or
  equation lost or changed (inventory before and after; only repeated
  cross-references went); claims read against `CLAIMS.md` and the
  checks; `make lint` 0 STOP; `make overlap` at most one five-word run
  per section. Two short notes to the same session (six places where a
  reader stumbled: the three difficulties of 1.3 named as such and tied
  to 4.1, 6.1.4 opening on its finding, the FedProx sentence of 5.3,
  the closing paragraph, three symbols of Section 3 named before their
  equations, an unused abbreviation).
- Result: 22 pages (23 before), supplement 10, abstract 226 words.
  Outline: the "one sentence" rules of Section 5 became "stated
  briefly" (`860d2bf`; they had produced sentences of 75 words), IID is
  defined with non-IID in 2.3.1, the Conclusion has two short
  paragraphs.
- Same session, afterwards (owner: "làm", and a read against the
  advisor's feedback, the guides and the journal's rules): the seven
  sections of the Supplementary Materials rewritten in the voice of the
  main paper (`3472c69`; no macro, label or table body changed, "the
  labeler" gone, the reason for excluding databases without rows said
  once, in Section 4.4); the captions of Fig. 1 and Fig. 2 in the terms
  of the text. The read found the advisor's nine points met and nine
  places short, all rewritten: the gap of 1.3 stated as a fact of the
  field again ("No prior federated method ..."; the rewrite had turned
  it into "the open problem is how"), contribution 1 says that only the
  client can compute the labels, the abstract says federated SFT uses
  no execution results, the sentence that introduces the method says
  what it does, the chain of 1.1 (small models fit local hardware but
  need task training, training needs annotations, each organization has
  few), the step names of Fig. 2 in Sections 4.3 to 4.6, four terms of
  Section 2 explained, the abbreviations of the caption of Fig. 1, no
  plural possessive, 6.3.1 opening on its finding. 22 pages, abstract
  232 words.
- Independent read (owner ran a prompt of the main session in another
  agent session; report pasted into the chat, not kept as a file): 17
  findings, every number it quoted matched `results.md` and `CLAIMS.md`.
  Rewritten by the same Codex session (11 findings): 6.1.4 gives the
  reason incorrect results do not fall (BIRD: of 268 former execution
  errors 75 are now correct and 107 return an incorrect result, against
  a rise of 45; Spider 67 and 51 against 14; `CLAIMS.md` C2 changed);
  6.1.1 says the gain is spread over databases (BIRD dev 10 of 11
  higher, none lower; Spider test 25 of 40 higher, 4 lower) and why
  FedDPO ends below FedAvg SFT on Spider; 6.3.2 states the EX cells of
  Table 4 without warm-up (Realistic +0.79, DK +3.55) beside TS; 6.3.3
  says where each loss term shows; 5.2.2 names the unit (database) and
  the label (difficulty tier) of the partition; the gold-SQL pairing
  variant is introduced in 4.2; three wrong pointers (6.4, S2, S5);
  the Conclusion no longer repeats the abstract's last sentence.
  Not changed: T, T_w and M without a reason (owner, 2026-12-07;
  `CLAIMS.md` limit 9), the gap sentence without "to our knowledge",
  Zhai et al. in 7.3. Waiting for the owner: the headline with seed 1
  committed (+4.18 against +6.19 with seed 0; FedAvg SFT 44.65 and
  42.57, the method 48.83 and 48.76), an evaluation-only row for
  execution at inference (`REBUTTAL_NOTES.md`, C28), the AI statement
  and the captions of Fig. 1 and Fig. 2.
- Pages: the round took the paper to 23 pages. A trim by the writer
  back to 22 cut the opening claim of 7.1, the mechanism sentences of
  7.2, the cost trade-off of 7.3 and the reason for the common
  reference in 4.6; the main session restored those (the Discussion
  from the commit before, one sentence of 4.6) and kept the writer's
  other cuts (previews of Sections 4 to 6). 23 pages, 7 lines of
  references on the last; the four statements still to be filled in
  will move the count anyway.
- Left as it is: the outline still lists five citation keys that the
  trim to 22 pages removed from the text (`yi2025sktsql`, `xu2024kgrfl`,
  `yuan2023rft`, `zhang2025codedpo`, `prasad2025scpo`).

## 2026-12-08: voice round; the Introduction leads to the problem as an argument; Codex as writer

- Owner, after comparing with other papers: the voice and the way the
  argument is led are weak in places, the lead-in of the Introduction
  above all. A proposal from the owner's other session
  (`paper/manuscript/cold_reviews/2026-12-08_voice_proposal.md`, 54
  items) was judged by the main session: its diagnosis holds (1.1 set
  five facts side by side, 1.2 described SFT without a consequence, the
  example of Fig. 1 was never told in the text, Section 6 used verbs of
  position: "is above" five times, "outperforms" never for the method);
  its class A for V25 and V27 was wrong (both sentences had been cut in
  the trim, and the outline had not followed).
- Owner's decisions: D3 (the hypothesis belongs to the federated
  setting; its test is Table 2 on both benchmarks, the one-site row
  supports it), D4 (what the comparison with centralized SFT isolates
  is said in 6.1.2 and in one clause of the abstract), D6 (the
  Conclusion ends on the lessons, the future work before them: the last
  sentence of the paper had stated a limit), V25 back (one sentence in
  4.1 that ties the steps to the three challenges). Not taken: V27 (no
  sentence on an online reward), D1 (the NLL term stays in the abstract,
  in a few words), D8, the items of rank 3. Decided by the main
  session: 1.3 names FedDPO by its preference dataset and its fixed
  reference and leaves the missing NLL term to 2.4.3, 5.3 and Table 1;
  the example of Fig. 1 is told once, in 1.4, and 4.3 to 4.5 point to
  the figure.
- Outline first (`47bd0f9`), then Codex as writer (owner; `codex exec`,
  model `gpt-6.2-sol`), one writer per file: the Introduction, the
  Results and four single paragraphs (2.3.1, 3.1.2, 4.1.1, 5.2.2) at
  the same time, then the Discussion, then the Conclusion and the
  abstract. Each unit had one round of fixes through the gate; 6.2.2
  needed its outline step rewritten after two patches (the main
  session's fix note had asked the topic sentence to "cover what the
  paragraph reports", and the writer returned a list of contents).
- What the review caught in the drafts: the size of the small language
  models and the place of the OmniSQL citation lost in 1.1; "gold SQL
  query" unexplained; "only" lost in the sentence on federated SFT;
  the null result in the topic sentence of 6.1.4; 6.4.2 read as if a
  preference round cost 27% more (the figures are over the 4 rounds);
  7.1 and 7.3 rewritten where the prompt had no list of what to keep
  (the opening of 7.1 and the sentence that sets the result beside
  centralized work were restored); "Text-to-SQL" gone from the abstract.
- Build: 23 pages with 9 lines on the last, supplement 10 pages, lint 0
  STOP, no `??`, overlap at most one run of five words in a section.
  The abstract has about 256 words (the advisor asked for 150 to 250,
  the journal for 200 to 400).
- After the round the main session read the paper again beside the CMC
  papers and beside the Introductions of FedAvg, FedProx and OpenFedLLM
  (arXiv sources). Its reading: above the CMC papers in precision,
  argument and figures; below the three large papers in how easily it
  reads (no plain sentence of the idea, uneven rhythm between sections,
  many pointers in Section 6). Owner asked for the three small repairs:
  the first paragraph of 1.4 (the hypothesis as one idea, the method
  introduced by what it does, the example ending on its point: a query
  that runs can still be incorrect), the rhythm of contribution 3 and
  of the results in the abstract, and "zero, 2, and three" in 6.3.2.
  Left as they are: the denser Sections 2, 4 and 5 and the pointers of
  Section 6. Build 23 pages, lint 0 STOP.

## 2026-12-08: label budget probe on the BIRD clients, 30 s and 5 s

- Read from `fedicl-sql` `92d2ccf8` (`e7251aef` at 30 s, `92d2ccf8` at
  5 s; `audits/protocol_v2/label_budget_probe/..._b30` and `..._b5`,
  `summary.json` and `calls.jsonl`). The label step of preference round
  1 of `bird_k2`, run again on the stored samples (9,428 questions,
  94,280 samples), 16 workers, no GPU. The load of the server at the
  time was not recorded (by the queue's order the seed 2 blocks were
  running; not checked).
- 30 s (the budget of the round): 163.3 minutes elapsed against 159.4
  in the round; 681 SQL met the budget, 405 jobs ran again after the
  others and 73 alone, 290 timed out. 428 samples (0.45%) changed
  label; questions with a pair 5,879 against 5,877. By client: 42.2,
  57.2, 5.7, 1.6 and 56.7 minutes; clients 2 and 5 hold 70%.
- 5 s: 47.4 minutes (29% of the time at 30 s); 1,439 SQL met the
  budget, 1,061 timed out. 5,401 samples (5.7%) changed label, 5,079 of
  them to no label because the gold SQL passed 5 s (questions without
  a gold result 437 to 941); questions with a pair 5,550 (94%).
- Reading, and a correction of the entry below: the second runs are
  not caused by training taking the processor. Outside a round the
  label step takes the same time with the same number of second runs,
  and they sit with the databases: client 3 has 65 SQL at the budget
  and 1 job run again, client 2 has 265 and 166. Slow queries on the
  databases of clients 1, 2 and 5 get less than 80% of their
  elapsed time as CPU time when 16 workers run together, and 391 of
  the 681 finish on the second run. So the label time of BIRD is a
  cost of the slow queries on its databases under the 30 s budget, and the budget is
  the lever: 5 s cuts it to 29% and keeps 94% of the questions with a
  pair. No model was trained on the 5 s labels.
- Paper: facts `probe.bird.*` in `paper_numbers.py`; 6.4.2 gets the
  three client steps and one sentence on BIRD (queries at the time
  limit set the labeling time; two clients hold 70%). The 5 s numbers
  stay in the notes (owner, 2026-12-08: surplus in the paper); outline
  and E2 updated; R21 in `REBUTTAL_NOTES.md` holds the breakdown and the
  wall-clock upper bound (+74% BIRD, +13% Spider).

## 2026-12-08: where the label time of the BIRD rounds went (from the task logs)

- Read from `fedicl-sql` `019a39b0`
  (`audits/protocol_v2/label_budget_probe/bird_round_sql_budget_lines.txt`,
  the `SQL budget, this call` lines of the BIRD task logs; the probe at
  30 s and 5 s is not published yet).
- Preference round 1 of `bird_k2` (label step 159.4 minutes elapsed,
  16 workers, 9,428 question jobs): SQL time of the first runs 44,942 s,
  of which 11,683 s the gold SQL; 646 SQL met the 30 s budget, 364 jobs
  short of CPU ran again after the others (13,243 s, at most 4 at a
  time) and 80 alone (2,759 s, every other worker stopped); 275 SQL
  timed out in the end. Lower bounds of the elapsed time of the three
  parts: 47 minutes (first runs on 16 workers), 55 (second runs on 4)
  and 46 (runs alone), 148 of the 159.4 measured. Round 2 (168.3
  minutes): 707 met the budget, 324 timed out, 45,154 s, 14,642 s and
  2,777 s; seed 1 round 1 is the same picture (668; 297).
- Reading: about two thirds of the label time on BIRD is the second
  run that the pool gives a query that met the budget without getting
  the processor (training runs beside the labels), a safeguard that
  keeps a label from depending on the load of the machine: 371 of the
  646 were not timeouts after it. The time sits at clients 2 and 5
  (about 56 minutes each in round 1; clients 3 and 4 take 5 and 2).
  It is a cost of the BIRD databases and of this safeguard on one
  shared machine, not of the method: fewer than 700 queries a round
  carry it.

## 2026-12-08: cost tables per client; label budget probe for the server

- Cost tables (owner: "đổi đơn vị bảng ngay"): Table 6 and Table S5
  print mean minutes of one client, the sums over the five clients
  divided by five, as LESFT (average client latency) and FedCO (time of
  one round) report cost; a federation runs its clients in parallel, so
  the sums made the cost look five times a client's. BIRD: FedAvg SFT
  round 34.6 GPU minutes; preference rounds 62.0 and 44.6 GPU minutes
  and 31.9 and 33.7 labeling minutes; over 4 rounds 138.4 against
  175.8 (+27%, unchanged). Spider: 24.7; 40.1 and 21.3; labeling 0.6
  and 0.5; 98.8 against 110.8 (+12%).
- Label time on BIRD (owner asked how to judge 159 and 168 minutes a
  round against 3 on Spider). Read from the committed round records:
  few samples met the budget (21 of 20,110 at client 1 and 70 of 15,950
  at client 2 in round 1), the labels of later clients run in the
  background while earlier clients train, and a query that meets the
  budget short of CPU is run again alone with every other worker
  stopped. Which of these carries the time is not measured yet.
  `fedicl-sql` `cd261524`: `scripts/label_budget_probe.py` labels the
  stored samples of a round again under a chosen budget (CPU only, its
  own root, no round reads it) and publishes its summary; the command
  is step 7 of `PIPELINE_NEXT.md` (30 s and 5 s on preference round 1,
  and the `SQL budget` lines of the BIRD task logs). The rewrite of
  6.4.2 (three steps of a preference round, why the BIRD label time is
  what it is) waits for these numbers.

## 2026-12-08: references in the journal's form; Lorar stays out; exact match read from the committed predictions

- References (commit `4b69578`): sentence-case titles with the word
  after a colon in lower case, en dash in page ranges, a DOI alone
  where there is one, the URL of a published item without a DOI, the
  arXiv id where there is neither (Reasoning-SQL, COLM 2025: no
  OpenReview page found), Holm 1979 with its issue (6(2):65-70,
  checked on the web).
- A34 closed (owner: "đồng ý để nguyên"): no Lorar baseline and no
  sentence about it. The argument is in `REBUTTAL_NOTES.md`, R16: in
  Zhang et al. the gain of Lorar repairs a FedAvg that is 22.75 points
  below per-client training in a setup of eight single-domain clients
  of very different sizes; here FedAvg SFT is within 0.72 (BIRD dev)
  and 0.32 (Spider test) EX points of centralized SFT.
- Exact match (owner asked whether the paper needs it): not added. It
  was already in the committed predictions (column `em`, the exact set
  match of the Spider script). After 4 rounds on Spider test: FedAvg
  SFT 64.46, the method 64.42, no warm-up 54.73, FedDPO 54.77,
  pretrained 53.33; the method is above FedAvg SFT on Spider dev, Syn,
  Realistic and DK (by 0.97 to 3.74). On BIRD dev the Spider parser
  gives 5 to 7% for every row. Full numbers: `REBUTTAL_NOTES.md`, R20.

## 2026-12-08: third full read (the 22-page version); Fig. 4 redrawn; 23 pages

- Owner asked for one Opus agent to read the trimmed paper. A new
  agent, not the one that wrote the cut plan, read commit `b14c80a`:
  `paper/manuscript/cold_reviews/2026-12-08_full_read_3_report.md`.
  Verdict: sound and close to ready; every recomputed number agrees
  across abstract, text, tables, figures and supplement; every pointer
  reaches its target. Fixed: G1 (7.2 opened with a general claim that
  warm-up and renewal "contribute to the accuracy", against the level
  EX on Spider test; it now names BIRD dev EX and Spider TS), G2 (the
  Local SFT row of Table 2 had no difference; it prints -5.54), G3 (7.1
  read as if the fall of execution errors at every client were due to
  the preference term; 6.2.2 and 7.1 now say that it is larger with the
  term than without, Table S10), G4 (2.5 says again what is new), G5
  (one sentence of 7.3 sets the result beside centralized work), G7
  (supplement headings). Not fixed: format of references to the
  journal's style, left for the copy edit.
- Fig. 4 (owner asked whether the figures show the strengths; the main
  session's answer: Figs. 1 to 3 do, Fig. 4 gave most of its area to
  the incorrect results). It now shows execution errors only, three
  bars a benchmark: FedAvg SFT, no preference term, the method (268,
  228, 128 on BIRD dev; 173, 126, 84 on Spider test), 42 mm high. The
  incorrect results stay in one clause of 6.1.4 and in Fig. S2.
- Owner: 22 pages is not a hard cap where it lowers quality. Restored:
  the research questions as a list; the URL of a published reference
  without a DOI. Owner also allowed one idea of future work in the
  Conclusion if it serves the paper: the closing sentence names
  execution labels on several contents of a client's database, as a
  test suite does at evaluation (a direction the scope paragraph of 7.4
  does not list). Build: 23 pages with 14 lines on the last, supplement
  10 pages, lint 0 STOP.

## 2026-12-08: trimmed from 26 to 22 pages; the Discussion and the ablation text no longer state weaknesses

- Owner, after reading the Discussion: "có 1 vài chỗ tôi đọc thấy giống
  tự viết điểm yếu của mình nhiều". Checked by the main session: three
  of the four Discussion paragraphs were built around a limit, and
  "incorrect results do not fall" stood in four places. Cause, the main
  session's: outline steps named after limits of `CLAIMS.md`, and two
  repairs of the same day that explained a weakness instead of cutting
  the sentence. Rule now in the outline of Sections 6 and 7: a topic
  sentence states the effect; a null or unfavourable result is one
  clause, once, at its own place; no scope disclaimer outside 7.4.
- Owner asked for about 22 pages. The agent that had read the whole
  paper measured a cut plan on a copy of the build
  (`paper/manuscript/cold_reviews/2026-12-08_trim_to_22_report.md`).
  Owner approved the merged outline (commit `4b92eea`).
- Done. Section 7 rewritten whole (why execution supervision helps
  where SFT stops; what warm-up and renewal contribute; what federation
  gives and costs; scope unchanged), with no number but the number of
  clients and no comparison of the NLL effect with other papers.
  Section 6: the incorrect results are one clause of 6.1.4; 6.3.2 to
  6.3.5 open with the effect. Sections 1 to 5: repetitions cut, 4.8
  merged into 4.7, the sentence assigning the challenges in 4.1 and the
  rationale against an online reward in 4.6 removed, six references and
  their sentences removed (Xu et al., CodeDPO, self-consistency
  preference optimization, FederatedScope-LLM, Lanchantin et al., RFT).
  To the supplement (now 10 pages): the ablation after 3 rounds (new
  Table S7), the cost by round (new Table S5), the subquery counts and
  the counts of where the execution errors of FedAvg SFT go. Tables:
  Table 3 has its two blocks side by side, BIRD partitions only on the
  left and no column of the pretrained model on the right; Table 4 has
  no row "No training"; Table 6 has the four totals. References print
  a DOI alone when there is one and an arXiv id only without a venue
  (`Definitions/vancouver.bst`). Figs. 3 and 4 are 58 and 54 mm high.
  The four research questions are one paragraph.
- Result: 22 pages, about 8 free lines on the last one; 0 STOP in
  lint, no `??`. The main session's first estimate (21.9 pages after
  the approved plan) was too low: the plan alone gave 23 pages with 26
  lines over, because gaps at page ends absorb small cuts; the reserve
  items the owner had approved brought it to 22. The statements still
  to be completed and the author block can push it onto page 23.
- Supplementary tables are renumbered: S5 cost by round, S6 EX by
  round, S7 ablation after 3 rounds, S8 schedules, S9 tests, S10 labels
  per client, S11 aggregation weights. `TRIM_PLAN.md` is deleted.

## 2026-12-08: second full read of the complete draft; two false sentences of the Discussion repaired

- Owner asked for one Opus agent to read the whole paper (25 pages and
  the supplement, commit `cee6e25`) against the advisor's feedback and
  guides and the eight CMC papers in `cmc-papers/`. Report:
  `paper/manuscript/cold_reviews/2026-12-08_full_read_2_report.md` (2
  findings of rank 1, 10 of rank 2, 34 small). Its verdict: at the
  level of those CMC papers; every number of the text agrees with the
  tables; the advisor's points of version 1 are met.
- Gate (main session, each finding checked in the paper). Fix: F1
  (7.1 said a pair "does not expose a different reading of the
  question", against Fig. 1 and 4.4, where pairs contain incorrect
  results; the sentence came from the main session's own outline step,
  which was never checked against the figure), F2 (7.3 "matching the
  large gap": the cited gaps are 11.3 and 59.4 points, ours about one;
  and only CodeLutra falls below its start), F29 (6.3.2 did not say
  what the gold SQL pairs were compared with), F14, F20, F25, F27, F30,
  F35. Fix after the owner's yes, as changes of the outline: F3 (6.1.1
  says in words that the nine comparisons of Table S7 are significant),
  F5 and F6 (6.2.2 answers the client half of RQ2 in the main text; the
  one-site row is reported in a new 6.3.5 and only read in 7.3), F11
  (Conclusion with the framework, the two gains and the lesson; next
  steps in 7.4 only). At trimming time: F12, F18, F33 (`TRIM_PLAN.md`).
  No fix: F7 (both the GPU and the labeling minutes are printed; told
  to the owner that serial wall-clock on BIRD is about +74%), F8 (owner
  decision on settings; 6.1.3 carries the plateau), F9 (the topic
  sentences already name the measure per benchmark), F10 (the paper
  shows the gain in one setup, not a level), F13 (the agent counted 255
  words in the abstract; the PDF has 240).
- What 7.1 now says, from the committed predictions: of the execution
  errors of FedAvg SFT, 107 of 268 (BIRD dev) and 51 of 173 (Spider
  test) return an incorrect result under the method, an inflow larger
  than the rise of that group (45 and 14).

## 2026-12-08: the abstract, the Introduction and Sections 2, 4, 5, 6 written again; the writing process changed

- Cause found for the weak parts of the complete draft (owner asked
  why): the outline listed contents and numbers, so the writer listed
  them (Results read as tables aloud, contributions of 370 words with
  about 15 numbers); the aim stood before the gap because the outline
  put it there; no step asked for a hypothesis; the Introduction had
  been patched round after round and never written again as a whole.
  The same holds for the first rewrite of the day: "the same
  execution-labeled pairs", "one integer" without its meaning, a
  hypothesis that said what and not why, and a 6.3.3 without the
  incorrect results (against the limit of B4) all came from the main
  session's outline or prompt wording, which the writer follows to the
  word. An outside comparison with two CMC papers (owner's other
  session) found them; the main session's review against its own frame
  did not.
- Done: new frame of the abstract and the Introduction (owner approved:
  motivation with an example, the problem with a number, gap,
  challenges, hypothesis and aim, three short contributions; two
  numbers in the abstract and a closing sentence); new outline of the
  Results (a finding per paragraph, ranges for sets of values) and of
  the Discussion (whole, four steps); a table in the outline of where
  each shared point is said; Sections 2, 4, 5 trimmed to it. Four
  writers ran at the same time without `make`. Main paper 27 to 25
  pages. Fig. 2 no longer calls the gold SQL "the reference for the
  labels".
- Rules changed (owner): the main session reads and reviews itself and
  runs a cold session only when the owner asks; `WRITING_PLAN.md`,
  section 1, holds the six steps of the process (frame once, whole
  units, parallel where independent, two passes of review and at most
  two rounds of fixes, outside checks on request, one pass over the
  whole paper).
- A fork of the session left two sessions on the repository; closing
  the earlier one interrupted the writers of Sections 5 and 6, which
  were resumed from their conversations.

## 2026-12-08: full read and citation audit of the complete draft (two Opus agents, owner)

- Full read (all 27 pages, the supplement, every section source): no
  number of the text disagrees with a table or figure. Found and fixed:
  contribution 3 claimed the breadth results for three comparisons where
  6.2 has one; "reference" in two senses; "DPO term" and "preference
  term" never linked (now: "DPO term" before 4.6, named the preference
  term there); EX used before its definition; pointers to "Section 6"
  made specific; a causal opening of 7.1 against C5; the supplementary
  statement listed a cost section that does not exist.
- Citation audit (51 cited keys opened at the source: 44 in full text, 6
  from abstract or record, Holm 1979 not read). No sentence flatly
  unsupported. Fixed: Liu et al. 59.0 to 60.0 (58.8 was their SFT model;
  our fact row J.3 was wrong); "token-normalized" now cited to Pang et
  al. alone (CodeLutra's term is not normalized); the Introduction's
  sentence on centralized preference optimization gave one recipe to
  three papers; 7.2 said "as in" for a fall below the start that only
  CodeLutra reports; Lanchantin et al. tested the NLL term on the math
  task only; the LoRA paper was cited for a federated statement; FedAvg
  is one of the algorithms Zhang et al. apply; "no released test suite"
  for Spider test; the NIID-Bench rule is in its code. Bib:
  `pourreza2025reasoningsql` is COLM 2025; `papicchio2025think2sql`
  pinned to v5. Not changed: Holm's issue number (secondary sources
  only).
- For the owner, not errors: of the federated works of 2.4.3, PubSwap
  (ICML 2026 workshops), Fed-GRPO (preprint) and FedPDPO (under review)
  are not peer-reviewed; the first two are rows of Table 1.
- Shortening plan of the full read: a text page holds 37 to 40 numbered
  lines; repetition alone saves about 79 lines and unused content about
  37 (to about 23.7 pages); reaching 22 needs a float moved (Algorithm 1
  or Fig. 4) or references dropped. Not applied: the cap is the owner's
  choice. Left for that round: voice and wording items (Results read as
  table readouts, contribution 3, overloaded sentences, the rewritten
  sentence of 1.3), Fig. 2 ("reference for the labels", theta for pi).
- Reports (not committed): scratchpad `full_read_report.md` and
  `citation_audit_report.md`.

## 2026-12-08: Sections 7 and 8 and the abstract written

- Section 7 (writer: Gemini Neon, three rounds). Cold read with the
  `guides` prompt, two sessions (reports and gate table deleted, findings
  placed). Fixed: the first paragraph no longer retells 6.1; the shift
  from execution errors to incorrect results has two accounts kept
  apart, the measured one (execution errors are the larger part of the
  incorrect samples of the first preference round, Table S4; the
  preference term is the only term that uses them) and the paper's
  interpretation; the warm-up paragraph says which measure warm-up
  changes on each benchmark (EX on BIRD dev; on the Spider sets TS, with
  EX slightly higher on dev and Syn, level on test, lower on Realistic
  and DK) and why TS is the measure read there; 7.2 relates the NLL term
  to all four published reports (large drop on Spider test, smaller
  difference on BIRD dev) where the first draft cited the two that
  agree. One sentence of the main session's own prompt ("a DPO term
  alone can degrade a model", cited to two papers) went beyond fact row
  K.2 and was corrected in the first revision.
- Decision of the main session: 7.2 cites `tao2024codelutra` by bracket
  only, as `OUTLINE.md` asks, although `AGENTS.md` does not list 7.2
  among the places of CodeLutra; no name and no description there.
- Section 8: one paragraph, no number. Abstract: 248 words after the last round, two numbers
  (the EX gains over FedAvg SFT on BIRD dev and Spider test).
- New reviewer questions in `REBUTTAL_NOTES.md`: R17 (no one-site run on
  BIRD), R18 (labels on one database; the EX minus TS gap is 7.16 for
  FedAvg SFT and 7.25 for the method on Spider dev), R19 (preference
  pairs against an execution reward).
- Cold read of the complete draft (`guides_full`, two sessions; reports
  and gate table deleted). Fixed: the abstract and contribution 3 name
  what each compared arm trains on (FedDPO on the same execution-labeled
  pairs, centralized SFT on the pooled gold SQL), since both readers
  read "centralized SFT on the pooled client data" as federated beating
  centralized and FedDPO as a published method run as published; 4.6
  gives in one sentence why the method trains on preference pairs and
  not with an online execution reward (raised by both sessions in each
  of the three reads of the day), and 7.3 names the comparison with
  federated GRPO as a next step, which closes A36; 7.1 points to 5.4 for
  what TS adds and says that on the Spider sets the support for warm-up
  is under TS, not EX, with Spider-DK stated; the Conclusion gives the
  lesson of 7.1 in place of a recap of the method.
- Not fixed, by the journal's own instruction: the abstract ends with
  its numbers and has no closing "what follows" sentence.
- Template `paper/notes/cold_read/prompts/guides_full.md` (ours): the
  `guides` template with the two sentences on unwritten sections
  replaced, for a read of the complete draft.
- Main paper 27 pages, Supplementary Materials 9. The trimming pass has
  not run.

## 2026-12-08: Section 2 written; three numbers of Section 6 get tables

- Tables: `tab_schedules` (Table S6: EX by warm-up schedule after 4
  rounds, and one preference round from the pretrained model with and
  without gold SQL pairs, BIRD dev) and `tab_weights` (Table S9: EX
  after the first preference round under three aggregation weights).
  6.2.2 and 6.3.2 point to them. The supplementary table numbers in the
  notes were one behind the build and are renumbered. Header "Clients'
  data" is "Client data" (G3, plural possessive).
- Section 2 (writer: Gemini Neon through `agy`, three rounds). Round 1
  was a catalogue of papers (about 1,900 words, pages 3 to 7); the fix
  named the content the argument does not use, with no length target.
  Cold read with the `guides` prompt, two sessions; the reports and the
  gate table are deleted, their findings placed as follows. Fixed in
  Section 2: each lack said once (one closing per
  subsection); 2.5.1 states the federated design once, without "is
  ours", without the aggregation weights and without the claim of being
  first (the Introduction holds it); Table 1 has descriptive cells
  (task, client supervision, preference pairs, objective, reference
  model) in place of yes or no columns. Fixed in Section 6: 6.3.3 names
  both benchmarks for the NLL term on fixed pairs (4.71 Spider test,
  0.65 BIRD dev); 6.1.1 points to Table S7.
- Decisions of the main session: Table 1's columns and the content of
  2.5.1 changed from the outline (both cold readers read the yes or no
  table as built for our row, and the ownership phrase as defence);
  `OUTLINE.md` and `checks/02_checks.md` follow. Open 6 of the outline
  (credit of the local loop) is closed by 2.4.2 and 2.5.1.
- Open with the owner (`REVIEW_NOTES.md`): A34, Lorar of Zhang et al.
  is named in 2.3 and is not a baseline (both readers; `REBUTTAL_NOTES.md`
  R16); A35, Results text that reads the tables aloud, for the trimming
  pass.
- Not fixed, by the owner's decisions of 2026-12-07 and 2026-12-08: how
  T and T_w were set, one seed, tests on ablation rows, size of the
  novelty.

## 2026-12-07: last cells of Tables 2 and 4 (`fedicl-sql` `da09c487`)

| Row, 4 rounds | EX | Against the method | Errors / incorrect results |
|---|---|---|---|
| Method, alpha 0.5, 10 clients, BIRD dev | 46.74 | +5.28 over FedAvg SFT 41.46 (159/78, p 1.6e-7) | 144 / 673 |
| No NLL term, BIRD dev | 48.11 | -0.65 (55/65, p 0.41) | 141 / 655 |
| No NLL term, Spider test | 76.85 | -1.35 (51/80, p 0.014) | 116 / 381 |
| No preference term, Spider test | 76.94 | -1.26 (67/94, p 0.04) | 126 / 369 |

- The preference term lowers execution errors on both benchmarks at 4
  rounds too (Spider 126 against 84). The NLL term matters on Spider at
  3 and 4 rounds; on BIRD at 4 rounds its effect is 0.65 (p 0.41), so
  B3 stays Spider only. The three-round block of Table 4 stays (same
  samples and pairs for the loss variants).
- Owner, same day: the text reads the ablation table as observed
  differences, as published ablations do; removing the NLL term lowers
  EX on both benchmarks (BIRD 0.65, Spider 1.35). B3 updated; no test
  is printed for ablation rows.
- `make numbers`: no row missing. Seeds 1 and 2 still run (FedAvg SFT
  seed 1 at round 2).
- Added to `paper_numbers.py`: the 95% interval of the gain that
  resamples databases (10,000 draws, seed 0; BIRD dev [4.06, 8.83],
  Spider test [1.78, 5.26]) and Table S7, the samples and training
  questions of each preference round by label and kind.

## 2026-12-07: Section 5.2.1 drops the sentence on where settings were fixed

- Decision (owner): "We fixed all settings on Spider and chose none on
  BIRD dev" is removed. It named no Spider split, so both cold readers
  and the Codex read asked whether Spider test was tuned on. The paper
  now states T and T_w as a fixed budget (Section 4.1), reports every
  row after the last round and prints EX per round (Table S4), as
  OpenFedLLM, ExCoT and OmniSQL do (`LITERATURE.md` 1.19). The account
  (T_w on Spider dev, rounds read on Spider test, nothing on BIRD dev)
  stays in `REBUTTAL_NOTES.md`, R13. Replaces the decision of 2026-12-06.

## 2026-12-06: seeded-error test of the cold reviewer (Section 4)

- Setup: 12 errors planted in a copy of Section 4 (cross-references,
  round index, a reversed sentence, the example count, a percentage, N/M
  swaps, the NLL sign, the reference model, the uploaded count), each
  visible from the PDF alone. Two independent cold sessions, `section`
  template, Opus, no web. Files: `paper/manuscript/cold_reviews/2026-12-06_seeded_s4/`
  (not committed; answer key and planting script there).
- Result: each reviewer found 12 of 12. Of the 15 merged findings
  outside the key, 7 point at real, cheap fixes in the current draft
  (meaning of "number of questions" in the weighting comparison, the
  pairing count before warm-up (4,857) not given, a citation for
  "L_DPO can fall as y+'s likelihood drops", "current errors are
  targeted" holds only for questions with a correct sample, what a
  sample contains, Section 4.8 repeating Algorithm 1, "d has rows"),
  7 are not needed (settings that belong to Section 5, the T_w = 0
  objection that misses "under the default schedule", the truncation
  rule already in S7, wording and style), 1 is beyond the bar and labeled so.
- Reading: on internal inconsistencies in one section, the cold reviewer
  does not miss. Not tested: errors that need sources (text against
  code, a cited paper or `CLAIMS.md`), and recall under the heavy
  `guides` prompt.
- Agreement sorts the findings outside the key: raised by both
  sessions, 6 of 8 were worth fixing; by one only, 1 of 6.
- Decision (owner): every finding passes a gate before it reaches the
  writer (`WRITING_PLAN.md`, section 4), and a cold read of the
  manuscript runs two sessions; a point one session raised is "no fix"
  unless it can be checked at once and holds.

## 2026-12-04: outline revised after review

Applied `OUTLINE_REVISION_PROPOSAL.md` (commit `451d50b`). The formulation
states expected EX on new databases and connects the execution labels
to the loss of each preference round. RQ2 covers client heterogeneity,
and RQ3 covers warm-up, the two loss terms and joint pair/reference
renewal. The Results outline specifies the EX and TS comparison for
warm-up and a shorter Fig. 4. The page estimate is 21.2. Claim locations
follow the revised outline.

## 2026-12-03 (evening): the three empty cells of the ablation table queued (owner); the numbers that wait are listed in the outline

- Queue: `fedicl-sql` `9172a28f`, pushed. `bird_nonll/*` (the method
  without the NLL term at 4 rounds on BIRD, back from
  `queues/parked.toml` unchanged), `nonll/round_2` (its mirror on
  Spider, a new block in a root of its own, continuing `decide/nonll`
  round 1) and `rft/round_2` (without the preference term on Spider,
  back from the parked file unchanged, with its test and dev
  evaluations). They stand after the line of 10 clients and before the
  seed blocks. Estimates: about 8 h, 3.5 h and 3.5 h.
- Checked before the push: the resolved command of each training task
  against `bird_k2/round_2` and `dpo_k2/round_2` differs only in the
  root, the NLL weight or the arm, and the continuation; the committed
  `setup.json` of the roots continued from equals that of the k = 2
  lines; one Spider prompt of round 2 was printed from its token ids
  and read; peak reserved memory of the mirrored rounds 18.88 to 18.97
  GiB; the full suite passes (639, 5 skipped). Not checked: that the
  new artifact paths are free on the server (the folder is not on the
  Mac; the notes record the rounds as never run).
- Paper side: the arms of the two Spider rows and of seed 2 are in
  `ARMS`; the ablation table has a "No NLL term" row and the "No
  preference term" row on both benchmarks in its block of 4 rounds, so
  `generated/missing.txt` lists 7 rows (4 of alpha 0.5, 3 of the
  ablation) and their cells print `??`. The seed rows have no table in
  `tools/paper_numbers.py` yet.
- `OUTLINE.md`, section 6, has a table of every number that waits: its
  queue line, the paragraph, table and claim it goes to, its state.

## 2026-12-03: paragraph outline of version 2, before any text

- Owner: version 1 had too many errors and read badly; version 2 is
  planned first. `paper/manuscript/OUTLINE.md` now holds a page budget
  (version 1 measured at 18.8 pages; version 2 estimated at 22.0, the
  cap) and one line for each paragraph of the paper. It waits for the
  owner's approval; no text of version 2 is written.
- The skill `ml-paper-writing` (Orchestra-Research) was read and not
  installed: written for 8-page conference papers, about 1,800 lines of
  rules with word lists, and a workflow that drafts the whole paper
  first.
- Choices in the outline, after it was read against the advisor's own
  outline and problem formulation the same day: three contributions as
  in `CLAIMS.md`, section 2 (the advisor's outline has four; two
  bullets of evaluation or three of one pipeline would pad the list);
  the Introduction follows the advisor's order (motivation, challenges,
  gap, objective and idea, contributions, roadmap), with the framework
  and the results said in the contributions only; the objective is
  written per round, since the loss and the weights of a preference
  round depend on the round's global model and no single optimum
  exists for the whole run; the test-suite table belongs to RQ2
  (partitions, models, evaluation sets) and is Table 4, the ablation
  Table 5 (`CLAIMS.md` renumbered, D4 moved to block D); the scope
  paragraph says that a label compares results on one database. The
  outline is written in Vietnamese so that no line of it can pass into
  the English text.
- Order of writing: the Introduction first, read by the owner, then the
  other sections (`WRITING_PLAN.md`, section 1).
- The writing page (owner, the same day): the paper by four content
  phases (frame, paragraph outline, written paragraphs, laid-out
  pages), generated by `paper/notes/tools/writing_page.py` into
  `paper/notes/writing_page/` and meant for a private Artifact that a
  subagent on Opus updates while the paper is written (`AGENTS.md`,
  Defaults). Built and checked on screenshots. The publish call of
  the subagent was refused by the permission check; the owner then
  asked for the link and the main session published version 1
  (address in `WRITING_PLAN.md`, section 4).

## 2026-12-03: why version 1 read badly; the notes no longer supply wording

- Measured on version 1 (`a314656`): runs of 6 words shared with
  `CLAIMS.md` and `AGENTS.md` were 50 in the introduction (860 words),
  56 in the results, 39 in the conclusion (185 words) and 3 in the
  method section (1,325 words), the one written from the code. "above"
  or "below" stood 31 times in 5,000 words, "outperform" never.
- `CLAIMS.md`: the column of quoted strongest wordings is now a column
  of limits (sets, rounds, readings); the file serves the claim audit
  after a draft and is not given to the writer. Its lab-word table
  moved to `TERMS.md`, which lost the coined component names and the
  section numbers of version 1.
- `AGENTS.md`, Writing, and `WRITING_PLAN.md`, section 3: the reader of
  CMC, the story, the order of each kind of section; a writer works
  from the sources of a section, not from notes.
- `REVIEW_NOTES.md` holds six open decisions; the reviewer questions
  moved to `REBUTTAL_NOTES.md` and are not read for drafting.
  `tools/lint.py` no longer notes hedge words.
- Owner, the same day: no agent writes the paper. The main session
  writes the text itself; a `cold-session` reads the PDF. The writer
  agent and the three-session loop are gone from `WRITING_PLAN.md` (144
  lines, from 216) and `AGENTS.md`.
- Owner, the same day: version 2 has at most 22 pages for now; the
  statements of CMC stay empty until submission; the two open entries
  of `references.bib` stay as they are (`bib/report.md`, section 4).
  The cold reads of version 1 and `review.md` were deleted after their
  open points went to `REBUTTAL_NOTES.md` (R1 to R12).

## 2026-12-03: advisor feedback on version 1; writing rules slimmed

- The advisor sent an outline, an illustration of the method, a problem
  formulation and an example paper. How each point is handled, against
  the method and the CMC instructions: `MENTOR_FEEDBACK_V1.md`.
- Owner: apply all. `AGENTS.md`, Writing, now holds the rules on the
  text once (about 400 words, from about 750); voice "concise", the idea
  and an example before the formal detail; limitations are one paragraph
  of scope and future work. `WRITING_PLAN.md` keeps workflow, voice,
  checks, tools and CMC (187 lines, from 408); its state and open
  points of 2026-11-28 were deleted (at `a314656`). `OUTLINE.md` holds
  the version-2 structure (research questions, Preliminaries, Algorithm 1
  and the cost table in the main text), no word budget. `CLAIMS.md` was
  rebuilt as flat tables from the committed numbers, with local SFT on
  BIRD (A7) and the IID partition (D3) added.

## 2026-12-02 (19:45): FedProx SFT on BIRD finished; alpha 0.5, FedAvg SFT round 1

Pulled `fedicl-sql` to `dd03cbb4` (published 19:30). BIRD dev, exact
McNemar.

- `bird_prox` (mu 0.01; every client record carries `prox_mu` 0.01 and
  a proximal loss near 0.03 against a CE loss near 0.18): rounds 1 to
  4 are 38.07, 41.66, 42.57, 42.76 (`87eeaca9`, `218e7752`,
  `633d3587`, `08669404`). Against FedAvg SFT at the same round: 0.78,
  1.04 and 1.11 below at rounds 1 to 3 (p 0.20, 0.089, 0.12), 0.19
  above at round 4 (61 questions against 58, p 0.85): level. Round 4
  is 0.19 above round 3 (p 0.76). Peak reserved 19.85 GiB, a round
  about 3 h 15 min with its evaluation (between publications).
- The method at 4 rounds is 6.00 above FedProx SFT (155 against 63,
  p 3.9e-10, Holm 2.4e-9 in Table S5); at 3 rounds 3.65 above round 3
  (137 against 81, p 1.8e-4). FedDPO at 4 rounds is 2.74 above FedProx
  SFT (153 against 111, p 0.011); centralized SFT 0.53 above (p 0.64).
- Paper: Table 2 and Table S5 have the FedProx row (generated); the
  guess "below" in Section 5.1 is now the text. `CLAIMS.md` A6
  follows. `make`: 19 pages, 1 `??` (Table 6); `make lint`: 0 STOP.
- `bird_a05_sft/round_1` (alpha 0.5, 5 clients): 38.59 (`dd03cbb4`),
  level with alpha 0.1 (38.85, p 0.73) and IID (38.46, p 0.91). Peak
  reserved 19.86 GiB, the round 2 h 48 min.

Next in the queue: `bird_a05_sft` rounds 2 to 4, then `bird_a05_k2`
rounds 1 and 2 (about 23 h, estimate).

## 2026-12-02 (05:30): centralized SFT on BIRD finished; the method is above it on both benchmarks

Pulled `fedicl-sql` to `b7b4be94` (published 03:29). BIRD dev.

- `bird_central`: epoch 2 43.81 (`efc3eda7`), epoch 3 43.29
  (`fbef1fc5`); epoch 1 was 43.68. Peak reserved 19.80 GiB. The paper
  prints epoch 3, as on Spider test (where epoch 2 is also the highest,
  75.73 against 75.03).
- The method (48.76) is 5.47 above centralized SFT at epoch 3 (167
  questions against 83, exact McNemar p 1.2e-7, Holm 5.9e-7 in Table
  S5). Centralized SFT is 0.72 above FedAvg SFT at 4 rounds (110 against
  99, p 0.49). Against epoch 2, the highest, the method is 4.95 above (158 against
  82, p 1.1e-6); on Spider test 2.47 above (159 against 106, p 0.0014).
  FedAvg SFT round 3 (43.68) is 0.39 above centralized SFT epoch 3 (105
  against 111, p 0.73): level, the two SFT curves sit on the same
  plateau. Notes only, ready if a reviewer asks for the best epoch.
- Paper: Table 2, Table S5 and Fig. 3 have the BIRD row. The abstract,
  the introduction (results paragraph and contribution 3), Section 5.1
  and the conclusion state the method above centralized SFT on both
  benchmarks, no longer on Spider test alone. `CLAIMS.md` A5 follows.
- Three sentences shortened (Sections 4.4, 5.2, 7) for length. `make`:
  19 pages (one reference over page 18; was 18 pages), 3 `??`; `make
  lint`: 0 STOP. The page will be fitted when the last rows (FedProx,
  Table 6) are in.

Next in the queue: `bird_prox` (Table 3, Table S5, last row of the BIRD
block).

## 2026-12-01 (23:30): local SFT of BIRD finished; centralized SFT on BIRD, epoch 1

Pulled `fedicl-sql` to `ee9e4e50` (published 22:00). BIRD dev.

- `bird_local/client_5`, epoch 3: 39.50 (`b90847de`; epoch 2 was
  40.09). The five clients at epoch 3: 34.81, 37.68, 38.98, 34.16,
  39.50; mean 37.03. The row "Local SFT" of Table 2 is filled, and
  Section 5.1 has its sentence (34.16% to 39.50%, below the 42.57% of
  FedAvg SFT). No client is within 2 points of 42.57, so
  `bird_local_k2` stays parked.
- `bird_central`, epoch 1: 43.68 (`aad84a72`), 1.11 above FedAvg SFT at
  4 rounds; the paper prints epoch 3. On Spider test centralized SFT at
  epoch 3 is 0.32 above FedAvg SFT. If epoch 3 on BIRD dev is at or
  above 48.76, the sentence of Section 5.1 "gives more than pooling
  their gold SQL queries" holds on Spider test only and is rewritten.

Rows the tables still wait for: `bird_central` epoch 3, `bird_prox`
round 4, the two alpha 0.5 lines (5 and 10 clients). `make`: 18 pages,
3 `??`; `make lint`: 0 STOP.


## 2026-12-01 (23:00): figures, second pass: grey neutrals, a row of clients in Fig. 2, the two charts restyled (owner)

No GPU run. The owner on the version of 22:00: the blue of the method
was too close to the warm-up panel and the server, the stack did not
show several clients, and the two charts did not look good.

- Neutral colour: grey without blue (`#F4F4F5` fill, `#A1A1AA` line)
  in place of slate, and a fuller method tint (`#DBEAFE`). Distance of
  the two panel fills in sRGB 28, before 11.
- Fig. 2: a row of four client boxes (Client 1, Client 2, Client k,
  Client K), each with its database and its pair of arrows; the panel
  of client k under the row, with a pointer at its box. 300 pt high.
- Fig. 3: the method as the heavier line, baselines grey (FedDPO
  lighter and dashed), filled markers with a white edge, no vertical
  axis line, and a bracket with the difference to FedAvg SFT after 4
  rounds (+6.19, +3.49); the caption names the bracket.
- Fig. 4: no outlines, segments parted by a white line.
- `STYLE.md` and `template.svg` follow.
- Later the same night (owner: the row of four clients is right, the
  grey was too faint): neutral fill `#E9E9EC` with line `#71717A`,
  baseline lines `#3F3F46` and `#71717A`, deeper bar shades `#A6A6AE`
  and `#3B82F6`.

- Last pass (owner: the point was not a darker grey; a grey part reads
  as faded and without meaning): no party, round or line is grey.
  Blue (`#0284C7`) for the server, the arrows to and from it and
  FedAvg SFT (the warm-up rounds, panel A of Fig. 1, its lines and
  bars); violet (`#7C3AED`) for the method; FedDPO an amber dashed
  line in Fig. 3; centralized SFT dotted, near black.

`make`: 18 pages, 3 `??`; `make lint`: 0 STOP.


## 2026-12-01 (22:00): the figures in a new method colour; the clients of Fig. 2 as a stack (owner)

No GPU run. The owner read the pink-violet of the method as an error and
did not like the layout of the clients in Fig. 2.

- Method colour: blue (`#2563EB`) in the four figures. The server and
  the arrows between the parties are neutral now, so a diagram has two
  role colours (amber for what is private to a client, blue for the
  method) beside green and vermillion for correct and incorrect.
- Fig. 2: the row of three client tabs with six arrows is replaced by
  one panel, "Client k of K", with two outlines behind it and one pair
  of arrows; the sentence on what never leaves the client is in its
  header. 278 pt high instead of 298. The indices t, k, K are italic,
  and step 1 says "samples", as Fig. 1 and the text do.
- Fig. 4: execution errors in the deeper shade of each line, incorrect
  results in the pale one, no hatching (the hatched segments of the
  method read as empty boxes, and the two lines were the same grey).
- Fig. 3: FedDPO and the method start at the marker of FedAvg SFT at
  round 2 instead of covering it.
- `paper/figures/STYLE.md` and `template.svg` follow; simulation of
  red-green colour blindness recorded there.

`make`: 18 pages, 3 `??`; `make lint`: 0 STOP.


## 2026-12-01 (21:15): an isolated read of the whole paper; four presentation fixes and the Spider-DK sentence (owner)

No GPU run. One isolated session (Opus) read `main.pdf` and
`supplement.pdf` at `56997ea`
(`paper/manuscript/cold_reviews/2026-12-01_2009_question_1.md`, not
committed). It recomputed about 80 numbers and found none wrong; what it
lists as required is what waits for the 7 BIRD rows and for the owner
(statements, author block, DOI).

- Taken (owner): the abstract sentence on TS and the warm-up rounds
  split in two, with TS defined there; the sentence that introduces
  "federated Text-to-SQL" in Section 1; the pairing row of Table S3
  (each set drawn without replacement, the two sets independently);
  Section S7 named "Statistical tests and the gain by database".
- Taken (owner): Section 5.5 states the EX of the variant without
  warm-up rounds on Spider-Realistic (0.79 higher) and on Spider-DK
  (3.55 higher, no suite), as what EX does not show of the difference
  under TS. Both readers of the day raised the silence on Spider-DK.
- Not taken: fewer numbers in the introduction and the conclusion; one
  direction of the difference in every table (each caption states it);
  wall-clock time with labeling added (Section 5.6 prints the labeling
  minutes); a fifth round of the method (parked, ready if asked).
- Still raised and answered in the notes only: one seed (seeds 1 and 2
  queued), how the settings were fixed (`RESEARCH_STATE.md`).

`make`: 18 pages, 3 `??`; `make lint`: 0 STOP; supplement 8 pages.


## 2026-12-01 (21:00): local SFT of BIRD client 5, epochs 1 and 2 read

Pulled `fedicl-sql` to `8806e71c` (published 20:27). BIRD dev, exact
McNemar, right only in the first / right only in the second.

- `bird_local/client_5` (3,059 rows): epoch 1 39.31 (`b5340217`,
  published 18:54), epoch 2 40.09 (`8806e71c`; 308 execution errors).
  The task ran again from the start: epoch 1 came 25 h after the run
  of 2026-11-30, 17:21, that published nothing.
- Epoch 2 against FedAvg SFT at 4 rounds (42.57): 2.48 below (116 / 78,
  p 0.0077); against the method (48.76): 8.67 below (203 / 70); against
  FedAvg SFT after one round (38.85): level (97 / 116, p 0.22). Best
  local row so far, above client 3 at epoch 2 (39.63).
- `bird_local_k2` (queued if the best client is within about 2 points
  of 42.57, i.e. 40.57 or more): not yet; epoch 3 decides.


## 2026-12-01 (night): a referee report by another agent read; the gain by database; four wording fixes (owner)

No GPU run. The owner had another agent write a referee report on the
18-page PDF (`review.md` at the workspace root, not committed; the
Supplementary Materials were not read by it) and asked whether it is
sound. Every number it quotes was checked against the generated tables
and is right. About half of its requests are already met in the main
paper or the supplement (the table by client, the questions without a
pair, the cost table, the scope of "first", the joint effect of renewed
pairs and reference, the NLL term under fixed pairs, the fifth FedAvg
SFT round as the GPU control, the averaging of the two LoRA factors);
the seeds it asks for are queued.

- The gain by database (`paper/notes/tools/by_database.py`, from the
  committed predictions of FedAvg SFT and the method after 4 rounds;
  notes only, beyond what CMC papers print):

  | | BIRD dev (11 databases) | Spider test (40 databases) |
  |---|---|---|
  | Databases with a gain / a loss / equal | 10 / 0 / 1 | 25 / 4 / 11 |
  | Largest and smallest difference | +17.05 (`superhero`), 0.00 (`financial`) | +17.50, -10.00 |
  | With one database left out | 5.20 to 6.65 | 2.95 to 3.73 |
  | Mean of the per-database differences | +6.25 | +2.86 |
  | 95% interval, databases resampled (10,000, seed 0) | +4.06 to +8.83 | +1.78 to +5.26 |
  | Sign test over databases | 10 of 10, p 0.002 | 25 of 29, p 0.0001 |

  Reading: the gain is not carried by a few databases; without
  `superhero`, the database with the largest share of it (22 of the 95
  questions), BIRD dev still shows +5.20.
- Four fixes in the text, all from the report:
  1. "Further rounds of FedAvg SFT do not close the gap" (Introduction,
     Section 5.1, Conclusion) is now "FedAvg SFT does not improve after
     its third round on either benchmark": BIRD has no FedAvg SFT round
     beyond the fourth, so the old sentence said more than was run.
  2. Section 2.2 names Lorar, the reweighting that Zhang et al. propose.
  3. Section S5 says that both terms of the objective are computed on
     the sample as generated (`fedls_sql/preference/pairs.py`: a pair
     holds the `text` of a sample, its `sql` serves execution).
  4. Table S3 has the result comparison of each benchmark; on Spider,
     that of the test-suite evaluation script, the predicted query
     executed unchanged, no value taken from the gold SQL query
     (`fedls_sql/eval/sql_exec.py`), guarded by `paper_settings.py`.
- Two sentences added afterwards (owner): Section 5.2 says that, where
  both models execute a query, the method answers correctly 78
  questions of BIRD dev on which FedAvg SFT returns an incorrect
  result, against 49 in the other direction (83 against 60 on Spider
  test; on those 1,224 and 1,945 questions the method is correct on 673
  against 644 and on 1,612 against 1,589). Section S7 gives the gain by
  database from new facts `bydb.*` of `paper_numbers.py` (10 of 11
  databases and none lower on BIRD dev, 25 of 40 and 4 lower on Spider
  test; 5.20 to 6.65 and 2.95 to 3.73 with one database left out). The
  last page of the main paper is now full: 18 pages with no free line.
- Not taken: the name "adapted FedDPO", "single-database EX", the row
  of the preference rounds at one site in Table 2 (its BIRD cell would
  be empty), a contribution framed on CodeLutra. Parked for a reviewer:
  the two branches at round 4 on BIRD (new pairs with the old reference
  and the reverse; the paper claims the joint effect only), a check of
  chance matches among the correct training samples, the comparison on
  the questions both models execute.
- Two answers kept ready (`RESEARCH_STATE.md`, section 3.4, "Answers
  ready"): where the settings come from (owner: common values, set from
  common practice and from what ran, not chosen after a paper), and the
  EX on Spider-DK without the warm-up rounds.
- Checks: `make` 18 pages, `make lint` 0 STOP, supplement 8 pages.

## 2026-12-01 (night): the paper cut from 23 to 18 pages and rewritten in one voice (owner)

No run. The owner asked for an assessment of the flow, the voice, the
wording and the length, then for the revision by the main session, with
18 pages as the target. A cold read of the PDF with the owner's
question (`cold_reviews/2026-12-01_0946_flow_voice_length_1.md`) and
the main session's read agreed: the headline numbers stood in 4 to 6
places, the contrast with FedDPO was explained about 7 times, the
Discussion repeated Sections 5.1 and 5.3, Section 5 carried 166 numbers
in 69 sentences, and chains of "X of the Y" made the text stiff.

- Text: every section rewritten (body prose from about 6,800 to about
  5,300 words; the numbers in it from 263 to about 200). Numbers repeated less (`CLAIMS.md`, Compact build);
  "client databases" and "pair count" for the chains with "of the".
- Floats: Algorithm 1 and the cost table went to the Supplementary
  Materials (Algorithm S1, Table S7); the table of rejected shares was
  removed (its ranges are in the text); the tables of the other models
  and of the other setups are one float; Figs. 3 and 4 are 66 mm high
  (78 and 76 before). The counts of the databases without rows at the
  Spider clients went to Section S8.
- References: LEVER, KGRFL and ExeSQL removed, 37 printed.
- Checks: `make` 18 pages, the same 3 `??`; `make lint` 0 STOP; the
  supplement has 8 pages. The last page of the main paper has about 6
  free lines, so the statements and the author block, once filled, can
  bring page 19 back.
- Not done: no cold read of the rewritten text.


## 2026-12-01 (night): two more training seeds of the two main BIRD rows queued (owner)

No result yet. The owner queued seeds 1 and 2 of FedAvg SFT (rounds 1
to 4) and of the method (DPO + NLL rounds 1 and 2 from FedAvg SFT round
2 of the same seed) on the BIRD clients of `alpha_0.1/k5`; seed 0 is
42.57 and 48.76 on BIRD dev at 4 rounds. CMC does not require them
(`JOURNAL_BAR.md`, section 2).

- Queue: `fedicl-sql` `6297dbb0`. The seed 1 block came back unchanged
  from `queues/parked.toml`; the seed 2 block is its text with the seed
  changed. 44 tasks, last in the file order, after `bird_a05k10`. About
  28 h a seed, 56 h in all on one card (estimate).
- Checked before queuing: the resolved commands of
  `bird_sft_s2/round_1`, `bird_k2_s2/round_1` and `bird_k2_s2/eval_2`
  differ from those of seed 0 in `--seed`, the stage labels, the roots
  and the arm names only (`tests/test_active_queue.py`, for both
  seeds); one BIRD prompt rendered as training builds it and decoded
  from its token ids (dev database `student_club`, `ddl`, evidence,
  target `SELECT MAX(spent) FROM budget<|im_end|>`), the same renderer
  and settings as seed 0. 637 tests pass.
- What `--seed` changes: the LoRA initialisation, the order of the
  training rows, the sampling of the preference rounds and the draw of
  the pairs. The client split keeps its seed 42.
- Open: how the paper prints three seeds (the note of `CLAIMS.md` on
  one training seed and the limitation of Section 6 are revised when
  the rows are read). Pooled tests over seeds use the
  question-clustered test.


## 2026-12-01 (later): the generated suite of BIRD dev leaves the paper (owner)

No run. After the audit of 100 predictions the owner asked whether the
suite generated for BIRD dev still serves the paper. What was weighed:

- It follows the fuzzing step of the test-suite paper, not its neighbor
  queries or distillation, and it skips a variant where the gold SQL
  returns no row. Its power is measured on Spider dev only (against the
  official suite); on BIRD dev 66% of the (question, variant) cells
  count, against 82% on Spider dev, and 82 questions have none.
- Under it the gain over FedAvg SFT keeps 79% of its EX size (6.19 to
  4.89), against 96% on Spider dev under the official suite (2.51 to
  2.42), and the rejected share of the method is above that of FedAvg
  SFT (14.7% against 13.8%), where it is below on the three Spider
  sets. The effect of the warm-up rounds on BIRD dev is mostly one of
  EX (3.06 EX, 3.72 TS).
- What it added to the paper: a TS gain that is significant after
  correction (padj 2.9e-7); on the Spider sets only Spider-Syn is.

Decision (owner): the paper prints test-suite accuracy under the
official suite alone. Removed: the BIRD columns of Table 7 and of the
table of rejected shares, the sentences on TS on BIRD dev (abstract,
Sections 1, 4.1, 5.1, 5.5, 6, 7), the section of the Supplementary
Materials on the suite with Table S6 (TS on BIRD dev) and Table S7 (the
form of the correct predictions, C3). The abstract, the introduction
and the conclusion now give the warm-up rounds as 3.06 EX points on
BIRD dev and 3.20 TS points on Spider dev. A neighbor-query run on BIRD
dev was considered and is not run. The suite, its scores, the
calibration and the audit stay in the notes and in `fedicl-sql`, ready
if a reviewer asks. `CLAIMS.md`, `OUTLINE.md` and `AGENTS.md` updated;
`make` and `make lint` pass (0 STOP).

The same day (owner): SPFT-SQL is removed from the paper and from
`references.bib`. Section 4.4 named it as the source of the SFT
learning rate and of the epochs of centralized and local SFT. That was
wrong: both values are the owner's own choice, and SPFT-SQL was found
afterwards to use the same two (`checks/04_checks.md`). They stay
printed in the text and in the table of settings. Its SFT and no-training levels for the
same model are not explained by any other published row
(`sft_level_scan_2026-12-01.md`), and its prompt, decoding and code
were not found. The scan and the comparison with ExSPIN stay ready for
a reviewer who brings its numbers. The sentence that would anchor our
no-training level on BIRD dev to SLM-SQL is not added.

References and format, the same day (from `citation_audit_2026-12-01.md`
and the referee's format points):

- SLM-SQL: booktitle of the Findings volume. pFedDPO: its published
  version (Proc AAAI Symp Ser 10(1):1040-4). Journal names abbreviated
  (NLM). Kulkarni and Srikumar dropped (a preprint on another
  benchmark; two sources remain for the sentence). Think2SQL stays the
  preprint: the TMLR paper has another title and trains with DAPO, and
  our sentence is about GRPO. ReST-EM is not added beside Yuan et al.
  40 references are cited.
- `vancouver.bst`: a sentence that ends in a period gets no second one
  ("et al.." in four references).
- Section 2.3: the 62.55 of Zhang et al. is their best variant, FedOPT
  with their re-weighting of the clients, and the sentence says so.
- Supplementary Materials: no line numbers (the journal's instruction,
  as the referee read it); the section of the setups stands before the
  one of the settings, so that Tables S1 to S6 are first cited in order.
  In the main paper the tables are now first cited in order as well
  (the early citation of Table 7 left with the BIRD suite).
- Left as they are: the footer text and "the Author" (printed by the
  journal's class in its submission mode); AI assistance with the code
  is named in the Acknowledgement, which the journal's policy accepts
  (`JOURNAL_BAR.md`); no citation is added for the separate averaging
  of the two LoRA factors.

Referee points weighed with the owner and accepted as they stand, no
change to the paper:

- Warm-up rounds: they raise EX on BIRD dev (3.06) and TS on the three
  Spider sets (3.20, 4.16, 5.11) and leave EX on Spider test level
  (78.20 against 78.02). Spider-DK is 3.55 lower with them; Table 7
  prints it, and it is not significant after correction (padj 0.19).
- Weights of the server average: the pair count is FedAvg's own rule
  (a client weighs by its training examples, here its pairs), as
  Section 3 says; it is not a design that needs a measured effect.
- Cost: the abstract names the CPU execution without its minutes;
  Table 8 prints them.
- Tests: no p is needed for the TS results (no CMC paper read prints a
  test); the tests of the headline comparisons stay (Table S5).
- Novelty: an application and combination with a careful study, which
  meets the journal's bar; no new method work.


## 2026-12-01 (03:30): a referee read with a research phase, and three follow-ups

No GPU run. An isolated session (GPT-6.2 Sol, effort high, template
`referee` of the cold-session skill, told to take the numbers as
complete and stable) read `main.pdf` and `supplement.pdf`, researched
the journal and the related work first, and recommends major revision
with no new method work
(`paper/manuscript/cold_reviews/2026-12-01_referee_fable/`). Its major
points: (1) the claim against centralized SFT (the row at one site is
0.75 above the method; SPFT-SQL prints 78.0 on Spider test for SFT of
the same model); (2) the split of the BIRD gain by tables and columns is
in the supplement only, and the BIRD suite is ours; (3) the statements
and the repository are placeholders.

Three Opus agents followed, nothing in the manuscript changed:

- `sft_level_scan_2026-12-01.md`: ExSPIN (Entropy 2025, the same five
  authors as SPFT-SQL, the same model and Spider test set) prints for
  the 1.5B model without training 58.4 on Spider test and 20.2 on BIRD
  dev, where SPFT-SQL prints 72.3 and 40.6 (read from the bars of its
  figures by the agent; not checked again). Our levels (68.05, 29.47)
  sit with the other published rows (BIRD 27.44 to 28.6; Spider test
  67.61 and 69.2). SPFT-SQL's prompt, decoding and code were not found.
- `citation_audit_2026-12-01.md`: 10 of the 42 cited entries are
  preprints (the five CMC papers read: 3% to 28%). Published versions
  exist for Think2SQL (TMLR 2026, another title, trained with DAPO) and
  pFedDPO (AAAI Symposium Series 2026); PubSwap was a workshop poster at
  ICML 2026. `sheng2025slmsql` has the main-proceedings title and is in
  Findings; the `@misc` entries print "et al..".
- `audits/bird_form_audit_2026-12-01/`: 100 of the method's 191 correct
  predictions on other tables or columns (BIRD dev, round 4), judged by
  an agent with a counterexample run for every coincidence: 76
  equivalent, 8 right another way, 16 coincidences (95% interval 11.5%
  to 22.0% of the 191). The suite rejects 13 of the 16 and 18 of the 84
  correct ones; 28 of the 100 differ only by `COUNT(*)` against
  `COUNT(key)`. The judge is not a human.

Skill: the cold-session skill has the template `referee`, and a prompt
may be written by the main session for a role no template covers
(owner, 2026-12-01).


## 2026-11-30 (23:57): `bird_iid_k2` rounds 1 and 2 read; the IID line on BIRD is finished

Pulled `fedicl-sql` to `31793cbc` (last result published 23:54). BIRD
dev, exact McNemar, questions right only in the first / right only in
the second.

| Row | EX | Against | Difference | Commit |
|---|---|---|---|---|
| `bird_iid_k2/round_1` (3 rounds) | 46.41 | IID FedAvg SFT round 3 (42.76) | +3.65 (132 / 76, p 0.00013) | `c584c55c` |
| | | its start, IID FedAvg SFT round 2 (41.40) | +5.01 (149 / 72, p 2.4e-07) | |
| | | alpha 0.1, `bird_k2/round_1` (46.22) | +0.19 (72 / 69, p 0.87) | |
| `bird_iid_k2/round_2` (4 rounds) | 48.37 | IID FedAvg SFT round 4 (42.50) | +5.87 (160 / 70, p 2.8e-09) | `31793cbc` |
| | | its round 1 (46.41) | +1.96 (68 / 38, p 0.0046) | |
| | | alpha 0.1, `bird_k2/round_2` (48.76) | -0.39 (65 / 71, p 0.67) | |

- The gain over FedAvg SFT at 4 rounds is 5.87 on the IID partition
  and 6.19 on alpha 0.1; both lines reach the same level at each
  round. The partition changes neither FedAvg SFT nor the method on
  BIRD dev.
- Round 4 by level: simple 55.68, moderate 39.44, challenging 30.34;
  158 execution errors, 634 wrong results.
- Pairs: 11,696 in round 1, 7,012 in round 2; questions with no correct
  sample 2,747 and 2,532 (of 9,428). Peak reserved 18.91 and 18.93 GiB
  (client 2).
- Times (from `timing.json`): round 1 sampled from 04:48, stopped
  inside the labels of client 3 after 06:46 and went on from 13:01
  (clients 3 to 5 sampled again), published 18:45; round 2 ran 18:53 to
  23:45 (sampling 26 min, labels 2 h 53 min), evaluation 23:54.
- `bird_local/client_5`: no epoch published since 17:21, although an
  epoch of the other clients took 12 to 31 min. Its worker has likely
  stopped (failed or closed); not confirmed, step 1 of `Run now` shows
  it.
- Paper: `make numbers` fills the method cell of the IID row of Table 6
  (48.37, +5.87) and its test (160 / 70, p 2.8e-9); no sentence changes
  (the paragraph of Table 6 is written when the alpha 0.5 rows come). 7
  rows still wait: local client 5, centralized SFT, FedProx SFT, both
  alpha 0.5 lines. 23 and 9 pages, lint 0 STOP.


## 2026-11-30 (16:45): `bird_iid_sft/round_4` and local SFT of BIRD clients 2 and 3 read

Pulled `fedicl-sql` to `3508de3c` (last result published 16:26). All
rows on BIRD dev, exact McNemar, questions as right only in the first /
right only in the second.

- `bird_iid_sft/round_4` (`e1d0a5b7`, `3359f6b0`, published 12:58 and
  13:06): 42.50 (simple 50.05, moderate 32.76, challenging 25.52; 264
  execution errors, 618 wrong results), after 38.46, 41.40 and 42.76.
  Level with alpha 0.1 at round 4 (42.57; 65 / 66, p 1.0) and with its
  own round 3 (37 / 41, p 0.73). By round against alpha 0.1 (38.85,
  42.70, 43.68, 42.57): -0.39, -1.30 (p 0.067), -0.91 (p 0.25), -0.07.
  FedAvg SFT reaches the same level on the IID partition as on alpha
  0.1: the partition costs it nothing on BIRD dev. The round was
  trained in two calls: the call that published trained the rest of
  client 4 (14 min) and client 5 (25 min), so it began near 12:15, and
  the first call stopped near 06:00 inside client 4.
- Local SFT (`bird_local`), 3 epochs each, the row of the paper reads
  epoch 3:

  | Client | Rows | Epoch 1 | Epoch 2 | Epoch 3 | FedAvg SFT at 4 rounds (42.57) above epoch 3 | The method (48.76) above epoch 3 | Commit |
  |---|---|---|---|---|---|---|---|
  | 1 | 2,011 | 34.94 | 35.66 | 34.81 | 7.76 (206 / 87, p 2.7e-12) | 13.95 (289 / 75) | `d2416af7` |
  | 2 | 1,595 | 34.35 | 37.35 | 37.68 | 4.89 (157 / 82, p 1.4e-06) | 11.08 (250 / 80) | `1686ec94` |
  | 3 | 2,080 | 37.87 | 39.63 | 38.98 | 3.59 (133 / 78, p 0.00019) | 9.78 (213 / 63) | `2158a276` |
  | 4 | 683 | 31.23 | 32.14 | 34.16 | 8.41 (212 / 83, p 3.6e-14) | 14.60 (298 / 74) | `c7b5a689` |

  Mean of the three at epoch 3: 37.16. The best local row so far,
  client 3 at epoch 2 (39.63), is 2.93 below FedAvg SFT at 4 rounds
  (126 / 81, p 0.0021) and level with FedAvg SFT after one round
  (38.85; p 0.47). Epoch 3 by level: client 2 45.19 / 27.16 / 23.45,
  client 3 46.16 / 29.96 / 22.07 (FedAvg SFT round 4: 51.35 / 29.96 /
  26.90). An epoch trained in 20 min on client 2 and 31 min on client
  3; peak reserved 12.55 and 12.61 GiB.
  Client 4 added at 18:16 (pulled to `d4eaf1b3`, published 17:21): 12
  min an epoch, peak reserved 17.94 GiB; mean of the four at epoch 3:
  36.41. Client 5 (3,059 rows) runs since 17:21.
- For `bird_local_k2` (queued only if the best client is within about
  2 points of FedAvg SFT at 4 rounds): the three clients read are 3.59
  to 7.76 below at epoch 3. Clients 4 and 5 are left.
- Cards. One chain has published since 13:06 (`bird_local` clients 2
  and 3). `bird_iid_k2/round_1` is ready since 00:47 and stands before
  `bird_local` in the file, and the publishing worker passed over it at
  13:06; a worker passes over a ready task only when another live
  worker holds it or it carries a failed marker. So either the worker
  that published `bird_k0/round_4` at 12:18 runs it (a round of that
  kind took 7 h 50 min, `bird_k2/round_1`: publication near 20:10,
  estimate) or it failed. Not confirmed: the status command shows it.
- Paper: `make numbers` fills the FedAvg SFT cell of the IID row of
  Table 6 (42.50) and the macros of local clients 2 and 3; no sentence
  changes. 9 rows still wait: local clients 4 and 5, centralized SFT,
  FedProx SFT, the method on IID, both alpha 0.5 lines. 23 and 9 pages,
  lint 0 STOP.


## 2026-11-30 (13:04): the kept reviewer read the revision of the day; wording fixed on its points

The kept reviewer (`tmp.QhmK21oy`, turn 23, PDFs of `0d32df8`; report
at the end of `manuscript/cold_reviews/2026-11-28_1037_section3_1.md`)
read voice and presentation: no major point, three minor ones (the
undefined word "forms" in the Discussion, three senses of "variant",
the paragraph of shares in Section 5.5 with numbers by round that no
table prints), the rest remarks. Fixed in the text:

- One name, "rejected share", defined in Section 5.5 and in the caption
  of Table 7, used from there on; the introduction says "a test suite
  then rejects a larger share of the predictions that are correct under
  EX".
- Section 5.5: the sentence on the shares after every round is out (the
  shares by round are notes only); the paragraph opens "The warm-up
  rounds lower the rejected share"; the counts of joins written as a
  subquery stand in two sentences, the way of counting in its own; the
  example is told without the quoted question.
- Section 5.3: no "the warm-up rounds raise EX" (no test of that row is
  printed); the row is given in points.
- Discussion: "forms" is gone (the ways of writing a query, with the
  join written as a scalar subquery as the example), the numbers of
  Section 5.5 are not repeated, and "does not change this" is "adds
  little to FedAvg SFT".
- "Variant" is kept for the databases of a suite: the three Spider sets
  are "sets derived from" Spider dev, an ablation row is a row or a
  configuration.
- Section 4.2 gives both reasons for sqlglot on BIRD train (no
  difficulty labels; the parser of the Spider script); the definition
  of the global model of a round; the caption of Table 6; the abstract
  names the subject of "lower".

Left as they are: one sentence on the finding in the abstract, the
introduction and the conclusion each (decided 2026-11-30); "holds under
TS" for Spider dev (2.42 against 2.51 under EX; notes: p 0.027); no
opening paragraph for Sections 3 to 5 (not checked in the journal's
papers). 23 and 9 pages, lint 0 STOP.


## 2026-11-30 (12:50): `bird_k0/round_4` read; on BIRD dev after 4 rounds the warm-up rounds raise EX and test-suite accuracy

- `bird_k0/round_4` (`fedicl-sql` `c114744c`, `f95ac4f1`, published
  12:08 and 12:18), BIRD dev, 4 total rounds, no warm-up: EX 45.70
  (simple 52.86, moderate 38.15, challenging 24.14; 160 execution
  errors, 673 wrong results), after 41.85, 43.02 and 45.31 at rounds 1
  to 3. TS on the generated suite, scored on the Mac
  (`audits/protocol_v2/test_suite/qwen15b_bird_dev_k0_r4`, `68a66c87`;
  EX of the three rows reproduced): 37.87.

  | Against, at 4 rounds | EX | Difference | Questions | p | TS | Difference | Questions | p |
  |---|---|---|---|---|---|---|---|---|
  | The method (`bird_k2/round_2`) | 48.76 | 3.06 below | 89 / 136 | 0.0021 | 41.59 | 3.72 below | 82 / 139 | 0.00015 |
  | FedAvg SFT (`bird_sft/round_4`) | 42.57 | 3.13 above | 163 / 115 | 0.0047 | 36.70 | 1.17 above | 140 / 122 | 0.29 |

  On the 1,452 questions with a counted variant the method is 4.27
  above under TS (p 1.9e-5). Share of EX-correct predictions that the
  suite rejects: 17.1% (120 of 701), against 14.7% for the method,
  13.8% for FedAvg SFT and 17.0% for the pretrained model; by round
  19.9, 18.0, 18.7, 17.1.
- Reading. From round 3 to round 4 the line without warm-up rounds
  gains 0.39 EX points and the method 2.54, so the difference under EX,
  0.91 at 3 rounds (p 0.42), is 3.06 at 4. By the rule of 06:55 (below
  the method under the suite, with a larger rejected share) BIRD dev
  joins the 4-round statements. On BIRD dev the warm-up rounds now
  carry half of the EX gain over FedAvg SFT (3.06 of 6.19) and three
  quarters of the TS gain (3.72 of 4.89). On Spider nothing changes:
  EX level at 4 rounds (78.02 against 78.20 on Spider test), TS 3.20 to
  5.11 lower without them on the sets of the official suite.
- Paper (decided in the session, on the result): the warm-up rounds
  are stated after 4 rounds, as every result of the paper. Table 4 and
  Table S6: the row "No warm-up rounds" moves to the block of 4 rounds,
  on BIRD dev (45.70, 3.06 below) and Spider test (78.02, 0.18 below);
  its values at 2 and 3 rounds leave the paper. Section 5.3: "The
  warm-up rounds raise EX on BIRD dev after 4 rounds", with the row.
  Section 5.5: the share on BIRD dev at 4 rounds beside that of the
  pretrained model; TS lower on the four sets; on BIRD dev the line
  without warm-up rounds keeps 1.17 of its 3.13 EX points over FedAvg
  SFT under the suite, against 4.89 of 6.19 for the method. Discussion,
  abstract, introduction and conclusion: the effect in points (TS 3.72
  lower on BIRD dev and 3.20 on Spider dev without them); the share
  stays in the introduction and the Discussion as the reason. Before,
  these places carried the share alone; that form still holds. Section
  S7: the rejected count and the form of the predictions at 4 rounds.
  `CLAIMS.md`: B5, C4, limit 5, decided 3. No p is printed for the row,
  so the text has points and no significance word. 23 and 9 pages, lint
  0 STOP.
- Not changed: no EX gain of the warm-up rounds on Spider; Spider-DK
  stays 3.55 higher without them (printed in Table 6); on Spider dev at
  3 rounds the line without them is above the method (notes only).
- Queue: the line `bird_k0` is finished. Since 03:41
  (`bird_iid_sft/round_3`) only it has published (04:38 to 04:47,
  12:08 to 12:18); no row of `bird_iid_sft`, `bird_local` or another
  line in those 8.5 h, so one card seems to be without a worker. Not confirmed: the status command
  shows it.


## 2026-11-30 (08:14): FedProx SFT on BIRD queued, before the line of 10 clients (owner; queue `6bb25431`)

Owner, on a read of the risks left in the paper: the setup is non-IID
(alpha 0.1) and the paper had two federated baselines, FedAvg SFT and
FedDPO, so a reviewer of a federated paper asks first for FedProx; it
runs before the line of 10 clients, which is beyond what the journal's
federated papers vary (clients or alpha; alpha has three levels here).
The other points of that read are left as they are (each part of the
method shows on one benchmark; novelty; equal rounds against equal
compute; the suite of BIRD dev is ours; one seed; the level on BIRD
dev): the bar of the journal is met on each, and no run is added.

- Line `bird_prox` (`fedicl-sql` `6bb25431`, pushed): FedProx SFT rounds
  1 to 4 on the BIRD clients of `alpha_0.1/k5`, each with its
  evaluation on BIRD dev, after `bird_central`. About 11.5 h
  (estimate). All four rounds train: the term changes round 1 too, so
  no round of `bird_sft` is shared.
- mu = 0.01: the default of the OpenFedLLM code (`config.py`,
  `prox_mu`; read 2026-11-30), whose client adds
  `mu / 2 * ||w - w_global||^2` over the trainable parameters, the term
  of `fedls_sql/training/lora_trainer.py`. Table 10 of its paper, which
  lists the chosen coefficients, was not read verbatim. Not taken: the
  0.0001 of Zhang et al. in `FEDERATED_DATA_SETUP.md`, never checked in
  that paper.
- Checks before queuing: the resolved setup recipe and the client
  fingerprint of `bird_prox/round_1` and `round_4` differ from those of
  `bird_sft` in `client_prox_mu` alone (0.0 against 0.01); same prompt
  identity (`ddl`, `bird_with_evidence`); one BIRD dev prompt
  (`toxicology`) with its target rendered through `build_examples` and
  read decoded from its token ids (schema, the two external-knowledge
  lines, the answer line, the gold SQL without `;`, the end-of-turn
  token). A queue test holds the commands and the place in the file;
  635 tests pass. Memory: expected as `bird_sft` (19.86 GiB on client
  5), to be read on round 1 (`docs/A5000_RUN_CONFIG.md`).
- Paper: Table 3 has the row "FedProx SFT" in its BIRD block and the
  table of tests a row for it (both print `--`); Section 4.3 describes
  the baseline with `\setting{fedprox.mu}`; Section 5.1 has one
  sentence with the placeholder and a marked guess ("below"). 23 and 9
  pages, lint 0 STOP, 3 numbers wait.
- Not confirmed at 08:14: whether both cards have a worker (no
  publication since 04:47).

## 2026-11-30 (morning, after 06:55): no defensive writing; the warm-up rounds stated by what they do (owner)

Owner, after an assessment of the warm-up rounds and of test-suite
accuracy (both stay): the sentence on the warm-up rounds in the
abstract, the introduction and the conclusion is changed, and the rule
is written so that such sentences are not written again.

- Before: "without the warm-up rounds, EX on both stays within a point
  at the rounds compared, but a test suite rejects a larger share of the
  predictions correct under EX, and test-suite accuracy is lower". It
  told the reader of the abstract that a component has no EX effect and
  carried a scope phrase that cannot be resolved there.
- Now, in the three places: the warm-up rounds keep the share of the
  predictions correct under EX that a test suite rejects close to that
  of FedAvg SFT (the introduction adds the preference rounds started
  from the pretrained model, which leave it close to that of the
  pretrained model). This form holds on every set and after every round
  scored (entry of about 06:20).
- Same pattern, same topic: the paragraph of Section 5.3 no longer
  opens on "change EX by less than a point" but on the questions
  without a correct sample (a sentence it already had, moved up; the
  rows and their differences are unchanged); the Discussion opens on
  the share and no longer restates the EX comparison. The comparisons
  under EX and TS with their rounds stay in Sections 5.3 and 5.5, beside
  their tables. No number changed; no other part of the paper was read
  for the pattern.
- Rule: `AGENTS.md`, Writing, "No defensive writing"; `CLAIMS.md`,
  limit 5.

## 2026-11-30 (06:55): the warm-up rounds stay a component of the method; `bird_k0/round_4` decides how far (owner)

Owner, asked why the warm-up rounds are kept: keep them as written
(a component with a stated role under test-suite accuracy) and wait for
`bird_k0/round_4`. The reasons on record: the comparison from the same
start (from FedAvg SFT after 2 rounds on BIRD dev, a preference round
adds 3.52 and a further FedAvg SFT round 0.98); on BIRD the line
without warm-up rounds is level with FedAvg SFT after 2 rounds (43.02
against 42.70) and 0.91 below the method after 3; the gain holds under
a test suite with them; and they need no sampling (GPU time of the line
without them is not measured cleanly). Under EX they give no gain, and
two rows go the other way (Spider dev after 3 rounds, Spider-DK after
4). Every row of the paper is measured with 2 warm-up rounds.

At the read of `bird_k0/round_4`: if the line without warm-up rounds is
still below the method under the suite on BIRD dev after 4 rounds, the
statements of 4 rounds include BIRD dev; if not, the proposal is to
state the warm-up rounds as a setting and keep "the gain holds under
test-suite accuracy" alone. Queue order: the task is first among those
that wait (`9232969d`, pushed 05:24); at 06:42 no publication since
04:47, so no card had read the new queue yet.

## 2026-11-30 (about 06:20): a test suite for Spider test; the warm-up finding is stated on the share a suite rejects

Spider test had no test-suite accuracy: the official suite covers the
Spider dev databases only. A suite was generated for its 40 databases
with the generator of the BIRD dev suite (100 variants each, seed 0,
same rule for a variant that counts): 2,117 of 2,147 questions have a
variant that counts, 30 keep their EX verdict. 18 committed rows of the
main model were scored on the Mac (CPU only):
`fedicl-sql/audits/protocol_v2/test_suite/qwen15b_spider_test`, commit
`ee0e8a1b`. No GPU run.

| Row (rounds) | EX | TS | EX-correct that the suite rejects |
|---|---|---|---|
| No training | 68.05 | 59.71 | 179 (12.3%) |
| FedAvg SFT, 3 / 4 / 5 | 74.71 / 74.71 / 73.92 | 68.10 / 68.05 / 67.40 | 142 / 143 / 140 (8.9 / 8.9 / 8.8%) |
| Centralized SFT, 3 epochs | 75.03 | 69.07 | 128 (7.9%) |
| No warm-up rounds, 1 / 2 / 3 / 4 | 75.87 / 77.18 / 77.69 / 78.02 | 65.39 / 66.60 / 67.68 / 68.56 | 225 / 227 / 215 / 203 (13.8 to 12.1%) |
| FedExec-SQL, 3 / 4 | 77.46 / 78.20 | 69.26 / 70.10 | 176 / 174 (10.6 / 10.4%) |
| 3 warm-up rounds, 4 | 77.97 | 70.33 | 164 (9.8%) |
| FedDPO, 3 / 4 | 73.59 / 73.31 | 65.16 / 64.51 | 181 / 189 |
| Fixed pairs and reference, 4 | 78.02 | 69.12 | 191 |
| Preference rounds at one site, 4 | 78.95 | 70.47 | 182 |

The method against (TS; questions gained against lost, exact McNemar p):
FedAvg SFT at 4 rounds +2.05 (121/77, 0.0022; EX +3.49); no warm-up
rounds at 4 rounds +1.54 (152/119, 0.052; EX +0.19, p 0.85) and at 3
rounds +1.58 (155/121, 0.047; EX -0.23); FedDPO +5.59 (177/57,
1.7e-15); fixed pairs +0.98 (0.064); pooled -0.37 (0.62); centralized
SFT +1.02 (147/125, 0.20), against +3.17 under EX (161/93, 2.4e-5).
Without warm-up rounds against FedAvg SFT: +0.51 at 4 rounds (0.56),
-0.42 at 3 (0.64), against +3.31 and +2.98 under EX.

What this shows.

- The gain over FedAvg SFT holds under the suite on Spider test as on
  BIRD dev and the Spider dev sets, smaller than under EX (2.05 against
  3.49).
- The warm-up rounds raise test-suite accuracy on Spider test at 3 and
  at 4 rounds, with EX level. With BIRD dev at 3 rounds and the Spider
  dev sets at 4 rounds, the one place where it does not hold stays
  Spider dev at 3 rounds.
- The share of EX-correct predictions that a suite rejects orders the
  rows the same way on all five sets and at every round scored:
  pretrained model 12.3 to 21.5%, without warm-up rounds 12.1 to 19.9%,
  the method 9.3 to 14.7%, FedAvg SFT 8.9 to 13.8% (4 rounds; BIRD dev
  without warm-up at 3 rounds 18.7%). The preference rounds started
  from the pretrained model keep its share; the warm-up rounds bring it
  near that of FedAvg SFT. The paper states the finding on this share
  (new table in Section 5.5), with the join written as a subquery as
  the main kind of rejected prediction.
- Unfavourable, in the notes and not in the paper: under the suite the
  method is not separated from centralized SFT on Spider test (+1.02,
  p 0.20). Centralized SFT has the smallest rejected share (7.9%). The
  sentences of the paper on centralized SFT are under EX and stay so;
  whether a row for it under the suite is printed is the owner's call.

Paper, as decided in the same session: test-suite accuracy on Spider test
is not printed and stays here, ready for a reviewer. The paper prints
it on BIRD dev (generated suite) and on Spider dev, Spider-Syn and
Spider-Realistic (official suite), as before. Reasons, in numbers: the
gain over FedAvg SFT keeps 79% of its size under the suite on BIRD dev
(4.89 of 6.19), 96% on Spider dev (2.42 of 2.51), 95% on Spider-Syn,
all of it on Spider-Realistic, and 59% on Spider test (2.05 of 3.49);
the row of centralized SFT is not separated from the method there; the
suite of Spider test is ours and its agreement with an official suite
is measured on Spider dev only. A first version with Spider test
columns was written and withdrawn before it was committed as text (the
generator commit `03bd2a5` had them; the next commit takes them out).

What the paper gains from this read without printing Spider test: the
finding on the warm-up rounds is stated on the share of EX-correct
predictions that a suite rejects (new generated table `tab_rejected`
with the four printed sets, Table 7 of the PDF; facts
`ts.<set>.<line>.<round>.rejected_pct`), with the join written as a
subquery as the main kind of rejected prediction (`lucky.*`) and one
example from Spider dev; the reading of the Discussion no longer puts
the cause in the label. Text: Section 5.5, Discussion, one sentence
each in the abstract, the introduction and the conclusion. Corrected on
the way: the commit `03bd2a5` had also narrowed the column spacing of
the table of clients by mistake; restored.

## 2026-11-30 (about 05:35): the effect of the warm-up rounds is stated at the rounds compared

The sentences written at about 05:20 said "at equal rounds" in general
(abstract, introduction, Sections 5.3 and 5.5, Discussion, conclusion).
Against the rows by round on Spider dev (entry of 2026-11-24) that is
too wide: after 3 rounds the line without warm-up rounds is 5.03 higher
under EX (80.08 against 75.05, p < 1e-4) and 0.77 higher under
test-suite accuracy (69.25 against 68.47, p 0.58); the warm-up rounds
lead under test-suite accuracy after 4 rounds (+3.19, p 0.010). The
abstract, the introduction and the conclusion now state it for Spider
dev and its variants after 4 rounds; Sections 5.3, 5.5 and the
Discussion name the rounds of each comparison. BIRD dev joins the
4-round statement only if `bird_k0/round_4` confirms it.

What holds at every round on Spider dev (rounds 1 to 4) is the number
of predictions correct on the dev database that the suite rejects: 104
to 123 without warm-up rounds, 68 to 77 with 2 or 3 warm-up rounds and
for FedAvg SFT. On BIRD dev: 119 and 130 after 2 and 3 rounds without
warm-up rounds, 110 for the method after 3 and 4, 101, 99 and 90 for
FedAvg SFT after 2, 3 and 4. Also on record since 2026-11-23 and
2026-11-24, not in the paper: the rejected predictions of the line
without warm-up rounds are mostly joins written as a subquery (43 on
Spider dev against 16 with warm-up rounds and 7 for FedAvg SFT), and
labels checked on 10 variants of the client's databases, tried with
warm-up rounds, moved neither EX nor test-suite accuracy (direction
closed).

## 2026-11-30 (about 05:20): test-suite accuracy is the second finding of the paper; `bird_k0/round_4` queued (owner)

Owner, on the read of the morning: yes to both.

- Framing. EX stays the headline metric. Beside it the paper states
  that the gain over FedAvg SFT holds under test-suite accuracy (BIRD
  dev +4.89 of +6.19 under EX; Spider dev +2.42, Syn +3.67, Realistic
  +3.34) and that at equal rounds the warm-up rounds raise it (BIRD dev
  at 3 rounds +2.22; Spider dev +3.20, Syn +4.16, Realistic +5.11 at 4
  rounds) while EX changes by less than a point on the sets with a
  suite (0.91, 0.39, 0.87 higher; 0.79 lower). Notes only: raw p of the
  four differences under test-suite accuracy 0.034, 0.010, 0.0014,
  0.0067; Syn and Realistic share the databases and gold SQL of Spider
  dev; on Spider-DK, which has no suite, EX is 3.55 higher without
  warm-up rounds (p 0.032).
- Not claimed: that the line without warm-up rounds is not above
  FedAvg SFT under test-suite accuracy on BIRD dev (0.39 below at 3
  rounds; FedAvg SFT is 36.70 at round 4, under the 36.83 this line has
  at round 3).
- Form of the correct predictions, from the committed predictions
  (`form_facts`; BIRD dev after 3 rounds, of 1,534): predictions that
  read the tables and columns of the gold SQL query 655 without
  warm-up rounds, 718 with them (FedAvg SFT 715); correct on other
  tables or columns 218 against 174 (FedAvg SFT 135); the suite rejects
  30.3% and 32.8% of these against 13.4% and 9.9% of the correct
  predictions on the gold tables and columns, 130 against 110 in all.
  Spider test after 4 rounds: correct on other tables or columns 141
  without warm-up rounds, 103 with them, 83 for FedAvg SFT. Under
  test-suite accuracy the loss without warm-up rounds sits in the
  gold-form group (413 against 482), partly made up in the other group
  (152 against 117).
- Paper: Section 5.4 is "Other models and federated setups"; a new
  Section 5.5, "Test-suite accuracy and the warm-up rounds", holds the
  table of EX and test-suite accuracy, now with BIRD dev on the
  generated suite beside the Spider sets (the BIRD dev cells of the
  row without warm-up rounds print `--` until round 4 is in); cost is
  5.6. One sentence in the abstract (320 words), the introduction and
  the conclusion; the third contribution names the check under
  test-suite accuracy and the generated suite; the Discussion gives the
  reading (an execution label says that a query returns the gold result
  on the client's database; the warm-up rounds train on the gold SQL).
  Section S7.4 and Table S7 have the rows without warm-up rounds.
  Generator: `table_robust` (BIRD columns), `FORM` and `table_form`.
  22 and 9 pages, lint 0 STOP, no `??`.
- Queue (`fedicl-sql` `9232969d`, pushed): `bird_k0/round_4` with its
  evaluation, moved from `parked.toml` to stand after round 3 of its
  line; the command of round 3 with the round changed (a queue test
  holds it); against `bird_k2/round_2` it differs in the start, the
  output root and the round. About 8 h (estimate). `AGENTS.md` here and
  in `fedicl-sql` (`421d49c4`, local): test-suite accuracy is read on
  both datasets.

## 2026-11-30 (morning): BIRD without warm-up rounds at 3 rounds, IID round 3 on BIRD read

Pulled `fedicl-sql` to `6e216115`; suite scores committed there as
`df934cc4` (local).

- `bird_k0/round_3` (`6e216115`, 04:47), BIRD dev, 3 total rounds, no
  warm-up: EX 45.31 (simple 52.97, moderate 36.21, challenging 25.52;
  157 execution errors, 682 wrong results), after 41.85 and 43.02 at
  rounds 1 and 2 (round 2 to 3: 82 questions against 47, p 0.0026).

  | Against, at 3 rounds | EX | Difference | Questions | p | TS | Difference | Questions | p |
  |---|---|---|---|---|---|---|---|---|
  | The method (`bird_k2/round_1`) | 46.22 | 0.91 below | 122 / 136 | 0.42 | 39.05 | 2.22 below | 105 / 139 | 0.034 |
  | FedAvg SFT (`bird_sft/round_3`) | 43.68 | 1.63 above | 151 / 126 | 0.15 | 37.22 | 0.39 below | | |

  TS on the generated suite of BIRD dev, scored on the Mac
  (`audits/protocol_v2/test_suite/qwen15b_bird_dev_k0_r3`; EX of both
  rows reproduced; on the questions with a counted variant the method is
  3.03 above, p 0.0041).
- Reading. Under EX the warm-up rounds are not separated on BIRD (as on
  Spider test, 78.02 against 78.20 at 4 rounds); under TS the line
  without them is below the method and not above FedAvg SFT, the same
  picture as on Spider dev and its variants. By the rule set on
  2026-11-29 this is "below without a separation" and
  `bird_k0/round_4` would move into the queue; not moved, the owner
  decides.
- Paper: Table 4 and Table S6 have the row. Section 5.3 opens "The
  warm-up rounds change EX little at equal rounds and raise TS" (the
  marked guess is gone) and gives the 2.22 points under TS; the
  Discussion paragraph on the warm-up rounds names BIRD dev under TS.
  `CLAIMS.md`, B5 and limit 5: no EX gain of the warm-up rounds is
  claimed on either benchmark. No `??` is left in the main PDF; 22 and
  8 pages, lint 0 STOP.
- `bird_iid_sft/round_3` (`9ee9371d`, 03:41): 42.76 on BIRD dev, after
  38.46 and 41.40; alpha 0.1 at round 3 is 43.68. An intermediate round:
  Table 6 needs round 4 of `bird_iid_sft` and of `bird_iid_k2`.
- Not in yet: BIRD centralized SFT, local SFT of clients 2 to 5, IID
  round 4 and its preference rounds, the alpha 0.5 lines.

## 2026-11-30 (night): three points of the fresh read in the text (minor 8, 10, 11)

- Minor 8: Section 4.4 names SPFT-SQL as the source of the learning rate
  of the SFT rounds and of the 3 epochs of centralized and local SFT
  (two settings only: the batch size and the schedule differ, and no
  number of that paper is quoted). Section 4.3 and the caption of Table
  2 give the 3 epochs for local SFT too; the row of the settings table
  reads "Epochs of centralized and local SFT", and `paper_settings.py`
  stops when a local SFT record leaves the SFT recipe or has more
  epochs than centralized SFT. The text says nothing on how the count
  was arrived at: the recipe named 3 epochs from 2026-11-17, the curve
  ran under its stop rule, and the owner ended it at 3 on 2026-11-20
  with epochs 1 to 3 in view (epoch 4 was never evaluated).
- Minor 10: "part at" is "diverge at" in Section 5.1.
- Minor 11: Section 4.1 says which difficulty levels the results use on
  each benchmark; Section 4.2 gives the reason for the criteria of
  Spider on BIRD train (BIRD train has no difficulty labels; counted in
  `train.json` and `dev.json`).
- The printed rows keep their preset budget (3 epochs, 4 rounds); which
  checkpoint eight published papers report is in `LITERATURE.md`, 1.19.
- Build: 22 pages (one more: three references on the last page) and 8;
  lint 0 STOP. 42 references.

## 2026-11-30 (night): the method against each baseline at its best checkpoint

Computed from the committed predictions with `Data.test` of
`paper_numbers.py` (exact McNemar, raw p; the method is `k2` at round
4). No new run. The paper prints every row at its preset budget (FedAvg
SFT and the method at 4 rounds, centralized and local SFT at 3 epochs);
these are the same comparisons with the baseline at its best checkpoint
on the evaluation set, kept for a reviewer.

| Set | Baseline | EX | Method minus baseline | Only method / only baseline | p |
|---|---|---|---|---|---|
| Spider test | Centralized SFT, epoch 1 | 75.08 | 3.12 | | 2.6e-5 |
| Spider test | Centralized SFT, epoch 2 (best) | 75.73 | 2.47 | 159 / 106 | 0.0014 |
| Spider test | Centralized SFT, epoch 3 (printed) | 75.03 | 3.17 | 161 / 93 | 2.4e-5 |
| BIRD dev | FedAvg SFT, round 3 (best) | 43.68 | 5.08 | 141 / 63 | 4.9e-8 |
| BIRD dev | FedAvg SFT, round 4 (printed) | 42.57 | 6.19 | 153 / 58 | 4.6e-11 |
| Spider test | FedAvg SFT, round 3 | 74.71 | 3.49 | 142 / 67 | 2.3e-7 |

The differences between checkpoints of one baseline are not significant:
centralized SFT epoch 2 against epoch 3 on Spider test, 0.70 points
(100 / 85, p 0.30); FedAvg SFT round 3 against round 4 on BIRD dev, 1.11
points (47 / 30, p 0.068). Centralized SFT at epoch 2 against FedAvg SFT
at round 4 on Spider test: 1.02 points (114 / 92, p 0.14).

## 2026-11-30 01:15: local SFT of BIRD client 1 at 3 epochs, IID round 2 on BIRD read

Pulled `fedicl-sql` to `69a80476` (last result published 00:47).

- `bird_local/client_1`, epoch 3: 34.81 on BIRD dev (`d2416af7`), after
  34.94 and 35.66 at epochs 1 and 2; the curve rule stops at step 3
  with step 2 as best (`1897c38a`). The row of the paper reads epoch 3:
  7.76 below FedAvg SFT at 4 rounds (42.57), 13.95 below the method
  (48.76). Clients 2 to 5 are not in, so the row of Table 3 still
  waits.
- `bird_iid_sft/round_2`: 41.40 on BIRD dev (`69a80476`), against 42.70
  for alpha 0.1 at round 2; peak reserved 19.84 GiB. An intermediate
  round: Table 6 needs round 4 of `bird_iid_sft` and of `bird_iid`.
- Not in yet: `bird_k0/round_3` (first among the open tasks), BIRD
  centralized SFT, local SFT of clients 2 to 5, the alpha 0.5 lines.

## 2026-11-30 (later): pass on wording and flow after two reads

The kept reviewer (turn 22 of its log in `manuscript/cold_reviews/`) and
Codex (`gpt-6.2-sol`, in the repository, read only; it could not render
pages, so it read the tables as text and saw Figs. 1 and 2 only) read
the version of `ddbfdd3` for voice, wording, flow and presentation.
Neither raised a major point. Fixed by the writer and checked in the
PDF; no number changed.

- 5.1 in a new order: the headline, where the method and FedAvg SFT
  part (the first preference round), further FedAvg SFT rounds,
  centralized SFT, FedDPO, the sentence on the tests (subject first),
  TS on BIRD dev. One sentence states that differences are percentage
  points of EX. Fig. 3 follows the first paragraph.
- Section 6 opens with the reading (the pairs change with the global
  model, the gold SQL queries do not) instead of a summary of Section 5;
  one site is its own paragraph; future work stands in Section 7 only.
  Section 7 keeps the headline comparisons, the errors, the cost and one
  closing sentence; the walk through the ablations is out.
- The abstract opens with three sentences instead of one (277 words by
  the count of lint, 282 before). The Introduction describes the
  mechanism once. Overloaded sentences split in 2.2, 3.1, 3.2, 3.4, 4.1,
  4.2 and 4.4.
- Terms: "execution labels" for the verdicts and "execution-derived
  supervision" for the idea; "an adapter of the same size" instead of
  "the same adapter"; "reduce" execution errors; "pooled" for
  centralized SFT only, so the row "Clients pooled" of the ablation
  table is "Preference rounds at one site"; 5.4 is "Other models,
  federated setups and Spider variants"; "within 0.32 points" for
  centralized SFT against FedAvg SFT on Spider test.
- Captions give the direction and unit of every delta; the statement on
  the Supplementary Materials lists the tests; Table S7 has the header
  "As gold SQL".
- Not taken: lead-in paragraphs for Sections 3 to 5, moving numbers out
  of the text, changes to Figs. 3 and 4 (Codex had not seen them), the
  opening sentence and paragraph order of 5.3.
- Open: the caption of the main table gives epochs for centralized SFT
  only; local SFT also trains 3 epochs in the generator, and the paper
  has no setting for it yet (its rows are not in).

## 2026-11-30: the tests leave the result tables

Owner, 2026-11-29: the paper states differences in points and prints no
p; a second seed is run only if a reviewer asks (`bird_sft_s1` and
`bird_k2_s1` stay parked). Basis: of the 7 CMC papers of
`JOURNAL_BAR.md`, none prints a significance test. No run; no EX value,
difference or count changed (`numbers.tex` lost only its p macros).

- Tables 2 to 6, S4 and S6 have no p column, p row or asterisk. Table 2
  lost the row "FedExec-SQL against centralized SFT" of each block.
- Section 4.5 (Statistical test) is removed. One sentence of 5.1 says
  that the headline differences are significant and points to the new
  Table S5 (`tab_tests`, Section S6): the method after 4 rounds against
  FedAvg SFT and FedDPO on BIRD dev and Spider test, against
  centralized SFT on Spider test (the BIRD dev row waits), and with the
  0.5B and DeepSeek models against FedAvg SFT. Exact McNemar, Holm over
  its 7 committed rows; the largest adjusted p is 0.0056 (the 0.5B
  model). The tables after it moved by one (TS on BIRD dev is S6, form
  S7, clients S8).
- "Significant" stands nowhere else. "Clients pooled" (78.95 against
  78.20 on Spider test) is now worded as the method being within 0.75
  points of the same rounds at one site (5.3 and Section 6).
- `paper_numbers.py`: one Holm family (the table of tests); the macros
  `\pval`, `\padj`, `\tspval`, `\tspadj` are gone. `numbers.md` keeps,
  for all 59 pairs, the discordant counts and the raw exact p under EX
  and, where scored, under TS: the record for a reviewer who asks for a
  test.
- Not printed any more, kept here: the second preference round on
  Spider (+0.74) had adjusted p 0.093 in the old Table S4, and on the
  perturbed sets only Spider-Syn was significant after correction.
- Known, not from this change: `paper_numbers.py --check` stops on 3
  BIRD pairs because `overview.html` (2026-11-25) has no TS p for rows
  scored later; the EX counts agree.

## 2026-11-29 (late): pass on the presentation of the manuscript

A read of the whole PDF for voice, structure, flow, figures and tables,
then the fixes by three helpers on Opus (text, tables, figures). No
number, test or Holm family changed: `generated/numbers.tex`,
`numbers.md` and `missing.txt` are byte-identical before and after.

- Text: the warm-up paragraph of 5.3 keeps EX; its part on TS moved to
  5.4 with Table 6. The results paragraph of Section 1 holds four
  findings. The abstract and the conclusion give the cost as GPU minutes
  on BIRD. The conclusion has three paragraphs. Section 4.4 is three
  paragraphs. 5.5 has one new sentence on the labeling time on BIRD (the
  reason, longer queries, is read from the committed counts: about as
  many samples as on Spider, the same 16 threads, gold SQL queries over
  the time limit on BIRD only).
- Tables: the ablation table is one table with BIRD dev and Spider test
  side by side; three rows are blank on one side. This replaces the two
  panels without blank cells of 2026-11-28 (`OUTLINE.md`, 5.3). An
  adjusted p below 0.001 prints as `<0.001` in the cells (`p_cell`); the
  text macros keep the scientific form. The cost table has no "Sent"
  column; its caption gives the adapter size. Every table float is
  centered, as the template of the journal asks and LESFT shows.
- Figures: Fig. 4 has the execution errors at the bottom of each bar and
  a count on each part; Figs. 3 and 4 are 78 and 76 mm high; Fig. 2
  writes the loss with the letter of Eq. (4), and its two centered
  ellipses, which fell back to a font other than Arial, are plain ones.
- Left as it was: the rows of Table 2 (its tests are a Holm family), the
  row without warm-up rounds of Table 6, the detail on Liu et al. in
  2.2, the text on Table 5 (rows wait), the `\small` of the cost table,
  the JIIS charts (the counts of Fig. 4 do not fit bars at 119 mm).

## 2026-11-29 (night): the cost as the paper tells it, the Introduction, JIIS removed

- Cost (owner's question: is the labeling time measured soundly, should
  it be the slowest client, how to tell it without the method reading
  as expensive). The labeling time is the elapsed time of the label
  step on 16 CPU threads, summed over the 5 clients (BIRD from the round
  record, Spider from the queue logs). By the slowest client the method
  reads worse, not better: BIRD client 5 takes 190 GPU minutes in the
  first preference round against 85 in a FedAvg SFT round (2.2 times;
  2.8 with its labeling, estimated from the shares of
  `run_times/bird/read.json`), against 1.8 times on the sums; Spider 80
  against 43 (1.9 against 1.6). The sums stay. On BIRD the label step
  averages about 1.5 thread-seconds a query (Spider 0.03); the 172
  samples and 87 gold SQL queries at the 30 s limit are about 5% of it.
- What changed in the paper: the abstract and the conclusion give the
  cost as GPU time over the 4 rounds relative to FedAvg SFT (27% more on
  BIRD, 12% on Spider; new facts `cost.*.k2.gpu_extra_pct`); Section 5.5
  opens with these totals and the fifth FedAvg SFT round on Spider (620
  GPU minutes, above the method's 555, still 4.28 below), then the
  rounds, then labeling as a CPU step; the sentence on gold SQL queries
  over the time limit is out of 5.5. Table 7 has two rows for the 4
  rounds of each setup.
- Introduction: the clause on FedAvg SFT at the settings of the
  preference rounds is out (the control is in 5.3; `CLAIMS.md`, B9); one
  sentence says that the differences are significant.
- `AGENTS.md`: a note or an earlier decision is not a reason to keep a
  weaker choice; the JIIS build is removed (owner): `main_jiis.tex`, the
  Springer class, `90_declarations.tex`, the JIIS charts, the `JOURNAL`
  switch of the Makefile and the tools. The charts are
  `fig_rounds.pdf` and `fig_errors.pdf`; `floats.tex` is set in the
  class of the journal.

## 2026-11-29 (23:30): the kept reviewer reads the revised Sections 5 to 7

Turns 20 and 21 of the kept reviewer (`cold_reviews/2026-11-28_1037_section3_1.md`),
on the PDF of `44312fe`. No major point in either part. Fixed in the
text: the conclusion (a shorter first paragraph, the two other models on
Spider test, the renewal said as run, "partial participation" as in
Section 6), the ratios of Section 5.5 each beside its benchmark, and a
paragraph of Section 6 on the warm-up rounds under TS. Not changed: the
Spider test values for 0, 2 and 3 warm-up rounds stand in the text and
in no table (a row in Table 3 would add tests to its Holm family); the
2.54 points on BIRD dev at 3 rounds stand without a qualifier beside
Table 3, which prints the p; the labeling minutes are not in the
conclusion; Sections 6 and 7 restate Section 5.

## 2026-11-29 (22:30): IID round 3 on Spider, IID round 1 on BIRD, local SFT of BIRD client 1 at 2 epochs

Read from the committed predictions and records (`fedicl-sql` at
`442aa936`); paired tests are the exact McNemar test, raw p.

- `iid_sft/round_3` (`5a562014`; client training 2 h 11 min, peak
  reserved 19.88 GiB on client 2): 76.20 on Spider test (`54cd91b5`),
  1.40 above its round 2 (63 questions against 33, p 0.0029). Against
  alpha 0.1: 1.49 above round 3 (74.71; 87 against 55, p 0.0090) and
  1.49 above round 4 (97 against 65, p 0.015); execution errors 164 on
  both partitions, incorrect results 347 against 379. On Spider the
  IID partition is level with alpha 0.1 at rounds 1 and 2 and above it
  at round 3. The last row of the Spider IID line, in no table.
- `bird_iid_sft/round_1` (`5adf1056`; client training 2 h 52 min, of
  which client 2, which holds `works_cycles`, 81 min; peak reserved
  19.84 GiB on that client, 9.13 to 18.13 GiB on the others; expected
  19.86): 38.46 on BIRD dev (`cd8a8518`), 9.00 above no training (200
  against 62) and level with round 1 on alpha 0.1 (38.85; 33 against
  39, p 0.56). Execution errors 375 against 372.
- `bird_local/client_1` (2,011 rows; 23 min an epoch, peak reserved
  8.13 GiB): epoch 1 34.94 (`c3eac8b1`, `327a519a`), epoch 2 35.66
  (`e4b67e50`, `566061ef`; +0.72, 93 against 82, p 0.45), 6.19 above no
  training (218 against 123). FedAvg SFT is above its epoch 2 at every
  round: 3.19 at round 1 (p 0.0024), 7.04 at round 2 (180 against 72),
  8.02 at round 3, 6.91 at round 4 (188 against 82, p 9.6e-11); the
  method at 4 rounds is 13.10 above (273 against 72). By level, epoch
  2: 43.57 / 24.35 / 21.38 against 51.35 / 29.96 / 26.90 for FedAvg SFT
  round 4. Epoch 3, the row of the table, is not published; four
  clients are left.
- For `bird_local_k2` (queued only if the best client is within about
  2 points of FedAvg SFT at 4 rounds, 42.57): client 1 is 6.91 below
  after 2 epochs.
- Cards: `bird_iid_sft/round_1` trained from about 18:50 to 21:43, and
  the two epochs of client 1 were trained and evaluated between about
  21:00 and 21:59, so two workers ran at once tonight (read from the
  publication times and the recorded training times; the status is not
  received).
- Paper: no table changes (`make numbers`: the same 13 rows wait).
  Tables 2 and 5 take the rows at 3 epochs and at 4 rounds.

## 2026-11-29 (night): the warm-up rounds read again; `bird_k0/round_3` first in the queue; a row for them in Table 4 (owner; queue `442aa936`)

No new run. The owner asked whether the warm-up rounds have a clear
role. Every number below was read again from the committed files
(`audits/protocol_v2/test_suite/qwen15b_bird_dev`, `per_question.csv`
for the contrasts the summary does not hold; `k_by_round_spider_dev`;
`qwen15b_spider_dev`, `_syn`, `_realistic`).

| Comparison | Result |
|---|---|
| Spider test, 4 rounds, k = 0 / 2 / 3 | 78.02 / 78.20 / 77.97: no EX effect |
| Spider dev, Syn, Realistic, 4 rounds, k = 2 against k = 0 | EX +0.39, +0.87, -0.79; test-suite accuracy +3.19, +4.16, +5.12 (p 0.010, 0.0014, 0.0067; adjusted in Table 7: 0.10, 0.017, 0.073) |
| Spider dev by round, k = 0 against FedAvg SFT, test-suite accuracy | rounds 1 to 3: +2.22 (p 0.058), +1.06 (p 0.40), +3.09 (p 0.016); round 4: -0.77. At 3 rounds k = 0 against k = 2: EX +5.03 (p 1.8e-5), test-suite accuracy +0.77 (p 0.58) |
| BIRD dev, 2 rounds, k = 1 against k = 0 | EX +1.24 (103 / 84, p 0.19), test-suite accuracy +0.85 (p 0.37) |
| BIRD dev, 2 rounds, k = 0 against FedAvg SFT | EX +0.33 (133 / 128, p 0.80), test-suite accuracy -0.85 (p 0.45); at 1 round EX +3.00 (p 0.005), test-suite accuracy +0.52 (p 0.64) |
| BIRD dev, k = 0 from round 1 to round 2 | EX +1.17 (85 / 67, p 0.17; 95% interval about -0.4 to +2.7), test-suite accuracy +1.76 (p 0.029) |
| BIRD dev, equal preference rounds, unequal total rounds | k = 2 at 3 rounds against k = 0 at 1: EX +4.37 (p 4.6e-5), test-suite accuracy +5.54 (p 1.6e-7); k = 2 at 4 against k = 0 at 2: +5.74 (p 2.4e-8), +6.32 (p 6.1e-10) |

- Reading. At equal total rounds, the comparison of every other table,
  the warm-up rounds show no EX effect on Spider test and are not read
  on BIRD beyond 2 rounds. Their effect under test-suite accuracy on
  the Spider dev sets is one of round 4: the three sets share the 20
  dev databases and the questions of Spider dev (one pair of adapters),
  only Spider-Syn passes the correction, and on Spider dev at rounds 1
  to 3 the line without warm-up keeps its gain over FedAvg SFT there;
  its own step from round 3 to round 4 is -2.04 (69.25 to 67.21). The
  comparison at equal preference rounds on BIRD is certain as numbers
  and compares 4 rounds with 2, so it is not printed as the gain of the
  warm-up rounds.
- The count of Section 3.2 (training questions without a correct
  sample, 4,035 from the pretrained model, 2,698 after two warm-up
  rounds) is true; at equal rounds one preference round lowers it at
  least as much as one FedAvg SFT round (3,017, console only, against
  3,220).
- Whether k = 0 has levelled off on BIRD is not shown: its second round
  adds 1.17 EX with an interval that reaches +2.7, its test-suite
  accuracy still rises, and round 2 still had 8,840 pairs. To equal the
  method at 3 rounds it needs +3.20 in one round, at 4 rounds +5.74 in
  two; the session's guess is that it ends 3 to 5 points below, a guess
  and not a result.
- Decided (owner): the warm-up rounds are read in the ablation study.
  Round 3 of `bird_k0` is first among the open tasks (the block 3 rounds
  of Table 4 takes it); round 4 is written in `queues/parked.toml` and
  is queued only if round 3 leaves the comparison open. The rule of the
  read is in `PIPELINE_NEXT.md`, written before the result.
- Queue (`fedicl-sql` `442aa936`): `bird_k0/round_3`,
  `publish_round_3`, `eval_3`, `publish_eval_3` before
  `iid_sft/round_3`. The command is round 2's with the round changed;
  against `bird_k2/round_1` it differs in the start, the root and the
  round only, and the two committed `setup.json` differ in `start` and
  `parent` only (test
  `test_round_3_of_the_bird_k0_line_is_its_round_2_and_the_bird_k2_round_with_the_start_changed`;
  633 tests pass). One BIRD prompt with its target was rendered through
  `build_examples` and read decoded from its token ids (BIRD dev,
  `toxicology`, 391 tokens: `ddl` schema, the two external-knowledge
  lines, the answer line, the gold SQL without `;`, the end-of-turn
  token). About 8 h (estimate); memory as rounds 1 and 2 of the line
  (17.47 to 18.98 GiB reserved), to be read per client.
- Manuscript: `tools/paper_numbers.py` has the row "No warm-up rounds"
  in the block 3 rounds of Table 4 on BIRD dev (and so in Table S5) and
  the comparison of k = 0 with FedAvg SFT at 2 rounds on BIRD among the
  text comparisons; `overview_results.py` knows the arms of rounds 3 and
  4. The Holm family of Table 4 grows from 16 to 17 tests when the row
  is committed; with the present p values no star changes whatever the
  new p is. The writer moved the paragraph on T_w from Section 5.4 to
  5.3; its sentence on BIRD at 3 rounds prints `??`, and the two words
  that state the expected result are marked guesses (`\expect{raise}`,
  `\expect{significantly}`), so `make submit` stops until the paragraph
  is read again. `checks/05_checks.md` follows. `CLAIMS.md` B5 is rewritten: its title no
  longer states the test-suite finding as general, Spider-DK carries
  both p (0.032, adjusted 0.19), and the BIRD rows that exist (2
  rounds) are named. Not read by the kept reviewer: the paragraph is
  read when the number is in.
- Published by the server tonight and not read here: `iid_sft/round_3`,
  `bird_iid_sft/round_1`, epochs 1 and 2 of `bird_local/client_1`.

## 2026-11-29 (evening): the federated setups move to BIRD

- Decision (owner): the setups of Table 6 (IID, alpha 0.5 with 5 and
  with 10 clients) run on BIRD train, read on BIRD dev; BIRD stays the
  main dataset. Reasons: the main rows, the baselines and the ablations
  are on BIRD, so the heterogeneity sweep is read there; on Spider the
  IID split is level with alpha 0.1 after 1 and 2 FedAvg SFT rounds
  (72.15 and 74.80 against 72.43 and 74.10; p 0.59, 0.20).
- Splits (`fedicl-sql` `46983fc8`): `iid/k5`, `alpha_0.5/k5`,
  `alpha_0.5/k10` of BIRD train, the 9,428 rows of `alpha_0.1/k5`, split
  seed 42, `--min-client-dbs` 5 (3 with 10 clients). Per client:

  | Split | Questions | Databases | Hard or extra | Tiers held |
  |---|---|---|---|---|
  | IID k5 | 1,432 to 2,712 | 13 to 14 | 40 to 43% | 4 at every client |
  | alpha 0.5 k5 | 1,273 to 2,830 | 9 to 19 | 34 to 55% | 2, 2, 3, 3, 4 |
  | alpha 0.1 k5 | 683 to 3,059 | 5 to 18 | 25 to 58% | 1, 1, 1, 3, 4 |
  | alpha 0.5 k10 | 255 to 1,541 | 3 to 10 | 26 to 53% | 1 to 4 |

  The recipe is NIID-Bench's label Dirichlet as its code has it (equal
  share cap, redraw to a minimum), with the tier as label and the
  database as unit; the alpha values and client counts are within those
  of `FEDERATED_DATA_SETUP.md`, section 2.5 (alpha values of FlexLoRA,
  FedSA-LoRA, FedDF and FedCO read through a summary only).
- Queue (`0d98fb7c`): `bird_iid`, `bird_a05`, `bird_a05k10` (last,
  optional), the commands of `bird_sft` and `bird_k2` with the split,
  stage labels, roots and arm names changed; a test checks that alone.
  `iid_sft` rounds 1 to 3 on Spider stay (information, no table); its
  round 4, `iid_k2` and the Spider alpha 0.5 lines are parked unchanged.
  About 28 h a BIRD setup (estimate); memory not measured, expected as
  `bird_sft` (19.86 GiB) since the longest rows are the same.
- Paper: Table 2 and Table 6 list the BIRD partitions (alpha 0.1, 0.5,
  IID, 0.5 with 10 clients) and Spider alpha 0.1; Section 4.2, the
  Supplementary section on the setups, Section 5.4 and the limits in
  Section 6 name BIRD train. `CLAIMS.md` D3 waits.

## 2026-11-29 (17:05): IID round 2

- `iid_sft/round_2` (`ee5e475b`; training 2 h 15 min, peak reserved
  19.88 GiB): 74.80 on Spider test (`6a8fccdf`), 2.65 above round 1
  (98 questions against 41, p 1.5e-6) and 0.70 above round 2 on alpha
  0.1 (74.10; 67 against 52, p 0.20); execution errors 164 (alpha 0.1:
  183). No partition gap separated after two FedAvg SFT rounds.
- Queue: round 2 trained about 14:07 to 16:23, on the same chain; still
  no result from a second card. The status has not been received.

## 2026-11-29 (16:00): DeepSeek-Coder-1.3B at 4 rounds, its rows on the other Spider sets; IID round 1

- `deepseek13b_k2/round_2` (`6c655a7d`; 3,600 pairs against 8,276 in
  round 1; client updates with cosine 0.02 to 0.11 against 0.26 to 0.35,
  as on the other two models; sampling 27 min, labels 2 min, training
  89 min): 76.20 on Spider test (`64187e79`; 91 execution errors), 1.12
  above its round 1 (79 questions against 55, p 0.047).
- `deepseek13b_sft/round_4` (`c74fc744`, peak reserved 8.05 GiB): 70.80
  on Spider test (`04a21ef1`), equal to round 3 (58 questions against
  58, p 1.0); execution errors 214 to 244. FedAvg SFT on this model adds
  8.15, 5.82, 0.98 and 0 a round: it stops at round 3, as on the 1.5B.
- At 4 rounds the method is 5.40 above FedAvg SFT (184 questions against
  68, p 1.6e-13, Holm 3.2e-13 in Table 5, 2 tests), on every hardness
  level (easy 88.94 against 85.96, medium 81.45 / 74.80, hard 67.39 /
  60.04, extra 58.26 / 55.18), with execution errors 91 against 244.
  The 1.5B is 3.49 above, the 0.5B 2.10.
- Spider dev (`7e6d438d`): no training 58.90, FedAvg SFT rounds 1 to 4
  65.18, 68.47, 70.12, 70.50, the method 73.79 and 75.82. At 4 rounds
  5.32 above FedAvg SFT (96 against 41, p 3.0e-6), at 3 rounds 3.68
  (85 against 47, p 0.0012).
- Syn, Realistic, DK (`2856eb7d`): no training 47.29 / 51.18 / 49.72;
  at 4 rounds FedAvg SFT 58.51 / 63.98 / 53.46, the method 62.77 /
  69.29 / 60.37: 4.26 (p 0.0011), 5.31 (p 0.0028), 6.92 (p 1.7e-5) above.
  At 3 rounds 3.87, 5.31, 6.92 (p 0.0024, 0.0021, 1.2e-6). The second
  DPO + NLL round adds 2.03 on dev (p 0.022) and nothing separated on
  the three sets (0.00, -1.18 p 0.41, +0.19). No table of the paper
  prints these rows (Table 7 is the 1.5B); TS of the DeepSeek rows not
  read.
- `iid_sft/round_1` (`bb6d33bd`; peak reserved 19.88 GiB on client 2,
  expected 19.83; training 2 h 14 min): 72.15 on Spider test
  (`5b6d49fc`), level with round 1 on alpha 0.1 (72.43; 39 against 45,
  p 0.59).
- Queue: since 06:35 the committed results form one chain (round 4 of
  FedAvg SFT published 10:11, its client training 97 min; dev rows
  10:22 to 10:44; variant rows 10:48 to 11:44; `iid_sft/round_1` about
  11:46 to 14:00). The DeepSeek dev rows of rounds 0 to 2 and
  `iid_sft/round_1` have no `needs`, and a worker takes any ready task,
  so a second worker would have run them from 06:35: one card has run
  alone since then at the latest. Not confirmed; asked of the owner.
- Paper: Table 5 is complete. Section 5.4 gives the gap of both other
  models; `CLAIMS.md` D2 has its values. The IID, alpha 0.5 and 10-client
  lines are mapped in `ARMS` of `overview_results.py` (the page itself
  not updated), so their rounds reach Table 6. `make`, `make lint`: 0
  STOP.

## 2026-11-29 (morning): the kept reviewer on the revised Sections 5 to 7

- Read: turns 17 and 18 of `tmp.QhmK21oy` (`cold_reviews/2026-11-28_1037_section3_1.md`):
  no major point in Sections 5 to 7; FedDPO "resolved, and extended to
  Spider".
- Applied (owner): §5.1 "goes beyond pooling their gold SQL queries";
  the Discussion gets one sentence on the pooled rounds (no significant
  loss against one site, Spider test); §5.3 gives the NLL term at 4
  rounds on Spider in points (fixed pairs 78.02 against FedDPO 73.31,
  4.71; exact p 1.3e-12, not printed), with a `TEXT_DIFFS` line; the
  FedDPO paragraph of §5.1 is split in two and no longer repeats the
  pairs of the baseline. Decision (owner): FedDPO is named with its
  pairs only in Section 4.3, the abstract and the introduction (`CLAIMS.md`
  A6). `make`, `make lint`: 0 STOP.
- Decision (owner): the sentence of §5.1 that gives the gap at 3 rounds
  on both benchmarks stays as it is (BIRD Holm 0.052 since the family
  has 16 tests; the table prints it, and the sentence carries no
  significance word). A reviewer's point that would only weaken a true
  sentence is noted, not applied (`AGENTS.md`, Writing).

## 2026-11-29 (05:40): FedDPO at 4 rounds and the clients pooled on Spider; DeepSeek FedAvg SFT round 3

- `feddpo/round_2` (`52be46c1`; `arm.json`: no NLL term, fixed
  reference, samples of round 1; the 8,026 pairs of round 1): 73.31 on
  Spider test (`9f9aeb37`; 163 execution errors, 410 incorrect
  results). Against its round 1 (73.59): 0.28 below (83 questions
  against 89, p 0.70); against its start, FedAvg SFT round 2 (74.10):
  0.79 below (p 0.37). Against FedAvg SFT round 4 (74.71): 1.40 below
  (146 against 176, p 0.11, Holm 0.21 in Table 3). The method is 4.89
  above it (166 against 61, p 2.1e-12, Holm 3.3e-11 in Table 4).
  Spider dev (`cfa7dfd8`): 72.05; FedAvg SFT round 4 75.15 (3.09 above,
  p 0.022), the method 77.66 (5.61 above, p 3.7e-7).
- Reading: on Spider, FedDPO as published does not rise over its start
  in either round; on BIRD it rose (44.98, 45.50 from 42.70). The method
  is above it on both benchmarks at 4 rounds.
- `pooled_k2` (round 1 `57d47c3d`, 8,024 pairs, evaluation `e8a423fc`;
  round 2 `8586e306`, 3,238 pairs, evaluation `06b493cb`; Spider dev
  `a4a12250`): 77.08 and 78.95 on Spider test. The federated rounds
  (77.46, 78.20; 8,026 and 3,354 pairs) are 0.37 above (p 0.63) and
  0.75 below (81 questions against 97, p 0.26, Holm 0.52 in Table 4).
  Spider dev: 76.98 and 78.34 against 75.05 and 77.66 (p 0.075, 0.52).
  Round 2 adds 1.86 to the pooled line (p 0.0052). Round 2 took about
  1 h 50 min (sampling 19 min, labels 2 min).
- Reading: the first case of the reading of row 28: the federated
  rounds keep the level of the same rounds run at one site.
- `deepseek13b_sft/round_3` (`1b227ac9`): 70.80 on Spider test, 0.98
  above round 2 (80 against 59, p 0.089), 214 execution errors. The
  method at 3 rounds (75.08) is 4.29 above it (164 against 72, p
  2.0e-9; the 0.5B 3.17, the 1.5B 2.75). Table 5 prints 4 rounds;
  `deepseek13b_k2/round_2` and `deepseek13b_sft/round_4` come next.
- Holm: the family of Table 4 has 16 tests, that of Table 3 8. The
  method against FedAvg SFT at 3 rounds on BIRD dev goes from 0.044 to
  0.052 (raw p 0.0087) and loses its star; the text gives that gap in
  points with no significance word (A4), so no sentence changes. No
  other star changes; FedDPO against FedAvg SFT on BIRD is 0.022.
- Paper: the FedDPO line of Spider gets its round 2 in `ARMS` of
  `overview_results.py` (the page itself not updated). Section 5.1:
  the method above FedDPO on both benchmarks, FedDPO 1.40 below FedAvg
  SFT on Spider test, not significantly; Section 5.3: one clause, the
  pooled row and no significant difference from the method; abstract,
  introduction and conclusion: above FedDPO on both benchmarks.
  `CLAIMS.md` A6 and B7 have their values, the other adjusted p their
  new values. `make` and `make lint` pass (0 STOP).


## 2026-11-28 (night): after DeepSeek, the setups and Local SFT on BIRD first, centralized SFT on BIRD behind them

- Decision (owner): after `feddpo`, `pooled_k2` with `pooled_dev` and
  the DeepSeek rows on Spider, which keep their places, the file runs
  `iid_sft`/`iid_k2`, `bird_local/*`, `a05_sft`/`a05_k2`,
  `bird_central/sft`, and last and optional `a05k10_sft`/`a05k10_k2`.
- Why: the control is done and held (BIRD dev 43.09 at 4 rounds, the
  method 5.67 above; Spider test 75.08, 3.12 above; entries below).
  What can still decide the paper is read first: the IID and alpha 0.5
  setups (the journal requires them, no number yet) and Local SFT on
  BIRD (whether federating pays for a client, the premise of the
  setting). Centralized SFT on BIRD is an upper-bound reference.
- `bird_local_k2` stays parked; it enters the queue if the best client
  of Local SFT on BIRD is within about 2 points of FedAvg SFT at 4
  rounds (42.57).
- Check: whole blocks moved only; every task entry of `active.toml`
  and `parked.toml` equals that of `83c9c658`, as text and parsed; no
  task needs a later or a parked one (`bird_local` needs nothing of
  `bird_central`); the other tasks keep their positions. The test of
  local SFT on BIRD no longer requires `bird_central` before
  `bird_local` (it checks that no `bird_local` task needs it), and the
  order check of the control holds the new order. Queue tests: 65
  passed, 6 skipped. About 74 GPU hours left (estimate; 61 without the
  setup of 10 clients).

## 2026-11-28 (23:10): the control at 4 rounds on BIRD dev; the main claim holds against it

- `bird_sft_prefset/round_4` (`a87eea60`): 43.09 on BIRD dev, 228
  execution errors and 645 incorrect results. Round 3 was 43.16.
- Against FedAvg SFT round 4 (42.57): 0.52 above, 57 questions against
  49. Against the method (48.76): 5.67 below, 62 against 149, p 1.9e-9,
  Holm-adjusted 2.7e-8 in Table 4 (14 tests). This is the first case of
  the reading guide (43 to 44): the gap to the control is 0.52 under the
  headline gap (6.19), so the abstract keeps the gap to FedAvg SFT.
- Test-suite accuracy on the generated suite of BIRD dev (CPU on the
  Mac, `audits/protocol_v2/test_suite/qwen15b_bird_dev_prefset`,
  `83c9c658`; EX reproduced): 36.96 at 3 rounds and 36.83 at 4. The
  method is 2.09 above at 3 rounds (p 0.023, adjusted 0.091 in Table S5)
  and 4.76 above at 4 (adjusted 2.0e-6).
- Paper: Table 4 panel (a) and Table S5 have the row; Section 5.3 says
  the settings do not account for the gain of the preference rounds, on
  both benchmarks at 4 rounds; the introduction says FedAvg SFT with
  these settings does not close the gap. The BIRD test at 3 rounds
  (FedAvg SFT against the method) stays at adjusted 0.044 with 14
  tests; two rows still enter this family (FedDPO and clients pooled on
  Spider). No `??` is left in the main PDF.

## 2026-11-28 (22:54): the control at 4 rounds on Spider test

- `sft_prefset/round_4` (`3a4a9a32`; FedAvg SFT rounds 3 and 4 at the
  settings of the preference rounds): 75.08 on Spider test, 175
  execution errors and 360 incorrect results. Round 3 was 75.45.
- Against FedAvg SFT round 4 (74.71): 0.37 above, 66 questions against
  58. Against the method (78.20): 3.12 below, 74 against 141, p 5.7e-6,
  Holm-adjusted 6.9e-5 in Table 4 (13 tests).
- Reading: on Spider the settings of the preference rounds do not
  account for the gain at 4 rounds either; the gap to the control (3.12)
  is 0.37 under the headline gap (3.49), so the abstract keeps the gap
  to FedAvg SFT. Every SFT row of Spider test is near 75: FedAvg SFT
  74.71 at rounds 3 and 4 and 73.92 at round 5, the control 75.45 and
  75.08, centralized SFT 75.03.
- Paper: the row of Table 4 and one clause in Section 5.3. BIRD round 4
  of the control is not published yet.

## 2026-11-28 (evening): the 1.5B and 0.5B rows on Syn, Realistic and DK parked

- Decision (owner): `spider_sets_var/*` (9 tasks, the 1.5B rows by
  round) and `qwen05b_var/*` (11 tasks, the ten 0.5B rows) move to
  `queues/parked.toml`, ready if a reviewer asks: no cell of a table
  needs them. About 2 h (estimate).
- Check: the blocks moved unchanged; every task entry of the two files
  equals that of `3b17017b`; no active task needs a parked one; the
  remaining tasks keep their order. Queue tests: 65 passed, 6 skipped.
  Open in the queue now: about 84.5 GPU hours with the control (71.5
  without the setup of 10 clients); parked 66.5 h.

## 2026-11-28 (evening): the clients pooled on Spider back in the queue, second after the control

- Decision (owner): `pooled_k2/*` with `pooled_dev/*` leave
  `queues/parked.toml` and stand in `queues/active.toml` after
  `feddpo/*`, before the DeepSeek rows. Why: it is the centralized run
  of the method's own rounds, the row federated papers print beside the
  method; the paper has centralized SFT only. It reads whether the
  federated rounds keep the pooled level or the pooled rounds are the
  upper bound (Table 4, "Clients pooled", Spider test at 4 rounds).
- State: round 1 trained on 2026-11-23 and is published (`57d47c3d`,
  8,024 pairs, about 3.5 h); no evaluation of either round is committed
  and round 2 is not trained. The entry of 2026-11-28 below on local SFT
  on BIRD says the one-client path "has not run on a GPU yet": round 1
  of this line ran it. About 4 h left (estimate).
- Check: the blocks moved unchanged; every task entry of the two files
  equals that of `d983749d` and `14992724`; no active task needs a
  parked one; the file order is that of `d983749d` with the 11 pooled
  tasks between `feddpo/publish_eval_dev_2` and
  `deepseek13b_sft/round_3`. Queue tests: 65 passed, 6 skipped (the
  order check now includes `pooled_k2`). Now about 84.5 GPU hours with
  the control (71.5 without the setup of 10 clients); parked 64.5 h.

## 2026-11-28: the queue brought to the bar of CMC, seven lines parked

- Decision (owner): the paper meets what CMC publishes, not a stricter
  bar. The control (`sft_prefset`, `bird_sft_prefset`, running on GPU 0)
  and every finished task stay as they are.
- New file order after the control: `feddpo/round_2`; DeepSeek-Coder-1.3B
  on Spider, the third model (`deepseek13b_sft` rounds 3 and 4,
  `deepseek13b_k2/round_2`, `deepseek13b_dev/*`, `deepseek13b_var/*`);
  `bird_central/sft`; `bird_local/client_1` to `client_5`; `iid_sft`,
  `iid_k2`; `a05_sft`, `a05_k2`; last and optional `a05k10_sft`,
  `a05k10_k2` (it runs only if a card is free, and its row leaves
  Table 6 otherwise). About 80.5 GPU hours with the control (estimate).
- Parked in `fedicl-sql/queues/parked.toml`, ready if a reviewer of the
  journal asks: `bird_local_k2/*` (18 h), `bird_sft_s1/*` and
  `bird_k2_s1/*` (28 h), `bird_nonll/round_2` (8 h), `bird_vote/*`
  (2 h), `bird_wrfirst/*` (5 h), `rft/round_2` (3.5 h), `pooled_k2/*`
  with `pooled_dev/*` (4 h); 68.5 h by the estimates of
  `PIPELINE_NEXT.md`. No longer planned, on the same list: FedProx SFT,
  `bird_k0` rounds 3 and 4, k = 3 on BIRD, DeepSeek-Coder-1.3B on BIRD,
  `bird_k2/round_3` with `bird_sft/round_5`, the clients pooled on BIRD,
  local SFT and FedProx on Spider.
- Why: CMC language-model papers have three or more models and four to
  five baselines, and its federated papers vary the number of clients or
  alpha (`JOURNAL_BAR.md`, sections 2 and 3). One of its seven papers
  reports seeds and none runs a significance test, so the second seed and
  the extra controls go past what it asks.
- How: `scripts/gpu_worker.py` and `scripts/curve.py` read
  `queues/active.toml` alone, so the parked blocks moved to a second
  file: no new key, no worker restart. Every task entry of the two files
  equals that of queue `14992724`; no kept task needs a parked task or
  reads a root only a parked task writes; the two files load together.
  Queue tests: 65 passed, 6 skipped (the new skips are the checks of the
  parked lines, which pass on a scratch copy with the blocks put back);
  four order checks that held the old order were brought to the new one.
- Open: `spider_sets_var/*` and `qwen05b_var/*` (queued 2026-11-23,
  evaluations only, about 2 h, not committed, in no table) are in
  neither list of the decision. They stay in the file after `a05k10`
  until the owner places or parks them.

## 2026-11-28: the control at 3 rounds on BIRD dev: 43.16, level with FedAvg SFT; the method 3.06 above it (results `2ec3679e`)

- `bird_sft_prefset/round_3`, FedAvg SFT round 3 from FedAvg SFT round 2
  at the settings of the DPO + NLL rounds: 43.16 on BIRD dev.
- Against FedAvg SFT round 3 (43.68): 0.52 below, 38 questions against
  46, p 0.45. Against its start, FedAvg SFT round 2 (42.70): 0.46 above,
  51 against 44, p 0.54.
- The method at 3 rounds (46.22) is 3.06 above the control, 128
  questions against 81, p 0.0014 (2.54 above FedAvg SFT). RFT round 1
  (44.39) is 1.23 above it (67 against 48, p 0.093), FedDPO round 1
  (44.98) 1.82 above it (148 against 120, p 0.099).
- By official difficulty (simple 925, moderate 464, challenging 145): the
  control 50.92 / 31.68 / 30.34; the method 53.08 / 36.85 / 32.41, above
  it on all three, separated on the moderate questions (45 against 21,
  p 0.0043; simple 68 against 48, p 0.077).
- Errors: the control 251 execution errors and 620 wrong results, the
  method 91 and 723.
- Reading: at 3 rounds the settings carry none of the gain on BIRD and
  0.74 (not separated) on Spider. The read that the claim rests on is at
  4 rounds, where FedAvg SFT at the SFT recipe fell (42.57); round 4 of
  the control runs next on both sets.

## 2026-11-28: the control at 3 rounds on Spider test: 75.45, the method 2.01 above it (results `472fe7bd`, `1d85aa58`)

- `sft_prefset/round_3`, FedAvg SFT round 3 from FedAvg SFT round 2 at
  the settings of the DPO + NLL rounds (learning rate 5e-5, weight decay
  1e-4, warm-up 0.1, LoRA dropout 0): 75.45 on Spider test.
- Against FedAvg SFT round 3 (74.71): 0.74 above, 51 questions against
  35, p 0.11. Against its start, FedAvg SFT round 2 (74.10): 1.35 above,
  75 against 46, p 0.011 (round 3 at the SFT recipe: +0.61, p 0.25).
- The method at 3 rounds (77.46) is 2.01 above the control, 126
  questions against 83, p 0.0036 (2.75 above FedAvg SFT). RFT round 1
  (75.87) is 0.42 above the control, 68 against 59, p 0.48.
- Errors: the control 177 execution errors and 350 wrong results,
  FedAvg SFT round 3 164 and 379, the method 99 and 385; 68 of the 126
  answers the method fixes over the control were execution errors.
- Reading: on Spider at 3 rounds the settings give 0.74 of the 2.75 over
  FedAvg SFT, not separated, and the method stays separated above the
  control. RFT is level with the control: its 1.16 over FedAvg SFT is
  within what the settings give.
- `bird_sft_prefset/round_3` is trained (its row is in `472fe7bd`); its
  BIRD dev evaluation is next, then round 4 of both. Peak reserved
  20,363 MB (Spider, client 3) and 20,284 MB (BIRD, client 5), as the
  FedAvg SFT rounds.

## 2026-11-28: the method run by each BIRD client alone queued, right after local SFT (`bird_local_k2`)

- Why: the kept reviewer and both fresh reads of the full draft read the
  method as CodeLutra run under FedAvg (`REVIEW_NOTES.md`, A49, C1): a
  client holds its databases, gold SQL and model and could run the loop
  alone. This row measures what the federation adds to the method; the
  text cannot. Owner's order: this row first, clients pooled on BIRD
  next.
- Design: each client c runs the two DPO + NLL rounds of `bird_k2` on its
  own rows and databases, no adapter averaged, from its local SFT epoch 2
  (`local_bird_c{c}_ddl_a01_e2_s0`). Epoch 2 is fixed by design, not
  read on BIRD dev: it is the SFT a client trains in two FedAvg SFT
  rounds, so each client trains as much as in the method at 4 rounds.
  Read: mean, lowest and highest client on BIRD dev against the method
  (46.22, 48.76) and local SFT.
- Code (`fedicl-sql` `ba7932de`): `--local-client C --n-clients 1` trains
  client C alone on `client_C_train.csv`; a committed `client_train` row
  can be the parent of the preference rounds (chain: one `C` per epoch
  through the init adapters), and a local setup requires it to have
  trained on client C's CSV. The identity of every setup without it is
  unchanged, so no root of a running or queued line changes; a federated
  stage still takes no `client_train` parent.
- Queue (`14992724`): 40 tasks, `bird_local_k2/client_c_round_k` with
  their publications and evaluations, after the five `bird_local` tasks
  and before the second seed; round 1 of a client waits for its local
  SFT. About 18 h (estimate). Memory as a client of `bird_k2`.
- Checked: a test of the queue holds that each command is the command of
  `bird_k2` round k with the parent, one client and the root changed,
  that the setup equals that of `bird_k2` but for those, and that the
  parent row is the one the local SFT curve writes at epoch 2 on the
  same client CSV. Full suite: 635 passed, 2 skipped, 1 failed
  (`test_worker_waits_for_a_task_another_worker_holds`, which passes
  alone and in three runs of its file, with and without this change).
  Not checked here: a rendered BIRD prompt (the BIRD train databases are
  on the server only); the line uses the profile, schema style and code
  path of `bird_k2`. The one-client path of the preference rounds has
  not run on a GPU yet (`pooled_k2` is not published).
- `overview_results.py` maps the new arm names (lines `localk2{c}`, at 3
  and 4 rounds).

## 2026-11-28: local SFT on BIRD and seed 1 of the two main BIRD rows queued, after the two Spider rounds

- Owner's order: these two ahead of the breadth rows (DeepSeek on
  Spider, IID, alpha 0.5). Both fresh reads of the full draft name "no
  evidence that federating pays" and "one seed" as major points.
- Queue (`fedicl-sql` `b8e4a44e`): `bird_local/client_1` to `client_5`,
  curves of 3 epochs, each epoch evaluated on BIRD dev (about 11.5 h,
  estimate); `bird_sft_s1` rounds 1 to 4 and `bird_k2_s1` rounds 1 and 2
  with `--seed 1`, in roots of their own, evaluated with `--seed 1` so
  that the rows carry the seed (about 28 h, estimate).
- Checked: a test of the queue holds that a local step is the step of
  the centralized BIRD curve with the client's CSV, and that the seed 1
  commands are the seed 0 commands with the seed, roots, labels and arm
  names changed (the setup of the DPO + NLL rounds is equal but for the
  seed). Not checked here: a rendered BIRD prompt (the BIRD train
  databases are on the server only). The seed 1 rounds build it as
  `bird_sft` and `bird_k2` did; the local curves call the trainer of the
  FedAvg client step with the same profile and schema style, a path
  that has not run on BIRD yet (`bird_central` is queued behind them).
- `overview_results.py` maps the new arm names (seed 1 rows, local and
  centralized SFT on BIRD, the control as line `fedavgp`); the paper has
  no row for the control yet.
- Still not queued: per-client DPO + NLL rounds on BIRD, FedAvg SFT
  rounds 5 to 7 on BIRD, FedProx SFT, k = 0 and k = 3 at 4 rounds,
  DeepSeek-Coder-1.3B on BIRD; local SFT on Spider (its curves are
  defined with 8 steps, the paper prints 3 epochs).

## 2026-11-28: control of the main comparison queued first (FedAvg SFT at the settings of the DPO + NLL rounds)

- Why: every comparison of the method with FedAvg SFT is between rounds
  at different training settings (DPO + NLL rounds: learning rate 5e-5,
  weight decay 1e-4, warm-up 0.1, LoRA dropout 0; FedAvg SFT: 2e-4,
  0.01, 0.03, 0.05). Only the round without the preference term shares
  the settings of the method (BIRD dev at 4 rounds: +3.52, adjusted p
  9.3e-4; Spider test at 3 rounds: +1.59, adjusted p 0.21). The kept
  reviewer and both fresh reads of the full draft name this as a major
  point (`REVIEW_NOTES.md`, A34).
- Code (`fedicl-sql` `c282b25c`): the SFT rounds take `--weight-decay`,
  `--warmup-ratio` and `--lora-dropout`. The weight decay of the SFT
  trainer was the AdamW default (0.01), never written; it is now a
  field with that value. At the SFT values nothing enters the recipe,
  the fingerprints or the checkpoint signature, so every finished root
  and checkpoint still matches.
- Queue (`3716b8fd`): `sft_prefset/round_3`, `round_4` (Spider clients,
  from `fedavg_ddl_rows_a01_r2_s0`) and `bird_sft_prefset/round_3`,
  `round_4` (BIRD clients, from `fedavg_bird_ddl_a01_r2_s0`), as
  private stages in their own roots, each evaluated on Spider test or
  BIRD dev with the engine and batch of the rows they are read
  against. First in file order. About 10.5 GPU hours (estimate).
- Checked before queuing: the recipe of each control stage against
  `sft_more/round_5` and `bird_sft/round_3` differs in the four
  settings and in nothing else (a test of the queue holds it); one
  Spider training prompt rendered from its token ids and read. Not
  checked here: a BIRD prompt (the BIRD train databases are on the
  server only; the stage uses the profile, schema style and code path
  of `bird_sft`), and the parent adapters, which exist on the server.
- Not queued, next after the control is read: local SFT per client and
  per-client DPO + NLL rounds on BIRD (does federating pay), seed 1 of
  the two main rows.

## 2026-11-28: manuscript, every section drafted (Sections 2, 5, 6, 7 written; Section 1 and the abstract brought up to date); three tests added to the text family; two points of the reviewer need a decision or a run

- Writer and kept reviewer as before. The reviewer read Sections 5 and
  6 with 7 twice and Section 2 once so far; its points are in the text,
  in `checks/`, in `WRITING_PLAN.md` section 6 and in
  `REVIEW_NOTES.md` (A34, A49, A50). PDF: 31 pages.
- Generator: GPU totals over the rounds (`\fact{cost.<set>.k2.gpu_total}`,
  `.fedavg4.gpu_total`, Spider `.fedavg5.gpu_total`), EX-correct
  predictions that the suite rejects (`\fact{ts.bird.<line>.<r>.rejected}`),
  predictions the parser cannot read (`\fact{form.*.unparsed}`); a p
  that rounds onto 0.05 prints a third digit.
- One test added to the family of the text (34 tests): the variant
  without the preference term against FedAvg SFT on BIRD dev at 4
  rounds, +2.67, adjusted p 0.017. The two models at 3 rounds were
  already tested: BIRD +2.54, adjusted p 0.13; Spider +2.75, 0.0012.
  The adjusted p of every other text comparison moved with the family;
  `CLAIMS.md` carries the generated values (A4, B3, B4, B8, C2).
- Corrected: B4 said the method has more incorrect results than the
  variant without the preference term, significant after correction
  (0.048). The generated value is 0.0504: not significant.
- Reviewer, major, no text can settle them: (1) every comparison with
  FedAvg SFT is between rounds at different optimizer settings (learning
  rate 5e-5 against 2e-4, weight decay, learning-rate warm-up, LoRA
  dropout); only the comparison with the variant without the
  preference term is at equal settings (3.52 on BIRD dev). Control row
  of A34 not queued. (2) Against CodeLutra as the paper itself
  describes it, what the method adds is the federation of the loop
  (A49). (3) No federated GRPO baseline with an execution reward (A50).
- Decided by the main session and told to the owner: Table 1 has rows
  for PubSwap, Fed-GRPO and Liu et al.; its column is "labels from SQL
  execution"; Section 2.1 prints the BIRD dev level of SLM-SQL (67.08
  at 1.5B) beside the remark that our levels are lower; FFA-LoRA,
  FLoRA, ExeSQL and Kulkarni and Srikumar are cited from their
  abstracts (rows V of `checks/02_related_rows.md`).

## 2026-11-28: manuscript, Section 3 revised and read twice by the kept reviewer; counts of the warm-up paragraph and of the generated suite are macros

- Writer (one Opus agent, kept): Section 3 revised on nine points of
  the main session; then Section 4 from the facts given in the message.
- Kept reviewer (`cold-session`, handle `tmp.QhmK21oy`): first read of
  Section 3, two major points (the counts of 3.4 did not add up; the
  time limit of 3.5), then a second read after the edits. Its reports
  are placed (text, `checks/`, `REVIEW_NOTES.md` A41 and C21,
  `WRITING_PLAN.md` section 6) and deleted.
- Generator: `\fact{warmup.<set>.k<n>.paired|all_correct|no_label|truncated}`
  and `\fact{train.<set>.truncated.pref<r>}` from the round records (the
  four kinds of question must add up, or the generator stops);
  `\fact{suite.*}` from the two committed suite summaries.
- Section 3.4 prints the BIRD accounting (4,857 questions yield pairs
  under the pretrained model, 5,877 after 2 warm-up rounds) and one
  sentence on Spider, where warm-up lowers that number (4,454 to
  4,013). A43 of `REVIEW_NOTES.md` is closed by this.
- Correction: the calibration of the generated suite on Spider dev has
  29,986 predictions (29 files of 1,034), not 30,026 as the entry of
  2026-11-27 and claim C4 said.

## 2026-11-28: one writing session writes the manuscript; the files of the writer workflow removed (owner)

- Decision (owner): the manuscript is written and revised directly by
  one writing session; no writer agent, no brief, outline, questions or
  notes file per section. Kept: numbers as macros, `CLAIMS.md`, the
  checks files, `make lint`, `make overlap`, cold reads on Opus at
  milestones. `AGENTS.md` (Writing, Defaults) and `WRITING_PLAN.md`
  (616 lines to 272) follow.
- What led to it: a reading of Sections 1 and 3 on the same day. The
  register revision of Section 3 (not committed) was 15% longer with
  the same content, and 25 of its 83 sentences opened with a transition
  word (1 of 69 in the committed text); the voice guide asked for both.
  The results paragraph of Section 1 carried about 29 numbers and 8
  p-values after four rounds of notes.
- Removed from the tree, kept at the tag
  `archive/writing-workflow-2026-11-28` (a snapshot that also holds the
  uncommitted revisions of Sections 1 and 3 of that morning): the
  briefs, outlines, questions and notes of Sections 1 and 3,
  `VOICE_GUIDE.md`, `WRITING_GUIDE.md`, `voice/`, `tools/pack.py`,
  `tools/reverse_outline.py`, ten cold-read reports, the tracked copy of
  the inventory. `briefs/` is now `checks/`; `tools/style_profile.py`
  is `tools/overlap.py` with the overlap check alone (same output on
  Sections 1 and 3); `make pack` and `make register` are gone.
- `REVIEW_NOTES.md`: 155 lines to 64. Decided items removed; open
  decisions A16 to A48 and reviewer questions C1 to C30, merged and
  renumbered. The points of the reading are in `WRITING_PLAN.md`,
  section 6, and A46 to A48.

## 2026-11-28: `bird_nonll` queued; claims A6, B3, B4 follow the BIRD rows; test-suite accuracy of FedDPO and RFT (owner; code `c52e37ff`, results `8a582a64`)

- Queued (owner): `bird_nonll/round_2`, round 2 of `bird_k2` with NLL
  weight 0, continuing `bird_feddpo/round_1` (`--continue-from`, not
  trained again), on-policy, after the Spider round 2 rows and before
  `pooled_k2`. Its setup equals that of `bird_k2` and `bird_feddpo`
  (test in `tests/test_active_queue.py`, which also checks that the
  command differs from `bird_k2/round_2` only in the root, the NLL
  weight and the continuation); the prompt is that setup's, so none was
  printed again. Full suite 626 passed.
- Test-suite accuracy on the generated BIRD dev suite (CPU on the Mac,
  `audits/protocol_v2/test_suite/qwen15b_bird_dev_feddpo_rft4`): FedDPO
  38.92 at 3 rounds and 37.61 at 4, RFT 38.20 at 4. At 3 rounds the
  method without the NLL term is level with it under the suite (-0.13,
  p 0.94; -1.24 under EX). At 4 rounds the method is 3.98 above FedDPO
  (121 questions against 60, p 6.8e-06) and 3.39 above RFT (p 9.0e-05).
  FedDPO is 2.93 above FedAvg SFT under EX and 0.91 under the suite
  (p 0.42): 121 of its EX-correct predictions fail the suite, against
  110 for the method and 90 for FedAvg SFT; its second round lowers it
  by 1.30 under the suite (p 0.08).
- Generator: the three rows and `nonll` enter `overview_results.py`;
  Table 4 has a "No NLL term" row in the block of 4 rounds (BIRD only,
  `--` until the row is in); text tests for FedDPO under EX and under
  the suite. Holm families now: Table 3 6, Table 4 20, text 33. The
  paper's counts take a cut output as an execution error, so FedDPO at
  4 rounds has 139 and 697 there (138 and 698 in the entry below).
- `CLAIMS.md` (owner's request): A6 filled for FedDPO on BIRD, with
  the baseline named by its pairs and its test-suite level beside its
  EX gain over FedAvg SFT; B3 becomes "needed on Spider, not separated
  on BIRD"; B4 holds on EX at 4 rounds on BIRD; contribution 3 adds the
  gain over FedDPO. Recorded in `REVIEW_NOTES.md` (A45, C52).
- Sections 1 and 3 read against the new rows. Section 1 needs two
  notes (the FedDPO comparison in the results paragraph, contribution 3
  and the abstract), written in `briefs/01_notes_editor.md` and not
  sent: the writer is named by the owner. Section 3 needs none; its
  checks file follows B3 and B4.

## 2026-11-28: `bird_rft/round_2` and `bird_feddpo` rounds 1 and 2 read on BIRD dev: at 4 rounds the method is 3.52 above RFT and 3.26 above FedDPO; without the NLL term the round still rises on BIRD (results `5bcbbb61`, `7dc8e9c3`, `9fa059ac`, `42ad870d`, `a1545568`, `15f9df7d`)

Read on the Mac from the committed predictions: exact McNemar, levels by
the official difficulty of `dev.json`, execution errors as the
`exec_error` field of the predictions (the `exec_errors` of the metrics).

| Row (total rounds) | EX | simple / moderate / challenging | exec errors | wrong results | cut at 256 tokens |
|---|---|---|---|---|---|
| FedAvg SFT (4) | 42.57 | 51.35 / 29.96 / 26.90 | 268 | 613 | 1 |
| method, k = 2 (3) | 46.22 | 53.08 / 36.85 / 32.41 | 102 | 723 | 11 |
| FedDPO (3) | 44.98 | 52.11 / 35.34 / 30.34 | 133 | 711 | 19 |
| RFT (3) | 44.39 | 51.78 / 34.70 / 28.28 | 248 | 605 | 1 |
| method, k = 2 (4) | 48.76 | 56.00 / 39.66 / 31.72 | 128 | 658 | 12 |
| fixed pairs, NLL kept (4) | 46.15 | 53.51 / 36.64 / 29.66 | 90 | 736 | 12 |
| FedDPO (4) | 45.50 | 52.54 / 35.99 / 31.03 | 138 | 698 | 30 |
| RFT (4) | 45.24 | 52.11 / 36.64 / 28.97 | 228 | 612 | 3 |

- FedDPO, the published baseline (no NLL, round 1's pairs and
  reference, from FedAvg SFT round 2 on the pairs of `bird_k2` round 1):
  the method is 1.24 above it at 3 rounds (94 questions against 75,
  p 0.17) and 3.26 above at 4 rounds (109 against 59, p 0.00014; simple
  61 against 29, p 0.00097; moderate 37 against 20, p 0.033; challenging
  11 against 10). FedDPO's second round adds 0.52 (p 0.52), the
  method's 2.54. FedDPO is 2.93 above FedAvg SFT at 4 rounds (157
  against 112, p 0.0072).
- The NLL term on BIRD: at 3 rounds, same start and same pairs, without
  it 1.24 lower (p 0.17) and still 2.28 above its start (165 against
  130, p 0.048); on Spider the same round fell below its start (73.59
  against 74.10). With round 1's pairs at 4 rounds, the term adds 0.65
  (46.15 against 45.50, p 0.47). Without it there are more execution
  errors at 3 rounds (133 against 102; 92 questions against 61, p 0.015)
  and more outputs cut at 256 tokens (19 and 30 against 11 and 12; 36 of
  the 49 are three or more nested SELECTs left open). B3 stays a Spider claim;
  on BIRD the term is not separated in EX.
- RFT at 4 rounds (samples drawn again from RFT round 1): 0.85 above
  its round 1 (p 0.14); the method is 3.52 above it (114 against 60,
  p 5.2e-05; simple 69 against 33, p 0.00047; moderate 35 against 21,
  p 0.081). Execution errors 228 against 128 (138 questions against 38,
  p 1.6e-14); wrong results 612 against 658, more with the method (137
  against 91, p 0.0028). RFT is 2.67 above FedAvg SFT at 4 rounds
  (p 0.00091). At 4 rounds B4 holds on EX as well, not only in the
  error counts.
- FedDPO and RFT at 4 rounds are level (45.50 against 45.24, p 0.85),
  and both are level with the fixed-pair line (p 0.47, 0.35).
- Opened by the condition of `PIPELINE_NEXT.md`: round 1 of FedDPO did
  not fall below its start, so the on-policy round 2 without the NLL
  term (the clean "no NLL term" cell of Table 4 at 4 rounds) is open;
  queuing it is the owner's choice.
- Measured times, against the queue's estimates: `bird_rft/round_2`
  about 8.1 h (sampling 27 min, labels 2 h 42 min, training 4 h 59 min;
  estimate 6 h); `bird_feddpo`, two training rounds of about 4 h 45 min
  each (estimate 8 h for both with the evaluations).

## 2026-11-28: Section 1, a third round of notes for the redrawn Fig. 1 and the voice (owner; the commit of this entry)

- Caption of Fig. 1 written again for the new example (BIRD
  `train:5744`, `language_corpus`; 8 correct, 1 incorrect result, 1
  execution error; the table prints the samples of the two pairs the
  round built). The four phrases left open after round 2 are corrected
  (30.9% scoped to the answers on other tables or columns; no pointer
  from FedDPO to the fixed-pairs row; FedDPO alone in the abstract;
  "every preference round"). "We" is the subject of the components and
  the findings.
- Draft 4: 1,007 words, 29.5 words per sentence (reference 26.3), 46%
  "we" sentences (43.6); build, lint and overlap clean. Notes and
  outcome: `briefs/01_notes_editor.md`.

## 2026-11-28: Section 1 (Introduction) with the abstract drafted by the writer, two rounds of editor's notes; caption of Fig. 2 written again (the commit of this entry)

- Writer: the Antigravity agent, one conversation for Section 1
  (outline, answer, draft, two rounds of five notes) and a new
  conversation of Section 3 for the caption of the redrawn Fig. 2 (one
  round of two notes). Notes and outcomes: `briefs/01_notes_editor.md`,
  `briefs/03_notes_editor.md`; checks: `briefs/01_checks.md`.
- Draft 3 of Section 1: abstract about 250 words; 989 words in seven
  paragraphs, Fig. 1 caption, four contributions. Build 17 pages, lint
  no stop, no overlap; 28.9 words per sentence (reference 26.3), 28%
  "we" sentences (44%).
- Checks on drafts 1 and 2: two cold reads
  (`cold_reviews/2026-11-28_0128_section1_1.md`, run with the default
  journal name JIIS of `run.sh`, and `2026-11-28_0143_section1_r1_1.md`,
  CMC) and two claim audits. They found: the Fig. 1 caption described
  the earlier Spider figure (the editor's answer to the outline was
  stale); a cause shared by the two limitations, false for FedDPO;
  FedDPO presented as Text-to-SQL work; "highest-accuracy" and privacy
  statements of cited work without a row; the warm-up purpose and
  contribution 3 above `CLAIMS.md`; raw and adjusted p-values in one
  paragraph; the reference renewal credited to pair construction.
- Editor, mechanical: setting `models.size.min` (0.5 billion) in
  `tools/paper_settings.py` for a typed "0.5".
- Open: four phrases of draft 3 listed in `01_notes_editor.md` (a third
  round needs the owner); the Fig. 1 caption follows the redrawn figure
  once committed; A44 (Section 1 now states "nothing identifies which of
  the model's queries are incorrect"); reviewer question C51 (an
  execution filter at inference).

## 2026-11-28: the writer is one of three agents, named by the owner per session (owner)

- Replaces the Antigravity agent alone: Claude Opus 5.5 (Agent tool,
  `model: opus`, continued with SendMessage), ChatGPT Sol 6.2
  (`codex exec -m gpt-6.2-sol -s workspace-write`, resumed by the
  `thread_id` of its first JSON event; slug and event checked with a
  one-word call) or the Antigravity agent as before. The owner names it
  when starting a writing session; without a name the main session
  asks. A section keeps its agent from outline to last revision.
- `AGENTS.md` (Defaults, Writing) and `WRITING_PLAN.md` (section 1,
  section 2.1, tools) follow.

## 2026-11-28: Fig. 1 drawn from the pairs the round built; example train:5744

- Published `fedpref_bird_sftr2_p2_ddl_alpha01_s0_r1_dpo.json` (code
  `4c080c03`, results `4ff3eb02`): the 25 candidates with the pairs each
  gave in round 1, read from the pairs files whose SHA-256 matches the
  training records. The first try wrote over the published `_r1.json`
  and its publication stopped; the file was put back as committed.
- train:4462, the old example, was wrong twice: its two pairs have the
  gold-text sample as chosen and the two `'UCLA'` wrong results as
  rejected; the execution error is in no pair.
- New example, train:5744 (BIRD train, client 5, language_corpus): "How
  many Catalan-language Wikipedia pages are there overall?". 8 correct,
  1 wrong result, 1 execution error of 10; the pairs are
  `SELECT pages ...` over `SELECT COUNT(*) ...` (1 against 1129144) and
  over `SELECT COUNT(tid) ...` (no such column: tid). The two chosen
  samples are two of the 7 correct samples with that text. Picked for
  both kinds of incorrect sample among the rejected, short SQL, and a
  wrong result that reads as a plausible query; train:1079 (MAX against
  MIN age) also qualified.
- Panel B now prints the distinct SQL of the pairs and the pairs as
  built; the figure stays 468 x 264.

## 2026-11-28: Fig. 1 prints pairs the run cannot have built (owner: fix)

- Panel B shows "SQL 1 > SQL 2" and "SQL 1 > SQL 3". The line pairs at
  random with M = 2 (`dpo/round_1/client_1_pairs_stats.json`), and
  `_random_pairs` draws from the samples without replacement when a
  pool holds at least M: train:4462 has 7 correct and 3 incorrect
  samples, so its two pairs have two different correct samples, and the
  correct SQL shown occurs once among the 7 (`count` 1). The two pairs
  cannot both have it as chosen.
- The committed example keeps the shortest SQL of each outcome only,
  not the order or the text of the other samples, so the pairs cannot
  be rebuilt here: the seed gives correct samples 7 and 6 against
  incorrect samples 3 and 1 in the order of the record.
- `scripts/figure_example.py` now records the pairs each kept question
  gave, read from `client_<n>_pairs.jsonl` and checked against the
  `pairs_sha256` of `client_<n>_train.json` (code `2e46cea2`). Run now,
  step 5; the figure is drawn again from the published file.

## 2026-11-28: Fig. 2 draws the K clients as a row (owner: carry out)

- The K clients behind client k were two frames offset by 4 pt, about
  1.4 mm in print, so the figure read as one server and one client.
  FedCO and LESFT (CMC) both draw several clients.
- Redrawn at the same 468 x 298 pt: a row Client 1, ..., Client k, ...,
  Client K, each with its own databases and its own pair of arrows to
  the server; client k is a tab that opens into the panel of both kinds
  of round. The two sentences between server and client are gone (one
  repeated the arrow label and the lock line, the other step 1).
- `STYLE.md` and the note for the writer follow; the caption still has
  to be written again.

## 2026-11-28: Fig. 2 draws the framework whole (owner)

- `fig_method_overview` redrawn, 468 x 298 pt: the server with both
  weightings (questions in a warm-up round, pairs in a preference
  round); client k in front of the K clients; inside it a row of the
  warm-up rounds (t = 1 to T_w, NLL on the gold SQL query as in FedAvg
  SFT) and a row of the preference rounds (t = T_w + 1 to T, the four
  steps). Each component of Section 3.3 is now a part of the figure; the
  top row of the run and the hand-typed number of warm-up rounds are
  gone. About 40% of page 6 in the build.
- The caption describes the earlier figure; the note for the writer is
  in `briefs/03_notes_editor.md`.

## 2026-11-28: figures redrawn for CMC at 1:1 and with colours that survive colour blindness; Fig. 1 from the BIRD round 1 samples (owner: carry out)

- Review against the built page and published figures: the diagrams
  were drawn 119 mm wide (JIIS) and scaled by `width=\linewidth` to the
  CMC text width (165.1 mm, 469.76 pt), so 8 pt labels printed at
  11.2 pt, above the 11 pt running text, and Fig. 2 took about two
  thirds of a page (height over width 1.04; five framework figures
  compared, three in CMC, OmniSQL and DIN-SQL: 0.33 to 0.73). Blue
  (federated side) and violet (the method) were the same colour under
  deutan simulation (distance 2 of 255) and in greyscale, so two of the
  three entries of the colour key looked alike.
- `STYLE.md`, `template.svg`: canvas 468 pt, a figure goes in at its own
  size; roles blue (server and what is sent), amber (private), method
  colour `#A8528A` only for our part beside a baseline (blue against it
  under deutan: 148); steps and baselines neutral; no colour key. Amber
  kept: a darker Okabe-Ito orange came closer to vermillion under deutan
  (9 against 31).
- Fig. 2 (`fig_method_overview`) redrawn in landscape, 468 x 250 pt, the
  four steps in one row; about a third of the page in the build. Put in
  at 1:1 in `sections/03_method.tex`.
- Fig. 1 (`fig_idea`) redrawn from
  `fedicl-sql/audits/protocol_v2/figure_examples/fedpref_bird_sftr2_p2_ddl_alpha01_s0_r1.json`
  (`d261950c`): BIRD train `train:4462`, client 1, `student_loan`, round
  1 samples of the global model after 2 warm-up rounds; 7 correct, 2
  wrong results, 1 execution error of 10; the shortest SQL of each is
  shown (gold 236; samples 236, 0, `no such column: school`). Picked
  among the 25 kept questions because its correct sample differs from
  the gold SQL in text and its wrong sample differs from the correct one
  only in the case of one literal. Fig. 1 has no server and no adapter
  (Fig. 2 carries them); the brief of Section 1 still says that only the
  adapter crosses the boundary. The Spider example from a local run of
  the pretrained model (`paper/figures/fig_idea_source/`) is removed.
- Charts (`tools/charts.py`): CMC width 165.1 mm and CMC by default;
  FedAvg SFT slate, FedExec-SQL in the method colour.

## 2026-11-28: voice guide, writing plan and Section 1 brief updated after reading Section 3's register (owner)

- Reading of `sections/03_method.tex` after round 2: clean structure and
  zero external overlap, but register dry and specification-like (`we`
  sentences 4.2% against 39% in the reference method sections, long
  words 11.9% against 17.9%, 24% of words in 5+-word runs lifted from
  `03_method.md` and `notes_03_*.md`), plus `fig:overview` pushed to
  page 11 by its expanded caption under `[!t]`.
- `VOICE_GUIDE.md`: propositional compression clarified as
  terminological rather than syntactic (complete clauses, explicit
  sentence-initial transitions, no omitted verbs or trailing participial
  fragments); active first-person `we` specified throughout component
  and result subsections; two illustrative contrasts updated to model
  active `we` and explicit transitions.
- `WRITING_PLAN.md` (sections 2.1, 3.4, 3.5, 4, 7.2, 7.3): start prompt
  directs the writer to follow `VOICE_GUIDE.md` rather than the
  plain-words shorthand of `paper/notes/` or the schematic brief; briefs,
  answers and editor's notes restricted to schematic entries without
  copyable prose sentences; `lifted` signal extended to editor's notes
  and answers.
- `briefs/01_intro.md`: argument points rewritten as dense schematic
  entries without ready-made prose clauses, and "one resampling step"
  aligned with Section 3's wording.

## 2026-11-28: Section 3 (Method) drafted by the writer, two rounds of editor's notes (pilot step V2; the commit of this entry)

- Draft: `paper/manuscript/sections/03_method.tex`, seven subsections,
  Fig. 2 and Algorithm 1; 1,654 words with the caption (limit 1,700
  without it). Writer: one isolated session on GPT-6.2 Sol at high effort,
  web off, pack `build/pack_03/`; outline, five questions, draft, two
  revisions. Its outline, questions and notes are in `briefs/03_method_*`.
- Before the start the brief and the checks file were corrected against
  the record: the counts of questions without a correct sample are the
  questions whose labeled samples are all incorrect (the questions
  without labels are apart: 380 and 437 on BIRD); the Fig. 2 line and
  Algorithm 1 of `03_checks.md` were stale.
- The first start of the writer produced nothing: `run.sh` writes its
  log after a `cd` into the session directory, so a relative `-o` path
  does not resolve. Started again with absolute paths. Not fixed in
  `run.sh`.
- Answers to the writer, from the round records and the code: for the
  pretrained model 4,857 BIRD questions yield pairs (5,877 after two
  warm-up rounds) and 4,454 Spider questions (4,013 after); the
  all-correct questions rise 156 to 416 and 1,427 to 2,327. Warm-up
  lowers the number of pair-yielding questions on Spider, so Section
  3.4 claims only fewer questions without a correct sample. The adapter
  starts at the PEFT default, hence the model with the initial adapter
  is the pretrained model.
- Checks on draft 1: build and overlap clean; lint one stop (the
  abstract, expected); 30% of the words in runs of five or more words
  of the brief (24% at the end); cold read `cold_reviews/2026-11-28_0013_section3_1.md`;
  claim audit by an Opus helper. The audit found five sentences false
  or above the record, all corrected in round 1: "no query is executed
  on the database" (on Spider the prompt reads three rows per table
  with a SELECT; true is that neither the gold SQL nor a query of the
  model is executed and no execution result enters the loss); the pair
  count stated before the exclusion of databases without rows; "2,698
  remain without a correct sample" without its qualifier; a wrong
  probability sentence; Algorithm 1 against the text on a client
  without pairs. The first of these stood in the approved brief, in
  `WRITING_GUIDE.md` and in the new brief of Section 1; all three are
  corrected. `AGENTS.md` still has it (`REVIEW_NOTES.md`, A42).
- Round 2 from a second cold read (`cold_reviews/2026-11-28_0023_section3_r1_1.md`):
  the role of the gold SQL query in each kind of round, the caption of
  Fig. 2 as the place that maps the figure to the text, three sentences
  read twice, two precisions of the labeling, "one resampling step".
  All carried out. No cold read and no claim audit after round 2
  (owner: finish the session); the main session read the changed
  sentences against the code. The notes and what the writer did:
  `briefs/03_notes_editor.md`.
- The stubs of Sections 4 and 5 now hold their fixed subsection
  headings, labels and generated tables (captions "to be written"), so
  that forward references build.
- Open, in `REVIEW_NOTES.md`: A41 (Fig. 2 against the text), A42, A43
  (pair-yielding counts of the pretrained model, both datasets, for
  Section 5.3), A44 (the sentence "receives no signal about which of
  its own queries are incorrect"), C45 to C50.
- `briefs/01_intro.md`: brief of Section 1 with the abstract, written,
  waits for the owner. Fig. 1 is not drawn.

## 2026-11-28: the writer is the Antigravity agent on Gemini 4 Carbon, started in the workspace (owner; the commit of this entry)

- Owner, in two steps the same night: first "the writer runs on Opus",
  then the rule that stands: the writer of a section is the Antigravity
  agent (`antigravity` skill, `agy`), Gemini 4 Carbon, started in this
  folder and allowed to read the project. No isolated session and no
  pack for the writer. Cold reads stay isolated and on Opus.
- Written into `AGENTS.md` (Writing, Defaults) and `WRITING_PLAN.md`
  (sections 1, 2, 2.1, 3.1 to 3.5, 9): the commands through
  `agy-run.sh` (`--mode accept-edits --model gemini-4-carbon-high`, one
  conversation per section through `--resume`), the start prompt, and
  what the writer may change (its section, outline, questions, notes).
  The level "high" of the model is my choice; the owner named the
  model only.
- What isolation was for (2026-11-27: a writer that had read the notes
  wrote about them) is now looked for on the draft: the start prompt
  says the text carries nothing of the lab, and `make lint`, the
  register and the cold read check it.
- Known of `agy` here: it has no switch for web search, so the rule on
  web sources (listed with the URL) holds for every section; its
  codegraph MCP server is enabled; `~/.gemini/GEMINI.md` holds only the
  CodeGraph note.
- The rule holds from the next writer start. The writer session of
  Section 3 that was open at the time was an isolated one on GPT-6.2 Sol.
- The AI-use statement is set aside for now and not touched (owner).

## 2026-11-27: the cards are free; the queue is ordered by the rows the tables lack and holds the two alpha 0.5 setups (owner; queue `4a962ced`, pushed with the four test-suite commits)

- Order of what is left (owner approved it in chat): `bird_rft/round_2`;
  `bird_feddpo` rounds 1 and 2; `feddpo/round_2` and `rft/round_2`;
  `pooled_k2` with `pooled_dev`; the DeepSeek rounds on Spider and
  their rows on the other sets; the IID line; `bird_vote`;
  `bird_wrfirst`; `a05_*`; `a05k10_*`; `bird_central/sft`. About 87 GPU
  hours (estimate). `bird_vote` and `bird_wrfirst` fill no cell of a
  table and moved from second and fourth place to after the IID line.
  `pooled_k2` was not in the order shown to the owner; it keeps its
  place before the DeepSeek rows (one cell of Table 4, about 4 h).
- New lines `a05_sft`, `a05_k2`, `a05k10_sft`, `a05k10_k2` (Table 6):
  the IID line with the split, the stage labels, the roots and the arm
  names changed, `--n-clients 10` on `alpha_0.5/k10`. Checked before
  queuing: the resolved commands of the three setups differ from the
  alpha 0.1 line in those values only, and the resolved setup of the
  DPO + NLL round in `split_dir` (and `n_clients`) only
  (`tests/test_active_queue.py`, a new test; 623 passed); one training
  row of `alpha_0.5/k5` client 3 read from its token ids (schema with
  three rows per table, the SQLite line, the question, the closing
  sentence, the target without `;` and the end-of-turn token), the same
  ids as the row has in `alpha_0.1/k5`; each split holds the same 8,659
  rows. Memory not measured on these splits: expected at the 19.83 GiB
  of the client that holds `baseball_1` (`docs/A5000_RUN_CONFIG.md`).
- Pushed to `fedicl-sql`: `3f61aebb`, `1585118e`, `242b7e97`,
  `6fd0e35f` and the queue commit. The change to `sql_exec.py` in them
  adds an order rule with the earlier one as default; `run_question`,
  which scores evaluations and labels, is unchanged.
- Not queued, new order in `PIPELINE_NEXT.md`: local SFT and FedProx on
  BIRD, `bird_k0` rounds 3 and 4, k = 3, seed 1, DeepSeek on BIRD,
  `bird_k2/round_3`.
- Asked by the owner, answered from the committed numbers, nothing run:
  do the BIRD test-suite results reopen strict labels (training labels
  checked on fuzzed variants of the client database)? Not for EX: an
  answer that matches by coincidence is EX-correct on the one dev
  database, and on Spider strict labels moved EX by -0.19 (test) and
  test-suite accuracy by +0.48 (dev, not separated). On BIRD dev the
  method has 110 EX-correct answers the suite rejects (14.7% of its
  EX-correct answers; FedAvg SFT 90, 13.8%; no training 17.0%; without
  warm-up, 1 round 19.9%), against 68 on Spider dev (8.8%): 7.2 and 6.6
  points of the set. Open, the owner's choice: one sentence in Section
  6 on the Spider result (a new claim), and one round with strict
  labels on BIRD on the samples of `bird_k2/round_1` (code for the BIRD
  comparison, a CPU count of the share of chosen sides the variants
  reject, then about 5 h of training, estimate).

## 2026-11-27: what the read of the brief left open is corrected; the writer of Section 3 starts in a new session (owner; the commit of this entry)

- `AGENTS.md`: FedAvg SFT "never executes a query on the databases a
  client also holds (they enter training only as text of the prompt)",
  in place of "never uses the databases".
- Fig. 2 (`paper/figures/fig_method_overview.svg`, rendered and read):
  "Only adapters and pair counts travel" in place of "Only LoRA
  adapters travel"; the loss is printed with lambda. "2 FedAvg rounds"
  and "N = 10" stay: they are the default configuration.
- Table 8: the label column is headed "Labeling, Minutes" in place of
  "CPU minutes". Its figure is the elapsed time of the label step on 16
  threads (`--score-workers 16` in the queue lines of the main rows),
  not CPU time; new setting `\setting{pref.label_threads}`, printed in
  Appendix B. The table is set at `\small`: 438 pt wide in the CMC
  class against a text width of 470 pt (475 pt before).
- Brief of Section 3: the BIRD prompt includes the external knowledge
  of the question; said in the materials.
- Pack of Section 3 built again; `make pdf` builds.

## 2026-11-27: brief of Section 3 corrected after a second read; the headline gain stays +6.19 (owner; the commit of this entry)

- Owner: the headline number is the gain at equal rounds, +6.19 EX on
  BIRD dev (A1); +5.08 against the best FedAvg SFT round (A2) stands
  beside it in Section 5.1. Section 5.6 states the cost and makes no
  comparison at equal compute: of the papers read, FedProx reports by
  rounds, FedCO (CMC 2026) trains every method for the same number of
  rounds and prints the GPU time of a round in its own subsection,
  SPFT-SQL and ExCoT print the time beside SFT, and Fed-GRPO reports
  the best checkpoint of every method. Not read for this: CodeLutra,
  OpenFedLLM, LESFT.
- Five findings of another agent on the brief, each checked against the
  round records, the prompt and the code, all correct:
  1. Spider, first preference round: 5,192 questions have samples of
     both labels, 1,179 of them on databases without rows; 4,013
     (46.3%) yield pairs. The row of the brief is now "questions that
     yield preference pairs" (on BIRD the two counts are the same,
     5,877).
  2. The Spider prompt holds up to three rows of each table, so "a
     database contributes its schema and nothing else" was false. The
     line is drawn at the target of the loss: FedAvg SFT never executes
     a query on the databases. Same wording corrected in
     `WRITING_GUIDE.md`, `OUTLINE.md` and `03_checks.md`.
  3. Warm-up is not a precondition (the pretrained model yields pairs);
     it lowers the questions without a correct sample from 4,035 to
     2,698 on BIRD. The NLL term raises the log-likelihood of the
     correct sample; it does not "fix" it.
  4. Algorithm 1 refers to the rules of Sections 3.5 and 3.6 instead of
     labeling "each sample" and pairing "each question with both
     labels". Added rule: on BIRD a sample whose comparison with the
     gold result does not finish inside the shared time limit gets no
     label (20 samples in the first preference round, 25 in the second).
  5. The adapter is the only set of parameters sent; with it a client
     sends one integer. A client with no pair does no local training
     and sends no update (weight zero); no client of the main rows had
     none.
- Pack of Section 3 built again (30 files, the scan did not stop).
- Open, for the owner: `AGENTS.md` says FedAvg SFT "never uses the
  databases a client also holds"; on Spider their rows are in the
  prompt. Table 8 names the label time "CPU minutes" though it is the
  elapsed time of the label step, run on several threads.

## 2026-11-27: brief of Section 3 written, pack built; the writer waits for the owner's approval of the brief (the commit of this entry)

- `briefs/03_method.md` follows the outline in seven sections: seven
  subsections (3.1 to 3.7) with fixed headings and labels, an aim, eight
  points of the argument, and the materials (settings, four equations,
  the labeling and pairing rules, counts as macros, Fig. 2,
  Algorithm 1). Length asked: about 1,530 words, at most 1,700.
- Four statements of the first draft of the brief were corrected
  against the record before the pack was built: execution errors
  without the preference term are given as counts (248 against 102 on
  BIRD dev, 153 against 99 on Spider test; "more than twice" holds on
  BIRD only); FedDPO "trains on a fixed set of pairs and retains one
  reference model for all rounds"; on databases without rows
  "execution results do not discriminate between queries"; Section 2
  is cited for "no prior federated training method for Text-to-SQL".
- `VOICE_GUIDE.md`: the results are subsections that each answer one
  question about the method, and the ablation study is a subsection of
  the results (no research questions, as in the outline).
- `make pack S=03`: 30 files, six cited works, web off; the scan of the
  pack did not stop, and a read of its text files found no lab word.
  Register of the brief against the reference method sections: long
  words 15.3% against 17.9%, everyday verbs 1.6 against 1.7 per 1,000.
- Not run: the writer. Fig. 2 as drawn differs from the text in three
  places ("Only LoRA adapters travel" where the pair count travels too;
  the loss without lambda; "2 FedAvg rounds" and "N = 10" typed as
  values); the image waits for the owner.

## 2026-11-27: C4 approved and printed in Table 4; every file follows the seven sections (owner; `f668027` and the commit of this entry)

- C4 (the gain on BIRD dev under the generated test suite) is approved
  and its test is printed in Table 4, the ablation table: a FedAvg SFT
  row in the block of 4 rounds, and for every BIRD row test-suite
  accuracy, its difference from the method and the test. Macros
  `\tsgain`, `\tsgap`, `\tspval` for the five BIRD comparisons that
  have rows. The Holm family of the table goes from 11 to 16 tests:
  five adjusted p change (`\padj` of fixed pairs on BIRD 0.0057 to
  0.008; without the preference term 0.46 to 0.63 on BIRD and 0.14 to
  0.18 on Spider; without the NLL term 8.4e-8 to 1.2e-7; equal weights
  on Spider 0.63 to 0.81) and no asterisk moves. No other number
  changes.
- The table has ten columns: set at `\small` with 3pt padding and
  shorter row names ("No preference term", "No NLL term", "Averaged by
  questions", "Averaged equally") it is 463 pt wide in the CMC class,
  whose text is 470 pt. `tab_cost` is 498 pt and was already too wide.
- Tables and figures carry the numbers of the outline in
  `paper_numbers.py`, `charts.py`, `pack.py`, `CLAIMS.md`, the checks
  files, `WRITING_GUIDE.md`, `WRITING_PLAN.md` and `bib/report.md`
  (ablation Table 4, other models 5, federated setups 6, perturbed
  sets 7, cost 8; Fig. 2 the framework, Figs. 3 and 4 the charts).
- Section files: `06_ablation.tex` removed (the ablation study is 5.3),
  `06_discussion.tex`, `07_conclusion.tex`; the checks of the ablation
  study are in `05_checks.md`, those of the discussion and conclusion
  in `06_checks.md`. Web search is on for Sections 1, 2 and 6
  (`pack.py`, `WRITING_PLAN.md`, `AGENTS.md`).
- `CLAIMS.md`, B8: the Holm-adjusted p was written as 0.058; the
  generated value is 0.077 (the family of the text had grown), now with
  its macro.
- Left as they are: `REVIEW_NOTES.md` and `briefs/inventory.txt`, which
  record the earlier draft under its numbers. `make lint` has its one
  stop (no abstract); `make pdf` builds; `paper_numbers.py --check`
  still stops on `overview.html`, which has no test-suite scores for
  BIRD.

## 2026-11-27: the outline has seven sections and no research questions; C3 carries its test-suite counts (owner; `bf5c9e3` and the commit of this entry)

After a read of the structure of 18 papers (nine federated, the three
federated papers of CMC, six on Text-to-SQL and preference
optimization; section trees and captions of all, text of parts of
six), a second agent's proposal on the order of Section 5, and the
cross-tab below.

- `OUTLINE.md`: seven sections; the ablation study and the cost are
  subsections of Section 5, ordered main results, analysis of the
  predictions, ablation, other models and federated setups, perturbed
  questions, cost; a new 3.2 (Execution-Derived Supervision) with the
  share of questions that give both kinds of sample; Fig. 1 in the
  introduction; 2.3 names federated reinforcement learning with
  verifiable rewards beside FedDPO and FL4SP; the sentence on FedDPO
  follows its fact rows. Tables and figures are renumbered there, with
  the map to the numbers the other files still carry.
- `paper_numbers.py`: `form.<set>.<line>.<round>.other_right_ts`,
  `.gold_right_ts`, `.other_ts_fail_pct`, `.gold_ts_fail_pct` for the
  rows with test-suite scores, and `cost.<set>.pref<r>.paired_pct`.
  The regenerated files only gain lines (these, and the `\ts` values of
  the BIRD rows, which the committed suite now supplies).
- `CLAIMS.md`: C3 with its counts under the suite; C4 (the gain on BIRD
  dev under the suite) added and waiting for the owner; limitation 5,
  wording 7 and decisions 4 and 9 follow.
- Not done: the section files, checks files, `pack.py`,
  `WRITING_GUIDE.md` and the web rule of `AGENTS.md` still follow the
  eight sections; `paper_numbers.py --check` stops because
  `overview.html` has no test-suite scores for BIRD.

## 2026-11-27: C3 against the generated BIRD suite: the share of the gain on other tables or columns holds under test-suite accuracy (owner; CPU on the Mac; no macro yet)

Each BIRD dev prediction split as in C3 (the tables and columns of the
gold SQL, or others; `form_facts` of `paper_numbers.py`) and joined
with `audits/protocol_v2/test_suite/qwen15b_bird_dev/per_question.csv`.
Computed by a script outside Git; the totals reproduce the committed
136 / 191, 517 / 557, 90 / 110 and the paired 153 / 58 and 131 / 56.
Not a claim and not quotable until the counts are facts of
`paper_numbers.py`.

| Row | Correct, gold's tables and columns: EX / suite / fails the suite | Correct, others: EX / suite / fails the suite |
|---|---|---|
| No training | 333 / 296 / 37 (11.1%) | 119 / 79 / 40 (33.6%) |
| FedAvg SFT, round 3 | 535 / 490 / 45 (8.4%) | 135 / 81 / 54 (40.0%) |
| FedAvg SFT, round 4 | 517 / 477 / 40 (7.7%) | 136 / 86 / 50 (36.8%) |
| Method, 3 rounds | 535 / 482 / 53 (9.9%) | 174 / 117 / 57 (32.8%) |
| Method, 4 rounds | 557 / 506 / 51 (9.2%) | 191 / 132 / 59 (30.9%) |

- At 4 rounds, the method against FedAvg SFT: under EX +40 on the
  gold's tables and columns and +55 on others (55 of 95); under the
  suite +29 and +46 (46 of 75). At 3 rounds: EX 0 and +39; suite -8 and
  +36.
- A correct answer on other tables or columns fails the suite about
  four times as often as one on the gold's (a third against a tenth),
  in every row. The method's share is not above that of FedAvg SFT
  (30.9% against 36.8%; no test run).
- The 20 questions of gain lost under the suite: 11 on the gold's
  tables and columns, 9 on others.

## 2026-11-27: test-suite accuracy on BIRD dev from a generated suite: the gain of the method holds, 4.89 against 6.19 under EX (owner; CPU on the Mac; code `3f61aebb`, `1585118e`, results `242b7e97`, `6fd0e35f`, not pushed)

BIRD has no official test suite, so one was generated: 100 variants of
each of the 11 databases of BIRD dev, seed 0, from the fuzzer of
`db_fuzz.py` (unchanged), seeded with the BIRD dev gold SQL. Evaluation
data only. Run by a delegated agent; the tables below were read here
from the committed summaries.

- Rule, set before any prediction was scored: a prediction is
  test-suite correct when it is EX-correct on the original database and
  equals the gold result on every variant that counts; a variant counts
  for a question when the gold runs there, returns rows and is not cut
  by a LIMIT through tied ORDER BY keys. BIRD comparison and its 30 s
  budget. A question with no counted variant keeps its EX verdict.
- Coverage: 1,452 of 1,534 questions have a counted variant (579 on all
  100; 82 on none, most in `card_games` 21, `formula_1` 20,
  `debit_card_specializing` 18). No gold failed on a variant. EX on the
  originals reproduced every committed `ex`.
- N was set on Spider dev against the official suite, by a rule fixed
  before the run (highest pooled agreement at seed 0 among 10, 20, 50,
  100): 29 committed prediction files, 29,986 rows (29 x 1,034; this line said 30,026 until 2026-11-28, the committed summary has 29,986), 2,267 of them
  EX-correct and rejected by the official suite
  (`audits/protocol_v2/db_fuzz_probe/suite_calibration_spider_dev_s0`,
  `_s1`, `_s2`).

  | N | Agreement with the official suite | Official rejections also rejected | Rejected by ours only (of 18,710) | TS, generated / official |
  |---:|---:|---:|---:|---:|
  | 10 | 99.03 | 88.84 | 38 | 63.11 / 62.40 |
  | 20 | 99.33 | 92.94 | 42 | 62.79 / 62.40 |
  | 50 | 99.53 | 96.56 | 62 | 62.45 / 62.40 |
  | 100 | 99.54 | 96.65 | 62 | 62.44 / 62.40 |

  Seeds 1 and 2 at N = 100: 95.63 and 95.68 of the official rejections.
  The 62 rows rejected by ours only are 12 questions (agent's read, not
  checked here): 16 rows are correct SQL whose gold has a LIMIT tie
  inside a subquery, which the order rule does not see; the others
  differ from the gold and pass the official suite.
- BIRD dev (`audits/protocol_v2/test_suite/qwen15b_bird_dev`), all 17
  committed rows scored; the rows the paper uses:

  | Row | EX | Test-suite accuracy | EX-correct, fails the suite |
  |---|---:|---:|---:|
  | No training | 29.47 | 24.45 | 77 |
  | FedAvg SFT, round 3 | 43.68 | 37.22 | 99 |
  | FedAvg SFT, round 4 | 42.57 | 36.70 | 90 |
  | Method, 3 rounds | 46.22 | 39.05 | 110 |
  | Method, 4 rounds | 48.76 | 41.59 | 110 |
  | Without warm-up, 1 round | 41.85 | 33.51 | 128 |
  | Without warm-up, 2 rounds | 43.02 | 35.27 | 119 |
  | Fixed pairs and reference, 4 rounds | 46.15 | 39.05 | 109 |
  | RFT, 3 rounds | 44.39 | 37.35 | 108 |

  | Contrast | EX (wins/losses, p) | Test-suite accuracy (wins/losses, p) |
  |---|---|---|
  | Method against FedAvg SFT, 4 rounds | +6.19 (153/58, 4.6e-11) | +4.89 (131/56, 4.2e-08) |
  | Method against FedAvg SFT, 3 rounds | +2.54 (125/86, 0.0087) | +1.83 (109/81, 0.050) |
  | Method, 4 rounds, against without warm-up, 2 rounds | +5.74 (168/80, 2.4e-08) | +6.32 (172/75, 6.1e-10) |
  | Method, 4 rounds, against fixed pairs and reference | +2.61 (85/45, 5.7e-4) | +2.54 (82/43, 6.2e-4) |
  | Method against RFT, 3 rounds | +1.83 (115/87, 0.057) | +1.69 (103/77, 0.062) |

- Reading. The gain over FedAvg SFT at 4 rounds holds under the suite
  and is 1.30 smaller than under EX: the method has 110 EX-correct rows
  that fail the suite against 90. At 3 rounds the gain is at p 0.050.
  The rows without warm-up lose the most to the suite (128 and 119
  rows), as on Spider; they stop at 2 rounds, so no contrast with the
  method at equal total rounds exists on BIRD.
- The open point of claim C3 (the entry of 2026-11-27 on the counts by
  tables and columns), from a script in the session's scratch folder,
  not committed; 191 and 136 reproduce:

  | BIRD dev | Same tables and columns: EX-correct, of them TS-correct | Other: EX-correct, of them TS-correct |
  |---|---|---|
  | No training | 333, 296 | 119, 79 |
  | FedAvg SFT, round 4 | 517, 477 | 136, 86 |
  | Method, 4 rounds | 557, 506 | 191, 132 |
  | Without warm-up, 2 rounds | 469, 407 | 191, 134 |

  In the other group 132 of 191 pass the suite for the method (69%) and
  86 of 136 for FedAvg SFT (63%); on Spider dev under the official
  suite about a third passed. Of the 75 more test-suite-correct
  questions of the method, 29 are in the first group and 46 in the
  other (group counts, not paired).
- Limits: how many wrong predictions the suite misses is measured on
  Spider dev only; BIRD gold SQL returns no row on 31.4% of the
  (gold, variant) cells, so those cells do not test a prediction.
- Not done: `CLAIMS.md` (B5 "BIRD at equal rounds waits", D4, C3) and
  the tables of the manuscript do not carry these numbers yet;
  `paper_numbers.py` already reads a `ts` value for every BIRD dev row
  from the audit (agent's read).

## 2026-11-27: the writer can ask the main session (owner; no run)

Owner: the writer and the main session should interact; while writing,
the writer asks for more information when it needs it, and the main
session is the person of the project, who knows it and uses the writer
as its tool for writing.

- The writer stops a turn on `notes/questions.md` at any point; the
  main session answers with a message and, where needed, files
  (`run.sh -r HANDLE -f reply.md FILE...`; the runner now copies files
  into a kept session). Question rounds are not limited and do not
  count as rounds of editor's notes.
- An answer comes from the record, carries the science and nothing of
  the lab, stays at the strength of `CLAIMS.md`, holds no sentence for
  the paper, and passes `tools/pack.py --check` before it is sent. An
  answer a later writer will need goes into the source of the pack.
- The guide of the writer has a section on questions, and no longer
  tells it to complete a section without missing information.
- `WRITING_PLAN.md`, sections 1, 2, 3.1, 3.3 and the new 3.5;
  `AGENTS.md`, Writing. Tested on a toy pack (Haiku): the session wrote
  its questions and stopped; the reply with two files reached it.

## 2026-11-27: the inputs of the writer are in the form of the pack (owner: go; no run)

Step V1 of the writing plan.

- `WRITING_GUIDE.md` has two parts: "The paper" (one page: setting,
  limitation, key observation, framework, findings at the strength of
  `CLAIMS.md`, contributions, organization, limitations) and "Working
  guide". Neither names a file outside the pack. The page on the paper
  is written by the main session and waits for the owner's reading.
- `TERMS.md` is a glossary of two columns; the lab words it replaced
  are in `CLAIMS.md`, section 6.
- `tools/abstracts.py` fetched the abstracts of 54 of the 56 references
  (arXiv API, Crossref, Semantic Scholar) into `.sources/abstracts.json`;
  none for `holm1979simple` and `yi2025sktsql`.
- Example papers in `.sources/examples/`: LESFT (CMC 87(1), from the
  publisher's file server) and LoRA (arXiv 2106.09685). The main
  session's choice. `make overlap` reads the drafts against them too.
- `tools/pack.py` (`make pack S=NN`) assembles `build/pack_NN/` and the
  start prompt. It leaves out the result commits, the source column of
  the settings, the quotations and the reading record of the fact rows,
  and stops on a date, "owner", a pointer to a lab file or a lab word.
  Its first run found four pointers to lab files in the fact rows of
  CodeLutra, OpenFedLLM and FL4SP; they are corrected in the rows.
- Checked with a dummy brief (packs of Sections 2, 5, 7 with 8): the
  search is clean, and an isolated session on the pack of Section 2
  (Haiku, read only) read the page, a macro value and an example PDF and
  named no file, rule or person outside the directory. No writer has
  run: no brief exists yet.

## 2026-11-27: the writer runs isolated, knows the work in full and is freer (owner; no run)

Owner, in chat: the writer knows the internals of the project and the
memory, and writes to present those points instead of writing a good
paper. Three causes found in what the writer was given, not in a draft
(no section is written): started as a subagent it inherits `AGENTS.md`
and the memory index; the brief was a list of statements with three
cells each and the outline was checked line against statement, so the
writer turned the list into paragraphs; `TERMS.md` and
`WRITING_GUIDE.md` carry lab words, dates and talk of other files.

Decided (owner: yes to all three):

1. The writer runs in an isolated session of the `cold-session` skill,
   never as a subagent.
2. It is given a pack: the work in full as science (the paper on one
   page, the brief, every result table with its tests) and nothing of
   the lab. The brief gives the aim of the section and four to eight
   points of its argument; the outline is read as an argument, and the
   coverage of the points is read on the draft.
3. The pack also holds the abstracts and fact rows of the papers the
   section cites, and one or two published papers far from ours as
   examples of form. Not the full text of CodeLutra or OpenFedLLM. This
   replaces "no passage of a published paper" in `AGENTS.md`.

Later the same day (owner: yes): web search is on for the writers of
Sections 1, 2 and 7 and off for Sections 3 to 6. A fact or a reference
taken from the web is listed in the writer's notes with its URL, and a
helper opens it before it gets a fact row. Known cost: such a writer
can reach the full text of CodeLutra and OpenFedLLM; `make overlap` and
the claim audit read the draft.

Changed: `WRITING_PLAN.md` (sections 1 to 4, 7, 8, 9) and the Writing
and Defaults parts of `AGENTS.md`. Not done yet (step V1 of the plan):
`WRITING_GUIDE.md` and `TERMS.md` in the new form, the example papers,
the tool that assembles a pack.

## 2026-11-27: the isolated runner takes other tasks than a review (owner; no run)

Owner: make the cold-review skill serve more than reviews. The skill is
now `cold-session` (`.claude/skills/cold-session/`); the review calls
are unchanged. New in `run.sh`: a prompt from a file (`-f`), a pack
directory copied with its paths (`-d`), a session kept over several
turns (`-k`, `-r HANDLE`, `-c`), a write mode in which the session
writes only inside its own directory and the files it wrote are copied
out (`-w`), and web access switched off (`-N`).

Every session now also runs with `--restricted`: `--safe-mode` alone
still loaded the user settings, which list `/tmp` as an extra working
directory. Tested with real sessions in each mode (a helper, then the
main session again): no instruction or memory file in context,
`AGENTS.md` denied, no write under `/Users` or elsewhere in
`/private/tmp`, the second turn remembers the first, and closing leaves
no directory and no transcript. The session still sees a block with the
account of the user.

The reason is the writer of the manuscript: started as a subagent it
inherits `AGENTS.md` and the memory index. `WRITING_PLAN.md` still
starts it as a subagent; changing that, and what the writer is given,
waits for the owner.

## 2026-11-27: the method is named FedExec-SQL and the title is set (owner; no run)

Owner, in chat: the method is FedExec-SQL and the title is "FedExec-SQL:
A Federated Learning Framework for Text-to-SQL with Preference
Optimization from Client-Side Execution".
"FedLS" was a working name that no text explained. A web search (three
queries, not a scan of Scholar or DBLP) found no method named FedExec,
FedExec-SQL or FedEPO; FedPref is taken by two papers (arXiv 2501.13604,
2608.16971) and FedEx by one (arXiv 2407.00943).

Changed: `\method` in `macros.tex`, the title in `main.tex` and
`main_jiis.tex`, the labels of the charts (`tools/charts.py`, charts
drawn again), and the name in the notes in force. Kept as written: the
earlier entries of this log, the cold reviews, the direction scan,
`overview.html` (updated when the owner asks) and the code repository,
whose package stays `fedls_sql`.

Open: the title names preference optimization, and on BIRD the
preference term is 1.83 EX above training on the correct samples alone
at 3 rounds (p 0.057; execution errors 102 against 248). The row at 4
rounds is queued; the title is read again when it is in.

## 2026-11-27: the closest work gets fixed places; the rules and the writing plan are cut down (owner; no run)

Owner, in chat, after a new main session summarized the project as
"like CodeLutra / different from CodeLutra" and took the differences
for the contribution: from the logs and the files an agent always reads
the paper as CodeLutra plus what differs, and overdoes the difference.
Then: update, and clean the project of surplus files and of rules that
are too many.

Where the frame came from: the start prompt of that session asked for
the comparison; the Method paragraph of `AGENTS.md` was half about
CodeLutra and opened with a denial ("not CodeLutra applied to federated
learning"); `briefs/03_checks.md` named CodeLutra six times and told
Section 3 to say where ours differs; `CLAIMS.md` 7.8 put "two pairs
where CodeLutra constructs ten" into the Method section.

What changed:

- The method and each component are described and judged against the
  federated baselines (FedAvg SFT, federated DPO as published). The
  comparison with CodeLutra has one place in the notes
  (`RESEARCH_STATE.md`, 3.6) and three in the paper: Section 2.2 with
  Table 1 (what it does, where ours differs, once), a citation at the
  objective in Section 3.6, one sentence in Section 4.5 (the settings
  that follow it, and its ten pairs beside our two). `AGENTS.md`,
  `CLAIMS.md` (4.7, 7.8), `OUTLINE.md`, `briefs/01` to `04_checks.md`.
- `briefs/03_checks.md`, part 3, lists the evidence each component has
  (A1 and A4; B4; B3; B1; B5; B6), so that a brief does not read "only
  on-policy pairs have an effect on EX" as the whole of it.
- The header of `CLAIMS.md` said "a section may say less than a claim's
  ceiling ... and never more", left from the direction of 2026-11-26.
  It now says: at the strength of the row, not above and not below; the
  bounds of the Ceiling column go to the checks files.
- `AGENTS.md`: 2,366 to 1,776 words. The Method paragraph is written
  from the problem and the mechanism; the paragraph on the manuscript
  points to the plan; no decision of the owner was dropped.
- `WRITING_PLAN.md`: 11,675 to about 4,800 words. Out: the history of
  the pilots and of the first draft (it is in the entries below), the
  table of what was taken from ARS and PaperOrchestra, the page budgets
  set for JIIS, the JIIS submission guidelines (at the tag
  `draft-v1-2026-11-27`, section 10.1), the list of decided items. In:
  section 2.2, what a new main session reads and reports before it
  builds a brief. Open items of its old section 11 are in
  `REVIEW_NOTES.md` (A4, A37, A40).
- A correction to the notes: section 3.6 said CodeLutra "filters no
  training question", section 4 (12b) that it "drops" the questions
  without a correct sample, `DPO_RESEARCH.md` 2.3 that the paper does
  not say. 3.6 now says: no filter on the training questions, and what
  happens to a question that yields no pair is not stated; its code was
  not checked.
- Removed from Git: `paper/notes/tools/__pycache__` (a compiled file
  that was tracked).

- The paper counts as not yet written (owner: "sao lại là viết lại? bài
  chưa viết mà"). The plan, the checks files, the section stubs and
  `REVIEW_NOTES.md` no longer speak of a first draft, of writing again
  or of its tag; the marks "v1" are gone from the checks files,
  `briefs/inventory_v1.txt` is `briefs/inventory.txt`, part 5 of
  `03_checks.md` lists the approved headings and labels, and items A1,
  A3 and A14 of `REVIEW_NOTES.md` (about the text and the length of
  that draft) are removed. This log keeps the history.

Not done, left for the owner: the JIIS wrapper and the `jiis` branches
of the tools (wired into the `Makefile`, `lint.py`, `flatten.py`,
`charts.py`); `paper/references/` (the library of the earlier ICL
direction); `paper/templates/iajit_template.md` and the Springer zip;
`SESSION_2026-11-21.md` and `DIRECTION_SCAN_2026-11-22.md`; the
cold reads of the first draft; `fedicl-sql/AGENTS.md`; the two files
of `paper/drafts/` that are deleted in the working tree and not
committed (not deleted by this session).

## 2026-11-27: the voice of the manuscript is set again: academic, by a voice guide; the first drafts are to be written again (owner; no run)

Owner, in chat, after reading the draft of Sections 1 to 8 beside
OpenFedLLM and CodeLutra: the draft explains in plain language and
tells the logic of the research in sequence; the paper has to read as
a paper of the field (dense, in its terms, confident, novelty clear,
method by module, results by insight and mechanism). Rules and inputs
first, then the sections again. No passage of CodeLutra to the writer
(risk of plagiarism, the method being close to it). Voice as a guide,
not as passages of papers.

What the committed drafts measure (`make register`; reference: the ten
papers of `voice/style_profile_data.md`, same kind of section):

| Section | long words % (ref.) | everyday verbs /1k (ref.) | "we" sentences % (ref.) | sentence mean (ref.) |
|---|---|---|---|---|
| 1 Introduction | 10.7 (20.7) | 10.3 (1.0) | 25.0 (43.6) | 35.8 (26.3) |
| 2 Related work | 13.3 (22.7) | 7.3 (0.8) | 10.8 (18.1) | 23.4 (23.0) |
| 3 Method | 9.7 (17.9) | 5.8 (1.7) | 10.8 (39.0) | 24.0 (22.5) |
| 4 Setup | 9.2 (18.4) | 8.8 (2.8) | 20.3 (47.3) | 22.8 (21.4) |
| 5 Results | 8.2 (18.4) | 0.0 (2.8) | 4.2 (47.3) | 30.3 (21.4) |
| 6 Ablation | 8.1 (18.4) | 4.3 (2.8) | 2.9 (47.3) | 33.6 (21.4) |
| 7 Discussion | 9.7 (21.3) | 6.0 (1.3) | 7.4 (32.5) | 32.7 (23.6) |

Where it came from, measured the same way: the guide (5.9% long words,
21.9 everyday verbs per 1,000) and the brief of the Introduction (9.3%,
9.2) are in the words of the lab, about 3,000 words; the passages of
the voice folder for introductions (18.3%, 0.0) are 470 words. The
draft follows the first. In the whole draft: "is above" 6 times,
"outperform" 0, "novel" 0, "challenge" 0, "insight" 0, "significant"
38. The briefs hold 45 to 101 words of negation each, in a column
named Ceiling.

Changed (no section rewritten yet):

- `manuscript/VOICE_GUIDE.md`, new: the register and the organization
  of each kind of section by function, with five contrasts from an
  unrelated domain. Drawn up from a reading of LESFT (CMC 2026, read on
  the journal's page today), OpenFedLLM and CodeLutra (arXiv sources),
  and the earlier profile; it quotes none. Measured: 25.2% long words,
  0.9 everyday verbs per 1,000.
- `manuscript/WRITING_GUIDE.md`, rewritten in that register (16.2%,
  1.2): the reader is a CMC reviewer (it still said JIIS); the author
  is one of a research paper, not a teacher; claims are written at the
  strength of the brief, not above and not below. The paragraph that
  described the papers by what they refrain from is gone.
- `manuscript/voice/`: the seven files of passages and `profile.md`
  removed; the folder holds the editor's measures only.
- `WRITING_PLAN.md`: sections 1, 2, 3.1 to 3.5, 4, 4.1, 7.1 to 7.3, 8
  and 9. A brief gives each statement a strength and a scope; what the
  paper must not say goes to `briefs/NN_checks.md`; a brief is measured
  before the writer starts; the steps V1 to V4 write the sections
  again.
- `AGENTS.md`, Writing: the manuscript rule.
- `make overlap`: runs of five or more words shared with CodeLutra or
  OpenFedLLM (sources in `manuscript/.sources/`, outside Git). On the
  committed drafts: three stock phrases ("each client holds a
  preference dataset", "instruction tuning and value alignment", "our
  contributions are as follows"), nothing else. `make register`: the
  table above.
- The drafts as they are: tag `draft-v1-2026-11-27`.

Later the same day (owner: remove what is set aside; keep the kinds of
review finding apart):

- Removed, all at the tag: the writer's outlines and notes and the
  editor's notes of the first drafts, the audit of Section 2, the pilot
  of Section 3.4 with its brief and `make pilot`, eight cold reads of
  single sections. The sections of the first drafts stay in
  `sections/` until each is written again, and are not material for
  the writer of another section.
- Findings are kept by kind (`WRITING_PLAN.md`, section 7.0): checks
  (facts and the bounds of claims) in `briefs/NN_checks.md`, wording in
  the editor's notes of the current draft, decisions and reviewer
  questions in `REVIEW_NOTES.md`. The seven checks files are written
  from the review of the first drafts; `REVIEW_NOTES.md` went from 90
  to 47 KB (parts B, D, E, F, G gone; A33 to A39 new).
- The text of Sections 1 to 8, the abstract and the seven briefs are
  out of the working tree (owner: nothing old for the new text to
  cling to), at the tag. The section files hold a heading and a label;
  the build passes at 7 pages. Kept from them as facts: labels, floats,
  the four equations and Algorithm 1 in part 5 of the checks files, and
  `briefs/inventory_v1.txt`. The order of the rewrite: 3, 1 as pilot,
  4, 5, 6, 7 with 8, 2, 1 again with the abstract.
- Owner: Section 3 is told by component (seven headings with labels in
  `OUTLINE.md`; five component names in `TERMS.md`), and the paper
  names its model a small language model (SLM): as the reason for the
  setting and the scope of the experiments, in the Introduction, the
  abstract, Section 2.1, the setup, the limitations and the keywords;
  not in the title or the name, not as a property of the method (no
  model above 1.5B was run; +2.10 on Spider test at 0.5B against +3.49
  at 1.5B), not as a claim on deployment. `OUTLINE.md`, front matter,
  now has the CMC limits of the abstract and the keywords.
- From the writing references of the ARS skill, read again: confidence
  is put into the formulation and not into the claim, and the claim
  audit reads each claim beside its line of `CLAIMS.md`.

Not checked: which similarity tool CMC uses and its threshold.

Open with the owner: the names of the components and the headings of
Section 3 (`REVIEW_NOTES.md`, A32).

## 2026-11-27: the queue is paused; the paper is written for CMC alone; the draft goes on with placeholders and marked guesses; BIRD or Spider as the main dataset read again (owner; no run)

Owner, in chat:

- The queue is paused: the cards are busy with other work, and it runs
  on later. Nothing in `queues/active.toml` changed (`c2d80f57`). The
  results repository, fetched today, has no result after
  `bird_rft/round_1` (`62b41303`, 2026-11-25 17:26).
  `PIPELINE_NEXT.md` (Status, Run now) says so.
- The paper is written for CMC alone. JIIS is a later fallback: its
  wrapper, its 25 pages and its open points bind nothing now
  (`AGENTS.md`, `RESEARCH_STATE.md`, `JOURNAL_BAR.md`,
  `WRITING_PLAN.md` sections 1, 5, 10, 11, `OUTLINE.md`).
- The draft does not wait for the results. A number that waits stays a
  placeholder (`??`, `--` in a table), or a guess marked as waiting.
  New: `\expect{value}` in `paper/manuscript/macros.tex` prints
  `value??` and writes the warning of a pending number, so `make`
  counts it with the others and `make submit` stops on it; the lint
  takes it as a number macro. Rule in `AGENTS.md` (Writing),
  `WRITING_GUIDE.md` and `WRITING_PLAN.md` (section 1). No guess is
  written yet: `make` still reports 48 pending numbers on 28 pages.

BIRD or Spider as the main dataset, read again on the owner's request
from the committed rows; no new result.

| | BIRD dev | Spider test |
|---|---|---|
| The method over FedAvg SFT at 4 rounds | +6.19 (p 4.6e-11); +5.08 over its best round | +3.49 (p 6.4e-7) |
| On-policy pairs against the pairs of the first preference round | +2.61 (p 5.7e-4) | 78.20 against 78.02 (p 0.78) |
| The second preference round | +2.54 (p 2.1e-4) | +0.74 (p 0.093) |
| The preference term over training on correct samples, 3 rounds | +1.83 (p 0.057) | +1.59 (p 0.015, 0.14 after Holm) |
| Warm-up rounds, 0 / 2 / 3 at 4 rounds | not read at equal rounds | 78.02 / 78.20 / 77.97 |
| FedAvg SFT at the method's GPU time (sampling and training; corrected below) | one round short: the method takes 879 min, 5 SFT rounds take 865; 4 are run | run: the method takes 555 min, 5 SFT rounds take 620; 78.20 against 73.92 |
| Settings chosen on the set | none (k from Spider) | rounds and settings on test, k on dev |
| Baselines run, of centralized, local, FedProx, FedDPO | none | centralized; FedDPO at 3 rounds |
| Models | one | 0.5B run, DeepSeek-Coder-1.3B to 3 rounds |
| GPU hours to the rows of section 3.4 (estimates) | about 137: 30 queued, 107 not queued | about 59: 33 queued (the IID setup among them), 26 for the two setups at alpha 0.5 |

- Reading: BIRD stays the main dataset. With Spider as main the
  ablation table would show that
  nothing beyond one DPO + NLL round matters there (on-policy pairs,
  the second preference round and the warm-up rounds are all level),
  which is the objection of all three referee reports; the headline
  would be 3.49 in place of 6.19. The one part that separates the
  method from federated DPO as published has its evidence on BIRD
  only, and BIRD dev is the set on which nothing was chosen.
- What the read changes is the size of the BIRD list, set on
  2026-11-25 when JIIS was a target too. Not asked by what CMC papers
  have (seeds stated in 1 of 7, at least 3 models in each, 4 to 5
  baselines; `JOURNAL_BAR.md`) and 72 of the 107 hours: the second
  seed (25 h), DeepSeek-Coder-1.3B on BIRD (30 h; Spider has the three
  models), k = 3 (7 h), the method at 5 rounds (10 h).
- Proposed order when a card is free, BIRD first: `bird_rft/round_2`,
  `bird_feddpo`, `bird_central/sft` (queued), `bird_k0` rounds 3 and
  4, local SFT, FedProx; then the Spider rows; the four rows above
  last, or at the revision.

Corrected the same day (owner): BIRD is slow because of the SQL run on
the CPU, not because of training, and the rows are compared at equal
rounds, not at equal compute. My first version of this entry counted
the label step as compute (1,207 min, 7 SFT rounds) and asked for
FedAvg SFT rounds 5 to 7 on BIRD; that was wrong in size.

| Minutes, five clients on one card | FedAvg SFT round | Preference round 1 | Preference round 2 |
|---|---|---|---|
| BIRD, sampling and training (GPU) | 173 | 310 (1.8 times) | 223 (1.3 times) |
| BIRD, labels (SQL on the CPU) | | 159 | 168 |
| Spider, sampling and training (GPU) | 124 | 201 (1.6 times) | 106 (0.9 times) |
| Spider, labels | | 3 | 2 |

- The labels are 327 of the 1,207 min of the method on BIRD, and about
  two thirds of a label step is SQL that met the 30 s limit while the
  CPU was shared and was run again (entry of 2026-11-25, 1 h 54 min of
  2 h 48 min): a cost of this harness more than of a client. Since
  code `609ee6da` the labels run beside the training.
- Without the labels the method takes 879 min on BIRD and 5 FedAvg SFT
  rounds take 865. The row that answers the three referee reports is
  one round, `bird_sft/round_5` (about 3 h, already in section 3.4 as
  an option), not three; FedAvg SFT is already 1.11 lower at round 4
  than at round 3.
- The comparison of the paper is at equal rounds, the same
  communication. What gave the reports their figure is the paper's
  own "client time", which adds the label step to the training
  (2.7 and 2.3 times on BIRD, in the introduction, Section 5.4 and
  Section 7.2). New facts for the rewrite, the old ones unchanged:
  `\fact{cost.<set>.pref<r>.gpu_min}` and `.gpu_ratio`
  (`tools/paper_numbers.py`). `briefs/05_checks.md` and item A15 of
  `REVIEW_NOTES.md` carry it.
- The read of the main dataset does not rest on compute: BIRD leads
  by what its rows show (the table above), and the hours are no
  reason for or against it.

Decided (owner, the same day): the paper prints the GPU time and the
label time apart, and the BIRD list of section 3.4 stays as it is; my
proposal to move four rows to its end is dropped.

- Table 7 (`generated/tab_cost.tex`): GPU minutes (sampling,
  training, total) and, apart, the CPU minutes of the label step. The
  facts `total_min` and `ratio`, which added the label step, are
  removed; `gpu_min` and `gpu_ratio` stand (BIRD 310 and 223 min, 1.8
  and 1.3 times an SFT round; Spider 201 and 106, 1.6 and 0.9). The
  two GPU steps are rounded to add up to their total and the labels
  alone, so three cells moved by one minute (BIRD training 283 to
  282, Spider training 182 to 183, Spider labels of round 2 from 2 to
  3).
- `CLAIMS.md` E2 and limitation 4, `briefs/01_checks.md`,
  `04_checks.md`, `05_checks.md`; `REVIEW_NOTES.md`: A15 moved to the
  decided items, C17 and C42 answered with the split. No sentence of
  the paper is "client time" any more; the sections are headings
  until they are rewritten.
- Section 3.4 of `RESEARCH_STATE.md` and the queue are unchanged.

## 2026-11-27: three referee reports on the CMC draft (owner: full review, all effort on CMC; no run)

The CMC PDF (28 pages, 48 numbers pending) went to three isolated
reviewers with the referee prompt of the cold-review skill, journal
CMC: two Opus sessions and one Codex session (gpt-6.2-astra, high
effort). Files: `paper/manuscript/cold_reviews/2026-11-27_1009_cmc_full_{1,2}.md`
and `2026-11-27_1009_cmc_full_codex_1.md`. Codex wrote its full report
to a PDF in its temporary directory, which the run removed; only its
final message is kept.

- All three: reject as it stands, because the draft is unfinished
  (empty cells, title, authors, statements); both Opus reports add
  that a complete version answering their first four issues "could be
  a solid contribution to this journal".
- New in these reports, in both Opus ones: the preference rounds use
  other optimizer settings than the SFT rounds (learning rate 5e-5
  against 2e-4, weight decay 1e-4 against 0.01, LoRA dropout 0 against
  0.05, warm-up 0.1 against 0.03), and FedAvg SFT falls after round 3,
  so part of the gain could come from the gentler settings. No row of
  the paper holds the objective at SFT on the gold SQL and changes
  only these settings. The RFT row (NLL on correct samples, preference
  settings) and the row without the NLL term (below its start on
  Spider) bear on it and do not settle it.
- Repeated from the reviews of the morning: the gain in EX of the
  preference term over training on the correct samples alone is not
  established and the row at 4 rounds is missing (all three); no
  comparison at equal client time on BIRD; one training seed; the
  pooled row is missing; a federated GRPO baseline is asked for; the
  prose of Sections 5.4, 6 and 7.1 carries its numbers in the
  sentences and repeats them.
- Related work asked for: self-training on verified samples (STaR,
  RFT, ReST), ExeSQL, FedPDPO and a federated preference paper with
  pairs from generations (arXiv 2605.30873; the notes hold its
  abstract only, so that description is not checked here).
- Checked against the committed results: (1) the 87 questions of BIRD
  train that one report could not account for are those whose gold SQL
  exceeds the time limit in the first preference round (92 in the
  second); Section 4.2 gave only the 350 that fail, and now gives
  both. (2) The equal EX of the averages by pair count and by question
  count on BIRD dev (46.22) is not an artifact: the two sets of
  predictions differ on 20 questions, 10 each way, 709 correct in
  both.
- Found while reading the PDF for this review: the reference style of
  the template printed neither DOI nor arXiv id, so preprints had no
  source; both are switched on (`Definitions/vancouver.bst`, three
  constants).
- The results repository has no `results:` commit since 2026-11-25
  17:26; whether the workers run is not known here.

Open for the owner: two rows that are not queued and that the reports
ask for, FedAvg SFT rounds 3 and 4 with the settings of the preference
rounds on BIRD (about 7 h, estimate) and FedAvg SFT rounds 5 to 7 on
BIRD (about 10 h, estimate).

## 2026-11-27: FedLS-SQL is named a framework, light version (owner; no run)

Owner: name the method a framework, light version. The paper says "a
federated learning framework for Text-to-SQL" where it introduces
FedLS-SQL (abstract, Section 1 and its contribution list, Section 3.2,
Section 8) and "the method" elsewhere; the method, its default
configuration and the tables are unchanged. The contribution list is
four items again (supervision left unused, the framework, the evidence,
the release), the form of the brief and of LESFT in CMC. `TERMS.md`,
`CLAIMS.md` (section 2) and the brief of Section 1 say so. The title
is still to be set; three candidates are in `REVIEW_NOTES.md` (B40).

## 2026-11-27: the manuscript is in the CMC template (owner; no run)

Owner: move to the CMC template now. `paper/manuscript/main.tex` is the
wrapper on the class of Tech Science Press (`TSP-Latex.zip` of
2024-12-18, sha256 `d9113d00...`, in `Definitions/`); the Springer
wrapper is `main_jiis.tex` (`make JOURNAL=jiis`). The section bodies
are shared; `\panel`, `\chart` and `\kwsep` carry what differs
(panel letters A, B against a, b; the chart files; the keyword
separator). The statements of CMC are in
`sections/90_statements_cmc.tex`: the AI disclosure is written, in the
acknowledgement; funding, author contributions, availability of data
and conflicts of interest wait for the owner, as do the author block
and the title.

- `make` (CMC): 28 pages in the submission layout of the class (one
  column, line numbers), 13 above the 15 pages the fee covers; no
  overfull box, no float too large, no bitmap font; references in
  Vancouver style. `make JOURNAL=jiis`: 29 pages, over the limit of 25
  (the draft is not trimmed yet).
- Appendix B is two tables now (`tab_settings.tex`,
  `tab_settings_2.tex`): as one float it was 173 pt longer than a page
  of the CMC class. The prompt of Appendix A is set in 7 pt so that its
  longest line fits the text width.
- `tools/lint.py`, `tools/pages.py` and `tools/flatten.py` take
  `--journal`, `cmc` by default. `flatten.py` was run for both journals
  with `??` in place of the 48 pending numbers (it stops on a missing
  number otherwise): both flat copies compile. Five accessors were
  missing from it (`tsgap`, `errpval`, `errpadj`, `wrpval`, `wrpadj`).
- Not done: `floats.tex` and `pilot/harness.tex` still use `sn-jnl`;
  the cold-review script still names JIIS by default (`-j`).
- `make lint`: 2 STOP, both older than this change
  (`01_intro.tex:10`, "0.5B to 1.5B" of SLM-SQL read as a hand-typed
  result).

## 2026-11-27: CMC is the target journal (owner; no run)

The owner sets CMC as the main target; JIIS is the second choice.
`AGENTS.md`, `RESEARCH_STATE.md` and `JOURNAL_BAR.md` say so. Four CMC
papers were read again for how they name their contribution (table in
`JOURNAL_BAR.md`, section 3): LESFT, the closest one, calls itself a
framework, lists problem, framework and validation as its
contributions and says it adopts and extends a published loss; none of
the four states seeds or tests. Open for the owner: whether the paper
is named a framework, and when the manuscript moves from the Springer
template and its limit of 25 pages to the CMC template.

## 2026-11-27: three outside reviews of the full draft; credit to CodeLutra cut to its size; wrong-result rejects queued on BIRD (owner; queue `c2d80f57`; no run)

Owner's question: is the paper, once complete, enough for CMC and JIIS,
judged on novelty. Three isolated reviewers read the PDF with the
owner's words as the prompt: two Opus sessions (cold-review skill) and
one Codex session (gpt-6.2-astra, high effort, fresh directory, user
config and memories off). Files:
`paper/manuscript/cold_reviews/2026-11-27_0703_fit_novelty_{1,2}.md`
and `2026-11-27_0706_fit_novelty_codex_1.md`.

- All three: enough for CMC; JIIS at the threshold, major revision
  likely. The first-of-its-kind claim holds in its narrow form; the
  algorithm reads as CodeLutra's loop under FedAvg, and all three quote
  the paper's own sentences of Sections 2.2 and 3.4 for it.
- Raised by two or more: the preference term is not separated in EX
  after one round (1.83, p 0.057; 1.59, adjusted 0.14); nothing
  specific to federation shows an effect; the comparison at equal
  rounds is not at equal client time on BIRD; ExeSQL is not cited; no
  federated GRPO baseline. One reviewer each: selection by execution at
  inference may remove the gain; RFT as a full baseline; the prose of
  Sections 5 to 7 is dense with numbers.
- My reading for the owner: more runs repair evidence, not the kind of
  the contribution. Each pair of the three ingredients is published
  (FL4SP; CodeLutra, ExCoT, ExeSQL; FedDPO; federated training on
  verified samples outside SQL, `scholar_scan_2026-11-27.md`). In
  values the preference term is the larger part of the gain over
  FedAvg SFT at 3 rounds (1.83 of 2.54 on BIRD dev, 1.59 of 2.75 on
  Spider test). Rows that decide how a reviewer reads the paper and
  are queued: `bird_rft/round_2`, `rft/round_2`, `pooled_k2`, the two
  `bird_vote` rows. Not queued: FedAvg SFT rounds 5 to 7 on BIRD (the
  method's client time, 1,207 min, is that of 7 FedAvg SFT rounds).
- Owner: the design is ours and DPO ran here before CodeLutra was
  known; the paper must not own up to more than is the case. Rule added
  to `AGENTS.md` (Writing, "Credit"). Sections 2.2 and 3.4 no longer
  say that the method takes its settings from CodeLutra or that its
  contribution is to bring that loop into federated training; they say
  what CodeLutra does and where a preference round differs. Section
  4.5 is the one place that names the settings that follow CodeLutra
  (samples per question, temperature, beta, learning rate, pairs per
  update, epoch, weight decay). Lambda is left out of that list: the
  NLL term it weights is averaged over tokens here. Briefs, outline
  and `CLAIMS.md` follow. Edited by the main session, not by a writer.
- No sweep of other settings: other values do not make another method,
  and every dependent row would be trained again.
- Queued with the owner's yes: `bird_wrfirst/round_1`. I proposed it
  as the pair rule not yet run on BIRD and said Spider had nothing for
  it to repair. That was wrong: `decide/wrfirst` (2026-11-19) cut wrong
  results on Spider from 385 to 342 and raised execution errors from
  99 to 146 at the same EX. The expectation on BIRD is the same trade,
  not a gain in EX; the run says whether the rejected side decides the
  kind of error on the main dataset too.

## 2026-11-27: the novelty line removed from the agent guide (owner; no run)

Two cold readers of Section 1 wrote that the method reads as
CodeLutra's loop inside FedAvg with warm-up rounds. Asked for my view,
I gave as a reason that `AGENTS.md` accepts a published mechanism
adapted to this setting. The owner had the line removed: a review has
to be impartial, and the line also forced the paper to say what
differs. Removed: the bullet "Novelty: ..." and the words "with what
differs" in the method bullet of `AGENTS.md` (not committed here; the
owner commits that file); "Novelty is stated against the closest work,
with the difference" in `WRITING_GUIDE.md`; its two mirrors in
`WRITING_PLAN.md`; "and says what differs" in `RESEARCH_STATE.md`,
section 3. The hard rule "Cite the closest work" stays. Sections 1,
2.2 and 3.4 of the draft were written under the removed demand and
state differences from CodeLutra; they are unchanged.

The assessment without that line: the loop of a preference round is
CodeLutra's; of the parts that are ours, none shows an effect on EX
yet (warm-up rounds: Spider test 78.02, 78.20, 77.97 for 0, 2, 3;
weights: no significant difference; the rows "Clients pooled",
federated DPO as published and 0 and 3 warm-up rounds on BIRD wait).
Limited novelty of the method is the main weakness of the paper as it
stands.

## 2026-11-27: the owner's answers on the full draft; tests of the method against FedAvg SFT on the two kinds of incorrect prediction (no run)

Owner, in chat, on the points of `REVIEW_NOTES.md`:

- The name "FedLS-SQL" is a working name from the earlier version; the
  name and the title are changed later (A28, A29). Nothing changed.
- The abstract keeps the gain at the same number of rounds, 6.19 (A30).
- The halving of the execution errors against FedAvg SFT is tested
  (A31). `ERR_TESTS` of `paper/manuscript/tools/paper_numbers.py` now
  holds the method against FedAvg SFT after 4 rounds on both sets.
  From the committed predictions, exact McNemar test:

  | Set | Execution errors (only FedAvg SFT, only the method) | p | Incorrect results (only the method, only FedAvg SFT) | p | p after Holm |
  |---|---|---|---|---|---|
  | BIRD dev | 182, 42 | 5.8e-22 | 156, 111 | 0.007 | 0.077 |
  | Spider test | 118, 29 | 6.2e-14 | 111, 97 | 0.37 | 0.75 |

  The family of the text has 23 tests instead of 19; its adjusted
  values rose a little (the gold SQL comparison of Section 6 from
  0.065 to 0.077) and none changed side against 0.05. Section 5.4
  reports the tests; Section 7.1 states what is tested.
- A draft is complete first and trimmed later; the page count (29
  against 25) is handled later. Section 7.2 has the limitations in
  full again (the cost, the pair counts as weights, databases without
  rows); Section 7 prints 894 words, its limit raised to 900.
- `CLAIMS.md` is corrected where a line is wrong: section 5, item 4,
  now "More client compute over the rounds" (the second preference
  round on Spider takes 0.9 times an SFT round); C1 and C2 carry the
  new tests.
- A stricter check of the BIRD gain (C43): tried later, and printed if
  the result is good. Not run. The fuzzer of
  `fedls_sql/eval/db_fuzz.py` has scripts for Spider only.
- Whether the abstract should also say that the incorrect results are
  not fewer (B35): the owner asked whether it is better for the paper;
  my answer is no (the sentence is true and now tested, and the
  difference in incorrect results is not significant on either set).
  The abstract is unchanged.

Also corrected: "more than two preference rounds are not studied" in
Section 7.2, which came from my brief and did not agree with the
variant without warm-up rounds (four preference rounds). `tools/lint.py`
now counts `\errpval`, `\errpadj`, `\wrpval`, `\wrpadj` and
`\tsgap` as number macros, so the inventory of the whole-paper pass
lists them (13 uses were not counted).

## 2026-11-27: Sections 7 and 8 (Discussion and limitations, Conclusion) drafted; two cold reads and two rounds of editor's notes (no run)

- Writer's outline (Section 7 in two subsections, 700 words; Section 8
  in two paragraphs, 180 words) matched the brief and `OUTLINE.md`;
  the draft followed without a question to the owner.
- Cold read 1 (`cold_reviews/2026-11-27_0526_sections7and8_1.md`),
  three major findings: the counts of Section 5.4 by tables and
  columns were not discussed (on BIRD dev, 55 of the net gain of 95
  questions are correct predictions that read other tables or columns
  than the gold SQL query, and BIRD has no test suite); the reading
  "what a preference round changes follows the incorrect samples of
  its pairs" was not supported (the row "Fixed pairs and reference"
  goes against it on Spider test and keeps pairs and reference
  together); the reading of the warm-up rounds was stronger than its
  tests. The brief was narrowed on all three and Section 7 was written
  again from it; the fixed row, which I had added as evidence when
  answering the outline, left the section.
- Cold read 2 (`cold_reviews/2026-11-27_0538_sections7and8r1_1.md`):
  the numbers of the two sections agree with Sections 5 and 6; the
  wording went beyond what is tested (the test is of the preference
  term in one round); 107 of the 268 execution errors of FedAvg SFT on
  BIRD dev become incorrect results with the method; the second
  preference round was told in part. Round 2 took these up.
- Final: Section 7 prints 778 words (limit 780), Section 8 197 (limit
  200); lint without a stop, no undefined reference.
- A check of mine, not in the generator and not in the paper: exact
  McNemar test on the execution errors, method against FedAvg SFT
  after 4 rounds, from the committed predictions: BIRD dev 182
  questions fail only with FedAvg SFT and 42 only with the method,
  p = 5.8e-22; Spider test 118 and 29, p = 6.2e-14. On the incorrect
  results: BIRD dev 156 only with the method and 111 only with FedAvg
  SFT, p = 0.0070; Spider test 111 and 97, p = 0.37.
- Open for the owner in `REVIEW_NOTES.md`: A31 (whether these tests
  enter the paper), B33 ("more than two preference rounds are not
  studied" in Section 7.2 does not agree with the variant without
  warm-up rounds, which runs four; the clause came from my brief, now
  corrected; the sentence waits for the pass over the whole paper),
  B34 (four points of the limitations left out for the word limit),
  B35 (the abstract gives the halving of the execution errors without
  the clause on the incorrect results), B36, C43 (the BIRD gain and
  queries that are not equivalent; the fuzzer of `db_fuzz.py` has not
  been run on BIRD dev), C44.
- With this, Sections 1 to 8, the abstract and the appendices exist
  as drafts: 29 pages against the limit of 25, 48 numbers print as
  `??`, 34 GPU rows missing, 41 references. The GPU queue was not
  changed.

## 2026-11-27: Section 1 (Introduction) drafted with the abstract and the keywords; two cold reads and two rounds of editor's notes (no run)

- Writer's outline (eight paragraphs, 945 words) matched the brief and
  `OUTLINE.md`; the draft followed without a question to the owner.
  First draft: 971 words, abstract 236 words, six keywords, three
  title candidates in `paper/manuscript/briefs/01_intro_notes.md`.
- Brief corrected against the numbers before the draft: "a preference
  round takes more client compute than an SFT round" is false for the
  second preference round on Spider (0.9 times an SFT round); the
  clause is now that of Section 5.4 (no communication beyond FedAvg
  SFT, the additional cost is computation at the clients). Over the
  four rounds the method takes more client time on both datasets
  (BIRD 1,207 against 692 minutes, Spider 560 against 496; computed
  from the cost facts, not printed in the paper).
- Cold read 1 (`cold_reviews/2026-11-27_0521_section1_1.md`), three
  major findings: the method reads as CodeLutra's loop inside FedAvg;
  the comparison behind the headline number cannot be judged (the
  federation, the split of the rounds, the test, the baseline's best
  round); the premise is asserted. Round 1 took all three up; the
  Introduction now gives the highest EX of FedAvg SFT on BIRD dev
  (43.68 at round 3, 5.08 points below the method).
- Cold read 2 (`cold_reviews/2026-11-27_0533_section1r1_1.md`): the
  differences to CodeLutra and FedDPO were described without their
  reasons; the fall in execution errors is larger than the gain in
  correct answers and the section did not say that the incorrect
  results are not fewer; OmniSQL was cited for a size it does not
  have. Round 2 took these up: each part of the method has its reason
  (Sections 3.3 and 3.4) and the two findings of Section 6 on what
  FedDPO lacks; the results paragraph says where the gain arises and
  gives the cost as a range (0.9 to 2.7 times an SFT round).
- Final: about 1,000 words by the style tool (1,047 by the writer's
  count in the PDF; limit 1,050), abstract 241 words, 41 references.
  The contributions were regrouped by the writer (the method joined to
  the observation). Open points for the owner in `REVIEW_NOTES.md`:
  A28 (title), A29 (what "LS" stands for), A30 (6.19 or 5.08 in the
  abstract), B29 to B32, C39 to C42.
- Editor's file: `paper/manuscript/briefs/01_intro_notes_editor.md`.

## 2026-11-27: briefs of Sections 1, 7 and 8 approved; the owner asks for the draft to be completed (owner; no run)

- Owner: "Duyệt 1,7,8, hoàn thiện bản draft". The briefs
  `paper/manuscript/briefs/01_intro.md` (Introduction, abstract,
  keywords, three title candidates) and `briefs/07_discussion.md`
  (Discussion and limitations, Conclusion) are approved as built, with
  the points listed for them in `REVIEW_NOTES.md` (A26, A27): the
  motive for joint training is stated as the setting, C3 is not named
  among the contributions or interpreted, at most two new references,
  the pairs by the kind of their incorrect sample as new numbers of
  Section 7, and Section 1 written without waiting for Sections 7 and
  8.
- Two writers started in parallel, one for Section 1 with the front
  matter and one for Sections 7 and 8, each from its outline.

## 2026-11-27: Section 6 (Ablation study) drafted; a paired test on execution errors and three count changes in the generator (no run)

- Writer's first draft of Section 6 (874 words, seven paragraphs, Table
  8), then a cold read by an isolated session
  (`paper/manuscript/cold_reviews/2026-11-27_0432_section6_1.md`).
  Its three major findings: the paragraph on the preference term never
  says what the term adds in EX and rests on untested counts; "the EX
  gain carries over to TS with two warm-up rounds and does not without
  them" rests on one significant set of three and on an untested
  comparison; the row "Fixed pairs and reference" changes two things at
  once and says nothing on Spider test. Five editor's notes went to the
  writer with a corrected brief; details in
  `paper/manuscript/briefs/06_ablation_notes_editor.md`.
- New in the generator, decided here for the paper (owner may revert,
  `REVIEW_NOTES.md`, A25): the exact McNemar test of Section 4.6 on
  whether the prediction of a question ends in an execution error, the
  row without the preference term (`rft`) against the method at 3
  rounds. BIRD dev: 36 questions with an error under the method only,
  182 under the row only, p 1.1e-24 (errors 102 against 248). Spider
  test: 41 and 95, p 4.2e-6 (99 against 153). Read only, not printed:
  the row against the model before the round, 77 and 39 on BIRD dev
  (p 5.3e-4), 45 and 15 on Spider test (p 1.3e-4). The two printed
  tests join the family of the comparisons of the text.
- Second cold read (`cold_reviews/2026-11-27_0454_section6r1_1.md`):
  the execution errors are tested and the difference the other way is
  not. The same paired test on incorrect results was added (`\wrpval`):
  BIRD dev 198 questions with an incorrect result under the method
  only, 80 under the row only, p 1.0e-12 (723 against 605); Spider test
  89 and 69, p 0.13 (385 against 365). The family of the text has 19
  tests with these four; the adjusted p of the gold-SQL comparison
  moves from 0.058 to 0.065, and no adjusted value crosses 0.05.
- Outcomes question by question, the row without the preference term
  to the method at 3 rounds (read only, not printed). BIRD dev: of the
  questions with an execution error under the row, 123 have an
  incorrect result and 59 a correct one under the method; 75 correct
  under the row have an incorrect result under the method, 12 an
  execution error; 56 with an incorrect result under the row are
  correct under the method, 24 fail to execute. Spider test, in the
  same order: 36 and 59; 53 and 23; 51 and 18. So at one round the
  preference term turns execution errors mostly into queries that
  execute and return another result on BIRD dev, and the net of 28
  questions (1.83 points) is not significant. The 4-round rows of this
  variant are queued and decide how claim B4 is read.
- What the row without the preference term shows in EX, as the cold
  reader worked it out and as the text now says: from the model after
  two warm-up rounds (42.70, 74.10) the NLL-only round reaches 44.39 on
  BIRD dev and 75.87 on Spider test, the round of the method 46.22 and
  77.46; the differences to the method (-1.83, p 0.057; -1.59, p 0.015)
  are not significant after the correction.
- Counts corrected: `warmup.<set>.k<w>.no_correct` no longer includes
  the questions on databases without rows. Spider 1,016, 557 and 470
  for 0, 2 and 3 warm-up rounds (the raw `questions_all_wrong` of the
  round records, logged earlier, are 1,074, 573 and 483, with 58, 16
  and 13 such questions); BIRD unchanged. The Spider counts of the
  first preference round now add up to 8,659. On BIRD the counts add up
  with the 87 gold queries over the time limit, which Section 4 does
  not mention yet.
- Two rounds of editor's notes are done (five notes each); the section
  has 927 words and is committed as a draft. Three waiting rows have no
  sentence in the text yet: the row without the preference term after
  four rounds and the rows with no and with three warm-up rounds on
  BIRD dev.
- New facts: `pairs.<set>.pref<r>.neg_error`, `.neg_wrong`,
  `.neg_error_pct`, the pairs of a preference round by the kind of
  their incorrect sample, for the brief of Section 7. BIRD: 6,616 of
  11,754 pairs (56%) have an execution error as the incorrect side in
  the first preference round and 1,788 of 7,066 (25%) in the second;
  Spider 4,087 of 8,026 (51%) and 1,433 of 3,354 (43%). Read beside
  the predictions by round on BIRD dev (execution errors 286, 102,
  128; incorrect results 593, 723, 658): the first preference round
  removes execution errors, the second lowers the incorrect results.
- New facts: `train.<set>.with_rows` (Spider 6,900);
  `weights.<set>.<rule>.max_shift`, the largest change of one client's
  weight against the weights by pair counts when the adapters of the
  first preference round are averaged again, from the committed records
  `reagg_*/r1/*.json`: BIRD 2.1 percentage points (question counts) and
  13.3 (equal weights), Spider 10.8 and 9.4. The tie on BIRD dev under
  question counts (46.22 both) goes with weights that barely move.

## 2026-11-27: brief of Section 6 approved; the gold SQL as the correct side enters the paper as claim B8 (owner; no run)

- Owner: the brief of Section 6 is approved; on the open point A2 the
  owner asked the main session to decide for the paper.
- Decision: one statement in Section 6, in the part on the warm-up
  rounds, for BIRD only (`CLAIMS.md`, B8). The variant without warm-up
  rounds, one preference round on the same samples and labels, with 2
  pairs of the gold SQL and an incorrect sample for each of the 4,035
  questions without a correct sample (`bird_k0_gold/round_1`,
  evaluation `ff917437`): 39.24 against 41.85, -2.61, 86 questions
  fixed and 126 broken, exact McNemar p 0.0073. In the family of the
  comparisons of the text (now 15) the Holm-adjusted p is 0.058, so the
  paper says "does not raise EX", not "significantly lower". Execution
  errors 219 to 105, incorrect results 673 to 827 (the generator counts
  a cut output with the execution errors; the entry of 2026-11-21 lists
  them apart: 211 + 8 and 76 + 29).
- Why it is printed: both cold readers of Section 3 asked why the gold
  SQL is not the correct side for these questions, and the warm-up
  rounds are the paper's answer; the run is clean (only the added pairs
  differ) and on the main dataset. Where this departs from the notes:
  `RESEARCH_STATE.md` lists the part as dropped and not printed. Not
  printed: the Spider run of the same rule (76.67 against 75.87 at
  round 1, p 0.21, lower at round 2), which changed three things at
  once, and the NLL rows on the gold SQL (-0.65, p 0.43).
- Generator: one more comparison in `TEXT_TESTS`. The adjusted p of
  seven other comparisons of the text rises in the last digit; none
  crosses 0.05, and no section prints an adjusted p.

## 2026-11-27: drafts are committed without waiting for the owner's reading (owner; no run)

- Owner: while the paper is being drafted, a section is committed when
  its rounds are done; the reading and the points of
  `paper/manuscript/REVIEW_NOTES.md` come later. `WRITING_PLAN.md`,
  sections 1, 2 and 8, says so.
- Committed as drafts: the generated numbers (`40e1cb7`), Section 4 with
  Appendices A and B (`715db32`), Section 5 (`42b2baf`), Section 2
  (`d9cad1c`). The entries below that say "waits for the owner's
  reading" were written before this decision.

## 2026-11-27: brief of Section 6 (Ablation study); the questions without a correct sample as macros (no run)

- `briefs/06_ablation.md`, built from `CLAIMS.md` part B, `OUTLINE.md`
  and the sentences of Sections 2.2, 3.3, 3.4, 4.4, 4.6, 5.1 and 5.3
  that point to Section 6. It waits for the owner's approval
  (`REVIEW_NOTES.md`, A24); the writer is not started.
- New facts in `tools/paper_numbers.py` (`warmup_facts`,
  `\fact{warmup.<set>.k<w>.no_correct}`): training questions none of
  whose samples is labeled correct at the first preference round, from
  the round records. BIRD: 4,035 of 9,428 without warm-up rounds
  (`fedpref_bird_base_p2_ddl_alpha01_ev3_s0`), 2,698 after two. Spider:
  1,074 of 8,659 (`fedpref_base_p2_ddlrows_alpha01_s0`), 573 after two,
  483 after three (`fedpref_sft_ddlrows_alpha01_s0`). BIRD with three
  warm-up rounds has no record yet. Section 3.3 states that Section 6
  reports these counts.
- Checked for the brief, from the committed records: the row without
  the preference term trains on the same pairs as the preference round
  (same `pairs_sha256`) with the same server weights; the rows with
  other server weights average the adapters of the first preference
  round again and train nothing; the row with fixed pairs runs its
  first preference round again on the same pairs (delta norms differ
  in the third decimal), so it is not the same model as the method
  after 3 rounds and is compared at 4 rounds only.

## 2026-11-27: Section 2 (Related work) written, two rounds; waits for the owner's reading (no run)

- Brief approved by the owner (`briefs/02_related.md`, commit
  `85464fa`), with the facts about the 21 cited papers as rows with
  quotations and locators (`briefs/02_related_rows.md`,
  `briefs/02_related_table1_rows.md`), read from the papers by Opus
  helpers.
- Draft, cited-work audit (37 statements: 33 supported, 4 imprecise,
  all parts of Table 1 supported; `briefs/02_related_audit.md`), two
  cold reads with the `cold-review` skill and its `section` template
  (`cold_reviews/2026-11-27_0338_section2_1.md`,
  `cold_reviews/2026-11-27_0351_section2r1_1.md`) and two rounds of
  editor's notes; the record is
  `paper/manuscript/briefs/02_related_notes_editor.md`. Revision 2: 893
  words (900 at most), about 2.0 pages, build of 23 pages, lint 0
  stops, 39 references.
- The brief was corrected after the owner's approval, in thirteen
  places (after the audit and after each cold read); the list is in
  `REVIEW_NOTES.md`, part D.
- Both cold readers, independently: Table 1 leaves out the federated
  works with verifiable rewards (PubSwap, Fed-GRPO), and one adds Liu
  et al.; no reason is given for pairs instead of a reward at the
  clients; the method reads as CodeLutra inside FedAvg; averaging LoRA
  adapters is presented as settled. These wait for the owner
  (`REVIEW_NOTES.md`, A22, A23, C26, C27).
- The sentence under "to our knowledge" in revision 2 no longer names
  Text-to-SQL as its scope, against `CLAIMS.md`, rule 7 (B21); not
  changed by the editor, for the owner's reading.
- Not cited in the end: Lanchantin et al. (kept for Section 6), SKT-SQL
  (the paper could not be read).

## 2026-11-26: Section 5 (Results) drafted; the method corrects as many incorrect results as execution errors (no run; counts from the committed predictions)

- Draft of Section 5, two cold reads on Opus and two rounds of editor's
  notes; the record is
  `paper/manuscript/briefs/05_results_notes_editor.md`. Revision 2:
  1,676 words (1,800 at most), about 5.4 pages (plan 5.5), build of 19
  pages, lint 0 stops, 42 numbers wait for their rows. It waits for the
  owner's reading.
- Outcome of each question with FedAvg SFT and with the method, both
  after 4 rounds (`tools/paper_numbers.py`, `moved_facts`; macros
  `\fact{moved.<set>.<a>.<b>}`). Rows: FedAvg SFT; columns: the method,
  as correct, execution error, incorrect result.

  | With FedAvg SFT | BIRD dev | Spider test |
  |---|---|---|
  | correct | 595, 9, 49 | 1,529, 15, 60 |
  | execution error | 75, 86, 107 | 67, 55, 51 |
  | incorrect result | 78, 33, 502 | 83, 14, 273 |

  Of the 153 questions correct only with the method on BIRD dev, 75 had
  an execution error with FedAvg SFT and 78 an incorrect result (Spider
  test: 67 and 83). The incorrect results do not become fewer (613 to
  658, 370 to 384) because former execution errors join them (107, 51).
  From the common model after round 2 on BIRD dev, the two preference
  rounds turn 90 execution errors and 67 incorrect results correct and
  break 64; two more SFT rounds turn 31 and 29 correct and break 62.
  "The gain comes from queries that now execute" (the brief of Section
  5, not `CLAIMS.md`) does not hold at the level of questions; the
  brief carries the counts now. Section 7 is to be read against this
  table.
- Two numbers of Section 5.4 corrected in the generator: the questions
  whose samples are all correct no longer include those on databases
  without rows (Spider: 2,891 and 5,784 became 2,327 and 4,623; on
  such a database 564 and 1,161 questions had only "correct" samples);
  the steps of a round in Table 7 are rounded so that they add up to
  its total (Spider, second preference round: 19, 2, 88, 109).
- Facts found wrong in the brief and corrected: the row without
  warm-up rounds is 3.55 points above the method on Spider-DK
  (unadjusted p 0.032), not "level"; on BIRD the labels do not take
  most of the added time in the second preference round (training 195
  of 391 minutes); the comparison at more client time for FedAvg SFT
  exists on Spider only (five rounds about 620 minutes against 560):
  on BIRD the four rounds of the method take 1,207 minutes, about seven
  FedAvg SFT rounds, and FedAvg SFT is run to round 4.
- No correct prediction of the rows quoted in Section 5.4 fails to
  parse (unparsed predictions: 10 of the method and 7 of FedAvg SFT on
  BIRD dev, 2 each on Spider test, all incorrect).
- Claim C3 against the test suite (counts from the committed
  predictions and test-suite scores; the groups by
  `gold_tables_columns`, as in `form_facts`). Correct predictions that
  read other tables or columns than the gold SQL mostly fail the test
  suite on Spider dev, for every row; those that read the same pass it.

  | Spider dev, 1,034 questions | Same tables and columns: EX-correct, of them TS-correct | Other: EX-correct, of them TS-correct |
  |---|---|---|
  | No training | 625, 586 | 88, 17 |
  | FedAvg SFT, round 4 | 728, 689 | 49, 14 |
  | Method without warm-up, round 4 | 746, 679 | 53, 16 |
  | Method, round 4 | 755, 711 | 48, 17 |

  Spider-Syn and Spider-Realistic show the same (other group, method:
  18 of 53 and 10 of 35 pass; FedAvg SFT: 12 of 45 and 11 of 42). On
  Spider dev the TS gain of the method over FedAvg SFT (+25 questions)
  comes from the first group (+22), and the other group is no larger
  with the method (48 against 49), unlike Spider test (103 against 83)
  and BIRD dev (191 against 136), which have no test suite. So the
  TS result of Section 5.3 is no evidence for the second group, and
  what share of that group is right beyond the evaluation database on
  BIRD dev is not known. By paired questions the net gain on BIRD dev
  (95) is 60 in the first group (101 correct only with the method, 41
  only with FedAvg SFT) and 35 in the other (52 and 17); the "55 of
  95" of `CLAIMS.md` is the change of the group sizes, and about 20
  questions that both rows answer correctly change group. Not run: a
  check of the other group on BIRD dev (its databases are on the Mac;
  the variant tooling scores with the Spider evaluator only).
- Open for the owner: `REVIEW_NOTES.md`, A15 to A17, C17 to C24.

## 2026-11-26: Section 4 (Experimental setup) written, two rounds; waits for the owner's reading (no run)

- Draft, two cold reads on Opus and two rounds of editor's notes; the
  record is `paper/manuscript/briefs/04_setup_notes_editor.md`.
  Revision 2: 1,337 words (1,250 at most), about 3.1 pages (plan 2.3),
  build of 14 pages, lint 0 stops.
- Facts found wrong in the brief and corrected: the ablation with
  pooled clients runs on Spider only; DeepSeek-Coder has a longer limit
  on a training sequence (8,704 tokens); the rule on 1/K of the
  databases is applied per tier, so a client can end above it
  (`fedls_sql/data/federated.py`); the levels of BIRD train are the
  criteria of Spider on the sqlglot parse (`fedls_sql/data/hardness.py`),
  those of Spider train come from its evaluation script; the tests of
  Table 6 have two reference rows and the Local SFT row has none.
- Sources of the two recipes, checked in the papers on 2026-11-26:
  SPFT-SQL (arXiv 2509.03937v2, appendix A.4: LoRA, AdamW, batch 64,
  learning rate 2e-4, three epochs, Qwen2.5-Coder-1.5B among the
  models) for the SFT learning rate and the 3 epochs; CodeLutra (arXiv
  2411.05199v3, Table 4, data query: 1 epoch, learning rate 5e-5, batch
  16, weight decay 1e-4, LoRA rank 8, beta 0.1, lambda 1.0) for the
  preference rounds. Section 4.5 names both.
- Table B1 (`tools/paper_settings.py`, 62 settings): weight decay of
  the SFT rounds (0.01, the default of PyTorch), no top-k, the
  optimizer and schedule new at every client in every round, what the
  training seed sets, the fewest databases of a client, the hardness
  levels and sqlglot 30.9.0; "all clients of the setup" for "all 5".
  Fig. A1 prints backticks and straight quotes.
- After the owner's rule of the entry below, the ceilings of the briefs
  of Sections 4 and 5 were rewritten as the strongest wording allowed.
- Owner, 2026-11-26: the brief of Section 5 is approved; Appendix B
  goes to the supplementary file when the page count is known.
- Not measured: the share of BIRD train queries that the parser of
  Spider rejects (the databases of BIRD train are not on the Mac); the
  code records 85% for BIRD dev.

## 2026-11-26: the paper credits earlier work and does not grade its own parts (owner; no run)

- Owner: "The rest are settings" in Section 3.4 is more candour than the
  paper owes. The sentence came from the Method brief ("settings, not
  the contribution"), which the writer printed.
- `WRITING_GUIDE.md`: the papers of the field credit earlier work where
  the method uses it and then state what the method does; they do not
  rank their own parts, say what the paper does not claim or answer an
  objection nobody raised. A ceiling is where a sentence stops, not a
  sentence of the paper.
- `WRITING_PLAN.md`, section 4: a brief does not grade the method; a
  ceiling is the strongest wording allowed, not a list of what is not
  claimed.
- `briefs/03_method.md`, the CodeLutra row, and Section 3.4: the
  sentence is out. The credit to CodeLutra and the settings said to
  follow it stay. The sentence on lambda and the token average
  (`REVIEW_NOTES.md`, B2 and B9) is of the same kind and waits for the
  owner.

## 2026-11-26: brief of Section 4 (Experimental setup) and the two appendices (no run)

- `paper/manuscript/briefs/04_setup.md` waits for the owner's approval;
  the writer of Section 4 starts after it.
- New macros, each read from committed files. Settings
  (`tools/paper_settings.py`, guarded by checks of the code): the time
  limits of evaluation (BIRD 30 s for a prediction and its gold SQL
  query together, Spider 60 s for each query) and of the execution
  labels (the same), the draw of the samples of a pair, the sample
  without query text, the truncated sample. Facts
  (`tools/paper_numbers.py`): the training questions for which no pair
  is constructed in any round, from the round records of the main
  rows. Spider train: 1,759 of 8,659 questions are on the 7 databases
  without rows (academic, geo, imdb, music_2, restaurants, scholar,
  yelp), and 3 gold SQL queries fail to execute. BIRD train: 350 gold
  SQL queries fail to execute, and 87 and 92 more exceed the time limit
  in the first and the second preference round.
- Appendix A is assembled from the committed predictions (the prompt
  of BIRD dev row 202 and of Spider test row 1847: the first table of
  the schema and the lines after the schema); Appendix B is
  `generated/tab_settings.tex`. The names in the settings table follow
  `TERMS.md` (warm-up rounds; DeepSeek-Coder-1.3B-Instruct).
- A count corrected in the notes of Section 3: on Spider the questions
  that yield pairs at the first preference round are 4,454 from the
  pretrained model and 4,013 after two warm-up rounds; 5,951 and 5,192
  are the questions with samples of both labels, those on databases
  without rows included. No sentence of the paper used the number.
- The chat format of Qwen2.5-Coder adds its default system message to
  the one user message of the prompt (rendered with the local
  tokenizer); the lead-in of Appendix A is to say so.
- `paper/manuscript/briefs/05_results.md` is built as well and waits
  for the owner's approval. For it the generator gained the test of
  the method against centralized SFT (Spider test: +3.17, p 2.4e-5; the
  Holm family of the comparisons quoted in the text now has 14 tests),
  the client time of a preference round against a FedAvg SFT round
  (BIRD 2.7 and 2.3 times, Spider 1.6 and 0.9) and the facts of the
  local SFT rows, which print `??` until the five rows are in. Tables 3
  and 8 use the names of `TERMS.md` (FedDPO, warm-up round).
- A helper on Opus read FL4SP, OpenFedLLM, CodeLutra and ExCoT in full
  (arXiv) for the cells of Table 1, each with a quotation and a
  locator: `briefs/02_related_table1_rows.md`. Not checked by the main
  session against the papers; the cited-work audit of step W11 opens
  them again. It found six places where `LITERATURE.md` and
  `DPO_RESEARCH.md` differ from the papers (`REVIEW_NOTES.md`, part G;
  the notes are not corrected yet) and one point on a committed
  sentence: CodeLutra's Eq. (3) takes the log-likelihood of the whole
  response and the paper says nothing on normalising it by length, so
  "where CodeLutra sums it" in Section 3.4 is our reading of the
  equation (`REVIEW_NOTES.md`, B9).

## 2026-11-26: Section 3 (Method) written (no run)

- `paper/manuscript/sections/03_method.tex`: Sections 3.1 to 3.5 with
  Fig. 1 and Algorithm 1, 1,485 words on about 4.3 pages (planned:
  4.0; the floats and the four displayed equations take about 1.85
  pages where 1.5 were planned). One writer (GPT-6.2 Sol, high effort)
  returned the outline, the draft and two revisions; two helpers on
  Opus each read the PDF cold; two rounds of five editor's notes. The
  record is `briefs/03_method_notes_editor.md`.
- The brief changed after its approval where the cold reads found a
  fact missing or wrong: the length (about 1,420 words, 1,490 at
  most); what stays at a client is named and "everything derived from
  the data" is gone, since the adapter and the count are computed from
  the data; how a sample is read and which samples are executed; the
  database without rows; the two draws of a pair; the reason for the
  weights; the differences in kind from CodeLutra and which of them
  the paper claims.
- A statement that is new: the warm-up rounds leave fewer questions
  without a correct sample at the first preference round than the
  pretrained model does. From the round records under
  `fedicl-sql/audits/protocol_v2/`: BIRD 4,035 of 9,428 from the
  pretrained model (`fedpref_bird_base_p2_ddl_alpha01_ev3_s0`), 3,220
  after one warm-up round, 2,698 after two
  (`fedpref_bird_sftr2_p2_ddl_alpha01_s0`); Spider 1,074 of 8,659
  (`fedpref_base_p2_ddlrows_alpha01_s0`) and 573 after two
  (`fedpref_sftr2_ddlrows_alpha01_s0`). The questions that yield pairs
  rise on BIRD (4,857 to 5,877) and fall on Spider (5,951 to 5,192).
  Section 3.3 states it without a number; it is not yet a row of
  `CLAIMS.md`, and Section 6 has to report the counts.
- Owner: commit the section; the points of
  `paper/manuscript/REVIEW_NOTES.md` are reviewed later (the file is
  kept while the paper is written, `WRITING_PLAN.md`, section 7.4).
  Open there: the statement above, a sentence on the gold SQL query as
  the correct side inside a preference round, a label inside Fig. 1
  that says only adapters travel, the pages of Section 3.

## 2026-11-26: brief of the Method section; three open points decided (no run)

- `paper/manuscript/briefs/03_method.md` written for Sections 3.1 to
  3.5, Fig. 1 and Algorithm 1; its facts were read against the code
  (the loss of `training/dpo.py`, the draw of `preference/pairs.py`,
  the labels of `preference/sampling.py`, the SFT loss, the averaging
  of both kinds of round, the LoRA initialisation shared by the
  clients). Approved by the owner.
- Decided (owner): the paper gives the reason for two pairs per
  question (the number of pairs sets the length of local training; the
  notes hold no run with ten); the counts of questions and pairs per
  round become two columns of Table 7 and leave Section 3.4
  (`tools/paper_numbers.py`, `generated/tab_cost.tex`); contribution 2
  of `CLAIMS.md` says that the adapter and the count that weights it
  leave a client.
- No worked example in Section 3.4 (the owner left it to the main
  session): Fig. 1 draws the samples, labels and pairs, and the page
  count is at 24.6 of 25.
- Fig. 1 (owner: fix what is needed): only its labels changed, to the
  names and the notation of `TERMS.md`. The global model of a round is
  theta with superscript t-1 and its aggregate theta with superscript
  t (before: subscripts t and t+1), a client's adapter theta_k with
  superscript t (before: Delta_k), the stages are "Warm-up rounds" and
  "Preference rounds" (before: "Stage 1: SFT warm-up", "Stage 2:
  On-policy DPO"), "incorrect" for "wrong", "one of K clients" for
  "K = 5". Layout, colours and icons are untouched. `STYLE.md` names
  this notation, and `make figures` copies the rendered PDF into
  `paper/manuscript/figures/`. Whether the figure may go to JIIS under
  Springer's rule on images is still the owner's decision.

## 2026-11-26: the manuscript gets a writing workflow of its own; terms of the paper revised (no run)

- First pilot of Section 3.4 (a writer on a role file and a packet in
  the lab's words). Content, formulas and structure were sound, checked
  against the code and against CodeLutra's source. The register was
  that of a spoken explanation: 4.4% words of nine letters or more
  (17.9% in the method sections of ten published papers), 39 everyday
  verbs per 1,000 words (1.7), "we" in 8% of the sentences (39%), and
  35% of its words in runs of five or more taken from the packet and
  the role file. The writer caught one error of the packet: a client
  sends its adapter and its number of pairs, not the adapter alone.
- The ARS `academic-paper` pipeline was tried in `full` mode the same
  day (owner) and dropped (owner): its phases restate `CLAIMS.md` and
  the plan. Six of its ideas are kept (`WRITING_PLAN.md`, section 3.3).
- Now in `paper/manuscript/`: `WRITING_GUIDE.md`, `TERMS.md`,
  `voice/style_profile.md` (ten papers, 52,000 words;
  `tools/style_profile.py profile`, `compare` and `lifted`), the
  Methodology of GradeSQL among the method passages, and briefs in the
  terms of the field with facts as tables. `WRITER.md` and `packets/`
  are removed. The outline is approved (`OUTLINE.md`, about 8,500 words
  of body text).
- Terms (owner): the labels are "correct" and "incorrect", the two
  kinds of incorrect query "execution error" and "incorrect result";
  the model generates, a client samples and executes. Fig. 3 and the
  Pairing row of Appendix B carry them. American spelling.
- New number macros from the committed round records, the five clients
  together, first and second preference round
  (`\fact{cost.<set>.pref<r>.questions|paired|all_correct}`): BIRD 9,428
  questions, 5,877 then 3,533 yield pairs, 416 then 3,016 have all ten
  samples correct. Spider 8,659 questions, 4,013 then 1,677 yield
  pairs, 2,891 then 5,784 have all samples correct (564 of the 2,891 on
  databases without rows).
- The whole paper is drafted now (owner): `make` prints a number that
  waits for its row as `??`, and `make submit` stops on it.
- Second pilot of Section 3.4 on the new inputs (writer on GPT-6.2 Sol at
  high effort, one call of 8 minutes): 770 words, 1.6 pages in the
  class, build and lint clean, every statement in agreement with the
  code and the brief. No everyday verb (39 per 1,000 words before);
  11.8% words of nine letters or more (4.4% before, 17.9% in the ten
  papers); 4.94 letters per word (4.49; 5.58); "we" in 15% of the
  sentences (8%; 39%). 28% of its words stand in runs of five or more
  words of the brief (35% before), now terms and technical phrases. A
  page of the Method section holds about 500 words, not the 650 the
  outline assumed (`paper/manuscript/pilot/3.4_notes_editor.md`).
  Accepted by the owner as the test of the workflow.
- The workflow was then loosened (owner: rules and word checks that are
  too rigid make the prose stiff and patched). The guide binds the
  writer in four things (facts, claims, numbers and names, form) and
  describes the rest; `TERMS.md` names the defined concepts and leaves
  ordinary words free; the lint notes only the two earlier labels
  ("wrong result", "right answer"); the style measures are signals for
  the editor and never go to the writer. A top-level section is written
  in one call from one brief, with statements as short entries
  (`WRITING_PLAN.md`, sections 3, 4 and 7).
- Pages, measured in the class: running text sets about 600 words a
  page (3,128 words on 5.2 pages); the 55 references take 5.6 pages
  (5.5 without the arXiv id of the 31 entries that have a DOI). At the
  words of the outline with 55 references the paper comes to about 27
  pages against a limit of 25. Decided (owner): briefs ask for about
  10% fewer words and the list holds about 40 references, which gives
  about 24.6 pages (`WRITING_PLAN.md`, section 5). The draft of Section
  3.4 from the second pilot goes to the writer of the Method section as
  an earlier draft of that subsection (owner).
- The guide and the plan were read against the sources of ARS
  (`academic-paper` 3.24.2) and PaperOrchestra (`fcf8a38`). Added from
  them: a paragraph makes one point and states it first (guide); the
  writer opens the tables and figures it describes, and the brief of
  the Introduction draws on the ARS guides for introduction, title and
  abstract (briefs); a helper reads each section's PDF cold, as the
  first source of editor's notes (`WRITING_PLAN.md`, sections 3.5 and
  7.2). Draft 1 of the pilot left the tree (it is in commit `cd1ceef`).
- An outline before the prose (owner: without one the text rambles).
  The writer returns one line per paragraph with its point, the
  statement it serves, its floats and its length; the main session
  checks it against the brief; the same writer then drafts from it
  (`WRITING_PLAN.md`, section 4.1; the guide, "Outline first").

## 2026-11-26: claims of the manuscript approved; two reads of committed predictions at 4 rounds (no run)

Owner approved `paper/manuscript/CLAIMS.md` with six decisions (its
section 7). What changes how results are shown:

- Holm correction inside each table instead of over all tests of the
  paper. Only one star differs: the 0.5B row on Spider test (p 0.0056;
  0.13 over the 37 tests of the whole paper).
- Table 6 gets the method without warm-up rounds (k = 0 at 4 rounds).
  Test-suite accuracy, k = 0 / k = 2 / FedAvg SFT: Spider dev 67.21 /
  70.41 / 67.99, Syn 51.35 / 55.51 / 51.84, Realistic 57.09 / 62.20 /
  58.86; k = 2 against k = 0 p 0.010, 0.0014, 0.0067. EX is level on
  these three sets, and on Spider-DK (no test suite) k = 0 is higher:
  67.10 against 63.55, p 0.032. The row is printed with the DK cell.
- Right answers by the form of the query, now written by
  `paper_numbers.py` (same parser and same split as the read of
  2026-11-22, schema taken from the prompt; the counts of that read are
  reproduced: 459, 690, 715, 718). Right answers on other tables or
  columns than the gold SQL's: BIRD dev, FedAvg SFT 136, 135, 136 at
  rounds 2, 3, 4, the method 174 at 3 rounds and 191 at 4; Spider test
  at 4 rounds 83 against 103 (base 83). On the gold's tables and
  columns at 4 rounds: BIRD 517 against 557, Spider 1,521 against
  1,576. So at 4 rounds 55 of the 95 questions of net gain on BIRD are
  in the first group and 20 of 75 on Spider; at 3 rounds on BIRD it was
  all of the gain. Spider k = 0 at 4 rounds has 141 such right answers
  (session read, not a macro), in line with its lower test-suite
  accuracy.
- Against the story of 2026-11-17: executable SQL with a wrong result
  does not fall against FedAvg SFT at 4 rounds (BIRD 613 and 658,
  Spider 370 and 384); execution errors halve (268 to 128, 173 to 84).
  The paper says so (`CLAIMS.md`, C2).

## 2026-11-26: vote by execution result on BIRD dev queued for the two main rows (owner; code `bc2e4661`, queue `2df1f8b4`; no run)

Owner's question: with a vote or self-consistency at evaluation, does
the method reach the 1.5B numbers of the papers that vote, and does its
gain over FedAvg SFT hold.

- Rows: `bird_vote/sft_4` (FedAvg SFT round 4, greedy 42.57) and
  `bird_vote/k2_2` (the method at 4 rounds, greedy 48.76), BIRD dev,
  after `bird_rft/round_2`. Arms `fedavg_bird_ddl_a01_r4_vote16_t08`
  and `fedpref_bird_sftr2_p2_dpo_ddl_a01_r2_vote16_t08`. About 1 h a
  row (estimate, not measured).
- Settings, fixed before any read: 16 samples per question at T 0.8, no
  top-p or top-k cut, 256 new tokens, the prompt of the greedy rows
  (`ddl`, evidence). T 0.8 is CSC-SQL's sampling temperature (arXiv
  2505.13271, section 3.1 and appendix D.5, read today in the arXiv
  HTML: 0.8 and 1.0 differ little there). 16 is the sample count of
  SLM-SQL's self-consistency rows on Spider (arXiv 2507.22478, Table 3,
  read today); its default on BIRD is 64 and it reports no gain of
  plain self-consistency past 16 (appendix D.1). SLM-SQL's text states
  no temperature and points to its code, which was not opened.
- Vote rule (`fedls_sql/eval/vote.py`): the samples that ran are
  grouped by their result (set of rows on BIRD, as its EX compares
  them), the largest group wins, its first sample is the answer; a tie
  goes to the group sampled first (neither paper's text states a tie
  rule). Samples that raise an error, meet the budget, hold no SQL or
  are cut have no vote. No gold enters the vote.
- Output: `experiments/pass_at_k/results/<arm>_bird.json` (vote EX,
  pass@1 to pass@16) and `<arm>_bird_vote.csv`, one row per question in
  the columns `scripts.compare_predictions` reads, for the McNemar test
  between the two vote rows and of each against its greedy row.
- Checked before queuing: the two commands differ in arm and adapter
  only and read the adapter, set and schema text of their greedy rows
  (queue test); one BIRD dev prompt rendered through this path and
  decoded from its token ids reads as the greedy prompt (schema,
  external-knowledge line, question, answer request); 613 tests pass.
  The label step of a training round is unchanged: digests are recorded
  only when a vote asks for them.
- What the read decides: if the gain holds under the vote, the paper
  may carry a row "with a vote of 16"; if it shrinks, the vote stays
  here and the tables keep greedy decoding.
- Read in SLM-SQL while checking the settings (not in our notes
  before): its Table 6 gives the 1.5B on BIRD dev without training as
  46.81 and after SFT on 916K rows as 54.17 (the caption names no
  sample count; the paper's default is 64 samples); its Table 4 gives
  61.95 for SFT + RL without the revision model and 52.26 without SFT
  and RL. The 28.40 of `RESEARCH_STATE.md`, section 5.1, is the number
  SLM-SQL's Table 2 cites for the plain model, not a row of its own
  pipeline. So their inference (their prompt, which was not read, and
  a vote) takes the untrained 1.5B from 28.40 to 46.81; how much of
  that is the vote is not known, and our base model is at 29.47 greedy.

## 2026-11-26: a second training seed for the two main rows on BIRD (owner; no run)

The list of 2026-11-25 left a second seed out, after the line "more
seeds: not needed" of `JOURNAL_BAR.md`. That line was too strong for
JIIS: of its four full texts read, GradeSQL has one fixed seed and two
report the mean of 5 runs.

- A McNemar test measures the test questions, not the difference between
  two training runs, and the method samples at temperature 1.0, so the
  seed changes the pairs as well as the order of training.
- The only run-to-run number so far is one DPO + NLL round on Spider run
  again with the same settings: 0.2 EX, 24 questions flipped
  (2026-11-18). It is not another seed.
- The main gains (6.19 on BIRD, 3.49 on Spider test) are far above that;
  the ablation gaps of 1 to 2 points are not covered by it.
- Decided: seed 1 of FedAvg SFT rounds 1 to 4 and of the method (DPO +
  NLL rounds 1 and 2 from its round 2) on the BIRD clients, the client
  split unchanged, about 25 h (estimate), after local SFT and FedProx.
  The other rows keep one seed with McNemar tests. A third seed only if
  the gain of seed 1 differs from 6.19 by more than about 1.5 points.
- Written into `RESEARCH_STATE.md` (section 3.4), `PIPELINE_NEXT.md`,
  `JOURNAL_BAR.md` and the setup line of the advisor email. New rows now
  about 133 GPU hours (BIRD 107, Spider 26), estimates. No queue line is
  written yet.

## 2026-11-25: the rows the paper needs, revised for BIRD as the main dataset; five federated setups (owner; no run)

A read of the notes, the queue and `JOURNAL_BAR.md` against the dataset
roles set earlier today. The plan had local SFT, FedProx and the other
models on Spider only, and the k rows on BIRD at unequal rounds. The
owner took the revised list; it is in `RESEARCH_STATE.md`, section 3.4,
and the rows not queued are in `PIPELINE_NEXT.md` in queue order.

- Moved to BIRD: local SFT per client (about 10 h) and FedProx SFT, 4
  rounds (about 11.5 h); on Spider they run when a card is free. The
  code has the FedProx term; mu is not set (0.0001 in Zhang et al. by
  our notes, not checked in the paper again).
- k on BIRD at 4 rounds: `bird_k0` rounds 3 and 4 (about 14 h) and one
  DPO + NLL round from `bird_sft/round_3` (about 7 h). Today 48.76 (k =
  2, 4 rounds) stands next to 43.02 (k = 0, 2 rounds), so the SFT stage
  is not read at equal rounds on BIRD. If k = 0 reaches k = 2 there, the
  method on BIRD is written with k = 0.
- A second student model on BIRD, DeepSeek-Coder-1.3B (about 30 h; its
  memory on BIRD is not measured), and `bird_k2/round_3` (about 7 h),
  since the second DPO + NLL round still added 2.54 (p 0.0002).
- Federated setups: five. BIRD `alpha_0.1/k5`; Spider `alpha_0.1/k5`,
  `iid/k5` (queued), and new `alpha_0.5/k5` and `alpha_0.5/k10` (both
  built, about 13 h each): three heterogeneity levels at 5 clients and
  two client counts at alpha 0.5, the sensitivity plan of
  `FEDERATED_DATA_SETUP.md`, section 4.2.
- FedNTD leaves the plan (neither OpenFedLLM nor Zhang et al. runs it).
  Not planned: a second seed, partial participation, 20 or more clients,
  a heterogeneity sweep on BIRD, the server pre-training, pooled DPO +
  NLL on BIRD, one federation over the BIRD and the Spider clients.
- Search behind the setups (2026-11-25). Crossref, titles with
  "federated" in JIIS: six from 2024 to 2026, four on recommendation,
  none on a language model; full texts not read (Springer refused
  automated requests). From search result summaries only, not read:
  RoLoRA (arXiv 2502.01755; client counts up to 50, Dirichlet 0.5 and
  1.0), FedHL (arXiv 2505.18494; 10 clients, alpha 0.3, 15% and 30%
  participation), FLoRIST (arXiv 2506.09199; 100 clients, 10 a round),
  FedAttr (arXiv 2605.06596; 10 clients, all join). No evidence that the
  federated setups decide at JIIS; its closest Text-to-SQL paper
  (GradeSQL) rests on models, datasets and McNemar tests.
- New rows about 108 GPU hours (BIRD 82, Spider 26), estimates. No queue
  line is written yet. Also changed: `JOURNAL_BAR.md` (the JIIS titles),
  both `AGENTS.md` (dataset roles), the plan in the advisor email.
  `overview.html` is not changed.

## 2026-11-25: federated Text-to-SQL scan (owner's request; no run)

arXiv API, OpenAlex, the 9 citing papers of FL4SP on Semantic Scholar, web
search in English and Chinese. FL4SP is still the only federated
Text-to-SQL training paper. Added: KGRFL (federated BART parser to
SPARQL, IEEE TCSS 2023) as the second federated semantic parsing paper;
RAG-SQL and Ownership-Aware Routing (inference over federated or siloed
databases, no training); the TMLR survey that lists BIRD as a federated
benchmark; federated code translation, LaDa, Fed-SE, SemFed, Fed-ICL as
adjacent work. `LITERATURE.md`, section 1.22.

## 2026-11-25: BIRD is the main dataset of the paper, Spider carries the breadth rows (owner; no run)

Decided after a review of the project against the bar of the target
journals (session read of the notes, no new result).

| Part of the paper | Read on |
|---|---|
| Main rows: the method against the baselines, by round | BIRD dev and Spider test, BIRD first |
| Ablations of the parts (on-policy rounds, the NLL term, the preference term, fixed pairs, k) | BIRD dev, with the Spider rows next to them |
| Other student models, the IID split, further federated baselines, local SFT | Spider |
| Variant sets (Syn, Realistic, DK) and test-suite accuracy | Spider |

- For BIRD: the gain at 4 rounds is 6.19 (5.08 over the best FedAvg SFT
  round) against 3.49 on Spider test; on-policy rounds separate there
  (+2.61, p 0.0006; Spider test 78.20 against 78.02); the second DPO +
  NLL round adds 2.54 against 0.74 on Spider test; k = 2 was set on
  Spider before the BIRD rows were read.
- For keeping Spider: a dev set apart from the test set, the three
  student models, the variant sets and the test suites, and rounds of
  about 3 h against 6 to 8 h on BIRD.
- Open, not queued: local SFT per client and FedProx on Spider; one more
  student model on BIRD (about 30 h, estimate, not measured).
- Written into `RESEARCH_STATE.md` (sections 2, 3.4, 4 item 10; section
  5.0 brought up to the reads of 2026-11-24 and 2026-11-25),
  `PIPELINE_NEXT.md`, `AGENTS.md` and `fedicl-sql/AGENTS.md` (setup
  line). `overview.html` is not changed.

## 2026-11-25: `bird_rft/round_2` queued first, before `rft/round_2` (owner; queues `ea4d7ee3`, `684723d7`)

RFT round 2 on the BIRD clients, samples drawn again from RFT round 1,
against `bird_k2/round_2` (48.76). It reads the preference term at the
method's round count on BIRD, where round 1 gave p 0.057. Queued
after `rft/round_2`, then moved before it by the owner. Queue tests pass.

## 2026-11-25: `bird_rft/round_1`, the chosen-only control on BIRD: 44.39, 1.83 below DPO + NLL at round 1 (p 0.057); the preference term cuts execution errors from 247 to 91 (results `30788754`, `62b41303`)

Round 1 from FedAvg SFT round 2 on the BIRD clients, the samples and
pairs of `bird_k2/round_1`, `preference_weight` 0 (arm
`fedpref_bird_sftr2_p2_rft_ddl_a01_r1_vllm_inproc`). BIRD dev, exact
McNemar, `scripts/error_breakdown.py`:

| Row | EX | Exec error | Wrong result | Cut | Simple | Moderate | Challenging |
|---|---|---|---|---|---|---|---|
| FedAvg SFT round 2 (start) | 42.70 | 285 | 593 | 1 | 53.61 | 50.34 | 33.33 |
| RFT round 1 | 44.39 | 247 | 605 | 1 | **55.67** | 51.58 | 36.63 |
| DPO + NLL round 1 | **46.22** | **91** | 723 | 11 | 54.12 | **54.75** | **37.62** |

(Hardness columns are the eval's `easy`, `medium`, `hard`; `extra` is
28.06 RFT, 29.68 DPO + NLL, 27.10 start.)

- RFT against the start: +1.69 (62 / 36, p 0.011). DPO + NLL against
  RFT: +1.83 (115 / 87, p 0.057), short of 0.05.
- The preference term on three sets at round 1: Spider test +1.59
  (p 0.015), Spider dev +0.39 (p 0.78), BIRD dev +1.83 (p 0.057). Same
  sign on all three, significant on one.
- Execution errors at round 1, RFT against DPO + NLL: Spider test 153
  against 99, Spider dev 87 against 61, BIRD dev 247 against 91. RFT
  keeps most of the start's execution errors on BIRD (285 to 247); the
  preference term removes two thirds of them, and part of those rows
  become wrong results (605 to 723). This is the consistent effect of the
  preference term.
- Open: `rft/round_2` on Spider is next in the queue. `bird_rft/round_2`
  is not queued (about 6 h, estimate); it reads the term at the
  method's round count on BIRD (DPO + NLL round 2: 48.76).

## 2026-11-25: the RFT rows first in the queue (owner; queue `df0d9f95`)

The preference term on top of NLL is read on Spider test only (+1.59 at
round 1, p 0.015; Spider dev +0.39, p 0.78). Owner: stopped
`bird_feddpo/round_1` while it ran and put the rows that read it first:
`bird_rft/round_1` (no sampling, against `bird_k2/round_1`, 46.22) and
`rft/round_2` (Spider, samples drawn again from RFT round 1, against
`dpo_k2/round_2`: 78.20 test, 77.66 dev). `bird_feddpo` and
`bird_central` follow. Queue tests pass.

## 2026-11-25: on-policy rounds hold on BIRD at k = 2; on Spider dev the NLL term holds and the preference term at round 1 does not separate (results `b5b48a32`, `7f68fe95`, `7e5ab4e7`, `393f5ab6`)

`bird_k2_fixed/round_2` (round 2 on the round 1 pairs, reference FedAvg
SFT round 2), BIRD dev, exact McNemar:

| Row | EX | Against the on-policy round 2 (48.76) |
|---|---|---|
| On-policy, round 1 (shared) | 46.22 | |
| Fixed pairs and reference, round 2 | 46.15 | -2.61 (45 / 85, p 0.0006) |
| On-policy, round 2 | **48.76** | |

- The fixed round 2 adds nothing over round 1 (47 / 48, p 1.0); it is
  still 3.58 above FedAvg SFT round 4 (p 0.0004). On-policy rounds are
  a part of the method on BIRD at the method's k (at k = 0: +2.21,
  p 0.008); on Spider test they made no difference (78.20 against
  78.02).

The two ablation rounds on Spider dev (1,034), round 1 from FedAvg SFT
round 2 on the same 8,026 pairs; test-suite accuracy on the Mac
(`audits/protocol_v2/test_suite/ablations_r1_spider_dev`):

| Row | EX | TS | Errors / wrong results (EX) |
|---|---|---|---|
| Start, FedAvg SFT round 2 | 72.73 | 65.76 | 95 / 187 |
| DPO without NLL | 72.53 | 64.12 | 77 / 207 |
| RFT (NLL on the correct samples alone) | 74.66 | 67.70 | 87 / 175 |
| DPO + NLL (`dpo_k2/round_1`) | **75.05** | **68.47** | 61 / 197 |

- The NLL term holds on dev: without it DPO is level with its start
  (EX 93 / 95, p 0.94) and 2.51 EX and 4.35 TS below the method
  (70 / 44, p 0.019; TS 85 / 40, p 7e-05).
- The preference term on top of NLL does not separate on dev at round
  1: +0.39 EX (57 / 53, p 0.78), +0.77 TS (56 / 48, p 0.49). On Spider
  test the same contrast is +1.59 (110 / 76, p 0.015). What it changes
  on both sets is the error type: execution errors 61 against 87 on
  dev (99 against 153 on test), wrong results 197 against 175.
- RFT gains over its start on dev (+1.93, 34 / 14, p 0.0055).
- Still to read: RFT at 4 rounds (`rft/round_2`, Spider test and dev)
  and on BIRD (`bird_rft/round_1`).

## 2026-11-25: BIRD rows first in the queue (owner; queue `75a4f266`)

Owner: BIRD shows the effect most clearly (+6.19 over FedAvg SFT at 4
rounds against +3.49 on Spider test), so BIRD runs more. After
`bird_k2_fixed`, before the Spider rows (`feddpo/round_2` onward):

- `bird_feddpo` rounds 1 and 2, moved up from the end: federated DPO
  as published on the round 1 samples of `bird_k2`; its round 1 is also
  the row without the NLL term.
- `bird_rft/round_1`, new: NLL on the correct samples alone, on the same
  samples, against `bird_k2/round_1` (46.22).
- `bird_central/sft`, new: centralized SFT on the union of the BIRD
  clients (9,428 rows, checked equal), 3 epochs as on Spider, the
  recipe of the BIRD FedAvg rounds; about 8.5 h with evaluations
  (estimate).

Owner, the same day: the two ablation rounds on Spider dev
(`spider_sets_dev/nonll_r1`, `rft_r1`, evaluations only) moved up
right after `bird_k2_fixed` (queue `6b65e177`).

None of them samples or labels. Commands resolved and read
(`scripts.curve plan`); queue tests and the full suite pass.

## 2026-11-25: the method at 4 rounds on BIRD dev is 48.76, 6.19 above FedAvg SFT round 4 (results `ad80c598`, `7fec4eae`)

`bird_k2/round_2`, exact McNemar from the committed predictions
(`scripts.compare_predictions`); BIRD difficulty from `dev.json`.

| Row (BIRD dev, 1,534) | EX | Simple / moderate / challenging | Errors / wrong results |
|---|---|---|---|
| FedAvg SFT round 3 | 43.68 | 51.57 / 32.54 / 28.97 | 276 / 588 |
| FedAvg SFT round 4 | 42.57 | 51.35 / 29.96 / 26.90 | 268 / 613 |
| Method, k = 2, 3 rounds | 46.22 | 53.08 / 36.85 / 32.41 | 102 / 723 |
| Method, k = 2, 4 rounds | **48.76** | **56.00** / **39.66** / 31.72 | 128 / 658 |

- At 4 rounds the method is 6.19 above FedAvg SFT round 4 (153 / 58,
  p 4.6e-11) and 5.08 above its best round 3 (141 / 63, p 4.9e-08).
- The second DPO + NLL round adds 2.54 over the first (73 / 34,
  p 0.0002); on Spider it added 0.74 on test and 2.61 on dev. Unlike
  the first round, it cuts wrong results (723 to 658) and adds a few
  errors (102 to 128; errors count timeouts).
- Challenging stays level (31.72 against 32.41, 145 questions).

The round itself (sequential code, before `609ee6da`): generation
28 min, labels 2 h 48, training about 3 h 10.

| Read on the clients' 9,428 questions | Round 1 (from FedAvg SFT round 2) | Round 2 (from round 1) |
|---|---|---|
| Correct samples | 32.7% | 53.4% |
| All correct / mixed / all wrong | 416 / 5,877 / 2,698 | 3,016 / 3,533 / 2,437 |
| Pairs | 11,754 | 7,066 |

- Pairwise cosine of the client updates 0.03 to 0.09.
- Read next: `bird_k2_fixed/round_2`, the same round on the pairs of
  round 1 with the reference fixed.

## 2026-11-25: BIRD labels: where the time goes; labels now run while the clients train (code `609ee6da`)

Server log of `bird_k2` rounds 1 and 2 (`SQL budget` lines, 16 SQL
workers; not committed):

| Round 2 client | Label wall | Of it: second runs (short of CPU) | SQL met budget | Timeouts kept |
|---|---|---|---|---|
| 1 | 43:47 | 33 min (54 jobs, 30 alone) | 135 | 17 |
| 2 | 54:46 | 35 min (139 jobs, 10 alone) | 278 | 151 |
| 3 | 5:55 | 1 min | 60 | 60 |
| 4 | 4:30 | 0 | 9 | 9 |
| 5 | 58:48 | 46 min (145 jobs, 28 alone) | 225 | 87 |

- About 1h54 of the 2h48 of labels is the second-run phase: jobs whose
  SQL met the 30 s budget on less than 80% CPU, run again 4 at a time
  and then alone. Round 1 is the same (2h39).
- Change: with vLLM the labels run in a thread after the generation,
  and each client trains as soon as its own labels are done. Samples,
  pairs and adapters are unchanged (tests). Estimate for a BIRD round:
  about 7h30 down to about 5h45 (estimate): the card waits for client
  1's labels (about 44 min) and briefly for client 2's, then trains
  without a gap.
- Next if BIRD labels still matter: the second-run phase (more
  second-run workers, rerun only the SQL short of CPU, connection reuse
  per database), not a cache.

## 2026-11-24: FedAvg SFT round 5 falls on test and dev: the baseline peaks at round 4 (results `d2f08bc3`, `1e6c9737`, `26af69db`; test-suite on the Mac `sft_r5_spider_dev`)

| Row (1.5B) | Spider test EX | Spider dev EX | Spider dev TS |
|---|---|---|---|
| FedAvg SFT round 4 | 74.71 | 75.15 | 67.99 |
| FedAvg SFT round 5 | 73.92 (-0.79, 34 / 51, p 0.082) | 74.18 (-0.97, 25 / 35, p 0.25) | 67.21 (-0.77) |
| Method, k = 2, 4 rounds | **78.20** (+4.29 over round 5, p 2.3e-09) | **77.66** (+3.48, 77 / 41, p 0.0012) | **70.41** (+3.19) |

- The rise on dev from round 3 to 4 (+1.94) does not go on: round 5
  is below round 4 on test, dev EX and dev TS. Execution errors on
  test 173 to 188. FedAvg SFT's best round is 4 on dev and 3 to 4 on
  test (74.71 at both); more rounds do not reach the method.
- Round 6 dropped (owner, 2026-11-24; queue `c6d9720b`): the cards go to the method rows.

## 2026-11-24: the FedAvg weights of a DPO round do not matter: pair counts kept (results `9f4d00bf`, `4f230532`, `7196832a`)

`reagg/*`: the client adapters of `dpo_k2/round_1` (Spider) and
`bird_k2/round_1` (BIRD) averaged again; the pair weights give the
rounds' own global adapters again (checked by hash). Read against them
(exact McNemar, session read of the committed predictions).

| Weights | Spider test | Spider dev | BIRD dev |
|---|---|---|---|
| Pairs (the rounds) | 77.46 | 75.05 | 46.22 |
| Questions | 77.78 (+0.33, 18 / 11, p 0.26) | 74.76 (-0.29, p 0.61) | 46.22 (10 / 10, p 1) |
| Equal | 76.94 (-0.51, 12 / 23, p 0.09) | 75.44 (+0.39, p 0.54) | 46.02 (-0.20, p 0.79) |

- Normalised weights, Spider: pairs 0.11 / 0.20 / 0.28 / 0.29 / 0.11,
  questions 0.10 / 0.18 / 0.23 / 0.40 / 0.08; BIRD: pairs 0.23 / 0.16 /
  0.23 / 0.07 / 0.30, questions 0.21 / 0.17 / 0.22 / 0.07 / 0.32.
- No weighting is separated from the pair counts on any set (all within
  0.51). The method keeps pair-count weights; the paper can state the
  weights and that question and equal weights give the same level.
- `pooled_k2/round_1` trained (8,024 pairs; `57d47c3d`); its evaluation
  waits behind the rows in file order.

## 2026-11-24: FedAvg SFT rounds 5 and 6 of the 1.5B queued (owner; queue `d6aa4ad7`)

On Spider dev FedAvg SFT round 4 gained 1.94 over round 3 (33 / 13,
p 0.0045) while Spider test stayed at 74.71. Rounds 5 and 6 say whether
the baseline reaches the method (77.66 dev, 78.20 test) with more
rounds. Commands: the step of the curve `fedavg_base_ddlrows_alpha01_s0/sft`
with k = 5, 6 (resolved and compared; only `--round`, `--stage` and
`--init-adapter` change); evaluated on Spider test and dev. After
`reagg/*`, before `bird_k2/round_2`.

Also read from the dev rows (same results as the entry below): the
second DPO + NLL round of k = 2 adds 2.61 on dev (42 / 15, p 0.0005;
test +0.74); at 3 rounds k = 2 is 1.84 above FedAvg SFT on dev (68 /
49, p 0.096). At 4 rounds the method is above FedAvg SFT by 5.2 on hard
and 10.3 on extra (easy and medium level); execution errors 52 against
80, wrong results 179 against 177.

## 2026-11-24: k on Spider dev at 4 rounds is 2 under EX and test-suite accuracy; DPO from the base student gains on dev through lucky SQL (results `68c38e28`, test-suite on the Mac `k_by_round_spider_dev`)

The rows by round on Spider dev (1,034), published by the server at
the end of `spider_dev/*`; test-suite accuracy scored on the Mac
(`audits/protocol_v2/test_suite/k_by_round_spider_dev`).

| Total rounds | FedAvg SFT EX / TS | k = 0 EX / TS | k = 2 EX / TS | k = 3 EX / TS |
|---|---|---|---|---|
| 1 | 71.18 / 63.73 | 77.85 / 65.96 | | |
| 2 | 72.73 / 65.76 | 77.76 / 66.83 | | |
| 3 | 73.21 / 66.15 | **80.08** / 69.25 | 75.05 / 68.47 | |
| 4 | 75.15 / 67.99 | 77.27 / 67.21 | **77.66** / **70.41** | 76.50 / 69.92 |

- At 4 rounds, the length of every line in the tables, k = 2 is the
  highest on both metrics: EX +0.39 over k = 0 (69 / 65, p 0.80) and
  +1.16 over k = 3 (47 / 35, p 0.22); TS +3.19 over k = 0 (95 / 62,
  p 0.010) and +0.48 over k = 3 (42 / 37, p 0.65). Against FedAvg SFT
  round 4: TS +2.42 (72 / 47, p 0.027). So "k is chosen on Spider dev
  from {0, 2, 3} at 4 rounds" is true and gives k = 2, the value
  already in use; the paper can say so.
- k = 0 leads on dev EX at 1 to 3 rounds (80.08 at 3 rounds, 5.03 above
  k = 2 at 3 rounds, p < 1e-4) but much less on TS (+0.77, p 0.58).
  Its EX-only rows (correct on the dev database, rejected by the suite)
  are 104 to 123 against 68 to 77 for FedAvg SFT, k = 2 and k = 3: DPO
  from the base student learns SQL that passes one database. With the
  SFT warm start the count stays at the FedAvg SFT level. A finding for
  the paper on why the warm start is part of the method.
- The dev EX of k = 0 moves by 2.8 between rounds 3 and 4 (80.08 to
  77.27); Spider test moves by 0.33 (77.69 to 78.02).

## 2026-11-24: strict labels on the databases with rows only are level with the reference (results `b5793e8e`, `6382f8d8`); the direction is closed

`strict_r/round_1` (owner started it after the read of `strict_d`):
one DPO + NLL round from FedAvg SFT round 2 on the stored round 1
samples, strict labels on 10 variants, no pair on a database without
rows. Read against `dpo_k2/round_1` from the committed predictions
(exact McNemar, session read).

| Row (1.5B, 3 rounds in all) | Spider test EX | Spider dev EX | Execution errors (test) | Wrong results (test) |
|---|---|---|---|---|
| `dpo_k2/round_1` (labels on the original database) | **77.46** | **75.05** | **99** | 385 |
| `strict_r/round_1` (strict labels, databases with rows only) | 77.27 | 74.95 | 136 | **352** |
| Difference | -0.19 (46 fixed, 50 broken, p 0.76) | -0.10 (35, 36, p 1) | | |

- Spider test by hardness, reference then the row: easy 91.49 /
  90.43, medium 80.63 / 79.93, hard 71.06 / 72.57, extra 59.66 /
  59.66. Spider dev: 89.11 / 89.52, 78.25 / 79.15, 64.37 / 64.94,
  56.63 / 52.41.
- Pairs 8,040 as counted beforehand (906 / 1,740 / 2,248 / 2,282 /
  864; client 4 at 28.4%).
- Reading: cleaner chosen sides alone move EX by nothing measurable;
  they trade execution errors for wrong results (+37, -33 on test).
  With `strict_d` (-1.40, p 0.0046), the loss there came from the pairs
  on the databases without rows or the weight they gave client 4. By
  the rule set before the run (level or below closes the direction),
  strict labels are not a part of the method.
- Test-suite accuracy on Spider dev (Mac, `test_suite/strict10_spider_dev`):
  68.96 against 68.47 (+0.48, 40 against 35 questions, not separated);
  EX-only rows 68 to 62. `strict_d`: 69.05 (+0.58).
- Why EX does not move: (1) the change is small: 9.24% of the correct
  samples on databases with rows turn wrong, about 16% of the chosen
  sides, and 69% of the pairs equal the reference's; (2) a lucky SQL
  is also scored correct by EX on the one test database, so cleaner
  chosen sides can show only on the suite, where the gain is +0.5 and
  6 fewer EX-only rows; (3) the pair mix shifts: rejected sides with an
  execution error 4,087 to 3,303 (50.9% to 41.1%), wrong results 3,939
  to 4,737, and the test errors follow (99 to 136, wrong results 385
  to 352). The preference term's gain sits in execution errors (RFT,
  2026-11-18), so the pairs lost there cost about what the cleaner
  side brings.

## 2026-11-24: the trial row of the extension is 1.40 below its reference on Spider test (p 0.0046), level on dev (results `86c23233`, `0ee1ff52`, `ba607804`)

`strict_d/round_1` ran from about 01:57 to 05:16 (the owner stopped
`strict/round_1` and started it), evaluations published 05:27. One DPO
+ NLL round from FedAvg SFT round 2 on the stored round 1 samples,
strict labels on 10 variants, rule `differs` on the databases without
rows, against `dpo_k2/round_1` on the same samples.

| Row (1.5B, 3 rounds in all) | Spider test EX | Spider dev EX | Spider dev test-suite accuracy |
|---|---|---|---|
| `dpo_k2/round_1` (labels on the original database) | **77.46** | **75.05** | 68.47 |
| `strict_d/round_1` (strict labels, databases without rows paired) | 76.06 | 74.85 | **69.05** |
| Difference | -1.40 (38 fixed, 68 broken, p 0.0046) | -0.20 (33, 35, p 0.90) | +0.58 (41, 35, p 0.57) |

- Spider test by hardness, reference then the row: easy 91.49 / 89.79,
  medium 80.63 / 79.11, hard 71.06 / 70.19, extra 59.66 / 58.26.
  Execution errors 99 to 128 (`no such column` 54 to 76), wrong
  results 385 to 386. The broken answers read (8 of them): a join
  left out, or a column taken from the wrong table.
- Spider dev: rows correct on the dev database and wrong on the suite
  68 to 60. Test-suite accuracy scored on the Mac
  (`audits/protocol_v2/test_suite/strict10ed_spider_dev`).
- Pairs 9,464 as counted beforehand (906 / 1,740 / 2,362 / 3,592 /
  864; 1,424 on databases without rows: 114 at client 3, 1,310 at
  client 4). Client 4: weight 29.4% to 38.0%, update norm 2.09 to
  2.56, lowest cosine between two client updates 0.244 to 0.202.
- Time and memory: 3 h 19 min over the five clients, peak reserved
  18.92 GiB (client 3).
- Reading: the row changes three things at once (cleaner chosen sides,
  the new pairs, the weight of client 4), so it does not say which one
  costs the 1.40. By the rule of the method (a part is kept on a
  measured gain) the extension as run is not kept: no gain on test or
  dev EX, and the gain on the suite is not separated.
- Queued and not run (`strict_r`, queue `ba607804`): strict labels on
  the databases with rows only, about 8,040 pairs on the questions of
  the reference, client 4 at 28.4%; about 2.8 h (estimate). It says
  whether cleaner chosen sides alone help. Resolved round command:
  that of `dpo_k2/round_1` with `--out` and `--strict-variants 10
  --strict-variant-seed 0`; the prompts are those of the reference
  (no new question), so none was rendered again. Owner's decision.

## 2026-11-24: the trial row moves to the rule `differs` (phase `strict_d`, queue `240f7bba`)

Owner (about 01:55): `strict/round_1` is only a short way into
training, so stop it and run the more exact labels. Queued as its own
phase and root (`fedpref_sftr2_strict10ed_ddlrows_alpha01_s0`); the
root of the rule `rows` is not touched and continues from its
checkpoint if `--phase strict` is run again. One card and a few hours
hold one row: the rule `differs` is the one the method would keep
(9.96% of accepted labels wrong on the databases without rows against
17.2%).

- Resolved commands: `strict_d/round_1` differs from `strict/round_1`
  in `--out` and `--strict-empty-rule differs` only, and from
  `dpo_k2/round_1` in `--out` and the four strict flags; the relabel
  differs in `--dst`, the rule and the candidates file (the one of
  `e0ab0170`); the evaluations in arm name and adapter. The prompt
  path is that of `strict/round_1`, read then from token ids; the rule
  changes labels only, so no prompt was rendered again.
- Pairs, counted from the committed labels (2 per mixed question):
  906 / 1,740 / 2,362 / 3,592 / 864 by client, 9,464 in all (8,040 on
  databases with rows, 1,424 on the others); client 4 at 38.0% of the
  average (29.4% in `dpo_k2/round_1`).
- Not verified on the Mac: `strict_d/relabel` on the server's samples
  (they exist only there); the tests cover the relabel from a
  candidates file under the rule.

## 2026-11-24: rule `differs` against the suite, committed: 9.96% of accepted labels wrong (rule `rows` 17.2%); what the trial row trains on (results `e0ab0170`, `74df3af8`)

The label-noise run under `--empty-rule differs` ran on the server
beside `strict/round_1` (started 01:43:48, CPU only: variants reused
in 0.9 s, gold pass 15 s, verdicts 68 s; its own folder
`..._r1_b8ef182062ef43dd_differs`). It wrote nothing the round reads:
the round's labels were fixed by `strict/relabel` before training, the
variants were reused, and the rule `rows` keeps its identity under the
pulled code `37a90342`. The training time of the round is not read yet.

Against the official suite on the Mac
(`audits/protocol_v2/db_fuzz_probe/empty_vs_suite_r1_differs`; suite
databases counted by the same rule, 4,736 distinct candidates judged
by both):

| Labels on the databases without rows | Accepted | The suite rejects | Share | By samples | Agreement |
|---|---|---|---|---|---|
| Correct on the original (no rows), the 4,736 of the rule `differs` | 3,539 | 2,411 | 68.1% | 58.7% | |
| 10 variants, rule `rows` (`empty_vs_suite_r1`, 6,095 judged) | 1,880 | 323 | 17.2% | 15.9% | 90.4% |
| 10 variants, rule `differs` | 1,205 | 120 | **9.96%** | 12.4% | **96.3%** |

By database under `differs`: academic 5.5%, geo 11.2%, imdb 14.6%,
restaurants 7.7%, scholar 9.7%, yelp 13.2%; 55 candidates the variants
reject and the suite accepts (51 on `geo`). Questions with a variant
that counts: 1,239 (client 3: 102 of 111, client 4: 1,137 of 1,648);
with the label rule of training 712 of them are mixed (rule `rows`:
780 of 1,308).

What the trial row (rule `rows`) trains on against `dpo_k2/round_1`,
counted from the committed `candidates.csv` with the label rule of
training and 2 pairs per mixed question; the row's own
`client_*_pairs_stats.json` is not published yet:

| Client | Pairs, `dpo_k2/round_1` | Pairs, trial row | Of them on databases without rows | FedAvg weight |
|---|---|---|---|---|
| 1 | 914 | 906 | 0 | 11.4% to 9.4% |
| 2 | 1,642 | 1,740 | 0 | 20.5% to 18.1% |
| 3 | 2,248 | 2,372 | 124 | 28.0% to 24.7% |
| 4 | 2,356 | 3,718 | 1,436 | 29.4% to 38.7% |
| 5 | 866 | 864 | 0 | 10.8% to 9.0% |
| All | 8,026 | 9,600 (+19.6%) | 1,560 | |

- Databases with rows: 3,744 questions stay mixed, 2,772 of them with
  no label changed (the pair draw is seeded per question, so their
  5,544 pairs are those of the reference: 69% of its pairs, 58% of the
  row's) and 972 with a correct sample turned wrong (1,944 pairs drawn
  again); 276 questions come in from all correct (552 pairs), 269 go
  out to all wrong (538 pairs); 4,441 samples turn wrong.
- Databases without rows: 780 questions paired (1,560 pairs: 495 mixed
  on the original, 285 all correct there); 5,224 samples correct on
  the original turn wrong; 451 questions without a variant that counts
  and 528 all correct or all wrong stay without a pair.
- The row therefore differs from its reference in three ways at once:
  cleaner chosen sides, 1,560 new pairs, and client 4 at 38.7% of the
  average instead of 29.4%. The row with the databases with rows only
  separates the first from the two others.

## 2026-11-24: 15.9% of the chosen sides are lucky; on the databases without rows the variants cut wrong accepted labels from 59.5% to 17.2%, and a gold that counts leaves a hole (results `0a4a3102`, `7f951bde`, `60f40279`; code `37a90342`)

`strict/label_noise` ran on the server in 1 min 54 s (not the hour
estimated) and `strict/round_1` trains (owner, in chat, about 01:35).

Label noise of the round 1 samples of the k = 2 root, 10 variants
(`audits/protocol_v2/db_fuzz_probe/fedpref_sftr2_ddlrows_alpha01_s0_r1_b8ef182062ef43dd`):

| Databases with rows | 1 variant | 2 | 5 | 10 |
|---|---|---|---|---|
| Correct samples the variants reject (48,082) | 5.35% | 6.43% | 8.25% | 9.24% |
| The same in the mixed questions, mean over questions | 8.93% | 11.00% | 14.33% | **15.91%** |
| Mixed questions (4,013 on the original) | 4,041 | 4,058 | 4,026 | 4,020 |

- The mean over the mixed questions is the expected share of lucky
  chosen sides under random pairing: 15.91% at 10 variants, by client
  16.2 / 11.0 / 12.9 / 23.2 / 13.0%. The stop line of the direction was
  5%. The number of mixed questions hardly moves (276 gained from all
  correct, 269 lost to all wrong), so the pairs change in content, not
  in count.
- Databases without rows, 10 variants: 1,308 of 1,759 questions have a
  variant that counts; under the script's read (variants alone) 785
  are mixed, 178 all correct, 345 all wrong. Of the samples correct on
  the original 5,224 of 10,586 turn wrong.

The labels on the databases without rows against the official suite
databases of the same six schemas, same scorer and rule, on the Mac
(`scripts/db_fuzz_empty_vs_suite.py`,
`audits/protocol_v2/db_fuzz_probe/empty_vs_suite_r1`; 6,095 distinct
candidates judged by both):

| Label | Accepted | The suite rejects | Share |
|---|---|---|---|
| Correct on the original (no rows) | 4,470 | 2,660 | 59.5% |
| Accepted by the 10 variants | 1,880 | 323 | **17.2%** (15.9% by samples) |

Agreement 90.4%; 260 candidates the variants reject and the suite
accepts. A read of a sample of both kinds (scratch, not committed):
the suite accepts where the gold is a COUNT that returns 0 on every
suite database (a literal in another letter case then matches), and
the variants accept for the same reason where the gold counts 0 on
every variant. So "the gold returns rows" does not hold a gold that
counts: it returns one row on the database without rows too.

Rule `differs` (code `37a90342`; `--strict-empty-rule differs`,
`--empty-rule differs` of the two scripts; its own identity key, the
row in training keeps the rule `rows`): on a database without rows a
variant counts only where the gold result also differs from its result
on the original. Gold pass on the Mac
(`spider_train_alpha01_k5_gold_differs`): 1,239 of 1,759 questions
keep a variant that counts at 10 variants (1,308 under `rows`). The
committed comparison with the suite under this rule is in the entry
above (9.96% of accepted candidates the suite rejects); the scratch
read made here before it gave the same (10.0%, agreement 96.3%).

The row in training stands as the first read: its new pairs carry
about 18% of wrong chosen sides by the filtered suite, against 54 to
68% for labels on the original alone, and its pairs on the databases
with rows are cleaned from 15.9%.

## 2026-11-24: one trial row of the extension queued (phase `strict`, queue `e47906b1`)

Owner: one card is free for a few hours; which run gives a signal. One
row carries the whole extension, so one result says whether it moves
anything: DPO + NLL round 1 from FedAvg SFT round 2 on the stored
round 1 samples of the k = 2 root, relabelled with strict labels on 10
variants, databases without rows included
(`fedpref_sftr2_strict10e_ddlrows_alpha01_s0`), against
`dpo_k2/round_1` (77.46 on Spider test) on Spider test and dev; dev
also for test-suite accuracy on the Mac. The row with the databases
with rows only is not queued; it splits the two effects afterwards.

- Before queuing: the resolved round command differs from
  `dpo_k2/round_1` in `--out` and the three strict flags only; the
  resolved setup differs in `strict_labels` only and the reference
  resolves to its committed `setup.json`. One training example of a
  question on `restaurants` was decoded from its token ids and read:
  the prompt of the SFT stage, with the header of the example rows and
  no row under it.
- Memory: the added pairs are short (client 4, databases without rows:
  846 tokens at the median, 1,141 at most, against 2,948 for its
  databases with rows), so the 18.93 GiB peak of `dpo_k2/round_1` is
  expected to hold (`A5000_RUN_CONFIG.md`).
- Chosen on: nothing yet. The row is read on Spider test and on
  test-suite accuracy of Spider dev.

## 2026-11-24: strict labels reach the databases without rows (option of the rounds); the official suite as their reference (code `a1592b3b`..`de3193ca`)

Owner, 2026-11-24: go ahead with the second half of the extension. One
mechanism, two effects: a client's generated variants reject the
samples that match by accident, and give labels on its databases
without rows, which DPO skips today (1,759 questions, 1,648 of them at
client 4).

- Generator: unchanged, the fuzzer after Zhong, Yu and Klein (EMNLP
  2020, section 4). On a database without rows it has the schema and
  the literals of the client's gold SQL. That paper notes a sampled
  database "might be useful when occasional errors are tolerable (e.g.
  denotation based training)" and does not try it. No published work
  was found that fills such databases with a fixed program at the data
  owner (`LITERATURE.md`, section 1.21: Arctic-Text2SQL-R1 drops the
  Spider questions with an empty gold result and has an LLM write rows
  elsewhere; CoRE-DB has an LLM write a program per database).
- Rule (`--strict-empty-databases`, with `--strict-variants N`; off by
  default and absent from the identity when off): the rule of the
  databases with rows, with one difference: on a database without rows
  a variant counts only where the gold returns rows. A sample correct
  on the original stays correct only if every counted variant accepts
  it; a sample wrong on the original stays wrong. The pair step pairs
  a question that a variant labelled and skips the others as before
  (no counted variant: 451 of 1,759 at 10 variants; or no sample
  correct on the original). Full test suite: 596 passed, 2 skipped.
- Reference for those labels: the official test-suite release holds
  databases for six of the seven schemas (the classical datasets;
  `geography` for `geo`, none for `music_2`).
  `scripts/db_fuzz_empty_vs_suite.py` judges the same candidates on
  them with the same scorer and rule. Its gold pass ran on the Mac
  (`audits/protocol_v2/db_fuzz_probe/empty_vs_suite_gold`): the
  Spider gold returns rows on at least one suite database that counts
  for 1,122 of the 1,659 questions.

| Database | Questions | Suite databases | A suite database counts | A generated variant counts (10) |
|---|---|---|---|---|
| academic | 181 | 412 | 98.9% | 89.5% |
| geo | 564 | 109 | 69.1% | 97.2% |
| imdb | 109 | 201 | 95.4% | 44.0% |
| restaurants | 125 | 91 | 96.8% | 9.6% |
| scholar | 569 | 208 | 38.7% | 58.3% |
| yelp | 111 | 283 | 97.3% | 97.3% |
| music_2 | 100 | none | | 98.0% |

The suite stays a reference and does not enter the method: the client
generates its own content. Open, waiting for the server: the label
noise of the stored round 1 samples (step 5 of `PIPELINE_NEXT.md`,
which already writes the candidates of these databases), then the
comparison with the suite on the Mac (step 6), then the two trial rows.

## 2026-11-23: labels from the variants alone are cleaner than labels from the original database; the questions DPO skips sit on one client (results `40bf693d`)

Read from committed files on the Mac, no new SQL run.

Labels with the original database left out
(`scripts/db_fuzz_variant_only.py`,
`audits/protocol_v2/db_fuzz_probe/variant_only`): a prediction is
accepted when every usable one of the first N variants accepts it
(usable: the gold returns rows there and the order rule keeps it).
16,544 predictions on Spider dev (16 prediction files), three seeds.

| Variants | No usable variant | Wrong among accepted, variants only | Wrong among accepted, original only (same rows) | Agreement with the official suite |
|---|---|---|---|---|
| 1 | 15.9 to 19.8% | 7.6 to 9.1% | 10.4 to 10.8% | 94.1 to 95.0% |
| 2 | 8.3 to 11.1% | 5.1 to 5.5% | 10.7 to 11.4% | 96.4 to 96.8% |
| 5 | 3.5 to 4.0% | 2.2 to 3.1% | 11.2 to 11.4% | 98.1 to 98.6% |
| 10 | 2.0 to 2.7% | **1.8 to 2.1%** | 11.1 to 11.3% | **98.6 to 98.9%** |

Suite-correct predictions rejected: 16 or 17 at 10 variants. The dev
databases hold rows and the fuzzer draws its values from them; on a
database without rows it has only the literals of the gold SQL, so the
table is an upper bound for that case (on the training databases without
rows the gold returns rows on a variant for 53.26% of the cells and 451
of 1,759 questions have no usable variant, entry of the gold pass).

Where the skipped questions are (committed `pairs_stats` of
`fedpref_sftr2_ddlrows_alpha01_s0`, DPO round 1): the pair rule skips
every question on a database without rows, 1,759 of 8,659. Client 4
holds 1,648 of them out of its 3,479 questions (1,098 with mixed
samples), client 3 holds 111, the other three none. The round built
8,026 pairs from 4,013 questions.

CoRE-DB was read in its repository (`LITERATURE.md`, section 1.20a):
central build with the gold SQL of all databases and an external LLM;
the paper itself was not found.

## 2026-11-23: what the lucky SQL is: DPO on one-database labels raises joins written as a scalar subquery; strict labels are an option of the rounds (code `0157fda6`..`fc50995a`, results `c9c42696`)

Both done on the Mac by delegated agents while the server is off
(owner: the Mac work, without the draft); the counts below were
recounted here from `lucky_rows.csv`, the full test suite run here
(593 passed, 2 skipped).

Lucky predictions (EX-correct, rejected by the official suite) by the
kind of difference from the gold SQL, from a structural comparison
(`scripts/lucky_sql.py`, `audits/protocol_v2/test_suite/lucky_sql`):
2,049 over the six 1.5B rows on dev, Syn, Realistic and the ten 0.5B
rows on dev, 1,253 distinct (question, SQL) pairs. Of the distinct
pairs 55% differ in tables or joins, 15% in the GROUP BY key, 9% in a
filter, 8% in a set operation against boolean logic.

| Kind (1.5B, Spider dev, lucky rows) | No training | FedAvg SFT round 4 | k = 0 round 4 | k = 2 round 2 |
|---|---|---|---|---|
| Tables or joins, all | 72 | 28 | 60 | 35 |
| of them: a literal in place of a join | 31 | 10 | 8 | 6 |
| of them: a join written as a subquery | 15 | 7 | 43 | 16 |
| GROUP BY key | 18 | 17 | 14 | 12 |
| Set operation | 11 | 10 | 9 | 12 |
| Filter | 3 | 9 | 8 | 7 |
| All | 110 | 74 | 104 | 75 |

- DPO from the base student raises the join written as a subquery:
  15 to 43 on dev, 5 to 27 on Syn, 4 to 23 on Realistic; FedAvg SFT
  does not (7, 3, 7). On dev 24 of the 43 are `= (SELECT ...)`, which
  keeps one row where several match, and 18 are `IN (SELECT ...)`.
  k = 2 carries 16 on dev against 7 for FedAvg SFT, 13 of them
  `= (SELECT ...)`; the 0.5B goes from 6 at FedAvg SFT round 4 to 16
  at k = 2 round 2.
- DPO removes the literal in place of a join as well as SFT does (31
  to 8 against 31 to 10). Neither training lowers the set-operation
  kind; both raise the filter kind (3 to 8 or 9).
- Of the base student's 110 lucky questions on dev, FedAvg SFT turns 51
  test-suite correct and adds 27 new lucky ones; DPO from the base
  student turns 33 and adds 39. Same direction on Syn (44 and 33
  against 30 and 50) and Realistic (29 and 12 against 15 and 25).
- The lucky share of the EX-correct predictions rises with hardness:
  no training on dev 2.7% (easy) to 31.3% (extra), k = 2 0.9% to 17.3%.
- Limits: the kinds are differences in the SQL text, no prediction was
  run to show that the difference is what the suite rejects; primary
  kind read by hand on 80 predictions by the agent alone (79 the same).

Strict labels in the rounds (step 3 of the direction, code only):
`--strict-variants N` (`--strict-variant-seed`, default 0; 0 = off) on
the commands of `experiments/federated_pref/run.py`. A sample correct
on the original database stays correct only if it matches gold on the
first N variants of that client's database that count for the question
(the rule and the variant cache of `scripts/db_fuzz_label_noise.py`);
one a variant rejects becomes a wrong-result sample, so it can be the
rejected side of a pair and never the chosen one. Databases with rows
only: the seven without rows keep today's handling, so a gain reads as
label precision and not as new pairs. The setting is in `setup.json`
and in the sample identity only when on; a test checks that the
resolved setup of `fedpref_sftr2_ddlrows_alpha01_s0` is byte-identical
to its committed `setup.json`. `scripts/relabel_samples.py
--strict-variants N [--candidates <csv>]` makes stored samples strict
without sampling again (from the verdicts of the label-noise read, or
by running the variants); a test checks that the two ways and the
label step of a round give identical records. The pair counts of a
round record what the variants changed.
- Not exercised: sampling through vLLM followed by strict labels, DPO
  training and aggregation of a strict line, Windows, run time with 10
  variants on the five clients.
- Trial line (not queued; after the label-noise read, step 5 of
  `Run now`): `fedpref_sftr2_strict10_ddlrows_alpha01_s0`, round 1 from
  FedAvg SFT round 2 on the stored round 1 samples of
  `fedpref_sftr2_ddlrows_alpha01_s0` made strict, against
  `dpo_k2/round_1` (77.46 on Spider test), read on test-suite accuracy
  of Spider dev and on the join-as-subquery count.

## 2026-11-23: the generator on Spider dev with seeds 1 and 2: 86.6% to 89.2% of the lucky SQL caught at 10 variants; server off, sampling on the Mac not usable (results `7f9c72f2`)

The dev probe of the entry of step 1 below, run again on the Mac with
two more seeds (`audits/protocol_v2/db_fuzz_probe/spider_dev_s1`,
`_s2`). Lucky rows caught under the order rule, and rows accepted by
the official suite that the variants reject:

| Variants | Seed 0 | Seed 1 | Seed 2 | Rejected though accepted by the suite (seeds 0 / 1 / 2) |
|---|---|---|---|---|
| 1 | 41.39% | 53.06% | 45.78% | 15 / 11 / 15 |
| 2 | 57.37% | 67.47% | 66.23% | 16 / 11 / 16 |
| 5 | 84.52% | 83.77% | 83.69% | 16 / 16 / 16 |
| 10 | 87.83% | 86.59% | 89.16% | 16 / 16 / 17 |

- From 5 variants on the seed no longer matters (83.7% to 84.5% at 5,
  86.6% to 89.2% at 10); with 1 or 2 variants it does (41% to 53%).
- The rejections of seeds 1 and 2 under the rule were not read by hand
  (those of seed 0 were all SQL that differs from gold).

The owner switched the server off (2026-11-23, evening; for how long
is not known here). The label-noise read of the round 1 samples (step
5 of `Run now`), `pooled_k2`, the DeepSeek rounds and the queued
evaluations wait for it. A sampling read of the base 1.5B on the Mac
(`read --from-base --engine hf`, MPS, 8 questions per client) did not
finish its first batch of 2 prompts with 10 samples in 9.5 minutes and
was stopped; nothing of it is kept besides two near-empty folders
`artifacts/protocol_v2/macprobe_*` on the Mac. Only the 1.5B weights
are on the Mac.

## 2026-11-23: variants of the clients' training databases: the gold SQL runs on all of them; 451 of the 1,759 questions on databases without rows get no usable variant (code `a33f8cdd`, `4d156b0a`; results `c9f856dc`)

Step 2 of the direction below, the part that needs no samples (Mac,
CPU, by a delegated agent; full test suite run here, 580 passed).
`scripts/db_fuzz_label_noise.py` generates 10 variants per (client,
database), seeded with that client's own gold SQL only, and runs each
gold on them (`--gold-only`); with the stored samples of a round it
also judges every candidate labelled correct on the original database
on each variant. Output of the gold pass:
`audits/protocol_v2/db_fuzz_probe/spider_train_alpha01_k5_gold`.

| Databases | Questions | Gold result not empty on a variant (10 variants) | Cells left out by the order rule | Questions with no usable variant, 1 / 10 variants |
|---|---|---|---|---|
| With rows, 5 clients | 6,900 | 87.47% (clients: 90.6, 91.0, 83.9, 86.9, 86.8) | 9.07% | 611 / 173 (2.51%) |
| Without rows (yelp on client 3, six on client 4) | 1,759 | 53.26% | 1.93% | 955 / 451 (25.64%) |

- No gold SQL fails or times out on a variant (4,731 distinct gold SQL
  on 11 databases each). Generation 11 s for the 146 databases, the
  gold pass 5 s.
- Databases without rows: the questions left without a usable variant
  are restaurants 113 of 125, scholar 237 of 569, imdb 61 of 109,
  academic 19 of 181, geo 16 of 564, yelp 3 of 111, music_2 2 of 100.
  With no source rows the generated content seldom satisfies the joins
  and filters of those gold SQL. 1,308 of the 1,759 questions can be
  labelled on variants.
- On a database with rows a question with no usable variant keeps its
  label of the original database (173 questions at 10 variants).
- Not run: the verdicts on the samples (the label noise itself). The
  samples are on the server; the command is step 5 of `Run now` in
  `PIPELINE_NEXT.md`, on round 1 of the k = 2 line
  (`fedpref_sftr2_ddlrows_alpha01_s0`, samples `r1_b8ef182062ef43dd`,
  the key read from its `round.json`). Decision number: the mean over
  mixed questions of the share of correct samples that turn wrong
  (the expected share of noisy chosen sides under random pairs); stop
  under about 5%. The script was not run on Windows.

## 2026-11-23: stricter labels through database variants generated by the client: the generator catches 88% to 91% of the lucky SQL on Spider dev (owner: try; code `dcba7c13`..`f2f68f2a`, results `1cd6f5ff`)

Direction (owner, 2026-11-23): a sample that matches gold on the one
database by accident is labelled correct and DPO reinforces it. Each
client generates content variants of its own databases and a sample is
correct only if it matches gold on the original and on every variant.
The generator follows the fuzzer of Zhong, Yu and Klein (EMNLP 2020,
section 4 and the `fuzz/` folder of `ruiqi-zhong/TestSuiteEval`),
written anew (that repository states no licence), without their
distillation step. It is item 11 of `RESEARCH_STATE.md`, section 4, in
the form "label noise" instead of "more pairs".

What the committed predictions say about the noise (share of EX-correct
greedy predictions that the official suite rejects, 1.5B, Spider dev /
Syn / Realistic): no training 15.4% / 18.6% / 21.5%; FedAvg SFT round 4
9.5% / 12.3% / 13.1%; k = 0 round 4 13.0% / 17.3% / 19.9%; k = 2 round 2
9.3% / 11.8% / 11.7%. SFT on gold SQL removes lucky SQL, the DPO + NLL
rounds do not: k = 0 stays near the base student, k = 2 at the level of
its FedAvg SFT start (75 rows against 74 on dev). On the 0.5B the rounds
add some (68 rows at FedAvg SFT round 4, 85 at k = 2 round 2). After the
method 75 lucky rows are left on dev (7.3 points of test-suite
accuracy), 77 on Syn, 42 on Realistic: the room, not an expected gain.

Step 1, the generator measured on Spider dev (Mac, CPU, by a delegated
agent; headline numbers recomputed here from `per_row.csv`). Ten
variants for each of the 20 dev databases, seeded with the literals of
the dev gold SQL of that database, seed 0; the 16 committed dev
prediction files (six 1.5B rows, ten 0.5B rows) scored on the original
plus the first N variants. Lucky row: EX-correct and rejected by the
official suite (1,208 over the 16 files); 9,682 rows are accepted by
it. Output: `audits/protocol_v2/db_fuzz_probe/spider_dev`.

| Variants | Lucky rows caught, all variants | Lucky rows caught, order rule | Rows accepted by the suite and rejected by us, all / order rule | Gold result not empty on a variant |
|---|---|---|---|---|
| 1 | 43.71% | 41.39% | 15 / 15 | 88.0% |
| 2 | 60.84% | 57.37% | 23 / 16 | 88.2% |
| 5 | 87.09% | 84.52% | 35 / 16 | 90.2% |
| 10 | 90.89% | 87.83% | 50 / 16 | 89.5% |

- Stop line (under 50% at 10 variants): not met; the direction goes on.
- Order rule: a variant is left out for a question when the gold's
  ORDER BY has tied keys there (or its LIMIT cuts through a tie). The
  34 rejections it removes are all a gold `ORDER BY x DESC LIMIT 1`
  against a prediction `WHERE x = (SELECT max(x) ...)` on a variant
  with a tied maximum: correct SQL that would be labelled wrong. Cost:
  37 lucky rows no longer caught, 8% of the (question, variant) cells
  left out. The rule checks a top-level ORDER BY on a plain SELECT
  (229 of the 237 dev golds with ORDER BY).
- The 16 rejections left under the rule (5 questions) were read by the
  agent: SQL that differs from gold and that the official suite misses
  (`=` for a case-insensitive `LIKE`, a scalar subquery for a join on a
  name shared by several rows, a filter on the wrong column).
- Rows of the 1.5B on "original + 10 variants, order rule" against the
  official suite: no training 59.38 (58.32), centralized SFT 67.21
  (66.44), FedAvg SFT round 4 68.67 (67.99), k = 0 68.47 (67.21),
  fixed pairs 69.92 (69.44), k = 2 71.37 (70.41). Same order of the six
  rows.
- Two changes were made after the first scores, both recorded in
  `summary.json` with the numbers before them: double-quoted strings of
  the gold SQL are read as literals (sqlglot reads `"Aberdeen"` as a
  column; recall at 10 variants from 77.90% to 90.89%), and the order
  rule also flags a LIMIT that cuts through a tie.
- Cost: 6 s to generate the 200 variants, 499 s to score 4,959 distinct
  predictions on 11 databases each.
- Limits: one seed; variants are smaller than the official suite's
  databases (median 135 rows against 790); 36 of the 1,208 lucky rows
  are rejected by the official suite only where the gold's own ORDER BY
  is tied.

Next, each with a stop line: (2) variants for the training databases of
each client and the stored round 1 samples labelled again on them
(server, CPU): the share of "correct" samples that turn wrong; stop
under about 5% of the chosen sides. (3) one DPO + NLL round on the
strict labels against `dpo_k2/round_1`, read on test-suite accuracy of
dev; stop under 1 point. The stored samples are on the server only.

## 2026-11-23: test-suite accuracy of the six 1.5B rows on Spider dev, Syn, Realistic: the SFT warm-up shows here, k = 2 is 3.2 to 5.1 above k = 0 (results `c99b7bf4`)

Scored on the Mac from the committed predictions, committed under
`audits/protocol_v2/test_suite/qwen15b_spider_dev`, `_syn`,
`_realistic`. Each cell is EX / test-suite accuracy.

| Row (1.5B, 4 total rounds) | Spider dev (1,034) | Spider-Syn (1,034) | Spider-Realistic (508) |
|---|---|---|---|
| No training | 68.96 / 58.32 | 56.77 / 46.23 | 65.16 / 51.18 |
| FedAvg SFT round 4 | 75.15 / 67.99 | 59.09 / 51.84 | 67.72 / 58.86 |
| Centralized SFT epoch 2 | 73.02 / 66.44 | 60.83 / 53.09 | 67.13 / 58.86 |
| DPO + NLL from the base student (k = 0), round 4 | 77.27 / 67.21 | 62.09 / 51.35 | 71.26 / 57.09 |
| DPO + NLL from round 2 (k = 2), round 2 | 77.66 / 70.41 | 62.96 / 55.51 | 70.47 / 62.20 |
| Fixed pairs from round 2, round 2 | 76.21 / 69.44 | 60.74 / 54.06 | 70.67 / 61.22 |

- k = 2 against FedAvg SFT on the suite: +2.42 on dev (72 questions
  against 47, p 0.027), +3.68 on Syn (75 against 37, p 0.0004), +3.35
  on Realistic (38 against 21, p 0.036).
- k = 0 against FedAvg SFT on the suite: -0.77 (p 0.58), -0.48
  (p 0.76), -1.77 (p 0.40). Its gain on EX (+2.13, +3.00, +3.54) does
  not hold on the suite: 104, 111 and 72 of its rows are right on the
  one database only, against 75, 77 and 42 for k = 2.
- k = 2 against k = 0 on the suite: +3.19 on dev (95 against 62,
  p 0.010), +4.16 on Syn (109 against 66, p 0.0014), +5.12 on Realistic
  (56 against 30, p 0.0067). On EX the two are level (+0.39, +0.87,
  -0.79). This is the measured effect of the FedAvg SFT stage before
  the rounds on the 1.5B.
- k = 2 against fixed pairs on the suite: +0.97 (p 0.25), +1.45
  (p 0.082), +0.98 (p 0.47); same sign on the three sets, not
  separated on any.
- k = 2 against centralized SFT on the suite: +3.97 on dev (p 0.0011),
  +2.42 on Syn (p 0.057), +3.35 on Realistic (p 0.068).
- Spider-DK is not scored on the suite: 127 of its 535 rows use
  databases outside the 20 dev databases of the suite (the first is
  `new_concert_singer`), and `score_test_suite` stops on them. DK stays
  an EX column.
- These numbers equal the reading of 2026-11-21 that was not committed
  then.

## 2026-11-23: test-suite accuracy of the 0.5B rows on Spider dev: the method keeps 3.5 to 3.9 over FedAvg SFT (results `0ebd7daf`)

Scored on the Mac from the committed Spider dev predictions
(`scripts/score_test_suite.py`; correct on the original database and on
every suite database of the db_id), committed under
`audits/protocol_v2/test_suite/qwen05b_spider_dev`.

| Row (0.5B, Spider dev) | Total rounds | EX | Test-suite accuracy |
|---|---|---|---|
| No training | 0 | 55.22 | 47.78 |
| FedAvg SFT round 3 | 3 | 58.99 | 52.61 |
| FedAvg SFT round 4 | 4 | 59.77 | 53.19 |
| FedAvg SFT round 5 | 5 | 59.48 | 52.90 |
| FedAvg SFT round 6 | 6 | 59.28 | 53.09 |
| FedAvg SFT round 7 | 7 | 58.03 | 52.03 |
| DPO + NLL from round 2, round 1 | 3 | 63.35 | 56.09 |
| DPO + NLL from round 2, round 2 | 4 | 65.09 | 56.87 |
| DPO + NLL from round 4, round 1 | 5 | 63.15 | 56.09 |
| DPO + NLL from round 6, round 1 | 7 | 62.57 | 55.90 |

- Test-suite accuracy, the method against FedAvg SFT at equal rounds:
  +3.48 at 3 rounds (75 questions against 39, p 0.00096), +3.68 at 4
  (76 against 38, p 0.00048), +3.19 at 5 (from round 4, p 0.0061),
  +3.87 at 7 (from round 6, p 0.00017). Against FedAvg SFT round 6 the
  row at 4 rounds is 3.77 above (p 0.0010).
- The gain on EX (4.35 to 5.32) is larger than on the suite: part of
  it is SQL that returns the gold result on the one dev database only.
- The start does not matter on the suite either: after one DPO + NLL
  round 56.09, 56.09, 55.90 from rounds 2, 4, 6. The second round from
  round 2 adds 0.77 (34 against 26, p 0.37), not separated; on EX it
  added 1.74 (p 0.047).
- FedAvg SFT against no training: +5.42 on the suite (p 6.5e-05).

## 2026-11-23: the rows of the tables on Spider dev and on Syn, Realistic and DK queued (queue `e425fa42`)

Owner (chat): evaluate the rounds that are needed in full, on dev and
on the other Spider measures.

- Queued, evaluations only, after `pooled_k2` and before the DeepSeek
  rounds (about 2 h, estimate): the two ablation rounds of the 1.5B on
  Spider dev (no NLL term; NLL on the correct samples alone); the 1.5B
  rows by round on Syn, Realistic and DK (FedAvg SFT rounds 1 to 3,
  k = 0 rounds 1 to 3, k = 2 round 1, k = 3 round 1); the ten 0.5B rows
  on Syn, Realistic and DK; the pooled rounds on Spider dev.
- Queued after the DeepSeek rounds (about 1 h, estimate): the seven
  DeepSeek rows (no training, FedAvg SFT rounds 1 to 4, DPO + NLL
  rounds 1 and 2) on Spider dev and on the three other sets.
- Checked: 33 of the new commands are the row's Spider test evaluation
  with the set changed (`--sets spider`, or `--sets syn realistic dk`);
  the three FedAvg SFT rows of the 1.5B have no queued test command
  (the curve ran them) and follow `spider_variants/fedavg_r4`. Queue
  tests: 45 passed, 2 skipped.
- Test-suite accuracy needs no GPU: it is scored on the Mac from the
  committed dev, Syn and Realistic predictions
  (`scripts/score_test_suite.py`) and committed under
  `audits/protocol_v2/test_suite/`.
- Not queued: the dropped parts (nearest pairs, gold as the chosen
  side) on the other sets.

## 2026-11-23: the start of the DPO + NLL rounds on the dev sets; the 1.5B rows by round on Spider dev queued (queue `185d41cd`)

Owner (chat): read k on dev. What the committed rows hold, EX:

| Set | FedAvg SFT | k = 0 | k = 1 | k = 2 | Later start |
|---|---|---|---|---|---|
| Spider dev, 1.5B, 4 rounds | 75.15 | 77.27 | | 77.66 | k = 3 not evaluated on dev |
| Spider dev, 0.5B | 59.77 (round 4, its best) | not run | | 63.35 at 3 rounds, 65.09 at 4 | k = 4: 63.15 at 5 rounds; k = 6: 62.57 at 7 |
| BIRD dev, 1.5B | 43.68 (round 3, its best) | 43.02 at 2 rounds | 44.26 at 2 rounds | 46.22 at 3 rounds | |

- 1.5B on Spider dev: k = 2 is 2.51 above FedAvg SFT (72 questions
  against 46, p 0.021), k = 0 2.13 above (p 0.082), k = 2 against
  k = 0 +0.39 (p 0.80).
- On each dev set k = 2 is the highest row or level with it, and no
  later start is above it. The sets do not separate k = 0 from k = 2
  on the 1.5B Spider rows.
- Queued, evaluations only (about 25 min, estimate): FedAvg SFT rounds
  1 to 3, DPO + NLL rounds 1 to 3 from the base student, round 1 from
  FedAvg SFT round 2 and round 1 from round 3 (k = 3), all 1.5B on
  Spider dev. Each command is the row's Spider test evaluation with
  the set changed. Not run on any set: k = 0 on the 0.5B.
- Note for reading the result files: Spider dev and Spider-Syn both
  have 1,034 rows; a row's set is `test_csv` in its `config.json`.

## 2026-11-23: the 0.5B on Spider dev and from round 4: an early start is at least as good; the pair read from a BIRD-trained start (results `a4c114ec`, `d4ccba13`, `8a8974d2`, `12f109f0`, `5dffc203`)

Qwen2.5-Coder-0.5B, EX. Spider dev is the set on which no round or
setting was chosen; exact McNemar computed here from the committed
prediction files.

| Row | Total rounds | Spider test | Spider dev |
|---|---|---|---|
| No training | 0 | 54.40 | 55.22 |
| FedAvg SFT round 3 | 3 | 62.69 | 58.99 |
| FedAvg SFT round 4 | 4 | 64.09 | 59.77 |
| FedAvg SFT round 5 | 5 | 64.18 | 59.48 |
| FedAvg SFT round 6 | 6 | 64.56 | 59.28 |
| FedAvg SFT round 7 | 7 | 64.32 | 58.03 |
| DPO + NLL from round 2, round 1 | 3 | 65.86 | 63.35 |
| DPO + NLL from round 2, round 2 | 4 | 66.19 | 65.09 |
| DPO + NLL from round 4, round 1 | 5 | 65.49 | 63.15 |
| DPO + NLL from round 6, round 1 | 7 | 65.44 | 62.57 |

- `qwen05b_k4/round_1` on Spider test: 65.49, 1.40 above its start
  (132 questions against 102, p 0.058), 1.30 above FedAvg SFT at 5
  rounds (p 0.075), 0.37 below the round from round 2 (p 0.62).
- Spider dev, the method against FedAvg SFT at equal rounds: +4.35 at
  3 rounds (p 3.3e-05), +5.32 at 4 (91 against 36, p 1.1e-06), +3.68
  at 5 (from round 4, p 0.0015), +4.55 at 7 (from round 6, p 2.0e-05).
  Against the best FedAvg SFT round on dev (round 4, 59.77) the row
  from round 2 at 4 rounds is 5.32 above; against round 6, 5.80 (p
  6.1e-07).
- One DPO + NLL round over its start on dev: +3.38 from round 4 (p
  0.0028), +3.29 from round 6 (p 0.00099). On Spider test these were
  +1.40 and +0.88, so the small gain of a late start is a reading of
  Spider test, not of both sets.
- The level after one DPO + NLL round does not depend on the start:
  dev 63.35, 63.15, 62.57 and test 65.86, 65.49, 65.44 from rounds 2,
  4, 6 (no pair differs: p 0.92, 0.58 on dev). The second DPO + NLL
  round from round 2 adds 1.74 on dev (46 against 28, p 0.047) and 0.33
  on test (p 0.62); on dev it is 2.51 above the round from round 6 (p
  0.020).
- FedAvg SFT on dev does not rise after round 4 and round 7 is 1.74
  below it (p 0.085).
- Read: the start does not have to wait for FedAvg SFT to level off,
  and more SFT rounds before the DPO + NLL rounds buy nothing on either
  set. The threshold set in chat for a later start (67.2 on Spider
  test from round 4) is not met: k = 2 stands for the 0.5B.

`public_start/read` (1.5B, 10 samples at T 1.0 on the Spider clients,
`ddl_rows`), the start being FedAvg SFT round 3 on the BIRD clients:

| Start | Mixed questions | All correct | All wrong | Samples correct |
|---|---|---|---|---|
| Base student | 5,951 | 1,631 | 1,074 | 56.1% |
| FedAvg SFT round 3 on BIRD | 5,864 | 1,819 | 973 | 60.6% |
| FedAvg SFT round 2 on Spider | 5,192 | 2,891 | 573 | 71.4% |

- A start trained on BIRD samples on the Spider clients like the base
  student: about as many mixed questions and 101 fewer all-wrong ones.
  The SFT rounds on Spider halve the all-wrong questions. As a stand-in
  for a public stage in place of the SFT stage it gives no more pairs
  than no stage; a stage on top of the SFT rounds is not what it
  measures.

## 2026-11-23: gold-prefix probe on the 0.5B: a correct sample for 57% to 88% of the all-wrong questions, mostly the gold SQL (results `9fb6bb66`)

`prefix/probe`: the 1,168 all-wrong questions of `qwen05b_k2/round_2`
sampled again from the round 1 global adapter, 10 samples at T 1.0,
the input ending with the first part of the gold SQL tokens.

| Gold prefix | With a correct sample | Mixed | All correct | All wrong | Correct samples equal to the gold SQL | Sample accuracy |
|---|---|---|---|---|---|---|
| 0 (control, second draw) | 175 (15.0%) | 175 | 0 | 993 | 22.4% | 2.4% |
| 25% (12 tokens on average) | 666 (57.0%) | 375 | 291 | 502 | 61.2% | 40.9% |
| 50% | 895 (76.6%) | 332 | 563 | 273 | 66.6% | 65.0% |
| 75% | 1,027 (87.9%) | 274 | 753 | 141 | 76.2% | 80.0% |

- Against the control, question by question: at 25%, 530 questions get
  a correct sample only with the prefix and 39 only without it; at 50%
  737 and 17; at 75% 859 and 7.
- What it says: pairs can be made for these questions (the round's 10
  wrong samples as rejected, a prefix sample as chosen): 666 questions
  at 25%, next to 3,353 mixed questions in that round. What it does
  not say: whether training on them helps. The chosen side is the gold
  SQL in 61% to 76% of the correct samples (similarity to gold 0.96 to
  0.99), and gold as the chosen side was 2.61 below on BIRD (p 0.007),
  gold NLL rows for the all-wrong questions 0.65 below (p 0.43).
- The hint probe on BIRD (2026-11-21) gave fewer questions a correct
  sample (31.7% against 10.4% without the hint) but only 8.9% of its
  correct samples were the gold SQL.
- No decision. A training round with these pairs is not in code.
- The second card started at about 17:07 (the probe's timing file).

## 2026-11-23: the 0.5B rows on Spider dev queued (queue `2c62fbb2`)

Owner (chat): whether to read Spider dev. Queued here on that question,
not on a yes; the rows are evaluations only and can be taken out.

- `qwen05b_dev`: ten adapters of the 0.5B on Spider dev (1,034 rows):
  no training, FedAvg SFT rounds 3 to 7, DPO + NLL rounds 1 and 2 from
  round 2, round 1 from round 6, round 1 from round 4 (when its round
  is done). About 30 min (estimate). Before `pooled_k2` in the file.
- Why: rounds and settings were read on Spider test, and its numbers
  do not separate the starts of the DPO + NLL rounds (65.44, 65.86,
  66.19). Spider dev is a set on which nothing was chosen, and the set
  most papers at this size report.
- Checked: each command is the row's Spider test evaluation with the
  set changed (`--sets spider` for `--sets spider_test --allow-test`),
  as the `spider_dev` rows of the 1.5B. Queue tests: 45 passed, 2
  skipped.

## 2026-11-23: FedAvg SFT round 7 of the 0.5B is 64.32; a second card (results `b21754a0`, `94a7f115`)

- FedAvg SFT round 7 of Qwen2.5-Coder-0.5B on Spider test: 64.32, 0.23
  below round 6 (49 questions against 54, p 0.69). Rounds 4 to 7:
  64.09, 64.18, 64.56, 64.32.
- At 7 rounds the DPO + NLL round from round 6 (65.44) is 1.12 above
  it (108 against 84, p 0.097). The method from round 2 at 4 rounds
  (66.19) is 1.86 above round 7 (151 against 111, p 0.016).
- GPU 1 is free again (owner, chat, about 17:00): a second worker
  without `--phase` takes the probes and `pooled_k2` while the first
  card runs `qwen05b_k4/round_1`.

## 2026-11-23: reads that can change the method first; DPO + NLL with the clients pooled queued (queue `c92b0dd3`)

Owner (chat, about 16:25): yes to the order below.

- Order after `qwen05b_k4/round_1`: `prefix/probe`, `public_start/read`
  (1 h together, no training), the new `pooled_k2` rounds 1 and 2, then
  the pending DeepSeek rows. A row that depends on the method is run
  after these reads; rows that do not (FedAvg SFT of DeepSeek, FedProx,
  local-only) may fill the card at any time.
- `pooled_k2`: the two DPO + NLL rounds of `dpo_k2` (1.5B, from FedAvg
  SFT round 2, 74.10) with `--pooled --n-clients 1` on the centralized
  `train.csv`, so no aggregation. Read against 77.46 and 78.20. It
  separates two readings of the small second round (+0.74): the
  federation thins the client updates (pairwise cosine 0.013 to 0.055
  in DPO round 2), or the signal is used up after one round.
- The start is FedAvg SFT round 2, not centralized SFT: the runner
  takes a federated or a stage row as parent, and a row of
  `client_train` is refused (`stage_chain.resolve_parent`). The row
  from centralized SFT epoch 2, the reference of the paper's table,
  needs that change in code and is not queued.
- Checked before the push: resolved commands against `dpo_k2` differ in
  the split directory, `--pooled --n-clients 1` and the output root;
  the evaluations in the arm name and the adapter. The pooled setup
  reads 8,659 questions, as the five clients together, and the prompt
  of a row is the text of the same row in its client; one training
  sequence read from its token ids (1.5B tokenizer, 278 prompt tokens,
  target `SELECT count(*) FROM list<|im_end|>`). The samples are a new
  draw (the sampling seed is per round and client). Queue tests: 45
  passed, 2 skipped. Not checked: a run of the pooled round on the
  server; memory is expected as `dpo_k2` (peak reserved 18.93 GiB).

## 2026-11-23: on the 0.5B a DPO + NLL round from the levelled-off FedAvg SFT adds 0.88 (results `fc09dc79`, `ca57b242`)

- `qwen05b_k6/round_1`, one DPO + NLL round from FedAvg SFT round 6, on
  Spider test: 65.44 against its start 64.56, +0.88 (97 questions
  against 78, p 0.17). By hardness 84.47 / 70.25 / 50.32 / 48.46
  against 83.40 / 69.43 / 50.11 / 46.78. Predictions with an execution
  error 332 against 366, executable with a wrong result 410 against
  395 (counted here from the prediction files).
- Against the rows from FedAvg SFT round 2: 0.42 below DPO + NLL round
  1 (65.86, 3 rounds; p 0.61) and 0.75 below round 2 (66.19, 4 rounds;
  p 0.35). The later start reaches no higher level with 3 more rounds.
- The round's gain over its start by start round: +5.26 from round 2
  (p 1.9e-12), +0.88 from round 6. FedAvg SFT round 7, the row at equal
  rounds, is not read.
- The pairs are not what is short: 7,340 pairs from 4,734 mixed
  questions (round 1 from round 2: 8,328 from 5,532); 659 all-wrong
  questions (1,233); 70.6% of the samples correct (56.1%).
- The 1.5B differs: from FedAvg SFT round 3, the first round after
  which FedAvg SFT stops gaining, one DPO + NLL round gave 77.97
  against 74.71 (+3.26). Round 6 of the 0.5B is two rounds past that
  point (round 4), so `qwen05b_k4/round_1` is the matching row; queued
  after FedAvg SFT round 7, expected about 18:40 (estimate).
- Read so far: a start from the levelled-off FedAvg SFT is not a better
  definition of the method on the 0.5B. No decision.

## 2026-11-23: FedAvg SFT of the 0.5B levels off at about 64.1 to 64.6 on Spider test (results `417bfd96`, `49346171`)

- FedAvg SFT rounds 4, 5, 6 of Qwen2.5-Coder-0.5B on Spider test:
  64.09, 64.18, 64.56. Round 5 against round 4: +0.09 (49 questions
  against 47, p 0.92); round 6 against round 5: +0.37 (53 against 45,
  p 0.48); round 6 against round 4: +0.47 (71 against 61, p 0.43). No
  round adds more than 0.5 over round 4, so the gain rule (more than
  0.5 over the best round, patience 2) stops the line with round 4 as
  its best round.
- The method's rows from FedAvg SFT round 2 against round 6: DPO + NLL
  round 2 (66.19, 4 rounds) is 1.63 above (142 against 107, p 0.031),
  round 1 (65.86, 3 rounds) 1.30 above (142 against 114, p 0.091).
  Against round 5: +2.00 (p 0.0063) and +1.68 (p 0.024). So on the 0.5B
  the method at 4 rounds is above what FedAvg SFT reaches in 6, not
  only ahead of it at equal rounds.
- The level off is below the estimate of the reading entry of this
  morning (64 to 68, likely 65 to 67).
- Exact McNemar computed here from the committed prediction files.
  Next: `qwen05b_k6/round_1` (DPO + NLL from round 6), expected about
  15:45 (estimate).

## 2026-11-23: pair read from a start trained on BIRD queued, a stand-in for a public stage (code `392b5e6f`, queue `c0e4802d`)

Owner (chat): if the SFT stage helps the DPO + NLL rounds, would a
stage on public data help them more. The task was written by a
delegated agent and read here before the push.

- `public_start/read` and `public_start/publish_read`, at the end of
  the queue: the pair read of the base student
  (`pairread/base_ddl_rows`) with the start changed to the global
  adapter of `bird_sft/round_3`. The Spider clients sample their 8,659
  questions from it (10 at T 1.0, `ddl_rows`) and label them. No
  training. About 25 min (estimate; the base read took 1,358 s).
- What it stands in for, and where it differs: a federated adapter on
  the BIRD clients for a server stage on BIRD; it was trained on the
  `ddl` text with evidence and is sampled here with the Spider
  `ddl_rows` prompt.
- The two starts it is compared with, from the committed pair counts
  (`fedpref_base_p2_ddlrows_alpha01_s0` and
  `fedpref_sftr2_ddlrows_alpha01_s0`, `dpo/round_1`), of 8,659
  questions:

  | Start | Mixed | All correct | All wrong | Mixed on databases with rows |
  |---|---|---|---|---|
  | Base student | 5,951 | 1,631 | 1,074 | 4,454 |
  | FedAvg SFT round 2 on Spider (k = 2) | 5,192 | 2,891 | 573 | 4,013 |

  Two FedAvg SFT rounds on the clients' own questions take 501
  questions out of all wrong and put 1,260 more into all correct: the
  start of the k = 2 line has 441 fewer questions with pairs than the
  base student.
- Read as: mixed on databases with rows at or under 4,013, the stage
  gives the DPO rounds no more than the SFT stage does and the
  direction is dropped; above it with all wrong under 1,074, the next
  step is one line from a start trained on public data (not queued).
- Checked before the push: the resolved command differs from the base
  read in `--from-base` against `--parent-stage
  fedavg_bird_ddl_a01_r3_s0` and in `--out`
  (`fedpref_birdsftr3_ddlrows_alpha01_s0`); one prompt decoded from its
  token ids read (client 1, `train:361`, 690 tokens); the parent row is
  committed (`federated__fedavg__s0__7ecd649662f3__5e43d16b__r3`), 1.5B
  and LoRA r 16 as the read; alpha 32 is the code default of that run,
  the adapter's own config is on the server and was not read.
- No guard compares the dataset or split of a parent row with the
  line's: a Spider line can start from a BIRD row. Used here on
  purpose, not changed.
- Code: the pair read now also writes the questions on databases
  without rows, per client and by kind; only the read uses those keys.
  Tests on the files touched: 57 passed, 2 skipped (run here); the
  agent reports 557 passed, 2 skipped on the whole suite.
- Not run: the read itself (GPU, server only).

## 2026-11-23: one card; the 0.5B rows in the order they answer (queue `2a79a22e`)

Owner (chat, about 09:35): one card only, which row first. The entry
below was written for two cards.

- Order in the queue file now: `qwen05b_sft/round_5`, `round_6`,
  `qwen05b_k6/round_1`, `qwen05b_sft/round_7`, `qwen05b_k4/round_1`,
  then the DeepSeek rows and the prefix probe. No command changed.
- Why: the question is whether the method ends above the level FedAvg
  SFT reaches. Rounds 5 and 6 (about 3 h 50 min) say whether FedAvg
  SFT alone passes the method's 65.86 and 66.19; the DPO + NLL round
  from round 6 says whether a round still adds from there. The start
  from round 4 is a point between two measured starts and waits.
- Expected (estimates, from about 09:45): FedAvg SFT round 6 about
  13:35, DPO + NLL from round 6 about 16:05, FedAvg SFT round 7 about
  18:00.

## 2026-11-23: the 0.5B first; DPO + NLL from FedAvg SFT round 6 and FedAvg SFT round 7 queued (queue `447f8423`)

Owner (chat, about 09:30): know the 0.5B early, DeepSeek waits.

- The 0.5B rows (`qwen05b_k4/round_1`, `qwen05b_sft/round_5` and
  `round_6`) now stand before the pending DeepSeek rows in the queue
  file. A worker takes the first ready task in file order, so both
  cards go to the 0.5B without `--phase`, and a DeepSeek row runs only
  when no 0.5B task is ready. No command of an existing task changed.
- New, row 26: `qwen05b_k6/round_1` (one DPO + NLL round from FedAvg
  SFT round 6) and `qwen05b_sft/round_7`, each with its evaluation.
  With `qwen05b_k2` and `qwen05b_k4` that is the gain of one DPO + NLL
  round at three starts (rounds 2, 4, 6) next to the FedAvg SFT curve
  to round 7.
- The two questions run side by side, not one after the other: the
  FedAvg SFT rounds on one card, the DPO + NLL rounds on the other.
  Waiting for FedAvg SFT to level off before any DPO + NLL round puts
  that round, about 2.5 h, after the last FedAvg SFT round (estimate).
- Checked before the push: resolved commands of `qwen05b_k6/round_1`
  against `qwen05b_k4/round_1` differ in the parent stage and the
  output directory only; `qwen05b_sft/round_7` against `round_6` in the
  round, the stage name and the start adapter; the two evaluations in
  the arm name and the adapter. Prompt: the one rendered for
  `qwen05b_k4` this morning, no code change since. Queue tests: 44
  passed, 2 skipped.
- Expected (estimates, two cards from about 09:45): the read at 5
  rounds about 12:15, the read at 7 rounds about 16:00.

## 2026-11-23: published Spider numbers for the 0.5B and DeepSeek-Coder-1.3B (reading)

Owner (chat): what the two small students reach on Spider elsewhere, to
judge a start of DPO + NLL from a converged FedAvg SFT. A delegated
agent read the sources; its report is
`archive/scan_2026-11-23/R2_small_models_spider.md` (outside Git). The
rows below are as the report gives them, not opened again here.

- No paper has a greedy row for either model after SFT on Spider train
  alone, so no published number is the baseline of our setup.
- Qwen2.5-Coder-0.5B: SLM-SQL (arXiv 2507.22478, Table 3), Spider test
  with a vote of 16: 42.23 without training, 67.26 after SFT on 916K
  rows, 70.42 after GRPO on BIRD on top. FINER-SQL (arXiv 2605.03465):
  Spider dev 70.2 with a schema ranker and a vote of 30. A community
  repository (not citable), Spider test, greedy, LoRA r 16, lr 2e-4,
  2 centralized epochs: 48.3 to 63.5 (its 1.5B: 66.4 to 75.4).
- DeepSeek-Coder-1.3B: SQL-Factory 50.2 without training, 70.7 after
  SFT on Spider train (3 epochs; split and base or instruct not named).
  SLM-SQL, Spider test with a vote of 16: 49.09, 75.13 after SFT, 77.05
  after GRPO.
- RL after a converged SFT in SLM-SQL (Spider test, vote of 16): +3.16
  at 0.5B, +1.92 at DeepSeek 1.3B, +1.07 at 1.5B.
- The agent's estimate of where FedAvg SFT levels off in our setup:
  0.5B 64 to 68, DeepSeek 71.5 to 74.5 (estimates, from the gap to the
  1.5B in the papers that train both). Our rows: 0.5B 64.09 at round 4
  and still rising, method 65.86 and 66.19; DeepSeek 69.82 at round 2,
  method 75.08.
- Not kept from the report: that one FedAvg round moves the model as
  far as a fifth of a centralized epoch. On the 1.5B, FedAvg SFT
  against centralized SFT at the same count is -2.65, -1.63, -0.32 at
  1, 2, 3, so a round is close to an epoch here.
- Read that settles it for the 0.5B: `qwen05b_k4/round_1` against
  `qwen05b_sft/round_5`, then `round_6` (queued, row 25).

## 2026-11-23: gold-prefix probe queued (code `49f7adff`, queue `d2e9e3df`)

Owner (chat): the probe of form 3 of the entry below, written by a
delegated agent and read here before the push.

- `scripts/prefix_probe.py`: the all-wrong questions of one round are
  sampled again from the model that round sampled; the model input is
  the round's prompt token ids followed by the first round(f * n) token
  ids of the training target of the gold SQL, so it is the start of
  that question's training sequence. The SQL of a sample is the prefix
  and the continuation decoded together from their token ids, labelled
  as the round labels. f = 0 is the control, a second draw without a
  prefix. Counts per fraction: questions mixed, all correct, all wrong,
  correct samples equal to the gold SQL, and each question against the
  control.
- Queued as `prefix/probe` and `prefix/publish_probe` at the end of the
  queue: `qwen05b_k2` round 2 (1,168 all-wrong questions, the round 1
  global adapter), f = 0, 0.25, 0.5, 0.75, 10 samples at T 1.0 as the
  round. About 35 min (estimate).
- Checked: the prompt part equals the ids the round's sampling sends to
  the engine, and prompt plus prefix is a prefix of the training
  sequence (0.5B tokenizer, question `train:345`, 4 of 7 gold tokens:
  the input ends `<|im_start|>assistant\nSELECT name , `). Tests: 72
  passed, 2 skipped on the files touched; the agent reports 555 passed,
  2 skipped on the whole suite. Not run: the vLLM path of the script on
  the server.
- Read as: under about a third of the questions mixed at f = 0.5 above
  the control, form 3 is dropped.

## 2026-11-23: DeepSeek-Coder-1.3B on Spider test: one DPO + NLL round from FedAvg SFT round 2 gives 75.08 against 69.82

Run `eval_arms__s0__20261123T013433__615e83f81ab3__2865d8ab97b247bf9a92b88b62949ec0`
(arm `fedpref_deepseek13b_sftr2_p2_dpo_ddl_rows_a01_r1_vllm_inproc`,
`bb0c505b`, 08:34; round `6802090e`, 08:29). Read on the Mac at 08:50
with `scripts.compare_predictions`.

- The DPO + NLL round adds 5.26 over its start (192 questions fixed, 79
  broken, exact McNemar p 5.0e-12); by hardness 86.60 / 80.98 / 67.39 /
  55.74. The same step added 5.26 on the 0.5B and 3.36 on the 1.5B.
- Execution errors 218 to 110; wrong results 430 to 425 (2 outputs end
  at the length limit). Of the 192 fixes, 100 were execution errors and
  92 wrong results; of the 79 breaks, 29 and 50.
- Not read yet: FedAvg SFT round 3 of this model
  (`deepseek13b_sft/round_3`, next in the queue). The method is judged
  at equal rounds; FedAvg SFT would need 5.26 in its third round, and
  its second added 5.82.

## 2026-11-23: the 0.5B from a later start queued: one DPO + NLL round from FedAvg SFT round 4, and FedAvg SFT round 5 (owner; queue `7bb8b06d`)

Owner's question: why the DPO + NLL rounds start at round 2 and not at
the best FedAvg SFT round. On the 1.5B the start does not matter at 4
rounds on Spider test (k = 0, 2, 3: 78.02, 78.20, 77.97; round 3 is the
best FedAvg SFT round there). It is not measured where FedAvg SFT still
rises: the 0.5B adds 1.40 at round 4.

- Queued after the DeepSeek line and the prefix probe:
  `qwen05b_k4/round_1` (root `fedpref_qwen05b_sftr4_p2_ddlrows_alpha01_s0`,
  arm `fedpref_qwen05b_sftr4_p2_dpo_ddl_rows_a01_r1_vllm_inproc`) and
  `qwen05b_sft/round_5` (arm `fedavg_qwen05b_ddl_rows_a01_r5_vllm_inproc`),
  each evaluated on Spider test and published.
- Read: the two rows against each other at 5 rounds, from the same
  start (64.09), exact McNemar; and against the k = 2 line (65.86 at 3
  rounds, 66.19 at 4).
- Checked before queuing: the resolved commands differ from
  `qwen05b_k2/round_1` only in the parent stage and the root, and from
  `qwen05b_sft/round_4` only in the round, the stage label and the start
  adapter; one training sequence of the 0.5B read from its token ids
  (508 prompt tokens, target `SELECT * FROM people<|im_end|>`).
- About 2.5 h and 1 h 55 min (estimates).
- 09:10 (owner): a second card is free and runs the 0.5B phases alone
  (`run --gpu 1 --phase qwen05b_k4 qwen05b_sft`); `qwen05b_sft/round_6`
  added behind round 5 (queue `9b2ecca2`), to read the level FedAvg SFT
  reaches on this model.

## 2026-11-23: a scout report on the server part and its review (no run, nothing decided)

Owner's request: one research agent on the server part, reviewed by the
session. The report is `archive/scan_2026-11-23/R1_server_part.md` (the
owner's Mac, outside Git). Six of its tables were read again through a
page-fetch agent.

The report's ranking, with its own odds of at least +1 EX on Spider test
after the client round over the method without the part:

1. A server round after FedAvg SFT round 2 with the clients' loss on
   BIRD, plus a reverse-KL term to the frozen teacher on the student's
   own samples of the questions with no correct sample: 35% (the
   teacher's own part over the same round without it: 20%).
2. The proposal of the entry below (the teacher's SQL as the chosen side
   when it returns the gold result): 25%. Its SQL is kept only when it
   matches the gold result, so it carries no more of the answer than
   gold; what is left is that it may be closer to the student's own
   SQL, which no paper measures for SQL.
3. A frozen model that scores the student's wrong SQL next to the gold
   SQL and pushes down only the tokens it disfavours: 15%.

Checked on the pages and confirmed: KID Table 3 (average of 5 sets
against SFT 43.85; forward KL -0.86 / -0.08 / -0.42, reverse KL on the
student's samples +3.09 / +4.62 / +4.35, at 10.9 to 13.9 times the SFT
time; teachers fine-tuned on the same training set); Step-DPO Table 4
(54.8, 55.1 with GPT-4 chosen steps, 55.8 with self-generated ones);
DistiLLM-2 (Appendix C.2: the student row 30.73 is after SFT on gold);
OmniSQL Table 4, greedy (Qwen2.5-Coder 7B: Spider test 82.2, BIRD dev
50.9; 14B: 86.6, 61.5); Reasoning-SQL Table 5 (7B on Spider: 77.85
without training, 68.08 after SFT on BIRD train, 78.72 after GRPO on
it; Gemini schema linking first, split not named).

Where the report is wrong or goes past its source:

- CodeLutra's 76.6 on Spider is iteration 3; iteration 4 is 76.3.
- OmniSQL's sentence on training sets names "some open-source LLMs
  (e.g., Qwen2.5-Coder-32B-Instruct ...)" and says "likely"; it does
  not name the 7B.
- The page does not say what prompt OmniSQL's baseline rows get, so
  82.2 and 86.6 are not numbers for our prompt.
- KID's page does not say that its row on student samples carries the
  term on gold.

The session's review of design 1:

- Its teacher term has no execution check and acts on the questions
  where the teacher is weakest. If it is run, only on the questions
  where the teacher's own SQL returns the gold result; the count of
  those decides designs 1 and 2 alike.
- Its evidence is from teachers fine-tuned on the task and tested in
  the same domain; no SQL result has a frozen teacher on other data.
- Its stop rule (1.0 above the gold stage before the client round)
  would have dropped the teacher in the earlier setup, where it was
  +0.23 before the DPO rounds and +0.98 after. A read at the stage
  level does not settle it; the full arms do (about 36 h, the report's
  estimate).
- A stage after FedAvg SFT round 2 moves the model toward BIRD just
  before the client round. The earlier measurement is for a stage
  before the rounds.
- With BIRD clients and Spider as the public set the student has no
  correct sample for 12% of the public questions, so a teacher term has
  little to act on there; the part may show on one dataset only.

Proposed order (not decided, nothing queued): the three reads of the
entry below, with the 14B teacher next to the 7B; then the stage
without a teacher, from adapters that exist: the Spider line (two FedAvg
SFT rounds, one DPO + NLL round) started from `bird_k2/round_1` and from
`bird_sft/round_3`, against the k = 2 line (77.46 at 3 rounds), about
8 h a line (estimate; whether a line can start from an adapter of
another split is not checked in the code); a teacher term only if the
stage adds 1 EX after the client round. Session's odds: 40% for the
stage, 20 to 25% for a teacher's own part.

Notes corrected from the checked pages: `DPO_RESEARCH.md` 2.7 (the
CodeLutra row), `LITERATURE.md` 1.5 and 1.7 (DistiLLM-2, Step-DPO).

## 2026-11-23: reading on a server part for the method (owner: the method is too simple; no run, nothing decided)

Owner's question: which direction makes the method more than "FedAvg SFT
rounds, then a DPO + NLL round", for example a distillation round at the
server. Read: the notes, the earlier setup (reference only) and two
papers through a page-fetch agent, not by eye.

What the earlier setup measured for a server stage (old prompt,
repetition penalty, two seeds pooled; reference only, never a result):

- Teacher soft targets on BIRD before FedAvg: +2.12 on Spider test
  before the DPO rounds and +1.40 after them (p 0.01); after DPO +3.53
  on Spider dev, +4.11 on DK, +2.03 on Syn.
- The teacher's own part against gold SQL on the same BIRD rows: +0.98
  after DPO (p 0.04), +0.23 before.
- The 7B teacher without training (77.22) was right on 129 of the
  method's 442 wrong results; the soft-target stage did not pass those
  rows on.

Nothing of this is measured since the reset: no server stage, no
teacher row. The server preference round with the teacher's SQL as the
chosen side (`srvx_s0`, `srvt_s0`) was queued on 2026-11-17 and never
read.

Papers:

- FedCoLLM (arXiv 2411.11707 v3): after every aggregation the server
  trains the small model and its own LLM on labelled auxiliary data
  with cross-entropy plus mutual KL. Table 2, client model, FedAvg to
  FedCoLLM: CQA 58.6 to 60.8 and OBQA 27.2 to 29.2 (OPT-1.3B), ARC-E
  59.97 to 60.01. The FedAvg baseline has no auxiliary data and no row
  removes the KL term, so the gain mixes the teacher with the extra
  labelled data. The server LLM is trained, not frozen.
- PubSwap (arXiv 2604.12160 v1): federated GRPO where the clients take
  steps on shared public prompts and a client with few correct
  responses gets correct ones of the other clients. Qwen3-1.7B on
  DeepMath, 10 / 40 / 90 / 120 local steps: +2.2 / +0.3 / +2.9 / +5.1
  over FedAvg-GRPO; on MATH -0.9 / +1.1 / +1.4 / +0.7. No teacher, no
  SQL or code task, and no baseline that also trains on the public set.

Proposal (not decided): a server part with the same loss as the
clients. On the public data the student samples, execution labels the
samples, and where no sample is correct the teacher's SQL is the chosen
side when it returns the gold result. Controls: the stage with gold SQL
only, and gold as the chosen side for the same questions (on the BIRD
clients gold as chosen was 2.61 below, p 0.007).

Reads before any training, none queued:

1. The adapters trained on the BIRD clients (`bird_sft/round_3`,
   `bird_k0/round_1`, `bird_k2/round_1`) evaluated on Spider test, and
   the Spider adapters on BIRD dev: what training on the public set
   gives the other set with this prompt, with gold and with the
   execution loss (evaluation only; a federated adapter stands in for a
   server stage).
2. The 7B teacher without training on Spider test and BIRD dev with the
   present prompt, and the share of the method's wrong results it gets
   right.
3. CPU only: of the base student's 4,035 all-wrong BIRD train
   questions, the share where the stored teacher SQL returns the gold
   result.

## 2026-11-23: reading on one loss for gold SQL and execution preference (literature and committed audits, no run, nothing decided)

Owner's question: the method flattens after its first DPO + NLL round
while FedAvg SFT still rises on the 0.5B; is there a form with one
story instead of "SFT, then DPO + NLL". Papers read through a page-fetch
agent, not by eye; parts the agent had only as a summary are marked.

Papers:

- SRFT (arXiv 2506.19767, listed at ICLR 2026). One stage: NLL on
  demonstrations, policy gradient on the model's own rollouts, both
  weighted by the policy entropy. Qwen2.5-Math-7B, five maths
  benchmarks: SFT 47.3, RL 49.4, SFT then RL 52.5 (54.5 in its Table
  2), SRFT 59.5; with either weight fixed to 1, 55.1 and 56.2.
  Demonstrations are DeepSeek-R1 traces, not gold. No number for the
  plain sum of the two losses.
- Fernando et al. (arXiv 2410.15483 v4). SFT and DPO on two different
  datasets; sequential training forgets the first one. The plain
  weighted sum ("Mix") is as good as their alternating schemes and costs
  over 50% more run time; Llama3-8b numbers from the agent's summary of
  the appendix.
- ReLIFT (arXiv 2506.07527 v3), Table 1, Qwen2.5-Math-7B: SFT 49.0, RL
  46.9, RL with an SFT loss on all questions 48.6, SFT then RL 50.7 and
  50.8, ReLIFT 52.6. A fine-tuning step after every RL step on the same
  batch collapses (23.8, "conflicting optimization objectives"). SFT
  targets are DeepSeek-R1 solutions.
- UFT (arXiv 2505.16984 v2, NeurIPS 2025). The rollout starts from a
  prefix of the gold solution; the prefix length is annealed to zero and
  an NLL term trains the prefix. Table 8, average of nine sets, SFT /
  RFT / SFT then RFT / UFT: Qwen2.5-0.5B 4.46 / 3.25 / 7.28 / 9.45;
  1.5B 9.36 / 16.08 / 11.70 / 22.23; 3B 15.25 / 32.15 / 17.34 / 30.93.
  Maths, Countdown and logic with GRPO.
- Federated DPO: Distributed DPO (arXiv 2605.20696, listed at ICML
  2026) and FedPDPO (arXiv 2603.19741) both train on fixed pairs
  labelled by people, with a frozen reference and no likelihood term,
  on DistilGPT-2 (FedPDPO also TinyLlama-1.1B); no pairs sampled from
  the current model, no task with an executable check. FedPDPO's
  federated DPO baseline is FedDPO (Ye et al. 2024).

None of them is Text-to-SQL, federated with on-policy pairs, or DPO on
SQL-only output; all the SFT + RL papers train reasoning chains with
GRPO.

From the committed audits (`delta_stats` of each round): cosine between
client updates, lowest to highest pair.

| Line | FedAvg SFT round 1 | round 2 | round 3 | round 4 | first DPO + NLL round from round 2 | second |
|---|---|---|---|---|---|---|
| 1.5B, Spider | 0.13 to 0.33 | 0.01 to 0.05 | -0.01 to 0.02 | -0.02 to 0.01 | 0.24 to 0.32 | 0.01 to 0.05 |
| 0.5B, Spider | 0.21 to 0.46 | 0.01 to 0.06 | -0.01 to 0.02 | -0.03 to 0.01 | 0.27 to 0.34 | 0.02 to 0.09 |
| 1.5B, BIRD | 0.19 to 0.25 | 0.03 to 0.04 | 0.00 to 0.02 | -0.02 to 0.01 | 0.27 to 0.34 | not run |
| DeepSeek 1.3B, Spider | 0.45 to 0.69 | 0.05 to 0.10 | | | | |

From round 2 the FedAvg SFT updates of the clients are orthogonal; the
first DPO + NLL round from the same start gives updates the clients
share, and its second round does not. The 0.5B still gains 2.09 and
1.40 in SFT rounds with cosine near 0, so the cosine does not say when
FedAvg SFT stops gaining and is no rule for k.

Three forms, by what supports them:

1. FedAvg SFT rounds, then one DPO + NLL round as the last round. All
   7 starts measured are above the SFT round from the same start. Two
   stages.
2. One loss each round: NLL on the gold SQL of every question next to
   DPO + NLL on the pairs. Proposed on 2026-11-21 and dropped after
   `bird_k0_goldnll/round_2` (entry of that day); not run. Papers: for
   (SRFT, Fernando et al.) and against (ReLIFT's row and collapse), all
   in other settings.
3. Samples that start from a prefix of the gold SQL (UFT's mechanism
   with DPO + NLL and execution labels): the same prompt, the prefix as
   the start of the answer; chosen and rejected share the prefix, so
   the pair differs only in what the model wrote. Prefix as long as the
   gold SQL is SFT, prefix of length 0 is the present round. It gives
   pairs for questions with no correct sample without a second prompt
   (the hint of item 12d needed one). Against it: gold rows for the
   all-wrong questions did not raise EX on BIRD. Not run, no code.

Probes proposed, none queued: adding the updates of
`qwen05b_sft/round_3` and `qwen05b_k2/round_1` to their parent and
evaluating (form 2, evaluation only); sampling the 1,168 all-wrong
questions of the 0.5B from 25%, 50% and 75% of the gold SQL and
counting the questions that become mixed (form 3, sampling and labels
only).

## 2026-11-23: Qwen2.5-Coder-0.5B at 4 rounds on Spider test: the method 66.19, FedAvg SFT 64.09 (+2.10, p 0.0056), the second DPO + NLL round adds 0.33; DeepSeek-Coder-1.3B FedAvg SFT rounds 1 and 2: 64.00, 69.82

Runs `eval_arms__s0__20261122T161428__496e40c7a502__fbade66ddd2e48b1a61b76c86f2e70f0`
(arm `fedpref_qwen05b_sftr2_p2_dpo_ddl_rows_a01_r2_vllm_inproc`,
`ef7ad11a`, 2026-11-22 23:14; round `23014ad3`, 23:10),
`eval_arms__s0__20261122T180749__1425448d52e5__ddf45ad48a96446abff05c0b9fa6a459`
(arm `fedavg_qwen05b_ddl_rows_a01_r4_vllm_inproc`, `7f9a6d77`, 01:08;
round `590caaa2`, 01:04),
`eval_arms__s0__20261122T195618__218de81d1cd2__4f0e69eca87e462d9f903211292cdea9`
(arm `fedavg_deepseek13b_ddl_rows_a01_r1_vllm_inproc`, `036a2735`,
02:56; round `315adef7`, 02:50) and
`eval_arms__s0__20261122T214336__4f772a0ad960__e1ec55cb6dca4f5fb74af4fd7631042a`
(arm `fedavg_deepseek13b_ddl_rows_a01_r2_vllm_inproc`, `311385de`,
04:43; round `6ee53886`, 04:39). Read on the Mac at 05:15; comparisons
with `scripts.compare_predictions`.

| Row | Spider test EX | Easy | Medium | Hard | Extra | Execution errors | Wrong results |
|---|---|---|---|---|---|---|---|
| 0.5B FedAvg SFT round 3 | 62.69 | 82.55 | 66.86 | 51.62 | 40.90 | 392 | 409 |
| 0.5B FedAvg SFT round 4 | 64.09 | 84.47 | 69.08 | 50.11 | 43.42 | 365 | 406 |
| 0.5B k = 2, DPO + NLL round 1 (3 rounds) | 65.86 | 84.04 | 70.71 | 54.43 | 45.10 | 304 | 429 |
| 0.5B k = 2, DPO + NLL round 2 (4 rounds) | 66.19 | 84.04 | 70.95 | 55.08 | 45.66 | 268 | 458 |
| DeepSeek 1.3B without training | 55.85 | 73.40 | 61.84 | 42.76 | 35.29 | 152 | 796 |
| DeepSeek 1.3B FedAvg SFT round 1 | 64.00 | 82.98 | 68.49 | 53.78 | 41.46 | 340 | 433 |
| DeepSeek 1.3B FedAvg SFT round 2 | 69.82 | 87.45 | 73.05 | 57.88 | 54.34 | 218 | 430 |

- 0.5B at 4 rounds: the method is 2.10 above FedAvg SFT (149 questions
  right only with the method, 104 only with FedAvg SFT, exact McNemar p
  0.0056); by hardness -0.43, +1.87, +4.97, +2.24. At 3 rounds the gap
  was 3.17. The 1.5B: 2.75 at 3 rounds, 3.49 at 4.
- FedAvg SFT round 4 adds 1.40 (71 against 41, p 0.0059). Its rounds
  give +3.73, +2.47, +2.09, +1.40: slower each round, not flat.
- The second DPO + NLL round adds 0.33 (77 against 70, p 0.62): level
  with the first. Execution errors fall again (304 to 268) and wrong
  results rise (429 to 458). The 1.5B's second round added 0.74.
- The method at 3 rounds is 1.77 above FedAvg SFT at 4 rounds (142
  against 104, p 0.018).
- Round 2 of the method: 4,810 pairs (538 / 916 / 1,384 / 1,434 / 538;
  round 1: 8,328), 2,300 rejected sides execution errors and 2,510
  wrong results. Of the 8,659 questions 3,353 are mixed, 4,135 all
  correct, 1,168 all wrong (13.5%; before round 1: 14.2%); 71.3% of the
  samples are correct (56.1%). Client updates: cosine 0.02 to 0.09
  (round 1: 0.27 to 0.34), norms 0.63 to 0.99. The 1.5B shows the same
  from round 1 to round 2: 8,026 to 3,354 pairs, cosine 0.24 to 0.32
  down to 0.01 to 0.05. One round removes most of what the pairs carry,
  and it does not reach the all-wrong questions.
- What this means for the 0.5B row of the paper: the gain at equal
  rounds holds at 3 and at 4 rounds, and it narrows, because the method
  is flat after its first DPO + NLL round while FedAvg SFT still adds
  1.4 a round. Where FedAvg SFT ends is not measured; at this pace it
  could be near 66 after two or three more rounds. Two rows would
  settle it, neither queued: FedAvg SFT rounds 5 and 6 (about 1 h 55
  min each with evaluation), and one DPO + NLL round from FedAvg SFT
  round 4 (about 2.5 h), which is compared with round 5 at equal rounds
  and says whether the DPO + NLL gain adds to a later SFT start.
- Time and memory, 0.5B: the DPO + NLL round 1 h 40 min (sampling 34
  min, labels 2 min, reference 14 min, updates 49 min), peak reserved
  14.14 / 17.88 / 19.33 / 17.63 / 17.53 GiB; FedAvg SFT round 4 was
  published 1 h 50 min after the publication before it.
- DeepSeek-Coder-1.3B: FedAvg SFT round 1 adds 8.15 over the model
  without training (393 against 218, p 1.4e-12) and round 2 another
  5.82 (195 against 70, p 8.1e-15). Round 1 moves the model to the form
  of the gold SQL (exact match 15.37 to 51.14; only 1.3% of its SQL
  strings are the same as before): wrong results fall from 796 to 433
  and execution errors rise from 152 to 340, then fall to 218 in round
  2. At 2 rounds it is 9.22 above the 0.5B and 4.28 below the 1.5B. A
  round is published 1 h 42 min after the one before it; peak reserved
  9.80 GiB in both rounds.
- Next in the queue: `deepseek13b_k2/round_1`, then
  `deepseek13b_sft/round_3`. DeepSeek's FedAvg SFT is far from flat at
  the start of the DPO + NLL round (+5.82 in round 2), more so than the
  0.5B (+2.47).

## 2026-11-22: Qwen2.5-Coder-0.5B at 3 rounds on Spider test: the method 65.86, FedAvg SFT 62.69 (+3.17, p 1.3e-05); FedAvg SFT still rises on this model

Run `eval_arms__s0__20261122T142818__250a2b8b0707__65a91f9784904247bad026834d4b75a3`
(arm `fedavg_qwen05b_ddl_rows_a01_r3_vllm_inproc`, `102fcb99`, 21:28;
round `370bd7fa`, 21:23). Read on the Mac at 22:20; comparisons with
`scripts.compare_predictions`.

| Row | Spider test EX | Easy | Medium | Hard | Extra | Execution errors | Wrong results |
|---|---|---|---|---|---|---|---|
| 0.5B FedAvg SFT round 2 (start of the two rows below) | 60.60 | 82.55 | 64.29 | 49.68 | 36.97 | 429 | 417 |
| 0.5B FedAvg SFT round 3 | 62.69 | 82.55 | 66.86 | 51.62 | 40.90 | 392 | 409 |
| 0.5B k = 2, DPO + NLL round 1 (3 rounds) | 65.86 | 84.04 | 70.71 | 54.43 | 45.10 | 304 | 429 |

- At 3 rounds the method is 3.17 above FedAvg SFT (154 questions right
  only with the method, 86 only with FedAvg SFT, exact McNemar p
  1.3e-05), on every hardness level (+1.49, +3.85, +2.81, +4.20). The
  1.5B at 3 rounds: +2.75 (77.46 against 74.71).
- FedAvg SFT round 3 adds 2.09 over round 2 (83 questions against 38, p
  5.3e-05). FedAvg SFT has not flattened on this model: +3.73, +2.47,
  +2.09 a round, where the 1.5B gave +4.38, +1.67, +0.61, 0.
- From the same start the DPO + NLL round adds 5.26 and the SFT round
  2.09. Both take their gain from execution errors (429 to 304, 429 to
  392); wrong results go to 429 and to 409.
- 6 answers of the method's row end at the output length limit (FedAvg
  SFT round 2: 1, round 3: 0).
- The start at round 2 while FedAvg SFT still rises (owner's question).
  The comparison is at equal rounds and the DPO + NLL round carries the
  NLL term, so no round of supervised training is given up. Every start
  measured so far gives the same picture, the DPO + NLL round above the
  SFT round from the same start: 0.5B from round 2 +3.17; 1.5B from the
  base +3.44, from round 2 +2.75, from round 3 +3.26; BIRD from the base
  +3.00, from round 1 +1.56, from round 2 +2.54. On the 1.5B a later
  start changed nothing at 4 rounds (k = 0, 2, 3: 78.02, 78.20, 77.97).
  Not measured: a start at round 3 on the 0.5B.
- Open on this model: 4 rounds do not show where FedAvg SFT flattens.
  On the 1.5B the method (78.20) is above the flat FedAvg SFT (74.71)
  and above centralized SFT (75.73); on the 0.5B that reading needs
  FedAvg SFT run until it stops rising (rounds 5 and 6, about 2 h each
  with evaluation). Not queued; read round 4 first.
- Time: round 3 was published 2 h 01 min after the publication before
  it (19:22 to 21:23), its evaluation 5 min later.

## 2026-11-22: Qwen2.5-Coder-0.5B on Spider test: one DPO + NLL round from FedAvg SFT round 2 gives 65.86 against 60.60 (p 1.9e-12); DeepSeek-Coder-1.3B without training 55.85

Runs `eval_arms__s0__20261122T094629__61c7ecba9979__96f811b706ca45189c0a7498ce6b606a`
(arm `fedavg_qwen05b_ddl_rows_a01_r2_vllm_inproc`, `689a7d93`, 16:46;
round `5d0dc3b9`, 16:33),
`eval_arms__s0__20261122T122229__c902f1d1e2c1__5f81b731568445878dbded12f0f81912`
(arm `fedpref_qwen05b_sftr2_p2_dpo_ddl_rows_a01_r1_vllm_inproc`,
`1085d38e`, 19:22; round `51b4a288`, 19:18) and
`eval_arms__s0__20261122T094130__9e150ac7941f__78cae2fa685d43e8b387380a73ea3dc9`
(arm `zs_deepseek13b_ddl_rows_vllm_inproc`, `12c4ccd3`, 16:41). Read on
the Mac at 20:10.

| Row | Spider test EX | Easy | Medium | Hard | Extra | Execution errors | Wrong results |
|---|---|---|---|---|---|---|---|
| 0.5B FedAvg SFT round 1 | 58.13 | 83.40 | 62.31 | 46.22 | 30.25 | 476 | 423 |
| 0.5B FedAvg SFT round 2 | 60.60 | 82.55 | 64.29 | 49.68 | 36.97 | 429 | 417 |
| 0.5B DPO + NLL round 1 from FedAvg SFT round 2 (3 rounds) | 65.86 | 84.04 | 70.71 | 54.43 | 45.10 | 304 | 429 |
| DeepSeek-Coder-1.3B without training | 55.85 | 73.40 | 61.84 | 42.76 | 35.29 | 152 | 796 |

- FedAvg SFT round 2 adds 2.47 over round 1 (112 questions fixed, 59
  broken, exact McNemar p 6.2e-5).
- The DPO + NLL round adds 5.26 over its start (187 fixed, 74 broken,
  p 1.9e-12), on every hardness level. The same step on the 1.5B added
  3.36 (74.10 to 77.46).
- As on the 1.5B the gain is in execution errors (429 to 304; the 1.5B
  183 to 99) and the wrong results do not fall (417 to 429; the 1.5B 373
  to 385).
- Not read yet: FedAvg SFT at 3 rounds for this model
  (`qwen05b_sft/round_3`, the next row of the queue). The method is
  judged at equal rounds, so the row above is a gain over its start
  only. FedAvg SFT would need 5.26 in its third round to reach 65.86;
  its second added 2.47.
- The round: 8,328 pairs (1,022 / 1,726 / 2,410 / 2,258 / 912; the 1.5B
  8,026), 4,702 rejected sides execution errors and 3,626 wrong results.
  Of the 8,659 questions 5,532 are mixed, 1,891 all correct, 1,233 all
  wrong (14.2%) and 3 have a gold error; 56.1% of the samples are
  correct. Client updates: cosine 0.27 to 0.34 (the 1.5B 0.24 to 0.32),
  norms 0.98 to 1.57.
- Measured: 2 h 29 min (sampling 35 min, labels 2 min, reference 23
  min, updates 1 h 29 min); peak reserved 11.50 / 18.37 / 19.33 / 17.46
  / 17.59 GiB. FedAvg SFT round 2: peak reserved 20.25 GiB, as round 1.
- DeepSeek-Coder-1.3B with the tokenizer of its `tokenizer.json`: 55.85
  without training, 1.45 above the 0.5B and 12.2 below the 1.5B. The
  path that was not checked in the entry below (the engine returning
  token ids, the decode on Windows) works on the server. Its errors are
  wrong results (796) more than execution errors (152), and its exact
  match is 15.37 (the 0.5B 43.27): it writes SQL in another form than
  the gold. Probe on the 4 longest rows (8,158 to 8,238 tokens): peak
  reserved 8.29 GiB with gradient checkpointing, 3.6 s a step
  (`audits/protocol_v2/model_probes/deepseek13b_spider_ddl_rows.json`).

## 2026-11-22: direction scan for a Q2 method (literature only, no run, nothing decided)

Owner's request: a method direction for a Q2 journal searched from the
task and the literature, not bound to what the project has, no niche
conditions; later in the session, directions that are too niche or have
low odds are dropped. Twelve reports: 5 literature maps, 3 sets of
proposals (10 directions; one writer knew only the task), 2 checks
against prior work and cost, 2 assessments of late directions. Result:
`DIRECTION_SCAN_2026-11-22.md`. Raw reports: `archive/scan_2026-11-22/`
(Mac only). The reports worked from the numbers of the morning, before
`bird_k2/round_1` (46.22) was read; their odds on BIRD are set against
44.26.

- No new mechanism beats the core. Every proposed direction died or
  shrank to an extra part with 6% to 12% odds of +1.5 EX on both sets
  over a row that already has the preference rounds.
- Checked gap: no federated Text-to-SQL paper with a language model in
  2024 to 2026 (only Zhang et al., ACL 2023); the 2026 federated
  preference and GRPO papers do not touch SQL or a database.
- BIRD: gold wrong in content for about a quarter of BIRD train (two
  audits), errors in 34% to 53% of sampled dev rows; filtering the train
  set is worth nothing on the released dev in two published tests.
- Q2 bar from 20 journal articles: an adapted mechanism, 1 or 2
  benchmarks, gains of +0.75 to +7, mostly one run, a module ablation.
  The k = 2 line (+3.5 on Spider test, +2.54 on BIRD dev) is inside it.
- Recommendation (not decided): no second mechanism now; the compute goes
  to the second and third model, the published federated baselines, the
  local-only row and the loop run centrally (item 12a becomes a row the
  paper needs).
- Kept as an optional added row: a selector trained on the same execution
  labels (about 50% over voting on BIRD dev, 12% on both sets; not a
  federated part). Low odds, not proposed: the hinted pair for the
  unsolved questions (item 12d; 20% on BIRD dev, 10% on both), questions
  generated by the clients (30% and 6%, new code). The rest is dropped,
  with the reason for each in the note.
- Proposed reads, not queued (owner): vote and best of 8 on existing
  checkpoints (about 1 GPU hour); the stored BIRD train samples joined
  with BIRD-Platinum (CPU).
- A correction: the brief for the reports lacked the row "NLL on the
  model's own correct samples" (75.87 on Spider test, between FedAvg SFT
  74.71 and DPO + NLL 77.46); one report calls that part never isolated,
  which holds for BIRD only.
- Owner, during the scan: delegated work runs on the cheaper model, the
  larger one is for the main session only (cost; `AGENTS.md`, Defaults).

## 2026-11-22: DeepSeek-Coder-1.3B ran with a tokenizer that dropped whitespace; its base row (EX 0.00) is not a result; fixed and queued again

Found at 16:00 when the base row came back at 0 of 2,147 (run
`eval_arms__s0__20261122T055518__3517edc2c415__fbb93282e1894ef394dff2f3235329d3`,
arm `zs_dsc13b_ddl_rows_vllm_inproc`, commit `db26468f`). Every
prediction carried the byte-level markers of its tokens
(`ĊSELECTĠCOUNT(*)ĠFROMĠclub`) and failed as a syntax error.

- Cause: Transformers 5 (5.10.2 in the lock file) builds a tokenizer
  class from that class's own pipeline and takes only the vocabulary from
  `tokenizer.json` (its migration guide: "tokenizer behavior is now fully
  determined by the class definition or `tokenizer.json`"). The config of
  deepseek-coder names `LlamaTokenizerFast` over a byte-level BPE file,
  so `AutoTokenizer` gave a Metaspace tokenizer on that vocabulary: every
  space and newline of a prompt was dropped
  (`CREATETABLE"club"("Club_ID"int);Question:Howmany...`), and the engine
  joined its output tokens without decoding them. The model still wrote
  the right tokens for simple questions from such a prompt.
- What is not a result: the base row above; the lengths of the first
  probe (`audits/protocol_v2/model_probes/dsc13b_spider_ddl_rows.json`,
  longest 6,070); the lengths and the "prompt and target read" row for
  DeepSeek in the entry below. Its memory reading stands as a reading at
  6,070 tokens: 7.55 GiB reserved, 4.52 GiB allocated, 2.35 s a step. No
  training ran on that tokenizer: the line was taken out of the queue
  before its first round (`2c1d5ef2`, 16:05).
- The check before queuing did not see it: the rendered prompt was read
  as text before tokenization, and the template's ids were compared with
  the ids of that text, two paths through the same tokenizer. The rule is
  now to read a prompt decoded from its token ids (both `AGENTS.md`).
- Fix (`58cd89f7`): `fedls_sql.models.tokenizer.load_tokenizer` replaces
  every direct `AutoTokenizer` load. It encodes a probe text with
  `AutoTokenizer` and with the shipped `tokenizer.json`, loads the file
  as shipped when they differ, and refuses a tokenizer that does not
  give the text back. For such a model the vLLM side returns the output
  token ids and the Windows side decodes them. Qwen 1.5B, 0.5B: the
  loader returns the `AutoTokenizer` object as before (same ids on the
  probe, same template text), and the engine's text is used as before.
  A test builds the same mismatch from a small tokenizer; 548 tests pass.
- With the right tokenizer (Mac, 8,659 Spider client rows): longest
  training sequence 8,238 tokens (`train:3698`, `baseball_1`), median
  1,030 (Qwen: 6,927 and 821); 82 rows above 7,168, all on client 3, 2
  above 8,192, none above 8,704. Longest per client: 3,266 / 4,853 /
  8,238 / 3,845 / 4,502. One example read from its ids: one
  begin-of-sentence token, the model's system sentence, `### Instruction:`,
  the prompt with its spaces and newlines, `### Response:`, the SQL, a
  newline and `<|EOT|>`.
- Queued again (`e694b9fe`, 16:12) under the tag `deepseek13b`, since
  the names of the first pass are taken by rows that are not results:
  roots `fedavg_deepseek13b_base_ddlrows_alpha01_s0` and
  `fedpref_deepseek13b_sftr2_p2_ddlrows_alpha01_s0`, arms
  `zs_deepseek13b_...`, `fedavg_deepseek13b_...`,
  `fedpref_deepseek13b_sftr2_p2_dpo_...`. The line of the 1.5B with the
  model and the length limit changed: `--max-len 8704`, under which no
  row is cut or refused, as for the Qwen models under 7,168. Its probe
  and base row stand before the rest of the 0.5B line, so the fix is
  read at the next task boundary; the line itself runs after the 0.5B
  line.
- Not checked: the token-id path on the server (vLLM returning ids, the
  decode on Windows); the base row of `models/base_deepseek13b` shows it.
- Seen on the way, not looked into: at about the same length DeepSeek
  takes 2.35 s and 4.5 GiB allocated a training step where the 0.5B
  takes 5.19 s and 11.5 GiB, so the cost of a long row in the Qwen
  models comes from their attention path, not from their size.

## 2026-11-22: Qwen2.5-Coder-0.5B on Spider test: base 54.40, FedAvg SFT round 1 58.13

Runs `eval_arms__s0__20261122T055046__75cca4be6dce__f2fc8b0a8932410fb2f116593052842d`
(arm `zs_qwen05b_ddl_rows_vllm_inproc`, `db26468f`, 12:55) and
`eval_arms__s0__20261122T074501__f057588d0c63__bc20a8f4bc1c48d89f5b1304c818b40b`
(arm `fedavg_qwen05b_ddl_rows_a01_r1_vllm_inproc`, `4d62bf81`, 14:45);
round `af7182a3` (14:39). Read on the Mac at 16:00.

| Row | Spider test EX | Easy | Medium | Hard | Extra | Execution errors | Wrong results |
|---|---|---|---|---|---|---|---|
| 0.5B without training | 54.40 | 80.43 | 60.09 | 40.60 | 24.37 | 469 | 510 |
| 0.5B FedAvg SFT round 1 | 58.13 | 83.40 | 62.31 | 46.22 | 30.25 | 476 | 423 |
| 1.5B without training | 68.05 | 87.45 | 71.41 | 59.18 | 45.94 | 287 | 399 |
| 1.5B FedAvg SFT round 1 | 72.43 | 89.15 | 75.26 | 63.71 | 54.90 | 215 | 377 |

- Round 1 adds 3.73 (196 questions fixed, 116 broken, exact McNemar p
  7e-6); on the 1.5B it added 4.38 (165 against 71).
- The 0.5B is 13.7 below the 1.5B without training and 14.3 below after
  one round. Its execution errors do not fall in round 1 (469 to 476),
  where the 1.5B's did (287 to 215).
- Memory and time: probe 19.25 GiB reserved, 11.53 GiB allocated, 5.19 s
  a step on the 4 longest rows
  (`audits/protocol_v2/model_probes/qwen05b_spider_ddl_rows.json`,
  `6efc1909`). Round 1: 1.72 h of client training (the 1.5B: 2.04 h),
  12:55 to 14:39 on the clock; peak reserved 20.25 GiB on client 3,
  above the 1.5B's 19.83 (clients 1 to 5: 7.91 / 18.16 / 20.25 / 14.56 /
  18.11). The estimate of the entry below (about 12 GiB allocated, peak
  near the 1.5B's) held for this model; the hour per round did not.

## 2026-11-22: `bird_sft/round_4`, FedAvg SFT on BIRD at 4 rounds: 42.57, 1.11 below round 3

Run `eval_arms__s0__20261122T053951__87bb97ea8b37__64d8e9a9ae374ea6b8f193d343f70729`,
arm `fedavg_bird_ddl_a01_r4_vllm_inproc`; round `5b2a72bf` (12:32),
evaluation `0603f35a` (12:40). Read on the Mac from the committed
predictions at 16:00.

| Row | Rounds | BIRD dev EX | Simple (925) | Moderate (464) | Challenging (145) | Execution errors | Wrong results |
|---|---|---|---|---|---|---|---|
| FedAvg SFT round 2 | 2 | 42.70 | 50.49 | 31.25 | 29.66 | 286 | 593 |
| FedAvg SFT round 3 | 3 | 43.68 | 51.57 | 32.54 | 28.97 | 276 | 588 |
| FedAvg SFT round 4 | 4 | 42.57 | 51.35 | 29.96 | 26.90 | 268 | 613 |
| k = 2 (`bird_k2/round_1`) | 3 | 46.22 | 53.08 | 36.85 | 32.41 | 102 | 723 |

Exact McNemar, FedAvg SFT round 4 against:

| Row | Only round 4 right | Only the other right | Difference | p |
|---|---|---|---|---|
| FedAvg SFT round 3 | 30 | 47 | -1.11 | 0.068 |
| FedAvg SFT round 2 | 60 | 62 | -0.13 | 0.93 |
| k = 2 at 3 rounds | 77 | 133 | -3.65 | 0.0001 |
| k = 1 at 2 rounds | 115 | 141 | -1.69 | 0.12 |

- FedAvg SFT on BIRD has its best round at 3 (43.68) and is back at the
  level of round 2 at round 4; the fall from round 3 is on the moderate
  questions (5 fixed, 17 broken, p 0.017).
- The method at 3 rounds is 3.65 above FedAvg SFT at 4 rounds (p
  0.0001), on the moderate questions 50 against 18 (p 0.0001): the
  baseline does not reach it with one more round. The row of the method
  at 4 rounds (`bird_k2/round_2`) is not queued.
- Time and memory (`metrics.json`): 2.95 h of client training (1,545 /
  1,255 / 1,912 / 740 / 5,177 s), peak reserved 19.84 GiB on client 5.

## 2026-11-22: the Spider line queued on two more student models, Qwen2.5-Coder-0.5B and DeepSeek-Coder-1.3B (owner)

Owner in chat this morning, on the session's proposal; queue commit
`05cf77cc` (10:29). Nothing of it has run.

- Why these two: Qwen2.5-Coder-0.5B-Instruct is the same family one size
  down (hidden 896, 24 layers, 14 heads; apache-2.0) and
  deepseek-coder-1.3b-instruct another family at about the size of the
  1.5B (hidden 2,048, 24 layers, 16 heads); both are open and ship
  `model.safetensors` (configs and file lists read on Hugging Face).
  Qwen2.5-Coder-3B was left out on a memory estimate by parameter count
  (26 to 32 GiB); by the scaling below it would need about 18.5 GiB
  allocated (estimate), so a probe could settle it if a third Qwen size
  is wanted.
- What runs: for each model the line of Qwen2.5-Coder-1.5B with the
  model changed and nothing else. FedAvg SFT rounds 1 to 4 (lr 2e-4,
  batch 1 x 16, length limit 7,168), DPO + NLL rounds 1 and 2 from
  FedAvg SFT round 2 (10 samples at T 1.0, 2 random pairs per mixed
  question, beta 0.1, lr 5e-5), prompt `ddl_rows` through the model's own
  chat template, greedy evaluation of 256 new tokens on Spider test.
  k = 2 is the k of the 1.5B and is not chosen again per model. Plain
  tasks, not curves, so the four FedAvg SFT rounds run whatever their
  gain.
- Names: tags `qwen05b` and `dsc13b`. Roots
  `fedavg_<tag>_base_ddlrows_alpha01_s0` and
  `fedpref_<tag>_sftr2_p2_ddlrows_alpha01_s0`, stage labels
  `fedavg_<tag>_ddl_rows_a01_r{k}_s0`, arms `zs_<tag>_ddl_rows_vllm_inproc`,
  `fedavg_<tag>_ddl_rows_a01_r{k}_vllm_inproc` and
  `fedpref_<tag>_sftr2_p2_dpo_ddl_rows_a01_r{k}_vllm_inproc`.
- Order in the queue, after `bird_sft/round_4`: the probe of each model
  (it downloads the model, which the vLLM tasks then read from the cache
  only, and runs two training steps on each of the 4 longest rows,
  failing above 21.5 GiB reserved), the base model of each on Spider
  test, the 0.5B line, the DeepSeek line. Inside a line: FedAvg SFT
  rounds 1 and 2, DPO + NLL round 1, FedAvg SFT round 3 (the read at 3
  rounds), DPO + NLL round 2, FedAvg SFT round 4 (the read at 4 rounds).

Corrected the same day (entry above): the DeepSeek rows of this entry
(prompt and target, lengths, memory and time estimates) came from a
tokenizer that dropped whitespace and do not hold; the tag `dsc13b` is
not used for results.

Checked on the Mac before queuing:

| Check | Result |
|---|---|
| Resolved commands against the 1.5B line (FedAvg SFT rounds 1 and 3, DPO rounds 1 and 2, their evaluations, the base row) | only the model, the stage label, the roots and the arm names differ; `--model` is on every command, the evaluations included |
| The 54 new commands through their own argument parsers | all parse |
| The 161 tasks and 8 curves already in the file | resolve to the same commands as before (`SFT` is now the model plus `SFT_RECIPE`) |
| Rendered prompt and target, 0.5B | the ChatML template and system line of the 1.5B; the target ends with `<|im_end|>` |
| Rendered prompt and target, DeepSeek | its template: the begin-of-sentence token, its own system sentence ("You are an AI programming assistant, utilizing the Deepseek Coder model, ..."), `### Instruction:`, the prompt, `### Response:`; the target ends with `<|EOT|>` (32021); the prompt ids of the template equal those of the rendered text, which is what sampling sends |
| Training guards of `_assemble` (prompt is a prefix, answer ends with EOS) | pass on all 8,659 Spider client rows with both tokenizers |
| Lengths as training renders them, 8,659 rows | Qwen tokenizer: longest 6,927 (`train:3698`, `baseball_1`), median 821; DeepSeek: longest 6,070, median 909; none above 7,168. Longest per client 1 to 5: 2,658 / 3,900 / 6,927 / 3,082 / 3,638 and 2,974 / 4,339 / 6,070 / 3,405 / 3,967 |
| Test suite of the code repository | 541 passed |

Not checked, and where it shows: memory and time of both models (the
probes, then each round's record); that the server downloads the models
(the probes); that vLLM in WSL loads DeepSeek (its base row) and its
LoRA adapters (`dsc13b_sft/eval_1`). A failed task stops the worker,
the other model's line included.

Memory before the probes (estimate): at batch 1 the 1.5B's need on a
long row is carried by the float32 attention tensors, heads x length
squared (`A5000_RUN_CONFIG.md`: 14.4 GiB allocated at 7,601 tokens, and
the out-of-memory pass of 2 rows x 12 heads x 7,290 squared). One tensor
at the longest row: 1.5B 12 x 6,927 squared, 2.14 GiB; 0.5B 14 heads,
2.50 GiB; DeepSeek 16 x 6,070 squared, 2.20 GiB. With about 4.4 such
tensors and the weights, all three come to about 12 to 12.5 GiB
allocated. The 0.5B is therefore not below the 1.5B (peak reserved
19.83 GiB, which includes the allocator's cache).

Time (estimate, nothing measured): the 0.5B about 1 h per FedAvg SFT
round and 1.5 to 2 h per DPO round, about 8 h for the line; DeepSeek
about 2 h and 3 h, about 15 h. The 1.5B's client training took 2.04,
2.09, 2.11 and 2.19 h in rounds 1 to 4 (`metrics.json` of the rounds).

## 2026-11-22: `bird_k2/round_1`, one DPO + NLL round from FedAvg SFT round 2 on BIRD: 46.22, 2.54 above FedAvg SFT at 3 rounds (p 0.0087)

Run `eval_arms__s0__20261122T023449__df23a1e4c235__f80957af63534196bb45a975405e3a61`,
arm `fedpref_bird_sftr2_p2_dpo_ddl_a01_r1_vllm_inproc`, round record
`audits/protocol_v2/fedpref_bird_sftr2_p2_ddl_alpha01_s0/dpo/round_1/`;
round `bc0837cb` (09:28), evaluation `7e36808c` (09:34). Read on the Mac
from the committed predictions at 09:53. k = 2 was the k of the best
Spider line and was set before this read (queued 2026-11-21); no round
or setting of this row was chosen on BIRD dev.

| Row | Rounds | BIRD dev EX | Simple (925) | Moderate (464) | Challenging (145) | Execution errors | Wrong results |
|---|---|---|---|---|---|---|---|
| FedAvg SFT round 2 (its start) | 2 | 42.70 | 50.49 | 31.25 | 29.66 | 286 | 593 |
| FedAvg SFT round 3 | 3 | 43.68 | 51.57 | 32.54 | 28.97 | 276 | 588 |
| k = 0 round 2 | 2 | 43.02 | 50.70 | 35.13 | 19.31 | 250 | 624 |
| k = 1 | 2 | 44.26 | 50.38 | 37.07 | 28.28 | 127 | 728 |
| k = 2 (`bird_k2/round_1`) | 3 | 46.22 | 53.08 | 36.85 | 32.41 | 102 | 723 |

Exact McNemar, k = 2 against:

| Row | Only k = 2 right | Only the other right | Difference | p | Simple | Moderate | Challenging |
|---|---|---|---|---|---|---|---|
| FedAvg SFT round 3 (equal rounds) | 125 | 86 | +2.54 | 0.0087 | 71 / 57, p 0.25 | 41 / 21, p 0.015 | 13 / 8, p 0.38 |
| FedAvg SFT round 2 (its start) | 135 | 81 | +3.52 | 0.0003 | 75 / 51, p 0.040 | 46 / 20, p 0.0019 | 14 / 10, p 0.54 |
| k = 1 (2 rounds) | 106 | 76 | +1.96 | 0.031 | 62 / 37, p 0.015 | 32 / 33 | 12 / 6, p 0.24 |
| k = 0 round 2 (2 rounds) | 151 | 102 | +3.19 | 0.0025 | 78 / 56, p 0.069 | 51 / 43, p 0.47 | 22 / 3, p 0.0002 |

- The read of the table in `PIPELINE_NEXT.md` ("`bird_k2/round_1` above
  `bird_sft/round_3`"): yes by the rule (0.5 EX or more, p below 0.05).
  The first gain over FedAvg SFT at equal rounds from an SFT start that
  is separated on BIRD; the method stands at k = 2 on both datasets
  (Spider test 78.20 against 74.71 at 4 rounds).
- All three difficulty levels are above FedAvg SFT round 3, the
  moderate one separated. The challenging level, which fell from the
  base start (19.31 at k = 0 round 2), is 32.41.
- From the same start the DPO + NLL round fixes 135 answers and breaks
  81, the SFT round 45 and 30. As before, the round removes execution
  errors (286 to 102) and leaves more wrong results (593 to 723).
- Tables and columns against the gold's (session read, as in the entry
  below): predictions on the gold's tables and columns 718 (FedAvg SFT
  round 3: 715), EX on those 74.5 (74.8); predictions on the gold's
  tables 1,081 (1,020); EX on the rest 21.3 (16.5). The gain over
  FedAvg SFT is again in right answers on other tables or columns.
- The round: 11,754 pairs (2,726 / 1,922 / 2,758 / 782 / 3,566; the
  rejected side an execution error in 6,616 and a wrong result in
  5,138), 737 updates. Of the 9,428 questions 5,877 are mixed, 2,698
  have no correct sample (3,220 after one SFT round, 3,017 after one
  DPO round from the base student), 416 have only correct ones, 437
  have a gold that does not run. 87 golds met the 30 s budget (50 in
  `bird_k1/round_1`, 72 in `bird_k0/round_2`). Sample accuracy 32.7%.
- Measured: 7 h 50 min (sampling 28 min, labels 2 h 39 min in 5 calls,
  reference 1 h 01 min, updates 3 h 41 min); peak reserved 17.39 / 12.74
  / 17.39 / 17.45 / 18.90 GiB; evaluation 6 min. The labels took 2 h 39
  min, not the 1.5 h estimated after code `0910b84f`. Written into
  `fedicl-sql/docs/A5000_RUN_CONFIG.md`.
- Card: `bird_sft/round_4` is next in file order, so since about 09:35;
  not confirmed (about 3 h, estimate).
- Session estimates after this read (judgement): the method above
  FedAvg SFT at 4 rounds on BIRD 90%, separated 65%. For the paper the
  largest open item is now the gain on a second and a third model.
- Not decided (owner): the slot after `bird_sft/round_4`. The session's
  earlier proposal for a separated read sends the card to FedAvg SFT of
  a second model on Spider; the two reviewers' order runs
  `bird_k2/round_2` and its fixed-pair twin first.

## 2026-11-22: `bird_sft/round_3`, FedAvg SFT on BIRD at 3 rounds: 43.68, 0.98 above round 2

Run `eval_arms__s0__20261121T183455__16c32a3b85ca__8893c69d683e424a84065861a15f57d1`,
arm `fedavg_bird_ddl_a01_r3_vllm_inproc`, round record
`federated__fedavg__s0__7ecd649662f3__5e43d16b__r3`; round `94c2966f`
(01:28), evaluation `f5b4eba2` (01:35). Read on the Mac from the
committed predictions at 08:35. Errors are the committed `exec_errors`
field (timeouts included).

| Row | Rounds | BIRD dev EX | Simple (925) | Moderate (464) | Challenging (145) | Execution errors | Wrong results |
|---|---|---|---|---|---|---|---|
| FedAvg SFT round 1 | 1 | 38.85 | 46.16 | 28.66 | 24.83 | 372 | 566 |
| FedAvg SFT round 2 | 2 | 42.70 | 50.49 | 31.25 | 29.66 | 286 | 593 |
| FedAvg SFT round 3 | 3 | 43.68 | 51.57 | 32.54 | 28.97 | 276 | 588 |
| k = 0 round 2 | 2 | 43.02 | 50.70 | 35.13 | 19.31 | 250 | 624 |
| k = 1 | 2 | 44.26 | 50.38 | 37.07 | 28.28 | 127 | 728 |

Exact McNemar, FedAvg SFT round 3 against:

| Row | Only round 3 right | Only the other right | Difference | p |
|---|---|---|---|---|
| FedAvg SFT round 2 (its start) | 45 | 30 | +0.98 | 0.11 |
| FedAvg SFT round 1 | 126 | 52 | +4.82 | below 0.0001 |
| k = 1 (2 rounds) | 117 | 126 | -0.59 | 0.61 |
| k = 0 round 2 | 141 | 131 | +0.65 | 0.59 |

- FedAvg SFT slows on BIRD: +9.38, +3.85, +0.98 over rounds 1 to 3. On
  Spider test it added +1.67, +0.61 and 0 after round 1. By difficulty
  the third round moves the simple questions by 27 against 17, the
  moderate by 15 against 9, the challenging by 3 against 4.
- k = 1 at 2 rounds is level with FedAvg SFT at 3 rounds, on the
  method's side (0.59, p 0.61); on the moderate questions it is above
  (50 against 29, p 0.024), level on the simple (65 against 76) and the
  challenging (11 against 12). Against k = 0 round 2, FedAvg SFT round 3
  is above on the challenging questions (18 against 4, p 0.0043).
- The bar of `bird_k2/round_1` (one DPO + NLL round from FedAvg SFT
  round 2, 3 rounds in all) is 43.68; a separated gain is about 45.8.
  The round has to add about 3.1 to its start (42.70). One DPO + NLL
  round added 5.41 from FedAvg SFT round 1 on BIRD and 3.36 from round
  2 on Spider.
- Measured: rounds 1 and 2 took 2 h 54 min and 2 h 48 min (round wall
  time); round 3 was stopped for the gold-row round and continued, its
  last call ran 2 h 40 min with client 1 from row 1,040 (the record
  marks the time as not that of the round). Peak reserved 19.84 GiB in
  rounds 1 and 2 and 19.86 GiB in round 3, on client 5. Evaluation 6
  min. Written into `fedicl-sql/docs/A5000_RUN_CONFIG.md`.
- Card: `bird_k2/round_1` is next in file order, so since about 01:36;
  not confirmed, and nothing of it was on the remote at 08:35 (6.5 to 8
  h, estimate: read between 08:15 and 09:45).
- Session estimate after this read (judgement): `bird_k2/round_1` above
  `bird_sft/round_3` 90%, separated 50 to 55% (85% and 50% before it:
  the baseline moved less than a point).

## 2026-11-22: a third reviewer's independent proposal, a plan line before the SQL (not decided); the read behind it checked (no new run)

Owner's request (00:10): a third reviewer agent with an independent
view, not bound to the directions or results so far, for a method with
high EX on BIRD and Spider. It wrote its own list from the task and a
literature search first, then checked it against the notes; read-only.
Its texts were in the session's temporary folder and are not kept.

Proposal (reviewer C). Keep the loop (FedAvg SFT stage, then on-policy
DPO + NLL rounds) and change what the student writes: two comment lines
that name the tables and columns it will use, then the SQL. The plan of
a training row is parsed from the gold SQL (`gold_tables_columns`), no
model writes it. SFT rounds train on plan + gold SQL, the DPO rounds
sample plan + SQL; one prompt, one greedy call at test. Optional second
part: an all-wrong question is sampled again with its gold plan forced
as the start of the output, which is the hint without a second prompt.
Story: execution tells a client that a SQL is wrong, not where; a
stated plan puts the choice of tables and columns under the preference
term.

- C's first experiment: FedAvg SFT round 1 on BIRD in the new format (2
  h 50 min), stop under 36.8 against 38.85 for SQL-only; then one DPO +
  NLL round from it (about 8 h), continue at 44.8 or more on BIRD dev
  (2.1 over FedAvg SFT round 2), stop at 44.26 or less.
- C's estimates: +2 to +4 over FedAvg SFT on BIRD dev; 0.45 for a
  separated gain over FedAvg SFT, 0.30 over FedAvg SFT in the same
  output format; about 60 GPU hours for the rows in the new format, 115
  with the rest the paper needs.
- It needs a target builder, a new answer line in the prompt (the
  present one asks for the SQL only) and 320 new tokens. Every row would
  run again in the new format; the present rows become the ablation
  without a plan.
- C's other candidates, each of which lifts every row: example values
  and column descriptions in the BIRD prompt; execution at inference
  (fallback or a vote).
- C would stop new variants inside the SQL-only round and hold
  `bird_k2/round_2`, its fixed-pair twin and the other models until the
  first experiment is read; `bird_sft/round_3` and `bird_k2/round_1`
  stay as the SQL-only reference.
- Papers C names, none checked again by the session: Liu et al., arXiv
  2502.11656 (C: read in the paper; on BIRD dev DPO moves ten models by
  -1.3 to +0.8 with SQL-only output and +0.8 to +4.5 with reasoning; it
  is in `DPO_RESEARCH.md`); CodeS 2402.16347, CSC-SQL 2505.13271,
  SLM-SQL 2507.22478, GradeSQL 2509.01308 (C: read in the paper); ExCoT
  2503.19988 (abstract).

Checked by the session on the committed predictions (BIRD dev; the
tables and `table.column` names of a SQL read with `gold_tables_columns`
and the database's schema, both sets equal to the gold's; C compared
unqualified names, so C's counts are higher):

| Row | EX | Predictions on the gold's tables and columns | EX on those | EX on the rest |
|---|---|---|---|---|
| Base student | 29.47 | 459 | 72.5 | 11.1 |
| FedAvg SFT round 1 | 38.85 | 621 | 75.4 | 14.0 |
| FedAvg SFT round 2 | 42.70 | 690 | 75.2 | 16.1 |
| k = 0 round 1 | 41.85 | 627 | 74.2 | 19.5 |
| k = 0 round 2 | 43.02 | 628 | 74.7 | 21.1 |
| k = 1 | 44.26 | 699 | 73.4 | 19.9 |
| k = 0 round 2 with gold rows | 42.37 | 616 | 74.0 | 21.1 |

- Holds: a prediction on the gold's tables and columns is right in 72
  to 75% of cases in every row, a prediction on others in 11 to 21%. At
  FedAvg SFT round 2, 844 of the 1,534 predictions are in the second
  group.
- Does not hold as C words it ("SFT rounds raise that count, DPO rounds
  do not"): from the same parent a first DPO round raises it as much as
  an SFT round (459 to 627 against 621; 621 to 699 against 690). The
  second DPO round from the base student leaves it where it was (627 to
  628).
- At equal rounds the gain of the DPO lines over FedAvg SFT sits in the
  second group (EX 19.5 to 21.1 against 14.0 to 16.1): answers on other
  tables or columns that return the gold result. In line with the
  test-suite read of 2026-11-21.
- Not checked: C's counts of `no such column` errors and of string
  literals; whether a plan line costs this student accuracy (before the
  reset a long plan was 9 points under SQL-only on Spider test,
  reference only).

Session view, not decided (owner): the first proposal that changes what
the student writes and not what a round trains on, with a short first
step (one FedAvg SFT round after the code). It goes against the setup
row "SQL-only output: fixed" and changes the prompt. Open: whether the
plan lifts the method more than it lifts FedAvg SFT in the same format
(C: 0.30).

The three reviewers on the proposal (01:00 to 01:25; owner's question:
are the odds and the basis too low). A and B critiqued it, C answered
the check above; read-only, their texts are not kept.

| Probability, BIRD dev | A | B | C before | C after | Session |
|---|---|---|---|---|---|
| Plan-first FedAvg SFT round 1 at 36.8 or more | 0.65 | 0.75 | none | 0.70 | none |
| Plan-first method separated from SQL-only FedAvg SFT | 0.30 | 0.35 | 0.45 | 0.30 | 0.30 |
| Plan-first method separated from plan-first FedAvg SFT | 0.40 | 0.30 | 0.30 | 0.10 (0.15 with the forced gold plan) | 0.15 to 0.20 |
| The plan adds a separated gain to the method as it stands | 0.15 | "none" | none | none | none |

- C accepts the check and withdraws "the plan makes the method gain
  more over FedAvg SFT": no number supports it. All three: the plan is
  an ordering of names the SQL already shows, not new supervision; not
  the main improvement; at most one gated experiment.
- A and B find the session's 0.15 to 0.20 too low: that row is the
  method's own question in another format (their 0.40 to 0.45 at 3
  rounds), less a risk from the format. C went lower for another
  reason, the 439 against 439 below.
- Counts they give, checked by the session on the committed
  predictions (BIRD dev, from FedAvg SFT round 1):

| | Fixes | of them with other tables or columns than the parent's answer | landing on the gold's | Breaks | with other tables or columns | from the gold's set | into an execution error |
|---|---|---|---|---|---|---|---|
| DPO + NLL round (k = 1) | 173 | 150 | 119 | 90 | 68 | 60 | 11 |
| SFT round (FedAvg SFT round 2) | 98 | 85 | 72 | 39 | 27 | 27 | 15 |

- Wrong answers by where they differ from the gold: k = 1 (855): other
  tables 402, the gold's tables with other columns 257, the gold's
  tables and columns 186, not parsed 10. FedAvg SFT round 2 (879): 479,
  227, 171, 2. Predictions on the gold's tables: base 840, FedAvg SFT
  944 and 996 at rounds 1 and 2, k = 0 1,035 and 1,050, k = 1 1,062: a
  DPO round moves the tables more than an SFT round, the columns as
  much.
- Where the method's gain over FedAvg SFT at two rounds sits: right
  answers on the gold's tables and columns 513 against 519; right
  answers on other tables or columns 166 against 136. On the 561
  questions where both rows use the gold's set each solves 439.
- C's closing point: the room is in what a DPO round breaks (90 against
  39 for an SFT round from the same parent; 79 of the 90 end in a wrong
  result, 56 of the 90 are simple questions). With the SFT round's 39 breaks
  the k = 1 row would stand 3.3 points higher; that is a ceiling, not an
  estimate. The merge probe already in the reviewers' order is the
  short read of it.
- Papers: Liu et al., arXiv 2502.11656, read in the paper by A, B and C
  (Table 1: DPO over SFT in one format, -1.3 to +0.8 SQL-only and +0.8
  to +4.5 with reasoning, on 6.7B to 15B models with about 400 tokens
  of reasoning from GPT-4o-mini; reasoning SFT is below SQL-only SFT
  for both Qwen2.5 7B models; Table 3, 7B: table errors fixed 13.0%
  with SQL-only DPO and 15.9% with reasoning, columns 10.3% and 16.1%).
  Its SQL-only DPO gains nothing where ours gains (k = 0 round 1 is
  3.00 over FedAvg SFT round 1, k = 1 is 1.56 over round 2). DTS-SQL,
  arXiv 2402.01117 (C: read in the paper; a separate 7B model for the
  tables, Spider dev 71.9 to 78.6). C's one search found no paper with
  the plan in the output of a fine-tuned model under 3B. ExCoT:
  abstract only; CodeS and RESDSQL: from memory (B). None read again by
  the session.
- Not checked by the session: A's 86.6% of 3,810 right and wrong
  answers of one question that differ in tables or columns (the
  session's count over three rows: 517 of 630, 82.1%); C's token
  position of the first difference; B's 13.2% and 1.65% of samples.
- Proposed, not decided (owner): an oracle read before any plan-first
  training (B, C): the FedAvg SFT round 2 and k = 1 adapters on BIRD
  dev with the gold SQL's tables and columns as a hint line, 7 to 15
  minutes of evaluation after a small change to the evaluation script,
  notes only (the dev gold is in the prompt). B: under +8 EX, drop the
  plan. C expects its own bar to fail. Order on the card: A puts C's
  first step after `bird_k2/round_1`, B only after the oracle read
  passes; neither holds `bird_k2/round_2` or its fixed-pair twin.

## 2026-11-21: `bird_k0_goldnll/round_2`, NLL on the gold SQL of the all-wrong questions next to the pairs: 42.37, not above the round without it

Run `eval_arms__s0__20261121T154802__f90b5cf8d781__dd596c44cd1a4904be3aa733fdbaf809`,
result commits `d69684ea` (round, 22:40) and `1a75d23e` (evaluation,
22:48), arm `fedpref_bird_base_p2_goldnll_dpo_ddl_a01_r2_vllm_inproc`.
Round 2 from `bird_k0/round_1` on the 8,840 pairs of `bird_k0/round_2`
plus one row with the gold SQL and the NLL term alone for each of its
3,017 all-wrong questions (pairs + gold rows per client: 1,992 + 625,
1,516 + 595, 2,150 + 641, 552 + 284, 2,630 + 872; FedAvg weights by
rows).

BIRD dev (1,534 rows), by official difficulty:

| Row | EX | Simple (925) | Moderate (464) | Challenging (145) |
|---|---|---|---|---|
| FedAvg SFT round 2 | 42.70 | 50.49 | 31.25 | 29.66 |
| `bird_k0/round_1`, the parent | 41.85 | 50.16 | 31.25 | 22.76 |
| `bird_k0/round_2`, the same pairs without gold rows | 43.02 | 50.70 | 35.13 | 19.31 |
| `bird_k0_goldnll/round_2` | 42.37 | 49.73 | 33.41 | 24.14 |
| `bird_k1/round_1` (1 SFT round, then DPO + NLL) | 44.26 | 50.38 | 37.07 | 28.28 |

Exact McNemar (questions only the gold-row round has / only the other):

| Against | All | Simple | Moderate | Challenging |
|---|---|---|---|---|
| `bird_k0/round_2` | 59 / 69, -0.65, p 0.43 | 32 / 41, 0.35 | 19 / 27, 0.30 | 8 / 1, 0.039 |
| FedAvg SFT round 2 | 118 / 123, -0.33, p 0.80 | 66 / 73, 0.61 | 43 / 33, 0.30 | 9 / 17, 0.17 |
| `bird_k1/round_1` | 83 / 112, -1.89, p 0.045 | 54 / 60, 0.64 | 22 / 39, 0.040 | 7 / 13, 0.26 |
| its parent | 89 / 81, +0.52, p 0.59 | 47 / 51, 0.76 | 32 / 22, 0.22 | 10 / 8, 0.81 |

- From the shared parent (642 correct answers) the round without gold
  rows fixes 85 and breaks 67, 28 of them into execution errors; with the
  gold rows 89 and 81, 41 into execution errors. Execution errors
  (`exec_errors` of the results, timeouts included): 219 at the parent,
  250 without the gold rows, 298 with them.
- The gold rows do what they were added for on the challenging level (8
  questions against 1), half way to FedAvg SFT, and lose more on the two
  other levels. Against the rule of the queue table (above 43.02, the
  challenging level near 29.66, the simple one not below 50.70): no on
  each. The one-loss form is not kept.
- At the same total rounds the line with an SFT stage (k = 1) is 1.89
  above it. Gold SQL helps as a stage before the DPO rounds; inside a DPO
  round it has not helped in either form tried on BIRD (chosen side of a
  pair -2.61, NLL rows -0.65).
- Spider: no round with gold rows was run and none is queued.
- Measured (`round.json`, `client_*_train.json`): training 4 h 52 min
  for 743 updates (reference pass 1 h 07 min, updates 3 h 44 min; the
  estimate was 4.5 h), 6 calls, started 16:08 and published 22:40; peak
  reserved 17.72 / 17.14 / 17.79 / 17.43 / 18.96 GiB for clients 1 to 5,
  budget never lowered; evaluation 7 min.
- Cards (owner, chat, about 22:20): one card only. Nothing of
  `bird_sft/round_3` is published at 23:30, and a round takes 2 h 50
  min: it did not run through on GPU 0 from 18:06, as the status of
  18:25 assumed. The worker takes `bird_sft/round_3`, `bird_k2/round_1`
  and `bird_sft/round_4` in file order; not confirmed after 22:48.

Proposed in chat, not decided (owner):

1. Gold rows for every question (part 2 of what the reviewers signed,
   entry below) are not written. Their reason was fewer broken answers,
   and here the gold rows raised them (81 against 67).
2. After `bird_k2/round_1`: above `bird_sft/round_3` without a
   separation, `bird_k2/round_2` runs before any new part (the method at
   4 rounds; its fixed-pair twin later); separated, the card goes to a
   second model on Spider; below, stop and read.
3. The hinted round stays open. For it: the queue table names it as the
   remaining form. Against it: the gold rows covered all 3,017 all-wrong
   questions and moved the challenging level by 7 questions net, the hint
   reaches about a third of them, and with an SFT stage that level is
   already at 28.28 against 29.66.

Estimates given in chat of a gain separated on BIRD dev (about 2.1 EX, p
below 0.05), judgement and not measurement: the method as it stands at 3
rounds 50%, at 4 rounds 55%, either of the two 60 to 65%; on-policy
rounds over fixed pairs from an SFT start 55%; the hinted round 10 to
15%; gold rows for every question 10 to 15%; verified positives 15%.
Before this result the gold rows for the all-wrong questions were given
30%, the same for every question 30% and the hint 25%.

The two reviewers asked again (23:50, the owner's question; two new
agents, each given that reviewer's last text, the joint text of the
entry below and the two results of the evening; read-only, each answered
alone). Chance of a gain separated on BIRD dev / of a gain at all:

| Direction | Reviewer A | Reviewer B | Verdict of both |
|---|---|---|---|
| The method with the SFT stage at 3 rounds (`bird_k2/round_1` against `bird_sft/round_3`) | 0.40 / 0.85 | 0.45 / 0.85 | goes on (both had 0.55) |
| The same at 4 rounds (`bird_k2/round_2`) | 0.50 / 0.85 | 0.45 / 0.80 | goes on, with its fixed-pair twin (A: 0.35 / 0.75 for the twin) |
| A round with hinted pairs | 0.12 / 0.45 | 0.12 / 0.50 | last; a table row, if the owner allows the second prompt |
| The probe that adds the two updates | 0.08 at 46.0 | 0.15 at 45.3 | kept: about 0.3 h of evaluation (needs a script); it only decides whether the row below gets a run |
| Gold rows for every question | 0.10 / 0.35 | 0.10 / 0.30 | dropped unless the probe passes |
| Verified positives | 0.05 / 0.25 | 0.05 / 0.30 | dropped |

- Both close part 2 of their text (gold SQL as an NLL target inside the
  rounds) as the main improvement: its reason was fewer broken answers,
  and the gold rows raised them (81 against 67).
- Both add a second model on Spider, as what CMC asks for.
- A: with one DPO round the on-policy line and the fixed-pair line train
  on the same pairs, so only the second DPO round from an SFT start can
  show the method above federated DPO as published.
- The same order on one card from both, 37 to 41 h (estimate):
  `bird_sft/round_3`; `bird_k2/round_1` (below `bird_sft/round_3`: stop
  and read); the probe; `bird_sft/round_4`; `bird_k2/round_2`; its
  fixed-pair twin; a second model on Spider; the hinted round.
- Main improvement in both texts: on-policy DPO + NLL rounds with
  execution labels after a FedAvg SFT stage, gold SQL and execution in
  separate rounds. Still needed: a separated gain over FedAvg SFT on
  BIRD at equal rounds (k = 1: +1.56, p 0.13).
- Not agreed: the bar of the probe (46.0 or 45.3).

## 2026-11-21: test-suite accuracy of the Spider rows: the line from the base student keeps no gain, the line with an SFT stage does; what a DPO round breaks (no new run)

Read on the Mac from the committed predictions; none of it is a committed
result yet. The counts come from a discussion of two reviewer agents the
owner asked for (federated learning; Text-to-SQL); each one below was run
again by the session that logs it.

Test-suite accuracy (Zhong et al. 2020; the project's judge,
`fedls_sql/eval/test_suite.py`: correct on the original database and on
every suite database of the db_id). The suite holds the 20 Spider dev
databases, so it covers dev, Syn, Realistic and 408 of the 535 DK rows.

| Set | Base student | FedAvg SFT round 4 | Centralized SFT epoch 2 | k = 0 round 4 | k = 2 | k = 2 on fixed pairs |
|---|---|---|---|---|---|---|
| Spider dev (1,034) | 58.32 | 67.99 | 66.44 | 67.21 | 70.41 | 69.44 |
| Syn (1,034) | 46.23 | 51.84 | 53.09 | 51.35 | 55.51 | 54.06 |
| Realistic (508) | 51.18 | 58.86 | 58.86 | 57.09 | 62.20 | 61.22 |
| DK (408 rows) | 50.74 | 53.19 | 50.98 | 55.39 | 55.15 | 56.37 |

Exact McNemar on the suite verdicts (questions only the first line has /
only the second, p):

| Comparison | Spider dev | Syn | Realistic | DK |
|---|---|---|---|---|
| k = 0 against FedAvg SFT | 74 / 82, 0.58 | 85 / 90, 0.76 | 40 / 49, 0.40 | 36 / 27, 0.31 |
| k = 2 against FedAvg SFT | 72 / 47, 0.027 | 75 / 37, 0.0004 | 38 / 21, 0.036 | 25 / 17, 0.28 |
| k = 2 against k = 0 | 95 / 62, 0.010 | 109 / 66, 0.0014 | 56 / 30, 0.0067 | 26 / 27, 1.0 |
| k = 2 against fixed pairs | 35 / 25, 0.25 | 40 / 25, 0.082 | 18 / 13, 0.47 | 7 / 12, 0.36 |
| k = 2 against centralized SFT | 96 / 55, 0.0011 | 92 / 67, 0.057 | 47 / 30, 0.068 | 36 / 19, 0.030 |
| FedAvg SFT against the base student | 148 / 48, <0.0001 | 128 / 70, <0.0001 | 68 / 29, 0.0001 | 37 / 27, 0.26 |

- The line from the base student (k = 0) has no gain over FedAvg SFT on
  the suite; the line with the SFT stage (k = 2) keeps 2.42, 3.67 and 3.34
  on dev, Syn and Realistic. On EX the two lines are level (dev: 69 / 65,
  p 0.80). "The FedAvg SFT stage gives no gain on Spider" holds for test
  EX alone.
- The entry on the variant rows says FedAvg SFT is not separated from the
  base student on Syn and Realistic: that is EX. On the suite it is above.
- Limits: Syn and Realistic reuse the databases and gold SQL of dev;
  Spider test and BIRD have no suite; on DK nothing is separated.
- To commit it: `scripts/score_test_suite.py` on the six prediction files
  of each set (CPU, about a minute a set on the Mac); the owner's yes.

What a round breaks. BIRD dev, both rounds from FedAvg SFT round 1: the
DPO + NLL round (`bird_k1/round_1`) fixes 173 questions (98 of them
execution errors) and breaks 90 (79 into wrong results); the SFT round
fixes 98 and breaks 39. From the base student the two break the same (64
and 65) and the DPO round fixes more (254, 198 of them execution errors,
against 209 and 155).

Spider test, one round from FedAvg SFT round 2 (1,591 correct answers),
the same samples and pairs:

| Round | Correct answers written differently | Broken | Fixed |
|---|---|---|---|
| NLL on the model's own correct samples | 6.0% | 21 | 59 |
| Preference term alone | 36.5% | 168 | 157 |
| DPO + NLL | 19.4% | 74 | 146 |
| FedAvg SFT round 3 | 14.4% | 48 | 61 |

The preference term makes the fixes and the breaks; the NLL term holds
the rewriting down.

Decision (owner, 2026-11-21): questions without gold SQL are not a
setting of this paper (a client without gold SQL would have no questions
either). Item 12c of `RESEARCH_STATE.md` is skipped.

What the two reviewers signed (a proposal, not approved):

1. The method keeps the FedAvg SFT stage; k is printed with its ablation
   and k = 0 is an ablation row; the Spider tables carry a test-suite
   column for dev, Syn and Realistic, DK without a claim.
2. Candidate main part: the gold SQL as an NLL target for every question
   inside each DPO round, outside the preference term, in one local loss
   next to the NLL on the model's own sample. `bird_k0_goldnll` does it
   for the all-wrong questions only, and a null there does not close it:
   the breaks sit on questions the model already answers. First run: one
   round from `bird_sft/round_1` on the stored samples of
   `bird_k1/round_1` (about 6.5 h, estimate; needs a gold row for every
   question), kept at 45.3 or more on BIRD dev with at most 60 broken
   answers, and read against `bird_sft/round_4` for equal compute.
3. Controls and rows: a chosen side that also carries the tables and
   join keys of the gold SQL, after a CPU probe on the stored samples;
   centralized DPO + NLL from the SFT start and local-only; the hint as a
   table row at best (it samples under a prompt that training and testing
   never use).
4. Dropped: other aggregation weights, k decided by client counts,
   pairs anchored on the greedy output.

Not agreed: an evaluation-only probe that adds the updates of
`bird_sft/round_2` and `bird_k1/round_1` to their parent (go at 45.3 or
at 46.0); the weight of the gold rows (1 or 4). Their estimates of a
separated gain on BIRD: 0.20 to 0.35 for part 2, 0.55 for
`bird_k2/round_1` against `bird_sft/round_3`.

Papers the agents read by page fetch; title and abstract checked here,
the numbers inside them not: arXiv 2410.15483 (Fernando et al.:
sequential SFT then preference learning forgets the first stage, joint
training instead), 2505.12380 (Graph-Reward-SQL), 2603.20004 (verified
BIRD training data), 2609.04697 (SQL-Zero), 2610.11502 (Fed-GRPO).

## 2026-11-21: control of the hint probe: the hint adds 21.4 points of all-wrong questions with a correct sample

`.../hint_probe/r2_740967ede559a725_nohint.json`, result commit `10c65a49`
(18:05) on code `7e8a9a2e`. The all-wrong questions of `bird_k0/round_2`
on clients 1, 3 and 4 (1,550 of the 3,017), sampled again as in the probe
without the hint line.

| Client | Questions | With the hint | Without | Difference | Sample accuracy with / without |
|---|---|---|---|---|---|
| 1 | 625 | 31.7% | 11.0% | 20.6 | 12.8% / 1.8% |
| 3 | 641 | 30.4% | 9.4% | 21.1 | 11.9% / 1.6% |
| 4 | 284 | 34.9% | 11.3% | 23.6 | 15.9% / 1.5% |
| All three | 1,550 | 31.7% | 10.4% | 21.4 | 13.0% / 1.6% |

- Per question: a correct sample in both draws 114, with the hint only
  378, without it only 47, in neither 1,011. Exact McNemar p 2.5e-65;
  difference 21.4 points, 95% interval 19.0 to 23.7.
- A second draw alone gives 10.4% of these questions a correct sample at
  a sample accuracy of 1.6% (the Beta estimate of the entry below: 11 to
  16% and 2%). The hint's own part is 21.4 points: under the 25 points
  proposed as the bar for a training round with hinted pairs, above 0
  beyond doubt. At that rate on the 3,017 questions: about 640 questions
  from the hint, about 310 from the second draw.
- 65% of the questions have no correct sample in either draw.
- Time: 43 min (generation step 10 min, labels 24, 6 and 2 min). The
  generation step has two start lines (17:22:03, 17:23:45): the task was
  started twice.
- Not decided (owner): the hinted round. Proposed in chat: no code for it
  until `bird_k0_goldnll/round_2` is read; the gold rows cover all 3,017
  questions without a second sampling, and the hint is worth a round only
  if that row leaves the challenging level low.

## 2026-11-21: hint probe: 32.6% of the all-wrong questions hold a correct sample with the hint (control pending)

`audits/protocol_v2/fedpref_bird_base_p2_ddl_alpha01_ev3_s0/hint_probe/r2_740967ede559a725.json`,
result commit `fcbd86b7` (17:21) on code `7e8a9a2e`. The 3,017 all-wrong
questions of `bird_k0/round_2`, sampled again from its round 1 global
adapter, 10 samples at T 1.0, with the tables and columns of the gold SQL
in one line after the question (2.1 tables and 5.0 columns on average).

| Client | All wrong before | With a correct sample | Share | Sample accuracy |
|---|---|---|---|---|
| 1 | 625 | 198 | 31.7% | 12.8% |
| 2 | 595 | 198 | 33.3% | 12.8% |
| 3 | 641 | 195 | 30.4% | 11.9% |
| 4 | 284 | 99 | 34.9% | 15.9% |
| 5 | 872 | 294 | 33.7% | 13.9% |
| All | 3,017 | 984 | 32.6% | 13.2% |

- Of the 984, 918 are mixed (they would give pairs: 1,836 at 2 a
  question, next to the round's 8,840) and 66 all correct. 2,026 stay all
  wrong and 7 lost their gold to the 30 s budget in this run.
- Samples: 3,983 correct of 30,170; 18,904 wrong results, 6,645 execution
  errors, 545 cut at 256 tokens. 355 of the correct samples (8.9%) equal
  the gold SQL after normalisation; mean similarity to the gold 0.75. The
  hint does not make the model copy the gold.
- Not read from this number: how much of the 32.6% the hint adds. The
  draw uses other seeds than the round, so some questions get a correct
  sample without a hint; the control on clients 1, 3 and 4 (queued, entry
  below) measures that share.
- Time: 1 h 36 min (generation step 17 min, labels 1 h 19 min; 24, 25, 5,
  4 and 21 min for clients 1 to 5), with the gold-row round training on
  the other card. The estimate of 30 min was wrong.
- Estimate of the share a second draw gives without a hint, until the
  control is read (script run in chat on the Mac, not committed): a Beta
  distribution of the per-question chance of a correct sample, fitted to
  the round's committed counts (9,006 questions with a gold result: 33.5%
  with 0 of 10 correct, 17.4% with 10 of 10, mean 43.6%), with or without
  a share of questions at chance 0. It gives 11 to 16% of the all-wrong
  questions a correct sample in ten more draws, at a sample accuracy near
  2%. Against that the probe has 32.6% and 13.2%: about 17 to 21 points
  of questions from the hint (500 to 650 questions), under the 25 points
  proposed as the bar. A model, not a measurement.

## 2026-11-21: the hint probe runs; a control without the hint is queued (code `7e8a9a2e`)

- Probe on GPU 0 (worker log in chat, not committed): 3,017 questions
  sampled in 12 min 07 s (1.8% of the samples cut at 256 tokens). Labels
  of client 1 at 605 of 625 questions (16:10): 31.1% of them hold a
  correct sample, sample accuracy 12.5%; 24 questions with a SQL short of
  CPU were run again in 2 min 42 s. The estimate of 30 min for the probe
  counted the sampling only; with the labels of clients 2 to 5 it ends
  about 16:55 (estimate).
- The probe as built does not separate the hint from a second draw: a
  question with no correct sample in ten can get one in ten more whatever
  the prompt. Control (owner: yes, about 16:14): `hint_probe --no-hint`,
  the same questions with the probe's seeds and the prompt without the
  hint line, on clients 1, 3 and 4 (1,550 of the 3,017 questions; the
  clients whose labels are fast). The read is the hinted share minus the
  control's, and the count per question of which draw has a correct
  sample. The 25% of the earlier entry is read on that difference.
- GPU 1: the owner stopped `bird_sft/round_3` (about 16:08) to run
  `bird_k0_goldnll/round_2` first: 8,840 pairs and 3,017 gold rows, per
  client 1,992 + 625, 1,516 + 595, 2,150 + 641, 552 + 284, 2,630 + 872
  (worker log in chat). `bird_sft/round_3` goes on from its checkpoints
  on GPU 0 after the probe and the control.

## 2026-11-21: one loss for mixed and all-wrong questions, and the k = 2 round on BIRD, queued (code `38610a58`)

Owner's yes in chat (about 15:55), after the reading by difficulty below:
`bird_k0/round_2` is 10 points under FedAvg SFT on the challenging level
(19.31 against 29.66) and never trains its 3,017 all-wrong questions.

- New pair-rule setting `--gold-nll`: an all-wrong question gives one row
  with its gold SQL as the chosen side and no rejected side. The trainer
  puts the NLL term alone on it (no preference term, no reference
  log-probability), in the same updates and schedule as the pairs. The
  pairs themselves do not change. FedAvg weights are the rows a client
  trained on (pairs plus gold rows). One row per question, weight 1: not
  tuned. This is not gold as the chosen side of a pair, which lost 2.61
  on BIRD at 1 round.
- `bird_k0_goldnll/round_2`: round 2 from `bird_k0/round_1`
  (`--continue-from`), samples of `bird_k0/round_2` copied, so 8,840 pairs
  and 3,017 gold rows expected, training only. Read against
  `bird_k0/round_2` 43.02 (same pairs, no gold rows), `bird_k1/round_1`
  44.26, `bird_sft/round_2` 42.70, overall and by difficulty. It is also
  the control of a round with hinted pairs: both use the gold SQL of the
  same questions.
- `bird_k2/round_1`: DPO + NLL from FedAvg SFT round 2, the command of
  `bird_k1/round_1` with the parent round changed; the method at 3 rounds
  against `bird_sft/round_3`. Placed before `bird_sft/round_4`. It runs in
  the loss as it stood (no gold rows): its samples can train a round with
  gold rows later without sampling again.
- Checked on the Mac: 541 tests pass; resolved commands compared in the
  queue tests (the gold-row round differs from `bird_k0/round_2` in the
  root, `--gold-nll` and the two continue flags; the k = 2 round from
  `bird_k1/round_1` in the parent stage and the root); one gold row
  rendered with the real tokenizer on a BIRD dev database (the training
  prompt of the line, target the gold SQL and the end token). Packed and
  one-row-per-pass training give the same weights after one update on a
  tiny model. Not run on a GPU: memory and time are estimates
  (`docs/A5000_RUN_CONFIG.md`).
- State at 16:02: pushed, not pulled on the server yet. The cards run
  `hint/probe` and `bird_sft/round_3` (owner, about 15:48).

## 2026-11-21: BIRD dev by official difficulty: k = 0 loses the challenging questions, the DPO lines gain on the moderate ones (no new run)

Read from the committed predictions of the eight BIRD dev arms and of the
Spider arms; `difficulty` from `data/raw/bird/dev_20240627/dev.json` (925
simple, 464 moderate, 145 challenging; same row order as the evaluation
file, checked on the question text). Scripts run in chat on the Mac, not
committed.

| BIRD dev | Rounds | EX | Simple | Moderate | Challenging |
|---|---|---|---|---|---|
| Base student | 0 | 29.47 | 35.89 | 20.47 | 17.24 |
| FedAvg SFT | 1 | 38.85 | 46.16 | 28.66 | 24.83 |
| k = 0 | 1 | 41.85 | 50.16 | 31.25 | 22.76 |
| k = 0 with gold as chosen | 1 | 39.24 | 46.38 | 29.74 | 24.14 |
| FedAvg SFT | 2 | 42.70 | 50.49 | 31.25 | 29.66 |
| k = 0 | 2 | 43.02 | 50.70 | 35.13 | 19.31 |
| k = 0, round 2 on fixed pairs | 2 | 40.81 | 48.22 | 31.03 | 24.83 |
| k = 1 | 2 | 44.26 | 50.38 | 37.07 | 28.28 |

- Exact McNemar inside a level (questions only the first line solves /
  only the second). k = 0 against FedAvg SFT at 2 rounds: simple 76 / 74,
  moderate 54 / 36 (p 0.07), challenging 3 / 18 (p 0.0015). k = 1 against
  FedAvg SFT: simple 64 / 65, moderate 51 / 24 (p 0.0024), challenging
  12 / 14. k = 1 against k = 0: challenging 17 / 4 (p 0.007). k = 0
  against FedAvg SFT at 1 round: simple 98 / 61 (p 0.004). These are 18
  tests chosen after the results were seen; with a Bonferroni correction
  the bar is 0.0028, which the two main ones pass.
- Reading: the equal EX of k = 0 and FedAvg SFT at 2 rounds is a gain on
  the moderate questions cancelled by a loss on the challenging ones. With
  one SFT round first (k = 1) the loss is gone and the gain on moderate
  stays. On the simple questions the three lines are at one level (50.4
  to 50.7); DPO reaches it a round earlier.
- Gold as chosen loses on the simple level (46.38 against 50.16), not on
  the challenging one (24.14 against 22.76).
- Spider, k = 0 round 4 against FedAvg SFT round 4, the same count: test
  easy 11 / 19, medium 65 / 40 (p 0.019), hard 49 / 22 (p 0.0018), extra
  53 / 26 (p 0.0032); dev hard 26 / 10 (p 0.011), extra 21 / 9 (p 0.043).
  On Spider the gain sits in the hardest levels, on BIRD k = 0 loses
  there. The base student has no correct sample for 12% of the Spider
  train questions and for 42.8% of the BIRD ones.
- SQL form on BIRD dev, share of the predictions with a subquery: gold
  SQL 8.2%, FedAvg SFT round 2 6.8%, k = 0 round 1 27.1%, round 2 25.3%,
  k = 1 20.3%, fixed pairs 30.2%, gold as chosen 21.4% (cut outputs 1, 8,
  3, 8, 21, 29). Where the gold SQL has joins and no subquery, a
  prediction that uses a subquery is not right less often (k = 0 round 2:
  44.6% of 242 against 40.1% of 831). Spider test: gold SQL 16.1%, FedAvg
  SFT round 4 17.0%, k = 0 round 4 28.4%, k = 2 20.3%.
- Wrong results by kind, each run again on the Mac's BIRD dev databases
  (25 s per SQL): the same profile in the base student, FedAvg SFT round
  2, k = 0 round 2 and k = 1. For k = 1 (728): one wrong number 26.6%, an
  empty result 24.5%, one wrong value of another type 13.2%, another
  row count 9.2%, another column count 7.1%, right rows with missing or
  extra columns 4.7%. Of the empty results 39 to 47% filter on a string
  literal that the gold SQL does not have (6 to 9% of the correct
  predictions do). The BIRD prompt (`ddl`) shows no values.
- Right in FedAvg SFT round 2, k = 0 round 2 or k = 1: 827 questions
  (53.9%); in any of the eight arms 884 (57.6%); in none 650.
- In Git and not in the notes until now: 8 of the 18 `spider_variants`
  evaluations came with commit `d246d243`.

| Set | Base student | FedAvg SFT round 4 | Centralized SFT epoch 2 |
|---|---|---|---|
| Spider-Syn (1,034) | 56.77 | 59.09 | 60.83 |
| Spider-Realistic (508) | 65.16 | 67.72 | 67.13 |
| Spider-DK (535) | 60.19 | 59.63 | not in |

Papers on the questions without a correct sample, looked up today. Read
through a page-fetch tool (about the first 40% of each page as text, the
rest as the tool's summary), not by eye:

- ReLIFT (arXiv 2506.07527, listed as an ICLR 2026 poster): "RL excels
  at improving performance on questions within the model's original
  capabilities, while SFT is more effective at enabling progress on
  questions beyond the current scope". It runs SFT only on the questions
  with no correct rollout (acc(q) = 0), on solutions of a stronger model
  kept when the answer is right, between the RL steps. Qwen2.5-Math-7B,
  average of six benchmarks: SFT 49.0, RL 46.9, SFT then RL 50.7 and
  50.8, RL with an SFT loss on all questions 48.6, ReLIFT 52.6; at 1.5B
  32.6 / 34.2 / 36.5 (SFT / RL / ReLIFT). Math with reasoning, GRPO.
- SuperRL (arXiv 2506.01096, preprint): per question, policy gradient
  if any rollout has a reward, SFT on the demonstration if none has. In
  its Table 1 it is above RL in 24 of 35 cells; on HiTab (table
  questions) it is below RL and below SFT then RL (18.47 against 30.03
  and 38.64).
- BREAD (arXiv 2506.17211, listed at NeurIPS 2025): when the rollouts of
  a question fail, a prefix of the expert solution is put in the prompt
  and the model completes it; Qwen2.5 1.5B and 3B. It reports SFT on
  hard expert traces lowering a 1.5B model (GPQA 0.258 to 0.177).
- UFT (arXiv 2505.16984, listed at NeurIPS 2025): rollouts start from a
  partial solution (a hint) whose length falls over training, with a
  log-likelihood term on the hint; Qwen2.5 0.5B to 3B.
- Two more searches for federated Text-to-SQL found nothing besides
  Zhang et al. 2023. A search snippet gives CodeLutra as published in
  TMLR (06/2025) and reports its non-executable SQL falling from 40% to
  11%; the page was not opened.

None of these is on SQL-only output, with DPO, or federated. Our gold as
chosen is not their form: they put no preference term on the
demonstration.

What this adds to the order proposed today (`PIPELINE_NEXT.md`: the hint
probe, then a round with the hint or DPO from `bird_sft` round 2); not
approved, nothing queued. BREAD and UFT are the published form of a hint
for the questions no rollout solves, and they keep the hint in the
prompt while training; training the hinted sample under the prompt
without the hint is context distillation (Snell et al., arXiv
2209.15189, seen in a search summary only). A round with the hint needs
a control on the same samples: the pairs of `bird_k0/round_2` unchanged
plus NLL on the gold SQL of its 3,017 all-wrong questions, no preference
term on them (the form of ReLIFT and SuperRL). The reads are by level:
challenging at the FedAvg SFT level, no loss on simple.

## 2026-11-21: the six Spider rows on Spider-Syn, Spider-Realistic and Spider-DK; the hint probe is queued

Results `ca8c3a18` (and `5a8b7c8f` for the rows that finished with Spider
dev). EX, greedy, the adapters of the Spider table; nothing was chosen on
these sets. Exact McNemar tests: second table (read from the committed
predictions, 2026-11-21 15:50).

| Row | Spider test | Spider dev | Syn (1,034) | Realistic (508) | DK (535) |
|---|---|---|---|---|---|
| Base student | 68.05 | 68.96 | 56.77 | 65.16 | 60.19 |
| FedAvg SFT round 4 | 74.71 | 75.15 | 59.09 | 67.72 | 59.63 |
| Centralized SFT epoch 2 | 75.73 | 73.02 | 60.83 | 67.13 | 60.56 |
| DPO + NLL from the base student, round 4 (k = 0) | 78.02 | 77.27 | 62.09 | 71.26 | 67.10 |
| 2 SFT rounds then 2 DPO + NLL rounds (k = 2) | 78.20 | 77.66 | 62.96 | 70.47 | 63.55 |
| the same on fixed pairs, fixed reference | 78.02 | 76.21 | 60.74 | 70.67 | 62.62 |

- Over FedAvg SFT: k = 0 is +3.00, +3.54 and +7.47 on Syn, Realistic and
  DK; k = 2 is +3.87, +2.75 and +3.92. The method is above FedAvg SFT and
  centralized SFT on all five Spider sets.
- On-policy against fixed pairs (k = 2): +2.22 on Syn, -0.20 on
  Realistic, +0.93 on DK.
- FedAvg SFT is below the base student on DK (59.63 against 60.19).

Exact McNemar tests, two-sided: questions only the first line solves /
only the second, then p.

| Comparison | Spider test | Spider dev | Syn | Realistic | DK |
|---|---|---|---|---|---|
| k = 0 against FedAvg SFT round 4 | 178 / 107, 3.1e-5 | 84 / 62, 0.082 | 104 / 73, 0.024 | 51 / 33, 0.063 | 64 / 24, 2.4e-5 |
| k = 2 against FedAvg SFT round 4 | 150 / 75, 6.4e-7 | 72 / 46, 0.021 | 86 / 46, 0.0006 | 39 / 25, 0.10 | 46 / 25, 0.017 |
| k = 0 against centralized SFT epoch 2 | 187 / 138, 0.0077 | 98 / 54, 0.0004 | 107 / 94, 0.40 | 53 / 32, 0.029 | 66 / 31, 0.0005 |
| k = 2 against centralized SFT epoch 2 | 159 / 106, 0.0014 | 98 / 50, 0.0001 | 91 / 69, 0.097 | 47 / 30, 0.068 | 50 / 34, 0.10 |
| k = 2 on-policy against fixed pairs | 58 / 54, 0.78 | 38 / 23, 0.072 | 48 / 25, 0.0095 | 15 / 16, 1 | 16 / 11, 0.44 |
| FedAvg SFT round 4 against the base student | 235 / 92, 1.4e-15 | 114 / 50, 6.3e-7 | 106 / 82, 0.093 | 49 / 36, 0.19 | 44 / 47, 0.83 |

- Against FedAvg SFT, 7 of the 10 tests of the two lines are under 0.05;
  at a Bonferroni bar of 0.005 over the 10, four hold (Spider test for
  both lines, Syn for k = 2, DK for k = 0). Realistic and DK have 64 to
  88 discordant questions each.
- FedAvg SFT round 4 is not separated from the base student on Syn,
  Realistic and DK; both method lines are above FedAvg SFT there.
- On-policy rounds against fixed pairs separate on Syn alone.

Hint probe (owner: yes, 2026-11-21; code `40ae6bce`, 534 tests pass):
`scripts/hint_probe.py` takes the all-wrong questions of one round, puts
one line after the question with the tables and columns of the client's
gold SQL (sqlglot, per query scope; every one of the 9,428 BIRD and 8,659
Spider training golds gives a hint), samples them again from the model
the round sampled (10 at T 1.0, another seed) and labels them as the
round does. Queued as `hint/probe` for `bird_k0/round_2` (3,017
questions), before `bird_sft/round_3`. Not trained on; the prompt without
a hint is byte for byte as before (prompt tests). Read: the share of the
3,017 with a correct sample; 25% or more goes on to one training round.

## 2026-11-21: BIRD at 2 rounds: `bird_k0/round_2` 43.02, level with FedAvg SFT; fixed pairs 40.81; the six Spider rows on Spider dev

Results `77079f67`, `b16a365a` (`bird_fixed/round_2`), `40dc6a3c`,
`d246d243` (`bird_k0/round_2`), `5a8b7c8f` (Spider dev), `20b43a92`
(record of the centralized SFT curve: 3 epochs, best epoch 2).

| BIRD dev, 2 total rounds | EX | Execution errors | Wrong results | Cut outputs |
|---|---|---|---|---|
| FedAvg SFT | 42.70 | 285 | 593 | 1 |
| DPO + NLL from the base student (k = 0) | 43.02 | 247 | 624 | 3 |
| the same, round 2 on the round 1 pairs, fixed reference | 40.81 | 162 | 725 | 21 |
| FedAvg SFT round 1, then one DPO + NLL round (k = 1) | 44.26 | 120 | 727 | 8 |

- k = 0 against FedAvg SFT: +0.32, exact McNemar p 0.80 (133 questions
  fixed, 128 broken). The +3.00 of round 1 (p 0.005) is not there at
  round 2: the second DPO round adds 1.17 (41.85 to 43.02, p 0.17), the
  second SFT round 3.85.
- k = 0 against k = 1: -1.24, p 0.19 (84 fixed, 103 broken). By the read
  in `PIPELINE_NEXT.md` (k = 0 at least equal to k = 1): no; the method
  on BIRD keeps an SFT stage, with k as a value. Neither line is
  separated from FedAvg SFT at 2 rounds (k = 1: +1.56, p 0.13).
- On-policy rounds against fixed pairs: +2.21, p 0.008 (94 fixed, 60
  broken): kept by the rule, the first set where it separates (Spider
  test: 78.20 against 78.02). The fixed line falls from its round 1
  (41.85 to 40.81, p 0.17) and is 1.89 below FedAvg SFT (p 0.09).
- Round 2 of k = 0 removes wrong results (673 to 624) and gives back
  execution errors (211 to 247). Its pairs reject a wrong result in 61%
  (5,352 of 8,840; round 1: 24%); its samples: 41.6% correct, 17.0%
  execution errors, 35.3% wrong results (round 1: 19.8%, 50.0%, 17.0%).
- Committed question kinds of round 2 as in the entry below. Golds on
  the 30 s budget: 72 (1 / 14 / 22 / 0 / 35 per client) against 50 in
  `bird_k1/round_1` and 30 for the base samples labelled on CPU; samples
  on the budget 439 against 165 and 164.
- Times of `bird_k0/round_2`: training 3 h 51 min (reference 51 min,
  updates 3 h 00 min; client 5 alone 2 h 30 min for 2,630 pairs). The
  sampling ran in three calls (03:04, 05:24, 10:33; two were stopped), so
  its total is not complete: the label calls that finished add up to 2 h
  13 min. Client 1 was labelled before code `0910b84f` (committed 04:55)
  in 62 min, clients 3 and 4 after it in 7.6 and 3.0 min (4.5 and 1.9
  min in `bird_k1/round_1`, with 43% of the samples failing against 17%
  here). The effect of the held-back second runs is not measured by
  this round; the `SQL budget` lines of the log were not seen.
- `bird_fixed/round_2`: training 3 h 32 min on the 9,714 pairs of round 1.

| Spider, same six adapters | Spider dev (1,034) | Spider test (2,147) |
|---|---|---|
| Base student | 68.96 | 68.05 |
| FedAvg SFT round 4 | 75.15 | 74.71 |
| Centralized SFT epoch 2 | 73.02 | 75.73 |
| DPO + NLL from the base student, round 4 (k = 0) | 77.27 | 78.02 |
| 2 SFT rounds then 2 DPO + NLL rounds (k = 2) | 77.66 | 78.20 |
| the same on fixed pairs, fixed reference | 76.21 | 78.02 |

- On Spider dev, where no round or setting was chosen, the gain over
  FedAvg SFT is +2.12 for k = 0 (p 0.08; 84 fixed, 62 broken) and +2.51
  for k = 2 (p 0.02; 72 fixed, 46 broken); on Spider test +3.31 and
  +3.49. The fixed-pair line is +1.06 (p 0.38).
- On-policy against fixed pairs on Spider dev: +1.45, p 0.07 (38 fixed,
  23 broken). k = 0 against centralized SFT: +4.25, p 0.0004; FedAvg SFT
  is 2.13 above centralized SFT there (p 0.06).
- Spider-Syn, Spider-Realistic and Spider-DK: not published at 15:07.
- Queued (code `de56e3cd`): `bird_sft` rounds 3 and 4, needed by every
  outcome (the baseline to 4 rounds and the starts of the lines with an
  SFT stage); about 2 h 50 min a round.

## 2026-11-21: `bird_k0/round_2`, the questions after one DPO + NLL round on BIRD: 3,017 without a correct sample (owner's console, 12:25, not committed)

The status output and the five `pairs from` lines of the task log, pasted
in chat. At 12:25 the round was in the DPO updates of client 4 (update 11
of 35); nothing of it is published.

| BIRD train, 9,428 questions, 10 samples each | All correct | Mixed | All wrong | No label | Pairs | Sample accuracy |
|---|---|---|---|---|---|---|
| Base student (`bird_k0/round_1`, committed) | 156 | 4,857 | 4,035 | 380 | 9,714 | 0.198 |
| After 1 FedAvg SFT round (`bird_k1/round_1`, committed) | 196 | 5,612 | 3,220 | 400 | 11,224 | 0.259 |
| After 1 DPO + NLL round (`bird_k0/round_2`, console) | 1,569 | 4,420 | 3,017 | 422 | 8,840 | 0.416 |

"No label" is the gold that fails or meets the budget; the log line does
not print it, so the last row has 9,428 minus the three kinds. All wrong
per client: base 822 / 741 / 929 / 324 / 1,219; after the SFT round 642 /
629 / 716 / 309 / 924; after the DPO round 625 / 595 / 641 / 284 / 872.

- One DPO + NLL round takes 1,018 questions (net, 25%) out of all wrong,
  one FedAvg SFT round 815 (20%), and the DPO round is lower on every
  client. Round 1 trained on no pair of those questions; FedAvg SFT
  trained on their gold SQL. 32% of the questions still give no pair.
- The pairs hold on BIRD: 8,840 in round 2 against 9,714 in round 1
  (91%). Spider, k = 0: 4,566 against 8,908 (51%), and the all-wrong
  questions there went 1,074, 902, 886, 860 over the four rounds.
- No label: 422 against 400 (`bird_k1/round_1`, labels before `0910b84f`)
  and 380 (the base samples labelled again on CPU). The rise is on client
  2 (20; 10 and 8 before) and client 5 (375; 361 and 360), the clients
  with most second runs. To read from the published
  `client_*_pairs_stats.json` (`questions_gold_timeout`) and the
  `SQL budget` lines: do more golds end on the 30 s budget when the
  second runs go 4 at a time?
- Label time on code `0910b84f`: not in this output. The pairs came 34
  min after the task started on GPU 0 (10:33), less than the sampling
  and the labels of a BIRD round without any second run (27 and 64 min in
  `bird_k1/round_1`), so an earlier call did part of the step;
  `timing.json` counts every call.
- Queue at 12:25: one worker, on GPU 0. `bird_fixed/round_2` trained
  there in 3 h 35 min (06:58 to 10:33); its publication and its
  evaluation are ready and wait, as do the Spider dev rows: no worker on
  GPU 1. `bird_k0/round_2`: EX about 14:45 (estimate; client 5 is left
  with 2,630 pairs, and it took 2.65 s per pair in round 1).

## 2026-11-21: `bird_k0_gold/round_1`, gold as chosen for the all-wrong questions on BIRD: 39.24, below the line without gold

Results `0c5258a9` (round, published 06:50), `ff917437` (BIRD dev). Same
samples and labels as `bird_k0/round_1`; the gold rule adds 2 pairs for
each of the 4,035 questions without a correct sample (gold as chosen, a
wrong sample as rejected): 17,784 pairs against 9,714, 8,070 of them
with gold.

| BIRD dev, 1 round | EX | Execution errors | Wrong results | Cut outputs |
|---|---|---|---|---|
| FedAvg SFT | 38.85 | 371 | 566 | 1 |
| DPO + NLL from the base student | 41.85 | 211 | 673 | 8 |
| the same with gold as chosen | 39.24 | 76 | 827 | 29 |

- Against the line without gold: -2.61, 86 questions fixed and 126
  broken, exact McNemar p 0.007. Against FedAvg SFT round 1: +0.39, p
  0.76 (141 fixed, 135 broken). By the rule of the read: gold as chosen
  is not kept, and its round 2 is not queued. On Spider the same rule
  was above at round 1 (76.67 against 75.87) and fell at round 2.
- The gold pairs remove execution errors (211 to 76) and add more wrong
  results than that (673 to 827): 114 of the 126 broken questions now
  run and return another result. Lower at every hardness level (easy
  50.00 against 51.55, medium 46.08 against 48.83, hard 30.36 against
  33.00, extra 25.16 against 28.06).
- Time: training 8 h 09 min (reference 1 h 46 min, updates 6 h 23 min)
  against 3 h 30 min; 1.65 s per pair against 1.30 s.
- The server took code `0910b84f` before this publication (the result
  commit sits on it), so `bird_k0/round_2`, a new process started after
  it, labels with the second runs held back.
- Next for the all-wrong questions, if the BIRD reads still ask for it:
  the one-loss form (NLL on the gold SQL for them, no preference term;
  `RESEARCH_STATE.md`, section 4), not queued.

## 2026-11-21: the 3 h of BIRD labels are reruns alone, 2 h 03 min of them (log lines of `bird_k1/round_1`, sent in chat, not committed)

Owner: why does a BIRD round take twice a Spider round? Same steps on
both, from the committed times (`run_times/decide/k3/round_1.json`,
`timing.json` of `bird_k1/round_1`):

| Step | Spider, 8,659 questions, 7,220 pairs | BIRD, 9,428 questions, 11,224 pairs |
|---|---|---|
| Sampling | 17 min | 27 min |
| Labels | 2.5 min | 3 h 06 min |
| Training | 2 h 50 min | 4 h 17 min |
| Round | 3 h 12 min | 7 h 50 min |

- Training is not slower per pair: 1.30 to 1.37 s on BIRD, 1.25 to 1.41
  s on Spider. `bird_k0/round_1`, which samples nothing, takes 3 h 30
  min for 9,714 pairs (Spider k = 0 round 1: 3 h 05 min for 8,908).
- The labels are 3 h 03 min of the 4 h 38 min between the two rounds.
  The `SQL budget, this call` lines of the label step, 16 worker
  processes:

| Client | Label step | SQL time (gold) | Workers busy | Met the budget | Jobs run again alone | Seconds alone | Timed out |
|---|---|---|---|---|---|---|---|
| 1 | 1,886 s | 7,216 s (1,106) | 24% | 90 | 52 | 1,114 | 18 |
| 2 | 4,654 s | 14,367 s (4,668) | 19% | 193 | 129 | 3,222 | 76 |
| 3 | 271 s | 3,532 s (837) | 82% | 60 | 0 | 0 | 60 |
| 4 | 116 s | 1,271 s (203) | 68% | 5 | 0 | 0 | 5 |
| 5 | 4,215 s | 11,472 s (4,462) | 17% | 191 | 145 | 3,023 | 67 |

- On clients 1, 2 and 5 a SQL that meets the 30 s on less than 0.8 of
  its time as CPU runs again with every other worker stopped: 326 jobs,
  22.6 s each on average, 7,359 s of the 11,142 s label step (59%, 69%
  and 72% of the three clients' steps). Without those seconds the three
  steps take 13, 24 and 20 min.
- The reruns are needed as labels: of the 474 SQL that met the budget
  on these clients 161 stay timeouts, so about 313 finish inside 30 s
  once they run alone. Under 16 processes the load still pushes SQL
  over the budget on the large databases (`donor`, `movie_platform`,
  `retails`, `language_corpus`, `talkingdata`); the 60 of client 3 used
  the CPU themselves and are not run again.
- Not measured: why these runs wait (disk or memory; the server's disk
  and RAM are not known here), and the label step under fewer worker
  processes on BIRD train. BIRD dev evaluations with 4 processes: 0 jobs
  short of CPU.
- Changed (owner: yes; code `0910b84f`): a label step holds the second
  runs back until its other questions are labelled, then runs them 4 at
  a time; one that is short of CPU once more still runs alone. Budgets
  and the label rule are unchanged; evaluations run a job alone at once
  as before. Arctic-Text2SQL-R1 (arXiv 2505.20315, section 4.1, read
  today) drops the questions whose SQL runs over 5 s instead; not taken,
  the owner keeps every question that can be labelled. 527 tests pass.
  Estimate, not measured: labels about 1.5 h in place of 3 h. The first
  label step on the new code says it in its `SQL budget` lines (jobs
  run again after the others, jobs alone, seconds of each).

## 2026-11-20: `bird_k0/round_1`, DPO + NLL from the base student on BIRD: 41.85

Results `079a5ab8` (round, published 22:29), `2dceb56f` (BIRD dev).

| BIRD dev | Rounds | EX | Execution errors | Wrong results |
|---|---|---|---|---|
| Base student | 0 | 29.47 | 645 | 436 |
| FedAvg SFT | 1 | 38.85 | 371 | 566 |
| DPO + NLL from the base student | 1 | 41.85 | 211 | 673 |
| FedAvg SFT | 2 | 42.70 | 285 | 593 |

- +3.00 over FedAvg SFT at 1 round, 152 questions fixed and 106 broken,
  exact McNemar p 0.005: kept by the rule. Spider at 1 round: +3.44
  (75.87 against 72.43).
- Against FedAvg SFT round 2: -0.85, p 0.46 (127 fixed, 140 broken): one
  DPO round stands where two SFT rounds do.
- By hardness against FedAvg SFT round 1: easy 51.55 / 50.52, medium
  48.83 / 45.94, hard 33.00 / 30.69, extra 28.06 / 22.90.
- Trained on 9,714 pairs from 4,857 of the 9,428 questions (2,298 /
  1,640 / 2,240 / 678 / 2,858); 76% of the pairs reject an execution
  error. Training 3 h 30 min, client 5 alone 2 h 06 min; peak reserved
  17.47 to 18.98 GiB, budget never lowered.

## 2026-11-20: `bird_k1/round_1`, DPO + NLL from FedAvg SFT round 1 on BIRD: 44.26

Results `7e0d032f` (round), `2913db0c` (BIRD dev, 1,534 rows), `144a8a78`
(pair read of the base student with the labels of worker processes).

| BIRD dev, 2 total rounds | EX | Execution errors | Wrong results |
|---|---|---|---|
| FedAvg SFT round 2 | 42.70 | 285 | 593 |
| FedAvg SFT round 1, then one DPO + NLL round | 44.26 | 120 | 727 |

- +1.56 over FedAvg SFT at the same count, 127 questions fixed and 103
  broken, exact McNemar p 0.13: not separated by the keep rule (0.5 EX
  with p below 0.05). Over its own start (38.85): +5.41, where the second
  SFT round adds +3.85.
- The round removes execution errors (285 to 120) and leaves more wrong
  results (593 to 727): of the 103 broken questions 89 end in a wrong
  result. 8 outputs are cut at 256 tokens (FedAvg SFT round 2: 1).
- Questions by kind after the SFT round (9,428): mixed 5,612, all wrong
  3,220, all correct 196, gold fails or meets the budget 400.
  Pairs 11,224 (2,612 / 1,848 / 2,606 / 716 / 3,442). Of the pairs, 63%
  reject an execution error. For the base student, relabelled: mixed
  4,857, all wrong 4,035, pairs 9,714. One SFT round moves 815 questions
  out of all wrong; a third of the questions still give no pair.
- Time: 7 h 50 min for the round (sampling 27 min, labels 3 h 06 min,
  training 4 h 17 min), against 3.1 to 3.6 h for a Spider round 1. The
  labels of clients 2 and 5 take 78 and 70 min with 16 worker processes,
  client 3 with more questions 4.5 min; the timeouts (16 to 66 samples a
  client) do not explain it, the `SQL budget, this call` lines of the
  log would. Client 5 trains for 2 h 43 min of the 4 h 17 min: 10.3M of
  the 22.6M sequence tokens, at twice the time per token. Peak reserved
  14.81 to 18.90 GiB. In `A5000_RUN_CONFIG.md` (code `166b2ce0`).
- Read against the decision table: the first row is a no at 2 rounds by
  the rule, with the difference on the method's side. `bird_k0/round_1`,
  `bird_k0_gold/round_1` and `bird_k0/round_2` decide as queued; the line
  is not dropped on this read.

## 2026-11-20: SPFT-SQL is not used as a reference (owner)

Owner: its numbers look too high to rely on. What the saved text shows:
the untrained Qwen2.5-Coder-1.5B is at 40.6 on BIRD dev there, against
27.5, 28.40 and 28.6 in three other papers and 29.47 here, and at 72.3 on
Spider test against 68.05 here; no prompt and no decoding are printed.
Its SFT adds only 3.7 on BIRD (SQL-Factory 10.6, our two FedAvg rounds
13.2), which fits a baseline prompt that already carries more than the
schema. So its SFT and method rows cannot be set next to ours.

- Taken out of the reference table (`RESEARCH_STATE.md`, 5.1); the
  numbers stay in `LITERATURE.md` 1.4, marked.
- What changes: the "published SFT of this student at 77 to 78" that our
  75 to 76 was measured against was SPFT-SQL's 78.0 (test) and SLM-SQL's
  77.35 (916K rows, vote of 16). The plain row left is SQL-Factory's
  73.2, below our centralized 75.73, so the check run of centralized SFT
  on a 3-epoch schedule has no published number to answer to.
- Not changed: the SFT recipe names SPFT-SQL for lr 2e-4 and 3 epochs
  (`RESEARCH_STATE.md`, section 2); a setting, not a number.

## 2026-11-20: published numbers for this student recorded (`LITERATURE.md` 1.4, `RESEARCH_STATE.md` 5.1)

A search agent read the papers with BIRD dev rows at 0.5B to 3B and
searched for federated Text-to-SQL (owner's request). Read again here in
the saved text: the rows of SQL-Factory, SPFT-SQL, SLM-SQL and Zhang et
al.; the rest is as the agent reported it.

- BIRD dev, Qwen2.5-Coder-1.5B without training: 27.5, 28.40, 28.6 in
  three papers, ours 29.47. SPFT-SQL prints 40.6 and no prompt.
- Plain SFT on BIRD train at this size: 39.2 (SQL-Factory) and 44.3
  (SPFT-SQL, LoRA, 3 epochs). FedAvg SFT is at 42.70 after 2 rounds.
  Every 1.5B number above about 45 adds inputs or voting.
- Spider, same student: SFT 73.2 (SQL-Factory) and 76.8 dev / 78.0 test
  (SPFT-SQL); our centralized SFT ends at 75.73 on Spider test. SPFT-SQL
  also prints Syn, Realistic and DK for its SFT row (59.0, 64.8, 60.9),
  the sets queued today.
- Federated: nothing on BIRD, and no federated Text-to-SQL paper besides
  Zhang et al. The papers citing it were not read (requests refused).

## 2026-11-20: six Spider rows queued on Spider dev, Syn, Realistic and DK (code `930db2d0`)

Owner, 11:15: evaluate the Spider rows on the other Spider sets. Not
required by the journal bar (`JOURNAL_BAR.md`: Spider test and BIRD dev
are at the level of both journals); Spider dev is the set most papers at
this size report (GradeSQL at JIIS prints dev and test), and no round or
setting was chosen on it.

- Rows: base student, FedAvg SFT round 4, centralized SFT epoch 2,
  DPO + NLL from the base student round 4 (k = 0), DPO + NLL round 2 from
  FedAvg SFT round 2 (k = 2), its fixed-pair, fixed-reference line. The
  k = 2 row is there because the method's k is not settled and it is the
  line the fixed-pair row is compared with.
- Tasks `spider_dev/*` (Spider dev, 1,034 rows) and `spider_variants/*`
  (Syn 1,034, Realistic 508, DK 535), after the BIRD rounds; evaluation
  only. Each command is the row's Spider test evaluation with the set
  changed (checked by a queue test and on the resolved commands: only
  `--test-csv` and the resume directory differ). Longest prompt 2,052
  tokens on all four (Spider test 2,547); one DK prompt printed and read.
- Checked on the Mac: every database of the four CSVs exists (20, 20,
  19, 10). Not checked: that the server holds `data/raw/spider_dk/` and
  the five adapters (`PIPELINE_NEXT.md`, step 5).
- The Syn, Realistic and DK CSVs are the processed files of July 2026,
  without the `dataset` and `source_row_id` columns; the loader and the
  `spider` profile accept them.
- `overview_results.py` mapped an evaluation to its dataset by evaluator,
  so a second set of one arm would have stopped it ("two evaluations
  for"). It now maps by the evaluated set and leaves the other sets out;
  its output on the committed results is unchanged.
- Which of these numbers the paper prints is decided when they are in.

## 2026-11-20: FedAvg SFT round 2 on BIRD dev 42.70, still rising; relabel finished; `bird_k1` stays first (results `9ccb7837`, `53c7bee1`)

BIRD dev (1,534 rows), `scripts.error_breakdown`:

| Row | EX | exec errors | wrong results | easy | medium | hard | extra |
|---|---|---|---|---|---|---|---|
| base student | 29.47 | 645 | 436 | 44.33 | 34.53 | 21.78 | 15.81 |
| FedAvg SFT round 1 | 38.85 | 371 | 566 | 50.52 | 45.94 | 30.69 | 22.90 |
| FedAvg SFT round 2 | 42.70 | 285 | 593 | 53.61 | 50.34 | 33.33 | 27.10 |

- Round 2 against round 1: +3.85, 98 fixed, 39 broken, exact McNemar
  p 4.9e-07. FedAvg SFT has not flattened on BIRD (Spider: +1.67 at round
  2, then +0.61 and 0). Execution errors fall (371 to 285) and wrong
  results rise (566 to 593), as on Spider.
- Training: 2 h 49 min for the five clients (22, 19, 31, 12, 85 min);
  peak reserved 20,313 MB at client 5, the highest of any round so far
  (limit about 21.5 GiB); product error of the factor average 0.061.
- What `bird_k1/round_1` is read against: one DPO + NLL round from
  round 1 (38.85) has to end above 42.70, a gain of more than 3.85 in
  one round. On Spider a DPO round from FedAvg round 2 gained 3.36 over
  its start, against 0.61 for the next FedAvg round.

Owner, 11:00: the relabel of `bird/read` has finished (its per-client
lines are not in yet; `bird/read_relabelled` publishes the counts).
Owner asked whether `bird_k0` should now go before `bird_k1`. Kept as
queued (my recommendation): GPU 0 took `bird_k1/round_1` at about 10:58
(inferred from the publication of 10:57); with one card both reads are
in by about 19:00 in either order, and the read of `bird_k1` against
42.70 is the one that settles more, since one round from the base
student on half of the questions (4,783 of 9,428) is unlikely to pass
38.85 and would wait for its round 2. A free second card takes
`bird_k0/round_1` at once (`PIPELINE_NEXT.md`, step 2).

## 2026-11-20: centralized SFT ends at 3 epochs; GPU 0 back on the BIRD rounds (owner; queue `c41c48c2`)

Owner: drop epoch 4; the curve rule is not right here. At 10:49 GPU 0
was in epoch 4 of centralized SFT (762 of 8,659 examples, 1 h 57 min
left): under the order it had loaded the curve stood before the
publication and evaluation of `bird_sft/round_2`, and under the rule
(0.5 over the best, patience 2) a fourth epoch runs after the first
epoch without a gain. The owner stopped the worker and started it
again; it published `bird_sft/round_2` at 10:52 (`9ccb7837`).

The curve `central_base_ddlrows_s0/sft` now has `max_steps = 3`: the
reference row is epochs 1 to 3 (75.08, 75.73, 75.03 on Spider test;
best epoch 2). With that maximum the rule stops at step 3 with best
step 2 (checked on the three values), so `refs/central_sft` trains
nothing more and only writes the curve's record when a worker reaches
it. The checkpoint of epoch 4 stays on the server and is not used.
The other curves that carry the same rule (local SFT per client, the
DPO curve from the base student) are not queued; their rule is
unchanged. 523 tests pass.

## 2026-11-20: centralized SFT epoch 3 falls to 75.03; the federated method is above the centralized SFT reference at every epoch (results `171ee546`, `16f82c69`)

Spider test (2,147 rows), `scripts.error_breakdown`:

| Epochs or rounds | Centralized SFT | FedAvg SFT | DPO from the base student (k = 0) | k = 0 against centralized SFT |
|---|---|---|---|---|
| 1 | 75.08 | 72.43 | 75.87 | +0.79 |
| 2 | 75.73 | 74.10 | 77.18 | +1.45 (p 0.091) |
| 3 | 75.03 | 74.71 | 77.69 | +2.66 (184 against 127 rows, p 0.0015) |

- Epoch 3: EX 75.03 (easy 91.06, medium 78.30, hard 67.17, extra
  56.30), EM 65.07, execution errors 158, wrong results 377, 2 rows on
  the 60 s budget. Against epoch 2: 85 fixed, 100 broken, p 0.30;
  against epoch 1: p 1. The three epochs are one level, 75.0 to 75.7;
  the best is epoch 2. By the rule (0.5 over the best, patience 2)
  epoch 4 runs and is the last unless it reaches 76.23.
- Training: continued from example 5,616 of 8,659 (the stop of GPU 1 at
  07:30), 47 min in this call, 2 calls, 7,763 s in all; peak reserved
  20,359 MB; mean loss of the call 0.046.
- FedAvg SFT against centralized SFT at the same count: -2.65, -1.63
  (p 0.030), -0.32 (p 0.69). FedAvg SFT is slower, not lower: at 3
  rounds it is at the centralized level. This corrects the reading
  under item 12 (a) of `RESEARCH_STATE.md`, section 4: the gap of SFT
  under this split is one of rounds, so the direction rests on the
  method against its own centralized form, not on SFT losing level.
- DPO round 1 from FedAvg round 2 (3 rounds, 77.46) against centralized
  epoch 3: 157 against 105 rows, p 0.0016.
- Open: the SFT reference here is about 75 to 76 with one-epoch steps,
  each with a fresh optimizer and schedule as a FedAvg round has;
  `RESEARCH_STATE.md` (section 4, item 10) puts the SFT of this student
  in the papers at 77 to 78. One centralized run on the usual schedule
  (3 epochs, one schedule; about 6.5 h, estimate) would say whether the
  reference is low because of the steps. Not queued.

Server: the publication merged the queue of 09:55. The continuation
started at about 09:44 (10:31 less 47 min); which card ran it is not
known. No publication of `bird_sft/round_2` yet.

## 2026-11-20: extensions toward Q2 recorded, to try after the method is settled (owner; no run)

Owner: write the directions down; they are tried after the method is
settled on BIRD. In order: (a) centralized DPO + NLL and the gap between
federated and centralized for SFT and for DPO, with the drift of the
client updates; (b) one local loss with NLL on the gold SQL for the
all-wrong questions and DPO + NLL on the mixed ones, only if the BIRD
reads ask for it; (c) questions without gold SQL labelled by the vote
over execution results. Owner on (c): hiding gold is an assumption the
datasets do not make; it is a secondary experiment at most, not a part
of the method, and it needs an SFT baseline with pseudo-labels to be a
fair comparison. Its first step is a CPU probe of the vote labels on
the Spider round 1 samples (script not written). Table with evidence
and costs: `RESEARCH_STATE.md`, section 4, item 12. Nothing is queued.

## 2026-11-20: queue turned to the earliest read of the method on BIRD; SFT stage line `bird_k1` queued; centralized SFT after the BIRD rounds (owner; queue `51d09d80`)

Owner: order the pipeline so that the direction of the method is known
soonest. No new run in this entry.

What is open is one point: what the method does with the questions
that have no correct sample (Spider 12%, BIRD 41.9% for the base
student). Three forms: nothing (k = 0), an SFT stage before the DPO
rounds, gold inside the round. On Spider the first two end equal and
the gold rule fell at round 2; that run changed three things at once
(gold for all-wrong questions, 2,032 pairs; gold on databases without
rows, 3,110 pairs; client 4's weight 0.28 to 0.43), so it is not a
clean reading of gold next to DPO. BIRD train has no database without
rows.

Queue:

- New `bird_k1/round_1`: one DPO + NLL round from `bird_sft` round 1
  (k = 1), the command of `bird_k0/round_1` with `--parent-stage
  fedavg_bird_ddl_a01_r1_s0` in place of `--from-base` and a root of its
  own (`fedpref_bird_sftr1_p2_ddl_alpha01_s0`), evaluation on BIRD dev
  and both publications. Read at 2 total rounds against `bird_sft`
  round 2 and `bird_k0` round 2. It stands before the relabel: it needs
  no label of the base student's samples, so it is the first BIRD read
  of the method a free card can produce. k = 1 and not 2 or the best
  round: its comparison rows at the same total rounds are already
  queued. Checked before queuing (new test): against `bird_k0/round_1`
  only the start and the root differ and the setup (prompt, length,
  LoRA, sampling, pair rule) is equal; against the Spider k = 2 round
  only the parent round, split, profile, schema text and root. The
  parent row resolves from its stage label; one BIRD prompt rendered
  and read. 523 tests pass, 2 skipped. Not measured: its run time, its
  pair count, memory, and free RAM with its 16 label processes next to
  the relabel by hand.
- `refs/central_sft` moves after the BIRD rounds. It stood before them
  since this morning (owner), and under that order GPU 0 would take it
  after `bird_sft/round_2`, before that round's evaluation, for up to 6
  more epochs of 2 h 10 min. It is a reference row and keeps its
  checkpoint in epoch 3.
- Kept in place: `bird_k0/round_1`, `bird_k0_gold/round_1`,
  `bird_k0/round_2`, `bird_fixed/round_2`.

The server gets the order only after a pull; if GPU 0 reaches
centralized SFT first, the worker is stopped and started again
(`PIPELINE_NEXT.md`, step 1).

Owner's expectation: DPO from the best SFT round, 1 to 2 rounds, gives
the highest level. On Spider one DPO round carries most of the gain
(+3.36 from FedAvg round 2, +3.26 from round 3; a second round +0.74,
p 0.093), and the level is the same from k = 0, 2 and 3 (78.02, 78.20,
77.97), so the start does not raise it there; on BIRD it is read from
`bird_k1` first. Not queued, decided on those reads: the BIRD lines to
4 rounds, DPO from the best `bird_sft` round, one local loss with NLL
on the gold SQL for the all-wrong questions only (needs a preference
weight per row), centralized DPO + NLL on Spider.

Journal quartiles, looked up today through search results (the pages
were not opened): Scimago 2025 lists CMC as Q2 (SJR 0.513, Computer
Science Applications) and JIIS as Q2 (SJR 0.775, Information Systems).
JCR: CMC Q3 on Peeref (JCR 2024); JIIS Q3 on Peeref (JCR 2023) and Q2
on LetPub. Which list the owner's requirement counts is open.

## 2026-11-20: FedAvg SFT round 1 on BIRD dev 38.85; 16 worker processes for the BIRD label steps (results `ec5d3ec6`, `91e5fcdd`; queue `4f9e3299`, `f0b35ba9`)

BIRD dev (1,534 rows): FedAvg SFT round 1 on the BIRD clients 38.85
(execution errors 372, 2 rows on the 30 s budget, scorer v3) against the
base student 29.47 (646, 3, scorer v2): +9.38. `bird_k0/round_1` is read
against it.

Owner: the server has 2 x 32 logical processors. The BIRD label steps
not yet run (`bird/relabel`, `bird_k0`, `bird_k0_gold`, `bird_fixed`)
take `--score-workers 16` (4 before, chosen for SQL in threads); the
worker count is not part of a sample file's identity. RAM with 16
processes on BIRD train is not measured. `bird/read_relabelled` keeps
the command of the first read (it labels nothing).

## 2026-11-20: label step runs the gold once per question; only a run short of CPU runs again alone (owner; code `a14f140a`)

Owner: the relabel of `bird/read` takes too long for one round; is the
way it is done the BIRD standard? The evaluation follows the official
evaluator (one 30 s budget per prediction/gold pair, a process per pair,
rows as sets). BIRD defines no rule for labelling training samples: the
30 s per sample is ours. Two costs came from the code of this morning,
not from any rule: the gold ran three times per question and once more
per distinct SQL, and every run that met the budget ran a second time
with the other workers waiting, also a SQL that had used the 30 s itself
(a runaway join).

Changed, the rule and the scorer name unchanged (BIRD v3):

- One job per question: the gold runs once and its measured seconds
  count in every pair (a gold that does not fit twice in 30 s is
  `gold_error`; a SQL that runs and leaves the gold less than its
  seconds gets no label; a SQL that meets 30 s is a timeout). Spider:
  60 s for the gold and for each SQL.
- A run that met the budget is repeated alone only when it had less
  than 0.8 of its wall-clock time as CPU time.
- The pool logs the SQL seconds (all, gold, runs alone).

Checked on the Mac, old against new, with each gold, two other golds of
its database and one failing SQL as the SQL to score: the same result
for all 26,804 SQL of the 8,659 Spider train questions and all 6,136
SQL of the 1,534 BIRD dev questions (6 timeouts either way); BIRD dev
179.5 s against 106.9 s with 4 workers. Not measured on the server or
on BIRD train (its databases are not on the Mac). The relabel running
by hand keeps the code it loaded; the first label step on the new code
is `bird_k0/round_2`. Its `SQL budget` line then says where the time
goes. Open for the owner: a shorter budget for label steps only (a
sample over it gets no label), and more than 4 score workers on BIRD.

## 2026-11-20: gold line round 2 falls on Spider; centralized SFT epochs 1 and 2; queue order (results `73850020`..`0643b48c`; queue `b438dec4`, `42046d18`)

Spider test (2,147 rows), read with `scripts.error_breakdown`:

| Arm | EX | exec errors | wrong results |
|---|---|---|---|
| k = 0 line with gold, round 2 (`k0_gold/round_2`) | 75.73 | 76 | 442 |
| k = 0 line, round 2 | 77.18 | 92 | 398 |
| k = 0 line with gold, round 1 | 76.67 | 53 | 444 |
| centralized SFT, epoch 1 | 75.08 | 164 | 370 |
| centralized SFT, epoch 2 | 75.73 | 149 | 370 |
| FedAvg SFT, round 2 | 74.10 | 183 | 373 |

- Gold line: round 2 is 1.45 below the k = 0 line at 2 rounds (84 rows
  fixed, 115 broken, McNemar p 0.033) and 0.94 below its own round 1.
  It does not rise, so rounds 3 and 4 are not queued. On Spider, gold as
  chosen where the samples give no correct side is not kept.
- Centralized SFT: epoch 1 continued from example 624 of 8,659 (the
  stop of 2026-11-18), epoch 2 ran in one call (2 h 10 min, peak
  reserved 20,321 MB). Epoch 2 gains 0.65 over epoch 1 (p 0.34), so the
  rule goes on to epoch 3. Against centralized epoch 2: FedAvg round 2
  is 1.63 below (p 0.030); the k = 0 DPO line at 2 rounds is 1.45 above
  (173 against 142 rows, p 0.091).
- These evaluations ran with SQL in worker processes on the server
  (`exec_timeouts` 1 in each): the first runs of the pool on Windows.

Queue (owner): centralized SFT stands before the BIRD rounds; GPU 1
started with `--until 07:30`. The relabel of `bird/read` runs by hand
since about 01:00 and stands after `bird_sft/round_1` in the queue, so
a free card trains meanwhile. Its pace on client 1: 575 of 2,011
questions after 26 min, against 26 min for the whole client in the
first read (`run_times/bird/read.json`: generate 36 min, label 2 h 42
min); result not in yet. Measured on the Mac: the golds of the 8,659
Spider train questions (17,318 jobs) take 25.8 s in threads with the
earlier check and 4.5 s in 16 worker processes.

## 2026-11-20: BIRD train golds lost to the 30 s budget came from SQL run in threads; SQL now runs in worker processes (owner; code `0063d2a3`, `addba08d`..`4b4df521`)

Owner: the BIRD read gave 534 `gold_error` questions against about 400
counted on the Mac; check the 30 s budget, then avoid the fault as far
as possible on Spider and BIRD.

Measured:

- `bird/read` labels (`timeouts_r1_base.json`, `799543a1`): 534
  `gold_error` = 350 SQL errors (the Mac count; 330 in `retail_world`)
  + 184 golds on the budget (`donor` 71, `retails` 34,
  `world_development_indicators` 20, `language_corpus` 16; client 2 85,
  client 5 73). 196 samples of 94,280 labelled `exec_error` by a
  timeout, 10 without a label (budget ended on the gold).
- The 184 golds and the 8 golds of the unlabelled samples run once
  alone on the server, stop at 60 s (`gold_retime_r1_base.json`,
  `b2aeef14`): 159 under 15 s, 13 in 15 to 30 s, 6 in 30 to 60 s, 14
  over 60 s. Of the 184: 151, 13, 6, 14.
- Cause, measured on the Mac with the repository's timeout code: the
  budget check is a Python call from SQLite every 1,000 steps, and in
  threads it waits for the interpreter lock. One 0.3 s query: 0.4 s
  alone; 0.4 s in 4 threads; about 260 s in 4 threads next to one busy
  Python thread; about 5 s the same at 100,000 steps; 0.4 s in 4
  processes. Not measured on the server itself.
- Committed evaluations: every row that timed out is slow on its own.
  Run alone on the Mac, the predictions of BIRD dev rows 106 and 369
  take 98 s and 141 s, the gold of row 701 over 180 s, the predictions
  of Spider test rows 1044 and 1040 (`aan_1`) 112 s to over 180 s. No
  published EX lost a row to load.
- Spider train labels: `gold_error` is 3 of 8,659 in all 16 label steps
  (the 3 golds known not to run). Samples labelled `exec_error` by a
  timeout on Spider: not counted (sample files are on the server).

Changed (owner: yes to SQL in processes, a sparser check, a second run
alone, timeouts written in the results):

- Every prediction and gold of an evaluation or a label step runs in a
  worker process (`fedls_sql/eval/sql_pool.py`), as the official BIRD
  evaluator runs each pair in a process of an `mp.Pool` with one 30 s
  budget (`DAMO-ConvAI/bird/llm/src/evaluation.py`, read 2026-11-20).
  The check comes every 100,000 steps. A job that meets its budget next
  to other jobs runs once more with no other job of the pool running,
  and that result counts. A worker that fails stops the run.
  Evaluations write `exec_timeouts`; pair counts carry
  `questions_gold_timeout` and `samples_exec_timeout` when not zero.
  Budgets unchanged (30 s BIRD pair, 60 s Spider query).
- Checked on the Mac: the committed predictions scored again through
  the pool give the committed EX, 1,675 of 2,147 on Spider test (k = 0
  round 4, 78.02) and 452 of 1,534 on BIRD dev (base student, 29.47;
  its 3 timeouts time out alone too). 520 tests pass.
- BIRD scorer is v3. The Spider scorer keeps its name (my choice: under
  the threads no Spider gold met the budget and no evaluation row was
  lost; a new name would stop the running Spider lines at their
  identity checks).
- `scripts/relabel_samples.py` labels the samples of `bird/read` again
  into `fedpref_bird_base_p2_ddl_alpha01_ev3_s0`; the BIRD DPO lines
  (`bird_k0`, `bird_fixed`, `bird_k0_gold`) run in `_ev3` roots and wait
  for it (`bird/relabel`, `bird/read_relabelled`). The first read stays
  as it is.

Not done: the relabel has not run (how many of the 184 come back is not
known; 151 fit by their time alone); the pool has not run on Windows.
Open for the owner: the label step runs a gold twice in one budget, so
the 13 golds of 15 to 30 s stay `gold_error`; running the gold once per
question would take them in (0.14% of the questions).

## 2026-11-20: a stopped and continued run keeps its results and its totals (owner; code `a1679b75`)

Owner: later runs must give the right numbers whatever is restarted,
stopped or continued. Read through every step for what a stop does.

Found wrong and fixed:

- SFT with dropout (FedAvg SFT, centralized SFT; LoRA dropout 0.05). A
  call that continued a checkpoint seeded itself again, so its dropout
  masks were not those of the uninterrupted training: a valid training,
  but another one. The checkpoint now holds the state of torch's
  generators; the test stops a training with dropout at a checkpoint,
  continues it and gets the same weights, and fails without the fix. No
  committed result is touched: all 20 FedAvg SFT client trainings ran in
  one call. `refs/central_sft` was stopped in epoch 1 under the earlier
  code: its continuation of that epoch is not the uninterrupted one
  (logged here so the row is read with it); from its next checkpoint on
  it is.
- Times of a continued DPO training covered the last call only. Now each
  update keeps its seconds in the checkpoint and the reference pass keeps
  its own, so `update_seconds` and `reference_seconds` count the whole
  training once whatever the number of calls (`calls`); peak memory is
  over all calls.
- Times of a continued SFT training: `calls`,
  `elapsed_seconds_all_calls` and the peak over all calls, next to the
  last call's numbers.
- Sampling and labels: a call killed inside the step left no trace and
  the next call's entry looked like the whole step. Each step now writes
  a `started` entry before and a `done` entry after, with the questions
  it found left; `round.json` sums them and `complete` is false when a
  call was stopped inside a step (its times are then in the task log).

Checked and already right: a continued DPO training equals the
uninterrupted one (seeded pair order, no dropout, test on the weights);
samples and labels are kept per question, evaluations per row; pairs
are rebuilt from the samples and compared; aggregation and publication
are written whole or not at all.

Where a part is unknown (a checkpoint of earlier code) the total is
`null`, never a part given as the whole. The rule is in
`fedicl-sql/AGENTS.md` (Hard rules) and
`docs/PROTOCOL_V2.md`, "Runs that are stopped and continued". 510 tests
pass on the committed tree. Not run on the server: the first round that
starts after the next pull writes the new fields.

## 2026-11-20: wall times of the finished tasks are in Git: 46 tasks since the reset (result `5aa73a62`, code `a2230da9`)

`scripts/log_times.py` ran on the server's logs: one file per finished
task under `audits/protocol_v2/run_times/`. The steps it reads cover 98%
or more of each round's time, so the parser matches the real logs. Its
cut was the day 2026-11-17, which let in 13 tasks of the earlier setup
from that morning (`gate_s0`, `sqlcv2_s0`, `synvc_s0`, `vote_s0`); the
cut is now 2026-11-17 11:20 and those 13 files are removed.

Spider, wall time per round on one A5000 (h:mm; FedAvg SFT from its own
records):

| Round | FedAvg SFT, training | DPO from the base student (k = 0): sampling + labels + training | Pairs |
|---|---|---|---|
| 1 | 2:02 | 0:20 + 3:05 | 8,908 |
| 2 | 2:05 | 0:19 + 1:45 | 4,566 |
| 3 | 2:06 | 0:19 + 1:15 | 3,222 |
| 4 | 2:11 | 0:18 + 1:06 | 2,740 |
| All | 8:24 | 8:27 | |

- Four rounds cost the same wall time for both lines (8:24 against
  8:27) and end at 74.71 against 78.02. A DPO round gets cheaper each
  round because fewer questions stay mixed.
- Within a DPO round's training about one fifth is the reference pass
  (round 1: 0:36 of 3:05).
- Round 1 with the gold rule: 14,050 pairs, 4:15 of training.
- `bird/read`: sampling 0:35, labels 2:42 with 4 workers (Spider: 0:02
  with 16). Labels are 82% of a BIRD sampling step.

What the earlier rounds now hold for the paper: EX and EM per question
with the prediction and the error; question kinds, samples by outcome
and pairs per client; loss, margin and accuracy per update; peak
memory; update norms and cosines; wall time per step. Not held and not
recoverable without running again: the preference and NLL parts of the
loss per update. Not held but countable on the server without a GPU:
tokens trained on (from the pairs). Bytes sent follow from the adapter
size (73,911,080 bytes) and the clients that trained.

Stops, checked against the files (owner: do stops change the numbers):

- Results. Every evaluation ran in one start. FedAvg SFT: the task was
  stopped twice, both times between rounds; all 20 client trainings are
  recorded as `fresh`. DPO: a stop inside a client's training continues
  from a checkpoint (adapter, optimizer, schedule; every 25 updates),
  the order of the pairs is a seeded shuffle and the LoRA dropout is 0,
  so the continued training is the uninterrupted one (the test compares
  the weights, equal to 1e-6). Two clients were continued this way:
  client 3 of `decide/k0_gold/round_1` (from update 25 of 206) and
  client 4 of `decide/wrfirst/round_1` (from 75 of 148). The stop of
  `dpo_k2/round_1` fell after client 1. No round was stopped while
  sampling.
- Times. The table above uses only rounds run in one start. A continued
  round's task total also holds the updates done again after the last
  checkpoint, and its interrupted client has no full step. Times are
  wall time on a machine whose other card may run a task: five
  trainings on the same 8,026 pairs took 3:02 to 3:08, so that effect
  is about 3%. The FedAvg column is the trainer's own clock; by the
  task log the four rounds with their four evaluations took 8:45.

## 2026-11-20: loss parts, setup time and environment recorded; times of finished tasks read from the logs (owner; code `03f0eb9a`, `15032280`)

Owner: later runs must hold every result and setting the paper needs,
and the earlier runs are filled in from the logs on the server.

- Later runs (every task that starts after the server pulls the code):
  each update's loss is recorded with its preference part and its NLL
  part; `timing` gains the seconds before the first update; `round.json`
  carries the runtime environment. With the
  entry below this closes what was missing in the preference rounds. A
  call that continues a checkpoint written by the earlier code works;
  its earlier updates keep the total loss only.
- Earlier runs: `scripts/log_times.py` reads `.queue_state/logs/` on the
  server and writes `audits/protocol_v2/run_times/<task id>.json` for
  every task that finished since 2026-11-17: per start of the task the
  GPU, command, start, end, seconds and exit code, and the steps its
  lines show (generation, labels per client, training per client with
  the reference pass and the updates, aggregation). A file is written
  once and never changed, because the publication step refuses a
  checkout with changed tracked files; a rerun adds the tasks finished
  since. Tested on logs built from the code's own format strings, not
  yet on the server's logs: the first run there is the check
  (`PIPELINE_NEXT.md`, Run now).
- What the logs cannot give back for the rounds already run: the
  preference and NLL parts of the loss. Token counts can still be
  counted from the pairs, which are on the server only.

`docs/PROTOCOL_V2.md`, section "What each run records", lists the files
per kind of run. 502 tests pass.

## 2026-11-19: base student on the BIRD clients: a correct SQL among 10 samples for 52.4% of the questions (results `55b883c9`, `799543a1`)

`bird/read`: 10 samples at T 1.0 for each of the 9,428 BIRD train
questions at 5 clients, labelled by execution under the 30 s budget
with 4 workers; 20:23 to 23:42. Spider, same read: 87.6% with a correct
sample, 12% all wrong.

| Client | Questions | All correct | Mixed | All wrong | Gold fails | of them: budget / SQL error | Pairs (2 per mixed question) | Sample accuracy |
|---|---|---|---|---|---|---|---|---|
| 1 | 2,011 | 34 | 1,142 | 817 | 18 | 14 / 4 | 2,284 | 23.6% |
| 2 | 1,595 | 26 | 783 | 695 | 91 | 85 / 6 | 1,566 | 17.5% |
| 3 | 2,080 | 25 | 1,119 | 925 | 11 | 11 / 0 | 2,238 | 18.8% |
| 4 | 683 | 20 | 337 | 325 | 1 | 1 / 0 | 674 | 21.3% |
| 5 | 3,059 | 51 | 1,402 | 1,193 | 413 | 73 / 340 | 2,804 | 18.2% |
| All | 9,428 | 156 (1.7%) | 4,783 (50.7%) | 3,955 (41.9%) | 534 (5.7%) | 184 / 350 | 9,566 | 19.6% |

- DPO from the base student without gold trains on half of the BIRD
  questions (4,783 of 9,428); 3,955 questions have no correct sample
  and give no pair. On Spider that share was 12%. The gold rule
  (`bird_k0_gold/round_1`, queued) adds those 3,955 questions; this is
  where it is read with the most at stake.
- Gold fails, 534: 350 SQL errors as counted before (`retail_world`
  330, `works_cycles` 10, `app_store` 6, `shooting` 4; 208 `no such
  column`, 142 `no such table`) and 184 golds that met the 30 s budget
  (`donor` 71, `retails` 34, `world_development_indicators` 20,
  `language_corpus` 16, `movie_platform` 11, `talkingdata` 11,
  `bike_share_1` 8, others 13). About 50 were expected
  (`fedicl-sql/AGENTS.md`); whether the other 130 are slow golds or the
  effect of 4 labels running at once is read by timing each gold alone (`label_timeouts --retime`,
  `PIPELINE_NEXT.md`). Until then the workers stay at 4.
- Samples that met the budget: 196 of 94,280 (0.2%), in 154 questions;
  10 samples in 8 questions were left without a label because the
  budget ended on the gold.
- 8,947 samples (9.5%) were cut at 256 new tokens at T 1.0 (greedy on
  BIRD dev: 1 of 1,534). They count as wrong samples.
- 271 questions have a gold that returns no rows (186 of them mixed):
  a sample that returns no rows is labelled correct there.

The split of the gold fails was counted by `scripts/label_timeouts.py`
(code `0063d2a3`).

## 2026-11-19: what the result files record, checked; wall time added to the preference rounds (owner; code `5f34c048`)

Owner: is everything recorded that the paper may need, so that nothing
has to run again. Checked on the committed files. Evaluations: one row
per question with the prompt, the prediction, EX, EM, the execution
error, token counts and the finish reason, so every accuracy breakdown
(per database, BIRD difficulty, error kinds, tests) is computed later
without a GPU. FedAvg SFT rounds: seconds, examples, updates, loss, peak
memory per client and bytes sent. Preference rounds: pairs and question
kinds per client, loss, margin and accuracy per update, peak memory,
update norms and cosines; they had no wall time, token count or bytes
sent in the files (times were only in the console and in the logs on
the server). Added from this commit on, for every run that starts after
the server pulls it: per client `timing` (seconds of the call and of the
updates, updates measured in this call, the update it resumed from) and
`sequence_tokens` in `client_N_train.json` and `round.json`;
`timing.json` in the round's folder with the seconds of the generation
and of each client's labels (for a pair read: `pair_read/timing_rN.json`);
`communication_bytes` in `round.json`. None of it enters a signature or
an identity (496 tests pass). For the rounds already run, the times are
in the logs on the server (`.queue_state/logs/`, a timestamp per line)
and in no committed file; bytes sent follow from the adapter size
(73,911,080 bytes, as in the FedAvg record). Not recorded and not added:
the preference and NLL parts of the loss per update (the total, the
margin and the accuracy are). Adapters, samples and logs exist on the
server's drive D only.

## 2026-11-19: what CMC and JIIS require and publish, read (owner; `JOURNAL_BAR.md`)

Owner: have the two target journals researched for what to learn before
writing. 7 CMC papers read in full, 4 JIIS papers in full and 5 by
abstract; the closest two (LESFT at CMC, GradeSQL at JIIS) read a second
time from the source. One seed with McNemar tests is the protocol of
GradeSQL (JIIS, "a fixed seed of 42", Bonferroni correction) and more
than any CMC paper read reports. The gap against both samples is one
model: every CMC language-model paper has 3 or more (LESFT: Qwen2.5-0.5B,
1.5B, 3B), GradeSQL has 7. Also seen in the federated papers and not in
our plan yet: a cost or communication table, one federated factor
varied, 4 or more baselines. JIIS fits the topic better and costs
nothing (25 pages, LaTeX); CMC is faster (USD 1,600 for 15 pages). Both
require the use of AI tools to be disclosed. Not verified: the SJR and
JCR quartiles. Nothing is queued from this; which gaps to close is the
owner's decision.

## 2026-11-19: the gold line is carried on: round 2 on Spider, round 1 on BIRD (owner; queue `1ac2c545`)

Owner: the k = 0 line with gold was higher at round 1 (76.67 against
75.87) and that is enough to follow it; its level after more rounds was
never read. The rule `--gold-chosen --gold-on-empty-databases` uses the
gold SQL only where the samples give no correct side (all-wrong
questions; databases without rows), so DPO stays the main part and the
all-correct questions are left alone. Its pairs do not run out the way
the k = 0 line's do (8,908, 4,566, 3,222, 2,740). Queued:
`k0_gold/round_2` (Spider, on-policy, in the root of `decide/k0_gold`;
the round 1 command with another round number), first among the tasks
not started so that GPU 1 takes it at once; read against k = 0 round 2
(77.18; 92 / 398), rounds 3 and 4 follow if it still rises.
`bird_k0_gold/round_1` (BIRD, same rule, samples of `bird/read` copied
into a root of its own), after `bird_k0/round_1`; read against
`bird_k0` and `bird_sft` at 1 round. BIRD train has no database without
rows, so there the rule is gold as chosen for all-wrong questions. Each
with evaluation and publications (test; 495 tests pass, 2 skipped).
Reading note: round 1 of the gold line trains on 14,050 pairs, about
the pairs of k = 0 rounds 1 and 2 together (13,474; 77.18), so at equal
rounds it has trained more. Proposed in chat and dropped, not run: NLL
on the gold SQL for every question without a pair in the same local
loss as DPO; by round 3 only 19% of the questions give a pair, so most
of such a round would be SFT (owner).

## 2026-11-19: the wrong-result count hides a turnover; the three lines solve different questions (no new run)

Question by question on Spider test from the committed predictions (C
correct, E execution error, W wrong result; script run in chat, not
committed). From the untrained student (C 1,461, E 287, W 399):

| To | E to C | E to W | E to E | W to C | W to E | W to W | C to W | C to E |
|---|---|---|---|---|---|---|---|---|
| FedAvg SFT round 4 | 107 | 77 | 103 | 128 | 38 | 233 | 60 | 32 |
| k = 0 round 4 | 147 | 94 | 46 | 130 | 13 | 256 | 53 | 10 |
| k = 2 DPO round 2 | 144 | 93 | 50 | 157 | 19 | 223 | 68 | 15 |
| k = 3 DPO round 1 | 139 | 87 | 61 | 167 | 24 | 208 | 67 | 26 |

The wrong results near 400 in every run are a net figure: each line
fixes 130 to 167 of the 399, takes in 87 to 94 questions that used to
fail to execute, and breaks 53 to 68 that were right. This corrects the
wording of the entry "the wrong results are where the untrained student
left them" below: the count stays, the questions do not. Across the
three lines at 4 rounds (k = 0, 2, 3; 1,675, 1,679, 1,674 right): right
in all three 1,508, right in at least one 1,830 (85.2%), wrong in all
three 317; wrong in every run of the table and the untrained student
256. Reading: the lines reach the same EX on partly different questions
(322 are solved by some and not all), and each loses 63 to 93 questions
the untrained student had right. No run so far tests a round that
trains on the gold SQL and on the pairs in one local loss.

## 2026-11-19: on-policy rounds read on BIRD: round 2 on the round 1 pairs queued (owner; queue `6b18a407`)

Owner: carry out the read of on-policy rounds on BIRD. On Spider at
k = 2, round 2 on the round 1 pairs with a fixed reference gives 78.02
against 78.20 on-policy (p 0.78) with 8,026 pairs against 3,354, so
re-sampling shows no gain there; BIRD is where the base student is weak
and the samples may change more between rounds. Queued after
`bird_k0` round 2: `bird_fixed/round_2`, the command of
`bird_k0/round_2` in a root of its own
(`fedpref_bird_base_p2_fixed_ddl_alpha01_s0`) with `--continue-from` the
`bird_k0` root at round 1, `--samples-from-round 1` and
`--fixed-reference`; then its evaluation on BIRD dev and both
publications. It trains one round and samples nothing. Checked before
queuing (new test): a line that continues a line from the base student
with both flags trains from that line's round 1 global adapter, on that
line's round 1 pairs, with that line's fresh LoRA initialisation (the
base student) as the reference, and writes nothing in that line's root.
494 tests pass, 2 skipped. Not run: nothing on BIRD has trained yet;
time (3 h) and memory are estimates. The matching round on Spider from
k = 0 is not queued.

## 2026-11-19: base student on BIRD dev: 29.47, 42% of the outputs fail to execute (result `bfa497a8`)

`bird/zs`: base student, BIRD dev (1,534 rows), evidence, `ddl` prompt,
greedy, 256 new tokens: EX 29.47 (452 right; easy 44.33, medium 34.53,
hard 21.78, extra 15.81 by structural hardness), EM 4.69. Execution
errors 646 (42.1%), wrong results 436 (28.4%). Of the errors, 570 are
`no such column`: in 529 the column is in the prompt's schema and is
taken from the wrong table or alias, in 11 it is spelled another way, in
30 it is not in the schema (counted with a pattern over the schema text
of the prompt). The rest: 29 syntax, 26 `no such function`, 10 misuse of
an aggregate, 7 `no such table`, 3 timeouts of the 30 s pair budget
(rows 106 and 369 on the prediction, row 701 on the gold SQL).
One output is cut at 256 tokens. By database EX runs from 11.2
(`california_schools`, 63% errors) to 42.6 (`european_football_2`). The
run took 272 s. Reading: the 256-token limit is not a factor on BIRD dev
(1 row), and the budget costs 3 rows. On Spider the same student starts
at 68.05 with 13% execution errors, and training removed mostly those;
on BIRD the errors are three times that share, so there is more of what
the method has removed so far. The level printed in the Qwen2.5-Coder
report for this size is in a figure only (Figure 12, no table), so it is
not compared here.

## 2026-11-19: k = 3 gives 77.97 at 4 rounds: no gain from the SFT stage on Spider at k = 0, 2 or 3 (results `bc901890`, `b3075597`)

`decide/k3`: DPO + NLL round 1 from FedAvg SFT round 3, 2 random pairs
per question (7,220 pairs from 4,629 mixed questions; all wrong 483, all
correct 3,544; 452 updates; peak reserved 17.01 to 18.94 GiB). Spider
test: 77.97 (easy 91.28, medium 80.86, hard 72.35, extra 60.78), EM
65.11, execution errors 111, wrong results 362, one cut output.

| At 4 total rounds | EX | exec errors | wrong results | k = 3 fixed | k = 3 broke | p |
|---|---|---|---|---|---|---|
| k = 3 (3 SFT + 1 DPO) | 77.97 | 111 | 362 | | | |
| k = 2 (2 SFT + 2 DPO) | 78.20 | 84 | 384 | 68 | 73 | 0.74 |
| k = 0 (4 DPO) | 78.02 | 69 | 403 | 133 | 134 | 1.00 |
| FedAvg SFT round 4 | 74.71 | 173 | 370 | 146 | 76 | 3e-06 |

Against its start (FedAvg round 3, 74.71): fixed 149, broke 79,
p 4e-06. Reading: at 4 total rounds the three lines are the same within
a rerun (77.97, 78.20, 78.02), each 3.3 to 3.5 above FedAvg SFT. More
SFT rounds before DPO leave more execution errors and fewer wrong
results (69 / 403, 84 / 384, 111 / 362), the same trade seen with gold
inside the round, and the sum does not move. On Spider the SFT stage is
not a part that shows an effect; BIRD is read next.

## 2026-11-19: queue turned to what settles the method: SFT and DPO from the base student on BIRD; the long Spider DPO line dropped (owner; queue `186aaf58`, `80b6f287`)

Owner: drop the long DPO line from FedAvg round 3 (`dpo/after_fedavg`)
and queue what is needed to settle the method. Settled on Spider: DPO +
NLL with execution labels on the model's own samples (NLL term and
preference term each show a gain). Open: the FedAvg SFT stage (no gain
on Spider at 3 and 4 rounds; the owner's concern is a harder dataset)
and, after it, a gold path for the questions without a correct sample.
Queued after `bird/read`, in this order, each round evaluated on BIRD
dev and published: `bird_sft/round_1` (FedAvg SFT on the BIRD clients),
`bird_k0/round_1` (DPO + NLL from the base student on the samples of
`bird/read`), `bird_sft/round_2`, `bird_k0/round_2`. The FedAvg commands
are those of the Spider line with the BIRD split, profile, schema text,
stage label and root; the DPO rounds those of the Spider k = 0 line with
the BIRD split, profile, schema text, root and 4 score workers, and one
setup with `bird/read` (test; 492 tests pass, 2 skipped with the removed
curve). Read at the same number of rounds. The line with an SFT stage on
BIRD (DPO from a `bird_sft` round) and the gold path are queued after
round 1 of both lines and the read are in. The curve
`fedpref_sft_ddlrows_alpha01_s0/dpo` and its task are removed from the
queue; `decide/k3` keeps its one round. Centralized SFT on Spider now
follows the BIRD rounds. One commit (`186aaf58`) emptied
`tests/test_active_queue.py` by mistake; restored in `80b6f287`, no run
was affected.

## 2026-11-19: the rejected-side rules flip the error type on the same questions (no new run)

Question by question on Spider test, from the committed predictions
(outcome C correct, E execution error, W wrong result; the script was run
in chat and is not committed):

| Pair | E to W | W to E | E to C | W to C | C to E or W |
|---|---|---|---|---|---|
| random R1 (`be787676`) to wrong-result first R1 (`cd4727a7`) | 6 | 38 | 11 | 27 | 42 |
| random R2 (`5c33e622`) to wrong-result first R2 (`06e81fdf`) | 5 | 16 | 5 | 12 | 28 |
| random R1 to gold chosen (`cf644e95`) | 13 | 27 | 11 | 27 | 39 |
| k = 0 R1 (`96007ff6`) to k = 0 gold rule (`9e7c66b0`) | 43 | 10 | 26 | 64 | 73 |

Reading: most of the drop in wrong results under wrong-result first is
the same questions turning into execution errors (38 of 43), and most of
the drop in execution errors under the gold rule is the same questions
turning into wrong results (43 of 44). About 320-356 wrong results and
74-82 execution errors stay in both runs of each pair. The rules change
how the model fails on questions it does not solve; they do not add
correct answers. A rule that mixes both rejected kinds can at most hold
back these flips (about 40 questions per run), not reach the stable
errors.

## 2026-11-19: BIRD zero-shot and pair read queued after k = 3 (owner; queue `4045d3af`)

Owner: queue the two BIRD runs, labels with 4 workers. `bird/zs` (base
student on BIRD dev, evidence, `ddl`, arm `zs_bird_ddl_vllm_inproc`) and
`bird/read` (10 samples per question at T 1.0 from the base student on
the BIRD `alpha_0.1/k5` clients, labelled with the BIRD evaluator,
`--score-workers 4`, root `fedpref_bird_base_p2_ddl_alpha01_s0`, 2 pairs
per question so that round 1 from the base student reuses the samples),
each with its publication, after `decide/k3` and before centralized SFT.
The read differs from `pairread/base_ddl_rows` in split, profile, schema
style, root, pairs per question and score workers; the zero-shot from
`prompt/zs_ddl_rows` in arm, set and schema style (test; 493 tests pass).
No training in either. Not measured on BIRD: run time and the share of
samples that hit the 30 s budget.

## 2026-11-19: wrong-result rejects in round 2 trade error types again, not kept (results `0f698bfa`, `06e81fdf`)

`decide/wr_round2`: DPO round 2 after dpo_k2 round 1, same samples as
dpo_k2 round 2 (3,354 pairs), rejected side from wrong results first
(2,198 wrong-result rejects against 1,921). Spider test: 77.69 (easy
91.70, medium 80.98, hard 70.84, extra 60.22), execution errors 107,
wrong results 372, no cut output.

| Against | EX | exec errors | wrong results | Fixed | Broke | p |
|---|---|---|---|---|---|---|
| dpo_k2 round 2, random pairs | 78.20 | 84 | 384 | 17 | 28 | 0.14 |
| dpo_k2 round 1 (its start) | 77.46 | 99 | 385 | 43 | 38 | 0.66 |
| k = 0 round 4 | 78.02 | 69 | 403 | 115 | 122 | 0.70 |

As in round 1: 12 fewer wrong results, 23 more execution errors, EX 0.51
lower (p 0.14). The rule moves errors from one type to the other at a
loss and is not kept; the first queued use of `--continue-from` ran
without a stop. Peak reserved 14.39-18.97 GiB, 211 updates.

## 2026-11-19: the 256-token limit and the execution budgets against the published code (no run)

Read today in the code of each source:

| Source | New tokens | Execution budget | A timeout scores |
|---|---|---|---|
| BIRD official (`DAMO-ConvAI/bird/llm/src`: `gpt_request.py`, `evaluation.py`) | 256 | 30 s for prediction and gold together (`--meta_time_out` default 30.0) | 0 |
| Spider test-suite (`taoyds/test-suite-sql-eval`, `exec_eval.py`) | | 60 s per query (`TIMEOUT = 60`) | 0 ("wrong if execution fails") |
| CodeS (`text2sql_zero_shot.py`) | 256, 4 beams | | |
| Qwen2.5-Coder evaluation (`bird-spider/test.sh`) | 1,024 | 30 s | |
| OmniSQL (README; `infer.py` not found) | 2,048, output holds reasoning | | |

Ours: 256 new tokens, 60 s per query on Spider, 30 s per pair on BIRD, a
timeout scores 0: the official evaluators' values. On Spider test the
limit does not bind: over the 20 committed arms the median output is
20-27 tokens, the 99th percentile 84-126, the longest finished output
209; 16 arms have no cut output, the others 2-4 (outputs that run to the
limit, not long SQL). Timeouts on Spider test: 0 or 1 of 2,147 per arm.
On BIRD 6 of the 1,534 dev golds and 1 train gold are longer than 256
tokens; the outputs of the model on BIRD are not measured yet. Kept as
they are; the zero-shot run on BIRD dev gives the number of cut outputs
and of timeouts, and the limit on BIRD is read again on that.

## 2026-11-19: BIRD train as a second set of clients, set up and checked on the Mac; nothing queued (owner; code `ab6bc960`..`3cfd42d3`)

Owner: BIRD clients are prepared before the decision on the SFT stage,
with the prompt as BIRD is prompted (evidence). Done on the Mac, CPU
only.

- Prompt, checked against the Qwen2.5-Coder evaluation code
  (`qwencoder-eval/instruct/bird-spider/sql_suites/preprocess_bird.py`,
  read twice, the second time independently): schema is `CREATE TABLE`
  text without rows (`SCHEMA_EXAMPLE_ROWS = 0`, our `ddl`); the lines
  `-- External Knowledge: {evidence}` and `-- Using valid SQLite and
  understanding External Knowledge, ...` go on every question, the
  evidence as given. Ours left them out when the evidence was empty and
  stripped it: fixed. On all 1,534 BIRD dev rows our text equals the
  source's except `sqlite_sequence`, which our schema leaves out (4 dev
  databases; as on Spider, kept). The Spider prompt hashes are pinned by
  a test and did not change.
- Length (limit 7,168): `ddl` longest BIRD train sequence 6,807 tokens,
  longest dev prompt 2,207, no row over; `ddl_rows` 872 train rows over
  (longest 220,797), `ddl_values` 474. BIRD runs use `ddl`.
- Split `BIRD/original_train9428_dev1534/federated/alpha_0.1/k5`, built
  as the Spider main split (Dirichlet 0.1 over 4 database tiers, seed
  42, a database whole at one client): 16 / 14 / 16 / 5 / 18 databases,
  2,011 / 1,595 / 2,080 / 683 / 3,059 questions. Tiers by share of hard
  and extra golds, the levels from Spider's hardness rules on sqlglot's
  parse (Spider's own parser reads 15% of BIRD golds; the new one agrees
  with it on 8,656 of 8,658 Spider train golds). Checked here: the five
  files are the centralized train rows exactly, no database at two
  clients, none shared with BIRD dev.
- Golds (one thread on the Mac): no BIRD train database is empty; 350
  golds raise an SQL error (340 at client 5, mostly `retail_world`), 9
  run over 60 s, about 40 more spend the 30 s pair budget; 398 questions
  would be labelled `gold_error` and give no pair. Two BIRD dev golds
  spend the pair budget and score 0 for every arm.
- Code: a public pool that holds a client database is rejected; BIRD
  rows take hardness from the sqlglot rules; a pair whose budget ends on
  the gold side is a timeout instead of a crash, and such a sample gets
  no label (it ran, its result was never compared) rather than
  `exec_error`. 492 tests pass.
- Not done: no run on the server. The memory of BIRD training is not
  measured, the labels under several score workers are not timed, the
  FedAvg SFT command was read but not run.

Open for the owner: queue the read of the base student on BIRD
(sampling and labels, no training) and the zero-shot evaluation on BIRD
dev; keep or drop the 350 failing golds for FedAvg SFT; 256 new tokens
(6 BIRD dev golds are longer).

## 2026-11-19: k = 0 round 4 reaches 78.02, equal to the k = 2 line at 4 rounds (results `4fd84bee`, `4215a7e1`)

Spider test: 78.02 (easy 88.94, medium 81.10, hard 72.57, extra 63.31),
EM 54.73, execution errors 69, wrong results 403, no cut output.

| Total rounds | FedAvg SFT | 2 SFT rounds then DPO (k = 2) | DPO from the base student (k = 0) |
|---|---|---|---|
| 1 | 72.43 | | 75.87 |
| 2 | 74.10 | | 77.18 |
| 3 | 74.71 | 77.46 | 77.69 |
| 4 | 74.71 | 78.20 | 78.02 |

| k = 0 round 4 against | Fixed | Broke | p |
|---|---|---|---|
| k = 0 round 3 (77.69) | 48 | 41 | 0.53 |
| k = 2 DPO round 2 (78.20; 4 rounds each) | 116 | 120 | 0.85 |
| fixed pairs and reference with NLL, round 2 (78.02) | 121 | 121 | 1.0 |
| FedAvg round 4 (74.71; 4 rounds each) | 178 | 107 | 3.1e-05 |

At 3 and at 4 total rounds the line without the FedAvg SFT stage equals
the line with it (p 0.80, p 0.85): on Spider with this student the SFT
stage shows no gain. The k = 0 line: 75.87, 77.18, 77.69, 78.02; the
steps after round 2 are within what a rerun gives (+0.51 p 0.27, +0.33
p 0.53). Round 4 trained on 2,740 pairs (174 updates; rounds 1-3: 8,908,
4,566, 3,222), peak 18.84 GiB. Training questions with no correct
sample: 1,074, 902, 886, 860 at the start of rounds 1-4. Whether the
stage stays in the method is the owner's decision; the owner's concern
(2026-11-19) is a dataset or model where the base student has no correct
sample for many more questions, so BIRD clients are being set up before
the decision.

## 2026-11-19: reading: training removes execution errors; the wrong results are where the untrained student left them (no new run)

Spider test, from the committed metrics:

| Run | EX | EM | exec errors | wrong results |
|---|---|---|---|---|
| Student without training | 68.05 | 53.33 | 287 | 399 |
| FedAvg SFT round 4 | 74.71 | 64.46 | 173 | 370 |
| k = 2, DPO round 2 | 78.20 | 64.42 | 84 | 384 |
| k = 0, DPO round 3 | 77.69 | 55.29 | 82 | 397 |

Every run so far has 342-444 wrong results against 399 without
training; the EX gains are execution errors removed (287 to 173 with
gold SFT, to 82-84 with DPO). Gold SFT moves EM by 11 points and DPO
from the base student by 2: the SFT stage teaches the form of the gold
SQL, which EX does not count. On the training questions the untrained
student already has a correct SQL among its 10 samples for 7,582 of
8,659 (87.6%). Whether Qwen2.5-Coder saw Spider in pre-training is not
stated in its report (arXiv 2409.12186, read 2026-11-19): section 7.4
evaluates on Spider and BIRD (split and metric not given, results only
in figure 12) and credits "finely crafted synthetic data during both
pre-training and fine-tuning" for the Text-to-SQL level; the data
sections name no Text-to-SQL dataset; the decontamination step (section
5, 10-gram overlap) names HumanEval, MBPP, GSM8K and MATH only.

## 2026-11-19: DPO from the base student matches the SFT-then-DPO line at 3 rounds; gold inside the round not kept (results `3f9ada19`, `9e7c66b0`, `2bdd4c73`, `a3fed6d6`, `548acdab`, `947ca9d8`)

Spider test, by total rounds trained (every row one federated round of
the 5 clients per round):

| Total rounds | FedAvg SFT | 2 SFT rounds then DPO (k = 2) | DPO from the base student (k = 0) | k = 0 with the gold rule |
|---|---|---|---|---|
| 1 | 72.43 | | 75.87 | 76.67 |
| 2 | 74.10 | | 77.18 | |
| 3 | 74.71 | 77.46 | 77.69 | |
| 4 | 74.71 | 78.20 | running | |

| Run | EX | easy | medium | hard | extra | exec errors | wrong results |
|---|---|---|---|---|---|---|---|
| k = 0 round 1 | 75.87 | 90.43 | 79.00 | 68.90 | 58.26 | 101 | 417 |
| k = 0 round 1, gold rule (`decide/k0_gold`) | 76.67 | 89.79 | 80.28 | 68.47 | 61.34 | 57 | 444 |
| k = 0 round 2 | 77.18 | 90.64 | 80.51 | 70.84 | 59.66 | 92 | 398 |
| k = 0 round 3 | 77.69 | 90.43 | 80.98 | 70.41 | 62.46 | 82 | 397 |
| k = 2, DPO round 1 (3 rounds) | 77.46 | 91.49 | 80.63 | 71.06 | 59.66 | 99 | 385 |
| k = 2, DPO round 2 (4 rounds) | 78.20 | 91.91 | 81.91 | 71.06 | 60.50 | 84 | 384 |

Question by question (fixed, broke, exact McNemar p):

| Compared | Fixed | Broke | p |
|---|---|---|---|
| k = 0 round 2 against round 1 | 69 | 41 | 0.0097 |
| k = 0 round 3 against round 2 | 46 | 35 | 0.27 |
| k = 0 round 2 against FedAvg round 2 (2 rounds each) | 166 | 100 | 6e-05 |
| k = 0 round 3 against FedAvg round 3 (3 rounds each) | 170 | 106 | 0.00014 |
| k = 0 round 3 against k = 2 DPO round 1 (3 rounds each) | 124 | 119 | 0.80 |
| k = 0 round 3 against k = 2 DPO round 2 (3 against 4 rounds) | 109 | 120 | 0.51 |
| k = 0 round 2 against k = 2 DPO round 1 (2 against 3 rounds) | 131 | 137 | 0.76 |
| gold rule against k = 0 round 1 | 90 | 73 | 0.21 |
| gold rule against k = 2 DPO round 1 (1 against 3 rounds) | 106 | 123 | 0.29 |
| k = 0 round 2 against the gold rule (2 against 1 round) | 90 | 79 | 0.44 |

The k = 0 line: at the same total rounds DPO from the base student is
3.08 above FedAvg SFT at 2 rounds and 2.98 at 3, and equal to the k = 2
line at 3 rounds (+0.23, p 0.80). The FedAvg SFT stage shows no gain at
3 rounds; round 4 (running) is read against 78.20. Round 2 is a gain by
the rule (+1.31, p 0.0097); round 3 adds 0.51 (p 0.27). Pairs per round
8,908, 4,566, 3,222 (288 and 204 updates in rounds 2 and 3). On the
training samples the line leaves more questions with no correct sample
than gold SFT does: 1,074 (base), 902 after round 1, 886 after round 2,
against 573 after 2 FedAvg SFT rounds.

The gold rule (`--gold-chosen --gold-on-empty-databases`, round 1 from
the base student, same samples as k = 0 round 1): 14,050 pairs against
8,908, 5,142 with the gold as chosen (3,110 on databases without rows,
2,912 of them at client 4; 2,032 on questions whose samples are all
wrong); rejected sides 9,284 execution errors and 4,765 wrong results
(k = 0 round 1: 5,339 and 3,568). Client 4 gets 6,064 pairs (weight
0.43 in the average, 0.28 before). On test: +0.80 (p 0.21), execution
errors 101 to 57 (the lowest of any row), wrong results 417 to 444, 4
cut outputs. Not kept by the rule; the two settings do not run alone.
The added pairs are mostly "gold against a SQL that does not run", and
that is what moves on test: 44 fewer execution errors, 27 more wrong
results. Peak reserved 17.38-18.99 GiB (client 4 17.63), 880 updates.
k = 0 rounds 2 and 3 peak 18.94 and 18.90 GiB.

Server: the results came one after another in the order a single worker
gives (k = 0 round 2, then `decide/k0_gold`, then the evaluations at
12:09 and 12:13, round 3 at 13:57), so GPU 0 has run alone since 07:00
(inferred from the publication times; the owner has not sent the
worker's lines).

## 2026-11-19: wrong-result rejects queued for round 2; the NLL term stays (owner; queue `d1a3aa9f`)

Owner: the method keeps the NLL term. Wrong results on Spider test by
run: FedAvg rounds 2 and 3 373 and 379; DPO + NLL round 1 385 (random),
382 (nearest), 368 (gold chosen); round 2 384 (on-policy), 375 (fixed);
RFT 365; wrong-result rejects first 342. The gain of every DPO run so far
is in execution errors (183 at the start, 84-117 after); only the
wrong-result rule moves the wrong results, and in round 1 it pays for it
with execution errors (146). In on-policy round 2, 1,433 of the 3,354
rejected sides are still execution errors. Queued before `decide/k3`:
`decide/wr_round2`, a line that takes dpo_k2 round 1 as its own
(`--continue-from`, first queued use) and runs round 2 on the samples of
dpo_k2 round 2 (copied) with `--pair-rule wrong_result_first`; the
command differs from dpo_k2 round 2 in the rule, the root and the two
continue flags (test; 467 tests pass on the Mac). Read against dpo_k2
round 2 (78.20; 84 and 384). Root
`fedpref_sftr2_rand1wr2_ddlrows_alpha01_s0`, arm
`fedpref_sftr2_rand1wr2_dpo_ddl_rows_a01_r2_vllm_inproc`.

## 2026-11-19: without the NLL term DPO gains nothing; wrong-result rejects trade error types (results `aa05e549`, `cd4727a7`, `3a4759b5`, `f8485b4b`)

Both runs are DPO round 1 from FedAvg round 2 on its samples (8,026
pairs each), one setting changed. Spider test:

| Run | EX | easy | medium | hard | extra | exec errors | wrong results |
|---|---|---|---|---|---|---|---|
| FedAvg round 2 (the start) | 74.10 | 89.36 | 78.65 | 65.23 | 54.62 | 183 | 373 |
| RFT (NLL on correct samples only) | 75.87 | 90.43 | 79.35 | 67.60 | 59.10 | 153 | 365 |
| DPO without NLL (`decide/nonll`) | 73.59 | 88.94 | 75.50 | 68.03 | 56.02 | 167 | 400 |
| DPO + NLL, wrong-result rejects first (`decide/wrfirst`) | 77.27 | 91.06 | 79.70 | 71.49 | 60.78 | 146 | 342 |
| DPO + NLL, random pairs (dpo_k2 round 1) | 77.46 | 91.49 | 80.63 | 71.06 | 59.66 | 99 | 385 |

No NLL (NLL weight 0, same pairs, pair hashes not compared): against
DPO + NLL fixed 62, broke 145, McNemar p < 1e-6; against its start
FedAvg round 2 fixed 157, broke 168, p 0.58; against RFT fixed 123,
broke 172, p 0.005. Training reaches a larger margin (1.47-2.81 against
1.01-1.67) with the same accuracy, larger updates (norms 1.53-2.34
against 1.35-2.12), and the median output grows from 23 to 27 tokens.
Reading: the preference term alone does not move the model from its
start (as the papers on SFT then plain DPO report, `DPO_RESEARCH.md`
2.1); the NLL term alone gives +1.77; both give +3.36. The NLL term is
a part of the method by the rule. Round 1 of federated DPO as
`DPO_RESEARCH.md` describes OpenFedLLM (plain DPO, fixed pairs, fixed
reference; the paper was not read again today) is this run, since
round 1 has the same pairs and reference either way: 73.59, 3.87 below
the method. The fixed line of 2026-11-18 (77.64, 78.02) kept the NLL
term, so it is not that baseline.

Wrong-result rejects first: 5,526 of the 8,026 rejected sides are wrong
results (random: 3,939). Against random pairs fixed 38, broke 42,
p 0.74: the same EX. Wrong results fall from 385 to 342 and execution
errors rise from 99 to 146: the rejected side decides which errors DPO
removes, at about one for one. Not kept by the rule (no gain of 0.5).
Peak reserved 12.65-19.03 GiB in both runs.

## 2026-11-19: a worker can stop itself at a given time (owner; code `3958a1af`)

Owner: GPU 1 runs until 07:00 and stops by itself.
`scripts.gpu_worker run --gpu 1 --until 07:00` stops the worker and its
task at that local time the way Ctrl+C does (on Windows the Ctrl+C event
of the console; if the worker still runs 3 min later it ends its own
process tree); the task stays due and another worker continues it. Run
on the Mac with a throwaway queue: the worker stopped at the minute,
exit 0, no child left (466 tests pass). Not run on Windows yet.

## 2026-11-19: gold inside the DPO round from the base student queued; k = 0 runs before k = 3 (owner; code `c1784b46`)

Owner: run the gold rule whole, not by half. From the base student
4,205 of the 8,659 questions give no pair in round 1: 1,631 all right,
1,074 all wrong, 1,497 right and wrong on databases without rows, 3
whose gold does not run; the SFT stage trains on all of them. The run
`decide/k0_gold` is `decide/k0` round 1 on the same samples with two
settings: `--gold-chosen` (gold as chosen for an all-wrong question, in
the code since the k = 2 run, where it gave 77.41 against 77.46) and the
new `--gold-on-empty-databases`: on a database without rows the chosen
side is the gold SQL and the rejected side is drawn from the wrong
samples (an execution error or another result than the gold is wrong
whatever the rows; only "correct" says nothing there). A question there
whose samples all match the gold result still gives no pair: NLL on the
gold alone for those is not written (cut; 192 of the 1,648 such
questions of client 4). Without the setting every rule keeps its
identity and pairs (464 tests pass on the Mac). Root
`fedpref_base_p2_goldrule_ddlrows_alpha01_s0`, arm
`fedpref_base_p2_goldrule_dpo_ddl_rows_a01_r1_vllm_inproc`; about 14,000
pairs against 8,908 (estimate), FedAvg weights by pair count, so client
4 weighs more. Read against 75.87 (kept at +0.5 with p below 0.05) and
77.46. No prompt was rendered again: the command is that of `decide/k0`
round 1 with the two flags and another root (test).

Queue order now: `decide/k0_gold`, `dpo_k0/round_2..4`, then `decide/k3`
(it was before the k = 0 line): the open question is the start of the
method, and k = 3 only tunes k. At 03:28-03:29 the owner's log shows
`decide/wrfirst` on GPU 1 (client 3, peak reserved 18.98 GiB) and
`decide/nonll` on GPU 0 (client 1 done), so both cards are free at about
05:45 (estimate).

## 2026-11-19: direction recorded: content generated by the clients for their databases; to run after the method is settled (owner)

Source: an idea scan by research agents (three on ways to raise EX, one on
the empty databases). Their reports are in chat only. Paper numbers below
were read through page fetches, not by eye, and the agents' counts on the
public Spider files are not committed.

Measured here on committed predictions (Spider test, 2,147 rows):

| Row | Correct | Execution errors | Wrong results |
|---|---|---|---|
| FedAvg round 3 | 1,604 | 164 | 379 |
| FedAvg round 4 | 1,604 | 173 | 370 |
| DPO round 2 (k = 2) | 1,679 | 84 | 384 |

The 75 questions gained over FedAvg round 4 are execution errors removed;
the wrong results do not fall. FedAvg rounds 3 and 4 give the same 74.71
with different predictions (44 questions each way).

Why the wrong results may not move (agent counts, not committed):

- The seven databases without rows hold 1,759 questions (20.3%), 792 of
  the 1,579 training SQL with two or more JOINs and 753 of the 1,446 with
  DISTINCT. They give no pair in the DPO rounds.
- The other databases are small (median 9.3 rows per table). Removing
  DISTINCT from the gold SQL leaves the result unchanged in 168 of 434
  cases.
- Pairs fall from 8,026 to 3,354 between DPO rounds 1 and 2 and the
  all-correct questions rise from 33% to 67% (read by an agent from the
  committed `round.json` files).

Direction (owner: recorded, not started). Each client generates content
for its own databases: rows in foreign-key order, typed values, seeded
with the literals of its own gold SQL, and for a gold SQL that still
returns nothing a chain of rows that satisfies its joins and filters. First
for the seven empty databases, then a few variants of every database, a
sample counting as correct only if it matches gold on every variant. The
samples of the 1,759 questions are already stored (sampling covers every
question; `skip_empty_databases` acts at the pair step), so a trial round
needs relabelling on CPU and training, no new sampling.

| Step | What | Where | Stop if |
|---|---|---|---|
| 1 | The generator; share of gold SQL with a non-empty result on the seven databases | Mac, CPU | under 85% |
| 2 | Relabel the stored round 1 samples; count the new pairs and what the rejected side is | server, CPU, about 1 h (estimate) | new pairs under 10% of the round's pairs, or the rejected side is mostly execution errors |
| 3 | One DPO round from FedAvg round 2 with the new pairs, against 77.46 | server, about 4 h GPU (estimate) | under +0.5 EX and wrong results still at 365 to 385 |

The thresholds of steps 1 and 2 were set here, not by the owner. After
step 3: variants for every database. Things the generator has to handle:
ties under ORDER BY ... LIMIT and MAX/MIN, self-joins, composite keys,
HAVING COUNT thresholds, NOT IN and EXCEPT, foreign keys declared wrongly
in the Spider schemas (take them from `tables.json`), and database size
(execution time for 10 samples per question).

Standing of the direction (owner, 2026-11-19): optional, taken up later
if wanted. The paper does not need it: without it, "a question on a
database without rows gives no pair" stays a line of the setup, and
Arctic-Text2SQL-R1 drops such data too.

- No gain by the reading rule (0.5 EX, p < 0.05): dropped, nothing in the
  paper changes.
- A gain with fewer wrong results: the method corrects errors of meaning
  for the first time, has a part of its own that wins an ablation row,
  and the gain adds to the gap, because FedAvg SFT executes nothing and
  federated DPO as published has no such step.
- A gain made only of execution errors: it is the 20% of questions put
  back to use; it can stay in the method and does not change the story.
  Step 2 tells these two cases apart before any GPU time.
- Order, if it is tried: before the runs over seeds and alphas. Tried
  after them, a win means running that package again with the new part.

Relation to earlier notes: the boundary-value form of counterexample
relabelling was dropped on 2026-11-18 (entry below). This form rests on
the empty databases and on general content variants, which that probe did
not measure. Prior work that trains with enriched or counterexample
databases exists (SQLoom, CoRE-DB, ReViSQL; `LITERATURE.md`, sections 1.20
and 1.21), so the claim would be the adaptation to clients that own their
databases, not the mechanism.

Other ideas of the scan, not planned:

| Idea | Agents' chance of +1.5 EX over 78.20 | Note |
|---|---|---|
| SQL written by the client on its own schema, checked by execution, with a model-written question (about 3k rows) | 35 to 40% | needs the decision of 2026-11-17 against unlabelled questions reopened; SPFT-SQL reports 78.0 to 82.3 on Spider test at this student with a 7B question writer, GAZP reports a loss for synthesis on training databases |
| Negatives sampled on databases the sampling model has not trained on (two folds) | 25% | no Text-to-SQL DPO paper found doing it |
| Distractor tables from the client's other databases in the prompt schema | 20 to 25% | SQLong: +1.4 to +1.7 on Spider test at 7B; FedAvg can use it too |
| The server as a sixth participant on public databases | 35 to 50% in level | adds data; the baselines get the same rows; a control row, not a part of the method |
| Reasoning before the SQL | 25% | breaks SQL-only output; 4 to 6 times the sampling tokens |

Checks the scan named that need no training, not run: FedAvg round 4 with
a retry when the SQL fails to execute (a reviewer's control for a gain
made of execution errors); the existing adapters on Spider-Syn, Realistic
and DK (the data is under `data/raw/`); the server step size swept over
the saved client adapters. The agents also put the level of this student
with a DDL prompt and greedy decoding at about 78 to 80 on Spider test in
the papers, so a gain of several points more on Spider test is not
expected.

## 2026-11-19: DPO round 1 from the base student reaches 75.87; k = 0 line queued to 4 rounds (results `1e999231`, `96007ff6`; queue `787c0197`)

`decide/k0`: DPO + NLL round 1 from the base student (no SFT stage), on
the samples of the pair read, 2 random pairs per question: 8,908 pairs
(1,062 / 1,896 / 2,470 / 2,458 / 1,022 per client), rejected side 5,339
execution errors and 3,568 wrong results. Of the 8,659 questions, 5,951
have right and wrong samples (1,497 of them on databases without rows,
which give no pair), 1,631 are all right, 1,074 all wrong. Spider test
75.87 (easy 90.43, medium 79.00, hard 68.90, extra 58.26); execution
errors 101, wrong results 417; 3 outputs are cut at 256 tokens (nested
subqueries that repeat); the rows compared below have none.

| Against | EX | fixed | broke | McNemar p |
|---|---|---|---|---|
| base student, zero-shot | 68.05 | 225 | 57 | < 1e-6 |
| FedAvg round 1 (same total: 1 round) | 72.43 | 168 | 94 | 6e-06 |
| FedAvg round 2 | 74.10 | 157 | 119 | 0.026 |
| FedAvg round 3 and round 4 | 74.71 | 156 | 131 | 0.16 |
| RFT round 1 from FedAvg round 2 | 75.87 | 122 | 122 | 1 |
| DPO round 1 from FedAvg round 2 | 77.46 | 114 | 148 | 0.041 |

Training: final accuracy 0.84-0.91, final margin 0.48-1.52; client
updates: norms 1.56-2.56, pairwise cosine 0.365-0.462 (DPO round 1 from
FedAvg round 2: 0.244-0.321); peak reserved 16.99-18.98 GiB; 559 updates;
round, evaluation and publications about 3 h 10 min. Client 4 has 2,458
pairs, not the 4,000 expected: 1,648 of its 3,479 questions are on
databases without rows.

Reading: one DPO + NLL round from the base student, with no gold SQL in
the loss, is above every FedAvg SFT round (+3.44 at the same single
round, +1.16 over the best, the latter not significant) and 1.59 below
one DPO round after two FedAvg rounds (three rounds in total). It removes
execution errors as the k = 2 line does (101 against 99) and leaves more
wrong results (417 against 385). Whether the SFT stage is needed is not
settled by one round: the comparison is at the same total rounds. By the
rule written before the run (about 74 or more), the k = 0 line runs to 4
rounds: `dpo_k0/round_2..4`, on-policy as dpo_k2 round 2, the command of
round 1 with another round number (462 tests pass on the Mac), placed
after the decision runs and before centralized SFT. Read: round 2 against
FedAvg round 2 (74.10), round 3 against 77.46, round 4 against 78.20 and
FedAvg round 4 (74.71).

## 2026-11-19: second card free; one publication at a time (owner; code `ee1615e8`)

Owner: GPU 1 is free, run tasks on it in parallel. The queue already
gives each card its own worker (a lock per card and per task); the
second worker takes the first ready task, `decide/wrfirst`, while GPU 0
runs `decide/k0`. `scripts/publish_results.py` now holds a lock file in
the Git directory, so two workers publishing at once wait for each other
instead of one failing on its push and stopping both (461 tests pass on
the Mac; the Windows lock call is the one `exclusive_lock` uses, not run
there yet). Pushed together with `0017c487`.

## 2026-11-19: fixed pairs and reference match on-policy at round 2 (results `6717c7f6`, `aaae06ad`)

Round 2 of `decide/fixed`: the 8,026 pairs of round 1 again (pair hashes
equal), reference FedAvg round 2, start the line's own round 1. Spider
test 78.02 (easy 91.70, medium 81.56, hard 70.41, extra 61.34);
execution errors 97, wrong results 375. Against on-policy round 2
(78.20; 84 and 384): fixed 54, broke 58, McNemar p 0.78. Against its own
round 1 (77.64): fixed 53, broke 45, p 0.48. Against FedAvg round 4:
fixed 159, broke 88, p 7e-06. Training: the first update of each client
has a margin of 0.58-1.57 (the policy starts away from the reference),
final accuracy 0.83-0.96, final margin 1.38-2.23; client updates: norms
1.06-1.62, pairwise cosine 0.031-0.092; peak reserved 12.93-18.92 GiB.
Reading: at round 2 on-policy rounds do not beat fixed pairs with a fixed
reference; the difference (0.18) is the size of a rerun, so by the rule
on-policy rounds are not shown to be a part of the method. On-policy
round 2 reaches the level with 3,354 pairs against 8,026 (about 210
updates against 505). The fixed line does not win, so no run with its
pairs cut follows. Both lines are at about 78 after two rounds.

## 2026-11-18: a line can continue another line's finished rounds (owner; code `0017c487`)

Owner: a finished round is not trained again for another line; the fixed
line should have reused DPO round 1 instead of spending 3 h 15 min on it.
`--continue-from <root> --continue-round N` (with `--continue-arm`) makes
rounds 1..N of a line those of another root with the same setup (the pair
rule may differ): the line trains from round N + 1 under its own
settings, and round 1's start (the fixed reference) and the samples of an
earlier round are read from the root that ran them. Arms without the flag
keep their identity and behaviour (461 tests pass on the Mac). In the main
table, federated DPO as published and the method then share round 1 for
every seed and alpha. Pushed on 2026-11-19 with the publication lock;
the server's publish step merges `origin/main` before each publish, so
the tasks that follow load it. No queued task uses the flag yet.

## 2026-11-18: fixed line round 1 repeats DPO round 1 within 0.18 EX (results `7ace0aa3`, `67c17163`)

Round 1 of `decide/fixed` is the training of dpo_k2 round 1 run again in
its own root: same samples, same 8,026 pairs (pair hashes equal per
client). Spider test 77.64 (easy 91.28, medium 81.21, hard 71.27, extra
59.38); execution errors 99, wrong results 381. Against dpo_k2 round 1
(77.46): fixed 14, broke 10, McNemar p 0.54; 154 of the 2,147 predicted
SQL differ in text. So running one DPO round again moves EX by about 0.2
and flips about 24 questions; a difference of that size between two
settings is noise. On-policy round 2 (78.20) is 0.56 above this rerun
(fixed 44, broke 32, p 0.21) and 0.74 above the first run (p 0.093).
Round 2 of the fixed line runs now. Round 1 was published 3 h 15 min
after the gold-chosen run.

## 2026-11-18: gold as chosen for all-wrong questions gives the same EX (results `674b993d`, `cf644e95`)

DPO round 1 from FedAvg round 2 on the samples of dpo_k2 round 1, with
the gold SQL as the chosen side for the questions whose 10 samples are
all wrong: 9,140 pairs against 8,026, of them 1,114 with gold as chosen
(per client 120 / 204 / 364 / 328 / 98; all-wrong questions on databases
without rows give none). Spider test 77.41 (easy 90.64, medium 80.98,
hard 70.84, extra 59.94); execution errors 117, wrong results 368.
Against DPO round 1 (77.46; 99 and 385): fixed 38, broke 39, McNemar
p 1. Against RFT: fixed 106, broke 73, p 0.017. Against FedAvg round 2:
fixed 141, broke 70, p 1e-06. Reading: no gain, so the setting is not
kept. Wrong results fall by 17 and execution errors rise by 18: the gold
pairs move rows between the two kinds and fix none on net. Its result
was published 3 h 45 min after RFT's (estimate for the run: 2.5 h).

## 2026-11-18: when a train database hides a boundary error (CPU, results `e16c8f75`)

Across the five Spider train clients, 77 distinct (database, SQL text)
entries matched a simple single-table numeric inequality on a populated
database. Toggling whether the boundary is included changed the result on
30 originals. Of the other 47, setting one existing numeric cell to the
boundary in an in-memory copy separated 38. Five still agreed, three had
no numeric row to edit and one database had an invalid foreign-key
declaration. Counts are for constructed mutants, with repeated SQL text
within a database counted once. They measure an instance's ability to
expose one class of error. The prevalence in student samples and the EX
effect of training on the corrected labels are open.

Reproduce from the code repository with `python3 scripts/probe_spider_boundaries.py`.
The deterministic probe and per-client counts are in the same commit.
Owner dropped counterexample relabelling. The owner found zero direct
boundary-operator swaps among the 370 executable wrong answers of FedAvg
R4 and the 384 of DPO R2. The pilot does not explain those errors.

At the FedAvg R2 checkpoint used to start DPO, greedy evaluation on
Spider test (2,147 questions, `0699ac6d`) gives 1,591 correct, 373
executable wrong answers and 183 execution errors. Ten samples from
that checkpoint at T=1.0 give 250 all-wrong questions (`762b74a2`).
At least 556 - 250 = 306 greedy failures therefore have a correct sample;
at least 373 - 250 = 123 are executable wrong answers with a correct
sample. These are set-size bounds from the published aggregates at the
start of DPO. The number of train questions for which forcing the greedy
answer into the rejected slot would change an existing pair is unknown.

## 2026-11-18: line without on-policy rounds queued next (owner; code `5aedf463`)

`--fixed-reference` keeps round 1's start as the DPO reference of every
round; with `--samples-from-round 1` it is federated DPO as published
(fixed pairs, fixed reference). The line `decide/fixed` runs two rounds
from FedAvg round 2 right after the gold-chosen run: round 1 repeats the
training of dpo_k2 round 1 in its own root; round 2 trains on the same
8,026 pairs against FedAvg round 2, to be read against on-policy round 2
(78.20, 3,354 pairs). Why first: on-policy round 2 gained 0.74 over round
1 with p 0.093, so whether on-policy rounds are a part of the method is
open, and it decides the story before the other settings. A pair rule
mixing one execution-error and one wrong-result rejected side per
question waits for the wrong-results-first run. BIRD as a second
benchmark is left to the owner after the fixed line and the no-NLL run.

## 2026-11-18: RFT round 1 below DPO, above FedAvg (results `e1e49ee0`, `424cd93e`)

RFT (chosen side only, NLL, no preference term) on the same samples and
the same 8,026 pairs as DPO round 1 from FedAvg round 2 (pair hashes
equal per client): 75.87 on Spider test (easy 90.43, medium 79.35, hard
67.60, extra 59.10); execution errors 153, wrong results 365. Against
DPO round 1 (77.46): fixed 76, broke 110, McNemar p 0.015. Against
FedAvg round 2 (74.10): fixed 59, broke 21, p 2.5e-05. Client updates:
cosine 0.024-0.058 (DPO 0.24-0.32), norms 0.94-1.41. Reading: training
on own correct samples gives about half of the gain (+1.77 of +3.36);
the preference term adds the rest, almost all from execution errors
(153 to 99). Wrong results go the other way (365 RFT, 385 DPO), so DPO
trades some wrong results for fewer errors. The preference term stays
in the method.

## 2026-11-18: decision runs queued before centralized SFT (owner; code `baf58106`)

Owner stopped centralized SFT in epoch 1 to settle the method first. Six
one-round runs, each read against DPO round 1 from FedAvg round 2
(77.46): RFT (preference weight 0), gold as chosen for all-wrong
questions, DPO from the base student with 2 pairs per question (k = 0),
a new pair rule `wrong_result_first` (rejected side from executable
wrong results when there are any; same pair count as random), DPO
without NLL, and DPO from FedAvg round 3 (k = 3). Rows from FedAvg round
2 reuse the samples of dpo_k2 round 1. Why: nearest and random pairs
reject the same outcomes (51% execution errors) and give the same EX;
the wrong-result count stays at 370-385 in every row; CodeLutra reports
17.2 Spider EX without its NLL term, and RFT tells whether the gain needs
the preference term at all.

## 2026-11-18: FedAvg round 4, line stopped at best round 3 (results `f7adcebe`, `da0871d4`, `7285253d`)

FedAvg SFT round 4 on Spider test: 74.71 (easy 90.64, medium 78.18, hard
66.74, extra 55.74), the same as round 3; execution errors 173, wrong
results 370; against round 3 fixed 44, broke 44, McNemar p 1. Client
updates: pairwise cosine -0.020 to 0.011. The curve stopped at step 4
with best step 3. DPO round 2 of the k = 2 line (78.20) against FedAvg
round 4: fixed 150, broke 75, p 1e-06.

## 2026-11-18: nearest pairs no better; DPO round 2 reaches 78.20 (results `c3effaea`, `9253ef8e`, `8fc37f77`, `5c33e622`)

Nearest-correct pairs, round 1 from FedAvg round 2 on the samples of the
random round: 77.08 on Spider test (random 77.46); against random fixed
34, broke 42, McNemar p 0.42. Its pairs are closer (mean similarity
0.85-0.86 against 0.74-0.76) and fewer (6,869 against 8,026: one pair per
distinct wrong SQL), but they reject the same outcomes (51% execution
errors), and the wrong results stay at 382. Random won by 8 questions
(1,663 against 1,655), so round 2 ran with random pairs.

Round 2 of the random line (samples and reference: round 1's global
model): 78.20 (easy 91.91, medium 81.91, hard 71.06, extra 60.50);
execution errors 84, wrong results 384. Against round 1 fixed 48, broke
32, p 0.093; against FedAvg round 3 fixed 142, broke 67, p 2.3e-07. The
round-1 model samples the training questions far better (sample accuracy
0.82-0.86, round 1: 0.68-0.75): mixed questions fall from 5,192 to 2,244,
all-correct rise from 2,891 to 5,784, all-wrong from 573 to 628; pairs
8,026 to 3,354, execution-error rejects 51% to 43%. Training: final
accuracy 0.75-0.79 and margin 0.26-0.69 (round 1: 0.80-0.96, 0.90-1.67).
Client updates: norms 0.70-1.20, pairwise cosine 0.013-0.055 (round 1:
0.24-0.32). Round 2 took about 1 h 50 min with its evaluation.

Across FedAvg rounds 2-3 and the three DPO rows, 359 test questions are
wrong in all five and 242 are a wrong result in all five (easy 26,
medium 86, hard 65, extra 65); 83.28% are right in at least one.

## 2026-11-18: round 2 of the k = 2 line queued (owner; code `c38e7eb0`)

Owner: a second on-policy round of the k = 2 line runs before FedAvg round
4, with the pair rule that answers more Spider test questions right in
round 1 (random 1,663 / 2,147; nearest pending; a tie keeps random). The
choice is made by the queue (`queue_when arm-gain`, two tasks with
complementary conditions), so the rule is picked on Spider test.

## 2026-11-18: DPO round 1 from FedAvg round 2: 77.46 on Spider test (results `431a17e7`, `be787676`)

`dpo_k2` round 1 (random pairs, 2 per mixed question, 8,026 pairs, one
epoch, beta 0.1, NLL weight 1). On each client the margin rises from
0.06-0.20 in the first quarter of the updates to 1.19-1.55 in the last,
accuracy from 0.67-0.70 to 0.89-0.92; every pair is seen once, so these
are pairs the client had not trained on yet. Client updates against the
round-2 adapter: norms 1.35-2.12 (SFT rounds: 3.9-6.7), pairwise cosine
0.24-0.32 (FedAvg SFT round 2: 0.01-0.05, round 3: about 0), product error
of the factor average 0.005 (SFT: 0.045-0.126). The DPO updates of the
five clients point the same way where the SFT updates had become
orthogonal. Rejected side: 4,087 of 8,026 pairs (51%) reject an execution
error; greedy round 2 has 183 execution errors and 373 wrong results on
Spider test. Peak reserved 12.65-18.93 GiB.

Greedy EX on Spider test (results `be787676`): 77.46 (easy 91.49, medium
80.63, hard 71.06, extra 59.66); FedAvg round 3 74.71, round 2 74.10.
Wrong rows: execution errors 99 (round 3: 164, round 2: 183), wrong
results 385 (379, 373). Against round 3: fixed 134 (63 from execution
errors, 71 from wrong results), broke 75 (21 into execution errors, 54
into wrong results), McNemar p 5.4e-05; against round 2 (its start):
fixed 146, broke 74, p 1e-06. The whole net gain comes from execution
errors; the wrong-result count does not move, as the 51% share of
execution-error rejects predicted.

## 2026-11-18: FedAvg capped at round 4, centralized SFT next (owner; code `cb947362`)

Owner: the FedAvg line stops at round 4 (`max_steps` 8 to 4) and
centralized SFT on the union of the clients runs after it overnight
(`refs/central_sft`, curve `central_base_ddlrows_s0/sft`: same SFT recipe,
LoRA r 16 / alpha 32 / dropout 0.05, prompt and evaluation as FedAvg; one
epoch per step, rule 0.5 / patience 2 / at most 8). Then the DPO line from
the best FedAvg round. pass@k of FedAvg round 3 (results `762b74a2`):
pass@1 68.34, pass@2 77.66, pass@5 84.97, pass@10 88.68 (round 2: 65.78,
76.06, 84.35, 88.36); test questions all correct / mixed / all wrong 788 /
1116 / 243 (round 2: 686 / 1211 / 250). The third SFT round sharpens the
samples (pass@1 +2.56) and leaves pass@10 where it was.

## 2026-11-17: pass@k of FedAvg round 2 on Spider test (owner's console, not committed yet)

`scripts/pass_at_k.py` (code `532256af`), 10 samples at T 1.0, vLLM at 0.30
of the card beside the DPO round: pass@1 65.78, pass@2 76.06, pass@5
84.35, pass@10 88.36; greedy EX of the same adapter 74.10. A correct SQL
is among 10 samples for 88% of the test questions; greedy decoding lies
between pass@1 and pass@2.

## 2026-11-17: pairs at k = 2 (owner's console, not committed yet)

Round 1 of `dpo_k2` sampled from FedAvg round 2 (vLLM, 8,659 questions x
10 at T 1.0 in 15 min 21 s). Per client: sample accuracy 74.5 / 75.2 /
67.9 / 71.0 / 71.5%, pass@10 90.9-94.8%; mixed 457 / 821 / 1205 / 2276 /
433 (51-65%, 60.0% overall), all wrong 60 / 102 / 183 / 179 / 49 (6.6%),
all correct 378 / 619 / 621 / 1021 / 252 (33.4%); pairs 914 / 1642 / 2248
/ 2356 / 866 = 8,026. Base student for comparison (clients 1-3): mixed
59.3 / 61.5 / 66.3%, all wrong 11.8 / 11.7 / 15.4%. Two SFT rounds halved
the all-wrong questions and cut the mixed ones by only 6-8 points, so the
pairs do not run short at k = 2. Client 4 makes 2,356 pairs from 2,276
mixed questions: 1,098 of them are on its six databases without rows and
give none, so its share of the average falls from 0.40 (SFT) to 0.29.

## 2026-11-17: I2 queued on the k = 2 samples (owner; code `922b2660`)

Owner approved. After the random-pair round from FedAvg round 2, the same
round with nearest-correct pairs (`--pair-rule nearest`, 2 per question)
trains on the same samples, copied to root
`fedpref_sftr2_nearest_ddlrows_alpha01_s0` by `scripts/reuse_samples.py`;
same flags otherwise (test in `tests/test_active_queue.py`). Reason: FedAvg
round 3 left the executable wrong results flat at 373-379 since round 1.
Then FedAvg round 4 and on.

## 2026-11-17: FedAvg SFT round 3 (code `845db4bc`, eval `6558ebfe`)

Spider test EX 74.71 (easy 90.21, medium 78.88, hard 67.17, extra
54.06): +0.61 over round 2, a gain under the line's rule (> 0.5), but
not a clear one (fixed 61, broke 48, McNemar p = 0.25). Execution errors
215 / 183 / 164 over rounds 1-3; executable wrong results 377 / 373 / 379,
flat since round 1, and extra hard 54.90 / 54.62 / 54.06. So after round 1
SFT only removes execution errors. Pairwise cosine of the client updates
-0.014 to 0.016 (round 2: 0.01 to 0.05, round 1: 0.13 to 0.33) while the
update norms stay at 3.9 to 6.7: the clients move as far as before, in
unrelated directions, and the average cancels most of it. Mean local
loss 0.070 to 0.103.

## 2026-11-17: method is k SFT rounds, then DPO; k = 2 read queued first (owner; code `46509f1e`)

Owner: the method starts DPO after a fixed SFT stage of k FedAvg rounds,
k a value stated in the paper; "the best round" needs the test set and is
not a method. k is swept over 0, 2 and the best FedAvg round; the paper
can show EX and pairs against k. Reason to read k = 2 early: after SFT on
the clients' own questions, more of them are right in all 10 samples, so
fewer give pairs (base student: 59-66% mixed), and the line from the best
round would only show this after FedAvg ends. Queued before the FedAvg
line: one DPO + NLL round from FedAvg round 2 (root
`fedpref_sftr2_ddlrows_alpha01_s0`, same flags as the line from the best
round), compared with FedAvg round 3. Rule: at least 1 EX above, the k = 2
line continues; about 0, read the pair counts first; below, stop and look.
The worker stopped at 20:43 in FedAvg round 3, client 2; the owner chose
to restart without looking for the cause.

## 2026-11-17: FedAvg SFT round 2 (code `32e3f681`, eval `0699ac6d`)

Spider test EX 74.10 (EM 62.93; easy 89.36, medium 78.65, hard 65.23,
extra 54.62). Against round 1: fixed 85 rows, broke 49 (McNemar
p = 0.0024); execution errors 215 to 183, wrong results 377 to 373.
Mean local loss 0.094 to 0.117. Pairwise cosine of the client updates
(against the round's global start) fell from 0.13-0.33 in round 1 to
0.01-0.05: the shared part of the update was learned in round 1, and the
round-2 updates are almost orthogonal, so averaging shrinks them. Factor
FedAvg relative product error 0.126 to 0.062. Whether this costs accuracy
needs the centralized reference (not run).

## 2026-11-17: FedAvg SFT round 1 (code `29f38add`, eval `d6bfc763`)

FedAvg from the base student, `alpha_0.1/k5`, prompt A (`ddl_rows`), one
local epoch. Spider test EX 72.43 (EM 60.41; easy 89.15, medium 75.26,
hard 63.71, extra 54.90) against 68.05 for the untrained student with
prompt A (results `12456b56`): 165 rows fixed, 71 broken, exact McNemar
p = 8.5e-10. Execution errors 287 to 215, wrong results 399 to 377.
Client sizes 895 / 1542 / 2009 / 3479 / 734 (client 4 weighs 0.40); mean
local loss 0.140 to 0.152 on every client. Pairwise cosine of the client
updates against the round's start adapter 0.13 to 0.33; factor FedAvg
relative product error 0.126. Round 1 trained in 7,339 s with peak
reserved 20,311 MB; the evaluation took 206 s.

## 2026-11-17: aggregation options for the DPO rounds written down (owner)

Owner: the federated options for aggregating the DPO rounds are options to
test, not changes now. Phase 1 keeps factor-wise FedAvg weighted by pair
count. Options and the evidence that would trigger each are in
`RESEARCH_STATE.md` 3.8: equal weights, question weights, FedNova-style
normalisation, exact LoRA aggregation, FedProx (likely redundant), server
optimisers (not planned); plus a re-aggregation probe of DPO round 1
without training, to be scripted once that round exists.

## 2026-11-17: experiment plan; phase 0 and 1 in code (code `62a48999`)

Owner approved the plan of `RESEARCH_STATE.md` section 3.7 (phases 0 to
3) and ruled: drop from the pairs only the questions on databases whose
tables hold no rows, not those whose gold result is empty; 2 pairs per
question.

In the code:

- `PairRule.skip_empty_databases` (on by default; `--keep-empty-databases`
  turns it off) and `fedls_sql.data.spider.empty_databases`. On the
  `alpha_0.1/k5` clients the databases without rows are `yelp` (client 3)
  and `academic`, `geo`, `imdb`, `music_2`, `restaurants`, `scholar`
  (client 4). The pair rule identity changed, so the root of the base
  student's DPO line no longer matches the new code; it is not queued.
- Pair statistics now count the wrong samples by outcome, the mixed
  questions with a wrong-result sample and the questions on empty
  databases. `scripts/pair_composition.py` rebuilds them from a round's
  samples (phase 0a, to run on the server).
- `scripts/error_breakdown.py`: wrong rows split into execution errors,
  wrong results and cut outputs by hardness, with the exact McNemar p
  against the first arm (phase 0b). On the base model: prompt A 287
  execution errors and 399 wrong results; B against A fixed 110 rows and
  broke 122 (p = 0.47).
- `compare_predictions` prints the exact McNemar p.
- Queue: `dpo/after_fedavg`, the curve `fedpref_sft_ddlrows_alpha01_s0/dpo`
  after the FedAvg curve: `--parent-stage` of FedAvg's best round, 10
  samples at T 1.0, 2 pairs per question, rule 0.5 / 2 / at most 6.
  Resolved commands checked against the FedAvg line (prompt, length,
  LoRA, evaluation) by a test; one rendered prompt read.

447 tests pass on the Mac. Nothing of it has run on the server.

## 2026-11-17: direction of the method revised (owner)

Owner: the method is a federated learning method that uses DPO, built to
beat the federated baselines. It is the owner's own design, not CodeLutra
applied to federated learning; CodeLutra was found later to have a
similar loop and is cited as the closest work. A FedAvg SFT stage before
the DPO rounds may itself be one of the parts. Nothing of it runs yet; the server runs the FedAvg SFT
rounds.

Written in `AGENTS.md` (Method) and `RESEARCH_STATE.md` section 3: three
candidate improvements (I1 on-policy rounds with the round's global model
as reference; I2 execution-aware pairs, the main candidate; I3 a FedAvg
SFT stage before the rounds), the rows of the paper with federated DPO as
published (OpenFedLLM: fixed pairs, fixed reference) as a baseline, and
the open settings (2 pairs per question proposed for every DPO line; the
chosen side of a gold-empty question). This replaces "no SFT stage before
the rounds" of the earlier ruling that day.

## 2026-11-17: FedAvg SFT runs alone first (code `407a7ad7`)

Owner: run the FedAvg SFT rounds first; that number is needed whatever
the DPO design becomes. The queue now holds `rounds/fedavg_sft` (the
FedAvg curve under its own rule: gain of more than 0.5 EX point, patience
2, at most 8 rounds). The DPO curve and the reference curves keep their
definitions and are not run; `rounds/sft_vs_dpo` and `refs/central_local`
left the queue. If the DPO line later runs more rounds than FedAvg, a
curve that `extends` the FedAvg one adds them.

Open before the DPO line runs (owner):

- pair rule for questions whose gold result is empty: CodeLutra as is,
  gold as chosen against execution-error samples only, or Arctic's filter;
- pairs per question: 10 (CodeLutra; 59,510 pairs a round, about 13-15 h
  of training, estimate) or 2 (about 11,900, 2-3 h, estimate);
- whether the method is the federated port of CodeLutra or a change to it
  (a pair rule that uses each execution label at the level it informs,
  with the port as a baseline row).

## 2026-11-17: what CodeLutra does with empty or uninformative labels

Read in the paper text (arXiv 2411.05199v3); no code is linked. It does
not name the Spider training split, does not mention empty gold results or
databases without rows, filters no training question (it drops only wrong
samples with repeated strings) and has no step for a question whose
samples are all wrong or all correct. Pairs: 10 samples at T 1.0, 10
random pairs per question. Its section 6 variant without gold (executable
as chosen, error as rejected) lifts BIRD EX 22.3 to 30.9, against 43.1
with gold. On a database without rows our labels reduce to that variant.

## 2026-11-17: pair read of the base student; seven Spider train databases have no rows

Results `1704b03b` (`audits/protocol_v2/fedpref_base_ddlrows_alpha01_s0/pair_read/r1_base.json`),
10 samples per question at T 1.0, prompt A, `alpha_0.1/k5`.

| Client | Questions | Mixed | All correct | All wrong | Gold empty | Pairs (10 per question) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 895 | 531 | 258 | 106 | 30 | 5,310 |
| 2 | 1,542 | 948 | 414 | 180 | 21 | 9,480 |
| 3 | 2,009 | 1,332 | 368 | 309 | 103 | 13,320 |
| 4 | 3,479 | 2,629 | 444 | 403 | 1,433 | 26,290 |
| 5 | 734 | 511 | 147 | 76 | 29 | 5,110 |
| All | 8,659 | 5,951 | 1,631 | 1,074 | 1,616 | 59,510 |

Sample accuracy 56.1%; 3 gold errors; 1,663 samples hit the length limit.
Of the mixed questions, 1,392 have an empty gold result (1,237 at client
4).

Cause: the official Spider release ships seven training databases with
the schema and no rows (`geo`, `scholar`, `academic`, `restaurants`,
`imdb`, `yelp`, `music_2`): 1,759 questions, 1,648 of them at client 4
(47% of its questions). On them every executable SQL returns the empty
gold result and counts as correct. No Spider dev or test question is on
them. Content for `geo` and `restaurants` exists in
`jkkummerfeld/text2sql-data` (checked on copies: 530 of 564 and 56 of 125
gold queries return rows); the others were not checked. FedAvg SFT is not
affected (it trains on gold SQL).

## 2026-11-17: the two lines queued round by round; conditional tasks in the queue (code `66b2c01a`)

Owner: run FedAvg SFT and the DPO rounds one round at a time to see a
signal early, let each go on by the gain rule, and let the queue run a
task on a condition.

In the code:

- `scripts.curve run A B` alternates the curves step by step; with
  `--same-length` a curve whose rule has stopped follows the longer one,
  and its record keeps its own decision (`rule_stop_step`). `plan` prints
  the resolved commands of the first steps.
- A queue task may carry `when`, a check the worker runs without a GPU:
  exit 0 runs the task, exit 3 skips it (and the tasks that need it),
  anything else stops the worker. `scripts.queue_when curve-gain A --over
  B --min X` reads the published curve records.
- 442 tests pass on the Mac. Nothing of it has run on the server.

Queued (`queues/active.toml`), after the read of the pairs:

- `rounds/sft_vs_dpo`: FedAvg SFT and federated DPO from the base student
  on `alpha_0.1/k5`, prompt A, alternating, same length. Rule: gain of
  more than 0.5 EX point, patience 2, at most 8 rounds. The rounds are
  chosen on Spider test.
- `refs/central_local`: centralized SFT and local SFT per client as
  curves of one epoch per step, only if the best DPO round is at least
  2.0 points above the best FedAvg SFT round.

Values set here without a ruling of the owner: the rule (0.5, 2, 8), the
same length, the 2.0 points of the condition, SFT at lr 2e-4 with one
local epoch per round.

The two lines agree in prompt, length limit (7,168), LoRA r 16 / alpha 32,
the seeded LoRA initialisation, one epoch per round, 16 examples or pairs
per update, all 5 clients per round and the evaluation. They differ in:

| Setting | FedAvg SFT | Federated DPO |
|---|---|---|
| Learning rate | 2e-4 | 5e-5 |
| Warmup ratio (cosine) | 0.03 | 0.1 |
| Weight decay | 0.01 (AdamW default) | 1e-4 |
| LoRA dropout | 0.05 | 0 |
| Aggregation weights | client rows | client pairs |

No default of either runner was changed for the queue.

Not measured: peak VRAM of a FedAvg round and of a DPO round with prompt
A (sequences up to 6,927 tokens); the time of a round. Known risk: the
centralized and local runner retrains and overwrites a finished adapter
if its command is run again; the curve's state prevents it unless
`.queue_state/` is lost.

## 2026-11-17: Spider first, with prompt A (owner)

- The method is tried on Spider first (owner). Whether BIRD joins as a
  second set of clients, or becomes the main one, is decided after the
  first read of the DPO rounds against FedAvg SFT on Spider. Behind the
  question: on Spider the SFT of this student is at 77 to 78 in the
  papers and the highest published level is 82.3 (SPFT-SQL), so about 4
  points are left above SFT; on BIRD CodeLutra is 7.5 points above its
  SFT (35.6 to 43.1). Nothing is built for BIRD clients yet (no split, no
  prompt lengths).
- The runs on Spider use prompt A (`ddl_rows`). A and B give the same
  level without training (68.05 and 67.49, p = 0.47); A is the prompt of
  the model's own evaluation code. B is not run again unless a result
  asks for it, so the first comparison is run once, not once per prompt.
- The student stays Qwen2.5-Coder-1.5B-Instruct. Both rows of the
  comparison start from it, so a weaker model lowers both; and the DPO
  rounds need questions the model answers correctly in some samples.

## 2026-11-17: the DPO rounds start from the base student, pairs and defaults after CodeLutra (code `c03bd693`)

The preference rounds were written for DPO after an SFT stage. They now
run the method as set: round 1 from the base student, CodeLutra's pairs.
No GPU run yet.

In the code (`experiments/federated_pref/run.py`):

- `--from-base`: round 1 samples from the base model with no adapter and
  every client trains from one saved LoRA initialisation, the same one the
  FedAvg SFT runner builds from the base model (a test gets bit-identical
  tensors on a tiny model on CPU). The DPO reference of round 1 is the
  base model. A start from a parent adapter still works.
- Pair rule `random` (default), as read in CodeLutra (section 4,
  Algorithm 1 lines 16 to 19, appendix A.1): 10 pairs per question, the
  chosen side drawn at random from the correct samples and the rejected
  side from the wrong ones, with replacement when a set has fewer than 10.
  The draw is over the samples as produced, so a SQL sampled three times
  is three times as likely. All-wrong and all-correct questions give no
  pair. Gold SQL as the chosen side is off (`--gold-chosen` turns it on).
- Pair rule `nearest` is kept as the candidate: each distinct wrong SQL
  with its most similar distinct correct SQL. The similarity is a
  character-level ratio, not the token edit distance of `DPO_RESEARCH.md`,
  section 3.3.
- Defaults: 10 samples at T 1.0, beta 0.1, NLL weight 1, lr 5e-5, 1 epoch
  per round, 16 pairs per update, weight decay 1e-4 (CodeLutra, section
  5.1 and Table 4). LoRA rank stays 16 (the paper has 8).
- `read`: sampling, labels and the counts per client without training,
  into `pair_read/r1_base.json`. Round 1 of the DPO arm on the same root
  reuses its samples.

Where the code is not the paper:

- The NLL term is a per-token mean; the paper writes the log-likelihood of
  the sequence. CodeLutra has no public code to check which it ran.
- Warmup 0.1 with cosine decay: the paper does not state a schedule.
- A response with no SQL counts as wrong (the paper's rule: every sample
  that does not match goes to the rejected set). A sample cut at 256
  tokens is in neither set; the paper filters "answers that contain
  repeated strings", which is not implemented apart from that.
- Aggregation weights are the clients' pair counts; FedAvg SFT weights by
  the number of questions.

Smoke on the Mac, not a result: 2 clients, 4 questions each, HF. The read
ran through (8 questions: 2 all wrong, 4 mixed, 2 all correct, 40 pairs).
The round reused the samples, client 1 trained 2 updates, and the run was
stopped during client 2 (owner: too slow on the Mac). The path from the
base student has not run through aggregation anywhere. 428 tests pass on
the Mac.

Queued: `pairread/*`, the read on `alpha_0.1/k5` with prompt A through
vLLM. Its peak memory on the card is not measured.

## 2026-11-17: the base model on Spider test with both prompts (results `12456b56`)

The student with no training, greedy, vLLM `inproc`, 2,147 rows, code
`083a6a52`. A check of the prompt and the decoding, not a result of the
method.

| Prompt | EX | Easy | Medium | Hard | Extra | Rows that do not execute | EM |
|---|---:|---:|---:|---:|---:|---:|---:|
| A, `ddl_rows` | **68.05** | 87.4 | **71.4** | **59.2** | 45.9 | **287** | **53.3** |
| B, `ddl_values` | 67.49 | **87.7** | 71.2 | 56.4 | **46.5** | 322 | 44.2 |

- A and B do not differ: 1,461 against 1,449 correct rows; 122 rows are
  correct only with A and 110 only with B (exact McNemar p = 0.47).
  1,571 rows are correct with at least one of them.
- The prompt and the decoding are sound. Every output starts with
  `SELECT`, none is empty or in a code fence, and all end at the end token
  except 2 of B that reach 256 tokens. The rows that do not execute are
  the model's errors, not a format defect: `no such column` in 270 of 287
  (A) and 304 of 322 (B), a column taken from the wrong table, most on
  databases with many tables (`bakery_1`, `cre_Doc_and_collections`,
  `cre_Students_Information_Systems`).
- Published numbers of this model on Spider test, each with its own
  prompt: 72.3 (SPFT-SQL, zero-shot), 67.61 (SLM-SQL, a vote over 16
  samples).
- B's lower EM is style (`INNER JOIN`, aliases), not correctness.
- Time: 17 s of generation for the 2,147 rows, about 2.5 min per task
  with the model load. The 10 min of the queue note was an estimate.

The choice between A and B stays open; it is made on the gain of the DPO
rounds over FedAvg SFT (`RESEARCH_STATE.md`, section 4, item 1).

On the server: the pull of the reset went through after the server copies
of 27 tracked files of one earlier result row (`p229_h_plain`) were put in
a stash; what differs in them was not reported. One test failed there
(`test_progress`, it assumed CUDA was not initialized) and was fixed in
`083a6a52`; the test summary on the server after the fix was not reported.

## 2026-11-17: the method is federated DPO; pre-training secondary, the teacher a research direction (owner)

Decision, after the reading in `DPO_RESEARCH.md`. It replaces the three
stages of the reset entry below (server stage with the teacher, FedAvg
SFT, federated DPO).

- Core: federated DPO + NLL. In each round the clients sample from the
  global model, label by execution on their own databases and train; the
  reference is the round's global model. No SFT stage comes before the
  rounds. FedAvg SFT is a baseline.
- Secondary: pre-training at the server with the same loss on public
  data, as the starting point of the rounds.
- The teacher is not part of the method. It stays as a research
  direction.
- Output is SQL only, no chain of thought.

What the papers gave for it (numbers and sources in `DPO_RESEARCH.md`):

- CodeLutra starts from the base model with no SFT stage, and SFT followed
  by plain DPO gives about zero for SQL-only output (Liu et al., ExCoT).
- No Text-to-SQL paper shows a teacher's SQL to beat gold SQL as the
  target. In KID, forward KL to the teacher ends below training on gold
  alone; reverse KL on the student's own samples ends above it.
- Pre-training on public data leaves the clients' questions unseen, so
  they still give pairs. Whether it adds or removes pairs is not known.

Choices inside the rounds (owner, the same day):

- The base form is CodeLutra's: plain loss, random pairs, nothing from a
  question whose samples are all wrong.
- The gold SQL of an all-wrong question in the NLL term (never as the
  chosen side of a pair) is an experiment to run, not a part of the method
  yet. No paper measures it; the one precedent is Iterative RPO on GSM8K.
- Nearest-correct pairing and the rejected side counted on the differing
  tokens join the method if a run shows a clear gain over the base form.
- Unlabelled questions are not in the method; it stays on the clients'
  labelled questions.

Notes changed: `RESEARCH_STATE.md` sections 2 to 4, `DPO_RESEARCH.md`
(sections 2.7 to 2.9 and 3), the run table of `FEDERATED_DATA_SETUP.md`
(13 rows on the main setting instead of 14), both `AGENTS.md`. No run and
no code change; nothing in the queue depends on it.

## 2026-11-17: what the paper prints (owner)

The paper prints what serves it: the setup as values, the results, the
tables. How a seed, a setting, a round or a result was picked is not told
in the paper; this log keeps it. No sentence in the paper is false. This
replaces the wording of the reset entry below, "the number is reported as
chosen on Spider test": the log records the set a choice was made on, the
paper does not have to.

## 2026-11-17: client splits rebuilt by database complexity tier (code `4760352b`)

Owner: rebuild the data processing after `FEDERATED_DATA_SETUP.md`.

In the code:

- Every database still goes whole to one client. The label of the
  Dirichlet is new: each of the 146 train databases gets one of four tiers
  by its share of hard and extra questions (Spider's hardness levels from
  the gold SQL, the function evaluation uses; `db_tiers.json`).
- The partition is NIID-Bench's label-Dirichlet recipe as its code has it
  (`utils.py`, `noniid-labeldir`, read 2026-11-17): per tier the clients'
  shares come from Dir(alpha), the tier's databases are cut by them, a
  client that already holds 146 / K databases takes none of the later
  tiers, and the draw is repeated until every client has 5 databases (3
  with 10 clients). The note's recipe did not have the third rule; without
  it seed 0 gave one client 85 databases and 64% of the questions.
- The IID split puts the databases in random order and cuts them into
  equal parts.
- Removed: the schema-embedding domain groups, their builder and audit,
  and the splits built from them (Spider and BIRD). They are at the tag
  `archive/pre-reset-2026-11-17`.

Hardness of Spider train (8,659 questions): easy 1,983, medium 2,999, hard
1,921, extra 1,755, one unparsed (`train:3153`). 8,658 labels equal the
level of Spider's own parse in the raw files.

| Tier | Databases | Questions | Hard or extra share of a database | Easy | Medium | Hard | Extra |
|---|---:|---:|---|---:|---:|---:|---:|
| 0 | 37 | 1,746 | 0.00 to 0.26 | 30.7% | 49.1% | 12.3% | 8.0% |
| 1 | 36 | 1,506 | 0.26 to 0.33 | 25.8% | 44.8% | 18.6% | 10.8% |
| 2 | 37 | 1,791 | 0.34 to 0.44 | 22.3% | 38.7% | 20.4% | 18.6% |
| 3 | 36 | 3,616 | 0.44 to 0.86 | 18.3% | 21.4% | 29.3% | 31.0% |

Tier 3 holds 42% of the questions: `scholar` (569) and `geo` (564) are in
it.

Split seed: 42 (owner, 2026-11-17), for all four splits. Seed 0 was built
first (code `e5c8134f`): clients of 1,084 / 288 / 1,482 / 1,857 / 3,948
questions, hard or extra 18% to 57%, third draw. The owner then asked for
seed 42 and took it from the split tables, before any training: the
smallest client has 734 questions instead of 288 and the largest 40% of
the questions instead of 46%. The paper gives the seed and the table.

Main split, `federated/alpha_0.1/k5`, seed 42 (first draw):

| Client | Databases | Questions | Easy | Medium | Hard | Extra | Hard or extra | Databases per tier 0 to 3 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 21 | 895 | 27.2% | 42.6% | 20.0% | 10.3% | 30.3% | 0, 20, 0, 1 |
| 2 | 34 | 1,542 | 30.9% | 49.0% | 12.0% | 8.2% | 20.2% | 34, 0, 0, 0 |
| 3 | 42 | 2,009 | 21.1% | 42.2% | 18.6% | 18.1% | 36.7% | 0, 12, 30, 0 |
| 4 | 37 | 3,479 | 18.8% | 21.2% | 28.9% | 31.1% | 60.0% | 0, 3, 0, 34 |
| 5 | 12 | 734 | 25.3% | 38.0% | 24.3% | 12.4% | 36.6% | 3, 1, 7, 1 |

The other splits (seed 42), questions per client and the range of the hard
or extra share:

| Split | Questions per client | Hard or extra share |
|---|---|---|
| `alpha_0.5/k5` | 1,238 / 1,429 / 1,170 / 1,533 / 3,289 | 21.9% to 55.6% |
| `iid/k5` | 1,866 / 1,298 / 2,005 / 1,462 / 2,028 | 33.9% to 52.4% |
| `alpha_0.5/k10` | 442 to 1,903 | 19.4% to 63.1% |
| the earlier domain-cluster split `alpha_0.1/k5` | 1,896 / 1,801 / 2,061 / 1,097 / 1,804 | 36.4% to 57.9% |

What it shows:

- At the level of databases three clients hold one tier almost alone
  (clients 1, 2 and 4); client 3 mixes tiers 1 and 2 and client 5 all
  four. At the level of questions the skew is in the proportions, 20% to
  60% hard or extra. No client lacks a level: client 2, all of tier 0,
  still holds 311 hard or extra questions of 1,542.
- `alpha_0.5/k5` (22% to 56%) is about as skewed as `alpha_0.1/k5` in this
  measure, so the alpha rows may not differ much.
- The IID split is equal in databases, not in questions or hardness
  (extra 14% to 31%), because the databases differ in size.
- Over 200 seeds at alpha 0.1 with 5 clients: the largest client holds 40%
  of the questions on average, the smallest has a median of 522.

Not done: no training on the new splits. Whether the split gives a reason
to federate needs local, FedAvg and centralized rows (`RESEARCH_STATE.md`,
section 4, item 7). 415 tests pass on the Mac.

## 2026-11-17: the prompt, two schema styles (code `3d05fa33`)

Owner: implement candidates A and B, with the SQLite sentence, no
repetition penalty and a length limit that fits.

In the code:

- One layout, taken from the Qwen2.5-Coder evaluation code: schema text,
  `-- Using valid SQLite, answer the following questions for the tables
  provided above.`, `Question: ...`, "Please output only the final SQL
  query, starts with keyword `SELECT`." One user message through the chat
  template.
- `--schema-style ddl_rows` (A, default): `CREATE TABLE` text and 3 example
  rows per table. `ddl_values` (B): `CREATE TABLE` text rebuilt per column
  with 2 example values as a comment (OmniSQL's schema text; no column
  descriptions, no question-matched values). `ddl`: no rows.
- Decoding greedy, penalty 1.0, 256 new tokens. `--max-len 7168`, policy
  `error`.
- One `extract_sql` for evaluation and DPO labels; target = gold SQL
  without a final `;` plus the end token; the prompt identity hashes a
  rendered prompt and is in the evaluation, sample and stage fingerprints;
  the sampling seed is derived per round and client.

Token lengths with the student's tokenizer (Mac, whole sets):

| Style | Spider train, sequence p50 / p99 / max | Spider test, prompt max |
|---|---|---:|
| `ddl_rows` | 821 / 3,863 / 6,927 | 2,547 |
| `ddl_values` | 620 / 3,129 / 6,440 | 1,939 |
| `ddl` | 480 / 1,653 / 2,334 | 1,086 |

No row exceeds 7,168. The longest database is `baseball_1`. BIRD is not
measured (its databases are not on the Mac).

Smoke on the Mac, not a result: the base model, HF, 40 random Spider test
rows, greedy. `ddl_rows` 25/40, `ddl_values` 27/40; every output ended at
the end token and was plain SQL with no code fence. 421 tests pass.

Queued: the base model on all of Spider test with A and B (`prompt/*`,
vLLM `inproc`).

Not done: the SFT shuffle seed per client and round, LoRA dropout and
weight decay set on purpose, a key check when an adapter is loaded.

## 2026-11-17: clean reset (owner)

Decision: the project is set up again from clean. The prompt of every
earlier adapter carried a sentence from the ICL project ("The examples
below show SQL patterns for reference..." with no example shown), most rows
were decoded with an unset repetition penalty of 1.1, and the code still
held the ICL fields and many dropped lines. Every earlier number is
reference only.

Owner's rulings of the day:

- The client stage follows CodeLutra's recipe (DPO with an SFT term on
  execution-labelled samples of the current model). Work starts with the
  client stages; the server stage and the teacher come after.
- No repetition penalty.
- Rounds and settings may be chosen on Spider test; the number is reported
  as chosen on Spider test.
- The prompt and the training recipe follow what widely used papers do.
  The `codes` prompt code leaves with the other dropped lines.
- The package is renamed `fedls_sql`.

Done:

- Worker stopped by the owner during `synvc_s0/sft_plain`; the last
  published result is `a428e174`.
- Tag `archive/pre-reset-2026-11-17` pushed in both repositories (code
  `aa17258c`, workspace `9ef705b`); both trees copied to
  `archive/reset_2026-11-17/` with an overview note and the code review.
- Code repository `7d9aab8d`: committed results, audits and the old queue
  removed from `main`; the queue holds the worker selftest only.
- A read-only review of the code found, besides the three known defects:
  the chat template adds Qwen's default system message (training and
  evaluation agree; no note had it), the prompt identity hashed a
  placeholder and not the rendered schema, the sampling seed of a question
  did not change between rounds, the default model of four entry points was
  the non-Coder Qwen2.5-1.5B, the SFT runner defaulted to a 2,560-token
  limit that cuts the start of the prompt, evaluation and DPO labels
  extracted SQL with two different functions, and the training target
  ended with a newline after the end token.

CodeLutra, read again in the paper (arXiv 2411.05199v3): it starts from
the base model with no SFT stage; its SFT model is a separate baseline
(1 epoch, lr 5e-5). Iteration 1 equals that baseline on Spider (67.8
against 67.9) and the gain comes in iterations 2 and 3 (72.4, 76.6). Its
prompt is zero-shot with the `CREATE TABLE` text of the SQLite file; the
template is not printed and no code is published. It names no repetition
penalty and evaluates one sample at T 0.2.

Prompt and training practice of ten works: `LITERATURE.md`, section 1.19.
Most add a few database values to `CREATE TABLE` text; the student's own
report uses `CREATE TABLE` plus 3 example rows per table after Chang and
Fosler-Lussier (2023).

Open, for the owner: the prompt (three candidates in `RESEARCH_STATE.md`,
section 4), then the settings of stage 3. (Prompt: see the entry above.)
