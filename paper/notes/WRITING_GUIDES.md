# FedExec-SQL: the advisor's writing guides, distilled

What the three writing guides from the advisor
(`mentor-guideline-feedback/thamkhao/`, one page-cited digest of each
beside its PDF) ask of a paper, in one place, for
whoever writes or reviews a section. The writer reads it before drafting a
section; the reviewer checks the draft against it. Where a guide conflicts
with the journal (CMC) or with a decision of this paper, section 3 says
what the paper does.

Sources, cited as [G1 p. n] and so on (PDF pages):

- G1: *Cấu trúc bài báo khoa học*, a book excerpt for health researchers
  (136 pages; printed page = PDF page + 24). Its general advice applies;
  its clinical material does not (section 5).
- G2: Simon Peyton Jones, *How to write a great research paper* (46
  slides).
- G3: Zhu and Owens, *Common Errors in Technical Writing* (25 slides).
  Applied in full, sentence by sentence (section 4).

## 1. Principles the guides share

1. The paper exists to put one idea in the reader's head. Tell it as a
   story: the problem, why it matters, why it is unsolved, the idea, the
   evidence that it works, how it compares [G2 p. 3, 9, 11]. Before
   drafting, answer: why, what was done, what is new, what it means
   [G1 p. 3].
2. Example first, then the general case. Give the intuition before the
   formalism, so that a reader who skips the details still gains
   something [G2 p. 26-29].
3. Contributions are explicit, bulleted, refutable, and each names the
   section that delivers it. "We describe the framework" is not a
   contribution; a claim that a section can prove or a table can
   measure is [G2 p. 18-20].
4. Every claim in the Introduction has evidence in the body, with a
   forward reference to it [G2 p. 30]. Do not go beyond the data
   [G1 p. 114].
5. Every design choice says why: why A and not B [G1 p. 42]. Enough
   detail to reproduce the work: data, procedure, settings, tools with
   versions [G1 p. 35-39]. Vague brevity in the method reads as hiding
   something [G1 p. 43].
6. A point is made once. Cut repetition, jargon and abbreviations the
   reader does not know [G1 p. 6]. Numbers agree across text, tables
   and figures [G1 p. 6].
7. Credit generously and exactly: never imply an idea is ours when it is
   not; say what we take from earlier work and what we change
   [G2 p. 33-34]. Every statement about a cited paper matches that
   paper, read first hand [G1 p. 25].
8. Plain, direct, active language: "we propose", not "is proposed";
   "yearly", not "on an annual basis" [G2 p. 44-45; G3 p. 8].
9. Get first-time readers and hard critics, and fix the paper rather
   than argue: a reviewer's question marks a passage to explain better
   [G2 p. 37-39; G1 p. 5-7].

## 2. Part by part

### Title

- Descriptive, about 20 words or fewer, the main content and keywords
  early; never a statement of truth such as "X improves Y"
  [G1 p. 10-12].
- Novelty may appear in the title [G1 p. 11].

### Abstract

- Stands alone, with numbers rather than promises; written last
  [G1 p. 15-16, 22; G2 p. 13].
- Order: the problem; why it matters; what the method does and achieves;
  what follows from it [G2 p. 13-14]. The results part gives the main
  findings with key numbers [G1 p. 16].

### Introduction

- A funnel: the larger problem, what is known, the gap ("it is not known
  whether...", "no method..."), then the aim or question, then the
  contributions [G1 p. 23-29].
- Not the rationale before the problem and the gap; not a description of
  the paper's contents in place of the problem [G1 p. 30, 33].
- Only directly relevant prior work, no historical survey [G1 p. 25-26].
- Introduce the problem with a concrete example [G2 p. 17].
- Define what a reader outside the subfield needs (benchmarks, FL terms)
  at first use [G1 p. 24; G3 p. 4].

### Preliminaries and Method

- A preamble paragraph under each section heading before its first
  subsection [G3 p. 18].
- Each step: what is done, why, an example, then the equation; the
  idea before the formalism [G2 p. 26-29; G1 p. 42].
- Describe only what the results use [G1 p. 40]. No result is reported
  in the method; a measured number appears there only as the reason for
  a design step, with its source (model, data) [G1 p. 43].
- Name tools and versions in the implementation details [G1 p. 39].

### Experiments and Results

- Results answer the research questions in their order; main results
  apart from secondary ones; subheadings that map onto the setup
  [G1 p. 49, 53, 60].
- Facts only, negative and unexpected ones included; interpretation goes
  to the Discussion [G1 p. 50, 59-61].
- Direction and magnitude ("+3.2 EX points"), not only "significant"; no
  "highly significant"; a test does not "show", the author does
  [G1 p. 54, 60-61].
- Do not read a table aloud: pick the numbers that answer the question
  and add what the table lacks [G1 p. 54].
- Cite the table or figure after the finding, in parentheses, rather
  than "Table 2 shows" [G1 p. 53]. The main value in the sentence, the
  statistic in parentheses [G1 p. 62].
- Common reasons for rejection: inconsistent numbers, text repeating
  tables, results promised in the setup but missing [G1 p. 70].

### Discussion

- Main findings; comparison with earlier work and why results differ;
  the mechanism, inside the study's scope; where the findings carry
  over and under what assumptions; strengths and limitations; the
  take-home message [G1 p. 112-118].
- Avoid repeating the results, overinterpretation, one explanation only
  [G1 p. 135-136].

### Conclusion

- The lessons and what follows from them, and what is left to do; not a
  restatement of the abstract or of the contribution list
  [G3 p. 20; G1 p. 120].
- No "further research is needed" and no "this seems to suggest"
  [G1 p. 120-121].

### Figures and tables

- One message each, readable without the text, with a descriptive
  caption [G1 p. 51, 72-73].
- Large or exact data in a table, a trend in a figure, a few numbers in
  a sentence [G1 p. 51, 71-72].
- Rows and columns in a logical order, described in that order; decimals
  matched to precision; key values marked [G1 p. 73-74]. Compared
  methods side by side with a difference column [G1 p. 75].
- Axes labelled with units; no truncated axis, no second y-axis; no raw
  software charts; high data-ink ratio, no chart junk
  [G1 p. 84-86, 94, 99-110].
- Vector graphics (PDF), never bitmaps [G3 p. 24].

### References

- Recent work for the state of the field; the original paper for a method
  used [G1 p. 25]. Paraphrase; no secondary citation [G1 p. 25].
- Short venue names in the bibliography ("ACL") [G3 p. 23].

## 3. Where the guides disagree, and what this paper does

| Point | The guides | This paper |
|---|---|---|
| Place of related work | G2 and G3: at the end, so it does not stand between the reader and the idea [G2 p. 23-25; G3 p. 19]. G1: prior work inside the Introduction | Section 2, after the Introduction, as CMC papers do. The idea is already given in the Introduction with Fig. 1, so G2's reason does not hold; Section 2 ends by saying what the method takes from earlier work and what it changes |
| Roadmap paragraph | G2: drop it [G2 p. 21] | Keep it short, as CMC papers do; the contribution bullets also carry forward references |
| Introduction length and content | G2: one page, problem and contributions only [G2 p. 16]. G1: about 2 to 3 pages, a funnel to gap, hypothesis and aim [G1 p. 26, 34] | About 2 pages (`OUTLINE.md`): G1's funnel (motivation, problem, what is known, gap, challenges), then a one-sentence hypothesis and the aim, then G2's bulleted refutable contributions (owner, 2026-12-08) |
| Abstract | G2: four sentences [G2 p. 13]. G1: 250 to 300 words [G1 p. 15] | One paragraph of 200 to 250 words (CMC: 200 to 400; advisor: 150 to 250), in G2's order: the main numbers, then one closing sentence on what follows (owner, 2026-12-08) |
| Tense | G1: past tense for prior findings and for one's results [G1 p. 27, 61] | Present tense for what a method does and what a table shows; past tense for a specific measured finding of earlier work and for what was run |
| Limitations | G1: omitting them invites rejection [G1 p. 118]. G2: acknowledge weaknesses [G2 p. 33] | One short paragraph of scope and future work in the Discussion, as CMC papers do; no limitations section (`AGENTS.md`, Writing) |
| Future work | G1: never "further research is needed" [G1 p. 120] | Name the specific next step, never the stock phrase |
| Abbreviation in the title | G1: none [G1 p. 11] | Keep the method's name before the colon; the part after the colon carries the keywords |
| Basic definitions | G1: skip them in a specialist venue [G1 p. 24] | CMC is broad: define benchmarks and FL terms at first use |
| Figure as subject | G1: cite in parentheses [G1 p. 53] | In the Results, cite in parentheses; elsewhere a sentence about the figure itself may name it ("Figure 1 compares ...") |
| Page budgets | G2 [p. 12] and G1 give their own | `OUTLINE.md` holds the page budget |

## 4. Sentence checklist (G3, in full)

English

- Articles: an article before a singular noun that names a specific
  thing ("the figure", "the curve"); "the A and B" may drop the second
  "the" [p. 3].
- A space after every punctuation mark and before a parenthesized
  abbreviation: "question answering (QA)" [p. 4].
- Word choice: "effect", not "influence"; "accuracy", not "performance",
  for correctness ("performance" means speed or memory); "incorrect",
  not "wrong"; "same as", not "same with"; "former" only with "latter",
  otherwise "previous"; tell "affect" from "effect", "i.e." (that is)
  from "e.g." (for example) [p. 5, 11].
- "number of X", never "X number": "number of pairs", not "pair count"
  [p. 6].
- "et al." with one period, not italic; one author by name, two as
  "A and B", three or more as "A et al." [p. 7, 11].
- First person and active voice: "We propose", not "is proposed" [p. 8].
- Hyphenate a compound modifier before its noun ("client-side
  execution", "high-performance implementation"), not after ("the
  implementation has high performance") [p. 9].
- A bracket is a pointer, never a word: "described by Ye et al. [13]",
  not "described in [13]" [p. 10].
- No sentence opens with "And", "Also" or "Yet" [p. 12].
- "such as", not "like", for examples [p. 13].
- "First, ... Second, ...", not "Firstly" [p. 14].
- Quotes in LaTeX as ``text''; the closing mark after the period [p. 15].
- No plural possessive: "the advantage of our models", not "our models'
  advantage" [p. 16].

Structure

- A preamble paragraph between a section heading and its first
  subsection [p. 18].
- A conclusion that gives lessons and what is left, not the abstract
  again [p. 20].

LaTeX

- `et al.\ say` after a period that does not end a sentence;
  `a C\@.` when a sentence ends with a capital letter [p. 22].
- `text~\cite{a,b}`: a non-breaking space, several keys in one `\cite`
  [p. 23].
- Short venue names in the bibliography [p. 23]; vector figures [p. 24].

## 5. What does not apply here

G1's clinical material: participants and inclusion criteria, study
setting, interventions and dosing, clinical endpoints, sample size and
power, randomization and blinding, ethics approval, trial design in the
title, importance argued from prevalence or mortality, epidemiology
tables and forest plots, biological mechanisms [G1 p. 11, 24-25, 36-45,
76-91, 114, 117].
