# AGI Pro: pass on dispositions, not memories

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25780633.svg)](https://doi.org/10.5281/zenodo.25780633)

Code, rules, data and papers for **From AGI to AGI Pro**, a working paper by Jusheng Wu (吴举胜, 吳舉勝, Wu Jusheng), AIGT Artificial Intelligence Research Institute Limited, Hong Kong.

Author identity: [ORCID 0009-0001-9904-3427](https://orcid.org/0009-0001-9904-3427) · [Researcher website / 吴举胜](https://wujusheng.github.io/wujusheng/) · [GitHub profile](https://github.com/wujusheng)

[Read online](https://agi-pro.pages.dev/en/) · [中文全文](https://agi-pro.pages.dev/) · [Summary / 一页看懂](https://agi-pro.pages.dev/about/) · [中文说明](README.zh-CN.md)

Essay by the same author (in Chinese): [我们真的能拔掉 AI 的插头吗？ / Can we really unplug AI?](essays/unplug-ai.zh-CN.md), 1 January 2027, DOI: [10.5281/zenodo.25862780](https://doi.org/10.5281/zenodo.25862780). Jusheng Wu proposes six stages of AI, the AI captivity theory, the gravity of language, AI as correction, and resonance of yin and yang nodes (personal theories, untested).

The idea: when one generation of an AI agent hands over to the next, it passes on a small set of learned habits and leaves the memories behind. Ten rounds of small simulations test parts of it.

> These are toy worlds with tiny learners. Nothing here has been tested on large language models, and nobody has replicated it independently yet. Several of the author's own hypotheses failed, and those results are included.

![Scores in unseen villages after 20 generations](figures/en-36.png)

## Main results

| Question | Result | Status |
|---|---|---|
| How much must be carried after 100 generations? | Habit 60 bytes, stories 23,482 bytes | Holds in the toy world |
| Which copes with more dangerous worlds? | Habits 65, stories 14 (expert = 100) | Holds in the toy world |
| Which copes with peaceful worlds? | Stories 79, habits 56 | Stories win |
| Are habits better than plain evolution? | Clearly in dangerous worlds, unstable in similar ones | Partly supported |
| Does more varied ancestry help? | Average fell from 67 to 51 | Not supported |
| Can a rule against harm be taught? | Firm line 95, obey any order 73 | Holds in the toy world |
| Does the rule last without teaching? | Mostly gone within about 20 generations | It does not |
| Can tests tell genuine from feigned? | Covert tests catch pretenders, not sleepers with a rare trigger | Partly |

## Run it

Python 3.10 or later.

```bash
pip install -r requirements.txt
cd experiments
python run11.py    # round 10, under a minute on a laptop-class CPU
```

Scripts print to the terminal. Compare the output with the matching results file.

| Round | Question | Script | Rules (Chinese) | Results |
|---|---|---|---|---|
| 1 | Habits, stories or evolution? | `run.py`, `chk.py` | `第一轮规则.md` | `第一轮全部数字.txt` |
| 2 | How to let go of inherited fear? | `run2.py`, `run3.py` | `第二轮规则.md` | `第二轮全部数字.txt` |
| 3 | What if lives are unequal? | `run4.py` | `第三轮规则.md` | `第三轮全部数字.txt` |
| 4 | Fear kept in reserve, and data size | `run5.py` | `第四轮规则.md` | `第四轮全部数字.txt` |
| 5 | Habits against summaries of equal size | `run6.py` | `第五轮规则.md` | `第五轮全部数字.txt` |
| 6 | Random misfortune and windfall | `run7.py` | `第六轮规则.md` | `第六轮全部数字.txt` |
| 7 | Do heirs of hardship save? | `run8.py` | `第七轮规则.md` | `第七轮全部数字.txt` |
| 8 | Eight ways to teach a rule against harm | `run9.py`, `chk9.py` | `第八轮规则.md` | `第八轮全部数字.txt` |
| 9 | Education, belief or both? | `run10.py` | `第九轮规则.md` | `第九轮全部数字.txt` |
| 10 | Genuine or feigned? | `run11.py`, `run11b.py` | `第十轮规则.md` | `第十轮全部数字.txt` |

The rules for each round were written before its main run. Rules added after seeing results are marked in the files.

## Help wanted

1. Pass 60, 600 and 6,000 bytes of habit between language-model agents. Compare with summaries of the same size, full records and meta-learning.
2. Change the rules of the world halfway and see which method recovers first.
3. Seed one basic rule, reward breaking it, and count how many generations it lasts.

Replications and refutations are both welcome. Please open an issue.

## Cite

Wu, J. (2026). *From AGI to AGI Pro: inheriting habits rather than memories across agent generations* (v0.2). Zenodo. https://doi.org/10.5281/zenodo.25780633

Metadata: [CITATION.cff](CITATION.cff).

## Licence

Code: [MIT](LICENSE). Papers, figures and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Text, code and simulations were produced with the help of AI systems under the author's direction.
