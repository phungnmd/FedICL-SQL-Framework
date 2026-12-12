**Abstract.** The rewrite starts with why organizations train a shared Text-to-SQL model and what federated SFT leaves uncorrected. It then explains how clients use one gold result to check several queries from the broadcast model, which also serves as the reference. The 233-word abstract leads the results with the three-seed BIRD mean, then reports Spider EX, execution errors, and upload size. [Abstract](/Users/edric/Learning/FedICL-SQL/paper/manuscript/sections/00_abstract.tex)

**Introduction.** The argument moves from on-site deployment and scarce annotations to federated training. The 268 BIRD dev execution errors and the sub-point gains from Centralized SFT motivate Fig. 1, which shows how a query can run successfully and still return the wrong result. The challenges and research gap lead into the unchanged research question, followed by the method objectives and four contributions. [Introduction](/Users/edric/Learning/FedICL-SQL/paper/manuscript/sections/01_intro.tex)

**Model papers.** FL4SP and OpenFedLLM shaped the link between locally held data and joint training. LESFT, FedCO, and FedCCM shaped the move from a limitation to its practical consequence. CodeLutra provided the model for grounding that consequence in a measured result before explaining the method.

I updated the [Vietnamese outline](/Users/edric/Learning/FedICL-SQL/paper/manuscript/cold_reviews/2026-12-11_rewrite2_summary.md). All four `make` commands completed, lint reported zero stops, and overlap found zero matches in either rewritten section. No commit was made.

I found no false claim or number in the revised passages. The requested denominator of 1,534 is documented in Section 4.2, while Table 2 prints the 268 errors. The build still reports nine pending result cells elsewhere in the draft.

