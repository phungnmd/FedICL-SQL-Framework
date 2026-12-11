# Second rewrite: from the section-by-section read

An independent reader compared each section with LESFT, FedCO, FedCCM, FL4SP, OpenFedLLM and CodeLutra. Read the report first: `paper/manuscript/cold_reviews/2026-12-11_voice_assessment_report.md`. Its five top changes are accepted. Rewrite the paper from its content to meet them, section by section, reading the same section of the model papers again where the report points to them. Judge the wording yourself; the report's suggested phrases are not text to copy.

## The five changes

1. **Results, 4.6 to 4.8.** Each paragraph states the claim, the absolute EX with the gain, and what it shows. Say the implications the tables support (facts below). The cost in 4.6.3 is a trade-off stated with its numbers, as LESFT does. Significance is stated once, where the main comparison is made. Label 4.7 as answering RQ4, like 4.6.1 to 4.6.3. One term for rebuilding the pairs throughout.
2. **Abstract and Section 1.** Open on the problem: a limitation of federated SFT stated with its consequence, then "we propose". The method at the level of the idea, not six procedural sentences. Absolute EX in the abstract. The central question at the end of the gap (P 1.5) now reads "... while preserving database privacy across heterogeneous schemas and data distributions?" (the owner's change: "and addressing" becomes "across"; the rest of the question stays word for word). Contribution bullets state what each contribution gives, not algorithm steps. The headline result is not repeated in the same words across abstract, Section 1, 4.6.1 and Section 5.
3. **Section 3.** State the core idea and the reason for each design choice before the details; walk the reader through Fig. 2 in 3.2 instead of listing values. Hyperparameter values go to 4.3 (Implementation Details), which the method sections point to once. Fix the typo "temperature temperature" (l. 172 of the PDF; the setting macro already prints the word) and the garbled sentence on sequence limits in 4.3 (l. 270-271).
4. **Section 2.** An argument, not a list: rewrite 2.3 so its facts serve one point, and close each subsection with its link to the method in different words (not three endings on "at one site").
5. **Section 5.** A summary in fresh words that includes the analysis findings; the limitations as one framed paragraph, not six bare concessions; a closing statement on what the work shows, not a narrow detail.

## Facts, checked against `generated/results.md` (BIRD dev and Spider test, seed 0, 4 rounds unless noted)

Use the macros of `generated/` for every number (`\ex`, `\gap`, `\fact`, `\setting`); a number the text states must be printed in a table or figure of the paper.

- Absolute EX: FedExec-SQL 48.76 on BIRD and 78.20 on Spider; FedAvg SFT 42.57 and 74.71.
- Execution errors: FedAvg SFT 268 and 173; FedExec-SQL 128 and 84 (about half on both). Training on the correct side alone ("No preference term") leaves 228 and 126; adding the rejected side brings them to 128 and 84. Do not call that last step "half" on Spider.
- Splitting the data costs SFT little: Centralized SFT on pooled data is 43.29 and 75.03, within one point of FedAvg SFT (0.72 and 0.32), so federated SFT is not held back by the split. FedExec-SQL, on the same split data, exceeds Centralized SFT by 5.47 and 3.17 (Table 2). State these as two comparisons of models; the source of the gain is shown by the ablations (training on executed samples, then the rejected side). The limit of claim A5 in `CLAIMS.md` applies: never a sentence that execution labels add more than pooling the gold SQL, and no claim that federated training beats centralized training.
- Partitions (Table 4, 5 clients): gains of 6.19 at alpha 0.1, 4.57 at alpha 0.5, 5.87 IID; 5.28 with 10 clients at alpha 0.5. The largest gain is at the most skewed partition among the 5-client partitions. The 20-client and partial-participation rows are still running (`??`): write their sentence so it stays true whatever they show, and make no comparison that includes them.
- Table 7 now has one convention: every Delta is the row minus FedExec-SQL at the same round count; the FedAvg SFT and Centralized SFT rows left the aggregation block (Table 2 has them). Rewrite its caption to match (`sections/04_experiments.tex`); the body is generated and is not edited by hand. Rows, BIRD then Spider: No preference term -3.52, -1.26; FedAvg SFT at preference-round settings -5.67, -3.12; FedDPO -3.26, -4.89; Fixed pairs and reference -2.61, -0.18; No NLL term -0.65, -1.35; No warm-up rounds -3.06, -0.18; Preference rounds at one site -0.65, +0.75; the aggregation-weight rows change EX by at most `\fact{weights.bird.ex_max}` and `\fact{weights.spider.ex_max}` points after the first preference round.
- 4.7.2 can rest on the cells now printed: FedDPO is 3.26 and 4.89 below the method; fixing the pairs and reference costs 2.61 on BIRD and little on Spider, dropping the NLL term costs 1.35 on Spider and less on BIRD. Every component raises EX on both benchmarks. Differences between two non-method rows (for example 4.71) are not printed in any table; leave them out of the text.
- Aggregation weights: the server's weighting rule makes almost no difference (above); say what that means for the method instead of ending RQ4 on a null result.
- Cost (Table 6): GPU time for sampling and training is 27% higher on BIRD and 12% higher on Spider at equal rounds (`\fact{cost.bird.k2.gpu_extra_pct}`, `\fact{cost.spider.k2.gpu_extra_pct}`); CPU labeling takes 65.6 minutes per client on BIRD and 1.1 on Spider (`\fact{cost.bird.k2.label_client}`, `\fact{cost.spider.k2.label_client}`); upload per round is the same as FedAvg SFT. Against FedAvg SFT with one more round, the method is higher in EX at comparable GPU time on BIRD and with less GPU time on Spider.

## What does not change

Claims stay within their rows of `CLAIMS.md`; citations and what each cited sentence says; terms and symbols of `TERMS.md`; equations, figures, labels, section headings (apart from the RQ4 label). The paper stays about its current length (20 pages). No em dashes; American spelling. Do not touch `00_keywords.tex`, `90_statements_cmc.tex` or the `S*.tex` files.

## Two outputs

1. The rewritten sections. Run `make numbers`, `make` and `make lint` in `paper/manuscript/` and fix what they report. Do not commit.
2. A summary outline of the rewritten paper for the owner to review, written by you into `paper/manuscript/cold_reviews/2026-12-11_rewrite2_summary.md`: in Vietnamese, with technical terms kept in English, one heading per section and one line per paragraph (its marker, the point it makes in one sentence, and the numbers it rests on). Plain words; no wording copied from the paper beyond the terms.

Your last message is the report: per section, what you changed and why, in a few lines, and anything in a claim or a number you found false and left for the main session.
