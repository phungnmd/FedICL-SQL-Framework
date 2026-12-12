# FedExec-SQL: writing plan

How the manuscript is written. What binds the text is in `AGENTS.md`,
Writing. Paths are relative to `paper/manuscript/` unless they start
with a folder of the workspace.

## 1. Who writes, and in what order

A writer agent in its own session (Codex, which the main session runs
from the workspace root with `codex exec -C <workspace> --sandbox
workspace-write -o <report> - < <prompt>`; owner, 2026-12-08, evening.
Gemini Neon through `agy` wrote the rounds earlier that day)
drafts and revises each section, from its lines of the outline and a
prompt of the main session. The main session writes no sentence of the
paper: it keeps the outline, the build, the tools and the notes, reviews
each draft (`AGENTS.md`, Writing), sends the writer its fixes as a
prompt, and commits. The writer does not commit.

The steps (owner, 2026-12-08, after the rewrite of the complete draft;
why: `LAB_LOG.md`, same day):

1. The frame first, approved by the owner once for the whole paper.
   `OUTLINE.md` holds the page budget and, for each section, its goal
   and the steps of its argument. A step says what the reader should
   understand after it and names the few numbers that carry it; it is
   not a list of contents (a list of numbers in a step gives text that
   reads a table aloud). A point that several sections need has one
   place that states it (`OUTLINE.md`, "Mỗi ý nói ở đâu"). A step that
   changes its point, or a claim that widens, changes in the outline
   before the text.
2. The writer writes a whole unit (a section, or a paragraph with its
   step) from the outline; it does not patch sentences across rounds.
   The prompt gives checked facts, the bounds of each claim and what has
   to survive a cut (a definition, an explanation). It gives no sample
   sentence: the writer takes the wording of a prompt and of the outline
   into the text, so any phrase the main session does give is checked
   like a sentence of the paper. Before a prompt or an outline step goes
   out, each statement of fact or of a bound in it is read against its
   row of `CLAIMS.md` (the limit as well as the evidence), its fact row
   and the table it speaks of.
3. Sections that do not depend on one another are written at the same
   time, one writer per file; these writers do not run `make` (the build
   directory is shared), they run `python3 tools/lint.py` on their file,
   and the main session builds once when all are back. Sections that
   depend on another wait for it: the Discussion after the Results, the
   Conclusion and the abstract last. A single writer on its own runs
   `make` and `make lint` itself.
4. The main session reviews in two passes. First the diff against the
   sources: the tables, `CLAIMS.md`, the fact rows, `TERMS.md`. Then the
   PDF from start to end as a reader who has not seen the prompt:
   against section 3 of this file, `WRITING_GUIDES.md`, the sections
   around it and the example papers, not against the frame the main
   session wrote. Findings pass the gate (section 4) and go to the
   writer as one prompt. At most two rounds of fixes: if a unit needs a third, its
   outline step is wrong; the step is rewritten and the unit written
   again. A list of fixes is for what is false or misread. When the
   text reads badly (voice, uneven sections, a weak lead to the problem)
   the writer rewrites it whole in one session from its content, with
   model papers of the field and the advisor's guides as the standard
   and the judgment left to the writer; a list of style rules or of
   sentence-level fixes gives stiff text (owner, 2026-12-09;
   `LAB_LOG.md`, same day).
5. Checks from outside run only when the owner asks for them: a cold
   read (`cold-session`, two sessions; `-t guides` for a read against
   the advisor's guides, `-t guides_full` when every section is
   written; prompts in `paper/notes/cold_read/prompts/`, the guide
   digests beside the guides in `mentor-guideline-feedback/thamkhao/`),
   and an audit that opens the cited papers themselves when sentences
   about them have changed (a fact row can be wrong). Their findings
   pass the same gate.
6. One pass over the whole paper at the end: points stated more than
   once, terms, cross-references, the build, the writing page.

The paper is complete before it is trimmed. One session works on the
paper at a time: after a fork, the earlier session is closed.

The rewrite of 2026-12-11 (owner). The paper takes the advisor's frame
of five sections and his four research questions, and is written new
from `OUTLINE.md`, not assembled from the earlier text. Each section is
one unit, written in one pass from its goal and steps. The writer gets
the outline of the section, the generated tables and macros, the claim
rows and, as a source of checked facts only, the earlier text (tag
`v5`; `OUTLINE.md`, section 8, says where each fact is); it keeps no
paragraph order, opening, transition or sentence of that text. Order:
Section 3, Section 4, Section 2, then Section 1, Section 5 and the
abstract. Before the first prompt goes out the main session finishes
the list "Trước khi viết" of `OUTLINE.md`, section 6 (claims, new
citations with fact rows, floats, equation numbers). The new section
files replace the old ones; the old ones stay in the tag.
One writer session carries the whole rewrite (owner, 2026-12-11): the
sections are written one after another in the same Codex session,
resumed for each section and for each round of fixes (`codex exec
resume <thread id> -`, the id from the first event of the first call
with `--json`), so that voice, terms and what earlier sections said
stay with the writer. No two writers work at once in this rewrite, so
the writer runs `make` and `make lint` itself after each section.

## 2. Sources of a section

- `OUTLINE.md` (the goal and steps of the section, what must be kept,
  its floats, its research question) and `TERMS.md`. The outline is in
  Vietnamese, with a full English version in `OUTLINE_EN.md`; the
  Vietnamese file is the source (the writing page reads it), and the
  two change in the same commit. It says what each step does and gives
  no sentence of the paper.
- The sections already written, and the numbers and tables of
  `generated/` (`numbers.md`, `settings.md`, `tab_*.tex`).
- For the method and the setup, the code
  (`fedicl-sql/fedls_sql/training/dpo.py`,
  `fedicl-sql/fedls_sql/federated/pref_rounds.py`) and
  `paper/notes/RESEARCH_STATE.md`, sections 2 and 3.
- For a cited paper, its fact rows (`checks/`, `bib/report.md`).
- The advisor's feedback on version 1
  (`paper/notes/MENTOR_FEEDBACK_V1.md`) and files
  (`mentor-guideline-feedback/`). The advisor's three writing guides,
  distilled, with what this paper does where they disagree:
  `paper/notes/WRITING_GUIDES.md`; the writer reads it before a section
  and the review checks against it.

`CLAIMS.md` is read after the draft, for the check. `REVIEW_NOTES.md`
holds what waits for the owner. `paper/notes/REBUTTAL_NOTES.md` is for a
response to reviewers, not for writing.

## 3. How the paper reads

- The story every section serves: in federated Text-to-SQL a client
  holds databases that federated fine-tuning never executes a query on;
  executing the model's own queries there gives correct and incorrect
  examples that only the client can label; training on them after a
  supervised warm-up improves the shared model, and the client uploads
  nothing more than before.
- A section or subsection opens with what it does and why the reader
  needs it; a section has a short preamble before its first subsection.
- A step of the method: what the client or the server does, why, how
  the example of Fig. 1 goes through it, then the equation. A symbol is
  introduced in words first. Preliminaries hold only what the method
  uses.
- A results subsection answers its research question in words first.
  The table carries the numbers; the text gives the direction and size
  of the differences that matter and what they mean. The abstract
  carries two or three numbers.
- The discussion says why the findings hold, where they apply, and ends
  with the scope paragraph. The conclusion says what the work shows and
  what is left. Neither repeats the numbers of the results.
- Length follows the model papers (`AGENTS.md`, Writing). Before a
  section is written or grows: how much do the model papers tell for a
  question of this kind; does the paragraph say something its float
  does not; is it already said elsewhere.
- A point is made once, in the place that owns it. A reviewer's
  question goes to `REBUTTAL_NOTES.md`, not into the text.
- Sentences are those of the field: read the same section of an example
  paper first for how it leads its reader. The model papers (owner,
  2026-12-11) sit next to ours by journal or by topic: LESFT (CMC
  87(1)), FedCO (CMC 89(1)) and FedCCM (CMC 86(3)) for the federated
  method paper of CMC; Zhang et al. (ACL 2023) for federated
  Text-to-SQL; OpenFedLLM for federated SFT and DPO; CodeLutra for how
  briefly the local step is stated. Texts in `.sources/examples/` and
  `.sources/<arXiv id>/`. The advisor's example paper and guides stay
  the standard for structure. They supply neither facts nor wording,
  and CodeLutra as a model of voice does not make it the frame of the
  method.
- Conventions: active voice, "we" for a design choice or a finding; a
  citation is a pointer, not a word; a caption names what the float
  shows and explains only what its own labels cannot; a pointer to a
  section is used only where the reader cannot find the place alone;
  an abbreviation is defined at first use; American spelling.

## 4. Checks and tools

| Check | Tool | Stops on |
|---|---|---|
| Build | `make` (`build/main.pdf`, and `build/extended.pdf` from `extended.tex`, the extended results for the code repository, not part of the submission; `make repo-docs` copies it to `fedicl-sql/docs/extended_results/`) | a section that does not compile; an undefined reference; the abstract outside 200 to 400 words |
| Numbers, references, form | `make lint` | a number or setting typed by hand; a key not in `references.bib`; an entry without DOI, arXiv id or stable address. Its notes are read, not obeyed |
| Overlap | `make overlap` | five or more words in a row shared with CodeLutra, OpenFedLLM or an example paper, other than a stock phrase or a name |
| Claims | each claim of the section beside its row of `CLAIMS.md` | a false sentence; a claim beyond its evidence or limit |
| Cited work | each sentence about a cited paper and each cell of Table 1 beside its fact row | a statement without a fact row |
| Own verdict | each section read as a reviewer looking for sentences to quote against the paper (`AGENTS.md`, Writing); every sentence outside Section 2 that names or cites another paper listed and sorted (credit, definition of a baseline, dataset, metric or shared part of the setup, or provenance) | a word that ranks prior work against the method or says the method is like it; a cost, a missing comparison or an unfavorable number outside the place that owns it; a number no table or figure carries; a sentence of provenance (where a value or a detail of ours came from) |
| After a cut | the setup read against the journal's instructions | a run parameter, a rule for a label, split or rating, or the meaning of a row that is no longer in the paper |
| Cold read | `cold-session` skill on the PDF, two independent sessions (`-n 2`), only when the owner asks for one: a section (`-t guides`), the complete draft (`-t guides_full`), a referee read (`-t review`) | nothing; each point passes the gate below, and is weighed against `JOURNAL_BAR.md`, since the simulated reviewers are stricter than CMC |
| Submission | `make submit` | a placeholder or a guess |

The gate. A finding reaches the writer only through it, whether it
comes from a cold read or from the main session's own reading. Each
finding gets one line: the quoted passage, what it was checked against
(the PDF itself, a macro, the code, a fact row, `CLAIMS.md`,
`JOURNAL_BAR.md`), and one verdict:

- **fix**: a sentence is false, or a reader misreads the passage, and
  the line says how;
- **no fix**: neither can be shown, including taste in wording, a
  repetition that costs the reader nothing, an objection the text
  already answers, and a reading that is true and favors the paper;
- **elsewhere**: the point belongs to another section or to the
  extended results of the code repository (`extended.tex`), and is
  fixed there if it is missing;
- **beyond the bar**: to `REBUTTAL_NOTES.md`, not to the text.

A point of a cold read raised by one of the two sessions only is
**no fix** unless it can be checked at once (a number, an equation, a
reference, a quotation) and holds. A fix changes or removes the
sentence at fault; it adds a sentence only when information is missing,
and its line names what is missing. Only **fix** lines go into the
writer's prompt, each with its quotation and the reason. The gate table
of a cold read is saved as `triage.md` beside its reports and deleted
with them. Why: `LAB_LOG.md`, 2026-12-06.

Plan before prose (owner, 2026-12-12). A paragraph that lacks a point,
skips a step or reads as a row of facts counts as misread, so it is a
**fix**, and it is fixed from its argument, not its wording. Each
writing round has two messages to the writer. First the writer returns
an argument plan for every paragraph it will write, saved as
`cold_reviews/<date>_<topic>_plan.md`: per paragraph, its marker, what
the reader should believe after it, the chain of points with their
links (because, so, but), the numbers each step rests on, and the link
to the paragraphs before and after; no sentence of the paper. The main
session checks the plan against `CLAIMS.md`, the outline and the
sections around it (a missing step, a point made twice, a claim beyond
its row, a paragraph without a point), returns the corrections, and
then the writer writes each paragraph whole from the approved plan.
Why: the abstract and Introduction of 2026-12-12 read well once the
prompt gave the chain of the argument; drafts written from lists of
facts read as lists. A fix to wording or a missing fact in a paragraph that
reads well is an edit in place: the paragraph keeps its argument, its
order and its sentences, and only what the fix needs changes, fitted
into the flow; its plan line says so. A paragraph is rewritten whole
only when its argument is at fault (the abstract of 2026-12-12 was
rebuilt from a list of findings for a one-clause fix, lost its
argument and was restored). A fix starts from the paragraph: the writer first
states the paragraph's existing point and chain, then works the fix
into it. The paragraph's point comes from what it must argue, not
from the fix: when the fix concerns that point (it is wrong or
missing), the plan says so and the paragraph is rebuilt around the
corrected point; otherwise the fix serves the existing point. A request
to the writer names the problem a reader meets, not the edit (not "add
a clause", "one clause per finding"). The main session checks plan and
prose against the version before for lost argument (connectives,
reasons, a closing that says what the result means) and returns a
version that argues less, even when every claim holds.


A fact found by a check goes to `checks/NN_checks.md`, a decision for
the owner to `REVIEW_NOTES.md`, a reviewer question to
`REBUTTAL_NOTES.md`; how the text reads is fixed in the text. A report
in `cold_reviews/` is deleted once its findings are placed.

The writing page (owner, 2026-12-03): the owner follows the paper on a
private Artifact with four phases: the frame, the argument outline,
the written paragraphs beside their outline steps, and the laid-out
pages, then a tab of the results the paper uses (`generated/results.md`). `python3 paper/notes/tools/writing_page.py` writes it to
`paper/notes/writing_page/` (generated, not committed) from
`OUTLINE.md`, `sections/*.tex` and `build/`. A paragraph of version 2
carries the comment `%% P <id>` before it, with the id of the outline
step it carries (`%% P 1.2 1.3` when it carries two), so that the page
can pair text and outline. Only when the owner asks
(owner, 2026-12-09; before that, after every section, outline change
or new row), a subagent
on Opus runs the generator and publishes to the same Artifact; the
statuses it shows are those of `OUTLINE.md`, sections 0 and 1, which
the main session keeps current. Artifact:
<https://claude.ai/artifact/G4h3EArkJkuh9gp3gDvB5R> (private; first
published 2026-12-03). An update reads the Artifact, then publishes
`paper/notes/writing_page/index.html` with that address as `url`, the
folder as `root` and every file under `figures/` and `pages/` in
`files`; a published page image that the build no longer has is mapped
to `null`.

Numbers: `make numbers` writes one macro per cell and one `tab_*.tex`
per table from the committed evaluations (`tools/paper_numbers.py`; a
row enters by one line in `ARMS` of
`paper/notes/tools/overview_results.py`), the settings from the
committed configs, and the rows that wait in `generated/missing.txt`.
Result tables print differences in points and no p; the McNemar tests of
the headline comparisons are `tab_tests` in the extended results of the
code repository; the paper names the test and states the outcome.
After a new evaluation: one line in `ARMS`, `make numbers`, `make`, then
read again the sentences that use the row. The other targets are in the
`Makefile`.

## 5. CMC requirements

From the author instructions
(<https://www.techscience.com/cmc/info/auth_instru>, read 2026-11-26 and
2026-12-03); `tools/lint.py` and `tools/charts.py` check what can be
checked.

- Abstract: one paragraph of 200 to 400 words, no citation; 3 to 10
  keywords. CMC papers give the main numbers near the end, and may close
  with one sentence on what they mean (LESFT does); neither is a rule of
  the journal. An abbreviation is defined at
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
  This paper has no Supplementary Materials and no pointer to any; what
  it does not print is in `extended.tex`, kept in the code repository.
- No page limit, but "as concise as possible"; the fee covers 15 pages
  (USD 100 for each page above). Federated papers in CMC have 18 to 23.
  This paper: 20 pages with 44 references (build of 2026-12-11); the
  owner's page budget is in `OUTLINE.md`, section 1.
- Submission: one ZIP with all sources and images, under 200 MB; a
  cover letter (original, unpublished, not under review elsewhere,
  approved by all authors, the commitment to pay the charge). The first
  and the corresponding author cannot change after submission.
- AI tools: use that changes wording or structure is disclosed in the
  acknowledgement (tool, purpose, how the authors reviewed the output),
  and the caption of a diagram prepared with an AI tool names the tool
  and its version.

The owner sets the AI-use statement in the Acknowledgement. Its current
wording is in `paper/manuscript/sections/90_statements_cmc.tex`.
