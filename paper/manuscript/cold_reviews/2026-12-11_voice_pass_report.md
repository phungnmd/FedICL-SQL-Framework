Completed the voice pass across all six parts. `make numbers`, `make`, and `make lint` passed using the project’s Python environment. The [rebuilt manuscript](/Users/edric/Learning/FedICL-SQL/paper/manuscript/build/main.pdf) is 20 pages, with zero lint stops. The edits are uncommitted.

| Part | Paragraphs rewritten and why |
|---|---|
| **Section 1** | P 1.1–1.6 and the evaluation bullet in P 1.7. The opening connects the data-sharing problem to the Wikipedia example, and the evaluation bullet states what the method achieves across partitions. |
| **Section 2** | P 2.0, 2.1.1–2.1.2, 2.3.1–2.3.2, 2.4.1–2.4.2, 2.4.4, and 2.5.1. The cited methods now build toward the paper’s position through the training signals they use. |
| **Section 3** | P 3.0, 3.2.1, 3.4.1, 3.5.1–3.5.2, 3.6.1–3.6.2, 3.7.3, and 3.8.1–3.8.2. The paragraphs explain what sampling, labeling, pairing, and aggregation contribute to the training round. |
| **Section 4** | P 4.0, 4.2.1, 4.4.1, and P 4.6.1.1 through P 4.8.3. The results lead with the measured gains, the extra-round comparison states the accuracy and cost together, and the discussion ties its interpretation to the ablations and pooled comparison. |
| **Section 5** | P 5.1–5.3. The summary closes on the accuracy gains, and the limitations and extensions connect to the conditions under which clients learn from execution. |
| **Abstract** | The full paragraph. The one-site comparison reads as an accuracy result, and the closing sentence returns to what local execution contributes to the shared model. |

**For the main session**

- P 5.2 describes 20-client and partial-participation settings as covered. The committed evaluations currently reach 10 clients with full participation. Those two comparisons and the client-only ablation are pending, leaving 16 `??` entries in the PDF. [Missing results](/Users/edric/Learning/FedICL-SQL/paper/manuscript/generated/missing.txt)
- P 4.7.3’s phrase “their own Local SFT models” can be read as referring to the named three-epoch baseline. Table 7 specifies two SFT epochs before the client-only preference rounds. [Generated settings](/Users/edric/Learning/FedICL-SQL/paper/manuscript/generated/settings.md)

