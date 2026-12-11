# FedExec-SQL: what the two target journals require and publish

Read 2026-11-19. Journal facts come from the journals' own pages; the
bar comes from recent papers of each journal closest to ours. CMC: 7
papers, all read in full. JIIS: 4 read in full (open access), 5 by
abstract only (paywalled); statements about seeds, tests and structure at
JIIS rest on the 4. The key facts of the two closest papers (LESFT at
CMC, GradeSQL at JIIS) were read a second time from the source. The full
tables with quotes and links are in section 4.

## 1. Journal facts

| | CMC (Computers, Materials & Continua) | JIIS (Journal of Intelligent Information Systems) |
|---|---|---|
| Publisher | Tech Science Press, open access | Springer, hybrid |
| Scope | computer networks, AI, big data, software engineering, security, IoT, materials | "integration of artificial intelligence and database technologies"; query languages and interfaces are a listed topic |
| Impact factor (publisher page, 2025) | 2.4 | 3.5 |
| Quartile | Scimago 2025: Q2 (SJR 0.513, Computer Science Applications). JCR: Q3 on Peeref (JCR 2024). Read 2026-11-20 from search results, pages not opened | Scimago 2025: Q2 (SJR 0.775, Information Systems; Q2 since 2017). JCR: Q3 on Peeref (JCR 2023), Q2 on LetPub. Same reading |
| Length | no limit; the fee covers 15 pages | 25 pages at submission, with references, tables and figures |
| Format | Word or LaTeX template | LaTeX only (Springer macro, `smallcondensed`) |
| Abstract, keywords | 200 to 400 words; 3 to 10 keywords | 150 to 250 words; 4 to 6 keywords |
| Cost | USD 1,600 up to 15 pages, USD 100 per page above; USD 1,800 base for submissions from 2027-01-01 | none on the subscription route; USD 3,590 for open access |
| Review | single blind, at least two reviewers; 25 days to first decision and 71 days to acceptance on average (journal figures, 2025); acceptance rate 25% | "first decision response in three months"; blind model and acceptance rate not stated |
| Received to accepted in the papers read | 61 to 116 days | 88 to 209 days |
| Required statements | availability of data and materials, ethics, funding, author contributions, conflicts | data availability, competing interests, funding |
| Use of AI tools | must be disclosed (tool and purpose) in Methods or Acknowledgement; spelling and grammar checks are exempt | use of an LLM documented in Methods; AI-assisted copy editing is exempt |
| References | numbered, Vancouver style | numbered, Springer basic style |

Neither journal requires highlights, a limitations section or released
code.

## 2. What the read papers have

| | CMC (7 full texts) | JIIS (4 full texts) |
|---|---|---|
| Kind of contribution | known mechanisms combined and adapted to a setting in 5 of 7 | the same in 3 of 4; GradeSQL adapts a published mechanism to Text-to-SQL |
| Datasets | 2 to 5 public benchmarks | Text-to-SQL papers: Spider and/or BIRD only |
| Models | at least 3 models or sizes in every language-model paper | GradeSQL 7, one paper 3, one paper 1 |
| Baselines | 4 to 5 in language-model papers; 8 to 12 in classical federated papers | 2 close ones in GradeSQL; 11 in the one federated paper |
| Seeds | stated in 1 of 7 (3 seeds, mean and std) | one fixed seed in GradeSQL; mean of 5 runs in two papers; no std in any |
| Significance tests | none | GradeSQL: McNemar with Bonferroni correction |
| Gain over the strongest baseline | +0.9 to +19.5 points | +0.9 to +4.3 EX points in GradeSQL; 3 to 6 points in other Text-to-SQL papers |
| Federated settings | each federated paper varies clients or Dirichlet alpha and reports cost or communication; privacy is data isolation | the one federated paper has a cost section and a local-DP section |
| Limitations | no section; folded into discussion or future work | an explicit part in 3 of 4 |
| Code | released in 3 of 7 | released in all 4 |
| Length | 15 to 32 pages | 24 to 37 published pages |

The two closest papers:

- LESFT (CMC 2026): split federated LoRA fine-tuning with a changed loss.
  Qwen2.5-0.5B, 1.5B and 3B; 3 datasets; 4 clients, 1 to 5 varied; no
  non-IID test; baselines centralized SFT, FedAvg, split learning,
  SplitLoRA, SplitFrozen; a table of latency and communication; no seed,
  std or test stated.
- GradeSQL (JIIS 2026): candidates sampled from the model, labelled by
  execution, used to fine-tune a scorer. BIRD dev (1,534), Spider dev
  (1,034), Spider test (2,147); 7 models from 1B to 8B, among them
  Qwen2.5-1.5B-Instruct; "Runs used a fixed seed of 42"; McNemar with
  Bonferroni; gains of +0.93 to +4.33 EX; code, data and models released.

## 3. What this means for our paper

What the paper has now (manuscript of 2026-12-11, 20 pages, 44
references, no Supplementary Materials), against what the read papers
publish:

- Spider test and BIRD dev with execution accuracy, and test-suite
  accuracy on Spider dev, Spider-Syn and Spider-Realistic (Table 3).
- Per-question exact McNemar tests with the Holm correction (GradeSQL
  corrects with Bonferroni); three training seeds for the main BIRD dev
  comparison (Table 2), one seed elsewhere.
- A gain over FedAvg SFT at equal rounds of 5.02 EX on BIRD dev (mean
  of three seeds) and 3.49 on Spider test.
- An ablation per part of the method (Table 7).
- Three base models on Spider test (Table 3, top); every CMC
  language-model paper has 3 or more, LESFT three Qwen2.5 sizes.
- A cost and communication table (Table 6), as all federated papers
  read have.
- Four BIRD partitions: alpha 0.1 and 0.5, IID, 5 and 10 clients
  (Table 4); all CMC federated papers vary one such factor.
- Baselines: local SFT, centralized SFT, FedAvg SFT, FedProx SFT and
  FedDPO (Table 2), against the 4 of LESFT.
- Privacy as data isolation.

Still open, for JIIS only: a limitations part and released code and
predictions (the CMC paper has one scope paragraph in the Discussion).

Not needed by this evidence: standard deviations, differential privacy.

Seeds (revised 2026-11-26): GradeSQL has one fixed seed, and two of the
four JIIS full texts report the mean of 5 runs. A McNemar test measures
the test questions, not the difference between two training runs.
Since 2026-11-28 (owner) every row keeps one training seed. Since
2026-12-01 (owner) the two main rows on BIRD run two more training
seeds (run; the paper prints their means in Table 2); the journal does
not require them.

Federated papers at JIIS, by title (Crossref, title search for
"federated" in ISSN 1573-7675, 2026-11-25): six from 2024 to 2026, four
on recommendation (FedRKG among them), one on intrusion detection in
vehicular networks, one on multi-source data analysis; none on a
language model. Their full texts were not read (Springer refused
automated requests), so their client counts and non-IID levels are not
known here. The setups of federated LoRA papers are in
`FEDERATED_DATA_SETUP.md`, section 2.5; the paper's five setups follow
its section 4.2 (`RESEARCH_STATE.md`, section 3.4).

Fit:

- JIIS is the closer home for the topic (at least 7 Text-to-SQL papers
  in 2025-2026, one with our evaluation protocol) and costs nothing. No
  paper on federated learning with language models was found there, so
  the paper would open on the database problem, and the limit is 25
  pages.
- CMC takes the kind of contribution (a known mechanism adapted to a
  setting), is faster and states its acceptance rate. Its language-model
  papers all run several models, and it has one Text-to-SQL paper, an
  evaluation study.

Target (owner, 2026-11-27): CMC. The paper is written for CMC alone,
and the CMC columns of sections 1 and 2 are its bar; JIIS is a later
fallback.

How four of the CMC papers name and build their contribution (read
again 2026-11-27 from the full-text pages of the journal; the last part
of each page reached the reader only as a summary, so the counts of
baselines and the gains of LESFT and FedCO below rest on section 2):

| Paper | What it calls itself | Contribution list | Built on |
|---|---|---|---|
| LESFT | "a framework"; "a new split federated fine-tuning framework" | three bullets: problem identification, framework design, comprehensive empirical validation | split architecture with LoRA (SplitLoRA) and a published token-weighted loss: "we adopt and extend this paradigm" |
| FedCO | "a novel optimization framework"; "a novel algorithm" | four bullets: the algorithm, its loss, its aggregation, the experiments | two of its three parts are cited to one earlier paper; the aggregation is the new part |
| TinySecGPT | no named method; a comparison of six tuned models | five bullets, the first "the first attempt to fine-tune small-parameter large language models for cybersecurity" | LoRA on a published dataset and evaluation protocol |
| Activation steering and RL | "the proposed approach"; "the proposed activation steering framework" | none | published steering vectors trained with GRPO; the application is the new part |

None of the four states seeds, a standard deviation or a significance
test. For our paper at CMC: a named framework of known parts with a
first-of-its-kind claim on the task is the form of the closest paper
(LESFT); what CMC asks beyond the content is its own template, an
abstract of 200 to 400 words and the fee by page (15 pages covered).

Writing conventions seen in both:

- Title: "Name: mechanism for the task in the setting".
- Introduction ends with 3 to 4 contribution bullets; at JIIS the last
  one is the released resources.
- Related work is section 2.
- JIIS: results ordered by research questions, a separate ablation
  section, a short limitations section, a paragraph with the seed and
  the serving setup, prompts in an appendix; abstract with at most one
  number.
- CMC: abstract of 200 to 400 words ending with the main numbers; limits
  of the work in the discussion or as future work.

Not verified: the JCR quartiles of both journals on Clarivate itself (the
Scimago quartiles come from search results of 2026-11-20); the JIIS blind
model and acceptance rate; everything beyond the abstract for the 5
paywalled JIIS papers. "Not stated" for seeds and tests in a paper rests
on a text search of the full text.

## 3a. How published papers state the choice of their settings (read 2026-12-10)

Four CMC papers, read through a fetch agent from the journal's HTML
pages (LESFT, FedCO and the curriculum paper partly from the agent's
summary of a cut page; TinySecGPT word for word). The eight papers
closest to ours are in `LITERATURE.md`, section 1.19 ("Which checkpoint
a reported number comes from", checked 2026-11-30).

| Paper | How values were chosen | Separate validation set | Varies a setting of its own |
|---|---|---|---|
| LESFT (CMC) | not stated, values listed | none described | split ratio, samples, clients, token weights |
| FedCO (CMC) | one coefficient "based on a sensitivity analysis on CIFAR-10 under the highest heterogeneity", its own Table 2, on the setting of the headline result; the rest listed | none ("the joint test set") | that coefficient; local epochs |
| TinySecGPT (CMC) | not stated, values listed | a split exists, not used for selection | none |
| Task-structured curriculum (CMC) | values listed; one weight "as in the original ... framework" | development sets | the weight, the phase ratios |
| OpenFedLLM, ExCoT, OmniSQL, PubSwap (main text), SPFT-SQL (SFT) | preset budget, its end reported, no selection stated | none | |
| Fed-GRPO, CodeLutra | best checkpoint or iteration on the reported set | none | |
| FL4SP | best round on a merged dev set | yes | |

Reading: a sentence on how settings were chosen is not what these
papers print. Seven of twelve list values or a preset budget and say
nothing; where a paper supports a value, it points to its own table
that varies it (FedCO, the curriculum paper), on the reported set. Our
paper has that form already: the values in 4.1 and 5.5, the warm-up
rows of Tables 5 and 6 with 6.3.2, and EX by round in Fig. 3. The two
facts a reviewer may ask for (no setting searched on BIRD dev; the
warm-up length read on Spider dev) stay in `REBUTTAL_NOTES.md`, C9 and
R13, and `checks/04_checks.md`.

## 3b. How long the published papers are (measured 2026-11-28)

Pages of the published PDF, counted from the files linked on the
article pages of section 4; words are estimates from the full-text
pages (body: introduction to conclusion).

| Paper | Pages | Body words | Figures, tables | References |
|---|---|---|---|---|
| TinySecGPT | 15 | about 3,500 | 6, 7 | 20 |
| Activation steering and RL | 16 | about 6,000 | 0, 8 | 26 |
| FedCCM | 18 | not counted | not counted | not counted |
| FedCO | 22 | about 7,300 | 7, 7 | 32 |
| LESFT | 23 | about 7,100 | 7, 3 | 47 |
| Task-structured curriculum | 27 | not counted | not counted | not counted |
| Open-source LLM agents for SQL | 32 | not counted | not counted | not counted |

Two of seven are within the 15 pages of the fee or one above; the three
federated papers have 18 to 23. In the four counted: related work 400
to 1,200 words (FedCO has none, it is in the introduction); the
experimental setup 150 to 900 words of prose, a table of
hyperparameters in one; 150 to 220 words of prose per result table or
figure; a discussion of 70 to 600 words with the limitations folded in
(none has a limitations section); a conclusion of 55 to 480 words; one
appendix of about 120 words in the four, no supplementary file. A page
of a published paper holds 370 to 490 words on average, floats
included; our build held about 475 when measured (2026-11-28), so its
page count is a fair measure of the published one. The build of
2026-12-09 has 21 pages with 45 references and no Supplementary
Materials; the build of 2026-12-11 has 20 pages with 44 references.

The fee page (https://www.techscience.com/cmc/info/article_charge)
says "within 15 pages" and "an additional mandatory page charge of 100
USD per page"; it does not say on which version the pages are counted,
nor whether references, appendices or supplementary files count. The
author instructions (https://www.techscience.com/cmc/info/auth_instru)
say "There is no specific word count limitation; however, manuscripts
must be as concise as possible", allow an appendix before the
references and Supplementary Materials "not included in the main text
due to space constraints", cited with the prefix S (Fig. S1, Table S1).

Read again on 2026-12-09 (the fee page, the author instructions, and
the publisher's pages https://www.techscience.com/ndetail/apc of
2026-12-01 and https://www.techscience.com/ndetail/apc_faq): the fee
page now says "USD 100 for each page above 15 pages, based on the page
count of the accepted manuscript", and "The charges are determined at
acceptance". None of the four pages says whether references,
appendices or Supplementary Materials count, nor whether the
Supplementary Materials are typeset or reviewed. The instructions
treat them as materials submitted "along with" the article, "in a
separate section", in any file format, and place an appendix inside
the manuscript, before the references. Reading (ours, not the
journal's): a separate supplement file is not part of the manuscript's
page count, an appendix is; to be sure, ask the editorial office.

## 4. Papers read

CMC, all in full:

| Paper | Link | What it is |
|---|---|---|
| LESFT: sample-efficient split fine-tuning | https://www.techscience.com/cmc/v87n1/66082 | split federated LoRA, 3 Qwen2.5 sizes |
| FedCO: consistency optimization under non-IID data | https://www.techscience.com/cmc/v89n1/68400 | 3 vision sets, 8 baselines, 4 alpha values, +0.92 over the strongest |
| FedCCM: clustered client momentum | https://www.techscience.com/cmc/v86n3/65485 | 3 vision sets, 12 baselines, 100 clients |
| Open-source LLM agents for SQL generation | https://www.techscience.com/cmc/v88n2/67604 | evaluation study, Spider dev, no method |
| TinySecGPT | https://www.techscience.com/cmc/v87n2/66574 | LoRA tuning of 6 small models for a domain |
| Task-structured curriculum for multi-task distillation | https://www.techscience.com/cmc/v86n3/65435 | 5 datasets, 3 T5 sizes, 3 seeds, +1.7 to 2.6 |
| Activation steering and RL for compact models | https://www.techscience.com/cmc/v88n3/68139 | 3 models of 1.5B, one synthetic dataset |

JIIS:

| Paper | Link | Read |
|---|---|---|
| GradeSQL | https://link.springer.com/article/10.1007/s10844-026-01071-6 (arXiv 2509.01308) | full |
| FedRKG: personalized federated recommendation | https://link.springer.com/article/10.1007/s10844-026-01089-w | full |
| LLASP: fine-tuning LLMs for answer set programming | https://link.springer.com/article/10.1007/s10844-025-01017-4 | full |
| LLIMONIIE: Italian information extraction | https://link.springer.com/article/10.1007/s10844-025-00978-w | full |
| SKT-SQL | https://link.springer.com/article/10.1007/s10844-025-00963-3 | abstract |
| PPR-SQL | https://link.springer.com/article/10.1007/s10844-026-01049-4 | abstract |
| LU-SQL | https://link.springer.com/article/10.1007/s10844-026-01032-z | abstract |
| Self-refinement loop for Text-to-SQL | https://link.springer.com/article/10.1007/s10844-026-01050-x | abstract |
| FinSent-DistillQ | https://link.springer.com/article/10.1007/s10844-025-01020-9 | abstract |

Journal pages: https://www.techscience.com/cmc/info/journal_overview ,
https://www.techscience.com/cmc/info/auth_instru ,
https://www.techscience.com/cmc/info/article_charge ,
https://link.springer.com/journal/10844/aims-and-scope ,
https://link.springer.com/journal/10844/submission-guidelines .
