# Published levels of Qwen2.5-Coder-1.5B on Spider and BIRD (scan, 2026-12-01)

Why this note: a simulated referee read SPFT-SQL's Table 1 (Qwen2.5-Coder-1.5B:
no training 72.3 Spider test / 40.6 BIRD dev, LoRA SFT 78.0 / 44.3) and concluded
that our SFT reference is weak and our untrained level points to the prompt or the
decoding. This note collects every published number found for this model and
tests the working explanation (SPFT-SQL's input carries more than a plain schema).
It builds on `LITERATURE.md` sections 1.4, 1.10, 1.19 and `RESEARCH_STATE.md`
lines 625-660 and does not repeat their reading.

Ours, for reference (greedy, one plain prompt with CREATE TABLE text, BIRD
evidence, no values, no schema filter): no training 68.05 Spider test, 29.47 BIRD
dev; centralized SFT on Spider train 75.03 Spider test; FedAvg SFT on BIRD train
42.57 to 43.68 BIRD dev; method 78.20 Spider test, 48.76 BIRD dev.

## 1. The finding that changes the picture: ExSPIN, same authors, same model

ExSPIN (Entropy 27(3):235, 2025, peer-reviewed,
https://pmc.ncbi.nlm.nih.gov/articles/PMC11940967/) is SPFT-SQL's predecessor.
All five SPFT-SQL authors (Yuhao Zhang, Shaoming Duan, Jinhang Su, Chuanyi Liu,
Peiyi Han) are ExSPIN authors. ExSPIN names the checkpoint
"Qwen2.5-Coder-Instruct 1.5B/7B/14B" and evaluates on the Spider test set (2,147
rows). Its Figures 4 and 5 print the values on the bars (read from the images):

| Model | Set | Original | SFT | SPIN | ExSPIN |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct | Spider test | 58.4 | 68.1 | 69.9 | 72.2 |
| Qwen2.5-Coder-1.5B-Instruct | BIRD | 20.2 | 19.4 | 20.7 | 37.2 |
| Qwen2.5-Coder-7B-Instruct | Spider test | 79.1 | 78.2 | 76.7 | 84.3 |
| Qwen2.5-Coder-7B-Instruct | BIRD | 29.9 | 31.6 | 30.4 | 35.8 |
| Qwen2.5-Coder-14B-Instruct | Spider test | 83.5 | 83.1 | 82.9 | 86.0 |
| Qwen2.5-Coder-14B-Instruct | BIRD | 35.0 | 35.9 | 35.4 | 61.0 |

ExSPIN's method adds "explicit schema integration": a schema item classifier
(top k1 tables, k2 columns), BM25 plus longest-common-substring value retrieval,
and metadata (column types, representative values, keys, comments). Its ablation
(DeepSeek-Coder-6.7B, Tables 6 and 7) removes it: Spider test 82.3 to 73.3, BIRD
52.0 to 28.6 at iteration 0. SPFT-SQL section 3.1.2 names the same three parts
("Structured Schema Extraction, Context-Aware Value Matching, Database Metadata
Augmentation", after CodeS).

Same group, same model, same split, about a year apart:

| Row, 1.5B | ExSPIN | SPFT-SQL | Change |
|---|---|---|---|
| no training, Spider test | 58.4 | 72.3 | +13.9 |
| no training, BIRD | 20.2 | 40.6 | +20.4 |
| SFT, Spider test | 68.1 | 78.0 | +9.9 |
| SFT, BIRD | 19.4 | 44.3 | +24.9 |
| SPIN, Spider test | 69.9 | 68.5 | -1.4 |
| SPIN, BIRD | 20.7 | 21.0 | +0.3 |

The same pattern holds at 7B (BIRD: no training 29.9 to 51.5, SFT 31.6 to 54.4,
SPIN 30.4 to 34.8) and 14B (35.0 to 58.0, 35.9 to 58.5, SPIN 35.4 to 36.8). The
no-training and SFT rows moved by 20 points on BIRD, the SPIN rows did not. This
fits SPFT-SQL running its no-training and SFT baselines on the processed input of
its method, while its SPIN rows stay near the plain-input level of ExSPIN. Neither
paper states the input of its baseline rows, so this is an inference from the
numbers, not a statement of either paper.

## 2. Every number found

Marks: Q = can be quoted in a paper (peer-reviewed, model and split clear);
C = context only; U = unclear (split, model or setup not determinable).
"n.s." = not stated in the parts read. EX unless noted.

### 2.1 Qwen2.5-Coder-1.5B, no training

| Paper | Venue | URL | Checkpoint | Input as stated | Decoding | Split | Number | Read | Mark |
|---|---|---|---|---|---|---|---|---|---|
| SPFT-SQL, Table 1 | Findings EMNLP 2025 | https://arxiv.org/html/2509.03937v2 ; https://aclanthology.org/2025.findings-emnlp.59.pdf | "Qwen2.5 Coder-1.5B" (Base or Instruct n.s.; the 7B baselines of other families are named Instruct) | n.s.; method uses schema extraction, value matching, metadata | n.s. | Spider dev / dev TS / test; BIRD dev | 72.4 / 62.5 / 72.3; 40.6 (VES 43.3) | full text, arXiv v2 and ACL PDF | Q as printed; not as a plain-prompt level |
| ExSPIN, Fig. 4, 5 | Entropy 2025 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11940967/ | Instruct | n.s. for baselines | n.s. | Spider test (2,147); BIRD (split n.s.) | 58.4; 20.2 | full text, figures viewed | Q as printed; input n.s. |
| SLM-SQL, Tables 2, 3 | Findings IJCNLP-AACL 2025 | https://aclanthology.org/2025.findings-ijcnlp.92/ | Instruct | CSC-SQL prompt: schema, evidence, reasoning in think tags, SQL in answer tags (App. F.1, printed) | Spider: vote of 16 samples; BIRD 28.40 decoding n.s. | Spider dev / test; BIRD dev | 63.54 / 67.61; 28.40 | Table 3 and App. F this time; BIRD row from LITERATURE.md 1.4 | Q |
| SQL-Factory, Table 4 | preprint (no venue on arXiv v5) | https://arxiv.org/abs/2504.14837 | "Qwen-1.5B" | "official prompt templates for each model" | n.s. | "Spider" (split n.s.); "Bird" | 69.2 (executable 85.7); 28.6 (executable 57.6) | Table 4 and setup text | U |
| Think2SQL, Table 1 | preprint (the TMLR paper is a later Qwen3 version) | https://arxiv.org/abs/2504.15077 | Instruct | gold tables only, evidence, reasoning prompt | T 0.7, top-p 0.95, mean of 3 | BIRD dev (1,530) | 27.5 | setup text; value from LITERATURE.md 1.4 | C |
| MCTS-SQL, Table 1 | AAAI 2026 (arXiv comment) | https://arxiv.org/abs/2501.16607 | Instruct | single shot of its pipeline | n.s. here | BIRD dev | 14.71 | from LITERATURE.md 1.4 | C |
| querycraft (repository) | none | https://github.com/krishbansalofficial/querycraft | Instruct (HumanEval 72.56 fits Instruct) | CREATE TABLE with keys, 3 example values per column, evidence; pruned above 1,280 tokens | greedy, vLLM | BIRD dev 1,534 | 27.44 | README in full | C |
| instaquery (repository) | none | https://github.com/tarubee19/instaquery | Instruct | schema plus sample values | n.s. | Spider dev 1,034; BIRD dev 498 rows | 68.5 (68.4 in a second table); 29.1 | README | C |
| nevin-py/qwen_finetune | none | https://github.com/nevin-py/qwen_finetune | "base + prompt" | own prompt | greedy | Spider dev; BIRD dev | 54.2; 21.3 | README | C |
| TuringSQL | none | https://github.com/Muskanpandey0304/TuringSQL | n.s. | own prompt, BIRD without evidence | greedy | 500-row samples of Spider dev, BIRD dev | 64.4; 18.4 | README | C |

### 2.2 Qwen2.5-Coder-1.5B, fine-tuned on the benchmark's training set

| Paper | Venue | URL | Training | Input | Decoding | Split | Number | Read | Mark |
|---|---|---|---|---|---|---|---|---|---|
| SPFT-SQL, Table 1, App. A.4 | Findings EMNLP 2025 | as above | LoRA (LLaMA-Factory), AdamW, batch 64, lr 2e-4, 3 epochs; rank n.s.; Spider train 7,000 rows | n.s. | n.s. | Spider dev / TS / test; BIRD dev | 76.8 / 70.2 / 78.0; 44.3 | full text | Q as printed |
| ExSPIN, Fig. 4, 5 | Entropy 2025 | as above | SFT, settings n.s. | n.s. | n.s. | Spider test; BIRD | 68.1; 19.4 | full text, figures | Q as printed |
| SQL-Factory, Table 4 | preprint | as above | 3 epochs, lr 3e-6, batch 256 | official templates | n.s. | "Spider"; "Bird" | 73.2; 39.2 | Table 4, setup | U |
| querycraft | none | as above | LoRA r16, lr 2e-4, about 1 epoch (560 steps, batch 16); full fine-tuning 42.76 | as above | greedy | BIRD dev | 43.94; with oracle gold tables 48.50 | README | C |
| instaquery | none | as above | QLoRA on Spider train | as above | n.s. | Spider dev | 74.1 | README | C |
| nevin-py | none | as above | QLoRA plus verifier | own | greedy | Spider dev; BIRD dev | 69.8; 36.2 | README | C |
| TuringSQL | none | as above | LoRA | own | greedy | Spider dev, BIRD dev samples | 73.0; 24.4 (34.0 with evidence) | README | C |

Rows with much more data or inference (SLM-SQL 916K CoT rows plus votes,
FINER-SQL ranker plus vote of 30, LitE-SQL schema retriever plus RL, BIRD
leaderboard pipelines: SLM-SQL-1.5B 67.08 dev / 70.49 test, SQLant-1B 58.41 /
64.23) are in `LITERATURE.md` 1.4 or are pipelines, not SFT levels. C.

### 2.3 Other sizes in the same papers (to place each harness)

BIRD dev, no training:

| Harness | 1.5B | 3B | 7B | 14B | 32B |
|---|---|---|---|---|---|
| SPFT-SQL (input n.s.) | 40.6 | | 51.5 | 58.0 | 58.1 |
| ExSPIN (input n.s.) | 20.2 | | 29.9 | 35.0 | |
| OmniSQL Table 4 (descriptions, values, evidence; greedy) https://arxiv.org/abs/2503.02240 | | | 50.9 | 61.5 | 64.5 |
| SQL-Zero Table 1 (released OmniSQL prompt, greedy), preprint https://arxiv.org/abs/2609.04697 | | 38.7 | 51.1 | | |
| SQL-Factory (official templates) | 28.6 | 37.1 | | | |
| Think2SQL (gold tables, T 0.7) | 27.5 | 38.2 | 47.6 | | |
| querycraft (values, greedy) | 27.44 | | 51.43 | | |
| arXiv 2606.29733 v2 (table and column names only, evidence, greedy), preprint https://arxiv.org/abs/2606.29733 | | | 42.6 | 52.0 | 54.9 |
| LitE-SQL Table 2 (its JSON template, full schema), Findings EACL 2026 https://arxiv.org/abs/2510.09014 | | | 39.31 | | |
| Ours (CREATE TABLE, evidence, greedy) | 29.47 | | | | |

Spider test, no training:

| Harness | 1.5B | 3B | 7B | 14B | 32B |
|---|---|---|---|---|---|
| SPFT-SQL | 72.3 | | 81.5 | 84.9 | 82.3 |
| ExSPIN | 58.4 | | 79.1 | 83.5 | |
| OmniSQL (greedy) | | | 82.2 | 86.6 | 87.5 |
| SQL-Zero (OmniSQL prompt, greedy) | | 68.0 | 82.2 | | |
| SQL-Factory ("Spider", split n.s.) | 69.2 | 76.2 | | | |
| SLM-SQL (vote of 16) | 67.61 | | | | |
| LitE-SQL (7B, its template) | | | 61.61 | | |
| Ours | 68.05 | | | | |

Read: SPFT-SQL's 7B to 32B rows sit at or below the OmniSQL harness (BIRD +0.6,
-3.5, -6.4; Spider test -0.7, -1.7, -5.2). Its 1.5B BIRD row (40.6) is above every
published 3B row (37.1, 38.2, 38.7). The 1.5B to 7B ratio on BIRD is 0.79 in
SPFT-SQL, against 0.53 (querycraft) and 0.58 (Think2SQL) inside other harnesses.

### 2.4 Other 1B to 2B code models (for item 5)

| Paper | Venue | Model | Training | Input | Decoding | Split | Number | Mark |
|---|---|---|---|---|---|---|---|---|
| CodeS, Tables 6, 9 https://arxiv.org/abs/2402.16347 | SIGMOD 2024 | CodeS-1B | full SFT on Spider or BIRD train | classifier filter, BM25 values, metadata | beam 4 | Spider dev; BIRD dev | 77.9 (TS 72.2); 50.46 with evidence, 38.46 without | Q |
| SQL-Factory Table 4 | preprint | DeepSeek-Coder-1.3B | 3 epochs, lr 3e-6 | official templates | n.s. | "Spider"; "Bird" | no training 50.2, 20.3; SFT 70.7, 36.9 | U |
| Feather-SQL Tables 2, 3 https://arxiv.org/abs/2503.17811 | Findings IJCNLP-AACL 2025 (per Semantic Scholar) | DeepSeek-Coder-1.3B | none, direct response | own | n.s. | Spider test; BIRD dev | 49.28; 29.27 | C |
| SLM-SQL Table 3 | Findings IJCNLP-AACL 2025 | DeepSeek-Coder-1.3B-Instruct | none; SFT on 916K CoT | CSC-SQL prompt | vote of 16 | Spider dev / test | 48.23 / 49.09; SFT 72.86 / 75.13 | Q (not plain SFT) |
| BIRD leaderboard https://bird-bench.github.io/ | leaderboard | Prem-1B-SQL (DeepSeek-Coder-1.3B) | fine-tuned pipeline | n.s. | n.s. | BIRD test | 51.54 (premsql README) | C |

### 2.5 What a richer input is worth at small size (item 3)

| Source | Model | Setting | Effect | Mark |
|---|---|---|---|---|
| CodeS Table 9 | CodeS-1B, 3-shot | remove one part at a time | BIRD dev: filter -1.89, value retriever -3.19, types -0.71, comments -0.71, representative values -1.50, keys -2.15; Spider dev TS: at most -2.4 | Q |
| CodeS Table 6 | CodeS-1B, SFT | evidence on or off | BIRD dev 50.46 vs 38.46 | Q |
| ExSPIN Tables 6, 7 | DeepSeek-Coder-6.7B, after self-play | without schema integration | Spider test 82.3 to 73.3; BIRD 52.0 to 28.6 | Q |
| LitE-SQL Table 2 | 7B (paper's default), no training | add the schema retriever | BIRD dev 39.31 to 43.16; Spider test 61.61 to 64.28 | C |
| querycraft | 1.5B after SFT | oracle gold tables | 43.94 to 48.50 | C |
| arXiv 2606.29733 | 7B to 32B | lexical or embedding schema linking | no significant gain | C |
| Think2SQL | 1.5B, no training | gold tables only | still 27.5 | C |

## 3. Searched and not found; not opened

Routes used: arXiv HTML of each paper (full text by search through the whole
page), the ACL Anthology PDF of SPFT-SQL, PMC full text of ExSPIN, arXiv API
search (abstract and full metadata, four queries), Semantic Scholar "cited by"
lists of SPFT-SQL (6 citing papers), SQL-Factory (12), Think2SQL (23), MCTS-SQL
(6), SLM-SQL (16) and CodeS (about 330, filtered by title), GitHub repository and
code search, Hugging Face via web search, the BIRD and Spider leaderboards, and
web search in several wordings.

Not found:
- Any code, data file or prompt of SPFT-SQL or ExSPIN. GitHub search for
  "SPFT-SQL", "ExSPIN", "VBI-FT" and the title returns only paper digests. The ACL
  page has no software attachment. The ACL PDF equals arXiv v2 on every point
  checked (no prompt, no decoding).
- SPFT-SQL's checkpoint for the 1.5B rows (Base or Instruct), its decoding, and
  whether its no-training and SFT rows use its schema processing and BIRD evidence.
- Any paper that re-reports, reproduces or questions SPFT-SQL's baseline rows. Its
  six citing papers (SQL-Zero, SIRIUS-SQL, SQL-ASTRA, FormulaSPIN, a self-evolving
  skills paper, OilRAGSQL) cite it only for the method; none prints a 1.5B row.
- Any published input under which Qwen2.5-Coder-1.5B reaches 40 on BIRD dev
  without training, other than SPFT-SQL itself. Seven other harnesses give 14.7
  to 29.5 at 1.5B.
- Any other peer-reviewed greedy, single-sample, plain-DDL LoRA SFT row for this
  model on Spider test.
- No 1.5B row in the Qwen2.5-Coder report: a web-search summary attributed 28.6
  and 31.6 to it; these are Aider pass@1 and pass@2, not SQL.
- No Qwen or 1.5B row on the Spider leaderboard.

Not opened or not done:
- Google Scholar and OpenReview were not searched; ACL Anthology full-text search
  was not used beyond the SPFT-SQL page.
- Semantic Scholar refused the FINER-SQL citation list (rate limit).
- Journal papers without an arXiv copy, found only by title: "When Does Retrieval
  Help Local Text-to-SQL? An Instrumented Benchmark Across Qwen2.5-Coder ..." (Data
  & Knowledge Engineering 2026; possibly the journal version of arXiv 2606.29733,
  not verified), "Enhanced Text-to-SQL using cooperative reinforcement learning for
  small language models" (Neurocomputing 2026), "SPS-SQL" (Pattern Recognition
  Letters 2025), "ARES-SQL" (CAIBDA 2026).
- The full BIRD Table 2 of SLM-SQL was not re-read; its 28.40 comes from
  `LITERATURE.md`.
- Think2SQL's table values did not extract from the HTML; 27.5 and 38.2 come from
  `LITERATURE.md`, 47.6 (7B) from this extraction.

## 4. Assessment

(a) SPFT-SQL's level. The gap to other papers is a difference of setup, not of the
model, and the same authors' earlier paper shows it: ExSPIN prints 58.4 Spider
test and 20.2 BIRD for the same checkpoint and splits, SPFT-SQL 72.3 and 40.6, and
only the rows that would carry the method's schema processing moved (SPIN rows
stay at 20.7 and 21.0 on BIRD). So the input explains why SPFT-SQL is above
ExSPIN. It does not explain the 1.5B level against other papers: SPFT-SQL's larger
models sit at or below the OmniSQL harness, yet its 1.5B BIRD row is above every
published 3B row, and the parts it names are worth a few points each at 1B in
CodeS's ablation. The 1.5B rows are partly explained by the input and the rest is
not explained by anything published (checkpoint, decoding, a vote or few-shot
examples would each be guesses).

(b) Our levels. No training: 29.47 BIRD dev sits with 27.44, 27.5, 28.40 and 28.6,
three of them with richer inputs (values, descriptions, gold tables); 68.05
Spider test sits with 67.61 (SLM-SQL, vote of 16) and 69.2 (SQL-Factory, split
n.s.). Against: SPFT-SQL above (72.3, 40.6) and ExSPIN below (58.4, 20.2). SFT:
42.57 to 43.68 BIRD sits with 43.94 (querycraft, community), above 39.2
(SQL-Factory) and 0.6 to 1.7 below SPFT-SQL's 44.3; 75.03 Spider test sits
between 73.2 (SQL-Factory) and 78.0 (SPFT-SQL), above ExSPIN's 68.1. Measured
from each paper's own untrained row, SFT adds 6.98 on Spider test here and 5.7 in
SPFT-SQL, 14.2 on BIRD here and 3.7 in SPFT-SQL. Nothing found says our prompt or
decoding is low; the referee's reading rests on the one outlying harness.

(c) Anchoring sentence. The solid sources are peer-reviewed: SLM-SQL (BIRD dev
28.40, Spider test 67.61, prompt printed), ExSPIN and SPFT-SQL (both as printed,
inputs not stated), CodeS (ablations). A sentence that holds as written: "Without
training, Qwen2.5-Coder-1.5B-Instruct reaches 28.40 EX on BIRD dev and 67.61 on
Spider test in SLM-SQL; with undisclosed inputs, two papers of one group report
20.2 and 40.6 on BIRD and 58.4 and 72.3 on Spider test for the same model, so we
compare methods within one prompt and decoding." SQL-Factory (28.6, 39.2) and
Think2SQL (27.5) may be added as preprints. Note that SLM-SQL's 67.61 is a vote
of 16, and its prompt asks for reasoning.

(d) Uncertain: what SPFT-SQL fed its 1.5B baselines and how it decoded. The one
check that settles whether its level is an input effect: evaluate the untrained
Qwen2.5-Coder-1.5B-Instruct on BIRD dev and Spider test with CodeS's released
prompt pipeline (its schema item classifier and BM25 value retriever, which
ExSPIN and SPFT-SQL say they follow), greedy, with evidence. Inference only, a few
thousand rows at 1.5B. Near 40 on BIRD dev: the input explains SPFT-SQL. Near 30:
it does not, and no published setup does. A cheaper partial check is the released
OmniSQL prompt, which SQL-Zero reproduces (38.7 at 3B). Writing to the
corresponding authors (shaomingduan@gmail.com, liuchuanyi@hit.edu.cn) for the
prompt is the other route.
