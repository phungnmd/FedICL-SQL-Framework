# Audit of the "other tables or columns" group on BIRD dev (2026-12-01)

## Question

On BIRD dev the method (`bird_k2`, round 4) has 191 predictions that are
correct under EX and read other tables or columns than the gold SQL
(Table S7; FedAvg SFT round 4 has 136). Are they right answers written
another way, or queries that equal the gold result only on this
database?

## What was done

- `sample.py` rebuilds the group with the rule of `form_facts` (191 for
  the method, 136 for FedAvg SFT, both checked) and draws 100 row ids
  with `random.Random(0)`.
- One Opus agent judged each item without the test-suite verdict: it
  read the question, the evidence, the schema and both queries, ran both
  on the database, and for every suspected coincidence built a
  counterexample on a copy of the database and ran it
  (`counterexamples.py`, `counterexamples.jsonl`).
- A second Opus instance judged again, blind, the 17 coincidences of the
  first pass and 20 other items drawn with seed 1. Same verdict on 32 of
  37 (kappa 0.76); coincidence against not coincidence agreed on 33 of
  37. Two verdicts changed (`final_verdicts.jsonl`).
- Only then the test-suite verdicts were opened (`ts.jsonl`,
  `disagreements.jsonl`, `ts_check.py`).

The judge is an automated reader, not a human annotator. The 557
predictions on the gold's tables and columns and the 136 of FedAvg SFT
were not audited.

## Verdicts

| Verdict | Items of 100 |
|---|---|
| E: equivalent to the gold SQL on any database that respects the schema | 76 |
| R: not equivalent, a correct answer to the question as asked | 8 |
| C: equals the gold result by coincidence on this database | 16 |
| U: undecided | 0 |

- Coincidence share 16%. Exact 95% interval for 100 drawn from 191:
  22 to 42 of the 191 (11.5% to 22.0%).
- Every C item has a counterexample that was run: after the change the
  two results differ.
- Items FedAvg SFT also answers correctly (71): 10 C (14%). Items it
  does not (29): 6 C (21%). The two shares cannot be told apart at this
  size.

## Against the test suite

| Verdict | Suite accepts | Suite rejects |
|---|---|---|
| E | 64 | 12 |
| R | 2 | 6 |
| C | 3 | 13 |

- The suite rejects 13 of the 16 coincidences. The 3 it accepts (rows
  482, 1183, 1532) were never tested: the gold SQL returns no row on any
  variant of the suite, and the verdict then falls back to EX.
- The suite rejects 18 answers the audit holds correct. In 9 of the 12
  E items the random rows of the suite break a meaning the dataset gives
  the columns (a status copied between two tables, a bond and the
  molecule of its atoms, dates that are not YYYYMM). The R items differ
  from the gold SQL by a reading of the question, which a suite cannot
  judge.
- So on this sample the suite is strict: of the 31 items it rejects, 13
  are coincidences; of the 69 it accepts, 3 are.

## What differs between the two queries

28 of the 100 differ only in the counted column (`COUNT(*)` against
`COUNT(key)`), 20 of them among the items FedAvg SFT also answers
correctly. The next groups: an extra join (10 + 4 without DISTINCT),
another path between the same tables (5), the tables of a join swapped
(4), another aggregation (4), a join of the gold SQL dropped (4). The
group "other tables or columns" is therefore in good part a difference
of writing, not of route. Categories of every item: `judgments.jsonl`.

## Gold queries that look wrong

Rows 482, 1504, 365, 951, 1002, 1456 (reasons in `judgments.jsonl` and
`final_verdicts.jsonl`).

## Examples of coincidence

- Row 402 (`card_games`): the prediction puts `isTextless = 0` in the
  WHERE clause and in the CASE, so its ratio is always 100; the gold
  result is 100 here because all 104 story spotlight cards have no text
  box.
- Row 103 (`financial`): the prediction joins `card.disp_id` to
  `disp.client_id`; the two ids are equal for this card, as for 4,987 of
  the 5,369 rows of `disp`.
- Row 1183 (`thrombosis_prediction`): the prediction filters the answer
  column on 'SLE', so it can only answer 'SLE'.

## What this supports

- About 84% of the method's correct predictions in this group are
  correct answers (76 E + 8 R of 100); 11.5% to 22.0% are coincidences.
- The test suite does not pass coincidences in bulk: it removes 13 of
  16, and it removes more correct answers than coincidences. The gain
  under the suite is not carried by coincidences that the suite lets
  through, except where the gold SQL returns no row on every variant.
- It does not show how the coincidence share of the method compares with
  that of FedAvg SFT: the 136 of FedAvg SFT were not judged.
