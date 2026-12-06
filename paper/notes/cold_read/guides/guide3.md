# Checklist: Zhu and Owens, "Common Errors in Technical Writing"

A 25-slide lecture deck (Kenny Q. Zhu, SJTU; John Owens, UC Davis) for students writing computer-science research papers, many of them non-native writers of English; it lists short rules in three parts: English (pp. 3-16), Structure (pp. 18-20), and LaTeX and tools (pp. 22-24). Pages 1, 2, 17, 21 and 25 are the title, section dividers and end slide.

Page numbers are PDF page numbers. Examples in square brackets are constructed for this checklist where the deck gives none; all other examples are the deck's own.

## 1. English

### Articles
- Put an article ("the", "a", "an") before a noun, unless the noun is plural or you do not refer to a specific object. Right: "Refer to the figure", "There is a dip in the curve", "The curves in Fig. 1 indicate". (p. 3)
- In "the A and B" the second "the" may be omitted. Right: "We ignore the A and B in ..." (p. 3)

### Spaces
- Put a space after every punctuation mark. Right: "Different from previous work, we present ... before. The differences include: 1) XXX; 2) XXX." Wrong: "without much losses.This has convinced us". (p. 4)
- Put a space between every two consecutive words. Right: "Fig. 1", "Question 1", "Review 1" (two words each). (p. 4)
- Treat an abbreviation such as Q1 or R1 as one word, with no space inside. (p. 4)
- Treat a parenthesized abbreviation as a word, with a space before it. Wrong: ["Question answering(QA)"]. Right: "Question answering (QA)". (p. 4)

### Similar words (word choice)
- Use "effect", not "influence": engineering almost never uses "influence", which belongs to the arts and social sciences. (p. 5)
- Distinguish "affect" from "effect". The deck names the pair without an example. (p. 5)
- Distinguish "accuracy" from "performance": "performance" usually means speed or memory footprint. Wrong: ["the performance of the model is 80% correct"]. Right: ["the accuracy of the model is 80%"]. (p. 5)
- Distinguish "matching" from "alignment". The deck names the pair without an example. (p. 5)
- Prefer "incorrect" to "wrong", which is seldom used. (p. 5)
- Distinguish "similar to" from "similar with". The deck names the pair without stating a preference. (p. 5)
- Write "same as", not "same with", which is seldom used. (p. 5)
- Use "former" only paired with "latter"; otherwise write "previous". Wrong: ["the former work"]. Right: ["previous work"]. (p. 5)

### Number of XXX
- Write "number of X", not "X number". Wrong: "word number", "class number". Right: "number of words", "number of classes". (p. 6)

### et al.
- Cite one author by name, two as "AuthorOne and AuthorTwo", three or more as "AuthorOne et al."; for three authors, naming all three is also acceptable. (p. 7)
- Write "et al." with no period after "et" and a period after "al". Wrong: ["et. al", "et al"]. Right: "AuthorOne et al.". (p. 7)

### First person, passive voice
- Write in the first person and avoid the passive voice; academic writing need not be stilted. The deck quotes the Chicago Manual of Style: "When you need the first person, use it." Wrong: ["A strategy is proposed."] Right: ["We propose a strategy."] (p. 8)

### Hyphenation
- Hyphenate a compound that modifies a following noun. Right: "We built a high-performance implementation." (p. 9)
- Do not hyphenate the same words when the second is a noun. Right: "Our implementation has high performance." (p. 9)
- Apply the same to other compound modifiers. Right: "throughput-oriented workloads", "GPU-based implementation". (p. 9)

### Citations as words
- Never use a bracketed number as if it were an author or a work; a bracket is a pointer, not a word (van Leunen). Wrong: "A similar strategy is described in [15]." Right: "A similar strategy is discussed by AuthorOne et al. [15]." (p. 10)

### Latin and italics
- Do not italicize or underline "et al.", "e.g.", "i.e." or other common Latin abbreviations (Chicago 7.56, 6.44). Wrong: [*et al.*, *e.g.*]. Right: [et al., e.g.]. (p. 11)
- Do not use "i.e." and "e.g." as synonyms: "i.e." (id est) means "that is", "e.g." (exempli gratia) means "for example". (p. 11)

### Sentence openers
- Do not begin a sentence with "and", "also", "yet" and the like; it is not formal. Wrong: "And Figure 5 shows the results", "And we have discovered that". Right: ["Figure 5 shows the results"]. (p. 12)

### Like vs. such as
- Avoid "like" for examples; use "such as". Wrong: "existing methods like XXX and YYY", "Other authors like XXX, YYY and ZZZ". Right: ["existing methods such as XXX and YYY"]. (p. 13)

### Enumeration
- Wrong: "Firstly, ... Secondly, ...". Right: "First, ... Second, ...". (p. 14)

### Quotation marks
- In LaTeX, open a quotation with two backticks and close it with two apostrophes, not with typed curly quotes. Wrong: [`“text”`]. Right: [` ``text'' `]. (p. 15)
- Put the closing quotation mark after the full stop or exclamation mark. Right: "life is like a box of chocolate." and "Shut up!" (p. 15)

### Possessive plurals
- Avoid the plural possessive "XXXs'"; it is correct but now rare. Wrong: "by computing the words' distribution". Right: "by computing the word distribution". (p. 16)
- Rewrite a plural possessive with "of". Wrong: "demonstrates our models' advantage over others". Right: "demonstrates the advantage of our models over others". (p. 16)

## 2. Structure of sections

- Never put a subsection heading right after its section heading; write a preamble paragraph first. Wrong: "1. Approach" followed at once by "1.1 Preliminaries". Right: "1. Approach. In this section, we first present some preliminary mathematic notations, and then ..." before "1.1 Preliminaries". (p. 18)
- Place Related Work after the evaluation section, once your own ideas are presented; do not fill the reader's mind with other people's work first (the deck refers to Simon Peyton Jones, "How to write a good research paper"). (p. 19)
- Include a Conclusion section unless the paper is very short (2 pages). (p. 20)
- Do not make the conclusion a restatement of the abstract or a list of all contributions; give the lessons learned, the conclusions drawn, and what is left to be done. (p. 20)

## 3. LaTeX and typesetting

- After a period that does not end a sentence, write `\ ` (backslash space), since TeX treats such a period as a sentence end unless it follows an uppercase letter (Lamport p. 14). Wrong: [`Smith et al. say that`]. Right: `Smith et al.\ say that`. (p. 22)
- When a sentence ends with an uppercase letter, write `\@` before the period. Wrong: [`I gave Bob a C.`]. Right: `I gave Bob a C\@.` (p. 22)
- Join a citation to its text with a non-breaking space so no line break falls between them. Wrong: [`text \cite{Foo:2000:BAR}`]. Right: `text~\cite{Foo:2000:BAR}`. (p. 23)
- Put several keys in one `\cite`. Wrong: `\cite{AuthorOne:2000:ABC}\cite{AuthorTwo:2002:DEF}`. Right: `\cite{AuthorOne:2000:ABC,AuthorTwo:2002:DEF}`. (p. 23)
- Simplify each bib entry to authors, title, abbreviated venue and year. Wrong: "Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)". Right: "ACL". (p. 23)

## 4. Figures

- Use vector graphics (eps, pdf), which stay sharp when magnified 10x; do not use bitmap images (jpg, png). (p. 24)
- The deck recommends plotting with GNUPlot and exporting to eps or pdf. (p. 24)

## Easy to miss

The deck frames these as the errors of non-native writers (it calls "word number" a "Chinese-like usage", p. 6):

- A missing article before a singular noun that refers to a specific object: "the figure", "the curve". (p. 3)
- A missing space after punctuation or before a parenthesized abbreviation: "losses.This", "answering(QA)". (p. 4)
- "X number" for "number of X". (p. 6)
- Near-synonyms used as if equal: "performance" for accuracy, "influence" for effect, "same with", "former" without "latter". (p. 5)
- "et. al" or an italic *et al.*; "i.e." where "e.g." is meant. (pp. 7, 11)
- A bracketed number as the subject or object: "described in [15]". (p. 10)
- "like" for "such as"; "Firstly, Secondly"; a sentence opening with "And" or "Also". (pp. 12-14)
- Passive sentences where "we" fits. (p. 8)
- A plural possessive such as "our models' advantage". (p. 16)
- A subsection heading directly under a section heading with no preamble. (p. 18)
