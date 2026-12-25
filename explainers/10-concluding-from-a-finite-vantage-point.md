# Concluding from a Finite Vantage Point

*How can we know about the whole when we only ever see a part?*

**Fields at the heart of it:** statistics, philosophy\
**Fields it crosses:** all the empirical sciences, machine learning, psychology, medicine, opinion polling

---

## The question in a nutshell

You are cooking soup. To find out whether it needs salt, you taste one spoonful. You do not drink the pot.

This everyday act contains a whole theory of knowledge. You have seen a small part, and you draw a conclusion about everything. It works, on one condition: that you *stirred* first.

We are always in this position. A doctor has seen some patients and must treat the next one. An astronomer sees from one small planet and speaks about the universe. You have met some Italians. Everything we know of the world comes from a limited number of cases, seen from one particular place, at one particular time, with one particular kind of eyes. Yet we want conclusions that reach further.

Two questions follow. Philosophers ask: *are we entitled to this at all?* Statisticians ask: *how do we do it well, and how wrong might we be?*

## The turkey's mistake

Bertrand Russell told a story about a chicken, often retold with a turkey. Every morning the farmer comes and the turkey is fed. Being a careful thinker, it collects observations: on sunny days and rainy days, on Mondays and Sundays. Finally it concludes: *when the farmer comes, I am fed*. The next day is the day before Christmas.

The turkey did nothing stupid. It reasoned from many cases to a rule, as we all do. This is called **induction**. And here is what David Hume saw in the eighteenth century: *nothing in the past cases guarantees the next one*.

"But induction has always worked!" That is precisely the turkey's argument. To say "relying on the past has worked in the past, so it will go on working" is to use induction to defend induction.

No fully satisfying answer has been found. There are several ways of living with the problem:

- **Accept it.** It is how our minds work, and we could not do otherwise. This was roughly Hume's own reaction.
- **Turn it round.** Karl Popper pointed out that while no number of white swans proves that all swans are white, one black swan refutes it. So science should not try to confirm its theories but to *test them to breaking point*, and keep those that survive.
- **Settle for degrees.** We never get certainty, but evidence can make a conclusion more or less probable. Then the task is to calculate well.

The third way is that of statistics.

## The good news: samples work

Why can one spoonful speak for the pot?

Toss a coin 10 times and you may well get 7 heads. Toss it 10,000 times and 7,000 heads is out of the question: you will be very close to half. As cases accumulate, accidents cancel out. This is the **law of large numbers**, and polls, insurance and casinos all live by it.

How large must the sample be? As a rule of thumb, the typical margin of error for a percentage is one divided by the square root of the number of people asked:

| People asked | Margin of error (about) |
|---|---|
| 100 | ± 10 points |
| 1,000 | ± 3 points |
| 10,000 | ± 1 point |

Two surprises are hidden here.

First, *the size of the whole hardly matters*. A thousand people are about as good for a country of 300 million as for one of 5 million. A spoonful is enough for a small pot and for a cauldron, if it is well stirred.

Second, *precision is expensive*. To be ten times more precise you need a hundred times more people.

## The bad news: the pot may not be stirred

During the Second World War, the statistician Abraham Wald worked on the question of where to add armour to bombers. The planes that came back were riddled with holes, mostly in the wings and body and seldom in the engines. The obvious idea is to reinforce the wings, where the holes are.

```
     holes in returning planes
     wings    ● ● ● ● ● ●
     body     ● ● ● ● ●
     engines  ●
```

The better answer: reinforce the *engines*. These were the planes that *came back*. Planes hit in the engine were not there to be counted.

This is **selection bias**. How cases came to be seen can matter more than how many there are. Once you know the idea, you will find it everywhere:

- "My grandfather smoked and lived to be 95." The grandfathers who died at 55 tell no stories.
- "Successful entrepreneurs dropped out of school." So did many who failed, and no one interviews them.
- "Old buildings were so much better made." The bad ones have been pulled down.
- "Everyone I know votes as I do."

The physicist Arthur Eddington gave the idea its best image. A scientist studies sea life with a net whose holes are two inches wide. He concludes that no sea creature is less than two inches long. A colleague objects: "Your net could not have caught them." The question to put to any set of data is: *what kind of net was this?*

And note that more data does not help. A million fish caught in the same net leave you just as wrong and much more confident.

## Learning too much from too little

There is an opposite danger: taking every detail of what one has seen for a rule.

A student prepares for an exam by learning last year's answers by heart. On last year's paper she gets full marks. On the new one she is lost. She has learned the *examples*, not the *subject*. When a statistical or machine-learning model does this, it is called **overfitting**.

Picture a few points on a graph, which lie more or less along a line:

```
   too simple            about right           too complicated
                                                     _
     .    .                .  /.                .   / \ .
  _____________              /                 / \_/   \/
   .   .                 . / .                . .
   misses the trend     follows the trend     follows every accident
```

The curve on the right fits *what we have seen* perfectly, and does badly on *what we have not*. The remedy is simple and brilliant: hide part of the data, learn from the rest, then test on the hidden part. It is the new exam paper.

This gives a down-to-earth meaning to an old piece of wisdom. Among explanations that fit about equally well, choose the simplest (often called *Ockham's razor*). One reason is that complicated explanations have more ways to fit accidents. Whether nature itself is simple is another question, to which nobody has the answer.

### There is no view from nowhere

Could there be a perfect method of learning, which needs no assumptions at all? No. It can be shown that, averaged over *all imaginable* worlds, no method of learning is better than any other. (The result has the pleasant name of the **no free lunch theorem**.) In a world where the past is a systematically misleading guide, the turkey who always expects the opposite would do best.

So every conclusion that goes beyond the evidence rests on some assumption about what the world is like: that it is fairly regular, that similar things behave similarly. A good investigator does not claim to have no assumptions. She knows what they are.

## The same evidence, several stories

You come home. The window is broken and the vase is on the floor. A burglar? The neighbour's ball? The cat, and a storm last week? The evidence fits them all.

This is **underdetermination**: what we observe never quite forces one explanation on us. It also works in reverse. When a prediction fails, we know that *something* in our set of assumptions is wrong, but not what. In the nineteenth century the planet Uranus did not follow its calculated path. Was Newton wrong? Astronomers supposed instead that there was an unknown planet, and Neptune was found. Then Mercury also strayed. They tried the same trick again and searched for a planet "Vulcan". It does not exist. This time Newton's theory really did need replacing. No rule could have told them in advance which case was which.

## Measuring what cannot be seen

Some things escape us not because they are far away but because they cannot be seen at all: intelligence, trust, anxiety. We only see signs of them: answers, behaviour, a trembling hand.

How do you know that a questionnaire on anxiety measures anxiety, and not honesty, or the mood of the day? One checks whether several different measures agree, and whether they relate to other things as they should (does the score rise before an exam?). It is like locating a hidden object from several shadows. And still one may ask whether there is *one* thing behind the shadows, or several.

## We do it with our own eyes

You might think that at least ordinary seeing is direct. But the image at the back of the eye is flat, blurred at the edges, and interrupted by a blind spot. The rich and stable world you experience is the brain's **best guess** about what causes these signals. In other words, each glance is a small conclusion from limited evidence. Optical illusions are cases in which the usual assumptions fail.

So even perception is a finite vantage point. We never step out of ours. We can only compare, move around, and correct.

## The way out: more than one vantage point

If each of us stands in one spot, the natural remedy is to have many people in different spots, who talk to one another.

Most of what you know you have not checked: that the Earth orbits the Sun, that you were born on a certain day, that Antarctica exists. You trust others, who trust others. This is not a weakness of knowledge but its normal form. **Knowledge is a shared achievement.** On an influential view, science is reliable not because scientists are unusually impartial people (they are not) but because it is organised so that others have a reason to find their mistakes.

This works only if the vantage points really do differ. A thousand people who all read the same source are one spoonful, not a thousand.

## A checklist for everyday use

When you meet a general claim, ask:

1. **How many cases?** Ten, or ten thousand?
2. **How were they found?** Who or what could never have appeared?
3. **Was the claim tested on *new* cases**, or only on those that suggested it?
4. **What else would fit** the same facts?
5. **What would count against it?** If nothing could, be suspicious.
6. **Does tomorrow resemble yesterday** in the way that matters here?

## How different fields hear the question

| Field | Its version |
|---|---|
| Philosophy | Can reasoning from past to future be justified? |
| Statistics | How far can this sample be trusted? |
| Machine learning | Will it work on cases it has never seen? |
| Physics, astronomy | What does our position prevent us from seeing? |
| Psychology | How do we measure what cannot be observed? How does the brain guess? |
| Medicine | Do results for these patients hold for mine? |
| Sociology of science | How does a community correct its members? |

## Words worth keeping

- **Induction**: reasoning from observed cases to unobserved ones.
- **Law of large numbers**: averages settle down as cases accumulate.
- **Selection bias**: the way cases were found distorts what they show.
- **Overfitting**: learning the accidents of the examples and not the rule.
- **Underdetermination**: several explanations fit the same evidence.
- **Falsification**: testing a theory by trying to refute it.

## What to take away

1. All general knowledge goes beyond the evidence. There is no proof that it may.
2. A small sample, well stirred, beats a huge one that is not.
3. First question for any data: *how did it get here?*
4. Fitting the past perfectly is a warning sign, not a triumph.
5. We cannot leave our vantage point, but we can compare it with others.

**To think about:** What is the net through which *you* get your picture of the world? What size of fish slips through it?
