# Fix: the ablation paragraphs state each component on both benchmarks

You are the writer of the paper in `paper/manuscript/`. Read `AGENTS.md`
(section Writing) and `paper/notes/WRITING_PLAN.md` before editing. Edit
`sections/04_experiments.tex` only, paragraphs `%% P 4.7.2` and
`%% P 4.7.3`. Do not commit. Numbers are macros of
`generated/numbers.tex`; write none by hand.

## Why

4.7.2 states the renewal of pairs and reference and the NLL term on BIRD
dev only. Table 7 holds both benchmarks, and the strongest evidence for
the NLL term is on Spider test, which the text leaves out. Every component
raises EX on both benchmarks; the size differs. The paragraph states each
component with its gain on both benchmarks, the larger one first. No
p-value, no hedge, no word that apologizes for the smaller gain.

## Facts for 4.7.2 (all after 4 rounds, Table 7)

The four combinations of renewal and NLL term (FedDPO has neither, the
method has both):

- BIRD dev. The two add up. Renewal adds `\gap{bird}{k2}{4}{fixed}{4}`
  points with the NLL term and `\gap{bird}{feddpo}{4}{nonll}{4}` without
  it. The NLL term adds `\gap{bird}{k2}{4}{nonll}{4}` with renewal and
  `\gap{bird}{feddpo}{4}{fixed}{4}` without it. Their sum is the gap from
  FedDPO to the method, `\gap{bird}{k2}{4}{feddpo}{4}`.
- Spider test. Either one alone closes most of the gap from FedDPO to the
  method (`\gap{spider}{k2}{4}{feddpo}{4}`): the NLL term alone adds
  `\gap{spider}{feddpo}{4}{fixed}{4}`, renewal alone
  `\gap{spider}{feddpo}{4}{nonll}{4}`. On top of the other, the NLL term
  adds `\gap{spider}{k2}{4}{nonll}{4}` and renewal
  `\gap{spider}{k2}{4}{fixed}{4}`.
- Warm-up, at equal rounds: EX `\gap{bird}{k2}{4}{k0}{4}` higher on BIRD
  dev and `\gap{spider}{k2}{4}{k0}{4}` on Spider test; on the Spider sets
  evaluated with the official test suite the gain shows in TS (Table 3,
  as the current sentence says).

Check that each macro above resolves (`grep` it in `generated/numbers.tex`)
before using it; if one does not, report it and leave that number out.

## Facts for 4.7.3

From the same federated warm-up, the federated preference rounds and the
same rounds at one site on pooled data are within
`\gap{spider}{k2}{4}{pooled}{4}` points on Spider test (one site higher)
and `\gap{bird}{k2}{4}{pooled}{4}` on BIRD dev (federated higher). The
paragraph may state this for both benchmarks in one sentence in place of
the two sentences it has now. The rest of 4.7.3 stays.

Rewrite only these two paragraphs, in the voice of the rest of the
section. Report in a few lines what each paragraph now says.
