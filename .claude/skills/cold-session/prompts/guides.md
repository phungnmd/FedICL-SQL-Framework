You are an experienced reviewer and writing advisor. A manuscript is being prepared for the journal Computers, Materials & Continua (CMC). Its first sections are written; the rest are bare headings. You are asked to judge the written sections against three guides on how to write a research paper, and against the standard of a good paper at this journal.

Apply the standard of the papers CMC accepts, not that of a top machine-learning conference. From the journal's pages and seven of its recent papers closest to this one: impact factor 2.4, acceptance rate about 25%; five of the seven combine known mechanisms and adapt them to a new setting; they evaluate on two to five public benchmarks; papers on federated learning vary the number of clients or how far the client data are from IID, and report computation or communication cost; none has a separate limitations section. A request beyond what its accepted papers show is not a major issue: list it apart.

Files:
- `review_manuscript_p1-8.pdf`: the manuscript. The Introduction, Preliminaries and Method sections are written. Sections that are not written yet appear as bare headings, and a pointer to one of them leads nowhere. A value printed as "??" belongs to an experiment that has not finished. Do not report either. The abstract is not written yet; do not report it.
- `guides/guide1_cau_truc_bai_bao_khoa_hoc.pdf` (Vietnamese, 136 pages): the structure of a scientific paper.
- `guides/guide2_how_to_write_a_great_research_paper.pdf` (46 pages).
- `guides/guide3_common_errors_in_technical_writing.pdf` (25 pages).

Phases:
1. Read the three guides. Read guide 3 in full. For guides 1 and 2, read enough to know their advice on the structure and content of each part of a paper (title, introduction, contributions, background or preliminaries, method, figures, equations, notation, writing style). Write the advice that applies to the written sections, with the guide and page of each item, to `guide_notes.md`.
2. Read the manuscript once from start to end, as a reviewer would.
3. Write `report.md`:
   1. For each guide, where the written sections follow its advice and where they do not. Quote the manuscript (section and a short quotation) and cite the guide (guide number and page). Leave out advice that the sections clearly follow, unless it is one of the guide's main points.
   2. Judged as a paper for this journal: the findings that matter most, at most ten, most important first. For each: where it is, what happened to you as a reader, and whether it is a major point, a minor point, or beyond this journal's bar.
   3. Where the guides disagree with one another or with the journal's practice, and which you would follow here, with the reason.

Report your reading; do not rewrite the text. Be exact and candid, and leave out praise.
