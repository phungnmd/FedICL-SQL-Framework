# Fix: the abstract gains one clause on aggregation

You are the writer of the paper in `paper/manuscript/`. Read `AGENTS.md`
(section Writing), `paper/notes/WRITING_PLAN.md` and
`paper/manuscript/CLAIMS.md` row B7 before editing. Edit
`sections/00_abstract.tex` only. Do not commit. Another writer is editing
`sections/04_experiments.tex` at the same time: do not touch it.

## What to add

The owner wants the abstract to state the finding on federated
aggregation, as federated preference and RL papers state theirs. The fact:
from the same federated warm-up, the federated preference rounds reach
nearly the same EX as the same preference rounds run at one site on the
pooled client data, on both benchmarks (within
`\gap{spider}{k2}{4}{pooled}{4}` points on Spider test, one site higher,
and `\gap{bird}{k2}{4}{pooled}{4}` on BIRD dev, federated higher; Table 7).

Scope (CLAIMS.md B7): the comparison covers the preference rounds only;
the warm-up is federated in both. The abstract must not say or imply that
federated training as a whole matches centralized training, and must not
say the federation costs nothing. It may say the rounds are close to their
one-site counterpart; it need not print the two gaps.

Place the clause where it reads best among the result sentences (it sits
naturally next to the sentence on centralized SFT). Keep the rest of the
abstract as it is. Macros in the abstract are wrapped in
`\texorpdfstring{...}{\csname pn@get\endcsname{...}}` as the existing ones
are; follow that form if you print a number. The abstract stays within 200
to 400 words.

After editing, run `cd /Users/edric/Learning/FedICL-SQL/paper/manuscript
&& make 2>&1 | tail -3`. Report the new abstract in full and the word
count.
