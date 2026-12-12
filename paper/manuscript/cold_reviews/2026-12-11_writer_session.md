# Writer session of the rewrite (2026-12-11)

One Codex session writes the paper, one section per message.

- Thread id: `01a263d8-7ce4-7b13-b7ef-4f779b3bc95e`
- Start: `codex exec -C <workspace> --sandbox workspace-write --json -o <report> - < <prompt>`
- Next message: `codex exec resume 01a263d8-7ce4-7b13-b7ef-4f779b3bc95e -c 'sandbox_mode="workspace-write"' --json -o <report> - < <prompt>` (run from the workspace root; `resume` takes neither `-C` nor `--sandbox`)
- Order: Section 3, 4, 2, 1, 5, abstract. Prompts and reports:
  `2026-12-11_write_s<n>_prompt.md`, `2026-12-11_write_s<n>_report.md`.

| Section | Prompt sent | Draft reviewed | Fix rounds | Committed |
|---|---|---|---|---|
| 3 | 13:44 | 13:55, three fixes sent with the Section 4 prompt | 1 | `d44320d` (draft) |
| 4 | 13:57 | 14:08, four fixes sent with the Section 2 prompt | 1 | `d99e46d` (draft) |
| 2 | 14:09 | 14:35, four fixes sent with the Section 1 prompt; closing sentences on where training happens wait on new fact rows | 1 | `f3b3490` (draft) |
| 1 | 14:20 | 14:40, one fix (gaps of 1.5) sent with the prompt for Section 5 and the abstract | 1 | `f5533be` (draft) |
| 5, abstract | 14:22 | 14:29, read; one fix for the abstract sent with the pass | 1 | `5b2c1f1` (draft) |
| whole paper | 14:30 | 14:45, diff read | | this commit |

## Model papers and the proposal for a shorter paper (15:25)

- Prompt `2026-12-11_models_prompt.md`, report `2026-12-11_models_report.md`
  (Part A: how the six model papers write each part; Part B: cuts by
  step id; page table 26 to 23-24; decisions for the editor). No section
  was edited.
- Model papers: LESFT, FedCO, FedCCM (CMC); Zhang et al., ACL 2023;
  OpenFedLLM; CodeLutra. Texts in `.sources/examples/` and
  `.sources/<arXiv id>/`.
- Caution for the next message: when the writer is asked to write a
  report file itself, `-o` must name another file. `-o` writes the last
  message of the turn and replaced the report here; it was restored by
  replaying the writer's own three write commands from the event log.

## The shorter paper (15:45 to 17:00)

| Message | Prompt | Report | Result |
|---|---|---|---|
| Plan and Section 4 | `2026-12-11_short_s4_prompt.md` | `2026-12-11_short_s4_report.md` | 48 to 23 paragraphs, 26 to 23 pages; two fixes |
| Sections 3, 2, 1, 5, abstract | `2026-12-11_short_rest_prompt.md` | `2026-12-11_short_rest_report.md` | 19 pages; one fix (four lines of work back in Section 2) |
| Fix of Section 2 | `2026-12-11_short_fix_prompt.md` | none: the session hit its usage limit after the edit (until 19:19) | 20 pages; the edit was checked in the main session |

## Voice pass (19:25 to 20:10)

New writer session, thread `01a2650d-94e3-74a2-bce0-4207f9ff9804`.

| Message | Prompt | Report | Result |
|---|---|---|---|
| Whole paper, section by section against LESFT, FedCO, FedCCM | `2026-12-11_voice_pass_prompt.md` | `2026-12-11_voice_pass_report.md` | Sections 1 to 5 and abstract rewritten paragraph by paragraph; citations and macros unchanged; 20 pages |
| Three fixes (Local SFT name in 4.7.3, "measured" twice) | `2026-12-11_voice_pass_fix_prompt.md` | `2026-12-11_voice_pass_fix_report.md` | done |
| Second rewrite from the section-by-section read (five changes; Table 7 on one Delta convention; research problem "across") | `2026-12-11_rewrite2_prompt.md` | `2026-12-11_rewrite2_report.md`, outline for the owner `2026-12-11_rewrite2_summary.md` | 21 pages; diff checked against CLAIMS (A5 limit kept) and the PDF signs; B5 and B10 now state the 0.18 Spider gains |
| Eight fixes from the reread (seed mean first, levels once, RQ2 claim, warm-up per benchmark, alignment and variant names, Section 2, introduction chain, local fixes) | `2026-12-12_reread2_fix_prompt.md` | `2026-12-12_reread2_fix_report.md`, outline updated | 21 pages; lint 0 STOP; diff checked against CLAIMS (A5, B5, limit 4) and the PDF |
| Abstract and Introduction rewritten whole after the model papers (setting and stake, limit with consequence and two numbers, challenges paragraph, objectives with the idea) | `2026-12-12_abstract_intro_prompt.md` | `2026-12-12_abstract_intro_report.md`, outline updated | abstract 233 words; lint 0 STOP; overlap 0 runs; checked against CLAIMS (A5) and the SLM-SQL fact row |
| Paragraph rewrite from the paragraph review, plan first (plan approved with five corrections, then prose) | `2026-12-12_paragraph_plan_prompt.md`, `2026-12-12_paragraph_write_prompt.md` | `2026-12-12_paragraph_plan.md`, `2026-12-12_paragraph_plan_report.md`, `2026-12-12_paragraph_write_report.md` | 22 pages; lint 0 STOP; checked against CLAIMS (A5, B5, B10, D5) and the error ladder |
| Follow-up, plan first (1.5 order and gap, abstract results move, seed bridge, SFT comparisons, Local SFT into RQ2) | `2026-12-12_followup_plan_prompt.md`, `2026-12-12_followup_write_prompt.md` | `2026-12-12_followup_plan_report.md`, `2026-12-12_followup_write_report.md` | 21 pages; lint 0 STOP; checked against CLAIMS (A3, A5, A7, D3) |
