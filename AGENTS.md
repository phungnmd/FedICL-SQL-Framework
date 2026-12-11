# FedExec-SQL paper workspace: agent guide

The instruction file for every coding agent in this workspace (Codex,
Claude Code, and others); `CLAUDE.md` imports it. Rules are few and
general on purpose: a new rule replaces or merges with an old one, and
detail lives in the note it points to. Why a rule exists is in the
agents' memory and `paper/notes/LAB_LOG.md`, not here.

The nested `fedicl-sql/` directory is a separate Git repository (code and
committed results, Python package `fedls_sql`) with its own
`fedicl-sql/AGENTS.md`. The GPU server holds only that repository, so the
code, GPU and server rules live there.

## How to work

- The aim is a paper that reads well and can be accepted at the target
  journal: a method with a clear story and a visible effect.
- Rules, notes and earlier decisions are working defaults. A choice has
  to be not false, help the paper and look sound to a reviewer. A note
  (`CLAIMS.md`, `OUTLINE.md`, an earlier decision) is never the reason
  to keep a weaker choice: take the better one, change the note, and
  report it as done. A change of direction (the method, the journal, a
  new run) is said with the numbers and asked first.
- The bar is what the target journal requires and publishes, no
  stricter. What published papers do is open to us once checked in the
  paper or its code (name the paper; say when it was not checked), and
  the choice has to be sound on its own, not one that only lowers the
  baselines. A row, control or check beyond the bar is not run for the
  paper, or stays in the notes for a reviewer. A point of the simulated
  reviewers is weighed against the bar before it becomes a run or a
  sentence.
- The paper shows the method where its effect shows: setup, model,
  prompt, comparisons and tables are picked for the gain over the
  baselines in the same setup, not for the highest level. A part belongs
  to the method when it fits the story and shows an effect; nothing is
  added only to raise a number.
- An assessment of the paper for the owner is impartial: a rule or a
  note of this project is never the reason a weakness is acceptable.
- Look for ideas from the task itself, and put a short run that settles
  a direction before long ones.
- A target the owner sets (a chance of acceptance, a level) is taken as
  given: the reply says what reaches it and how it is counted, and the
  work goes on. Whether it can be guaranteed is not discussed, and a
  direction that does not help it is not proposed.

## The project

Paper: *FedExec-SQL* (title in `paper/manuscript/main.tex`; the code
package keeps its name, `fedls_sql`), a journal paper written for CMC
alone (`paper/notes/JOURNAL_BAR.md`).

- Topic: federated Text-to-SQL. Organizations train one small language
  model together, and only that model is deployed.
- Method. Federated SFT learns from the gold SQL of each question; it
  executes neither the gold SQL nor the model's queries on the databases
  a client holds, and no execution result enters its loss. The method
  uses them: after warm-up rounds of FedAvg SFT, in each preference
  round a client samples queries from the round's global model, executes
  them on its own databases, labels them against the gold result, pairs
  correct with incorrect samples and trains with a DPO term plus an NLL
  term; the server averages the adapters. It is judged against the
  federated baselines (FedAvg SFT, and federated DPO as published: fixed
  pairs, fixed reference, no NLL term), and its novelty is stated
  against them. A part is kept on a measured gain. Pre-training at the
  server with the same loss is a secondary part; a teacher is a research
  direction, not part of the method. Story: `RESEARCH_STATE.md`,
  section 3. Claims: `paper/manuscript/CLAIMS.md`.
- Research problem and questions: the advisor's
  (`mentor-guideline-feedback/1-FedExec-SQL-Outline.pdf`; owner,
  2026-12-10), in his order. RQ1: does execution-guided preference
  optimization improve on conventional federated SFT. RQ2: how
  effective is the framework with heterogeneous, non-IID clients. RQ3:
  what communication and computational overhead LoRA-based federated
  preference optimization incurs. RQ4: what client-side execution
  feedback, preference construction and federated aggregation each
  contribute. The paper is arranged by them and answers each as it is
  worded; when the evidence does not answer one, the missing evidence is
  named and run, and the question is not reworded to fit the results.
  Two changes, by the owner (2026-12-11): RQ2 drops "handling", since
  the method has no part for non-IID data, and RQ3 asks for the
  overhead of the framework instead of the reduction through LoRA,
  which every baseline shares (`OUTLINE.md`, section 7).
  The rest of the advisor's outline is followed where it is true of
  this work; what is not taken, with the reason, and the exact wording
  of the questions are in `paper/manuscript/OUTLINE.md`, sections 3
  and 7.
- Frame of the paper: the advisor's five sections, in his order and
  with his headings (Introduction, Related Work, Methodology,
  Experimental Setup and Results, Conclusion; owner, 2026-12-11). The
  paper is written new from `OUTLINE.md`, each section in one pass;
  the earlier text (8 sections, tag `v5`) is a source of checked facts
  only, never of structure, paragraph order or sentences.
- Closest centralized work: CodeLutra (arXiv 2411.05199). It is not the
  frame of the method: no note or section defines the method or its
  contributions as differences from it. Notes: `RESEARCH_STATE.md`,
  section 3.6. Paper: see Writing.
- Default setup: Qwen2.5-Coder-1.5B-Instruct, 5 clients on BIRD train
  and 5 on Spider train (`alpha_0.1/k5` each). Another model or setting
  may be proposed.
- Datasets: BIRD is the main dataset (the main rows, every baseline, the
  ablations, the federated setups); Spider carries the breadth rows
  (other models, variant sets). Test-suite accuracy is printed under the
  official suite alone, on the Spider dev sets; EX is the headline
  metric. The suite generated for BIRD dev stays in the notes.
- BIRD numbers are BIRD dev (1,534 rows; its test set is not public).
  Spider numbers are Spider test (2,147 rows); rounds, steps and settings
  may be chosen on it. The notes record what was chosen on which set; the
  paper calls no number held-out.
- Prompt, training recipe and decoding follow widely used papers,
  checked in the paper or its code (`LITERATURE.md`, section 1.19). One
  prompt serves training, sampling and evaluation; the paper describes
  it and the code repository holds it.
- The paper has no Supplementary Materials (owner, 2026-12-09), as the
  federated papers of CMC have none. A number the text states is in a
  table or figure of the paper, or it is not stated. What the paper
  does not print (settings, labeling rules, tests, results by round,
  seed and client, further analyses) is one document,
  `paper/manuscript/extended.tex`, whose PDF is kept in the code
  repository under `fedicl-sql/docs/extended_results/`; the paper
  points to the repository for code and reproduction, not for results.
- Compute: RTX A5000 cards with 24 GB; a direction has to fit in memory
  and run time.

## Read first

1. `paper/notes/RESEARCH_STATE.md`: question, setup, method, what the
   results show, what is open.
2. `paper/notes/PIPELINE_NEXT.md`: what to run now and what is running.
3. `paper/notes/LAB_LOG.md`: runs, results and decisions, newest first.
   The results the paper uses, in one file:
   `paper/manuscript/generated/results.md` (written by `make numbers`).
4. For work on the manuscript: `paper/notes/WRITING_PLAN.md`.

Add another note only when the work needs it.

## Earlier work

The project was set up again from clean on 2026-11-17: the prompt of
every earlier adapter carried a sentence left from another project, and
most rows were decoded with a repetition penalty nobody had set. Both
repositories as they were are at the tag `archive/pre-reset-2026-11-17`
and in the local `archive/` folder (ignored by Git, not on the server).

- Everything measured before 2026-11-17 is reference only: never quoted
  as a result, and no claim is built on it. Material older than
  2026-11-05 is not read unless the owner asks.
- Processed data and teacher outputs on BIRD may be reused. Starting
  from an earlier adapter needs the owner's yes.
- The code keeps no branch, field or default for the sake of an old
  result.

## Hard rules

Few, and each prevents a real failure.

- Honesty: we always know the true picture. Every number traces to a
  committed result (config, seed, predictions, Git SHA) and names its
  set, the notes record what each control really showed, and no number
  is invented or changed. Each claim is true against everything the
  notes hold. The closest work is cited. Privacy here is data isolation,
  not differential privacy.
- Data roles: client data never leaves a client; a teacher runs only at
  the server on public data; test data never becomes training, retrieval
  or teacher data.
- Server and GPU: follow `fedicl-sql/AGENTS.md`. In short: drive D only;
  nothing under `artifacts/` is deleted, moved or overwritten; peak VRAM
  stays under about 21.5 GiB; server commands are PowerShell on one
  line; result commits are never rebased there.
- Git: two separate histories (paper here, code and results in
  `fedicl-sql/`); work on `main` in the owner's checkouts; commit
  messages never mention AI tools; never change the author settings;
  never commit adapters, weights, caches or `artifacts/`.

## Defaults

Use these unless another way is simpler; say so in one line when you
deviate.

- GPU work goes into `fedicl-sql/queues/active.toml` and is drained by
  `scripts/gpu_worker.py`. The commands the owner runs are written in
  `PIPELINE_NEXT.md` and given in chat; push when that file changes.
- Before queuing a new line, compare its resolved commands with the line
  it is compared against (prompt, decoding, length limit, training
  recipe), and print one rendered prompt, decoded from its token ids,
  and read it. Decoding uses no repetition penalty; no setting is
  inherited from a model's generation config.
- Run an experiment on the setup it stands for. A cut version is fine
  for a quick read; say what is cut and report the result as partial.
- A new line reuses the finished rounds it shares with an existing line
  and does not train them again.
- Log runs and decisions briefly in `LAB_LOG.md`. Commit small, with
  conventional messages.
- Subagents run on Opus; the larger model is for the main session.
- Diagrams follow `paper/figures/STYLE.md`: start from `template.svg`,
  render with `render.py`, open and check the PNG before committing.
- `paper/notes/overview.html` is the owner's project page. It is updated
  only when the owner asks, from committed results, through
  `paper/notes/tools/overview_results.py`; each update sets its
  `Cập nhật` stamp and adds a line to its update log.
- The writing page shows the manuscript by phase (frame, argument
  outline, written paragraphs, laid-out paper). It is generated, never
  edited by hand, by `paper/notes/tools/writing_page.py` from
  `paper/manuscript/OUTLINE.md`, the sections and the build, and it is
  published as the owner's private Artifact. It is regenerated and
  published only when the owner asks, by a subagent on Opus, never
  after a change on its own (`paper/notes/WRITING_PLAN.md`, section 4).

## Writing

- Notes, reports and replies: the owner works alone and is learning ML.
  Plain words, short documents, progress told by runnable step and
  result; Vietnamese keeps common technical terms in English. No emojis,
  no em dashes. A report for the advisor: tables carry the numbers, the
  best value of each column is highlighted, the text says what they mean.
  `PIPELINE_NEXT.md` answers on its first screen what to run now and
  what is running (`Status`, `Run now`, `Running and queued`,
  `Reference`), with no history; estimates are marked as estimates.
- The manuscript (`paper/manuscript/`) is written for a reader of CMC:
  a researcher in applied machine learning who knows federated learning
  or Text-to-SQL, often not both, and has never seen this project. It
  explains: the problem and the gap, the idea with an example, the
  method step by step, what the experiments show, in the vocabulary and
  sentence patterns of the published papers of the field. How:
  `paper/notes/WRITING_PLAN.md`.
- A writer agent in its own session drafts and revises the text, from
  the outline, the method, the tables and the prompts of the main
  session. The main session keeps the outline, the build and the notes,
  reviews each draft and hands its fixes to the writer as a prompt; it
  writes no sentence of the paper. Fixes are for what is false or
  misread; text that reads badly is rewritten whole by the writer from
  its content, with model papers and the advisor's guides as the
  standard, not patched by a list of style rules. The notes
  (`CLAIMS.md`, this file, the lab log) are lab shorthand: they say what
  is true and how far it goes and are never a source of wording. No
  count of words or characters, list of words or measure of style
  steers a sentence; text is shortened by cutting repetition, never by
  compressing meaning.
- Truth binds the text: the hard rules, numbers as generated macros
  (`??` or `\expect{value}` until a row is committed), a fact row for
  every statement about a cited paper, and no claim beyond its evidence
  and limit in `CLAIMS.md`, which is corrected when it is wrong.
- A review also reads a section once as a reviewer who looks for
  sentences to quote against the paper; each one that no claim needs
  is removed or reshaped.
- A review reads a section against `checks/`, `CLAIMS.md`, the code and
  the sections and figures already written, terms and symbols alike.
  An instruction, sentence or formula handed to whoever writes the text
  is checked the same way before it is handed over. A finding reaches
  the writer only through the gate of `paper/notes/WRITING_PLAN.md`,
  section 4. The main session does this reading itself; a cold read
  (two independent sessions) runs only when the owner asks for one.
- The paper argues its case in the voice of an author presenting
  results, as the model papers do (LESFT: "consistently outperforms
  strong baselines"; FedCO: "significantly improves accuracy and
  convergence"; FedCCM: "the results confirm the effectiveness"): a
  result is stated as what the method achieves, with the verbs of the
  field, wherever the numbers support it (owner, 2026-12-11). It is not
  written as an account or a defense: no sentence explains a procedure
  inside a result, answers an objection nobody raised, or softens a
  gain ("holds", "persists", "measured", "consistent with this
  interpretation"). It leads with what the method does, on the measure
  where the effect shows. A limit decides which claim is made; it does
  not become a hedge inside the sentence. Limitations and extensions are two short
  paragraphs of the Conclusion, as the advisor's outline places them.
  Weaknesses are told to the
  owner, not volunteered in the paper. A sentence that rates the work
  down is the paper's own verdict against itself, and a reviewer
  repeats it (the outside review of 2026-12-09 took its
  limits on novelty from our own sentences). So the text has no word
  that ranks a prior paper against our method or says ours is like it
  ("closest", "as in", "similar to", "builds on", "inspired by"), no
  cost, missing comparison or unfavorable number outside the place
  that owns it (the added computation of the preference rounds: the
  results for RQ3 and one clause of the limitations), and no number
  that no table or figure of the paper carries. A measurement that the
  surveyed papers of the same kind do not report (LoRA against full
  fine-tuning) stays in the notes; having it is not counted as a
  strength of the paper. The same holds for training seeds and
  significance tests, which no CMC paper read reports: they are never
  a strength in an assessment, and more of them is not proposed unless
  a claim of the paper needs it. A gain is a gain: a claim, a component
  or an assessment is not held back because a p-value is above a
  threshold or only one seed ran, as the published papers do not; the
  size of the difference is what is stated. The ranking words of these notes ("closest work") are lab
  words and stay in the notes.
- Prior work is credited by what is true and can be checked: a
  citation at the sentence that uses its idea, one neutral description
  of what that work does, placed among the other works of its line.
  Crediting is never left out; rating is never added. A setting is
  stated by its value. A source is named for a value only where the
  reader needs it to accept the value (the coefficient of a baseline
  taken from its code); where our own values came from stays in the
  notes for a reviewer.
- The test for these two rules is what a sentence makes the reader
  do, not which words it has. Outside the related-work section, a
  sentence that names or cites another paper stays only when the
  reader needs it: credit for an idea (once in the Introduction and
  once where the method states it), or the definition of a baseline,
  a dataset, a metric or a part of the setup that every row shares
  (the prompt). Anything else it tells (where a value or a detail of
  ours came from) is provenance: true, kept in the notes, not printed. A review lists every such sentence and
  sorts it; a rule or an earlier decision that asks for one of them
  is checked by the same test before it is followed.
- Length (owner, 2026-12-11): the paper is about as long as the
  published papers beside it (the model papers of
  `paper/notes/WRITING_PLAN.md`, section 3), and gets there by choosing,
  not by squeezing. A research question gets the evidence it needs, not
  everything that was measured; a results paragraph states its finding
  with the one or two numbers it rests on and leaves the cells to the
  float; a thing is said in one place; a setup is told at the length
  those papers give it. This is a way of working, not a limit: there is
  no quota of pages, paragraphs or floats, and what an argument needs
  is written. What leaves goes to the extended results, and the paper
  still gives the run parameters with their values, how a label, a
  split or a metric is made, and what each row and mark of a float is;
  a cut is checked against this before it is committed.
- The text carries nothing of the lab (no note, date, decision, claim
  number, lab word, or account of how a value was chosen) and uses the
  terms and the notation table of `TERMS.md`; a new symbol enters the
  table in the same commit. The federated design is presented as ours;
  the local step, which published centralized work also has, is
  credited by citation where the Introduction names it and at the
  objective. CodeLutra is described once, by what it does, in the
  related-work subsection on preference optimization (2.4), the
  one place that names it; Table 1 lists federated methods only.
