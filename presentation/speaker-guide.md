# How Dating Apps Decide Who You See
## Speaker guide for the comparative study

**Use the PowerPoint on screen and this guide beside you.** Only the quoted passages are meant to be spoken. Each slide has a delivery cue, an elapsed-time target and a page in the Overleaf report. The targets allow about eight minutes including pauses. Use your own phrasing as soon as you can explain the example from memory.

**The question to keep in view.** How do dating apps select and order the people each viewer gets to see? “What counts as success?” comes later, when you evaluate a recommendation. Lead with the decision about who appears.

### Where to find each part in Overleaf

- **Page 1 · Research question.** Open with the two-app puzzle on slides 1–2.
- **Page 2 · Method and evidence.** Use slide 3 to explain how a product disclosure, a research paper and a fictional example support different claims.
- **Page 3 · Reciprocal prediction.** Use slides 6 and 8 for the model and the distinction between prediction and causal effect.
- **Page 4 · Five app cases.** Use slides 4–5 for the comparison. Return here if someone asks which company disclosed a feature.
- **Page 5 · Worked ranking reversal.** Use slides 7 and 9 for the arithmetic. Slide 8 deliberately steps away from the example. Resume with the same candidate B on slide 9.
- **Page 6 · Interaction data.** Use slides 10, 11 and 13 for missing feedback, unequal visibility and behavioral studies.
- **Page 7 · Evaluation.** Use slides 12 and 14 for denominators, follow-up and retention.
- **Page 8 · Interpretation and fieldwork.** Use slides 15 and 17 for planned interviews and your conclusion.
- **Page 9 · References.** Show slide 16 briefly. Use page 9 when someone asks for the original paper.

**Timing checkpoints.** Reach the ranking chart around 2:55, finish the return-exposure example by 4:40, and reach the closing slide around 7:30. Keep the report PDF open at page 5 for questions. In an online talk, share the slideshow window so your notes stay on your own screen.

<!-- page -->
## Opening the question

### 01 · How Dating Apps Decide Who You See
**0:00–0:25 · Report p. 1.** Look up for the opening question. Give the audience a moment to imagine the two screens.

> Imagine opening two dating apps on the same evening. You enter the same age range and distance, but each app shows you a different person first. Where did those lists start to differ? I chose this question because the first profile we see has already been selected before either person has made a choice.

### 02 · Where can two feeds diverge?
**0:25–0:50 · Report pp. 1, 3.** Move down the slide from eligibility to ranking to exposure. Use one candidate throughout.

> Suppose someone lives just outside my distance preference. A strict filter could remove them. A softer preference could put them further down the list. And even if they are fifth, I might close the app after four profiles. Those are three different explanations for the same experience. I never saw that person.

### 03 · What kind of evidence do we have?
**0:50–1:15 · Report p. 2.** Introduce the review method here. Save the papers’ names for the slides where they matter.

> I use three kinds of evidence. Company documents tell us how a company describes its features. Published studies tell us what researchers measured in a particular setting. A small example with invented numbers lets us change one decision at a time. I’ll start with what the five companies actually disclose.

<!-- page -->
## Comparing the apps and introducing the AI

### 04 · Tinder and OkCupid expose different inputs
**1:15–1:45 · Report p. 4.** Point first to activity and likes, then to Match Questions. Pause after “80 percent.”

> Tinder says that activity, proximity and likes help inform recommendations. OkCupid also has information people deliberately give it through Match Questions. If you see an 80 percent match, what exactly is 80 percent? To interpret that as a chance of having a good date, we would need data linking the displayed score to actual dates and their outcomes.

### 05 · A recommendation, a message, a card
**1:45–2:15 · Report p. 4.** Give each service one sentence. The audience needs to remember which decision each feature describes.

> Hinge’s Most Compatible feature makes a claim about whom it recommends. Bumble’s conversation rules tell us what can happen after two people match. Badoo’s Encounters gives someone a chance to react to a profile. Seeing a card or knowing who can message first still leaves a question open. How did that particular profile reach the top?

### 06 · One introduction has two decision makers
**2:15–2:55 · Report p. 3.** Point left for the first like, right for the return like. Read “a times b” aloud. Introduce RECON here.

> The RECON paper explains why recommending people has two sides. Say I see Alex. First, what is the chance that I like Alex? Call that a. Given my like and a chance to see me, what is the chance that Alex likes me back? Call that b. If Alex always gets that chance, multiplying a by b gives the chance of a mutual like in this example. Now let’s use the rule to rank three people.

<!-- page -->
## Walking the audience through the reversal

### 07 · Changing the objective changes the order
**2:55–3:40 · Report p. 5.** This is the central visual. Point to A’s first-like bar, then to B’s mutual-like bar. Work one multiplication aloud. Leave the other two on screen.

> A, B and C are fictional. A has the tallest first-like bar at 90 percent. So if the aim is to predict my next like, A comes first. Now look at B. My chance of liking B is 70 percent, and B’s chance of returning that like after seeing me is 65 percent. Multiply them and you get 45.5 percent. That beats C at 40 percent and A at 18 percent. The pool stayed exactly the same. Changing the question moved A from first to last.

### 08 · Would the match have happened anyway?
**3:40–4:05 · Report p. 3.** Gesture to the two questions. Give the audience an everyday example of the alternative outcome.

> There’s another question hiding here. Suppose two people would have found each other tomorrow anyway. A system could correctly predict their match while adding very little by showing them today. Yang and colleagues study that distinction. One question asks how likely an interaction is. The other asks how much showing the pair changes that likelihood.

### 09 · What if the other person never sees you?
**4:05–4:40 · Report pp. 3, 5.** Return to B from slide 7. Point to the one input that changes between the two boxes.

> B won a moment ago. Now imagine B only gets to see me after half of my first likes. Everything about our interest stays the same. B’s mutual-like score is cut in half, from 45.5 percent to 22.75 percent. C still scores 40 percent, so C comes first. That difference came entirely from the opportunity to respond. Think about what this means when an app records silence.

<!-- page -->
## Interpreting what the app can observe

### 10 · Silence has several explanations
**4:40–5:05 · Report p. 6.** Read the three labels with a short pause between them. Explain why the distinction matters to a model learning from behavior.

> Imagine the training data show no like for a pair. Perhaps the person was outside the eligible pool. Perhaps the card was too far down to be seen. Or perhaps the viewer saw it and moved on. If a model treats all three as rejection, it can learn who used to get shown while appearing to learn who was liked.

### 11 · The average can hide who gets seen
**5:05–5:30 · Report p. 6.** Point to the two medians. “Median” means the middle after sorting the counts.

> Ten people share a hundred impressions. If each receives ten, the average is ten. Give one person ninety-one impressions and each of the other nine just one. The average is still ten. But now the person in the middle received one impression. That is why I would want to see the distribution before judging who got an opportunity.

### 12 · Which denominator answers the question?
**5:30–6:05 · Report p. 7.** Follow the same cohort down the slide. Slow down on “per match” and “per impression.”

> This fictional week starts with a thousand impressions. They lead to 150 first likes, 60 matches, and 24 replies within seven days of matching. If I ask how often a match led to a reply, I divide 24 by 60 and get 40 percent. If I ask how often an impression led to a reply, I divide 24 by a thousand and get 2.4 percent. Same people, same week, different question.

<!-- page -->
## From observable behavior to the conclusion

### 13 · What two empirical studies actually measure
**6:05–6:30 · Report p. 6.** Name the setting before giving the finding. This tells your audience why the two papers answer different questions.

> Bruch and Newman studied who messaged whom in four US cities. Joel and colleagues studied attraction after real speed dates. Predicting one specific person’s attraction to another proved difficult. Messaging and chemistry are both worth studying, but following a message through a network tells us little about what those two people felt when they met.

### 14 · Can retention reveal the ranking objective?
**6:30–6:55 · Report p. 7.** Treat the commercial incentive as a question. Use two explanations for the identical observable event.

> Suppose someone stops opening the app. They might have met a partner, or they might have had a discouraging experience. The app sees the same inactivity in both cases. To test whether a ranking policy prioritizes engagement at the expense of good introductions, I would need evidence about the policy and follow-up on what happened to the people affected.

### 15 · What routine users can add
**6:55–7:20 · Report p. 8.** Use future tense for the planned interviews in this edition. Share a real quotation only if you later obtain permission and update the evidence.

> In the next stage I want to ask routine users about one recent session. What settings did they choose? What did the app show or say? What made them think it recommended that person? The first two answers describe observations. The third gives an interpretation I can compare with the documentation.

### 16 · Selected sources
**7:20–7:30 · Report p. 9.** Show the sources briefly. One pointer is enough.

> RECON is a good starting point for reciprocal recommendation. The full references and the product sources are in the report.

### 17 · Who you see depends on three decisions
**7:30–8:00 · Report pp. 5, 8.** Look away from the slide for the final sentence. Pause before inviting questions.

> Remember the three profiles. A won when we predicted my first like. B won when we considered interest on both sides. C won when B had fewer chances to see me. So when an app says someone is a good recommendation, I now ask three questions. Who was eligible? What outcome was predicted? And did both people get a chance to act? Thank you. I’m happy to take questions.

<!-- page -->
## The numbers behind slides 6–12

**The three inputs.** A first-like probability starts after the viewer sees a profile. A return-exposure probability starts after that first like. A return-like probability starts after the first like and the return impression. Multiplying these conditional probabilities follows the order in which the events must happen. The example does not assume the two people’s tastes are independent.

| Candidate | Chance of first like | Chance of return like if seen | Mutual-like chance with full return exposure |
|---|---:|---:|---:|
| A | 90% | 20% | 0.90 × 0.20 = 18% |
| B | 70% | 65% | 0.70 × 0.65 = 45.5% |
| C | 50% | 80% | 0.50 × 0.80 = 40% |

**Two ways the ranking can change.** On slide 9, B’s chance of being seen falls to 50%. The new score is 0.70 × 0.50 × 0.65 = 22.75%. Report page 5 gives a different sensitivity check. Keep exposure certain and vary B’s return interest. B needs more than 0.40 ÷ 0.70, roughly 57.1%, to beat C. Exactly at the threshold they tie. These are two separate changes to the original example.

**The two 40% rates on slide 12.** Sixty matches divided by 150 first likes gives 40% of first likes becoming mutual. Twenty-four replies divided by 60 matches gives 40% of matches yielding a reply. The numerical equality is a coincidence. Across the full chain, 0.15 × 0.40 × 0.40 = 0.024, or 2.4% of impressions. All counts are illustrative.

**The condition behind “seven days.”** Give every match seven days of follow-up. A Sunday match needs observation into the following week. Otherwise a late match has less opportunity to produce a reply.

## Questions you may get

**Where exactly is the AI?** A recommender can learn from interaction data to estimate preferences or order eligible candidates. A reciprocal model considers the direction from viewer to candidate and from candidate to viewer. The multiplication on slide 6 combines estimates. It illustrates the ranking decision. Learning the estimates from data is a separate task. See report p. 3.

**Did you implement or test a dating app’s algorithm?** This edition reviewed public disclosures and published work and calculated a synthetic example. The CRRS code release was inspected. Its training experiments were not rerun. No production code, private accounts or live recommendation logs were examined. See pp. 2–3.

**Which app has the best algorithm?** The available evidence cannot rank the five by quality. A credible comparison would need a shared outcome, comparable users and candidate pools, a follow-up period and a way to account for differences in exposure. See pp. 4 and 7.

<!-- page -->
## Questions and rehearsal

**Does Tinder still use Elo?** Tinder’s public explanation describes moving away from its earlier Elo approach. A historical rating helps explain one family of methods. Exact current weights were unavailable in this review. See report p. 4.

**Is reciprocal ranking the same as stable matching?** A reciprocal recommender orders candidates for a viewer. Stable matching seeks an assignment in which no pair would both prefer each other to their assigned partners. A ranked feed can operate without ever assigning partners. See p. 3.

**Does the mental-health study show that ranking causes distress?** The Australian survey included 437 respondents, 129 of whom reported current swipe-app use. It found associations with distress and depression. The survey design cannot establish which came first or which ranking system a person experienced. Mention this example if asked how you checked a reel against a paper. See p. 2.

**What was your contribution?** You can describe choosing the research question and global scope, collecting the initial sources, and deciding which comparisons mattered to you. The public reference edition is AI-assisted. Describe your reading and interviews to the extent you have actually completed them.

**Why talk to users if they cannot see the algorithm?** Users can describe settings, feature wording and the sequence of events they observed. Their interpretation may suggest a hypothesis to check against documentation. A few interviews cannot identify hidden weights or establish how common an experience is. See p. 8.

### Rehearse in three passes

1. **Explain page 5 without the script.** Draw A, B and C on paper. Explain why each can come first, and say exactly what changed on each occasion. If you can do that, you can recover the middle of the talk even if you forget a line.
2. **Time the actual PowerPoint.** Start the slideshow and speak at your normal pace. Pause while pointing at bars or percentages. If you run long, shorten the introductions to papers on slides 3 and 13 and use one sentence on slide 16.
3. **Practice answering one skeptical question.** Ask someone to challenge the 80% match label or the retention claim. Answer once in plain language and once with the relevant source or calculation.

**If you get only five minutes.** Give about 45 seconds to slides 1–3, 40 seconds to slides 4–5, 100 seconds to slides 6–9, 55 seconds to slides 10–12, and 60 seconds to slides 13–17. Use one sentence each for slides 8, 13, 14 and 15, and point briefly to the references. Preserve the arithmetic on slide 7 and the change in exposure on slide 9.

**If you have ten minutes.** Use the extra time to show the threshold for B on report page 5 and unpack the two 40% rates on page 7. Those examples deepen the answer to the research question. Leave the remaining time for discussion.
