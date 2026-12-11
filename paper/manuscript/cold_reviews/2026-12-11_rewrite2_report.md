Finished the second rewrite and the [Vietnamese paragraph outline](/Users/edric/Learning/FedICL-SQL/paper/manuscript/cold_reviews/2026-12-11_rewrite2_summary.md). `make numbers`, `make`, and `make lint` passed with zero lint stops. The [rebuilt draft](/Users/edric/Learning/FedICL-SQL/paper/manuscript/build/main.pdf) is 21 pages. The edits are uncommitted.

- **Abstract.** Opens with the feedback federated SFT misses, explains the method in two sentences, and reports absolute EX alongside the gains.
- **Section 1.** Uses the Wikipedia example to make the missing training signal concrete, adopts the requested research-question wording, and states what each contribution delivers.
- **Section 2.** Connects the cited methods through supervision and aggregation. Each subsection explains how its line of work informs FedExec-SQL.
- **Section 3.** Explains why the current global model supplies both samples and the shared reference, walks through Fig. 2, and gathers hyperparameter values in Section 4.3. The temperature and sequence-limit wording is fixed.
- **Section 4.** Grounds the results in absolute EX, gains, and their implications. Separates the pooled-SFT comparison from the ablations, quantifies the computation trade-off, and gives Table 7 one Δ convention under RQ4.
- **Section 5.** Draws together the findings on rejected samples and pooled preference training, states the scope of the evidence, and closes on what local execution makes possible.

**For the main session:** B5 and B10 still describe no Spider EX gain from warm-up and from rebuilding pairs with the NLL term, respectively. Table 7 shows a **0.18-point gain in each comparison**, which the revised prose reports. The 20-client, partial-participation, and client-only results remain pending and account for the nine `??` cells. [Claim rows](/Users/edric/Learning/FedICL-SQL/paper/manuscript/CLAIMS.md:176)

