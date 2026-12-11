# Routing DPO and gold NLL by question in one preference round

Scope: 2025-2026 work on mixing supervised learning on gold/expert data with
on-policy RL or preference training, chosen per question by rollout pass rate,
and on weighting off-policy demonstration tokens. Checked 2026-12-11 in the
arXiv HTML of each paper unless marked "not checked". Papers already in our
notes (SRFT, ReLIFT, SuperRL, BREAD, UFT, LUFFY, Fernando et al., Iterative
RPO, CodeLutra, DPOP) are only cited where a detail matters.

Notation. Question q, 10 samples, pass rate z_q = correct/10. pi = policy,
ref = the round's global model. p_t = pi(g_t | q, g_<t) for gold token g_t.
NLL(y) = -(1/|y|) sum_t log pi(y_t | q, y_<t) (per-token mean, as now).

## 1. Mechanisms behind our two failures

**Gold NLL rows (failure 2: hard up, easy and moderate down, more broken
answers and execution errors).**

- Where the gradient goes. For a softmax, d(-log p_y)/dz_y = -(1 - p_y): plain
  NLL pushes hardest on the gold tokens the model finds least likely. DFT
  (2508.05629, Eq. 9) rewrites the SFT gradient as a policy gradient with an
  implicit weight 1/pi, so rare gold tokens get large, unstable updates.
  "Beyond log likelihood" (2510.00526, Sec. 3 and 5.1) states NLL's weight
  "strongly emphasizes low-probability tokens" and that "low-probability
  tokens consistently harm performance across all objectives" when the model
  has a strong prior. Our model has a strong SQL prior (29.47 at base, 41.85
  after one preference round), and the gold of an all-wrong question is the
  most off-policy text in the round: different aliasing, quoting, CAST style,
  and the schema facts the model is missing.
- Why easy questions break. Those large updates move shared LoRA weights, so
  the style and schema choices the model already makes on easy questions move
  too. CHORD (2508.11408, Sec. 3.1, Fig. 2) reports "shift, readapt, overfit"
  under off-policy SFT on Qwen2.5-7B-Instruct: accuracy first drops because the
  model is pulled onto the expert's patterns, then recovers with more training.
  One round at lr 5e-5 and one pass over each gold row is inside the "shift"
  phase. Our FedAvg SFT round 1 (38.85, below 41.85 for a preference round)
  shows the same shift at full scale.
- Why forgetting is on-policy vs off-policy, not SFT vs DPO. Retaining by Doing
  (2510.18874, ICML 2026) finds that RL forgets less than SFT on Llama and
  Qwen, that the cause is the on-policy data (not the KL term or the
  advantage), and that approximately on-policy SFT data already removes most
  of the forgetting. RL's Razor (2509.04259, abstract only) ties forgetting to
  the KL between the tuned and the base policy on the new task. Our pairs and
  their chosen-NLL are on-policy; the gold rows were the only off-policy rows.
- Why hard questions still gained. At the model-weak end (tasks the model
  cannot yet do), 2510.00526 Table 3 shows NLL beats -p by a wide margin
  (Qwen2.5-1.5B, 32.98 vs 8.36). All-wrong questions are that end at the
  question level, so a token-weighting that removes low-p tokens would also
  remove most of the challenging gain (19.31 -> 24.14). DFT's authors say the
  same of their method: poor for "hard examples", Sec. Conclusion.
- Broken answers sit on solved questions, which get no term now. Under our
  current loss an all-correct question contributes nothing, so nothing holds
  its greedy answer in place while gold rows move the weights.

**Gold as the chosen side of DPO pairs (failure 1: execution errors 219 -> 105,
wrong-result answers 673 -> 827).**

- Likelihood displacement (Razin et al., 2410.08847, ICLR 2025): DPO often
  lowers the likelihood of the chosen response and moves mass to other
  responses, sometimes of opposite meaning; pairs with similar hidden
  embeddings (high CHES) drive it. In a gold-vs-own-wrong pair, the cheapest
  way to widen the margin is to push the model's own wrong sample down; the
  off-policy chosen side is hard to raise. The mass leaves the failing query
  (fewer execution errors) and lands on other wrong queries (more wrong
  results), which is the pattern we saw.
- The pair is also separable by style alone (gold style vs the model's style),
  so the margin can grow without learning the correct schema choice.

## 2. Papers

| Method (arXiv) | Per-question rule | Demonstration weighting | Model | Task | Key numbers (checked) |
|---|---|---|---|---|---|
| HPT (2509.04419) | P = mean verifier score over n rollouts; P <= gamma: SFT only, else RL only (Eq. 10); gamma = 0 for Qwen-Math, 2/8 for LLaMA | plain NLL, per-token mean (Eq. 12) | Qwen2.5-Math-1.5B/7B, LLaMA-3.1-8B | math | Tab. 3, 1.5B avg: HPT 41.9, LUFFY 34.7, GRPO 34.0, SFT 36.9. Tab. 6 gate: gamma 0: 41.9, 1/8: 38.7, 2/8: 39.0. Tab. 5: switch 41.9 vs SFT(weight 0.1)+off-policy RL mix 40.3 |
| CHORD (2508.11408) | none per question; global mu: L = (1-mu) L_GRPO + mu L_SFT (Eq. 3); mu 0.9 -> 0.05 over 200 steps, or fixed 0.1 with phi | phi = p_t(1-p_t) on each gold token's log-prob (Eq. 5-6): low and high p both damped | Qwen2.5-7B-Instruct (math), LLaMA3.2-3B (tool use) | math, BFCL | Tab. 1: AMC 62.5 (phi) / 60.8 (mu) vs 58.4 SFT-best+RL vs 52.1 GRPO; BFCL 78.5 / 77.6 / 76.1 / 77.1 |
| RASFT (2606.07006) | solvability z from K=3 rollouts; expert weight W_min + (1-z)(W_max - W_min); correct own rollouts weight W_r; normalized per problem; wrong rollouts unused | token weight W * clip((pi_ref/pi)^(1/abs(y)), 0.4, 1.1) * sg(p_t) | Qwen2.5-Math-1.5B/7B, Qwen2.5-Coder-3B/7B, Llama-3.2-3B | math, code | Tab. 1 avg, Math-1.5B: SFT 13.48, DFT 24.19, ASFT 25.00, RASFT 27.72; Coder-7B: 58.71 / 63.89 / 61.29 / 65.31. Tab. 2 (Math-1.5B): without difficulty rule 25.53, without own rollouts 25.05, without ratio 27.30 |
| DFT (2508.05629) | none | -sg(p_t) log p_t; gradient equals that of -p | Qwen2.5-Math-1.5B/7B, Coder-7B, LLaMA 3B/8B | math, code | Tab. 1 avg@16, Math-1.5B: SFT 18.01, DFT 31.58. Tab. 3 Coder-7B MultiPL-E avg: base 57.76, SFT 57.62, DFT 62.30. Sec. 4.5 NQ: SFT 36.62, DFT 30.14 (below base 31.24) |
| Beyond log likelihood (2510.00526) | none; regime set by model prior | family (1 - p^a)/a; -p; NLL on tokens with p >= 0.2 | 8 backbones, 1.5B to 32B | math, medical, puzzles | Tab. 1 (strong prior), Math-1.5B: NLL 17.00, thresholded 32.04, -p 32.75. Tab. 3 (weak prior), Qwen2.5-1.5B: NLL 32.98, -p 8.36 |
| ASFT (2509.23753) | none | DFT + lambda KL(pi_base or pi), lambda 0.05 | LLaMA-2-7B, Qwen2.5-7B | medical, math, code | Tab. 1 medical 10k: SFT 33.37, DFT 29.19, ASFT 42.03; math 100k: 19.15 / 26.04 / 30.50. Tab. 4: memory 38.96 -> 88.02 GB (full FT) |
| PSFT (2508.17784) | none | PPO clip on ratio pi/pi_old with advantage 1, eps 0.28; pi_old refreshed every 4 steps | Qwen2.5-7B-Instruct, Llama3.1-8B-Instruct | math, alignment | Tab. 1, Qwen OOD avg: SFT 57.90, PSFT 61.26; in-domain 47.99 vs 46.98. Tab. 2 after GRPO: 52.40 vs 53.31 in-domain |
| SFT-then-RL critique (2604.23747) | n/a | n/a | Qwen2.5-Math-7B, Llama-3.1-8B | math | Tab. 1: corrected SFT->RL ID avg 57.0 vs HPT 52.7, SRFT 53.2, LUFFY 50.1 (reported). Tab. 4 Llama: 43.7 vs HPT 21.5. Gains of mixed methods traced to a DeepSpeed gradient-accumulation bug that weakened SFT baselines |
| Retaining by Doing (2510.18874) | n/a | approximately on-policy SFT data per epoch | Llama, Qwen | IF, knowledge, arithmetic | abstract and search summary only; tables not checked |
| AMFT (2508.06944), SASR (2505.13026) | global SFT/RL weight per step (meta-gradient; gradient-norm ratio with a sigmoid), not per question | plain NLL | not checked | math, logic | not checked |
| Arctic-Text2SQL-R1 (2505.20315) | none; RL only from SFT checkpoints (OmniSQL) | no SFT mixed in RL | Qwen2.5-Coder 7B/14B/32B | BIRD, Spider | Tab. 3: BIRD train 9,428 -> 8,017 after dropping gold with empty result or over 5 s. Tab. 4 (14B): + Gretel unfiltered 64.6, filtered 66.5 |
| Reasoning-SQL (2503.23157) | none; partial rewards (syntax, schema linking, n-gram) still give signal when no rollout is correct | RL only, no SFT mix | Qwen2.5-Coder 7B/14B | BIRD | Tab. 2 (7B): SFT 61.53, GRPO 64.01. BIRD train 9,428 -> 8,026 after dropping gold flagged wrong by two LLMs |
| SQL-R1 (2504.08600) | none; SFT then GRPO, no mix | n/a | Qwen2.5-Coder 3B/7B/14B | BIRD, Spider | Tab. 4 (7B): RL only 63.1 BIRD dev vs SFT then RL 59.2 (synthetic reasoning SFT data) |
| CogniSQL-R1-Zero (2507.06013) | none; GRPO from base, no SFT | n/a | Qwen2.5-Coder-7B, LoRA r64 | BIRD | Tab. 4: base 52.02, GRPO 59.97. Sec. 5.3: SFT on QwQ traces about 52 -> 46 (no table) |
| COAL-SQL (2609.20842) | GRPO plus SFT on traces from a strong LLM for accumulated failures | not checked | not checked | BIRD | abstract only: 64.9 BIRD dev |

What the SQL papers do with questions no rollout solves: none checked feeds
gold into the RL loss for them. They either start RL from an SFT checkpoint and
let those questions give no signal (Arctic, SQL-R1), add partial rewards
(Reasoning-SQL), or use a teacher (COAL-SQL; not allowed for us). Two of them
first clean BIRD train, removing about 1,400 questions each, by local execution
(Arctic) or by LLM judges (Reasoning-SQL).

## 3. Loss candidates for one preference round

Shared conventions for all candidates.

- Packing at fixed steps. The number of optimizer updates stays that of the
  no-gold line (ceil(pairs / 16)); gold and anchor rows are spread evenly over
  those updates. Per-update loss = (1/16) [sum over its 16 pairs of
  (DPO + lambda NLL(c)) + sum over its gold rows of l_gold + sum over its
  anchor rows of l_anc]. Our failure 2 added 3,017 rows to the same batches,
  which also changed the step count and the cosine schedule; packing removes
  that confound.
- No separate learning rate for gold rows. Gold, pairs and anchors update the
  same LoRA parameters in one AdamW, so a "gold learning rate" can only be a
  loss scale; that is what mu_g below is.
- Gold hygiene (local execution only, so allowed at a client): before the
  round, drop all-wrong questions whose gold returns an empty result or times
  out (Arctic rule, Tab. 3). Count them first; the number says how much of the
  all-wrong set is noise.

**C1. One NLL term per question, chosen by pass rate (rank 1).**

- 0 < z_q < 1 (mixed): unchanged. 2 random (c, r) pairs, DPO with summed
  log-probs, beta 0.1, plus lambda NLL(c), lambda 1.
- z_q = 1 (all-correct): anchor l_anc = lambda_a NLL(a), lambda_a = 1, one row
  per question, a = the correct sample with the highest mean log-prob under
  ref (the one closest to the greedy answer, which evaluation uses). This is
  the same NLL term the mixed questions already get, extended to questions
  that have a correct sample but no wrong one. It is on-policy, so by
  2510.18874 it holds solved answers without the forgetting of off-policy SFT.
- z_q = 0 (all-wrong): l_gold = mu_g NLL(g), plain NLL (2510.00526 Tab. 3:
  NLL is the right objective at the weak end), with a scale matched to the
  on-policy rows: mu_g = mean_c NLL_ref(c) / mean_g NLL_ref(g), both means
  taken under ref over this round's rows in one forward pass before training,
  clipped to [0.1, 1]. This is the per-question form of HPT's gate (gamma = 0,
  Tab. 6) with the gold rows brought to the gradient scale of the rows around
  them, in the spirit of SASR's gradient-norm ratio.
- Expected failure mode: the anchor sharpens already-solved questions, so the
  next round's samples at T 1.0 are less diverse and fewer questions are mixed;
  and mu_g may be so small that the challenging gain disappears.
- Probe (from base, stored k0 round 1 samples, 4,035 all-wrong): compare with
  41.85 (no gold) and 39.24 (gold as chosen). It works if broken answers from
  the base parent and execution errors are at or below the 41.85 line while
  challenging rises above that line's value. EX alone will not separate it:
  our paired test gave p 0.43 for 0.65 points. Also log the number of
  all-correct questions (anchor rows) and the resulting mu_g.

**C2. C1 with thresholded gold tokens (rank 2; run if C1 still breaks easy
answers).**

- As C1, but l_gold = -mu_g (1/abs(g)) sum_t 1[sg(p_t) >= 0.2] log p_t, the
  hard-threshold objective of 2510.00526 (I = {p >= 0.2}), with mu_g
  recomputed on the thresholded loss. Tokens the model finds very unlikely,
  where most of the large NLL gradient sits, are dropped; tokens the model
  finds plausible keep full NLL. CHORD's phi = p(1-p) or DFT's sg(p) are
  softer versions of the same cut; the threshold has one knob and keeps the
  NLL form on the tokens it keeps.
- Expected failure mode: the schema facts of hard questions are exactly the
  low-p tokens, so challenging returns toward 19.31 (DFT's stated limit on
  hard examples; 2510.00526 Tab. 3).
- Probe readout: as C1. Before running, one forward pass gives the share of
  gold tokens with p < 0.2 by difficulty; if it is small after warm-up, C2 and
  C1 are nearly the same loss there.

**C3. Gold-prefix resampling for all-wrong questions (rank 3).**

- For each all-wrong q, sample 4 completions at T 1.0 from ref conditioned on
  the first floor(f abs(g)) gold tokens, f in {0.25, 0.5}; execute; a correct
  completion becomes an NLL row (weight lambda, per-token mean) in place of the
  raw gold, and can serve as c in a pair with one of q's own wrong samples.
  This is BREAD's expert-anchor idea without a teacher: the suffix is
  on-policy given the prefix, so fewer low-p tokens than full gold.
- Cost: about 32k extra generations (4,035 x 4 x 2) over the 94k of the round,
  an estimate of 1 to 2 h added sampling. The pair variant reintroduces part
  of failure 1's off-policy chosen side through the prefix.
- Probe readout: share of all-wrong questions that gain a correct completion,
  then the same counts as C1.

Not proposed: gold as the DPO chosen side (failure 1, likelihood
displacement); a gate above zero (HPT Tab. 6: 38.7 and 39.0 vs 41.9); PSFT or
RASFT ratio clipping, because in one epoch each row is seen once and its ratio
to the round's reference is near 1 when it is seen, so the clip is inactive;
ASFT's full-vocabulary KL to the base model, for its memory cost (Tab. 4) and
because it anchors to base rather than to what the round should keep.

First run: a free diagnostic, then C1. From the stored predictions, split
the 81 vs 67 broken answers of failure 2 by the pass-rate bucket the question
had at sampling time (all-correct, mixed, all-wrong). If most broken answers
were all-correct questions, which receive no term now, the anchor of C1 is the
direct fix and C1 is the run. If they sit on mixed questions, whose
chosen-NLL already anchors them, the damage comes through the gold token
gradients themselves and C2 goes first. C1 ranks first because it keeps the
objective that helped the hard questions, adds only on-policy rows, and gives
one consistent rule: every question that has a correct sample gets NLL on one,
questions that also have a wrong sample get DPO, questions with none get
scaled gold NLL.

## 4. From base or after warm-up

Run the probe from base as a stress test and test the candidate as a method
after warm-up.

- From base is where the damage shows most (4,035 all-wrong questions, gold
  furthest from the model's style) and where stored samples exist, so the
  probe needs no sampling. A loss that does not break easy answers there is
  unlikely to break them after warm-up.
- As a method, after warm-up. Our own lines favor SFT then preference: round 3
  46.22 vs 45.31 from base, round 4 48.76 vs 45.70, and Spider test-suite
  accuracy 3.2 to 5.1 points lower without warm-up. 2604.23747 finds the same
  at 7 to 8B in math once SFT is trained correctly (Tab. 1: SFT->RL 57.0 vs
  HPT 52.7), and attributes the reported wins of single-stage mixes (HPT,
  LUFFY, SRFT, ReLIFT) to a weakened SFT baseline. SQL-R1 (Tab. 4) and
  CogniSQL report the opposite order on BIRD, but with synthetic or distilled
  reasoning SFT data, not gold SQL.
- Replacing warm-up would require a from-base hybrid to reach 46.22 by round 3
  and close the Spider test-suite gap. Gold rows reach only the all-wrong
  questions, at lr 5e-5 and a reduced scale, while a warm-up round trains on
  all 9,428 golds at lr 2e-4; the style alignment that warm-up gives on every
  question is not something C1 to C3 replace.
- After warm-up the rule targets about 2,672 all-wrong questions (28% of
  BIRD train), which still give nothing now. The run: round 3 with C1 on the
  stored samples of the method's round 3, compared with 46.22, then round 4
  compared with 48.76.
