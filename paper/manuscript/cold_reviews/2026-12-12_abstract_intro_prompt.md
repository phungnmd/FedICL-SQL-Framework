# Rewrite the abstract and the Introduction

The owner finds that the abstract and the Introduction do not make the problem convincing: the voice and the way the problem is posed are not yet smooth or logical. Rewrite both whole, from their content, the way the model papers write theirs. Do not patch sentences.

## Read first

1. The abstracts and introductions of FL4SP, LESFT, FedCO, FedCCM (`paper/manuscript/.sources/examples/*.txt`), CodeLutra (`.sources/2411.05199/1_introduction.tex`) and OpenFedLLM (`.sources/2402.06954/main.tex`). Note how each builds its problem: the setting and why it matters; what current practice does; what that practice cannot do and what follows from it, often with one number (CodeLutra: SFT moves Pass@1 only from 28.2 to 30.0 because it cannot use the model's own mistakes); then the idea of the method with its intuition (FL4SP: "Our intuition is that ..."), then results. Each sentence follows from the one before; connectives carry the argument (however, therefore, as a result).
2. `paper/manuscript/OUTLINE.md`, section "1 Introduction" (steps 1.1 to 1.8 and "Phải giữ"): the advisor's order is background, challenges, gaps ending in the research problem, objectives with the method, contributions, roadmap. The current text has lost part of it.

## What is wrong now (main session's reading of the PDF)

Abstract:
- It opens on a definition of federated SFT. The model abstracts open on the setting and its stake, then the limitation of current practice with its consequence (LESFT: SFL "diminishes ... due to the low data efficiency of conventional supervised fine-tuning, which leads to ..."; FedCO: "yet its performance often deteriorates ..., which stems from ...").
- The gap is stated as an absence ("receives no direct feedback ... even though clients can check them") with no consequence: the reader is not told what the model fails to learn (it only imitates the gold query and is never corrected on the queries it actually produces, which fail to execute or return wrong results).
- The method is a procedure ("After warm-up with SFT and FedAvg, clients learn from these pairs through DPO and reinforce correct queries through a likelihood term"). Give the idea and its intuition: the database each client already holds can verify the shared model's own queries, so every annotated question yields correct and incorrect samples to compare, and the broadcast model is both the source of the samples and the reference.
- The results hedge ("In a single run", "roughly"). State them plainly; the tables show the seeds.

Introduction:
- Paragraph 1 has two non sequiturs. "hold databases they cannot share, so they need a Text-to-SQL model small enough to run on site" skips the step between them, and "When annotated questions are scarce, organizations can train a shared model by exchanging updates" skips why scarcity leads to federated training. The chain of OUTLINE 1.1 to 1.2 is: Text-to-SQL lets users query databases in natural language; open models of 0.5 to 1.5 billion parameters run on an organization's own hardware but need training for the task; training at one site needs the questions, gold SQL and databases pooled, which hospitals or banks cannot do, and each holds few annotated questions; federated learning lets them train one model by exchanging updates while the data stay local. Define "federated Text-to-SQL" once there.
- The limitation of SFT (1.3) reads as a lecture ("In SFT with FedAvg, the client minimizes the NLL of the annotated queries, called gold SQL") and lacks the two facts that give it weight: after 4 rounds of FedAvg SFT, 268 of 1,534 BIRD dev predictions still fail to execute (`\nerr{bird}{fedavg}{4}` of `\fact{questions.bird}`; Table 2, Err column); and pooling every client's gold SQL at one site (Centralized SFT) adds under one EX point over FedAvg SFT (0.72 on BIRD dev and 0.32 on Spider test, `\gap`). State them as facts that show what more gold-target training gives; claim A5's limit binds: no sentence that execution labels add more than pooling the gold SQL, and none that federated training beats centralized training. Then Fig. 1.
- The research challenges (1.4) are scattered over short sentences ("Every client can check ... Because schemas ... these checks stay at the client. Each annotated question supplies additional feedback ... The shared model learns ..."). Write them as one connected paragraph in the advisor's order: data privacy, execution-based supervision, client heterogeneity, federated preference optimization.
- The method paragraph (1.6) is a row of short facts ("With LoRA, model uploads consist of compact adapters. The server uses FedAvg to combine ..."). Write it as the objectives of the advisor with how FedExec-SQL meets each, and its intuition.
- Across both, sentences are short and each carries one fact, with few connectives. The model papers write longer sentences that carry the reason with the fact.

## Facts and limits

- Abstract numbers: BIRD dev, mean over `\fact{seeds.n}` training seeds, `\fact{seeds.k2.mean}`% against `\fact{seeds.fedavg.mean}`%, gain `\fact{seeds.gap.mean}`; Spider test `\ex{spider}{k2}{4}`% against `\ex{spider}{fedavg}{4}`%, gain `\gap{spider}{fedavg}{4}{k2}{4}`; execution errors about half on both benchmarks (in words); upload per client per round the same as FedAvg SFT. Keep the `\texorpdfstring` pattern the abstract uses now. Contribution 4 carries the two gains only (OUTLINE 1.7).
- The research question stays word for word. "First" only in contribution 1, with "to our knowledge", scoped to federated Text-to-SQL. Client heterogeneity is a challenge the evaluation measures; no claim of a mechanism that handles it.
- Citations: the same keys OUTLINE 1.1 to 1.7 lists, each sentence about a cited paper as its fact row allows. CodeLutra is credited for the NLL term and listed among centralized execution-based preference methods, never the frame of the method.
- Every number is a macro and is printed in a table or figure. Abstract 200 to 260 words; Introduction about 2 pages with Fig. 1. No em dashes; American spelling; no five-word run copied from a model paper (`make overlap`).
- Do not touch other sections, `00_keywords.tex`, `90_statements_cmc.tex` or `S*.tex`.

## Outputs

1. `sections/00_abstract.tex` and `sections/01_intro.tex` rewritten, with the `%% P` markers of the outline steps. Run `make numbers`, `make`, `make lint` and `make overlap` in `paper/manuscript/` and fix what they report. Do not commit.
2. In `paper/manuscript/cold_reviews/2026-12-11_rewrite2_summary.md`, update the abstract and Introduction parts to match (Vietnamese, technical terms in English, one line per paragraph).

Your last message is the report: the argument of the abstract and of the Introduction in a few lines each, what you took from which model paper, and anything in a claim or a number you found false and left for the main session.
