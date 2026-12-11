# FedExec-SQL: run queue

## Status

Read 2026-12-11, 17:00; queue changed 2026-12-11 (`fedicl-sql`
`c8601557`, pushed). One card only. `bird_pooled_k2/round_2` finished
training (`1ff3b408`, 16:47: 7,294 pairs from 3,647 questions, 55% of
samples correct against 33% in its round 1); its evaluation on BIRD dev
(`bird_pooled_k2/eval_2`, about 5 minutes) stood below the hybrid rounds
in the queue file, so the worker took `bird_hybrid_k0` first. The pooled
line now heads the file (owner, 2026-12-11; `fedicl-sql` `c8601557`):
the worker reads the new order when `bird_hybrid_k0/publish_round_1`
pulls, right after the running round, and runs the evaluation next
(near 19:45, estimate). No command to run on the server. Next, first in the file (owner, 2026-12-11), the two
hybrid rounds on BIRD (rows 69 and 70): one preference round with a
loss term per question kind, on stored samples, (a) from the base
model, then (b) after the warm-up. The worker takes them after its next
pull, with no restart. The eight lines below them follow, ordered by
how early their signal is needed for the direction of the paper: what
the federation costs the whole method, then what it costs with fewer
or more clients, then the rows that only complete a table.

`bird_pooled_k2/round_1` is read (`fcf3f1de`): 45.89 on BIRD dev against
46.22 for the federated round (90 questions against 95, p 0.77): level.
This row pools the preference rounds only, from the federated warm-up;
the method trained at one site from the start is rows 66 and 67 below.

The paper is written in its five sections (2026-12-11, paper
repository `bc6f276`); the cells and sentences of the rows below print
`??` until each row is committed, then `make numbers`, `make`, and the
sentences that use the row are read again.

Queued, in file order (hours are estimates on one card; about 126 h in
all):

| # | Tasks | Signal, and the row of the paper (`OUTLINE.md`, section 6) | RQ | About |
|---|---|---|---|---|
| 57 | `bird_pooled_k2/round_2` with its evaluation | R6: BIRD cell of the one-site row, Table 7 | RQ4 | trained 16:47; evaluation runs after the round of row 69 now training |
| 69 | `bird_hybrid_k0/*`: preference round 1 from the base model on the samples of `bird_k0/round_1`, with gold and anchor rows, on BIRD dev | can a round with a term per question kind replace the FedAvg SFT warm-up; no row of the paper yet | RQ4 | 3.5 h |
| 70 | `bird_hybrid_k2/*`: the same round from FedAvg SFT round 2 on the samples of `bird_k2/round_1`, on BIRD dev | does it improve the method's round; a part of the method if it passes | RQ4 | 4.5 h |
| 66 | `central_k2/*`: centralized SFT epoch 2 on Spider, then the two preference rounds pooled; each on Spider test | how far the federated method is from the method at one site; R17, Table 2 | RQ1 | 6 h |
| 63 | `bird_a05k10part5_sft/*`, `bird_a05k10part5_k2/*`: the 10 clients of alpha 0.5 on BIRD, 5 drawn a round; FedAvg SFT 4 rounds and the method | what is lost when half of the clients join a round; R14, Table 4 | RQ2 | 13.5 h |
| 67 | `bird_central_k2/*`: the same as row 66 on BIRD, each round on BIRD dev | as row 66, on the main dataset; R17, Table 2 | RQ1 | 14 h |
| 68 | Pilot, one database per client (69 clients of BIRD train, split `iid/k69`): `bird_iid69_sft/*` (FedAvg SFT rounds 1 and 2), `bird_iid69_k2/*` (one preference round from that round 2), `bird_iid69_k0/*` (one preference round from the base model); each on BIRD dev | how far FedAvg SFT falls with 69 clients, how much a preference round takes back, and whether the warm-up still pays there; no row of the paper yet | RQ2 | 18 h |
| 65 | `bird_a05k20_sft/*`, `bird_a05k20_k2/*`: alpha 0.5 with 20 clients on BIRD; FedAvg SFT 4 rounds and the method | whether the loss grows with the number of clients (10 clients: 2.48 below 5); R16, Table 4 | RQ2 | 24 h |
| 64 | `bird_local_k2/*`: each BIRD client alone, two preference rounds from its local SFT epoch 2, both rounds on BIRD dev | R15: row without aggregation, Table 7 | RQ4 | 18 h |
| 61 | `prox/*`: FedProx SFT (mu 0.01) on the Spider clients, 4 rounds, each on Spider test | R12: FedProx SFT row of the Spider block, Table 2 | RQ1 | 9.5 h |
| 62 | `local/client_1` to `client_5`: local SFT of each Spider client, 3 epochs, each on Spider test | R13: Local SFT row of the Spider block, Table 2 | RQ1 | 8.5 h |

How the reads steer the direction (a component specific to the
federated setting; `LAB_LOG.md`, 2026-12-11, 11:40):

| Read | If the gap is large | If it is small |
|---|---|---|
| rows 69, 70 against `bird_k0/round_1` (41.85) and `bird_k2/round_1` (46.22); pass: EX at least 1 point above, challenging at least 24 (69) or not below its control (70), simple not below 49.7 (69) or its control (70), "no such column" not above its control | (a) passes: round 2 and on toward 4 rounds, against 48.76; (b) passes: round 2 against 48.76, and the rows become a part of the method with an ablation of each kind | no gain: the warm-up stays, the loss stays as it is; the probe stays in the notes |
| rows 66, 67 against the method (78.20 Spider test, 48.76 BIRD dev) | the loss is in the federated warm-up (the pooled preference rounds from the same warm-up are level): look at the SFT rounds, not at the average of the preference rounds | the federation costs the method nothing at 5 clients; no component can show a gain there |
| row 63 against `bird_a05k10` (41.46, 46.74) | partial participation is where a part can show a gain (selection of clients, local work) | the method is robust to it; stated as a result |
| row 68: `bird_iid69_sft` rounds 1, 2 against 5 clients (38.85, 42.70); `bird_iid69_k2/round_1` against 46.22; `bird_iid69_k0/round_1` against `bird_iid69_sft/round_1` (5 clients: 41.85 against 38.85) | FedAvg SFT falls far and the preference round takes much of it back, or the round without warm-up is level with the round after it: the warm-up becomes a setting that depends on the number of clients, and the gain over FedAvg SFT grows with the clients | both fall alike: one database per client needs more rounds; the row stays in the notes |
| row 65 against 5 and 10 clients (FedAvg SFT 44.65, 41.46; the method 49.22, 46.74) | the loss grows with the clients: aggregation or local work at many clients is the direction | the loss at 10 clients does not grow |

RQ3 needs no run: upload bytes, GPU time, labeling time and peak VRAM
come from the records of the rounds (`make numbers`, no GPU).

What to know about the new lines (`LAB_LOG.md`, 2026-12-11):

- Rows 66 and 67 start from the committed centralized SFT rows of epoch
  2 (`central_ddl_rows_e2_s0`, `central_bird_ddl_e2_s0`); whether their
  adapters are still on the server is not checked: if one is missing,
  round 1 stops with the missing path.
- Partial participation, clients of global rounds 1 to 4 (seed 0):
  3, 5, 6, 8, 9; 2, 5, 6, 9, 10; 4, 5, 6, 7, 8; 2, 3, 4, 8, 10. Both
  lines train the same clients in a round (`--participation-offset 2`
  on the method, new in `7fff8c24`).
- The 20-client split is built as the 10-client one except
  `--min-client-dbs 2` (3 has no assignment with 69 databases); clients
  hold 2 to 5 databases and 180 to 940 questions.
- `bird_local_k2` starts from each client's local SFT, not from the
  federated warm-up.
- The pilot of 69 clients: clients hold 6 to 474 questions (8 clients
  under 50, one under 16). Each round keeps 69 client adapters, about
  5.2 GB under `artifacts/` on drive D, about 21 GB for its four
  rounds; about 10 to 11 GB of host RAM at the aggregation (estimates).
  Two fixes came with it (`63fbf241`, `1f68fdfe`): a preference client
  with one update trained at learning rate 0, and the name of the vLLM
  working file passed the path limit of Windows at 69 clients; neither
  changes a line of 20 clients or fewer.
- Peak reserved VRAM expected as the measured lines they copy (about
  18.9 GiB); none of the new lines has run. A failing task stops its
  worker: send back the `STOP queue` line.

Not queued: one dataset per client (owner, 2026-12-11: skipped); a
second base model on BIRD (about 30 h) and the partitions on Spider
(about 34 h), which the other dataset already covers; any probe of a
federated-specific component (waits for the reads above).

Without a GPU, before the writing starts: the list "Trước khi viết" of
`OUTLINE.md`, section 6. The history of the queue before 2026-12-11 is
in `LAB_LOG.md` by date and in the Git history of this file.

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

3. GPU 1: the same line with `--gpu 1`, only when a second card is free
   (one card now). A second worker takes the first ready task no other
   worker holds (`bird_hybrid_k0/reuse_samples` while
   `bird_pooled_k2/round_2` runs).

   ```powershell
   & { $ErrorActionPreference='Stop'; $env:PYTHONUTF8='1'; $tmp='D:\phungthan\fediclkd\tmp'; New-Item -ItemType Directory -Force -Path $tmp | Out-Null; $env:TEMP=$tmp; $env:TMP=$tmp; git fetch origin; if ($LASTEXITCODE -ne 0) { throw 'Fetch failed' }; git merge --ff-only origin/main; if ($LASTEXITCODE -ne 0) { throw 'Merge failed (a publication may be running: run the line again)' }; uv run --no-sync python -m scripts.gpu_worker run --gpu 1; if ($LASTEXITCODE -ne 0) { throw 'Worker stopped (see status)' } }
   ```

4. Send back, when they come:
   - which card runs, and the task its worker shows;
   - the `DONE queue` or `STOP queue` line of each worker.

## Running and queued

| # | Tasks | What it answers | About | State |
| --- | --- | --- | --- | --- |
| 69 | `bird_hybrid_k0/*` (copy of the samples, round 1, its evaluation on BIRD dev, publications) | one preference round from the base model where each question gets the term its samples allow: the pairs of the mixed questions as in the method; NLL on the gold SQL of the all-wrong questions whose gold is nearest to the model (per-token NLL at or below the client's median), all such rows weighing 0.33 of the pairs; NLL on the model's most frequent correct sample of the all-correct questions; the rows ride on the updates of the pairs. Against `bird_k0/round_1` (41.85; simple 50.16, moderate 31.25, challenging 22.76) | about 3.5 h (estimate) | queued 2026-12-11 (`d5d16d4c`), first in the file |
| 70 | `bird_hybrid_k2/*` (the same) | the same round from FedAvg SFT round 2 on the samples of `bird_k2/round_1`, against 46.22 | about 4.5 h (estimate) | queued 2026-12-11 (`d5d16d4c`), after row 69 |
| 60 | `fullft_cost/qwen05b_client4` with its publication | RQ3, measured: what LoRA saves a client against full fine-tuning in training time, peak VRAM and upload bytes; client 4 of the Spider split on Qwen2.5-Coder-0.5B, one FedAvg SFT round and one preference round on stored pairs, each with LoRA and with every weight trainable; nothing evaluated | about 2.5 h (estimate) | done 2026-12-11 (`92ee1303`): full fine-tuning against LoRA, SFT round 1,338.7 s against 2,170.0 s, peak reserved 15.64 against 13.66 GiB (allocated 6.16 against 3.27); preference round 781.0 s against 1,172.9 s, 17.63 against 17.46 GiB (allocated 8.16 against 5.29); trainable parameters 494.0 M against 8.8 M; upload 988.1 MB against 35.2 MB; no failure |
| 59 | `product_avg/*` (four re-aggregations in product space, each with its evaluation on BIRD dev and publications) | RQ2: does averaging the client products B·A, cut back to rank 16, differ from averaging A and B apart, in EX and in distance from the mean update, at 5 and 10 clients; the four rounds of `server_lr`, read against 45.76, 46.74, 49.22 and 41.46 | about 30 min (estimate) | done 2026-12-11 (`f46d6117`, `31147612`, `972bc3e1`, `9cf697b8`): 45.70, 46.68, 48.63, 41.20 against 45.76, 46.74, 49.22, 41.46; the factor average is 0.027, 0.032, 0.032 and 0.115 of the update norm away from the mean product, the best rank-16 adapter 0.025, 0.031, 0.031 and 0.110 |
| 58 | `server_lr/*` (eight re-aggregations at server learning rate 1.5 and 2, each with its evaluation on BIRD dev and publications) | whether a larger server step gives back what 10 clients lose (FedAvg SFT 44.65 to 41.46, the method 49.22 to 46.74 from 5 to 10 clients): the client adapters of `bird_a05k10_k2` rounds 1 and 2, `bird_a05_k2` round 2 and `bird_a05k10_sft` round 4 averaged again, no training; read against 45.76, 46.74, 49.22 and 41.46 | about 1 h (estimate) | done 2026-12-11 (`063ba903` to `0b922053`), at 1.5 and 2: the 10-client line, preference round 1, 45.24 and 36.38 against 45.76; round 2, 46.15 and 44.52 against 46.74; the 5-client line, round 2, 48.50 and 46.94 against 49.22; FedAvg SFT at 10 clients, round 4, 42.24 and 43.22 against 41.46 |
| 57 | `bird_pooled_k2/round_1`, `round_2`, each with its evaluation on BIRD dev and publications | what the federation costs the preference rounds on BIRD: the two rounds of `bird_k2` with the clients pooled into one, no aggregation; read against 46.22 and 48.76 on BIRD dev. With centralized SFT (43.29) and FedAvg SFT (42.57) it gives SFT and preference training, federated and at one site, on both benchmarks | about 14 h (estimate) | running: round 1 read 2026-12-11 (`47e98835`, `fcf3f1de`): 45.89 on BIRD dev against 46.22 federated (p 0.77), 11,840 pairs, peak reserved 18.90 GiB; round 2 to come (near 17:30, estimate) |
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

Table numbers in the rows above and in the lists below are those of
the earlier arrangement of the paper (8 sections); the floats of the
outline of 2026-12-11 are in `Status`.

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
