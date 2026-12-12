# FedExec-SQL: run queue

## Status

2026-12-12, one RTX A5000. Queue `cd071d2b` pushed to `fedicl-sql/main`.
The worker picks up the order on pull. No restart or extra command needed
for this change. Last result checked: `0fcb9856`, 69-client FedAvg SFT
round 2, 31.03 EX on BIRD dev (5-client IID at round 2: 41.40).
This is a publication checkpoint, not a live GPU status check.

Row 65 (20 clients, R16) is parked. The next paper results are R14
(Table 4) and R15 (Table 7). After each publication, regenerate the
numbers and read the corresponding paragraph against the measured row.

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
   worker holds (the evaluation of a round while the next round
   trains).

   ```powershell
   & { $ErrorActionPreference='Stop'; $env:PYTHONUTF8='1'; $tmp='D:\phungthan\fediclkd\tmp'; New-Item -ItemType Directory -Force -Path $tmp | Out-Null; $env:TEMP=$tmp; $env:TMP=$tmp; git fetch origin; if ($LASTEXITCODE -ne 0) { throw 'Fetch failed' }; git merge --ff-only origin/main; if ($LASTEXITCODE -ne 0) { throw 'Merge failed (a publication may be running: run the line again)' }; uv run --no-sync python -m scripts.gpu_worker run --gpu 1; if ($LASTEXITCODE -ne 0) { throw 'Worker stopped (see status)' } }
   ```

4. Send back, when they come:
   - which card runs, and the task its worker shows;
   - the `DONE queue` or `STOP queue` line of each worker.

## Running and queued

Order in `queues/active.toml`. Times are estimates for the listed blocks
from their start on one card, not a countdown.

| Row | Work | Readout | Estimate |
|---|---|---|---|
| 68 | `bird_iid69_k2`, then `bird_iid69_k0` | One preference round after two SFT rounds and one from the base model. Read BIRD dev EX and pair coverage by client. Diagnostic only. | 6 h + 5 h |
| 63 | `bird_a05k10part5_sft`, `bird_a05k10part5_k2` | R14, BIRD dev. Compare at round 4 under the same 5-of-10 draws. Also report 10-of-10 at the same alpha (0.5). | 13.5 h |
| 64 | `bird_local_k2` | R15, BIRD dev. Each client starts at its own local SFT epoch 2 and trains two preference rounds alone. Compare the shared model with the mean, range and best of the five local models. | 18 h |

- For row 68 allow about 5.2 GB per round on drive D for client
  adapters (about 21 GB across four runs) and 10 to 11 GB of host RAM
  during aggregation. These are estimates. Keep all artifacts.
- Row 68 has no SFT round 3 control. Read the change from 31.03 as
  progress from the parent. The two branches have different total
  round counts. See [69-client analysis](RQ2_69_CLIENTS.md).
- Row 63 uses `--participation-offset 2` for the preference rounds.
  Expected client sets for seed 0, to check against the published records:
  (3,5,6,8,9), (2,5,6,9,10), (4,5,6,7,8), (2,3,4,8,10).
  Client 1 never joins and clients 4 and 7 join only after warm-up.
  Comparison to full participation includes a change in data coverage.
- Row 64 measures collaboration across both stages. The pooled control
  shares the federated warm-up and changes the preference stage alone.
- Row 65 (`bird_a05k20_sft`, `bird_a05k20_k2`, estimated 24 h) is in
  `queues/parked.toml`. Reconsider after row 68. The split uses
  `--min-client-dbs 2` with 180 to 940 questions per client.
  The worker cannot start this row automatically.
- See [lab log](LAB_LOG.md) for completed runs and parked alternatives.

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
