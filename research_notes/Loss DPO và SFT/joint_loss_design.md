# Joint loss of a preference round: DPO on own samples plus NLL on gold SQL

Scope: the local loss of one preference round, read against the
loss-level literature, with the numbers of our BIRD runs. "Verified"
means read in the arXiv HTML or abstract on 2026-12-11; "notes" means
taken from `paper/notes/LITERATURE.md` or `DPO_RESEARCH.md`, verified
earlier; "not checked" means neither.

Sources of our numbers: client histories in
`fedicl-sql/audits/protocol_v2/*/dpo/round_*/client_*_train.json`
(per-update `nll`, `margin`, `accuracy`) and the prediction CSVs in
`fedicl-sql/experiments/eval_arms/results/*/predictions/`. Gold SQL
length, Qwen2.5-Coder tokenizer, BIRD train (9,428): mean 52 tokens,
median 50, 10th to 90th percentile 19 to 82.

## 1. Why the two attempts failed, by mechanism

### 1.1 Gradient bookkeeping of our row types

Per pair, with m = beta[(logp_c - ref_c) - (logp_r - ref_r)] and summed
log-probs, the loss -log sigma(m) + lambda * (-logp_c / L_c) gives

- d loss / d logp_c = -[beta * sigma(-m) + lambda / L_c]
- d loss / d logp_r = +beta * sigma(-m)
- a gold NLL row: d loss / d logp_g = -lambda / L_g, constant.

At the token level each coefficient multiplies (p - e_y) on the logits,
whose norm is between (1 - p_y) and sqrt(2)(1 - p_y); summed over a
sequence this is bounded by the sequence NLL in nats. So "coefficient x
sequence NLL" is a usable proxy for the push a row gives.

Measured per-token NLL (first 10 updates of each client; the gold value
is backed out of the logged row mean, `nll_gold = (nll_mix - (1-f) *
nll_pairs) / f`, f = share of gold rows, nll_pairs from the run without
gold at the same start):

| Row type | Start model | Per-token NLL | Coefficient on summed logp |
|---|---|---|---|
| sampled chosen, mixed pair | base | 0.16 to 0.20 | 0.05 + 1/50 = 0.070 at m = 0 |
| sampled chosen, mixed pair | k0 round 1 | 0.10 to 0.13 | 0.070 at m = 0; 0.051 at m = 0.8 |
| sampled chosen, mixed pair | 2 SFT rounds | 0.09 to 0.12 | 0.032 at m = 2 (end of round) |
| gold as chosen (attempt 1) | base | 0.26 to 0.36 (clients 1, 3, 5) | same as a pair |
| gold NLL row (attempt 2) | k0 round 1 | 0.31 to 0.54 (all 5 clients) | 1/L_g, about 0.017, no decay |

Assumptions: L_c = 50, L_g = 55 to 60 for all-wrong questions (they are
the harder ones; their length was not measured separately), beta 0.1,
lambda 1. With these, a fresh pair's chosen side has a proxy push of
0.070 x 0.12 x 50 = 0.42, a gold row 0.017 x 0.4 x 57 = 0.39: one gold row pushes about
as hard as the chosen side of a fresh pair. The DPO part decays with the
margin (k0 round 2 ended at 0.43 to 0.83; the first preference round at
1.35 to 2.23 on the four large clients), the gold row does not; at m 0.8
the chosen push is 0.051 x 0.15 x 50 = 0.38, still level with a gold
row. So in attempt 2 the 3,017 gold rows carried about a quarter of the
likelihood push (3,017 x 0.39 against 8,840 x 0.38), their row share. The
scale was not out of line; what differs is where the push lands: on
questions the model cannot solve, and within a row on the few tokens with
p near 0 (where the gold leaves the model's mode, mostly schema choices). With AdamW the
step length per update is set by the learning rate; adding rows does not
make steps larger, it turns their direction toward the gold rows.

Two further facts of the attempts that are not loss effects: the gold
rows were mixed into the same 16-row updates, so attempt 2 trained 743
updates against 555 (attempt 1: 1,114 against 609) at the same schedule;
and the pairs were sampled at the start of the round, so whatever the
gold term moves makes the pairs less on-policy as the round goes on.

### 1.2 Attempt 1: gold SQL as the chosen side for 4,035 all-wrong questions

Result: 39.24 against 41.85; by BIRD level simple 46.38 / moderate 29.74
/ challenging 24.14 against 50.16 / 31.25 / 22.76. This is the profile of
FedAvg SFT round 1 (46.16 / 28.66 / 24.83), not of a preference round.

1. The margin is met by pushing the rejected side down. For a gold pair
   the rejected is the model's own sample on a question it cannot solve;
   the chosen is far below the model's mode. Feng et al. (2404.04626)
   show the update ratio on chosen against rejected is x2/x1 < 1, so the
   rejected falls faster; Yan et al. "3D properties" (2406.07327)
   describe the drop of the rejected, the turn into response suppression
   and the spread of mass to unseen responses. Our histories show the
   gold pairs are easy to separate: end-of-round margins 2.07, 2.02,
   2.75, 0.79, 2.75 against 1.74, 1.35, 2.23, 0.17, 2.07 without them.
2. Where the mass goes. Ren and Sutherland (2407.10490) show that a
   negative gradient on an already unlikely response "squeezes" mass
   into the most confident output. A T 1.0 sample of an all-wrong
   question is such a response. The mass went to executable, wrong
   queries: execution errors 219 to 105 ("no such column" 157 to 63),
   wrong results 673 to 827, output length 48.5 to 54.9 tokens.
3. Off-policy chosen. Tajwar et al. (2404.14367) find that when the
   target lies in a low-likelihood region of the reference, on-policy
   sampling is what reaches it; Xu et al. (2404.10719) show DPO
   exploiting out-of-distribution responses (CodeContests: DPO 0.0,
   SFT 15.2, Table 8). A question with 0 correct of 10 samples is by
   definition such a region. Dose made it worse: 8,070 of 17,784 pairs
   (45%) were gold pairs. Iterative RPO uses the same rule on GSM8K at
   70B, where few questions are all wrong, and has no ablation of it.

### 1.3 Attempt 2: NLL rows on the gold SQL of 3,017 all-wrong questions

Result: 42.37 against 43.02, 59 / 69 discordant, p 0.43: not a measured
drop overall. By level: challenging 24.14 against 19.31 (8 / 1, p 0.039),
simple 49.73 against 50.70, moderate 33.41 against 35.13; broken from the
parent 81 against 67.

1. Selection of unknown examples. Gekhman et al. (2405.05904) find
   that examples the model cannot answer even by sampling ("Unknown")
   are fitted slowly and, as they are fitted, raise hallucination on
   other questions, while "MaybeKnown" examples help (Table 2). The
   gold rows were 100% Unknown by this definition. The matching symptom
   here is column hallucination: "no such column" 197 to 263 (total
   execution errors 250 to 298), moving toward the FedAvg SFT round 1
   profile (343 "no such column"). Gao et al. (2502.09650) find the
   same at the pair level for DPO: the hardest examples exceed a small
   model's capacity (best kept share 64% at 3B, 81% at 14B).
2. Interference with the preference term. With the gold rows, the
   end-of-round margins fell on all five clients (0.48, 0.32, 0.67,
   0.15, 0.53 against 0.82, 0.63, 0.75, 0.43, 0.83) and pair accuracy
   fell (0.74 against 0.78), although the round ran 34% more updates.
   The gold push and the pair push share parameters and pull apart.
3. Staleness of the pairs (section 1.1). The stage form does not have
   it: one SFT round, then a preference round sampled after the shift
   (k1, 44.26) keeps simple at 50.38 and reaches moderate 37.07 and
   challenging 28.28. Every form that put gold inside the round traded
   simple for challenging; the stage form did not.

## 2. Papers

| Paper | Objective | Weight and normalization | Model | Task | Numbers |
|---|---|---|---|---|---|
| ORPO 2403.07691 (verified) | NLL(chosen) + lambda * -log sigma(log odds ratio) | lambda 0.1 (Mistral), 0.2 (Llama-2), 0.25 (Phi-2); odds on length-averaged logp; lambda in {0.1, 0.5, 1}: at 1 both chosen and rejected logp fall (App. E, Fig. 9) | 125M to 7B | chat | Mistral-ORPO-beta AlpacaEval 2 12.20 (Table 1), MT-Bench 7.32 |
| RPO, Liu et al. 2405.16436 (verified) | DPO + eta * beta * NLL on dataset chosen (off-policy) | eta 0.005; length normalization not stated | Zephyr 7B | chat | MT-Bench 7.381 vs 7.278, AE2 LC 23.28 vs 21.15 (Table 2) |
| Iterative RPO 2404.19733 (notes) | DPO + NLL / (abs(x)+abs(y)); gold as chosen if no correct sample | alpha 1, beta 0.1 | Llama-2 70B | GSM8K | 73.1 to 81.6 over 4 rounds; DPO without NLL 61.8 |
| CodeLutra 2411.05199 (notes) | DPO + lambda * SFT on own correct samples | beta 0.1, lambda 1 | Llama-3 8B | Spider, BIRD | BIRD 22.3 to 43.1; DPO term alone 17.2 on Spider |
| DPOP 2402.13228 (notes) | DPO with -lambda * max(0, log ref_c/pi_c) inside the sigmoid | lambda value not checked | 7B to 72B | reasoning | fall of chosen logp at low edit distance |
| SimPO 2405.14734 (verified) | -log sigma(beta/abs(y) logp_w - beta/abs(y) logp_l - gamma) | beta 2 to 2.5, gamma 0.5 to 1.5 | 7B to 9B | chat | without length norm AE2 LC 21.5 to 11.9 (Table 5); + SFT term 53.7 to 41.4 on AE2 but GSM8K 55.65 to 64.06 (App. H, Tables 13, 14) |
| SPIN 2401.01335 (verified) | logistic loss, gold vs own previous-iteration sample, ref = previous iteration | beta 0.1; lr 5e-7 | Zephyr 7B | UltraChat | OpenLLM 58.14 to 63.16 over 4 iterations; one more SFT epoch 57.23 (Tables 4, 5) |
| MATS 2512.18622 (notes) | ORPO vs DPO on execution-labeled samples | not checked | 3B planner | BIRD | SFT 53.65, + DPO 44.98, + ORPO 56.32 (Table 6) |
| Tajwar et al. 2404.14367 (verified) | on-policy sampling and negative gradient | n/a | Pythia 1.4B and others (not checked) | synthetic, AlpacaFarm, UltraFeedback | figures only: both help when the target is in a low-likelihood region of ref |
| Xu et al. 2404.10719 (verified) | DPO vs PPO | n/a | CodeLlama 34B (APPS) | APPS, CodeContests | CodeContests SFT 15.2, DPO 0.0, DPO-Iter 3.2, PPO 22.4 (Table 8) |
| Razin et al. 2410.08847 (verified) | likelihood displacement; CHES score | SFT term prevents the drop; CHES filtering does better (Fig. 3) | 1B to 8B | safety | refusal 74.4% to 33.4% (Llama-3-8B-Instruct) |
| Ren, Sutherland 2407.10490 (verified) | learning dynamics; squeezing effect | fix: SFT on chosen and rejected before DPO | 0.4B to 2.8B | HH, UltraFeedback | win rate vs base 0.69 at DPO epoch 4 (Table 1) |
| Feng et al. 2404.04626 (verified) | DPO gradient ratio x2/x1 | n/a | theory only | n/a | n/a |
| 3D properties 2406.07327 (verified) | rejected drop, suppression, dispersion; Flex-DPO | lower beta on rejected; SFT term (theory) | 13B, 33B | math | on-policy 37.13 vs off-policy 26.83, base 32.24 (Table 1, 13B) |
| WPO 2406.11827 (verified) | pair weight = exp(mean token logp) of both sides, detached | sampled alignment variant default | 7B, 8B | chat | off-policy AE2 LC 33.8 vs DPO 28.2 (Table 1, Llama-3-Instruct) |
| Gao et al. 2502.09650 (verified) | Selective DPO: drop hardest by validation loss | keep 50% | 3B to 14B | chat | Mistral-7B AE2 LC 15.1 to 27.1 (Table 1) |
| Gekhman et al. 2405.05904 (verified) | SFT on Known vs Unknown | n/a | PaLM 2-S | closed-book QA | MaybeKnown only 43.6 vs HighlyKnown only 40.5 (Table 2) |
| DFT 2508.05629 (verified) | token NLL x sg(p_token) | n/a | 1.5B to 8B | math, code | Qwen2.5-Math-1.5B 18.01 to 31.58 (Table 1); Natural Questions SFT 36.62, DFT 30.14 (Sec. 4.5) |
| PLUM 2406.06887 (verified) | on-policy KTO / DPO from test execution, no gold | lr 5e-7, beta 0.1 | 7B | code | AST-mutated off-policy negatives below SFT: 73.9 vs 76.8 (Table 6) |
| Aligning CodeLLMs 2410.18585 (verified) | plain DPO on own executed samples | beta 0.1, lr 5e-6 | 7B | MBPP, HumanEval | DPO above RFT on all 3 models (Table 1); pairs from another model below base on MBPP (Table 2) |
| KTO 2402.01306 (not checked) | unary saturating term for desirable outputs | n/a | n/a | n/a | n/a |
| PAFT 2406.17923 (abstract) | SFT and DPO trained in parallel, then fused | numbers not on the abstract page | n/a | chat | n/a |

What the table says for us: every joint objective that works puts the
likelihood term on the chosen side of the same pair (ORPO, Iterative
RPO, CodeLutra, SimPO + SFT on GSM8K). RPO is the one that anchors to an
off-policy target, and its weight is small (eta 0.005). No paper found
weights DPO pairs by pass rate; the nearest are Gao et al. (drop the
hardest) and Gekhman et al. (drop or relabel Unknown). DFT down-weights
exactly the low-probability gold tokens, and it loses on knowledge
recall (36.62 against 30.14), so it is not a candidate for schema
grounding.

## 3. Candidate losses for the preference round

Common probe: one round from base, on the stored samples, labels and
pairs of `bird_k0/round_1` (9,714 pairs, 609 updates), beta 0.1, lambda
1, lr 5e-5 cosine, warm-up 0.1, weight decay 1e-4, 1 epoch, 16 pairs per
update. Gold rows ride inside the same updates as a separate mean:

    L_update = mean_{pairs in update}[DPO + 1 * NLL_c / L_c]
             + lambda_g * mean_{gold rows in update}[w_g * NLL_g / L_g]

so the number of updates stays 609 and the gold dose is set by lambda_g,
not by row counts (attempt 2 had an implicit lambda_g of about 0.33:
25% of rows over the 75% of pairs). Code: `chosen_nll_loss` rows are
now averaged with the pairs in `packed_update`; this needs a second mean
and a `gold_alpha` separate from `nll_alpha`.

Read of each probe, against `bird_k0/round_1` (41.85; simple 50.16,
moderate 31.25, challenging 22.76) and FedAvg SFT round 1 (38.85;
46.16, 28.66, 24.83): McNemar overall and by level; fixed and broken
against the base predictions and against `bird_k0/round_1`; "no such
column" (157 at `bird_k0/round_1`); end-of-round margins per client
(1.74, 1.35, 2.23, 0.17, 2.07). Pass: EX at least 1 point above 41.85,
challenging at least 24, simple not below 49.7, "no such column" not
above about 180, margins within 20% of the reference run. Even a pass
only opens the real comparison: the one-loss line has to beat the stage
line at equal rounds (k1 round 2: 44.26; the method at round 4: 48.76).

### C1 (run first). Gold rows for "MaybeKnown" all-wrong questions only

- Rows: one gold row for each all-wrong question whose gold per-token
  NLL under the round's start model is at or below the median of the
  all-wrong golds (about 2,000 of 4,035 at base). Score them in the
  reference pass that already runs (a forward pass on about 4,000
  single sequences; estimate 10 to 20 minutes).
- Weights: w_g = 1, lambda_g = 0.33 (the dose of attempt 2, so the
  probe isolates selection), per-token mean.
- Why: Gekhman (Unknown examples raise hallucination, MaybeKnown help)
  and Gao (drop the hardest for a small model) both say the harm comes
  from the hardest targets; ours showed up as column hallucination.
- Expected failure: the challenging gain also came from the hardest
  golds and goes with them (challenging stays near 22.76), or margins
  still fall because any gold push conflicts with the pairs.

### C2. Saturating gold term on all all-wrong questions (bounded fit)

- Rows: gold of every all-wrong question (4,035 at base); needs ref_g
  from the reference pass.
- Term: l_g = -(1/kappa) log sigma(kappa * D_g), D_g = (logp_g -
  ref_g) / L_g, the per-token log-ratio of the gold. Its gradient on
  logp_g is sigma(-kappa D_g) / L_g: half the NLL weight at the start,
  0.12 of it once the gold gained 0.2 nats per token with kappa 10. It
  is the desirable-side term of KTO and the chosen half of the DPO
  sigmoid without a rejected side: no negative gradient on the mode
  (removes the mechanism of attempt 1) and a per-example early stop
  (Gekhman: harm grows as Unknown examples are fitted). lambda_g = 0.33,
  kappa 10.
- Expected failure: the first part of the fit, which the cap allows,
  is what causes the column hallucination; then it reads like attempt
  2 (simple and moderate down, challenging up). kappa is one more
  setting with no published value for SQL.

### C3. Gold anchor on every question at small weight (RPO form)

- Rows: gold of all 9,428 questions, about 15.5 per update (each once
  per round); lambda_g = 0.33, per-token mean, no reference.
- Why: RPO anchors DPO to the dataset's chosen side at a small weight;
  57% of the gold rows are then Known or MaybeKnown, the mixture of an
  SFT round, which works as a stage.
- Expected failure: FedAvg SFT round 1 from base has the same simple
  loss (46.16) and the most column errors (343); a gold term on all
  questions pulls toward that profile. Cost about 9,400 more sequences
  (estimate +1.5 to 2.5 h of a 5 to 8 h round).

Not proposed: gold as chosen with WPO weights (WPO would give gold pairs
a weight near exp(-0.3) and keep the negative gradient on the mode, the
failure of attempt 1); DFT on gold (down-weights the tokens that carry
the challenging gain); weighting mixed pairs by pass rate (no DPO
precedent found, and the hardest mixed questions may carry the
challenging gain).

Ranking by the chance of a pass: C1, C2, C3. Run C1 first: it changes
one thing against attempt 2 (which golds), needs no new loss, and its
read separates "too-hard targets" from "any gold in the round". If C1
keeps simple but loses challenging, run C2; if C1 fails on simple too,
the conflict is gold against pairs as such and C2 and C3 are not worth a
round: gold stays a stage (k as a setting).

## 4. The current loss after warm-up, without gold

- Keep beta 0.1, lambda 1, summed DPO log-probs and a per-token mean
  NLL on the chosen side. It is the CodeLutra and Iterative RPO form;
  without the NLL term BIRD is 48.11 against 48.76 at round 4 and
  Spider round 1 falls below its start. SimPO's length normalization
  targets length exploitation in chat; our output length is stable
  (48.5 to 48.8 tokens across k0 rounds), so there is no case for it.
- Measured and worth knowing: the chosen side's per-token NLL rises
  inside every preference round even with lambda 1 (after two SFT
  rounds: 0.09 to 0.12 at the start, 0.12 to 0.17 at the end of round
  3; 0.06 to 0.08 at the start, 0.09 to 0.10 at the end of round 4). This is the likelihood
  displacement of Razin et al. and Pang et al., held small by the NLL
  term; EX still rises, so it is not a reason to change lambda.
- One diagnostic, no training: the gold per-token NLL of the training
  questions (all-wrong and mixed apart) under the start and the end
  adapter of each preference round. It says whether the preference
  rounds lower the gold's likelihood, which C2 would bound, and it costs
  forward passes only.
- Code, for any future chosen-only row: give it its own mean and weight
  (section 3) so that adding rows changes neither the number of updates
  nor the weight of the pairs.
