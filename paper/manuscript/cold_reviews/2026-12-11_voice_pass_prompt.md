# Voice pass over the whole manuscript

You are the writer of this paper. Read `AGENTS.md` (Writing) and
`paper/notes/WRITING_PLAN.md` (sections 1 and 3) first.

## The task

Go through the paper part by part, in this order: Section 1, 2, 3, 4,
5, then the abstract (`paper/manuscript/sections/01_intro.tex` to
`05_conclusion.tex`, then `00_abstract.tex`). For each part:

1. Read the same part of the model papers first: LESFT, FedCO and
   FedCCM (CMC), in `paper/manuscript/.sources/examples/`
   (`lesft.txt`, `fedco.txt`, `fedccm.txt`). Note how their authors
   lead a paragraph, link one sentence to the next, present a result
   to the advantage of their method, and close a paragraph.
2. Read our part as a CMC reader who has never seen the project.
3. Rewrite each paragraph that does not read like theirs, whole, from
   its content. The aim is academic prose that argues for the method:
   each paragraph a connected argument that opens on its point and
   leads the reader through it, not a sequence of separate statements
   that cover one fact each. Paragraphs that already read well stay.

Judge by the model papers, not by a list of words. What we have
already seen go wrong in our draft, as patterns to find everywhere,
not only at these places:

- A result written as an account or a defense instead of as what the
  method achieves: "The EX advantage holds across the measured client
  partitions" (abstract, Section 1 contributions, Section 5); "persists"
  (Section 4, RQ3 results); "never exceed ... stays below" (Section 4,
  RQ1, the extra-round comparison); "Apart from the seed means ..."
  (Section 4, RQ1).
- A procedure or a justification explained inside a result, or an
  answer to an objection the reader has not raised.
- Softened findings in the analysis subsection of Section 4
  ("suggests", "are consistent with this ...", "support").
- A paragraph or a piece that ends on a side detail instead of its
  point: the abstract closes on the upload size; the first paragraph of
  Section 5 closes on LoRA.
- The abstract sentence on the one-site comparison ("From the same
  federated warm-up, preference rounds run across the clients and at
  one site on the pooled client data reach nearly the same EX on both
  benchmarks") reads as a report of a procedure; its content is that
  the federated preference rounds perform on par with the same rounds
  trained at one site on the pooled data.
- Statements strung together to cover every fact of an outline step,
  where the model papers write one line of argument.

## What does not change

- Facts, numbers and claims. Every number stays a macro (`\ex`,
  `\gap`, `\fact` and the others of `paper/manuscript/generated/`); no
  number is added that no table or figure carries; no claim goes beyond
  its row of `paper/manuscript/CLAIMS.md`. A small gain is still stated
  as a gain, with its size.
- Citations and what each cited sentence says about the cited work
  (its fact row in `paper/manuscript/checks/`). Ranking words for prior
  work stay out.
- Terms and symbols of `paper/manuscript/TERMS.md`; equations, floats,
  captions, labels and the section headings.
- Length: about as long as now. Shorten by cutting repetition, never by
  compressing meaning; a paragraph may merge with its neighbour when
  that reads better.
- No em dashes; American spelling. Do not touch `00_keywords.tex`,
  `90_statements_cmc.tex` or the `S*.tex` files.

## When done

Run `make numbers`, `make` and `make lint` in `paper/manuscript/` and
fix what they report. Do not commit. Your last message is the report:
for each section, which paragraphs you rewrote and in one line why
(what read wrong), plus anything in a claim or a number you found false
and left unchanged for the main session.
