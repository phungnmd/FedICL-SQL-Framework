# Guide 2: "How to write a great research paper" (Simon Peyton Jones)

Slide deck from Microsoft Research Cambridge, 46 slides (one per PDF page), for researchers who write papers; its examples come from programming-language papers.

## The idea and the story

- Aim to convey your idea from your head to the reader's head; everything serves this goal, and an idea kept to yourself is worthless (pp. 3, 9).
- Write the paper early, before or during the research: it forces clarity, shows what you do not yet understand, and invites critique (pp. 4-7).
- Do not describe your system ("the WizWoz system"); the reader wants reusable ideas, not executable artefacts (p. 10).
- Follow the narrative: here is a problem; it is interesting; it is unsolved; here is my idea; my idea works (details, data); here is how it compares with other approaches (p. 11).
- Use this structure: abstract (4 sentences), introduction (1 page), the problem (1 page), my idea (2 pages), the details (5 pages), related work (1-2 pages), conclusions and further work (0.5 pages) (pp. 12, 15).
- Write the abstract last, in four sentences: the problem; why it is interesting; what your solution achieves; what follows from it (pp. 13-14).

## The introduction (problem, contributions, examples)

- Limit the introduction to one page that describes the problem and states your contributions, "and that is all" (p. 16).
- Introduce the problem with a concrete example (p. 17).
- Write the list of contributions first; it drives the paper, which then substantiates each claim, and it should make the reader want to read on (p. 18).
- Give the contributions as a bulleted list, each naming the section that delivers it; do not leave the reader to guess them (p. 19).
- Make contributions refutable: not "we describe the system; it is really cool" or "we study its properties", but "we prove the type system is sound (Section 4)" or "we built a text editor with it; the result is half the length of the Java version (Section 5)" (p. 20).
- Drop the "rest of this paper is structured as follows" paragraph; let the introduction forward-reference every important part from its narrative (p. 21).

## The body (intuition before detail, examples, evidence)

- Provide the details, but convey the idea first; dense formalism sounds impressive and sends readers to sleep (p. 26).
- Introduce the problem and the idea with examples, and only then present the general case; put an example right away (pp. 27-28).
- Explain as if at a whiteboard: with the intuition a reader can follow the details, not the reverse, and still gains something if she skips them (p. 29).
- Back each claim of the introduction with evidence in the body (analysis and comparison, theorems, measurements, case studies) and forward-reference it from the claim (p. 30).

## Related work and credit

- Do not put related work before your idea: it stands between reader and idea, and a reader who does not yet know the problem cannot follow your account of trade-offs (pp. 23-24).
- Keep the narrative on problem, idea and its defence; cite relevant work in passing and defer the discussion to the end (p. 25).
- Do not make others' work look bad to make yours look good; credit given does not reduce yours (pp. 32-33).
- Thank those who helped, be generous to competitors ("In his inspiring paper [Foo98] Foogle shows... We develop his foundation in the following ways..."), and acknowledge weaknesses in your approach (p. 33).
- Never imply an idea is yours when it is not; a referee who knows will conclude you are ignorant or pretending, and this can kill the paper (p. 34).
- When done, ask competitors to check that you describe their work fairly; they are likely to be your referees anyway (p. 35).

## The writing process and getting feedback

- Start very early; hastily written papers get rejected (p. 36).
- Collaborate, using version control (p. 36).
- Have as many friendly readers as possible, experts and non-experts; each can read it for the first time only once (p. 37).
- Tell readers what you want: "I got lost here" matters more than a spelling error (p. 37).

## Language and style

- Meet the deadline and the length limit without narrowing margins or shrinking the font; move supporting data or long proofs to an appendix when needed (p. 41).
- Always use a spell checker (p. 41).
- Give strong visual structure with sections, subsections, bullets, italics and laid-out code; draw pictures and use them (pp. 42-43).
- Use the active voice: "We ran 34 tests", not "34 tests were run"; "we" may be the authors or authors and reader, "you" the reader (p. 44).
- Use simple, direct words: "yearly", not "on an annual basis"; "find out", not "endeavour to ascertain"; "The garbage collector was really slow" (p. 45).

## Responding to reviewers

- Treat every review as gold dust; be grateful for criticism as well as praise (p. 38).
- Read each criticism as a suggestion for something to explain more clearly (p. 39).
- Do not reply "I meant X"; fix the paper so that X is apparent to any reader (p. 39).
- Thank reviewers warmly for their time (p. 39).

## Points where this advice is a choice

- Related work near the end, not after the introduction: "describing alternative approaches gets between the reader and your idea" (pp. 23-25).
- No roadmap paragraph: the introduction "should survey the whole paper, and therefore forward reference every important part" (p. 21).
- An introduction of problem and contributions only, "and that is all" (p. 16).
- A four-sentence abstract, following Kent Beck, because committee members use it "to decide which papers to read" (p. 13).
- Fixed page budgets per section, given without a stated reason (p. 12).
- Active voice "at all costs": the passive is "respectable" but "DEADENS your paper" (p. 44).
- Write before the research, because it "crystallises what we don't understand" (p. 5).
- Send the draft to competitors, as they "are likely to be your referees anyway" (p. 35).

## Main points

1. Identify your key idea; the paper exists to convey it (pp. 9, 46).
2. Make your contributions explicit, as a bulleted list written first (pp. 18-19, 46).
3. Use examples, starting right away (pp. 27-28, 46).
4. Make contributions refutable, each tied to a section (pp. 19-20).
5. Support every introduction claim with forward-referenced evidence (p. 30).
6. Give intuition before details (pp. 26, 29).
7. Tell the problem-idea-evidence-comparison story (p. 11).
8. Defer related work to the end (pp. 23-25).
9. Give credit generously (pp. 33-34).
10. Start early and use first-time readers well (pp. 36-37).
11. Fix the paper in response to reviews rather than argue (pp. 38-39).
12. Write actively and simply (pp. 44-45).
