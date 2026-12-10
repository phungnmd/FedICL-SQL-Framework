# FedExec-SQL

Code, settings and result records for the paper *FedExec-SQL: A Federated
Learning Framework for Text-to-SQL with Preference Optimization from
Client-Side Execution* (Computers, Materials & Continua).

FedExec-SQL trains one small language model for Text-to-SQL across clients that
keep their databases private. After warm-up rounds of FedAvg SFT on gold SQL,
each preference round lets every client sample queries from the round's global
model, execute them and the gold SQL on its own databases, pair correct with
incorrect samples, and train its LoRA adapter with a DPO term plus an NLL term.
The server averages the adapters, weighted by the number of pairs. Clients send
only adapters; samples, execution results and pairs stay at the client.

The Python package is named `fedls_sql`, not after the method: the run records
and their identities refer to the package by that name.

## Contents

| Path | What it holds |
|---|---|
| `fedls_sql/` | data loading and partitioning, prompt, training (SFT, FedProx, DPO + NLL), federated rounds, aggregation, sampling and execution labeling, evaluation |
| `experiments/federated/run.py` | FedAvg SFT and FedProx SFT rounds |
| `experiments/federated_pref/run.py` | preference rounds (FedExec-SQL, its ablations, FedDPO) |
| `experiments/client_train/run.py` | local SFT and centralized SFT |
| `experiments/eval_arms/run.py`, `scripts/eval_standard.py` | evaluation (EX, exact set match, execution errors) |
| `scripts/` | data download and preparation, test-suite accuracy, paired tests, re-aggregation, sample reuse, model size |
| `data_manifest/` | identities of the processed data and of the eight client partitions (no benchmark text) |
| `COMMANDS.md` | the commands that produced every row of the paper |
| `paper_results/` | the result records of every row of the paper, indexed by `paper_results/ROWS.csv` |
| `docs/extended_results/extended_results.pdf` | extended results and reproduction details |
| `tests/` | unit tests (CPU, no data or model download) |

## Requirements

- Python 3.11 (the lockfile supports 3.10 to 3.12) and [uv](https://docs.astral.sh/uv/).
  The reported runs used Windows with vLLM inside WSL 2; on Linux the vLLM generator
  runs as a plain subprocess.
- One NVIDIA GPU with 24 GB of memory and a CUDA 12.8 driver. All reported runs used
  one RTX A5000 (24 GB); the clients of a round train one after another.
- A separate Python environment with vLLM 0.33.0 for sampling and evaluation
  (`scripts/vllm_generate.py` imports only vLLM, PyTorch and the standard library).
- About 16 CPU threads for execution labeling (the reported runs used 16 SQL worker
  processes) and the disk space of the BIRD training databases.

## Installation

```bash
uv sync --extra dev
uv run python -c "import nltk; nltk.download('punkt_tab')"
uv run pytest -q
```

The tests run on the CPU and need neither data nor model weights.

vLLM runs as a subprocess in its own environment. Point `FEDLS_VLLM_PYTHON` at its
interpreter:

```bash
python3 -m venv .venv-vllm
.venv-vllm/bin/pip install vllm==0.33.0
export FEDLS_VLLM_PYTHON=$PWD/.venv-vllm/bin/python
```

On Windows, vLLM runs inside WSL 2: the launcher then starts the generator with
`wsl -e` and WSL paths (`FEDLS_VLLM_WSL=1`, the default on Windows), and
`FEDLS_VLLM_PYTHON` is the interpreter of the WSL environment.

The models are read from `.model_cache/`. Training downloads them on first use;
the vLLM sampler and evaluator read the cache only, so download a model before
evaluating it untrained:

```bash
uv run python -c "from huggingface_hub import snapshot_download; snapshot_download('Qwen/Qwen2.5-Coder-1.5B-Instruct', cache_dir='.model_cache')"
```

The other models of the paper are `Qwen/Qwen2.5-Coder-0.5B-Instruct` and
`deepseek-ai/deepseek-coder-1.3b-instruct`.

## Data

The repository contains no benchmark text. `scripts/rebuild_data.py` downloads
the benchmarks, builds the processed CSV files and the client partitions, and
checks every file against `data_manifest/` (same rows in the same order, same
assignment of databases to clients):

```bash
uv run python scripts/rebuild_data.py --download
```

| Dataset | Source | Use | License |
|---|---|---|---|
| Spider (train, dev, test) | [Yale LILY](https://yale-lily.github.io/spider), `scripts/download_spider.py` | Spider clients, Spider dev and test evaluation | CC BY-SA 4.0 |
| BIRD (train, dev) | [bird-bench.github.io](https://bird-bench.github.io/), `scripts/download_bird.py` | BIRD clients, BIRD dev evaluation | CC BY-SA 4.0 |
| Spider-Syn | [ygan/Spider-Syn](https://github.com/ygan/Spider-Syn), `scripts/download_spider_syn.py` | evaluation | MIT |
| Spider-Realistic | [Zenodo 5205322](https://zenodo.org/records/5205322), `scripts/download_spider_realistic.py` | evaluation | CC BY-SA 4.0 |
| Spider test suite | [taoyds/test-suite-sql-eval](https://github.com/taoyds/test-suite-sql-eval) | test-suite accuracy on Spider dev, Spider-Syn, Spider-Realistic | see the source |

The test-suite databases are downloaded by hand from the link in the
test-suite-sql-eval README and unpacked so that
`data/raw/spider_test_suite/database/<db_id>/*.sqlite` exists.

The processed files the experiments read:

| File | Rows |
|---|---|
| `processed_data/protocol_v2/BIRD/original_train9428_dev1534/centralized/train.csv` | BIRD train, 9,428 |
| `processed_data/protocol_v2/BIRD/original_train9428_dev1534/centralized/test.csv` | BIRD dev, 1,534 |
| `processed_data/protocol_v2/SPIDER/processed_train8659_dev1034/centralized/train.csv` | Spider train, 8,659 |
| `processed_data/protocol_v2/SPIDER/processed_train8659_dev1034/centralized/test.csv` | Spider dev, 1,034 |
| `processed_data/SPIDER_TEST/test.csv` | Spider test, 2,147 |
| `processed_data/SPIDER_SYN/test.csv`, `processed_data/SPIDER_REALISTIC/test.csv` | 1,034 and 508 |
| `processed_data/protocol_v2/<dataset>/<version>/federated/<partition>/client_<i>_train.csv` | one file per client |

The partitions are `alpha_0.1/k5` (the main non-IID partition), `alpha_0.5/k5`,
`alpha_0.5/k10` and `iid/k5` of each training set, all with split seed 42. Each
database goes whole to one client. `clients.csv` and `meta.json` of each partition
in `data_manifest/` list the databases, questions and difficulty levels per client
without rebuilding anything.

## Prompt and chat template

One prompt serves training, sampling and evaluation. `fedls_sql/prompts/builder.py`
builds it: the schema as `CREATE TABLE` statements (with three example rows per
table on Spider, `--schema-style ddl_rows`; without rows on BIRD, `ddl`, rendered by
`fedls_sql/data/spider.py`), the BIRD evidence as an external-knowledge line, the
question, and the instruction to output only the final SQL query. The prompt is
the single user message of the model's own chat template, applied with
`tokenizer.apply_chat_template` (`fedls_sql/models/student.py`,
`fedls_sql/training/dataset.py`); for Qwen2.5-Coder this template adds its default
system message. The training target is the gold SQL followed by the end-of-turn
token. Figure S1 of the extended results shows one full prompt per benchmark.

## Running the experiments

Every command runs from the repository root, writes adapters under `artifacts/`
and result rows under `experiments/*/results/` and `audits/`, and resumes when it
is run again unchanged. `COMMANDS.md` lists the exact commands of every row of the
paper. Some CLI defaults differ from the paper's settings (for example
`--pairs-per-question`, default 10, is 2 in the paper); the commands there pass
every setting explicitly.

The main BIRD line, FedExec-SQL with 2 warm-up rounds of FedAvg SFT and 2
preference rounds on the main partition:

```bash
SPLIT=processed_data/protocol_v2/BIRD/original_train9428_dev1534/federated/alpha_0.1/k5
SFT="--model Qwen/Qwen2.5-Coder-1.5B-Instruct --lora-r 16 --lr 2e-4 --batch-size 1 --grad-accum 16 \
     --gradient-checkpointing --lm-loss target_fp32 --max-len 7168 --truncation-policy error --save-steps 200 --seed 0"
OUT=artifacts/protocol_v2/fedavg_bird_base_ddl_alpha01_s0

# warm-up rounds 1 and 2 (FedAvg SFT); later rounds of the FedAvg SFT baseline continue the same way
uv run python experiments/federated/run.py round --arm fedavg --round 1 --split-dir $SPLIT --n-clients 5 \
    --local-epochs 1 --client-dataset-profile bird_with_evidence --client-schema-style ddl \
    --aggregation-protocol plaintext $SFT --stage fedavg_bird_ddl_a01_r1_s0 --out $OUT
uv run python experiments/federated/run.py round --arm fedavg --round 2 --split-dir $SPLIT --n-clients 5 \
    --local-epochs 1 --client-dataset-profile bird_with_evidence --client-schema-style ddl \
    --aggregation-protocol plaintext $SFT --stage fedavg_bird_ddl_a01_r2_s0 \
    --init-adapter $OUT/round_1/fedavg_adapter --out $OUT

# commit the result row of round 2: a preference line starts from a committed row
git add experiments/federated/results && git commit -m "results: FedAvg SFT round 2"

# preference rounds 1 and 2 of the line (rounds 3 and 4 in total)
for R in 1 2; do
  uv run python experiments/federated_pref/run.py round --arm dpo --round $R \
      --parent-stage fedavg_bird_ddl_a01_r2_s0 --split-dir $SPLIT --dataset-profile bird_with_evidence \
      --schema-style ddl --pairs-per-question 2 --engine vllm --vllm-determinism inproc \
      --score-workers 16 --micro-batch-tokens 8192 --out artifacts/protocol_v2/fedpref_bird_sftr2_p2_ddl_alpha01_s0
done

# evaluation on BIRD dev (greedy decoding through vLLM)
uv run python -m scripts.eval_standard --arm fedexec_bird_r4 \
    --adapter artifacts/protocol_v2/fedpref_bird_sftr2_p2_ddl_alpha01_s0/dpo/round_2/global_adapter \
    --sets bird --schema-style ddl --engine vllm --vllm-determinism inproc
```

A line that starts from an earlier result row (`--parent-stage`, `--parent-result`)
pins it by its committed bytes, so that row has to be committed in Git first. Each
preference round records its setup, pair counts,
per-client training metrics and timing under `audits/protocol_v2/<line>/`.

Spider runs use `--client-dataset-profile spider --client-schema-style ddl_rows` for
FedAvg SFT, `--dataset-profile spider --schema-style ddl_rows` for the preference
rounds, and `--sets spider_test --allow-test --schema-style ddl_rows` for evaluation
on Spider test (`--sets spider syn realistic` for Spider dev and its variants).

### The lines of the paper

`paper_results/ROWS.csv` and `COMMANDS.md` name each line as follows.

| Line | Method |
|---|---|
| `k2` | FedExec-SQL: 2 warm-up rounds of FedAvg SFT, then preference rounds with DPO + NLL, pairs and reference renewed each round |
| `base` | the pretrained model, no training |
| `local1` to `local5` | local SFT of each BIRD client (3 epochs) |
| `central` | centralized SFT on the pooled client data (3 epochs) |
| `fedavg` | FedAvg SFT |
| `fedprox` | FedProx SFT, mu 0.01 |
| `feddpo` | FedDPO: the pairs and the global model of the first preference round kept as fixed pairs and fixed reference, DPO loss alone |
| `fedavgp` | FedAvg SFT rounds 3 and 4 at the optimizer settings of the preference rounds |
| `k0`, `k3` | FedExec-SQL with 0 or 3 warm-up rounds |
| `rft` | NLL term alone on the correct samples (no preference term) |
| `nonll` | DPO term alone, pairs and reference renewed |
| `fixed` | DPO + NLL with the pairs and reference of the first preference round |
| `pooled` | the preference rounds of FedExec-SQL on the pooled client data at one site |
| `k0gold` | one preference round from the pretrained model that also pairs the gold SQL with an incorrect sample for questions without a correct sample |
| `reaggq`, `reagge` | the client adapters of the first preference round averaged by question count or with equal weights |
| `*_iid`, `*_a05`, `*_a05k10` | the same line on the IID, alpha 0.5 (5 clients) and alpha 0.5 (10 clients) partitions |

### Tables and figures

| In the paper | Lines | Records |
|---|---|---|
| Table 2 (EX, difficulty levels, execution errors) | `base`, `local1` to `local5`, `central`, `fedavg`, `fedprox`, `feddpo`, `k2`; `fedavg` and `k2` also with training seeds 1 and 2 on BIRD dev | evaluation rows of BIRD dev and Spider test in `ROWS.csv` |
| Table 3 (partitions; base models) | `fedavg`, `k2` and their `_iid`, `_a05`, `_a05k10` versions on BIRD dev; `fedavg`, `k2` of the three models on Spider test | as above |
| Table 4 (Spider dev, Spider-Syn, Spider-Realistic, EX and TS) | `fedavg`, `k2`, `k0` | evaluation rows and the test-suite summaries in `paper_results/audits/protocol_v2/test_suite/` |
| Table 5 (ablations) | `fedavg` (round 2), `fedavgp`, `k0`, `rft`, `fixed`, `nonll`, `pooled`, `k2` | evaluation rows; preference-round records in `paper_results/audits/protocol_v2/` |
| Table 6 (cost) | `fedavg`, `k2` | client timing in the FedAvg SFT round rows (`paper_results/experiments/federated/results/`), preference-round timing in `round.json` of each round, run-log timing of the Spider preference rounds (`paper_results/audits/protocol_v2/run_times/`), adapter size in `round.json`, model size in `paper_results/audits/protocol_v2/model_size/` |
| Figure 3 (EX by round) | `base`, `fedavg` rounds 1 to 5, `k2` rounds 3 and 4, `feddpo` rounds 3 and 4, `central` | evaluation rows |
| Significance tests | `k2` against `fedavg`, `fedprox`, `feddpo`, `central` | `uv run python scripts/paired_tests.py --paper` |
| Extended results | the lines above plus `k0gold`, `k3`, `reaggq`, `reagge` and the rounds after 3 rounds | `docs/extended_results/extended_results.pdf` |

Test-suite accuracy of new predictions on Spider dev and its variants:

```bash
uv run python -m scripts.score_test_suite \
    --eval-csv processed_data/protocol_v2/SPIDER/processed_train8659_dev1034/centralized/test.csv \
    --predictions fedavg=<fedavg.csv> --predictions fedexec=<fedexec.csv> --contrast fedexec,fedavg \
    --out-dir audits/protocol_v2/test_suite/my_spider_dev
```

Incorrect predictions split into execution errors, incorrect results and outputs cut
at the token limit, by difficulty level, with the exact McNemar test against the first
file: `uv run python -m scripts.error_breakdown <a.csv> <b.csv>`.

## Result records

`paper_results/` holds, for every row the paper reports, the records committed
when the row was produced, under the paths the code writes them to:

- `experiments/eval_arms/results/<run>/`: `config.json`, `metrics.json` (EX, exact
  set match, by difficulty level, execution errors, engine and software versions)
  and `predictions/<arm>.csv`. The prediction files keep `row_id`, `db_id`, the
  predicted SQL, the scores (`ex`, `em`, `exec_error`), the Spider difficulty level,
  token counts and the finish reason; the question, the gold SQL and the prompt are
  left out and are recovered by joining `row_id` with the row index of the
  evaluation CSV.
- `experiments/federated/results/` and `experiments/client_train/results/`: one
  row per FedAvg SFT or FedProx SFT round, FedAvg SFT stage, and local or
  centralized SFT epoch, with per-client training metrics, aggregation
  diagnostics and timing.
- `audits/protocol_v2/<line>/`: the setup of each preference line and, per
  round, the pair counts and label statistics of each client, its training
  metrics, the aggregation and the timing.

The configurations in these records list every option of the code that produced
them, including options that were off and are not part of this repository.
`paper_results/SOURCE.txt` names the commit of the run records.

## Hardware and run time

Measured on one NVIDIA RTX A5000 (24 GB), five clients trained one after another,
Qwen2.5-Coder-1.5B-Instruct (Table 6 and Table S5 of the extended results):

| Step | BIRD | Spider |
|---|---|---|
| FedAvg SFT round (5 clients) | 173 GPU minutes | 124 GPU minutes |
| Preference round 1 (sampling and training) | 310 GPU minutes, plus 160 minutes of execution labeling on 16 CPU threads | 200 GPU minutes, plus 3 minutes of labeling |
| Preference round 2 | 223 GPU minutes, plus 169 minutes of labeling | 107 GPU minutes, plus 3 minutes of labeling |
| 4 rounds of FedAvg SFT | 692 GPU minutes | 494 GPU minutes |
| 4 rounds of FedExec-SQL | 879 GPU minutes, plus 328 minutes of labeling | 554 GPU minutes, plus 6 minutes of labeling |

Peak reserved GPU memory was about 19.9 GiB in FedAvg SFT rounds (the longest
training sequence has 6,807 tokens on BIRD and 6,927 on Spider) and 15 to 19 GiB in
the preference rounds with `--micro-batch-tokens 8192`. vLLM reserves 80% of the
card while it samples or decodes, so a sampling or evaluation step needs the card
to itself. Evaluating one adapter on BIRD dev takes about 5 minutes.

## Citation

```bibtex
@article{fedexecsql,
  title   = {FedExec-SQL: A Federated Learning Framework for Text-to-SQL with Preference Optimization from Client-Side Execution},
  author  = {[AUTHORS TO BE ADDED]},
  journal = {Computers, Materials \& Continua},
  year    = {[YEAR TO BE ADDED]},
  doi     = {[DOI TO BE ADDED]}
}
```

## License

[LICENSE TO BE ADDED]. The benchmark data keep their own licenses (see Data).
`fedls_sql/eval/_vendor/spider/` is vendored from the Spider evaluation code
(Apache License 2.0; see the note in that folder).
