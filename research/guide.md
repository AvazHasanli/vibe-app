# Research guide

**Main research question.** How do dating apps differ in the way they select and rank the profiles each person sees?

For each method, trace the path from the candidate pool to the ordered list of recommendations. Then ask “What counts as success at each step?” as an evaluation question. A method evaluated on replies can tell us something different from one evaluated on mutual likes.

| Stage | Question to investigate | Detail to extract |
| --- | --- | --- |
| Eligibility | Who could appear in this person's candidate pool? | Hard constraints, preferences and whether each applies in one or both directions. |
| Ranking | Among eligible candidates, who appears first? | Available inputs, scoring target, comparison method and the signals the system could actually observe. |
| Reciprocal interest | How does the method account for both people? | Which direction each prediction describes, how the predictions are combined, and what happens when they disagree. |
| Visibility | Who repeatedly gets shown, and who gets few opportunities? | Exposure per eligible person, rank position, and how past exposure affects the training data. |
| Interaction | What changes after a like or a match? | Who can initiate contact, the reply window, and the denominator used for a reply rate. |
| Outcomes and incentives | What counts as success, for whom and over what period? | Likes per impression, mutual matches per introduction, replies per match, reported dates or relationship outcomes. Record missing follow-up and alternative explanations for churn. |

## How to build the comparison

1. Search Google Scholar, ACM Digital Library and publisher indexes for terms such as `"reciprocal recommender" "online dating"`, `"dating" recommendation exposure fairness`, and `online dating predicting attraction`. Record the database, query, date and reasons for including or excluding a source in the log. Follow references and papers that cite the most relevant studies.
2. For each empirical paper, record the country, recruitment or dataset, period, unit of observation, baseline, prediction target and reported metric. If a study starts with people who already matched, it leaves unanswered questions about who got shown to whom.
3. For each app, locate a dated help or engineering page for the feature. Record its exact wording and scope. A visible messaging rule can support a claim about initiating a conversation. Exact ranking weights require separate evidence. Record “undisclosed” where appropriate.
4. Follow each reel or interview claim back to a paper, product page or filing. Record whether the evidence came from a caption, actual playback or a transcript. For popularity claims, identify the app, market, time range and metric. Share price, paying users and active users answer different questions.
5. Compare like with like. For example, 30 replies from 100 matches and 30 replies from 1,000 impressions describe different rates even if they came from the same interaction history. For observational results, record a plausible alternative explanation.

**Optional AI demonstration.** Design a fictional candidate pool small enough to inspect by hand. Define eligibility and two directional preference scores. Predict how the ranking will change before computing it. Publish the inputs, scoring rule and resulting order together, then identify an outcome the scores cannot measure. Label any invented rule as an illustration.

Use [the evidence register](evidence.md) for claims and [the log](log.md) for decisions. A reader should be able to open the source and find the passage or table supporting each finding.
