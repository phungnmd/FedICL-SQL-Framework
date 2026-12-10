You have been invited to review a manuscript submitted to {{JOURNAL}}. The manuscript (the PDF `paper/manuscript/build/main.pdf`) is in your working directory; the paper has no supplementary file. You may search and read the web, and you may write files in your working directory. Work in two phases, and take the time each needs.

Phase 1, research. Before you judge the manuscript, find out what a reviewer of this journal needs to know: the aims and scope of the journal, its instructions for authors and for reviewers, and the papers it published recently on the topics closest to this one (what they contribute, on how many datasets, models and baselines they evaluate, what statistics and costs they report). Then the related work of the manuscript itself: the papers it builds on and compares with, and any close work it does not cite. Read the sources themselves, not only search results. Save what you found, with the URLs, in `research_notes.md`, and say there what you looked for and could not open.

Phase 2, review. Apply the standard of the papers {{JOURNAL}} accepts, as you established it in phase 1, not that of a top machine-learning conference. A major issue is one that would stop a paper from being accepted at this journal. A request beyond what its accepted papers show is not a major issue: list it apart, as something that would strengthen the paper but is not needed at this journal.

One assumption holds for the whole review. Some experiments of the manuscript are still running: a value printed as "??", or a bold value followed by "??", stands for a result that is not in yet. Assume that every number is in and that the numbers are stable. Neither a missing value nor the question whether a reported number would hold when a run is repeated is a subject of this review. Everything else is, including what the numbers, taken as they are, show and whether that supports each claim.

Write the referee report you would submit to the editor in `report.md`, and give it as your reply as well:

1. Summary of the paper in your own words.
2. Fit to the journal: scope, type of contribution, length and format against its instructions.
3. Contribution and novelty, against the related work you read in phase 1, each paper named.
4. Soundness of the method: the problem setting, the algorithm, the objective, what is assumed of the clients and the server, and what a reader needs to reproduce it.
5. Soundness of the experiments: setup, datasets, metrics, baselines and their fairness, ablations, cost, and for each main claim of the abstract, the introduction and the conclusion, whether the evidence printed supports it.
6. Clarity and presentation: structure, writing, figures, tables, notation, references.
7. Major issues, numbered, each with where it is and what would resolve it.
8. Minor issues.
9. Would strengthen the paper, not needed at this journal.
10. Recommendation (accept, minor revision, major revision, reject) with the reasons that decide it, and the three changes that would most raise the chance of acceptance.

Give the recommendation you would actually send to this journal. Be exact and candid, and leave out praise that decides nothing.
