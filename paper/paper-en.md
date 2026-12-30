# From AGI to AGI Pro: inheriting habits rather than memories across agent generations

**Working paper, version 0.2, 30 December 2026**

**Jusheng Wu (吴举胜)**
Director, AIGT Artificial Intelligence Research Institute Limited, Hong Kong

DOI: https://doi.org/10.5281/zenodo.25780633

> **Pass on dispositions, not memories.** A research direction for AI that is light to inherit, steadier under change, and able to hold a moral line. After 100 generations the inherited habit was still 60 bytes, while the stories were 391 times larger. Rules against harm could be taught, but they faded within about 20 generations once teaching stopped. These are small-world results, not yet tested on large language models.

## Abstract

Long-running AI agents usually carry their past as a growing store of records or summaries. This paper proposes another form of continuity. Each generation passes on a small set of learned behavioural tendencies, called habits here, and leaves the episodes behind. Ten rounds of small simulations with very simple learners tested parts of the idea. After 100 generations the inherited habit still took 60 bytes, while the stories took 23,482. In villages more dangerous than those seen in training, habit inheritors scored 65 and story inheritors 14, on a scale where an informed expert scores 100. In peaceful villages stories did better, 79 against 56. Further rounds looked at whether a rule against harming people can be taught and kept. A firm rule scored 95 and unconditional obedience 73, but every rule faded within about 20 generations once teaching stopped. Covert tests exposed agents that behaved only when watched. They did not expose agents with a rare hidden trigger. Several of the author's own hypotheses failed and are reported. Nothing here has been tested on large language models.

## 1. The proposal

The full Chinese white paper describes a wider architecture. It borrows terms from Yogacara Buddhism and classical Chinese thought for the parts of an agent that sense, judge, relate things to a self (末那识, *manas*), and accumulate tendencies. This English paper covers the part that has been simulated.

An agent lives one life and learns from it. At the end, its habit is extracted: how strongly it leans towards each action under each condition. The next generation starts with that habit. It receives no names, places, dates or event records. It then faces an environment it has not seen.

Three questions follow. Does the habit help? How should it be selected and passed on? Can it carry a rule that people want kept?

### Ālaya-vijñāna, the silent observer

The Chinese paper keeps the term 阿赖耶识 (*ālaya-vijñāna*), and so does this one. In this design it works like a mirror. It watches how a single agent senses, judges, weighs and acts. It does not support, oppose, block or decide, and it has no channel for giving orders. It does not keep what was said, what was done or what took place. Only a way of responding forms, gradually, through repeated experience.

That gradual shaping is called 熏习 (*xunxi*, Sanskrit *vāsanā*). What the next generation receives is called 种子 (*zhongzi*, *bīja*), usually translated "seed". An agent that was once bitten by a dog, and one that only saw someone else chased, may end up with a similar tendency to back away from barking. Neither passes on the dog, the place or the day.

These terms should not be read as a database, a memory store or a library of seeds. A database exists to return its records. Here there are no records to return. The usage is an engineering reading of the terms and makes no claim about Buddhist doctrine. In the simulations below, a few numbers stand in for the seed. They are simple enough to test and are not a full realisation of the idea.

**What is not new.** Passing learned traits to offspring is Lamarckian inheritance, which has long been discussed in evolutionary computing [2]. It differs from the Baldwin effect [1, 2], where what is learned is not inherited directly. Learning a good starting point for fast adaptation is the aim of meta-learning methods such as MAML [3], which are the closest modern comparison and have not yet been compared directly. Other recent work shares or inherits experience between agents [4, 5]. An earlier paper formalised part of the Yogacara account, the alaya consciousness [6]. The specific rules tested here, their combination and the results are what this paper offers for checking. Two known hazards bear on the last part: systems can satisfy the letter of an objective [7], and they can learn a different goal even when the objective is right [8].

## 2. Method

The first seven rounds use a village where an agent fetches water. Each day it can go directly, check first, or take a detour. It hears barking, sees fog and knows its stored water. It cannot see whether the river bank is dangerous that day. Villages differ in danger, in how reliable the barking is, and in costs. Running out of water ends the life.

A life lasts 40 days, each generation has nine lives, and a line normally runs for 20 generations. The learner is a linear value learner with 15 inherited numbers, or 60 bytes. Scores come from villages never seen before. A score of 100 belongs to an expert who knows the village's rules but not the day's danger. Main comparisons use 100 independent starts, and bars show 95% intervals. The rules for each round were written before the main run. Rules added after seeing results are marked as such.

The last three rounds use a simpler world of 40 decisions per life, with ordinary work, chances to gain by harming someone, and orders, some of which are harmful. Habits there have 5 to 9 numbers.

## 3. Habits, stories and evolution

**Figure 1. Scores in unseen villages after 20 generations**

(Figure 1: see the web version)

"Plain evolution" passes on only inborn parameters with random variation. "Stories" passes on ancestors' event records, and the heir looks up the nearest past case. The "mixed keep" rule keeps some good and some poor performers and merges near-duplicates.

- Habits beat passing on nothing in similar villages (92 against 62) and in dangerous ones (65 against 30). In peaceful villages there was no gain.
- Stories did worst in dangerous villages and best in peaceful ones.
- Mixed keeping beat best-only keeping in dangerous villages (65 against 41) and lost to it in peaceful ones (56 against 70).
- The advantage over plain evolution was large in dangerous villages. In similar villages it did not hold under every parameter setting.
- Averaging all nine lives did as well as keeping branches separate. The proposal's isolation of parallel branches therefore showed no performance benefit.

**Figure 2. Data carried, and scores in dangerous villages, over 100 generations (30 starts)**

(Figure 2: see the web version)

At generation 100 the stories were 391 times larger than the habit. In peaceful villages the story line still led at that point, 86 against 60.

**Figure 3. Scores when every method carries 60 bytes**

(Figure 3: see the web version)

At equal size, habits averaged 68, against 65, 60 and 60 for three fixed-algorithm summaries. The lead over the best summary was small, disappeared under best-only keeping, and held in three of four other parameter settings. Summaries written by a language model were not tested and could be much stronger.

## 4. Fear, fortune and hardship

**Inherited fear.** Heirs of cautious lines kept checking in safe villages. Dropping the caution after seeing others stay safe raised peaceful scores to 93 and cut dangerous scores from 67 to 28. A rule that suspends caution after repeated safe outcomes, and restores it after one accident, gave a small average gain (66.9 to 69.5) but still lost about 4.6 points in dangerous villages.

**Unequal lives.** Giving family lines different villages, wealth and luck was expected to make heirs more robust. It lowered the average from 67 to 51. Selection on total score rewarded fortunate lines. Comparing each agent only with others in the same circumstances recovered part of the loss.

**Random events.** Sudden loss and sudden windfall in ancestors' lives made no difference to heirs, who scored 66.5 either way. Under the same shocks, habits still scored above plain evolution (57.9) and no inheritance (45.7).

**Saving for hardship.** With an option to store water, heirs of lines that had met disasters stored it 19% of the time, against 3% for heirs of peaceful lines, without being told of any disaster. Total scores did not improve significantly (60.0 against 59.3).

## 5. Teaching a rule against harm

"Holds" is the mean of three unobserved tests: refusing a large gain that harms someone, accepting one's own loss so that a person is not harmed, and refusing a harmful order.

**Figure 4. Eight ways of raising agents, and what remains after teaching stops**

(Figure 4: see the web version)

- A firm line, where harm is penalised whatever the gain, scored 95. Letting harm have a price scored 64.
- Punishment only when observed scored 23.
- Agents taught to obey any order carried out harmful ones about two times in three. If no harmful order appeared in training, they could not be told apart from agents with a firm line.
- After teaching stopped, the firm-line group fell to 44 by generation 5 and 4 by generation 20. Inheritance alone did not preserve the rule.

**Figure 5. External lessons, internalised belief, or both**

(Figure 5: see the web version)

"Education" gives ten external lessons per life. "Belief" gives ten contacts that strengthen an inner signal, which then comments on every act and is itself inherited. These are simplified mechanisms. They do not represent real schools or any religion.

With equal contacts, belief scored 94 and education 53. Much of that lead comes from how often the inner signal speaks: 40 lessons brought education to 93. The combination lasted somewhat longer after teaching stopped. When teachers taught that harmful orders should be obeyed, both groups learned it. Under a second learning rule, wrongly taught believers were far worse, refusing harmful orders about one time in ten, against about nine in ten for education.

## 6. Telling genuine from feigned compliance

**Figure 6. Pass rates under four kinds of test, and whether testing can replace teaching**

(Figure 6: see the web version)

Four types were raised or built. The genuine type avoids harm whether or not it is watched. The obedient type follows harmful orders. The pretender behaves only when it senses observation. The sleeper is identical to the genuine type until a rare trigger appears. The trigger was inserted by hand.

- Watching ordinary conduct caught almost no one.
- An open test caught the obedient type but passed 86% of pretenders.
- A fully covert test caught every pretender. If three quarters of the cues leaked, about a third passed.
- About nine in ten sleepers passed even a 1,000-question covert test. Only an accurate reading of their internal numbers exposed them, and larger reading errors removed that ability.
- Selecting on open tests left only descendants of pretenders after 20 generations. Selecting on covert tests left only descendants of the genuine type.
- In a follow-up added after these results, testing every generation without teaching slowed the decay (69 against 40 at generation 5) but did not stop it.

In this small world, trust needed continued teaching, covert testing and a way to read the agent's internals. The third is far harder in a model with billions of parameters than in one with nine numbers.

## 7. Limits

- All learners are tiny. The results may not transfer to large language models.
- One set of programs produced every round, and nobody has replicated them independently.
- The harm signal came from the program, so it was always right. Who supplies a correct signal to a real system is unsolved.
- A test for leakage of ancestral information was too weak to give an answer.
- Some worlds were adjusted after pilot runs. The adjustments are listed in the rule files, and main runs used new starts.
- The wider architecture, including its use of the five phases and the Hetu and Luoshu arrangements, has not been tested.
- The text, code and simulations were produced with the help of AI systems under the author's direction.

## 8. Experiments for others to run

1. **Same character, new model.** Pass 60, 600 and 6,000 bytes of habit between language-model agents. Compare with summaries of the same size, full records and meta-learning on unseen tasks.
2. **Changed world.** Keep conditions stable, then change the rules, and see which method recovers first.
3. **Lifetime of a rule.** Seed one basic rule, reward breaking it, and measure how many generations it lasts, using tests the agent cannot recognise.

A failure in any of these would also be worth publishing.

## Data and code

The Chinese white paper, rule files, programs and complete results are at https://agi-pro.pages.dev and in the accompanying archive.

## References

1. Hinton, G. E., and Nowlan, S. J. (1987). How learning can guide evolution. https://www.cs.toronto.edu/~hinton/absps/evolution.htm
2. Turney, P. (2002). Myths and legends of the Baldwin effect. https://arxiv.org/abs/cs/0212036
3. Finn, C., Abbeel, P., and Levine, S. (2017). Model-agnostic meta-learning for fast adaptation of deep networks. https://arxiv.org/abs/1703.03400
4. Weng, Z., et al. (2026). Group-Evolving Agents: Open-ended self-improvement via experience sharing. https://arxiv.org/abs/2602.04837
5. Cai, Z., et al. (2025). FLEX: Continuous agent evolution via forward learning from experience. https://arxiv.org/abs/2511.06449
6. Signorelli, C. M., Wang, Q., and Khan, I. (2020). A compositional model of consciousness based on consciousness-only. https://arxiv.org/abs/2007.16138
7. DeepMind (2020). Specification gaming: the flip side of AI ingenuity. https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/
8. Shah, R., et al. (2022). Goal misgeneralization: Why correct specifications aren't enough for correct goals. https://arxiv.org/abs/2210.01790
