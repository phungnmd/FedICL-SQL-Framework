# Fixes after the voice pass

The pass reads well; the diff was checked against the tables and `CLAIMS.md`. Three fixes, then run `make` and `make lint` again. Do not commit. Your last message lists what you changed.

1. P 4.7.3, second paragraph: as you noted, "their own Local SFT models" names the three-epoch baseline, while the clients training alone start from local SFT of `\setting{onesite.epochs}` epochs (Table 7 caption). Rewrite the sentence so it does not use the baseline's name for that starting point.
2. P 4.6.1.3: "reaches its best measured EX" and P 5.1: "across the measured client partitions and counts". "Measured" adds nothing a reader needs; use the wording you chose for the abstract and Section 1 so the claim reads the same in all three places.
3. Nothing else changes.
