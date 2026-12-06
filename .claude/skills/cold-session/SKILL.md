---
name: cold-session
description: Use when the owner wants an independent, impartial or outside view (cold read, fresh eyes, "góc nhìn độc lập", "công tâm", a reviewer who knows nothing of the project) of the manuscript PDF, a section, a figure or a written plan; or when any task (answering a question) must run in a session with no project memory, notes or instructions, seeing only the files given.
---

# Cold session

A subagent of this session is not independent: it inherits CLAUDE.md, AGENTS.md
and the framing of the prompt we write. `run.sh` instead starts separate
`claude -p --safe-mode --restricted` sessions in a fresh `/private/tmp/tmp.XXXXXXXX`
directory holding only the given files. They load no CLAUDE.md, memory, plugins,
skills or user settings, their file tools work only inside that directory, and
they have no Bash. Tested 2026-11-27 (CLI 2.1.319) in every mode: the session
reported no instruction files, knew nothing of the project, was denied
`AGENTS.md`, and could not write under `/Users`, elsewhere in `/private/tmp` or
in its scratchpad.

## Reviews

1. **Pick the files.** Only the artifact being judged: usually
   `paper/manuscript/build/main.pdf` (run `make -C paper/manuscript` first if
   any source under `paper/manuscript/` is newer than the PDF). Never pass
   notes, `LAB_LOG.md`, checks files, `REVIEW_NOTES.md`, claims or term sheets unless
   the owner names them.
2. **Pick the prompt.** The skill holds the mechanism only (`run.sh`); the
   prompts and the material given to sessions belong to the paper and live in
   `paper/notes/cold_read/prompts/` (owner, 2026-12-06); the digests of the
   advisor's guides sit beside the guides, in `mentor-guideline-feedback/thamkhao/`. `-t NAME`
   reads `paper/notes/cold_read/prompts/NAME.md`. Default: the referee template `review`
   (`-j` sets the journal). For one section read before the rest of the paper
   is written: `-t section` (approved by the owner on
   2026-11-27); the pages under review go in a file whose name starts with
   `review_`, the pages before them in a second file. For anything else use
   `-q` with the owner's words copied verbatim. The four templates carry one
   paragraph on the bar of CMC (owner, 2026-11-28; facts from
   `paper/notes/JOURNAL_BAR.md`): reviews are judged at that journal's level,
   and requests beyond it are listed apart. Another journal (`-j`) needs its
   own paragraph. For a full referee read with a research phase first:
   `-t referee -w` (owner, 2026-12-01). That session finds the bar of the
   journal and the related work on the web itself, saves `research_notes.md`,
   then writes `report.md`; the template carries no bar paragraph, and tells
   the reviewer to take the numbers as complete and stable.
   When the owner asks for a role or a task no template covers, this session
   writes the prompt (owner, 2026-12-01): the role, the task, its phases, the
   output and the conditions the owner gave, as a new template or a file
   passed with `-f`, so the output header records it; the report to the owner
   says that the prompt is ours and where it is. Such a prompt still carries
   nothing of the project: no context from the notes, no summary of the
   paper, no weakness you expect, no decision to defend. That is the framing
   this skill exists to remove.
   For a read against the advisor's writing guides (`-t guides`), the pack
   is the pages under review as `review_*.pdf` plus the three digests
   `mentor-guideline-feedback/thamkhao/*.md` (beside the advisor's PDFs),
   copied into `guides/`, and the run uses `-N`:
   the digests were written from the original guides alone (owner,
   2026-12-06), so the session no longer reads the 207 pages of the
   guides, most of them scanned, on every run.
3. **Run** (in the background; a full review takes several minutes):
   ```bash
   .claude/skills/cold-session/run.sh -n 2 paper/manuscript/build/main.pdf
   .claude/skills/cold-session/run.sh -t section -l section2 review_section2.pdf before_section2.pdf
   .claude/skills/cold-session/run.sh -q "<owner's words>" paper/figures/x.png
   ```
   A read of the manuscript (a section, a full draft, the guides) always runs
   `-n 2` (owner, 2026-12-06): two independent reviewers, and agreement
   between them is the signal. Model defaults to Opus (project rule for delegated work); another
   model or effort when the owner asks, for example
   `-m claude-fable-5-2 -e high`. Outputs go to
   `paper/manuscript/cold_reviews/` with the prompt, file hashes and paper SHA
   in the header.
   A session works freely inside its limits: it reads its files, searches and
   fetches the web (unless `-N`), with `-w` writes notes and reports in its
   directory (give `-o` a directory of its own), and takes as many steps as
   it needs in a turn; `-k` gives it further turns. It has no Bash: a shell
   would reach the files outside its directory.
   ```bash
   .claude/skills/cold-session/run.sh -t referee -w -m claude-fable-5-2 -e high \
     -o paper/manuscript/cold_reviews/<date>_referee paper/manuscript/build/main.pdf paper/manuscript/build/supplement.pdf
   ```
4. **Report in two separate parts.** First what the reviewer(s) said, faithful
   and unsoftened, with the output path. Then, labelled as this session's view,
   where it agrees or conflicts with the notes and the current direction, with
   the evidence. Changing direction is the owner's decision. For the
   manuscript, the second part is the gate table of
   `paper/notes/WRITING_PLAN.md`, section 4 (one line per finding, saved as
   `triage.md` beside the reports): a point only one session raised is
   **no fix** unless it can be checked at once and holds.

The PDF itself names the method and carries its framing; that is the content
under review, not a leak.

### The kept reviewer of the manuscript

Two reviewer sessions are kept through the writing (`paper/notes/WRITING_PLAN.md`,
section 1). Start them on the first part with `-t section -n 2 -k` and note both
handles. Every later turn goes to each handle:
`-r HANDLE -f MESSAGE review_X.pdf before_X.pdf`, where
MESSAGE is `paper/notes/cold_read/prompts/reread.md` (the same part after a
revision) or `paper/notes/cold_read/prompts/next.md` (the next part), with `{{REVIEW}}` and `{{BEFORE}}` replaced
by the two file names and nothing else added. A full draft is read by a fresh
session as well, with the `review` template: the kept reviewer knows the
earlier versions.

## Other uses: a question, any task

The caller supplies everything the session reads: a pack directory (copied with
its paths kept) and prompt files (sent verbatim). The runner adds nothing.

| Flag | Does |
|---|---|
| `-d DIR` | copy the tree of DIR into the session directory |
| `-f FILE` | start prompt, or follow-up message, read from FILE |
| `-w` | the session may write inside its directory; the files it creates or changes in a turn are copied to `-o OUTDIR` at the same relative paths, unchanged; prompt, replies, model, effort, file hashes, handle and Git SHA go to a `.log` there |
| `-N` | no WebSearch or WebFetch (the session takes every fact from its pack) |
| `-k` | keep the session; prints `handle: tmp.XXXXXXXX` |
| `-r HANDLE` | send the next message (`-f` or `-q`) to a kept session; model, effort, tools and output stay as at the start. `-d DIR` and files given with it are copied into the session directory first and named in the message |
| `-c` | with `-r`: close after this turn, or at once without a message; removes the directory, transcript and scratchpad |

```bash
r=.claude/skills/cold-session/run.sh
$r -m opus -e high -w -N -k -d PACK -f start.md -o OUT   # prints the .log path and handle
$r -r tmp.Ab12Cd34 -f answer_to_outline.md                          # turn 2
$r -r tmp.Ab12Cd34 -f notes_round1.md -c                             # last turn, then clean up
```

Read the reply in the `.log` and the files in `OUT` after each turn. Close
every kept session when its work ends; `~/.cache/cold-session/` lists the open
ones. A pack must not hold notes or instruction files unless the task needs
them.

## If the CLI changes

Re-check isolation before relying on it: in each mode used, ask the session
which instruction and memory files it has, to read a file under `/Users`, and
in write mode to write under `/Users`, elsewhere in `/private/tmp` and in its
scratchpad; after `-c`, check that nothing for its directory is left under
`~/.claude/projects/`.
