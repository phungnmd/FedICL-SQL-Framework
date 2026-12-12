# FedExec-SQL paper workspace: agent guide

Instructions for every coding agent here (Codex, Claude Code);
`CLAUDE.md` imports this file. Keep it short: a new rule replaces or
merges with an old one, detail lives in the note it points to, and the
reasons are in `paper/notes/LAB_LOG.md`.

`fedicl-sql/` is a separate Git repository (code, committed results,
package `fedls_sql`) with its own `AGENTS.md`, which holds the code,
GPU and server rules.

## Hard rules

- Honesty: every number traces to a committed result (config, seed,
  predictions, Git SHA) and names its set; no number is invented or
  changed; the notes record what each control really showed; each claim
  is true against everything the notes hold. Privacy here means data
  isolation, not differential privacy.
- Data roles: client data never leaves a client; a teacher runs only at
  the server on public data; test data never becomes training,
  retrieval or teacher data.
- Server and GPU (`fedicl-sql/AGENTS.md`): drive D only; nothing under
  `artifacts/` is deleted, moved or overwritten; peak VRAM under about
  21.5 GiB; server commands are one-line PowerShell; result commits are
  never rebased there.
- Git: two histories (paper here, code in `fedicl-sql/`), work on
  `main`; commit messages never mention AI tools; author settings never
  change; never commit adapters, weights, caches or `artifacts/`.
- Results from before the reset of 2026-11-17 (tag
  `archive/pre-reset-2026-11-17`, local `archive/`) are never quoted or
  built on. Processed BIRD data and teacher outputs may be reused;
  starting from an old adapter needs the owner's yes.

## How to work

- Aim: a paper accepted at CMC (`paper/notes/JOURNAL_BAR.md`), with a
  clear story and a visible effect. The bar is what CMC requires and
  publishes, no stricter; what published papers do is open to us once
  checked in the paper or its code.
- Notes and earlier decisions are defaults. They are never the reason
  to keep a weaker choice or to accept a weakness: take the better one,
  update the note, report it. A change of direction (method, journal, a
  new run) is proposed with the numbers and asked first. A target the
  owner sets is given: say what reaches it.
- Setups, comparisons and tables are chosen where the gain over the
  baselines in the same setup shows. A part of the method stays on a
  gain; nothing is added only to raise a number. A short run settles a
  direction before long ones.
- Statistics as the model papers use them: a positive difference is a
  gain and is stated by its size, also when it is large on one
  benchmark and small on the other. Seeds and significance tests are
  worth having where a claim rests on them (a small difference a reader
  would doubt, a claim of no difference); the papers we stand beside
  mostly report none, so they are not demanded elsewhere or sold as a
  strength.

## The project

- Topic: federated Text-to-SQL. Organizations train one small language
  model together; only that model is deployed.
- Method: after FedAvg SFT warm-up rounds, in each preference round a
  client samples queries from the global model, executes them on its
  own databases, labels them against the gold result, pairs correct
  with incorrect samples and trains with DPO plus an NLL term; the
  server averages the LoRA adapters. Baselines: FedAvg SFT and
  federated DPO as published (fixed pairs, fixed reference, no NLL).
  Server pre-training with the same loss is secondary; a teacher is not
  part of the method. Story: `paper/notes/RESEARCH_STATE.md`, section 3;
  claims: `paper/manuscript/CLAIMS.md`.
- Questions and frame are the advisor's
  (`mentor-guideline-feedback/1-FedExec-SQL-Outline.pdf`): RQ1 to RQ4
  as worded in `paper/manuscript/OUTLINE.md`, section 7, and his five
  sections with his headings. Each RQ is answered as worded; missing
  evidence is run, the question is not reworded. The paper is written
  new from `OUTLINE.md`; the old text (tag `v5`) is a source of facts
  only.
- Setup: Qwen2.5-Coder-1.5B-Instruct; 5 clients on BIRD train and 5 on
  Spider train (`alpha_0.1/k5`). BIRD dev (1,534 rows) carries the main
  rows, baselines, ablations and federated setups; Spider test (2,147
  rows) carries the breadth rows, and settings may be chosen on it, so
  no number is called held-out. EX is the headline metric; test-suite
  accuracy only under the official suite on Spider dev.
- Prompt, training recipe and decoding follow widely used papers
  (`LITERATURE.md`, section 1.19). One prompt serves training, sampling
  and evaluation. No repetition penalty; nothing is inherited from a
  model's generation config.
- No Supplementary Materials. What the paper does not print goes into
  `paper/manuscript/extended.tex` (PDF in
  `fedicl-sql/docs/extended_results/`).
- Compute: RTX A5000, 24 GB.

## Read first

1. `paper/notes/RESEARCH_STATE.md`: question, setup, method, results,
   open points.
2. `paper/notes/PIPELINE_NEXT.md`: what to run now and what is running.
3. `paper/notes/LAB_LOG.md`: runs and decisions, newest first; the
   paper's results in `paper/manuscript/generated/results.md`
   (`make numbers`).
4. For the manuscript: `paper/notes/WRITING_PLAN.md`.

## Defaults

Use these unless another way is simpler; say so in one line.

- GPU work goes into `fedicl-sql/queues/active.toml`, drained by
  `scripts/gpu_worker.py`. The owner's commands are in
  `PIPELINE_NEXT.md` (first screen: `Status`, `Run now`, `Running and
  queued`, `Reference`; no history; estimates marked) and in chat; push
  when it changes.
- Before queuing a line, compare its resolved commands with the line it
  is compared against and read one rendered prompt decoded from its
  token ids. A new line reuses finished rounds it shares. A cut run is
  reported as partial.
- Log runs and decisions briefly in `LAB_LOG.md`; commit small, with
  conventional messages.
- Subagents run on Opus.
- Diagrams follow `paper/figures/STYLE.md`.
- `paper/notes/overview.html` and the writing page (private Artifact)
  are updated only when the owner asks (`WRITING_PLAN.md`, section 4).

## Writing

- For the owner (works alone, learning ML): plain words, short notes;
  Vietnamese keeps common technical terms in English; no emojis, no em
  dashes. For the advisor: tables carry the numbers with the best value
  of each column highlighted.
- The manuscript is for a CMC reader who knows federated learning or
  Text-to-SQL, often not both. A writer agent (Codex) drafts and
  revises. The main session keeps the outline, build and notes, reviews
  each draft against `checks/`, `CLAIMS.md`, the code and the sections
  already written (once also as a hostile reviewer), and hands fixes to
  the writer as a prompt through the gate of `WRITING_PLAN.md`, section
  4; it writes no sentence of the paper. Before writing or rewriting
  paragraphs, the writer first gives an argument plan, a few lines per
  paragraph: what the reader should believe after it, the chain of
  points with their links (because, so, but), the numbers each step
  rests on, and its link to the paragraphs around it; no sentence of
  the paper. The main session checks the plan against `CLAIMS.md` and
  for missing steps or points said twice, and only then the writer
  writes the prose from it. A paragraph whose argument is at fault is
  rewritten whole; a fix to wording or a missing fact is made in place,
  keeping the paragraph's argument, order and voice. Notes are never
  a source of wording.
  Cold reads run only when the owner asks.
- Truth: numbers are generated macros; every statement about a cited
  paper has a fact row; no claim goes beyond `CLAIMS.md`, which is
  corrected when wrong; no number that no table or figure carries.
- Voice: academic, as in the model papers (LESFT, FedCO, FedCCM), whose
  authors present their work to its advantage. Each paragraph is a
  connected argument that leads with what the method does, not a row
  of points put down to cover the facts. A limit decides which claim is
  made, inside the Conclusion's short limitations paragraph; the text
  does not argue against itself or rank a prior paper against ours.
- Credit: a citation at the sentence that uses an idea, with one
  neutral description. Outside related work, a cited sentence stays
  only for credit or to define a baseline, dataset, metric or shared
  setup; where our values came from stays in the notes. CodeLutra
  (arXiv 2411.05199) is never the frame of the method; it is described
  once, in subsection 2.4. Table 1 lists federated methods only.
- Length like the model papers, by choosing, not squeezing: each RQ
  gets the evidence it needs, a results paragraph gives the one or two
  numbers it rests on, a thing is said once; what leaves goes to
  `extended.tex`.
- No trace of the lab (notes, dates, decisions, claim numbers). Terms
  and notation follow `TERMS.md`; a new symbol enters it in the same
  commit.
