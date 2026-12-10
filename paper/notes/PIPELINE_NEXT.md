# FedExec-SQL: run queue

## Status

Running since 2026-12-10 evening (results on `origin/main` up to
`47c59345`, 2026-12-11 00:47): `server_lr`. Read so far, BIRD dev, the
10-client line: preference round 1 (45.76), server learning rate 1.5
gives 45.24, 2 gives 36.38 (execution errors 277); round 2 (46.74), 1.5
gives 46.15, 2 gives 44.52. No row is 1 point above its line. Four rows
still to come (`bird_a05_k2` round 2, whose 1.5 adapter is written,
and `bird_a05k10_sft` round 4). The push
of `3c114efa` changes `scripts/reaggregate_round.py`, which the rest of
the phase loads: the factor path is unchanged and its records gain one
field (`space`).

Queued 2026-12-10 (owner; `fedicl-sql` `5658be65`, pushed): the phase
`server_lr`, first in the queue, for the advisor's RQ2 (`LAB_LOG.md`,
same day). It trains nothing: the stored client adapters of a finished
round are averaged again with the round's own weights and the round's
start is moved 1.5 or 2 times along that averaged update, then the new
adapter is evaluated on BIRD dev with the command of the row it is read
against. Eight rows: `bird_a05k10_k2` round 1 (45.76) and round 2
(46.74), `bird_a05_k2` round 2 (49.22; 5 clients, the contrast) and
`bird_a05k10_sft` round 4 (41.46), each at 1.5 and 2. About 1 h on one
card (estimate: a BIRD dev evaluation took 5 to 7 min). A row about 1
point or more above its own line earns a full line with that server
step; the owner decides after the read. Not verified: that the client
and start adapters of those rounds are still on the server (a missing
one stops its task with the path). It is the first ready task: start a
worker with step 2 of `Run now`, or on this phase alone with
`--phase server_lr` after `--gpu 0`. Send back the eight EX values and,
from each record under `audits/protocol_v2/reagg_slr_*`, the three
`update_norms` values (`average`, `scaled`,
`average_over_mean_client`) and `average_same_as_round_global`.

Queued 2026-12-11 (owner; `fedicl-sql` `3c114efa`, pushed), right after
`server_lr`, two more probes that train no line (`LAB_LOG.md`, same
day).
`product_avg`, for RQ2: the same four rounds averaged again in product
space (per LoRA module the weighted mean of the client products B·A,
cut to rank 16 by SVD, written as an ordinary adapter), each evaluated
on BIRD dev against the same four rows. About 30 min (estimate). The
round records already give the distance of the factor average from the
mean product, relative to the whole adapter: 0.0056 and 0.0037
(`bird_a05k10_k2` rounds 1 and 2), 0.0036 (`bird_a05_k2` round 2),
0.029 (`bird_a05k10_sft` round 4); the new records give it relative to
the round's update. Send back the four EX values and, from each record
under `audits/protocol_v2/reagg_prod_*`, `product_space` (both blocks)
and `average_same_as_round_global`.
`fullft_cost`, for RQ3: client 4 of the Spider split (3,479 questions)
on Qwen2.5-Coder-0.5B trains one FedAvg SFT round and one preference
round on its stored pairs, each with LoRA and with every weight
trainable (bfloat16), in one harness; it records seconds, peak VRAM,
trainable parameters and upload bytes, evaluates nothing and saves no
weights. About 2.5 h on one card (estimate). Expected peak reserved
VRAM with every weight trainable: about 17.5 GiB (SFT) and 20.3 GiB
(preference), estimates, not measured; the 0.88 allocator cap
(21.1 GiB) turns an overshoot into an out-of-memory error, the
preference run then halves its micro-batch, and a run that still does
not fit is recorded under `failures` and the task ends with an error.
Send back the whole record,
`audits/protocol_v2/fullft_cost_probe/qwen05b_spider_a01_client4.json`.
Not verified for either: that the adapters and pairs they read are
still on the server (a missing file stops its task with the path).

After them: `bird_pooled_k2/*` (`26a596c5`; the `execfilter/*` tasks
between them are done), the two preference rounds of `bird_k2`
with the BIRD clients pooled at one site (`--pooled --n-clients 1` on
the centralized `train.csv`, the same 9,428 rows; same start, FedAvg
SFT round 2). It fills the BIRD cell of the row "Preference rounds at
one site" (Spider test: 78.95 against 78.20 federated), the
federated-aggregation part of the advisor's RQ4, and is read against
`bird_k2` rounds 1 and 2 (46.22, 48.76 on BIRD dev). About 14 h on one
card (estimate, from `bird_k2`: 28,171 s and 23,453 s a round); peak
VRAM expected as `bird_k2` client 5 (18.90 GiB), not measured. Send
back the peak reserved VRAM of round 1 and the `pairs from` line.

Removed 2026-12-10 (owner): the federated GRPO baseline (`bird_grpo`,
`bird_grpo_lr5e5`, `grpo`, `grpo_lr5e5`; 36 tasks, none run, about
44 h, estimate). The advisor's outline has no GRPO. The code of the
`grpo` arm stays in `fedicl-sql`.

Read 2026-12-10 (`fedicl-sql` `8cd1316e`; `LAB_LOG.md`, same day): the
queue was finished; nothing ran and nothing was queued. Its last line,
`bird_more`, on BIRD dev: FedAvg SFT round 5 is 42.96 (round 4 42.57,
p 0.53); a third preference round of the method is 48.44 (4 rounds
48.76, p 0.64). The method at 4 rounds is 5.80 above FedAvg SFT at 5
rounds (150 questions against 61, p 7.8e-10). Seeds 1 and 2 finished on
2026-12-09: mean of three seeds 43.63 and 48.65, gain 5.02. Not
confirmed: the `DONE queue` line (step 1 of `Run now`).

Done, read 2026-12-09 (`fedicl-sql` `de8d4bdc`, `cfb90638`, `77a936f1`,
`4d4f9d37`; `LAB_LOG.md`, same day): `execfilter/*`, an execution
filter at inference, for the rebuttal notes (`REBUTTAL_NOTES.md`, C28),
not for the paper's tables. With the filter FedAvg SFT round 4 is 46.74
on BIRD dev and 78.25 on Spider test, the method 50.59 and 79.69; with
the filter on both rows the method keeps 3.85 and 1.44 points. Seed 2 on BIRD dev
so far (read 2026-12-09): FedAvg SFT round 4 43.68, the method after its
first preference round 46.41; its round 4 is still to come.
The push also changes code that queued tasks load (`fedls_sql/eval/loop.py`,
`metrics.py`, `vllm_student.py`): the row scorer of the evaluation moves
into a function and the sampler also returns its samples by question,
with the existing tests of both passing unchanged, so no task has to
finish first.

Read 2026-12-07 (`fedicl-sql` `da09c487`; `LAB_LOG.md`, same day):
every cell of the paper's tables is committed (`missing.txt`: none).
`bird_a05k10_k2`, `bird_nonll`, `nonll/round_2` and `rft/round_2` are
finished. The worker runs the seed blocks: `bird_sft_s1` has published
round 2; then `bird_k2_s1`, `bird_sft_s2`, `bird_k2_s2` (about 50 h
left, estimate). Nothing to run by hand.

Queued 2026-12-03 (owner; `fedicl-sql` `9172a28f`, pushed): the three
empty cells of the ablation table at 4 rounds. `bird_nonll/*` (BIRD,
the method without the NLL term, about 8 h, estimate), `nonll/round_2`
(the same on Spider, about 3.5 h, estimate) and `rft/round_2` (Spider,
without the preference term, about 3.5 h, estimate, with its test and
dev evaluations). They stand after the line of 10 clients and before
the seed blocks. No restart: the worker rereads the queue before each
task. Every number that waits, with the paragraph, table and claim it
goes to: `paper/manuscript/OUTLINE.md`, section 6.

Read 2026-12-02, 19:45 (`fedicl-sql` `dd03cbb4`, published 19:30), BIRD
dev (`LAB_LOG.md`, same time): `bird_prox` is finished. FedProx SFT
(mu 0.01) is 38.07, 41.66, 42.57, 42.76 after rounds 1 to 4, level with
FedAvg SFT at 4 rounds (+0.19, p 0.85); the method is 6.00 above it
(155 questions against 63, p 3.9e-10). Table 3 and Table S5 are
complete; the paper has 1 `??` left (Table 6). `bird_a05_sft/round_1`
is 38.59, level with alpha 0.1 (38.85, p 0.73). The worker runs the
alpha 0.5 line: rounds 2 to 4 of FedAvg SFT (about 3 h each), then
`bird_a05_k2` rounds 1 and 2; the line ends near the evening of
2026-12-03 (about 23 h, estimate). Peak reserved 19.85 GiB (FedProx)
and 19.86 GiB (alpha 0.5 round 1).

Read 2026-12-02, 05:30 (`fedicl-sql` `b7b4be94`, published 03:29), BIRD
dev (`LAB_LOG.md`, same time): `bird_central` is finished. Centralized
SFT is 43.68, 43.81 and 43.29 after epochs 1 to 3 (peak reserved 19.80
GiB); the paper prints epoch 3, as on Spider. The method is 5.47 above
it (167 questions against 83, p 1.2e-7) and it is 0.72 above FedAvg SFT
(p 0.49): the method is above centralized SFT on both benchmarks now,
and the text says so. Next in the file is `bird_prox` (4 rounds, about
11.5 h, estimate), taken by the worker after 03:29 if it runs; its
round 1 publishes near 06:30 (estimate). Not confirmed: step 1 of `Run
now` shows the task the worker holds.

Queued 2026-12-01 (owner; `fedicl-sql` `6297dbb0`, pushed): two more
training seeds of the two main BIRD rows, `bird_sft_s1`, `bird_k2_s1`
and `bird_sft_s2`, `bird_k2_s2` (44 tasks). Each is the commands of
`bird_sft` (rounds 1 to 4) and `bird_k2` (rounds 1 and 2 from FedAvg
SFT round 2 of the same seed) with `--seed`, the roots, the stage
labels and the arm names changed. They stand last in the file, after
the line of 10 clients: about 28 h a seed, 56 h in all on one card
(estimate). No restart: the worker rereads the queue before each task.

Read 2026-11-30, 23:57 (`fedicl-sql` `31793cbc`, published 23:54), BIRD
dev (`LAB_LOG.md`, same time): the IID line on BIRD is finished. The
method on the IID clients is 46.41 at 3 rounds and 48.37 at 4 rounds:
3.65 above IID FedAvg SFT at 3 rounds (p 0.00013) and 5.87 above it at
4 rounds (160 questions against 70, p 2.8e-09); level with alpha 0.1 at
each round (46.22, 48.76; p 0.87, 0.67). Table 6 has its IID row
(42.50, 48.37, +5.87). `bird_local/client_5` has published no epoch
since 17:21 (an epoch took 12 to 31 min on the other clients): its
worker has likely stopped, failed or closed. Not confirmed: step 1 of
`Run now` shows both cards. Owner, 2026-12-01: `bird_local/client_5`
runs; one card only. Queue reordered the same day (`fedicl-sql`
`584f568c`, pushed): after client 5 come `bird_central/sft` and
`bird_prox`, the last rows of Table 3, Fig. 3 and Table S5 (about 22 h
on one card with client 5, estimate), then the alpha 0.5 lines of Table
6. No restart: the worker rereads the queue before each task.

Read 2026-11-30, 16:45 (`fedicl-sql` `3508de3c`, published 16:26), all
on BIRD dev (`LAB_LOG.md`, same time). `bird_iid_sft/round_4` is 42.50,
level with alpha 0.1 at round 4 (42.57; p 1.0): the FedAvg SFT cell of
the IID row of Table 6 is filled, and its line waits for `bird_iid_k2`
rounds 1 and 2. Local SFT at epoch 3: client 1 34.81, client 2 37.68,
client 3 38.98, client 4 34.16 (read 18:16, `d4eaf1b3`); FedAvg SFT at
4 rounds is 3.59 to 8.41 above each (p 0.00019 or lower) and the method
9.78 to 14.60 above. Client 5 is left (runs since 17:21; near 20:00,
estimate); `bird_local_k2` stays parked so far
(no client within 2 points of 42.57). One chain has published since
13:06, and it passed over `bird_iid_k2/round_1` (ready, earlier in the
file): that task is held by the other worker since about 12:18, a
round of about 7 h 50 min that publishes at its end, near 20:10
(estimate), or it failed. Not confirmed: step 1 of `Run now` shows it.

Read 2026-11-30, 12:50 (`fedicl-sql` `f95ac4f1`, published 12:18; suite
scored on the Mac, `68a66c87`): `bird_k0/round_4`, the BIRD line
without warm-up rounds at 4 total rounds, is 45.70 on BIRD dev and
37.87 on the generated suite. Against the method (48.76; 41.59): 3.06
below under EX (p 0.0021) and 3.72 below under the suite (p 0.00015).
Against FedAvg SFT (42.57; 36.70): 3.13 above under EX (p 0.0047) and
1.17 above under the suite (p 0.29). The suite rejects 17.1% of its
EX-correct predictions (the method 14.7%, FedAvg SFT 13.8%, the
pretrained model 17.0%). By the rule of 06:55 BIRD dev joins the
4-round statements, and the paper is updated: the row "No warm-up
rounds" stands in the block of 4 rounds of Table 4 and Table S6, on
both benchmarks; Sections 5.3 and 5.5, the Discussion, the abstract,
the introduction and the conclusion state the warm-up rounds after 4
rounds (`LAB_LOG.md`, same time). The line `bird_k0` is finished.
Since 03:41 (`bird_iid_sft/round_3`) only this line has published: no
row of `bird_iid_sft`, `bird_local` or another line came in 8.5 h, so
one card seems to have no worker (step 1 of `Run now` shows it).

Queued 2026-11-30, 08:14 (owner; `fedicl-sql` `6bb25431`, pushed):
`bird_prox`, FedProx SFT rounds 1 to 4 on the BIRD clients of the main
split, a fifth baseline of Table 3 (BIRD block). It is the line of
`bird_sft` with `--client-prox-mu 0.01` (the default of the OpenFedLLM
code) and its own root, stage labels and arm names; it stands after
`bird_central` and before the line of 10 clients. About 11.5 h
(estimate). No restart: a worker reads it at its next pull. Not
confirmed: at 08:14 the last publication was that of 04:47, 3 h 27 min
earlier, although `bird_iid_sft/round_4` (about 2 h 55 min) and the
epochs of `bird_local` (23 min each) were ready; step 1 of `Run now`
shows whether both cards have a worker.

Read 2026-11-30 morning (`fedicl-sql` `6e216115`, published 04:47):
`bird_k0/round_3`, the BIRD line without warm-up rounds at 3 total
rounds, is 45.31 on BIRD dev: 0.91 below `bird_k2/round_1` (46.22;
p 0.42) and 1.63 above `bird_sft/round_3` (43.68; p 0.15). On the
generated suite (scored on the Mac, `df934cc4`) it is 36.83: 2.22 below
the method (39.05; p 0.034) and 0.39 below FedAvg SFT (37.22). Round 4 of the line was queued on it and is read above.
Also read: `bird_iid_sft/round_3` is 42.76 on BIRD dev
(`9ee9371d`, 03:41; alpha 0.1 at round 3: 43.68).

Two cards ran at once on the evening of 2026-11-29 (read from the
publication times; step 1 of `Run now` asks for the status). Read at
22:30 (`LAB_LOG.md`): `bird_iid_sft/round_1` is 38.46 on BIRD dev
(`cd8a8518`), level with alpha 0.1 (38.85, p 0.56), peak reserved 19.84
GiB; `bird_local/client_1` is 34.94 and 35.66 after 1 and 2 epochs
(`327a519a`, `566061ef`), 6.91 below FedAvg SFT at 4 rounds;
`iid_sft/round_3` is 76.20 on Spider test (`54cd91b5`), 1.49 above
alpha 0.1 at round 3 (p 0.0090), the last row of the Spider IID line.
Read at 01:15 on 2026-11-30 (`fedicl-sql` `69a80476`):
`bird_local/client_1` is 34.81 after 3 epochs (`d2416af7`), and
`bird_iid_sft/round_2` is 41.40 on BIRD dev (`69a80476`; alpha 0.1 at
round 2: 42.70). Not confirmed: what the two cards run now.

Since 2026-11-29 evening (owner): the federated setups of Table 6 run
on BIRD, the main dataset (`fedicl-sql` `0d98fb7c`). The Spider IID
line stops after `iid_sft/round_3` (kept for information, no table);
its round 4, `iid_k2` and the Spider alpha 0.5 lines are parked. In
their places: `bird_iid`, `bird_a05` and, last and optional,
`bird_a05k10`, the BIRD line with only the split changed. A worker
reads the new queue at its next pull (each publication pulls).

The BIRD rounds ran longer than estimated (`bird_rft/round_2` about
8.1 h against 6 h), so the hours below are likely low.

Order revised 2026-11-28 (owner; `LAB_LOG.md`): the paper meets what
CMC publishes, not a stricter bar (`JOURNAL_BAR.md`, sections 2 and 3).
The file runs federated DPO as published on Spider, then the DPO + NLL
rounds with the clients pooled on Spider (the centralized run of the
method's own rounds, which federated papers print beside the method),
then the third model (DeepSeek-Coder-1.3B on Spider). After them, since
the night of 2026-11-28 (owner), what can still decide the paper comes
first: the IID line on BIRD, Local SFT on BIRD (whether federating
pays for a client, the premise of the setting), the alpha 0.5 line of 5
clients on BIRD (the setups are required by the journal and have no
number yet); then centralized SFT on BIRD, an upper-bound reference
(since 2026-12-01, owner, centralized and FedProx SFT run before the
alpha 0.5 line, to close Table 3 first); the
BIRD setup of 10 clients is last and optional (its row leaves Table 6 if
no card is free for it); since 2026-11-30 (owner) FedProx SFT on BIRD
stands before it, after centralized SFT. Nine lines are parked in `fedicl-sql/queues/parked.toml`,
ready if a reviewer of the journal asks (list at the end of `Running
and queued`). The worker reads `queues/active.toml` alone, so parking,
unparking and reordering need no new key and no restart.

File order of what is left (order of 2026-11-28, revised that night;
hours are estimates; a second card takes the first ready task the other
does not hold):

| Order | Tasks | Cells it fills | About |
|---|---|---|---|
| 0 | `sft_prefset` rounds 3 and 4, `bird_sft_prefset` rounds 3 and 4, each with its evaluation | Table 4: FedAvg SFT at the settings of the DPO + NLL rounds (both rounds printed) | done 2026-11-28 22:58 (all four rows read) |
| 1 | `feddpo/round_2` with its evaluations (test, dev) | Table 3, Spider: FedDPO | done 2026-11-29 02:13 (73.31 test, 72.05 dev) |
| 2 | `pooled_k2` rounds 1 and 2 with their evaluations, `pooled_dev/*` (Spider dev) | Table 4, Spider: Clients pooled (the DPO + NLL rounds at one site, no aggregation) | done 2026-11-29 04:23 (77.08, 78.95 test) |
| 3 | `deepseek13b_sft` rounds 3 and 4, `deepseek13b_k2/round_2`, their rows on Spider dev and the variant sets (`deepseek13b_dev/*`, `deepseek13b_var/*`) | Table 5, Spider: DeepSeek-Coder-1.3B, the third model | done 2026-11-29 11:44 (76.20 against 70.80) |
| first | `bird_k0/round_3` with its evaluation (queued 2026-11-29 night) | Table 4, BIRD: No warm-up rounds, 3 rounds; Table S6 under test-suite accuracy | done 2026-11-30 04:47 (45.31; suite 36.83) |
| first | `bird_k0/round_4` with its evaluation (queued 2026-11-30) | Table 4, Table S6, Table 7 and Table S7, BIRD dev: no warm-up rounds at 4 rounds, EX and test-suite accuracy | done 2026-11-30 12:18 (45.70; suite 37.87) |
| 4 | `bird_iid_sft` rounds 1 to 4, `bird_iid_k2` rounds 1 and 2 | Table 6, BIRD: IID | done 2026-11-30 23:54 (42.50 against 48.37 at 4 rounds) |
| 5 | `bird_local/client_5` (clients 1 to 4 done 2026-11-30 17:21: 34.81, 37.68, 38.98, 34.16 at epoch 3) | Table 3, BIRD: Local SFT (mean, lowest and highest client) | done 2026-12-01 22:00 (client 5: 39.50) |
| 6 | `bird_central/sft` (before the alpha 0.5 lines since 2026-12-01, owner) | Table 3, Fig. 3, BIRD: centralized SFT (upper-bound reference) | done 2026-12-02 03:29 (43.29 at epoch 3) |
| 7 | `bird_prox` rounds 1 to 4, each with its evaluation (queued 2026-11-30; before the alpha 0.5 lines since 2026-12-01, owner) | Table 3, BIRD: FedProx SFT (mu 0.01); Table S5: its test against the method | done 2026-12-02 16:35 (42.76 at 4 rounds) |
| 7b | `bird_a05_sft` rounds 1 to 4, `bird_a05_k2` rounds 1 and 2 | Table 6, BIRD: alpha 0.5, 5 clients | running: round 1 done 19:30 (38.59); about 23 h left |
| 8 | `bird_a05k10_sft` rounds 1 to 4, `bird_a05k10_k2` rounds 1 and 2 (optional: runs only if a card is free) | Table 6, BIRD: alpha 0.5, 10 clients; the row leaves the table if it does not run | 28 h |

About 23 GPU hours left on 2026-12-02 at 19:45 for row 7b, 51 h with row 8, then 56 h for the two seeds of row 54 (estimate; BIRD rounds have run 10 to 20% over their estimates): on one card, the wall time. The parked
lines are 74.5 h.

The manuscript does not wait for any of them: it is
completed with placeholders and marked guesses (`AGENTS.md`, Writing).

Read 2026-11-28 on BIRD dev (`LAB_LOG.md`): at 4 rounds the method
(48.76) is 3.26 above FedDPO (45.50, p 0.00014) and 3.52 above RFT
(45.24, p 5.2e-05); at 3 rounds 1.24 above FedDPO (44.98, p 0.17).
Without the NLL term the BIRD round still rises over its start, unlike
Spider; the term is not separated in EX on BIRD. Under the generated
test suite of BIRD dev FedDPO at 4 rounds is level with FedAvg SFT
(37.61 against 36.70, p 0.42) and 3.98 below the method (p 6.8e-06).


Dataset roles (owner, 2026-11-25; `RESEARCH_STATE.md`, section 3.4):
BIRD is the main dataset (the main rows, every baseline, the ablations
of the parts; a second student model on BIRD is parked since
2026-11-28), Spider carries the breadth rows
(the other models, the variant sets, test-suite accuracy). Since
2026-11-29 (owner) the federated setups run on BIRD too. A new row is queued on the set its role names. The parked
lines and the rows no longer planned are listed under the table of
`Running and queued`, ready if a reviewer asks.

Earlier status (2026-11-24): The workers run (owner): the
Spider dev rows by round are published (`68c38e28`). At 4 rounds k = 2
is the highest on Spider dev under EX (77.66) and test-suite accuracy
(70.41), so k is chosen on dev (`LAB_LOG.md`, 2026-11-24). Queued
`9976390e` and `d6aa4ad7`, the method rows first: re-aggregation, FedAvg SFT rounds 5 and 6, `bird_k2/round_2`
and its fixed twin, federated DPO as published at 4 rounds, RFT round 2;
then the pooled line, the other sets and DeepSeek as before; last the
BIRD federated DPO baseline and the IID line. A worker started before
`9976390e` gets the new order at its next publication. Strict labels
are closed (77.27 against 77.46 on test, p 0.76). Which task each card
runs now is not known here.
Read between 17:30 and the stop (`LAB_LOG.md`, 2026-11-23):
`qwen05b_k4/round_1` (18:22): 65.49 on Spider test, 1.40 above its
start (p 0.058) and 1.30 above FedAvg SFT at 5 rounds (p 0.075), not
above the rows from round 2 (65.86, 66.19). The 0.5B rows on Spider
dev (18:12, 18:25): FedAvg SFT rounds 3 to 7 are 58.99, 59.77, 59.48,
59.28, 58.03; the method from round 2 is 63.35 and 65.09, 5.32 above
FedAvg SFT at 4 rounds (p 1.1e-06) and 5.80 above round 6; one DPO +
NLL round from round 4 gives 63.15 and from round 6 62.57. An early
start is at least as good as a late one on both sets, so k = 2 stands
for the 0.5B. The pair read from the BIRD-trained start (17:50): on
the Spider clients it samples like the base student (5,864 mixed and
973 all-wrong questions; base 5,951 and 1,074; FedAvg SFT round 2 on
Spider 5,192 and 573). The prefix probe (17:30): 57% to 88% of the
all-wrong questions get a correct sample, mostly the gold SQL. Running
(expected, not confirmed): `pooled_k2/round_1` on GPU 1 since about
18:12, `deepseek13b_sft/round_3` on the other card since about 18:25.
FedAvg SFT round 7 of the 0.5B (16:53): 64.32 on Spider test. `deepseek13b_k2/round_1` is read
(08:34): 75.08 on Spider test, 5.26 above its start, FedAvg SFT round 2
(192 questions against 79, p 5.0e-12); FedAvg SFT round 3 of this
model, the row at equal rounds, is not published. The Spider line of Qwen2.5-Coder-0.5B is
finished: at 4 rounds the method is 66.19 on Spider test and FedAvg SFT
64.09 (01:08), 2.10 above it (149 questions against 104, p 0.0056); at
3 rounds 65.86 against 62.69 (+3.17, p 1.3e-05). The gap narrows: the
second DPO + NLL round adds 0.33 (p 0.62) and FedAvg SFT round 4 adds
1.40 (p 0.0059), still rising. The card runs the line of
DeepSeek-Coder-1.3B: FedAvg SFT rounds 1 and 2 are 64.00 and 69.82
(02:56, 04:43). The next task is `deepseek13b_k2/round_1`: expected to
run since 04:43, not confirmed.
`bird_sft/round_4` is read (12:40): 42.57 on BIRD dev, 1.11 below round
3 (p 0.068), and the method at 3 rounds is 3.65 above it (p 0.0001).
DeepSeek-Coder-1.3B: its first probe and base row (EX 0.00, 12:55) ran
with a tokenizer that dropped every space and newline and are not
results. Fixed in code `58cd89f7`; the line is queued again as
`deepseek13b` (`e694b9fe`, 16:12) with its tokenizer from the model's
`tokenizer.json` and a length limit of 8,704; on that code its row
without training is 55.85 (16:41) and its 4 longest rows train in 8.29
GiB reserved. `bird_k2/round_1` is published (09:28,
evaluation 09:34): one DPO + NLL round from FedAvg SFT round 2 is 46.22
on BIRD dev, 2.54 above FedAvg SFT at 3 rounds (125 questions against
86, p 0.0087) and 3.52 above its start (p 0.0003): the first gain over
FedAvg SFT at equal rounds from an SFT start that is separated on BIRD,
at the k of the best Spider line. `bird_sft/round_3` (01:35): 43.68, 0.98 above round 2
(p 0.11). The worker takes `bird_sft/round_4` next in file order, the
last queued row: not confirmed, and nothing of it is published at
09:53. `bird_k0_goldnll/round_2` (2026-11-21, 22:48):
42.37, 0.65 below the same round without the gold rows (p 0.43); the
one-loss form is not kept. Hint probe and control (17:21,
18:05): on clients 1, 3 and 4, 31.7% of the all-wrong questions of
`bird_k0/round_2` hold a correct sample with the hint and 10.4% without
it; the hint adds 21.4 points (interval 19.0 to 23.7), and 65% have none
in either draw.
Last results:
DeepSeek-Coder-1.3B on Spider test, FedAvg SFT round 2 69.82
(2026-11-23, 04:43), round 1 64.00 (02:56);
Qwen2.5-Coder-0.5B on Spider test, FedAvg SFT round 4 64.09 (01:08),
DPO + NLL round 2 from FedAvg SFT round 2 66.19 (2026-11-22, 23:14),
FedAvg SFT round 3 62.69 (21:28), DPO + NLL round 1 from FedAvg SFT
round 2 65.86 (19:22), FedAvg SFT round 2 60.60 (16:46),
round 1 58.13 (14:45), without training 54.40 (12:55);
DeepSeek-Coder-1.3B without training 55.85 (16:41);
`bird_sft/round_4` on BIRD dev 42.57 (12:40);
`bird_k2/round_1` on BIRD dev 46.22 (2026-11-22, 09:34);
`bird_sft/round_3` 43.68 (01:35);
`bird_k0_goldnll/round_2` 42.37 (22:48);
`bird_k0/round_2` 43.02, `bird_fixed/round_2` 40.81 (15:07);
the six Spider rows on Spider dev, Syn, Realistic and DK (15:33). After
one DPO + NLL round on BIRD 3,017 of the 9,428 questions have no correct
sample (4,035 before it, 3,220 after one FedAvg SFT round), and round 2
trains on 8,840 pairs (round 1: 9,714).
Centralized SFT ends at 3 epochs (owner, 10:55): 75.08, 75.73, 75.03;
epoch 4 was stopped in training and is not used.

Spider test by total rounds trained:

| Total rounds | FedAvg SFT | 3 SFT rounds then DPO (k = 3) | 2 SFT rounds then DPO (k = 2) | DPO from the base student (k = 0) | k = 0 with gold | Centralized SFT (epochs) |
|---|---|---|---|---|---|---|
| 1 | 72.43 | | | 75.87 | 76.67 | 75.08 |
| 2 | 74.10 | | | 77.18 | 75.73 | 75.73 |
| 3 | 74.71 | | 77.46 | 77.69 | | 75.03 |
| 4 | 74.71 | 77.97 | 78.20 | 78.02 | | |

Settled on Spider: DPO + NLL with execution labels on the model's own
samples, 2 random pairs per question (3.3 to 3.5 above FedAvg SFT at 4
rounds; without the NLL term 73.59; NLL on correct samples alone 75.87
against 77.46). No gain on Spider: nearest pairs, wrong-result rejects
first, on-policy rounds over fixed pairs (78.20 against 78.02, with
3,354 pairs against 8,026), the FedAvg SFT stage (k = 0, 2, 3: 78.02,
78.20, 77.97), gold as chosen (round 2 falls: 75.73 against 77.18).
On Spider dev (1,034 rows, no round or setting chosen there) the same
adapters give FedAvg SFT 75.15, k = 0 77.27 (+2.12, p 0.08), k = 2 77.66
(+2.51, p 0.02), the fixed-pair line 76.21, centralized SFT 73.02. On
Spider-Syn, Realistic and DK k = 0 is 3.00, 3.54 and 7.47 above FedAvg
SFT (p 0.024, 0.063, 2.4e-5) and k = 2 3.87, 2.75 and 3.92 (p 0.0006,
0.10, 0.017; `LAB_LOG.md`). On test-suite accuracy (dev, Syn, Realistic;
read on the Mac with the project's judge, not committed) k = 0 is level
with FedAvg SFT (p 0.58, 0.76, 0.40) and k = 2 is 2.42, 3.67 and 3.34
above it (p 0.027, 0.0004, 0.036): there the gain needs the SFT stage
(`LAB_LOG.md`, 2026-11-21).

The other student models on Spider test (owner, 2026-11-22; k = 2 is
the k of the 1.5B, not chosen again):

| Total rounds | Qwen 0.5B, FedAvg SFT | Qwen 0.5B, 2 SFT rounds then DPO (k = 2) | DeepSeek 1.3B, FedAvg SFT | DeepSeek 1.3B, k = 2 |
|---|---|---|---|---|
| 0 | 54.40 | | 55.85 | |
| 1 | 58.13 | | 64.00 | |
| 2 | 60.60 | | 69.82 | |
| 3 | 62.69 | 65.86 | | |
| 4 | 64.09 | 66.19 | | |

The 0.5B is 13.7 below the 1.5B without training and 14.3 below after
one round (+3.73 for the round, p 7e-6; the 1.5B +4.38). Its execution
errors do not fall in round 1 (469 to 476; the 1.5B 287 to 215). Round
2 adds 2.47 (p 6.2e-5). The DPO + NLL round from round 2 adds 5.26
(p 1.9e-12; the same step on the 1.5B 3.36), on every hardness level,
with execution errors from 429 to 304 and wrong results from 417 to
429. FedAvg SFT round 3 adds 2.09 (p 5.3e-05; execution errors 429 to
392): at 3 rounds the method is 3.17 above FedAvg SFT (154 questions
against 86, p 1.3e-05; the 1.5B 2.75), on every hardness level. FedAvg
SFT has not flattened on this model (+3.73, +2.47, +2.09 a round; the
1.5B +4.38, +1.67, +0.61, 0). At 4 rounds the method is 2.10 above it
(149 against 104, p 0.0056; the 1.5B 3.49): FedAvg SFT round 4 adds
1.40 (p 0.0059) and the second DPO + NLL round 0.33 (p 0.62; 4,810
pairs against 8,328, client updates with cosine 0.02 to 0.09 against
0.27 to 0.34, as on the 1.5B). The gain holds at equal rounds and
narrows; the level FedAvg SFT reaches on this model is not measured
(`LAB_LOG.md`, 2026-11-23).

DeepSeek-Coder-1.3B: FedAvg SFT adds 8.15 and 5.82 in rounds 1 and 2
(p 1.4e-12, 8.1e-15). Round 1 moves it to the form of the gold SQL
(exact match 15.37 to 51.14): wrong results 796 to 433, execution
errors 152 to 340, then 218 after round 2. Its DPO + NLL round starts
from a FedAvg SFT that rises faster than the 0.5B's did (+5.82 against
+2.47 in round 2).

Open, read on BIRD: what the method does with the questions that have
no correct sample (Spider 12%, BIRD 42.8% of the questions for the base
student, 34% after one SFT round, 28.6% after two, 32% after one DPO +
NLL round). BIRD
dev so far:

| Total rounds | FedAvg SFT | 2 SFT rounds then DPO (k = 2) | 1 SFT round then DPO (k = 1) | DPO from the base student (k = 0) | k = 0, round 2 on fixed pairs | k = 0, gold as the chosen side | k = 0, round 2 with NLL rows on the gold SQL |
|---|---|---|---|---|---|---|---|
| 0 | 29.47 | | | | | | |
| 1 | 38.85 | | | 41.85 | | 39.24 | |
| 2 | 42.70 | | 44.26 | 43.02 | 40.81 | | 42.37 |
| 3 | 43.68 | 46.22 | | | | | |
| 4 | 42.57 | | | | | | |

FedAvg SFT has its best round at 3: round 4 is 1.11 below it (30
questions fixed, 47 broken, p 0.068; on the moderate ones 5 against 17,
p 0.017) and level with round 2. k = 2 at 3 rounds is 3.65 above FedAvg
SFT at 4 rounds (133 questions against 77, p 0.0001).
At 3 rounds k = 2 is 2.54 above FedAvg SFT (p 0.0087), 1.96 above k = 1
at 2 rounds (p 0.031) and 3.19 above k = 0 at 2 rounds (p 0.0025). From
FedAvg SFT round 2 the DPO + NLL round fixes 135 answers and breaks 81,
the third SFT round 45 and 30; execution errors go from 286 to 102,
wrong results from 593 to 723.
At 2 rounds no line is separated from FedAvg SFT: k = 0 is +0.32 (p
0.80), k = 1 +1.56 (p 0.13), and k = 0 is 1.24 below k = 1 (p 0.19). The
second DPO round adds 1.17 where the second SFT round adds 3.85. The
third SFT round adds 0.98 (45 questions fixed, 30 broken, p 0.11):
FedAvg SFT slows on BIRD as it did on Spider (+1.67, +0.61, 0), and
k = 1 at 2 rounds is level with it at 3 rounds (126 against 117
questions, p 0.61; on the moderate ones 50 against 29, p 0.024).
On-policy rounds are 2.21 above fixed pairs (p 0.008), kept by the rule;
the fixed line falls from its round 1. NLL rows on the gold SQL of the
3,017 all-wrong questions, in the same round as the pairs, are 0.65
below the round without them (59 questions fixed, 69 broken, p 0.43)
and 1.89 below k = 1 (p 0.045): not kept. On BIRD the gold SQL has
helped as an SFT stage before the DPO rounds and in neither form tried
inside them.

By official difficulty at 2 rounds (simple 925, moderate 464,
challenging 145; read from the committed predictions, `LAB_LOG.md`,
2026-11-21): FedAvg SFT 50.49 / 31.25 / 29.66, k = 0 50.70 / 35.13 /
19.31, k = 1 50.38 / 37.07 / 28.28, k = 0 with the gold rows 49.73 /
33.41 / 24.14; FedAvg SFT at 3 rounds 51.57 / 32.54 / 28.97, k = 2 at 3
rounds 53.08 / 36.85 / 32.41 (above FedAvg SFT on all three, the
moderate one separated: 41 questions against 21, p 0.015). k = 0 is
below FedAvg SFT on the
challenging questions (3 against 18 questions, p 0.0015); k = 1 is above
it on the moderate ones (51 against 24, p 0.0024) and level on the
others. The gold rows bring back part of the challenging level (8
against 1 question over k = 0, p 0.039) and lose on the two others.

k = 0 at 1 round is 3.00 above FedAvg SFT, exact McNemar p 0.005 (152
questions fixed, 106 broken): kept by the rule, as on Spider (+3.44 at 1
round). k = 1 at 2 rounds is 1.56 above, p 0.13 (127 fixed, 103 broken):
not separated. Both rounds cut the execution errors (371 to 211, 285 to
120) and leave more wrong results (566 to 673, 593 to 727). Gold as
chosen for the 4,035 all-wrong questions is 2.61 below k = 0 without it,
p 0.007 (86 fixed, 126 broken; execution errors 211 to 76, wrong
results 673 to 827), and 0.39 above FedAvg SFT, p 0.76: not kept, as on
Spider, where it fell at round 2. A BIRD round with samples takes about 8 h (sampling 27
min, labels 3 h 06 min, training 4 h 17 min). Of the labels, 2 h 03 min
are SQL run again alone after meeting the 30 s under load, on clients 1,
2 and 5 (`LAB_LOG.md`, 2026-11-21). From code `0910b84f` a label step
runs them after its other questions, 4 at a time (labels about 1.5 h,
estimate; measured in `bird_k2/round_1`: 2 h 39 min of labels in a round
of 7 h 50 min). The server has that code: the result commit of 06:50 sits on
it. `bird_k0/round_2` does not measure the change: its sampling ran in
three calls, two of them stopped, and client 1 was labelled on the code
before it (`LAB_LOG.md`, 2026-11-21). Golds on the 30 s budget in that
round: 72, against 50 in `bird_k1/round_1`; the `SQL budget` lines of
its log say whether the second runs 4 at a time cost them.

| GPU | State | Known from |
|---|---|---|
| one card | the worker on the whole queue; `iid_sft/round_3` expected since about 16:29 (not confirmed; which card is not known) | result commits of 2026-11-29: one chain from 06:35 to 16:29 (`deepseek13b_sft/round_4`, the DeepSeek dev and variant rows, `iid_sft` rounds 1 and 2) |
| the other card | no worker seen since 06:35 at the latest (not confirmed) | tasks ready from 06:35 waited until the chain reached them |

## Run now

1. The status of the queue (read-only, a few seconds). Send back what
   it prints, and the last `DONE queue` or `STOP queue` line on the
   window of each card. If one card has no worker, start it with step 2
   or 3 (the line of that card).

   ```powershell
   & { $ErrorActionPreference='Stop'; $env:PYTHONUTF8='1'; $tmp='D:\phungthan\fediclkd\tmp'; New-Item -ItemType Directory -Force -Path $tmp | Out-Null; $env:TEMP=$tmp; $env:TMP=$tmp; uv run --no-sync python -m scripts.gpu_worker status; if ($LASTEXITCODE -ne 0) { throw 'Status failed' } }
   ```

2. GPU 0: the worker on the whole queue (no `--phase`); this line is
   for a card with no worker (step 1). It pulls first,
   takes the first ready task in file order that no other worker
   holds, publishes each round and each evaluation, and stops with
   `DONE queue` when nothing is left.

   ```powershell
   & { $ErrorActionPreference='Stop'; $env:PYTHONUTF8='1'; $tmp='D:\phungthan\fediclkd\tmp'; New-Item -ItemType Directory -Force -Path $tmp | Out-Null; $env:TEMP=$tmp; $env:TMP=$tmp; git fetch origin; if ($LASTEXITCODE -ne 0) { throw 'Fetch failed' }; git merge --ff-only origin/main; if ($LASTEXITCODE -ne 0) { throw 'Merge failed (a publication may be running: run the line again)' }; uv run --no-sync python -m scripts.gpu_worker run --gpu 0; if ($LASTEXITCODE -ne 0) { throw 'Worker stopped (see status)' } }
   ```

3. GPU 1: the same line with `--gpu 1`. The workers take, in file
   order: `server_lr/*` (about 1 h, estimate), `product_avg/*`
   (about 30 min, estimate), `fullft_cost/*` (about 2.5 h, estimate),
   then `bird_pooled_k2/*` (about 14 h, estimate). To run
   one phase alone, add `--phase server_lr` (or another phase name)
   after `--gpu 0`.

   ```powershell
   & { $ErrorActionPreference='Stop'; $env:PYTHONUTF8='1'; $tmp='D:\phungthan\fediclkd\tmp'; New-Item -ItemType Directory -Force -Path $tmp | Out-Null; $env:TEMP=$tmp; $env:TMP=$tmp; git fetch origin; if ($LASTEXITCODE -ne 0) { throw 'Fetch failed' }; git merge --ff-only origin/main; if ($LASTEXITCODE -ne 0) { throw 'Merge failed (a publication may be running: run the line again)' }; uv run --no-sync python -m scripts.gpu_worker run --gpu 1; if ($LASTEXITCODE -ne 0) { throw 'Worker stopped (see status)' } }
   ```

4. Send back, when they come:
   - which card runs, and the task its worker shows;
   - the `DONE queue` or `STOP queue` line of each worker;
   - from `server_lr/*`: the eight EX values on BIRD dev and, from
     each record under `audits/protocol_v2/reagg_slr_*`, the
     `update_norms` values (`average`, `scaled`,
     `average_over_mean_client`) and `average_same_as_round_global`
     (expected true);
   - from `product_avg/*`: the four EX values on BIRD dev and, from
     each record under `audits/protocol_v2/reagg_prod_*`, the
     `product_space` block and `average_same_as_round_global`;
   - from `fullft_cost/*`: the record
     `audits/protocol_v2/fullft_cost_probe/qwen05b_spider_a01_client4.json`
     (`runs`, `ratios_full_over_lora`, `failures`, `line`);
   - from `bird_pooled_k2/round_1`: the peak reserved VRAM and the
     `pairs from` line.

5. Any time, CPU only (a few minutes each), if not done yet: the pairs
   of the base student's round 1 samples by rejected outcome, and the
   wall times of the finished tasks. Send back the printed tables of the
   first.

   ```powershell
   & { $ErrorActionPreference='Stop'; $env:PYTHONUTF8='1'; $env:CUDA_VISIBLE_DEVICES=''; $tmp='D:\phungthan\fediclkd\tmp'; New-Item -ItemType Directory -Force -Path $tmp | Out-Null; $env:TEMP=$tmp; $env:TMP=$tmp; $a='audits/protocol_v2/fedpref_base_ddlrows_alpha01_s0'; uv run --no-sync python -m scripts.pair_composition --audit $a --round 1 --policy base --split-dir processed_data/protocol_v2/SPIDER/processed_train8659_dev1034/federated/alpha_0.1/k5; if ($LASTEXITCODE -ne 0) { throw 'Composition failed' }; uv run --no-sync python -m scripts.publish_results --message 'results: composition of the base student round 1 pairs per client' --paths "$a/pair_read/composition_r1_base.json"; if ($LASTEXITCODE -ne 0) { throw 'Publish failed (rerun if the worker was publishing)' } }
   ```

   ```powershell
   & { $ErrorActionPreference='Stop'; $env:PYTHONUTF8='1'; $env:CUDA_VISIBLE_DEVICES=''; $tmp='D:\phungthan\fediclkd\tmp'; New-Item -ItemType Directory -Force -Path $tmp | Out-Null; $env:TEMP=$tmp; $env:TMP=$tmp; git fetch origin; if ($LASTEXITCODE -ne 0) { throw 'Fetch failed' }; git merge --ff-only origin/main; if ($LASTEXITCODE -ne 0) { throw 'Merge failed (a publication may be running: run the line again)' }; uv run --no-sync python -m scripts.log_times; if ($LASTEXITCODE -ne 0) { throw 'log_times failed' }; uv run --no-sync python -m scripts.publish_results --message 'results: wall times of the finished queue tasks, read from their logs' --paths audits/protocol_v2/run_times; if ($LASTEXITCODE -ne 0) { throw 'Publish failed (rerun if the worker was publishing)' } }
   ```

## Running and queued

| # | Tasks | What it answers | About | State |
| --- | --- | --- | --- | --- |
| 60 | `fullft_cost/qwen05b_client4` with its publication | RQ3, measured: what LoRA saves a client against full fine-tuning in training time, peak VRAM and upload bytes; client 4 of the Spider split on Qwen2.5-Coder-0.5B, one FedAvg SFT round and one preference round on stored pairs, each with LoRA and with every weight trainable; nothing evaluated | about 2.5 h (estimate) | queued 2026-12-11 (`3c114efa`), after `product_avg` |
| 59 | `product_avg/*` (four re-aggregations in product space, each with its evaluation on BIRD dev and publications) | RQ2: does averaging the client products B·A, cut back to rank 16, differ from averaging A and B apart, in EX and in distance from the mean update, at 5 and 10 clients; the four rounds of `server_lr`, read against 45.76, 46.74, 49.22 and 41.46 | about 30 min (estimate) | queued 2026-12-11 (`3c114efa`), after `server_lr` |
| 58 | `server_lr/*` (eight re-aggregations at server learning rate 1.5 and 2, each with its evaluation on BIRD dev and publications) | whether a larger server step gives back what 10 clients lose (FedAvg SFT 44.65 to 41.46, the method 49.22 to 46.74 from 5 to 10 clients): the client adapters of `bird_a05k10_k2` rounds 1 and 2, `bird_a05_k2` round 2 and `bird_a05k10_sft` round 4 averaged again, no training; read against 45.76, 46.74, 49.22 and 41.46 | about 1 h (estimate) | running; read so far (`063ba903`, `1ee3d36d`): the 10-client line, preference round 1, 45.24 at 1.5 and 36.38 at 2, against 45.76 |
| 57 | `bird_pooled_k2/round_1`, `round_2`, each with its evaluation on BIRD dev and publications | what the federation costs the preference rounds on BIRD: the two rounds of `bird_k2` with the clients pooled into one, no aggregation; read against 46.22 and 48.76 on BIRD dev. With centralized SFT (43.29) and FedAvg SFT (42.57) it gives SFT and preference training, federated and at one site, on both benchmarks | about 14 h (estimate) | queued 2026-12-10 (`26a596c5`), after the three probes |
| 48 | `sft_prefset/round_3`, `round_4`, `bird_sft_prefset/round_3`, `round_4`, each with its evaluation and publications | how much of the gain over FedAvg SFT comes from the training settings: FedAvg SFT rounds 3 and 4 from FedAvg SFT round 2 at the settings of the DPO + NLL rounds (learning rate 5e-5, weight decay 1e-4, warm-up 0.1, LoRA dropout 0), run as private stages in their own roots (`fedavg_prefset_ddlrows_alpha01_s0`, `fedavg_bird_prefset_ddl_alpha01_s0`); against FedAvg SFT (Spider test 74.71, 74.71; BIRD dev 43.68, 42.57), the method (77.46, 78.20; 46.22, 48.76) and RFT (75.87; 44.39, 45.24) | about 10.5 h (estimate) | done 2026-11-28 (12:37 to about 22:58): round 3 Spider test 75.45 (`1d85aa58`), BIRD dev 43.16 (`2ec3679e`); round 4 Spider test 75.08 (`3a4a9a32`), BIRD dev 43.09 (`a87eea60`) |
| 46 | `bird_rft/round_2` with its evaluation | the method without its preference term at 4 rounds on BIRD: RFT round 2, samples drawn again from RFT round 1 (44.39), against `bird_k2/round_2` (48.76) | about 8.1 h (measured) | read 2026-11-28: 45.24, 3.52 below `bird_k2/round_2` (p 5.2e-05), 0.85 above its round 1 (p 0.14) |
| 38 | `bird_feddpo/*` | federated DPO as published on BIRD from FedAvg SFT round 2: round 1 without NLL on the round 1 samples of `bird_k2` (copied), round 2 on the same pairs and reference; against `bird_k2` at 3 and 4 rounds | about 9.7 h (measured) | read 2026-11-28: round 1 44.98 (1.24 below `bird_k2/round_1`, p 0.17), round 2 45.50 (3.26 below `bird_k2/round_2`, p 0.00014) |
| 36 | `feddpo/round_2` with its evaluations (test, dev) | federated DPO as published at 4 rounds (no NLL, round 1's pairs and reference) from FedAvg SFT round 2; round 1 is `decide/nonll` (73.59) | about 3 h (estimate) | read 2026-11-29: 73.31 on Spider test (`9f9aeb37`), 4.89 below `dpo_k2/round_2` (p 2.1e-12), 1.40 below FedAvg SFT round 4 (p 0.11); 72.05 on Spider dev (`cfa7dfd8`) |
| 28 | `pooled_k2/round_1`, `pooled_k2/round_2`, each with its evaluation and publications; `pooled_dev/*` (both rounds on Spider dev) | the centralized run of the method's own rounds: the two rounds of `dpo_k2` (1.5B, from FedAvg SFT round 2) with the clients pooled into one, no aggregation; read against 77.46 and 78.20 on Spider test. Level: the federated rounds keep the pooled level; pooled above: it is the upper bound | about 4 h left (estimate: round 1 took 3.5 h, round 2 taken as long, plus four evaluations) | read 2026-11-29: 77.08 and 78.95 on Spider test (`e8a423fc`, `06b493cb`; round 2 `8586e306`, 3,238 pairs), against 77.46 and 78.20 (p 0.63, 0.26): level; Spider dev 76.98 and 78.34 (`a4a12250`) |
| 22 | `deepseek13b_k2/round_1`, `deepseek13b_sft/round_3`, each with its evaluation and publications | DeepSeek-Coder-1.3B on Spider: the method at 3 rounds against FedAvg SFT at 3 rounds | 1 h 48 min a FedAvg round with its evaluation (rounds 1 and 2, between publications); the DPO round not measured, 2.5 to 3 h (estimate) | FedAvg SFT rounds 1 and 2 read (64.00, 69.82), `deepseek13b_k2/round_1` read (75.08); `deepseek13b_sft/round_3` read 2026-11-29: 70.80 (`1b227ac9`), the method 4.29 above it (p 2.0e-9) |
| 23 | `deepseek13b_k2/round_2`, `deepseek13b_sft/round_4` | the same at 4 rounds | 4 to 5 h (estimate) | read 2026-11-29: 76.20 (`64187e79`) against 70.80 (`04a21ef1`), 5.40 above (p 1.6e-13); FedAvg SFT round 4 equal to round 3 |
| 32 | `deepseek13b_dev/*`, `deepseek13b_var/*` | the DeepSeek-Coder-1.3B rows on Spider dev and on Syn, Realistic and DK (no training, FedAvg SFT rounds 1 to 4, DPO + NLL rounds 1 and 2) | about 1.5 h (measured: 10:22 to 11:44) | read 2026-11-29 (`7e6d438d`, `2856eb7d`): at 4 rounds the method 5.32, 4.26, 5.31 and 6.92 above FedAvg SFT on dev, Syn, Realistic and DK (p 3.0e-6 to 0.0028) |
| 39 | `iid_sft/round_1` to `round_3`, each with its evaluation | the 1.5B on the IID split of Spider (`iid/k5`), for information only (owner, 2026-11-29: the setups run on BIRD); round 4 and `iid_k2` parked | about 2 h left (estimate; rounds 1 and 2 trained 2 h 14 min and 2 h 15 min) | rounds 1 and 2 read 2026-11-29: 72.15 and 74.80 (`5b6d49fc`, `6a8fccdf`), level with alpha 0.1 (72.43, 74.10; p 0.59, 0.20), peak reserved 19.88 GiB; round 3 expected since about 16:29 (not confirmed) |
| 50 | `bird_iid_sft/round_1` to `round_4`, `bird_iid_k2/round_1`, `round_2`, each with its evaluation | the BIRD line on the IID split of BIRD train (`iid/k5`): FedAvg SFT against the method at 3 and 4 rounds, the second heterogeneity level | about 28 h (estimate: 4 FedAvg SFT rounds of about 2 h 55 min, DPO + NLL rounds as `bird_k2`, 7 h 50 min and about 6.5 h) | queued 2026-11-29 (`0d98fb7c`); FedAvg SFT rounds 1 to 4 read: 38.46, 41.40, 42.76, 42.50 on BIRD dev (`cd8a8518`, `69a80476`, `9ee9371d`, `3359f6b0`), round 4 level with alpha 0.1 (42.57, p 1.0); `bird_iid_k2` rounds 1 and 2 read 2026-11-30: 46.41 and 48.37 (`c584c55c`, `31793cbc`), 3.65 and 5.87 above IID FedAvg SFT at 3 and 4 rounds (p 0.00013, 2.8e-09), level with alpha 0.1 (p 0.87, 0.67); peak reserved 18.93 GiB |
| 49 | `bird_local/client_1` to `client_5` (curves `local_bird_ddl_alpha01_s0/client_c`) | does federating pay on BIRD: SFT of each client alone on its own rows, 3 epochs, the recipe, prompt and evaluation of `bird_central`, each epoch evaluated on BIRD dev; mean, lowest and highest client against FedAvg SFT (43.68, 42.57) and the method (48.76) | about 11.5 h (estimate) | read: clients 1 to 5 at epoch 3: 34.81, 37.68, 38.98, 34.16, 39.50 (`d2416af7`, `1686ec94`, `2158a276`, `c7b5a689`, `b90847de`), all below FedAvg SFT at 4 rounds (42.57); 12 to 31 min an epoch, peak 8.13 to 17.94 GiB |
| 51 | `bird_a05_sft/round_1` to `round_4`, `bird_a05_k2/round_1`, `round_2`, each with its evaluation | the BIRD line on `alpha_0.5/k5` of BIRD train: FedAvg SFT against the method at 3 and 4 rounds, a milder non-IID partition | about 28 h (estimate) | queued 2026-11-29 (`0d98fb7c`); round 1 read 2026-12-02: 38.59 (`dd03cbb4`), level with alpha 0.1 (38.85, p 0.73); peak reserved 19.86 GiB; rounds 2 to 4 and `bird_a05_k2` running |
| 45 | `bird_central/sft` | centralized SFT on the union of the BIRD clients, 3 epochs, each with its evaluation on BIRD dev | about 8.5 h (estimate) | read 2026-12-02: 43.68, 43.81, 43.29 at epochs 1 to 3 (`aad84a72`, `efc3eda7`, `fbef1fc5`); the method 5.47 above epoch 3 (p 1.2e-7) |
| 53 | `bird_prox/round_1` to `round_4`, each with its evaluation | a second supervised federated baseline on the non-IID main split of BIRD: FedProx SFT, the commands of `bird_sft` with `--client-prox-mu 0.01` (the default of the OpenFedLLM code, `config.py`), all four rounds trained (the term changes round 1 too), own root `fedprox_bird_base_ddl_alpha01_mu001_s0`; read against FedAvg SFT (38.85, 42.70, 43.68, 42.57) and the method (48.76) | about 11.5 h (estimate: 4 rounds of about 2 h 55 min with their evaluations) | read 2026-12-02: rounds 1 to 4 38.07, 41.66, 42.57, 42.76 (`87eeaca9`, `218e7752`, `633d3587`, `08669404`); level with FedAvg SFT at 4 rounds (+0.19, p 0.85); the method 6.00 above (p 3.9e-10); peak reserved 19.85 GiB |
| 52 | `bird_a05k10_sft/round_1` to `round_4`, `bird_a05k10_k2/round_1`, `round_2`, each with its evaluation | the same on `alpha_0.5/k10` of BIRD train: 10 clients against 5 at the same alpha | about 28 h (estimate; 10 clients over the same 9,428 rows) | queued 2026-11-29 (`0d98fb7c`); last in the file order, optional: it runs only if a card is free, and its row leaves Table 6 otherwise |
| 55 | `bird_nonll/*`, `nonll/*`, `rft/round_2` with its evaluations (test, dev) | the three empty cells of the ablation table at 4 rounds: the method without the NLL term on BIRD and on Spider (pairs and reference renewed, continuing `bird_feddpo` round 1 and `decide/nonll` round 1), and without the preference term on Spider (continuing RFT round 1); against `bird_k2/round_2` (48.76) and `dpo_k2/round_2` (78.20) | about 8 h, 3.5 h and 3.5 h (estimates) | queued 2026-12-03 (`9172a28f`) |
| 54 | `bird_sft_s1/*`, `bird_k2_s1/*`, then `bird_sft_s2/*`, `bird_k2_s2/*`: FedAvg SFT rounds 1 to 4 and DPO + NLL rounds 1 and 2 from FedAvg SFT round 2 of the same seed, with the evaluations of rounds 2 to 4 of FedAvg SFT and of both preference rounds | the two main BIRD rows over three training seeds (seed 0: 42.57 and 48.76 on BIRD dev at 4 rounds): the commands of `bird_sft` and `bird_k2` with `--seed` 1 and 2, own roots (`fedavg_bird_base_ddl_alpha01_s1`, `fedpref_bird_sftr2_p2_ddl_alpha01_s1`, the same with `_s2`), stage labels and arm names; the client split keeps its seed 42 | about 28 h a seed, 56 h in all (estimate) | queued 2026-12-01 (`6297dbb0`), last in the file order, after `bird_a05k10`; peak reserved expected as seed 0 (19.86 GiB FedAvg SFT, 18.90 GiB DPO + NLL, client 5) |
| 56 | `execfilter/bird_sft_4`, `bird_k2_2`, `spider_sft_4`, `spider_k2_2`, each with its publication | for the rebuttal notes (C28): does an execution filter at inference, without training, give FedAvg SFT the part of the method's gain that comes from fewer execution errors (BIRD dev: 75 of the method's 153 wins are execution errors of FedAvg SFT). Results to `experiments/exec_filter/results/`: predictions, per-question audit, EX and execution errors before and after | about 1 h (estimate: 10 to 15 min a BIRD row, about 5 min a Spider row, from the engine start of the vLLM evaluations, at most 2,660 samples a row against the 94,280 of a BIRD round sampled in 27 min, and the greedy SQL alone in 4 to 34 s a row on the Mac) | read 2026-12-09 (`de8d4bdc`, `cfb90638`, `77a936f1`, `4d4f9d37`): FedAvg SFT 42.57 to 46.74 (BIRD dev) and 74.71 to 78.25 (Spider test), the method 48.76 to 50.59 and 78.20 to 79.69; with the filter on both rows the method keeps 3.85 and 1.44 |
| 31 | `spider_sets_dev/*`, `spider_sets_var/*`, `qwen05b_var/*` | evaluations only, the rounds on the other Spider sets: the two ablation rounds of the 1.5B on Spider dev; the 1.5B rows by round and the ten 0.5B rows on Syn, Realistic and DK | about 2 h (estimate: 3 min a row on dev, 6 min on the three sets) | queued 2026-11-23 19:15 (`e425fa42`); `spider_sets_dev/*` committed; `spider_sets_var/*` and `qwen05b_var/*` not committed, parked on the evening of 2026-11-28 (owner: no cell of a table needs them); `pooled_dev/*` runs with `pooled_k2` (row 28) |
| 30 | `spider_dev/fedavg_r1` to `r3`, `spider_dev/k0_r1` to `r3`, `spider_dev/k2_r1`, `spider_dev/k3_r1`, `spider_dev/publish_rounds` | the 1.5B rows by round on Spider dev, so that the start of the DPO + NLL rounds (k = 0, 2, 3) reads on dev at every count of rounds; dev holds k = 0 and k = 2 at 4 rounds only (77.27, 77.66) | about 25 min, no training (estimate) | queued 2026-11-23 18:55 (`185d41cd`), first in the file. With `spider_dev/k3_r1` k is read on Spider dev at 4 rounds (k = 0, 2, 3); test-suite accuracy on the Mac after its publication |
| 33 | `reagg/*` | the FedAvg weights of a DPO round: `dpo_k2/round_1` (Spider) and `bird_k2/round_1` (BIRD) aggregated again by questions and equally from the saved client adapters (pairs: the round itself, a check); read against 77.46 / 75.05 and 46.22 | about 45 min, no training (estimate) | read 2026-11-24: no weighting separated from pair counts (within 0.51 on Spider test, dev and BIRD dev); pair counts kept |
| 40 | `sft_more/round_5`, `round_6`, each with its evaluations (test, dev) | does FedAvg SFT reach the method with more rounds: on Spider dev round 4 still gained 1.94 over round 3 (p 0.0045; on test 74.71 at both); read against the method at 4 rounds (78.20 test, 77.66 dev) | about 3 h (estimate) | round 5 read: 73.92 test, 74.18 dev, below round 4 on both; round 6 dropped by the owner (`c6d9720b`) |
| 34 | `bird_k2/round_2` with its evaluation | the method at 4 rounds on BIRD, against `bird_sft/round_4` (42.57) and round 3 (43.68) | about 8 h (estimate, round 1: 7 h 50 min) | read 2026-11-25: 48.76, 6.19 above `bird_sft/round_4` (p 4.6e-11) and 5.08 above round 3 (p 4.9e-08) |
| 35 | `bird_k2_fixed/round_2` with its evaluation | the on-policy part from an SFT start on BIRD: round 2 on round 1's pairs and reference, NLL kept, against `bird_k2/round_2`; continues `bird_k2`, samples nothing | about 4 h (estimate: `bird_fixed/round_2` trained 3 h 32 min) | read 2026-11-25: 46.15, 2.61 below `bird_k2/round_2` (p 0.0006) |

The rows above are in the file order of 2026-11-28 (revised that
night and on 2026-11-29); the first eight and the last five are read, and the parked rows
are listed below. The
BIRD setup lines (50 to 52) are the commands of `bird_sft` and `bird_k2`
with the split, the stage labels, the roots and the arm names changed
(`--n-clients 10` on the split of 10); a test of the code repository
checks that the resolved commands differ from those of the alpha 0.1
line in these alone and that the three splits hold the same rows. Measured between publications: `qwen05b_k4/round_1` with its
evaluation 1 h 29 min, a FedAvg SFT round of the 0.5B with its
evaluation 1 h 48 min.

Rows 17 to 23 (owner, 2026-11-22; rows 17 and 18, the 0.5B line, are
finished and logged): each model runs the line of
Qwen2.5-Coder-1.5B with the model changed: prompt `ddl_rows` through
the model's own chat template, the SFT recipe, FedAvg SFT rounds 1 to
4, DPO + NLL rounds 1 and 2 from FedAvg SFT round 2 (k = 2, the k of
the 1.5B, not chosen again per model), Spider test. They are read as
the 1.5B rows: the method against FedAvg SFT at 3 and at 4 rounds,
exact McNemar. One more difference for DeepSeek: its tokenizer gives
8,238 tokens for the longest training row (82 rows above 7,168, all on
client 3), so its length limit is 8,704; no row is cut or refused for
any model. The 0.5B's memory is measured (peak reserved 20.25 GiB on
client 3 in round 1). A task that fails stops the worker, the other
model's line included.

Open after these rows, not queued, for the 0.5B: FedAvg SFT round 8 and a
DPO + NLL round from a later round, only if round 7 of row 26 still
rises by more than 0.5 EX point.

The hinted round (owner's choice, not written): the hint adds 21.4
points of all-wrong questions with a correct sample over a second draw
without it, under the 25 proposed as the bar. The gold-row round is
read and did not keep the challenging level (24.14 against 29.66 for
FedAvg SFT), so by the table below the hint is the remaining form
inside a DPO round. One round with the hinted pairs from
`bird_k0/round_1` is about 4 h of training (estimate; sampling and
labels are done). It needs code (the pairs of the hinted samples joined
to the round's, trained under the prompt without the hint) and the
owner's yes to a second sampling prompt. Against it: the gold rows
covered all 3,017 questions and moved the challenging level by 7
questions net, the hint reaches about a third of them, and with an SFT
stage that level is already 28.28.

How the reads settle the method (BIRD dev, same total rounds, kept at
0.5 EX or more with McNemar p below 0.05):

| Read | If yes | If no |
|---|---|---|
| `bird_k1/round_1` above `bird_sft/round_2` | the method holds on BIRD from an SFT start; the line runs on, and the start from the best SFT round is queued | read: 44.26 against 42.70, p 0.13, a no by the rule with the difference on the method's side. Rows 4 to 6 decide; the line is not dropped |
| `bird_k0/round_2` at least equal to `bird_k1/round_1` | no SFT stage: the method is k = 0 on both datasets | read: 43.02 against 44.26, p 0.19, a no without a separation. The method on BIRD keeps an SFT stage, k as a value; which k is open until `bird_sft` rounds 3 and 4 are read |
| `bird_k0/round_2` above `bird_fixed/round_2` | on-policy rounds are a part of the method with a measured gain | read: 43.02 against 40.81, p 0.008: yes |
| `bird_k0_gold/round_1` above `bird_k0/round_1` (41.85) and `bird_sft/round_1` (38.85) | its round 2 is queued (on Spider the gold line fell there) | read: 39.24, 2.61 below `bird_k0/round_1` (p 0.007), 0.39 above `bird_sft/round_1` (p 0.76). Gold as chosen is not kept; the one-loss form below is the next try |
| `bird_k0_goldnll/round_2` above `bird_k0/round_2` (43.02), with the challenging level near that of FedAvg SFT (29.66; `bird_k0/round_2` 19.31) and the simple one not below 50.70 | the method routes a question by its samples in one loss: DPO + NLL where they are mixed, NLL on the gold SQL where all are wrong; rows after it run in that form, and whether it still needs an SFT stage is read against `bird_k1/round_1` (44.26) | read: 42.37, 0.65 below `bird_k0/round_2` (p 0.43); simple 49.73, moderate 33.41, challenging 24.14; 1.89 below `bird_k1/round_1` (p 0.045): a no. The SFT stage stays the way gold enters (k as a value); the hint is the remaining form inside a round |
| `bird_k2/round_1` above `bird_sft/round_3` (43.68) | read: 46.22, 2.54 above (125 questions against 86, p 0.0087): yes. The method holds at 3 rounds from an SFT start, at the k of the best Spider line (k = 2) | no gain over FedAvg SFT separated on BIRD at equal rounds |

Parked: ready if a reviewer asks (owner, 2026-11-28; hours are
estimates).

- Queue lines in `fedicl-sql/queues/parked.toml`, blocks unchanged; to
  run one, move it back into `queues/active.toml` after the tasks it
  needs:
  - `bird_local_k2/*`: the method run by each BIRD client alone, from
    its local SFT epoch 2 (after `bird_local`), 18 h. Decided when Local
    SFT on BIRD is read (owner, 2026-11-28 night): it enters the queue
    if the best client is within about 2 points of FedAvg SFT at 4
    rounds (42.57 on BIRD dev);
  - `bird_wrfirst/*`: BIRD, wrong-result rejects first, 5 h;
  - `bird_vote/*`: BIRD dev, a vote of 16 samples for FedAvg SFT round
    4 and the method, 2 h;
  - `spider_sets_var/*`, `qwen05b_var/*`: Spider-Syn, Realistic and DK,
    the 1.5B rows by round and the ten 0.5B rows, evaluations only, 2 h;
  - `iid_sft/round_4`, `iid_k2/*`, `a05_*`, `a05k10_*`: the federated
    setups on Spider (parked 2026-11-29, owner: they run on BIRD), 8 h,
    13 h and 13 h; the IID blocks go back after `iid_sft/publish_eval_3`.
- No queue lines yet (each needs its lines and the check of its
  resolved commands before it runs):
  - k = 3 on BIRD (one DPO + NLL round from `bird_sft/round_3`), 7 h;
  - DeepSeek-Coder-1.3B on BIRD (FedAvg SFT rounds 1 to 4, DPO + NLL
    rounds 1 and 2 from round 2; memory on BIRD to measure first),
    30 h;
  - `bird_k2/round_3` with `bird_sft/round_5` (where the method stops
    rising), 7 h and 3 h;
  - clients pooled on BIRD (the DPO + NLL rounds of `bird_k2` with the
    five clients as one), 16 h;
  - local SFT per client on Spider (curves
    `local_base_ddlrows_alpha01_s0/client_c` defined), about 7.5 h at
    3 epochs (an epoch of the five clients together about 2 h, plus 15
    evaluations);
  - FedProx SFT on Spider, 4 rounds (mu 0.01 as on BIRD), about 8.5 h (rounds
    as FedAvg SFT on Spider, 124 min of training each).

Also open, the
owner's choice: `bird_k1/round_2`; the round with hinted pairs. Not
proposed any more: gold rows for every
question (`LAB_LOG.md`, 2026-11-21: the gold rows raised the broken
answers). Every BIRD row is read by official difficulty as well as
overall (simple 925, moderate 464, challenging 145).

After the method is settled (owner, 2026-11-20; `RESEARCH_STATE.md`,
section 4, item 12): centralized DPO + NLL with the federated against
centralized gap.

Reading: a difference of about 0.2 EX is what running the same training
again gives. Open for the owner: round 2 of federated DPO as published
(no NLL, fixed pairs, fixed reference) for the baseline row, from the
start the method ends up with; on BIRD, the 350 golds that fail (kept
for FedAvg SFT as released) and the 184 on the 30 s budget (the relabel); a
copy of the adapters, samples, pairs and logs that exist on the server's
drive D only.

## Reference

All commands run from the `fedicl-sql` root on the server, as one
PowerShell line, and put temp files on drive D (`TEMP`, `TMP`, pytest
`--basetemp`); drive C is not used.

Read-only status of the queue:

```powershell
& { $ErrorActionPreference='Stop'; $env:PYTHONUTF8='1'; $tmp='D:\phungthan\fediclkd\tmp'; New-Item -ItemType Directory -Force -Path $tmp | Out-Null; $env:TEMP=$tmp; $env:TMP=$tmp; uv run --no-sync python -m scripts.gpu_worker status; if ($LASTEXITCODE -ne 0) { throw 'Status failed' } }
```

GPU work runs through one queue file, `fedicl-sql/queues/active.toml`:
every task (one command), what it needs first, in priority order. One
worker per GPU takes the first ready task and rereads the queue before
every task, so tasks pushed later run after a pull without a restart. A
change to the queue format (a new key) needs a worker restart after the
pull. Parked tasks are in `queues/parked.toml`, which no worker reads. Ctrl+C stops the worker and its running task; the start command
continues where it stopped and skips finished work. A failed task stops
the worker with `STOP queue: <task> failed: <last error line>` and the log
path (`.queue_state/logs/`); send that line back.

On the server, `artifacts/` still holds the adapters, samples and pairs of
the earlier setup. They stay where they are; new runs write to new roots.
