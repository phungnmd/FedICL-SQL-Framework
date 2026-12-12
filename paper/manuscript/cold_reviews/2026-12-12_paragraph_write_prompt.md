# Paragraph rewrite, step 2: write from the plan

The plan in `cold_reviews/2026-12-12_paragraph_plan.md` is approved with these corrections:

1. **1.3.** Your framing stands: the distributed setup costs SFT less than one point, both SFT objectives still imitate gold SQL, and the 268 errors show what the missing feedback costs. The values 0.72 and 0.32 are printed only in 4.6.1.2.
2. **4.6.2.4.** State the weaker second round inside the paragraph (D5), not as its last sentence; end on the first-round finding and the handoff to its meaning in 4.8.2.
3. **4.8.3.** Drop "even where the EX comparison tells a different story" and any mention of Realistic EX in the Discussion; the TS reading is an interpretation as B5 allows, and the tables carry the cells.
4. **Table 2 caption.** No change: 1,534 is the size of BIRD dev, a setup fact stated in 4.2.
5. **Abstract closing.** End on what the results show, in different words from the last sentence of 5.1; it need not be about the upload.

Now write each planned paragraph whole from the plan, in the voice of the model papers: each paragraph one argument, sentences that carry the reason with the fact. Keep the `%% P` markers (add 4.7.2.1). Run `make numbers`, `make`, `make lint` and `make overlap` in `paper/manuscript/` and fix what they report. Do not commit. Update `cold_reviews/2026-12-11_rewrite2_summary.md` to match. Your last message: per section, what changed, in a line or two, and anything in a claim or a number you found false.
