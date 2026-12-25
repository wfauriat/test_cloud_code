# What Does Uncertainty Mean?

**Fields at the heart of it:** probability, statistics, philosophy\
**Fields it crosses:** physics, information theory, engineering, medicine, weather forecasting

---

## The question in a nutshell

I toss a coin, catch it, and cover it with my hand. What is the probability that it shows heads?

Most people say one half. But wait: the coin has already landed. It *is* heads or it *is* tails. Nothing about it is undecided. If I peek, I might say "certain", while you still say "one half", about the very same coin.

So what is the "one half" about? Is it a fact about the coin? About coins in general? Or about you and what you do not know?

We have excellent rules for *calculating* with probabilities, and nearly everyone accepts them. What the numbers *mean* has been disputed for centuries. This is no idle quarrel. It decides what your doctor, the weather forecaster and the scientist are allowed to say.

## The rules, which everyone shares

The rules fit on a postcard. In modern form they were set out by Andrey Kolmogorov in 1933.

1. List everything that could happen.
2. Give each possibility a number, zero or more.
3. All the numbers together add up to 1.

For a fair die, each face gets 1/6, and "an even number" gets 1/6 + 1/6 + 1/6 = 1/2.

The rules are silent on what the numbers stand for. In that they are like the rules of arithmetic, which will add apples or debts without asking which.

## Two great answers

### Answer 1: how often it happens

For a **frequentist**, probability is a long-run proportion. "One half" means: toss the coin thousands of times, and the share of heads will settle near one half.

This makes probability a feature of the world, something that can be checked. It works beautifully for dice, factory defects and insurance.

But it has a price. Probability now applies only to things that can be repeated. "The probability that it rains here *tomorrow*" is awkward, as there is only one tomorrow. "The probability that this suspect is guilty" makes no sense at all: he is or he isn't.

### Answer 2: how strongly to believe it

For a **Bayesian** (after Thomas Bayes, an eighteenth-century minister), probability measures a degree of belief, or how plausible something is in the light of what one knows. "One half" means: I would find a bet at even odds fair.

Now anything can have a probability: tomorrow's rain, guilt, life on Mars. And the covered coin is no puzzle. You and I have different information, so we rightly give different numbers.

The price is on the other side. Whose belief? If two people start with different opinions, they may reach different conclusions from the same evidence. Bayesians reply that there are strict rules for *changing* one's mind, and that as evidence piles up, people who start apart usually come together.

| | Frequentist | Bayesian |
|---|---|---|
| Probability is | a proportion in the long run | a degree of belief |
| It applies to | repeatable events | anything uncertain |
| A hypothesis is | true or false, no probability | more or less probable |
| Strength | objective, can be checked | answers the question we usually ask |
| Weakness | silent on single cases | needs a starting point |

## Learning from evidence: a medical example

The Bayesian rule for changing one's mind is best seen with people, not formulas.

A disease affects 1 person in 100. A test detects it in 90% of those who have it. But it also gives a false alarm in 9% of healthy people. Your test comes back positive. How worried should you be?

Most people, including many doctors, say "about 90%". Let us count 1,000 people:

```
                      1,000 people
                    /              \
             10 ill                 990 healthy
            /      \               /          \
     9 positive   1 negative   89 positive   901 negative
```

Among the 9 + 89 = 98 people who test positive, only 9 are ill. That is **about 9%**, not 90%.

The test is not useless: it moved you from 1% to 9%. But the illness was rare to start with, and that counts. Two different questions are easily confused:

- If I am ill, how likely is a positive test? (90%)
- If my test is positive, how likely is it that I am ill? (9%)

The confusion is very common, in courts as well as in hospitals.

## The trouble with single cases

Suppose you ask: "What is the probability that *I* will live to be ninety?" An insurer looks at people like you. But which people?

You are a woman of 60, who smokes, runs marathons, lives by the sea, and has a grandmother who reached 101. Among 60-year-old women the figure is one thing. Among smokers it is lower, among runners higher. Among 60-year-old female smoking marathon-runners by the sea, there may be only you.

This is the **reference class problem**. A single case belongs to many groups at once, and each group gives a different number. There may be no such thing as *the* probability. A figure always means "for someone about whom only this much is known".

## Two kinds of not knowing

Engineers use a helpful distinction. Compare two uncertainties:

- **What the next roll of a die will be.** Study the die for a year: you still will not know. This is uncertainty from *variability*. (The technical word is *aleatory*, from the Latin for dice.)
- **Whether the die is loaded.** Here study does help. This is uncertainty from *ignorance* (the technical word is *epistemic*).

The difference has practical value. If a bridge might fail because wind varies, build it stronger. If it might fail because no one has tested the soil, test the soil. Paying for more research cannot remove the first kind, and accepting the second kind as fate is lazy.

The line between them is not always sharp. Is the weather truly variable, or do we just not know enough? That leads to the deepest version of the question.

## Is the uncertainty in us or in the world?

In 1814 the mathematician Laplace imagined an intelligence that knew the position and motion of every particle in the universe, along with all the laws. For it, "nothing would be uncertain, and the future, like the past, would be present to its eyes". This is **determinism**: the state of the world now fixes everything to come. If it is true, all probability is about ignorance. The coin's fate was sealed as it left my thumb.

Two discoveries complicated the picture.

**Chaos.** Even in a perfectly deterministic world, prediction may be hopeless. In some systems, tiny differences in the starting point grow and grow. Suppose an error in a weather forecast doubles every two days. After twenty days it is about a thousand times larger. Knowing the rules exactly is not enough, since one would also have to know the present exactly. So "determined" and "predictable" are not the same thing.

**Quantum physics.** Here chance seems to go all the way down. Prepare two atoms in exactly the same way, and they may behave differently. The theory gives probabilities and says there is nothing further to know. Einstein was not convinced; he suspected that some hidden fact was missing.

In 1964 John Bell found a way to put a version of this to the test. Imagine a cooperative game for two players kept far apart. Each is asked a random question and must answer without knowing what the other was asked. If all answers rest on instructions agreed in advance, it can be shown that in one such game they cannot win more than 75% of the time. Players sharing a pair of quantum particles can win about 85% of the time. Experiments agree with the quantum figure. So the results were not simply written down beforehand in each particle, unless one gives up some very natural assumption, such as that nothing travels faster than light or that the questions were chosen freely.

This does not prove that the world is governed by chance. There are deterministic readings of quantum physics, each with its own strangeness. But the comfortable view that uncertainty is *obviously* only ignorance is no longer available.

## Measuring uncertainty

Can one say *how much* uncertainty there is? In 1948 Claude Shannon found a neat way: count yes-or-no questions.

I think of a square on a chessboard. How many yes/no questions do you need? Halve the board each time: 64, 32, 16, 8, 4, 2, 1. Six questions. The uncertainty is 6 *bits*. With twenty good questions you could pick out one item among more than a million.

If some possibilities are more likely than others, you can do better on average by asking about those first. So uncertainty is greatest when everything is equally likely, and zero when the answer is certain. Shannon called this measure **entropy**. It tells engineers how far a file can be compressed and how much can be sent down a line. A closely related quantity had appeared long before in the physics of heat. That "not knowing" and "heat" share a formula is one of the most striking bridges between two sciences.

## Reading uncertainty in daily life

**"70% chance of rain."** It does not mean that it will rain 70% of the day, or over 70% of the area. It means that of all the days on which such a forecast is made, about 70% should turn out rainy. A forecaster who says 70% and sees a dry day was not wrong. To judge forecasters, look at many forecasts.

**"The risk doubles."** From what? From 1 in a million to 2 in a million, or from 10% to 20%?

**"Between 40 and 46%, with 95% confidence."** A frequentist reading is: the *method* used gives a range containing the true figure 95 times in 100. Nearly everyone hears it as: "I am 95% sure the truth is in this range". That is the Bayesian reading. The two often give similar numbers, but they are different claims.

**"We are not certain."** This can mean "anything goes" or "we know it to within 2%". Always ask *how* uncertain.

## How different fields hear the question

| Field | Its version |
|---|---|
| Statistics | May a hypothesis have a probability? |
| Philosophy | Is probability in the world or in the mind? |
| Physics | Is nature itself undecided before it is measured? |
| Information theory | How much uncertainty is there, in bits? |
| Engineering | Which uncertainty can be reduced, and which must be lived with? |
| Medicine, law | What does a general figure say about this one person? |

## Words worth keeping

- **Frequentism**: probability is a long-run proportion.
- **Bayesianism**: probability is a degree of belief, updated by evidence.
- **Reference class**: the group a single case is compared with.
- **Aleatory / epistemic**: uncertainty from variability / from ignorance.
- **Determinism**: the present state and the laws fix the future.
- **Entropy**: a measure of uncertainty, in yes/no questions.

## What to take away

1. The rules of probability are agreed. Their meaning is not.
2. "How often?" and "how strongly should I believe it?" are different questions, and each has its proper uses.
3. When something is rare, even a good test gives mostly false alarms.
4. Ask whether an uncertainty could be reduced by learning more. It changes what you should do.
5. Physics suggests, without proving, that some uncertainty is not merely ours.

**To think about:** A forecaster says there is a 1% chance of a disaster, and the disaster happens. Was the forecaster wrong? What would you need to know in order to say?
