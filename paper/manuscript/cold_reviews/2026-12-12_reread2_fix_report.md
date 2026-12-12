Revised the six manuscript sections and updated the [Vietnamese outline](/Users/edric/Learning/FedICL-SQL/paper/manuscript/cold_reviews/2026-12-11_rewrite2_summary.md). `make numbers`, `make`, and `make lint` passed with zero lint stops. The [rebuilt draft](/Users/edric/Learning/FedICL-SQL/paper/manuscript/build/main.pdf) is 21 pages. The edits are uncommitted.

1. **Headline.** The abstract and RQ1 lead with the three-seed BIRD dev mean, followed by the single-seed Spider result. The abstract defines the pairs and carries three findings.
2. **RQ1 and Discussion.** Merged the SFT comparisons into one paragraph, stated subsequent results as gains, and removed the numerical recap from the Discussion.
3. **RQ2.** Reports gains of 4.57–6.19 points across the five-client partitions and 5.28 points with ten clients. The pending rows carry no comparison.
4. **Warm-up.** Reports the BIRD and Spider EX gains separately, then gives the three Spider TS gains. The exact gains also appear in the table captions.
5. **Alignment and RQ4.** Explains why aligned updates cancel less in averaging, defines the variants before Table 5, and leads the ablations with the components they test.
6. **Related Work.** Connects the federated methods through what they exchange and how they form and combine updates. Moves the Dirichlet citation to the setup and describes Fed-SE separately from the GRPO methods, as Table 1 records.
7. **Introduction.** Links local deployment and scarce annotations to federated training and execution feedback. Clarifies the roles of LoRA and FedAvg and recasts the evaluation bullet.
8. **Local fixes.** Explains the empty-database rule, defines the pair loss before averaging, simplifies the setup wording, and moves the paper’s concluding statement out of future work. The extra-round comparison reports **comparable GPU time on BIRD** and **less GPU time for FedExec-SQL on Spider**.

**For the main session.** Table 6 gives 173.0 GPU minutes per client for the extra-round FedAvg SFT run on BIRD and 175.8 for FedExec-SQL, so “comparable” is the supported wording. Nine result cells remain `??` for the pending comparisons.

