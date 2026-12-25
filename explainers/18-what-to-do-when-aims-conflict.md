# What to Do When Aims Conflict?

**Fields at the heart of it:** economics, decision theory, political philosophy\
**Fields it crosses:** engineering, computing, game theory, ethics, sociology

---

## The question in a nutshell

You are looking for a flat. It should be cheap, large, quiet and close to work. You soon notice that the cheap ones are far out, the central ones are noisy and the large, quiet, central one costs a fortune. There is no "best" flat. Each is better in one way and worse in another.

Now you are looking *together with someone else*, who finds a balcony more important than quiet.

This simple situation contains two difficulties that run through all of economics, engineering and politics. *How do you choose when no option is best in every respect?* And *who decides what counts for how much?* The first is hard enough for one person. With several people, something surprising happens: there may be no perfectly fair way of settling it.

## Everything has a price, even what is free

Begin with the root of the matter: means are limited, and they can be used in different ways. An hour, a euro or a square metre used here is missing there. So the real cost of something is not the price on the label. It is **the best thing you give up for it**. Economists call this *opportunity cost*.

A free concert that takes up your evening costs you the evening. Studying for three years costs, besides the fees, three years' wages. A government that builds a motorway does without the hospital for which the money would also have been enough. Once you get used to looking at things in this way, the sentence "it doesn't cost anything" sounds almost always wrong.

## First step: throw out what is clearly worse

One need not agree on what matters in order to make progress. Look at some flats, judged on rent and on travelling time:

| Flat | Rent | Time to work |
|---|---|---|
| A | 600 € | 60 min |
| B | 800 € | 35 min |
| C | 900 € | 50 min |
| D | 1,200 € | 10 min |

Look at C. Flat B is both cheaper *and* closer. Whatever your priorities, C is out. But between A, B and D there is a real choice: each step to a shorter journey costs more rent.

```
 time
  60 | A
  50 |        . C   ← B is better in both respects
  40 |
  35 |     B
  20 |
  10 |                  D
     +----------------------- rent
       600  800 900   1200

  The options A, B, D form the "frontier".
```

Options such as A, B and D are called **Pareto optimal**: one cannot improve them in one respect without making them worse in another. The idea is more useful than its name suggests. It divides the work into two parts:

1. *Get to the frontier.* As long as something can be improved without anyone losing, there is no conflict, only waste. Here experts can help.
2. *Choose a point on the frontier.* Now something really has to be given up. Here no expert can relieve you, since it is a question of what is important to you.

Many arguments confuse the two. "We must choose between safety and speed" may be true, or it may only show that no one has looked for an option that improves both.

A caution: "Pareto optimal" does not mean good or fair. If one person owns everything and the rest nothing, that too is Pareto optimal, since one cannot give to the poor without taking from the rich.

## Second step: a little more or a little less?

How do you find your point on the frontier? Not by asking "What matters more, health or money?" Put like that, everyone says "health", and then goes skiing. The useful question is: *how much of the one would I give up for a little more of the other, from where I am now?*

This is **thinking at the margin**, and it solves an old puzzle. Water is vital and diamonds are a luxury. Why are diamonds so much more expensive? Because we do not choose between "all water" and "all diamonds", but between one *more* glass and one more stone. Water is plentiful, so an additional glass is worth almost nothing. In the desert it would be otherwise.

In practice: go on improving safety as long as the next step saves more than it costs elsewhere. Then stop. It sounds heartless to say "we have enough safety". But money spent on the last tiny gain in one place is missing in another, where it might have saved more lives.

## The same pattern everywhere

A **trade-off** is a gain in one respect paid for in another. Good specialists in any field know theirs by heart:

- **Engineering.** Light or strong or cheap: choose two.
- **Biology.** A peacock's tail attracts females and tigers.
- **Statistics.** A simple model misses details, a complicated one mistakes accidents for patterns.
- **Medicine.** A sensitive test misses few patients and frightens many healthy people.
- **Computing.** Picture two branches of a shop that share a stock list, and the line between them goes dead. A customer wants the last item. Either you sell, and risk selling it twice, or you refuse, and lose the customer. It has been *proved* that no clever software gets round this (it is known as the **CAP theorem**).
- **Law.** The more certain we want to be that no innocent person is convicted, the more guilty ones go free.

To spell out the exchange is often the most useful part of an analysis. What is really dangerous is the trade-off that nobody mentions.

## Now or later?

Aims also conflict between *me today* and *me in thirty years*. The usual method shrinks a future benefit a little for each year of waiting. That sounds harmless, but over long periods small differences become enormous. 1,000 euros in a hundred years are worth today:

| Yearly rate | Value today |
|---|---|
| 1% | 370 € |
| 3% | 52 € |
| 5% | 8 € |

Between 1% and 5% lies the whole quarrel about how much we should do today against climate change. No calculation tells us which rate is right. For my own money it is a matter of patience. For people who will live in a hundred years it is a moral question.

## Several people: the trouble with voting

Now let us add other people. "We'll simply vote." Three friends, three restaurants:

| | 1st choice | 2nd | 3rd |
|---|---|---|---|
| Anna | Italian | Greek | Thai |
| Ben | Greek | Thai | Italian |
| Carla | Thai | Italian | Greek |

Italian against Greek: Anna and Carla prefer Italian. Italian wins 2–1.
Greek against Thai: Anna and Ben prefer Greek. Greek wins 2–1.
So Italian is best? Italian against Thai: Ben and Carla prefer Thai. *Thai wins 2–1.*

```
    Italian  beats  Greek
       ▲              │
       │            beats
     beats            ▼
       └────────    Thai
```

The group goes round in a circle, although each member is perfectly sensible. The Marquis de Condorcet noticed this in the eighteenth century. The outcome then depends on *the order in which one votes*, and whoever sets the agenda decides.

Could a better procedure fix this? In 1951 Kenneth Arrow proved that the hope is vain. With three or more options, no method of turning individual rankings into a group ranking can satisfy a few modest conditions at once. (Roughly: if everyone prefers A to B, so does the group; whether the group prefers A to B depends only on how people rank A and B; and no single person always gets their way.)

This does not mean that democracy is pointless. It means that "the will of the people" is not something that lies there waiting to be measured. The procedure helps to make it. That is why it matters which one we agree on *beforehand*.

## When others are choosing too

So far the options sat still. Often, however, what is best for me depends on what *you* do, and the reverse. This is the subject of **game theory**.

At a concert someone in front stands up to see better. The people behind have to stand as well. In the end all are standing, and nobody sees any better than before. Each acted sensibly, and all are worse off. Arms races, advertising wars and overfishing are similar.

This changes the nature of the problem. It is no longer a matter of choosing better, since everyone already does. One has to change *the game*: an agreement that can be checked, a rule, a penalty, or the prospect of meeting again. Those who will deal with each other again tomorrow have good reason to be decent today.

## What is fair?

Suppose that we know the frontier, and the procedure. There remains the question of who should get what. Four answers compete: *equality*, *need*, *merit* and *freedom*. Each of them is right in some setting: votes are given out equally, medicines by need, prizes by merit, and presents freely. Most arguments are about which principle belongs where. Should a university place be a prize or a chance? Is a high wage earned, or luck?

No calculation will settle this. But calculation can stop us from fooling ourselves, by showing who pays for each proposal.

## Can everything be weighed?

To compare, it is convenient to put everything on one scale: points, money or what economists call **utility** (a number that says how much an option is preferred). This has advantages. It forces us to be explicit, and to treat like cases alike.

But two doubts remain.

**Is there a common scale?** What is a friendship worth in euros? Whoever names a price has perhaps not understood what friendship is. And yet we do choose: we move to another town for a job and see our friends less often. Perhaps we can choose sensibly between things without there being a number for each.

**Does the scale take over?** What is easily counted tends to push aside what is not. A hospital that measures costs and waiting times will improve costs and waiting times. Kindness does not appear in the table. The sociologist Max Weber feared that the modern world would perfect the means and forget what they were for.

## A short procedure

1. **Write down the aims.** All of them, including the embarrassing ones.
2. **Look for waste first.** Is there an option that is better in *every* respect?
3. **Lay out the frontier.** What does a little more of this cost in terms of that?
4. **Ask at the margin**, not in general.
5. **With several people, agree on the procedure** before anyone knows how it will come out.
6. **Ask who is not at the table**: the neighbours, the future, those who will have to pay.

## How different fields hear the question

| Field | Its version |
|---|---|
| Economics | How do we use limited means for many ends? |
| Decision theory | How does one person choose among mixed options? |
| Game theory | What if the others are choosing too? |
| Politics | How do many wills become one decision? |
| Ethics | What do we owe to those who lose out? |
| Engineering | Which compromise is best for this use? |
| Computing | Which guarantee do we give up when something breaks? |

## Words worth keeping

- **Opportunity cost**: the best alternative that one gives up.
- **Trade-off**: gaining here by losing there.
- **Pareto optimal**: nothing can be improved without making something else worse.
- **Marginal**: concerning a little more or a little less.
- **Discounting**: giving less weight to what comes later.
- **Utility**: a number that expresses how strongly something is preferred.

## What to take away

1. If there is no best option, the reason may be the world, not your indecision.
2. First remove waste, *then* argue about priorities.
3. Ask "how much more of this for how much less of that?", never "which is more important?"
4. There is no perfect way of voting. Agree on the rules before the game.
5. Calculation makes the choice clear. It does not make it for you.

**To think about:** Name two things that you regard as equally important. Now look at how you spent last week. Do your hours agree?
