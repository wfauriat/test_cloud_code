# Acting Before We Know Enough

*What makes a decision a good one, when we cannot know how it will turn out?*

**Fields at the heart of it:** decision theory, engineering\
**Fields it crosses:** statistics, economics, medicine, artificial intelligence, public policy, psychology

---

## The question in a nutshell

The sky is grey. Do you take an umbrella?

You do not know whether it will rain, and you cannot wait to find out: you have to leave now. Whatever you do, you may regret it.

Nearly all decisions that matter are of this kind. A bridge is built before anyone knows the worst storm it will face. A doctor treats before being sure of the diagnosis. You choose a profession, or a partner, without seeing the end of the film. And to wait is also to decide.

So what makes a choice a good one, given that a good choice can turn out badly, and a bad one well?

## Separate the decision from the result

This is the first and most important idea. Look at the four possibilities:

| | It turned out well | It turned out badly |
|---|---|---|
| **Good decision** | deserved success | bad luck |
| **Bad decision** | dumb luck | deserved failure |

Someone who drives home drunk and arrives safely has made a bad decision. Someone who puts on a seat belt and is injured by it in a freak accident made a good one. We judge the decision by *what could be known at the time*, not by what happened next.

This is easy to say and hard to do. After a disaster it always seems that everyone should have seen it coming. And whoever was lucky is taken for wise.

## The basic tool: weigh what may happen

Let us write the umbrella question down.

| | Rain | No rain |
|---|---|---|
| **Take it** | dry, slight nuisance (−1) | slight nuisance (−1) |
| **Leave it** | soaked (−10) | fine (0) |

Suppose the chance of rain is 30%. If you leave the umbrella at home, then on 10 such days you get soaked 3 times: 3 × (−10) = −30, an average of −3 a day. Taking it costs you −1 every day. So take it.

At what chance of rain does it make no difference? When 10 × chance = 1, that is at 10%. So the rule is: take the umbrella when rain is more than 10% likely. Notice that you should take it although it will *probably not rain*. Many people think that a precaution was a waste if the danger did not come about. Look at the table: with a serious harm and a cheap precaution, it is right to be "wrong" most of the time.

This is the principle of **expected value**: weigh each outcome by its probability. With "how good it is for you" in place of money, it becomes the core of modern decision theory.

*Why "for you"?* Because 10,000 euros is not worth the same to everyone. Would you rather have one million for sure, or a coin toss for three million? On average the coin is worth more. But the first million changes your life and the next two much less. It is perfectly sensible to take the sure thing. This is also why insurance is sensible, although on average the customer loses: a fire would ruin you and not the insurer.

## When there are no probabilities

The umbrella is a friendly case. The forecast gives us a figure. But what is the probability that a new technology will upset society? That an ally will break a treaty? It is usual to distinguish:

- **Risk**: we know what may happen and how probable it is. (Dice, insurance.)
- **Uncertainty** in a deeper sense: we know what may happen, not how probable it is.
- **Ignorance**: we do not even know what may happen.

In the second and third case, to calculate with invented figures gives a false sense of security. Here other strategies come into their own. They have one thing in common: they do not depend on being right.

### Strategy 1: be ready for more than one future

A racing car is wonderful on a dry track and hopeless in the snow. A solid family car is best nowhere and usable everywhere. **Robustness** means doing *acceptably* in many possible situations instead of *perfectly* in the one you expect.

Engineers calculate the greatest load on a rope and then use one that holds several times as much. The extra is a **safety factor**, a sort of fee for what one does not know. They also fit two independent brakes, so that if one fails the other holds. It costs money, and in ordinary times it looks like waste.

### Strategy 2: learn before you leap, if it is worth it

Sometimes one can buy information: an examination, a trial run, a second opinion. When does it pay? There is a beautifully simple rule:

> *Information that could not change your decision is worth nothing for that decision.*

If you will take the medicine whatever the test shows, do not do the test. If you are going to marry him anyway, do not ask your friends. The value of finding out lies entirely in the possibility that you will act differently. The rule explains a great deal about unnecessary medical examinations and unnecessary reports.

### Strategy 3: steer

You need not know the whole way if you can correct your course. No one crosses a city by calculating every turn of the steering wheel in advance and then shutting their eyes. You look, correct, look, correct.

```
     act a little ──► see what happens ──► compare with the aim
          ▲                                        │
          └──────────── correct ◄──────────────────┘
```

This is **feedback**, one of the most powerful ideas in all engineering. It corrects errors, *including those that no one foresaw*. The thermostat does not need to know why the room has become cold.

But it has its traps. The first is *delay*. You are in an unfamiliar shower. The water is cold, you turn up the hot. Nothing. You turn it up more. Suddenly it is scalding, so you turn it right down, and soon you are freezing. The water in the pipe takes time. The slower the response, the gentler one must be. Economic policy, whose effects show up only after a year or two, is very much like that shower.

The second trap is that feedback can also *amplify*. A microphone too near the loudspeaker howls. In a bank run each withdrawal frightens others into withdrawing.

### Strategy 4: keep a way back

Prefer what can be undone. Rent before you buy. Try the new timetable in one school. An irreversible step deserves much more thought than one that can be taken back, and small steps teach more than their size would suggest.

## Try something new, or stick to what you know?

You are on holiday for two weeks. On the first evening you find a good restaurant. Do you go back the next day, or try another?

If you always go back, you may never find the marvellous one round the corner. If you always try something new, you eat a good many mediocre dinners and never enjoy what you have found. This is the dilemma of **exploration and exploitation**. It turns up wherever one learns by acting: in testing medicines, in business, in programs that choose which news to show.

There is a complete mathematical theory, with one simple piece of advice: *how much to explore depends on how much time you have left*. On the first evening, explore. On the last, go to your favourite. What you learn on the first day can be used for thirteen more, what you learn on the last for none. This may be why children try everything and grandparents have their habits.

## The bind: easy to change or easy to understand

There are decisions where the timing itself is the trouble. When a technology is new, one could easily steer it, but no one knows what it will lead to. When its effects are plain, everything has been built around it. We can act when we do not know, and we know when we can no longer act. This is the **Collingridge dilemma**. Social media is an obvious example.

One cannot get rid of it, but one can loosen it by the strategies above: small steps, close observation, and no early commitments from which there is no return.

## Preventing what has never happened

"In thirty years we have never had an accident." Is that reassuring?

A little. But suppose that a serious accident is to be expected once in a hundred years. Then the chance of seeing none in thirty years is about 74%. A clean record is just what one would expect *even in a plant that is not safe enough*. Absence of failure is weak evidence of safety. And it has an unpleasant side effect: it makes people careless. Precautions seem superfluous precisely because they work.

Those who study disasters have found something else. Often *no single part had failed*. Each did what it was meant to do, and the *combination* was fatal. The alarm was on, but it had so often been a false alarm. The replacement was trained, but on the old model. So looking for the culprit teaches less than asking: "How did this make sense to those who were there?"

## And we are not calculating machines

All this sounds as though we should sit down with a table before every purchase. We do not have the time, and our minds are not made for it. Herbert Simon observed that sensible people usually do something else: they look until they find something *good enough*, and stop. That is not laziness but a reasonable use of limited time and attention.

We do have typical weaknesses, though, and it helps to know them:

- We fear losses more than we enjoy gains of the same size.
- We judge how probable something is by how easily an example comes to mind. After a report of a plane crash people take the car, which is more dangerous.
- We are too sure of ourselves. When people say they are "99% certain", they are often wrong a good deal more than once in a hundred.

A remedy that costs almost nothing: before an important decision, imagine that it is a year later and the thing has *gone completely wrong*. Now write down why. People find it far easier to explain a failure that "has happened" than to predict one that might.

## A short procedure

1. **What are my real options?** (Including: wait, try on a small scale, do nothing.)
2. **What may happen?** Not only the probable: also the bad and the good surprises.
3. **What can I not live with?** Exclude that first.
4. **Is there something I could find out that would change my mind?** If yes, and it is cheap: find out.
5. **Can I turn back?** If yes, be quick. If no, be slow.
6. **How will I notice that I was wrong?** Decide now what you will look at, and when.

## How different fields hear the question

| Field | Its version |
|---|---|
| Decision theory | How should one weigh outcomes and probabilities? |
| Engineering | How do we build something safe for unknown loads? |
| Control | How do we stay on course in spite of disturbances? |
| Statistics | How much evidence is enough to act? |
| Medicine | Treat now, or examine further? |
| Artificial intelligence | When should a learning system try something new? |
| Public policy | Regulate before or after the damage? |
| Psychology | How do people really decide, and where do they go wrong? |

## Words worth keeping

- **Expected value**: outcomes weighted by their probability.
- **Risk / uncertainty**: known probabilities / unknown ones.
- **Robustness**: doing acceptably in many situations.
- **Value of information**: how much better one decides by finding out first.
- **Feedback**: using the result to correct the next step.
- **Exploration / exploitation**: trying the new / using the known.

## What to take away

1. A good decision can end badly. Judge it by what could be known.
2. Prepare for the serious case even if it is improbable, when the precaution is cheap.
3. If you cannot predict, then steer, keep a reserve, and stay able to turn back.
4. Only information that could change your decision is worth paying for.
5. A long time without accidents does not prove that you are safe.

**To think about:** What is the most important decision you have made on too little knowledge? Knowing only what you knew then, would you make it again?
