**Existing point.** Client-side execution gives a shared Text-to-SQL model feedback on its own queries while the databases stay local.

1. Organizations can train together by exchanging updates when their data cannot be pooled.
2. However, federated SFT teaches the model to imitate annotated SQL, leaving it without direct feedback on queries it generates that fail or return incorrect results.
3. Local execution lets one annotation supervise several candidate queries by giving the client a way to compare correct and incorrect outputs.
4. After warm-up, the broadcast model generates those queries and serves as the DPO reference, so training addresses the current model’s errors. The likelihood term reinforces correct queries.
5. At equal round counts, the method improves EX on BIRD dev and Spider test, roughly halves execution errors, and matches FedAvg SFT’s upload size.
6. The closing draws the implication that clients can improve a shared model with evidence they obtain and keep on site.

**Where the fix fits.** Insert one short sentence immediately after the BIRD seed-mean result and before the Spider comparison. The new sentence extends the BIRD result from the main setup to the different client partitions. D3 and Table 4 support an EX gain over FedAvg SFT on every BIRD partition with a completed comparison.

Only that insertion point is touched. Every existing sentence stays word for word. No files were edited.

