# Report: the abstract gains one clause on aggregation

Edited `sections/00_abstract.tex` only; nothing committed;
`sections/04_experiments.tex` untouched.

## Change

One sentence added right after the sentence on centralized SFT:

> From the same federated warm-up, preference rounds run across the clients
> and at one site on the pooled client data reach nearly the same EX on both
> benchmarks.

Scope against CLAIMS.md B7: the sentence names the shared federated
warm-up and compares the preference rounds only. It does not say that
federated training as a whole matches centralized training, and it says
nothing about what the federation costs. No gap is printed ("nearly the
same" covers both directions: one site higher on Spider test, federated
higher on BIRD dev), so no new macro is needed. "One site" and "pooled"
follow the wording of 4.7.3.

## New abstract in full (as rendered in build/main.pdf)

Organizations that cannot pool databases or annotated questions can jointly
fine-tune a small language model to translate questions into structured query
language (SQL). Federated supervised fine-tuning (SFT) uses annotated queries
as targets. Local execution offers another source of supervision by checking
the queries the model generates. In FedExec-SQL, clients first warm up the
shared model with federated averaging (FedAvg) SFT. In each preference round,
a client samples queries from the broadcast model, executes them locally, and
pairs samples that return the annotated query's result with incorrect samples
for the same question. The client trains with direct preference optimization
(DPO), using that round's broadcast model as the reference, and a likelihood
term on correct samples. The server averages the low-rank adaptation (LoRA)
adapters. At equal rounds, FedExec-SQL improves execution accuracy (EX) over
FedAvg SFT by a mean of 5.02 points across 3 training seeds on the
development set of the Big Bench for Large-Scale Database Grounded in
Text-to-SQL (BIRD) and by 3.49 points on Spider test. Execution errors fall by
about half on both benchmarks. The EX advantage holds across the measured
client partitions and counts, and EX also exceeds that of centralized SFT on
pooled data. From the same federated warm-up, preference rounds run across
the clients and at one site on the pooled client data reach nearly the same
EX on both benchmarks. Each updating client sends one LoRA adapter and one
count per round. FedAvg SFT uses the same upload, and the adapter occupies a
small fraction of the full model's size in bytes.

## Word count

282 words, counted with the rule of `tools/lint.py` (`check_front`);
within 200 to 400. Lint on the abstract: 0 STOP.

## make output (`make 2>&1 | tail -3`)

```
Extended results: 10 pages, build/extended.pdf
draft: 16 numbers wait for a committed result and print as ??
20 pages (no limit; the fee covers 15, 5 above)
```

Note for the main session: CLAIMS.md B7, column "Where", lists 4.7.3 and
4.8.2 only; it would now also list the abstract (in words). I did not edit
CLAIMS.md, as the prompt limits the edit to the abstract.
