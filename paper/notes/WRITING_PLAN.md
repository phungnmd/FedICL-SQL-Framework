# FedExec-SQL: writing plan

How the manuscript is written. Its sections and floats are in
`manuscript/OUTLINE.md`, the evidence and limit of each claim in
`manuscript/CLAIMS.md`, what waits for the owner in
`manuscript/REVIEW_NOTES.md`. What binds the text is in `AGENTS.md`,
Writing; section 3 here says how the paper should read. Paths are
relative to `paper/manuscript/` unless they start with a folder of the
workspace.

## 1. Who writes

| Session | Does |
|---|---|
| Main session | has full authority over the writing: decides what a section has to make clear to the reader; points the writer to its sources (the entry of the section in `OUTLINE.md`, its tables and figures, the code of the method, the fact rows of the cited papers) and names the macros; reads the result; edits the text itself where that is quicker than a message; builds, checks and commits; applies the owner's and the advisor's remarks |
| Writer | one agent kept for the whole paper, a subagent on Opus (Agent tool, continued with `SendMessage`) unless the owner names another. It reads the paper as it stands and the sources of the section, writes and revises the section files in sentences of its own, asks for what is missing, and commits nothing. It is not given `CLAIMS.md` |
| Reviewer | one isolated `cold-session` on Opus, kept through the writing (`run.sh -t section -k`, then `-r HANDLE`). It sees the PDF alone and reads each part after it is written or revised |

The main session may also start single-purpose helpers on Opus for the
checks of section 4 (fresh read, claim audit, cited-work audit). There is
no brief or notes file per section: the message to the writer is the
instruction. The state is in the files, so a new session takes over by
reading them (section 2).

The loop of a section: the main session gives the task; the writer
writes; `make` and `make lint`; the main session checks each claim of
the draft against `CLAIMS.md` and corrects what goes beyond its evidence
or limit; the reviewer reads the PDF; the main session sorts the
findings (section 4), fixes or passes on what matters, and commits. A
section is committed when it is written; the paper is complete before
it is trimmed.

## 2. Starting a main session

Read, in this order:

1. `paper/notes/RESEARCH_STATE.md`, sections 2, 3.1, 3.6 and 5.0; the
   first screen of `paper/notes/PIPELINE_NEXT.md`.
2. `OUTLINE.md`, `TERMS.md`, `CLAIMS.md`, `REVIEW_NOTES.md`.
3. The sections as written (`sections/`) and the generated numbers and
   tables (`generated/numbers.md`, `settings.md`, `tab_*.tex`).
4. The checks file of the section in hand (`checks/NN_checks.md`); for
   Related work also `checks/02_related_rows.md`,
   `checks/02_related_table1_rows.md` and `bib/report.md`.
5. For the method and the setup, the loss and the round in the code
   (`fedicl-sql/fedls_sql/training/dpo.py`,
   `fedicl-sql/fedls_sql/federated/pref_rounds.py`).
6. The advisor's feedback on version 1 and how it is handled:
   `paper/notes/MENTOR_FEEDBACK_V1.md`; the advisor's files are in
   `mentor-guideline-feedback/` (outline, illustration, formulation, an
   example paper for the way a paper leads its reader, three writing
   guides).

## 3. How the paper reads

Version 1 was accurate and hard to follow (advisor, 2026-12-03). Its
abstract, introduction, results and conclusion were assembled from the
claim notes, so their sentences were those of the notes: "is above" for
every comparison, "the databases of the clients", the same five numbers
in six places, a scope phrase in every claim. Version 2 is written for
the reader of `AGENTS.md`, Writing, and explains.

- The story, which every section serves: in federated Text-to-SQL a
  client holds databases that federated fine-tuning never executes a
  query on; executing the model's own queries there gives correct and
  incorrect examples that only the client can label; training on them
  after a supervised warm-up improves the shared model, and the client
  uploads nothing more than before.
- The introduction follows the order a newcomer needs: the task and why
  it is trained across organizations; what federated fine-tuning learns
  from and what it leaves unused (the challenges and the gap, as prose);
  the idea, with Fig. 1; the framework in brief; the headline result;
  the contributions, each pointing to its section; the roadmap of the
  paper.
- A section or subsection opens by saying what it does and why the
  reader needs it. A section has a short preamble before its first
  subsection.
- A step of the method is told in this order: what the client or the
  server does, why, how the example of Fig. 1 goes through it, then the
  equation. A symbol is introduced in words before it stands in an
  equation. Preliminaries hold only what the method uses.
- A results subsection answers its research question in words in its
  first sentences. The table carries the numbers; the text gives the
  direction and size of the differences that matter and says what they
  mean. The abstract carries two or three numbers, the introduction the
  headline ones.
- The discussion says why the findings hold, compares them with earlier
  results that measure the same thing, says where they apply and ends
  with the scope paragraph. The conclusion says what the work shows and
  what is left; neither repeats the numbers of the results.
- A point is made once, in the place that owns it; other places refer
  to it.
- Sentences are those of the field. Before writing a section, read the
  same section of one example paper for how it leads its reader (the
  advisor's example paper; in `.sources/examples/`, LESFT, CMC 87(1),
  and LoRA, arXiv 2106.09685). They supply neither facts nor wording.
  Ordinary verbs and possessives are the default: a method outperforms
  a baseline or improves EX by a number of points, clients' databases,
  the current global model.
- Conventions (the advisor's guides): active voice, with "we" for a
  design choice or a finding; a citation is a pointer, not a word
  ("Liu et al.~\cite{x} show", not "[12] shows"); a caption can be read
  without the text; an abbreviation is defined at first use; American
  spelling; no em dashes.

## 4. Checks

| When | Check | Tool | Stops on |
|---|---|---|---|
| Every build | Build | `make` | a section that does not compile; an undefined reference; the abstract outside 200 to 400 words. The page count is printed |
| Every build | Numbers, references, form | `make lint` | a number or a setting typed by hand; a key not in `references.bib`; an entry without DOI, arXiv id or stable address. Its notes (lab words, an undefined abbreviation) are read, not obeyed |
| A section is written | Overlap | `make overlap` | a run of five or more words shared with CodeLutra, OpenFedLLM or an example paper, other than a stock phrase or a name |
| A section is written or revised | Review | the kept reviewer reads the PDF of the section with the pages before it | nothing; its findings are sorted as below |
| A full draft; before sending | Fresh read | a new isolated `cold-session` (template `review`) reads the whole PDF | nothing; the same |
| A section is written; a full draft; before sending | Claim audit | the main session (a helper for a full draft) reads each claim beside its row of `CLAIMS.md` and looks for a committed result that contradicts it | a false sentence; a claim beyond its evidence or limit |
| The same | Cited-work audit | a helper opens every sentence about a cited paper and every cell of Table 1 at its locator | a statement without a fact row, or a row the paper does not support |

Where a finding goes:

| Finding | Place |
|---|---|
| A fact that stays true whatever the draft says (a number, a setting, what the code does, what a cited paper states) | `checks/NN_checks.md` |
| How the text reads | fixed in the text; no file |
| What only the owner can decide | `REVIEW_NOTES.md` |
| What a reviewer will ask | `paper/notes/REBUTTAL_NOTES.md`; it is read when a response is written, not when a section is |
| What was done | `paper/notes/LAB_LOG.md` and the commits |

A cold-read report in `cold_reviews/` is deleted once its findings are
placed. The simulated reviewers are stricter than CMC: each point is
weighed against `JOURNAL_BAR.md` before it becomes a run or a sentence.

## 5. Numbers and tables

`tools/paper_numbers.py` writes one macro per cell and one `tab_*.tex`
per table from the committed evaluations (through
`paper/notes/tools/overview_results.py`; a row enters by one line in
`ARMS`) and lists the rows that wait in `generated/missing.txt`. Result
tables print differences in points and no p; the exact McNemar tests of
the headline comparisons, Holm-corrected over their one table, are
`tab_tests` in the Supplementary Materials, and `generated/numbers.md`
keeps the raw p of every pair. `tools/paper_settings.py` writes the
settings from the committed configs. When an evaluation is committed:
one line in `ARMS`, `make numbers`, `make`, then read again the
sentences that use the row and replace its `\expect` guesses.

## 6. Tools and folder

| Tool | Use |
|---|---|
| `make`, `make numbers`, `make figures`, `make floats` | the PDF (`build/main.pdf`, `build/supplement.pdf`); macros, tables and settings; charts; every float on its own |
| `make lint`, `make inventory` | `tools/lint.py`: numbers, references, journal form, lab words; the macros and citation keys of every section |
| `make overlap` | `tools/overlap.py` against the sources in `.sources/` |
| `make submit` | the flat source the journal asks for, compiled (`tools/flatten.py`); stops on a placeholder or a guess. It carries the numbers of the Supplementary Materials as text, since the manuscript reads them through `xr-hyper` |
| `tools/abstracts.py`, `tools/table_lint.py`, `tools/pages.py` | abstracts of the references into `.sources/`; table conventions; the page count of a build |
| `cold-session` skill | isolated sessions on Opus: the kept reviewer, the fresh read |
| TeX | TeX Live 2026 basic with the packages of `tsp.cls` in the user tree; the `Makefile` puts the `l3` folders of the system tree first on `TEXINPUTS` |

```text
paper/manuscript/
  main.tex  supplement.tex  macros.tex  floats.tex  references.bib  Makefile
  Definitions/     the class of Tech Science Press
  sections/        00_abstract ... 07_conclusion, 90_statements_cmc, S*_ (Supplementary Materials)
  generated/       numbers, settings, tab_*.tex, missing.txt, the prompts
  figures/         fig_*.pdf (drawn in paper/figures/)
  OUTLINE.md  CLAIMS.md  TERMS.md  REVIEW_NOTES.md
  checks/          NN_checks.md, the fact rows of Related work
  bib/report.md    how each reference was verified
  cold_reviews/    reports of the cold reads that are still open
  build/           outside Git: the PDFs and what a build leaves
  .sources/        outside Git: arXiv sources for make overlap, abstracts.json, examples/
  tools/
```

## 7. CMC requirements

From the author instructions
(<https://www.techscience.com/cmc/info/auth_instru>, read 2026-11-26 and
2026-12-03); `tools/lint.py` and `tools/charts.py` check what can be
checked.

- Abstract: one paragraph of 200 to 400 words, no citation, ending with
  the main numbers; 3 to 10 keywords. An abbreviation is defined at
  first use in the abstract, in the text and at the first figure or
  table.
- Structure: Introduction, Methods, Results, Discussion, Conclusions is
  recommended, not required. Headings of at most three levels.
- Vancouver references with the DOI where one exists, the first six
  authors before "et al.", at most 5 references in one bracket.
- Figures at most 16.51 cm wide and 20 cm high; labels in Arial or
  Helvetica of 8 pt or more; panels in one file, lettered A, B, C; line
  art as vector; no citation inside a figure. Tables and algorithms are
  editable, not images.
- The setup names each piece of software with its version and maker,
  and the run parameters.
- Back matter in this order: acknowledgement, funding statement, author
  contributions (CRediT wording), availability of data and materials,
  ethics approval ("Not applicable"), conflicts of interest; then
  Supplementary Materials, appendices and references. Supplementary
  items are cited with the prefix S and do not duplicate the main text.
- No page limit, but "as concise as possible"; the fee covers 15 pages
  (USD 100 for each page above). Federated papers in CMC have 18 to 23.
- Submission: one ZIP with all sources and images, under 200 MB; a
  cover letter (original, unpublished, not under review elsewhere,
  approved by all authors, the commitment to pay the charge). The first
  and the corresponding author cannot change after submission.
- AI tools: use that changes wording or structure is disclosed in the
  acknowledgement (tool, purpose, how the authors reviewed the output),
  and the caption of a diagram prepared with an AI tool names the tool
  and its version.

The AI-use statement, in the Acknowledgement, is set by the owner and is
not edited: "During the preparation of this manuscript, the authors used
Claude (Anthropic; model Claude Fable 5.2) for drafting and revising the
text from the authors' results, analyses and outline, and for assistance
in writing the code of the experiments. The authors subsequently
reviewed and revised the relevant content and accept full responsibility
for the article."
