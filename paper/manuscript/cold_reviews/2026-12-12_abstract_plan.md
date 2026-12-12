# Abstract revision

**00.** A shared Text-to-SQL model trained on local annotations can learn
from its own mistakes because clients can execute queries on site.
Gold-only SFT leaves execution failures and wrong results outside the
loss → one gold result checks multiple candidates for the same question
→ comparisons renewed around the broadcast model, which also supplies
the DPO reference → likelihood term and adapter averaging. Name the
1.5B model and four rounds. Table 2 gives +5.02 EX on BIRD dev across
three seeds and +3.49 on Spider test, higher EX than centralized SFT and
about half the execution errors of FedAvg SFT at seed 0 (A1, A5, C1).
Table 4 establishes coverage across full-participation partitions (D3).
Table 6 distinguishes added local computation from equal upload size
(E1, E2). Close on how local execution benefits the shared model, leading
into the Introduction's example of a runnable query with a wrong answer.
