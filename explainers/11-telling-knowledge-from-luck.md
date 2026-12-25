# Telling Knowledge from Luck

*When does being right count as knowing?*

**Fields at the heart of it:** philosophy (epistemology), statistics\
**Fields it crosses:** psychology, medicine, law, finance, artificial intelligence, the organisation of science

---

## The question in a nutshell

The clock on the station wall stopped months ago, at ten past three. You do not know this. You look up, see ten past three, and believe it. By pure coincidence it *is* ten past three.

Your belief is true. You even had a good reason for it, since station clocks are usually right. But did you *know* what time it was?

Almost everyone says no. You were lucky. If you had looked five minutes later you would have been just as sure, and wrong.

So being right is not enough. What is missing? This little puzzle turns out to be the same as a very practical one. A trader has beaten the market five years in a row: talent or luck? A new medicine did better than the old one in a trial: real effect or accident? A chatbot gives a correct answer: did it "know"? In each case we have a success, and we ask whether there is anything *behind* it.

## What is knowledge, then?

An old recipe says that knowledge has three ingredients:

1. You **believe** it.
2. It is **true**.
3. You have a good **reason** for it (philosophers say *justification*).

The third is there to exclude lucky guesses. If I shout "four!" and the die then shows a four, I was right, but I did not know it.

The recipe seemed fine for a long time. Then in 1963 Edmund Gettier published a paper of three pages, with cases like that of the stopped clock. All three ingredients are present, and still it is not knowledge. The reason was good and the belief was true, *but the two had nothing to do with each other*.

Here is another such case. You see what looks like a sheep in a field, and conclude: "There is a sheep in that field." What you see is a large white dog. But behind the hill, out of sight, there is in fact a sheep. True, reasonable, and luck.

### Repairing the recipe

Hundreds of repairs have been proposed. Two families are worth knowing, because they reflect a real choice.

**Look at the reasons.** Knowing is being able to say *why*. A student who writes the right answer but cannot explain it does not really know. On this view the reasons must be accessible to the person.

**Look at the process.** Knowing is having got there by a *reliable route*, one that usually leads to the truth. Whether you can describe the route does not matter. A child knows that her mother is in the room without being able to give an argument. An experienced nurse sees that a patient is about to get worse and cannot say how. This view is called **reliabilism**.

Think of two compasses. One points north because it works. The other is broken and stuck, and happens to point north today. Both give the right answer. Only the first deserves trust. And the test to separate them is to ask: *what would it show if we turned round?*

This test, "would you still have been right if things had been a little different?", is the thread that runs through this whole subject.

The process view has a difficulty of its own. Which process? "Looking at a clock" is reliable. "Looking at a stopped clock" is not. The same act can be described in either way, and the verdict depends on the description.

## The statistician's version: could this be chance?

A friend claims to be able to tell by taste whether the milk or the tea was poured first. You prepare 10 cups, tossing a coin for each. She gets 9 right. Do you believe her?

Suppose that she can taste nothing and is merely guessing. How often would a guesser do as well as this? There are 1,024 equally likely sequences of right and wrong. In 11 of them, 9 or 10 answers are right. That is about 1 in 100.

So either she can taste the difference, or something rather unusual has happened. The reasoning is called a **hypothesis test**. (The tea-tasting story is a true one, more or less: the statistician Ronald Fisher used it in 1935 to explain the idea.)

1. Imagine that there is *nothing* there: only luck.
2. Calculate how often luck alone would give a result at least this striking.
3. If the answer is "hardly ever", stop believing that it was only luck.

The figure in step 2 is the famous **p-value**. In many fields a p-value under 5% is called "statistically significant".

### What the number does not say

It is probably the most misunderstood number in science. "p = 1%" does *not* mean "there is a 1% chance that she is guessing". It means: "*if* she were guessing, there would be a 1% chance of a score like this."

To see the difference, imagine that the one who scores 9 out of 10 is not tasting tea but predicting coin tosses, in the next room, by telepathy. Same score, same p-value. Are you equally convinced? Presumably not. How believable a result is depends also on how plausible the claim was beforehand, and the p-value knows nothing about that.

## How to manufacture luck

Now for the most useful trick in this explainer.

If you check *one* thing that is not real, luck will fool you 5 times out of 100. But what if you check *twenty*?

> A laboratory tests whether jelly beans cause spots. They do not. Then someone suggests testing each colour separately. Red: nothing. Blue: nothing. Purple: nothing... After twenty colours, one gives a "significant" result. The headline: **Green jelly beans cause spots!**

With twenty tests of things that are not real, the chance of at least one false alarm is about 64%. The result is luck, but it looks like a discovery, *unless one is told about the other nineteen*.

The same goes for the brilliant trader. Take 1,000 people who choose their investments by tossing a coin. After five years, about 31 of them will have "beaten the market" every single year. They will be interviewed, and they will explain their method.

```
  1000 coin-tossers
  year 1  ████████████████  500 still perfect
  year 2  ████████          250
  year 3  ████              125
  year 4  ██                 62
  year 5  █                  31  ← "geniuses"
```

This does not show that no trader has talent. It shows that success alone cannot prove it. The question must be: *out of how many?*

## When science itself was put to the test

If a finding is knowledge and not luck, it should come back when the study is repeated. This is **replication**.

In 2015 a large team published the result of repeating 100 studies from respected psychology journals. Fewer than half gave the original result again. Other fields, some medical research among them, have met similar trouble.

Was it fraud? Very rarely. More often it was the jelly beans, in subtle forms:

- **Small studies**, in which chance has a lot of room.
- **Flexible analysis.** One tries it with and without the older participants, with this measure and then with that, and stops when it "works". This is often done in good faith.
- **The drawer.** Successful studies are published. Failures stay in the drawer. So the reader sees the one green jelly bean and not the nineteen others.

There is a fair objection: a failed repetition does not prove the first study wrong either, since conditions are never exactly the same. But the affair has led to healthy changes. Researchers increasingly announce *in advance* what they are going to test and how. It is the archer drawing the target *before* shooting.

## Others as a safeguard

The remedies have something in common: they do not ask the individual to be wiser. They let *others* look.

One investigator, however honest, has hopes and blind spots. A community in which people are rewarded for finding each other's mistakes can be more reliable than any of its members. On this view what makes a scientific claim *knowledge* and not a lucky opinion is not only the evidence but the criticism it has survived.

The same thought explains why we may be said to know things that we have never checked ourselves. You know that smoking is harmful. You have probably not read a single study. But your belief is connected to the facts by a chain that is, on the whole, reliable. Were smoking harmless, you would most likely have heard. The clock is working.

## A new case: machines that sound right

Programs that generate text pose the old question in a new form. They are trained to continue a text in a plausible way. Often the most plausible continuation is also true, because so much of what people have written is true. Sometimes it is not, and the invented reference comes in exactly the same confident tone as the real one.

So the reader faces the problem of the station clock: an answer that is right looks just like one that is wrong. The sensible attitude is that of the whole tradition above. Do not ask "does it sound right?" but "is the process behind it reliable, *for this kind of question*?" And check, by some route that does not go through the same source.

## A pocket guide

| Situation | Ask |
|---|---|
| Someone was right | Would they have been right if things had been slightly different? |
| A striking result | How often would chance do this? |
| A discovery | How many things were tried? Was it announced beforehand? |
| A star performer | Out of how many? And did it continue *after* being noticed? |
| A confident answer | By what route did it come? Is the route good for this? |
| Your own success | What would I say if exactly the same decision had turned out badly? |

The last one is the hardest. We tend to credit our successes to skill and our failures to bad luck. Judging the *decision* rather than the *result* takes discipline: driving home drunk without an accident was still a bad decision.

## How different fields hear the question

| Field | Its version |
|---|---|
| Philosophy | What must be added to true belief to make knowledge? |
| Statistics | Could this result be due to chance? |
| Psychology, medicine | Will the finding come back when we repeat the study? |
| Law | Is the evidence strong enough, and properly connected to the facts? |
| Finance, sport | Skill or luck? |
| Artificial intelligence | When can a fluent answer be trusted? |

## Words worth keeping

- **Justification**: what makes a belief reasonable to hold.
- **Gettier case**: justified, true, and still only luck.
- **Reliabilism**: a belief is good if it comes from a reliable process.
- **p-value**: how often chance alone would give a result at least this striking.
- **Replication**: repeating a study to see whether the result returns.
- **Publication bias**: successes are published, failures are not.

## What to take away

1. Being right is not the same as knowing. What counts is the link between the belief and the fact.
2. The key question is: "Would you still have been right if things had been different?"
3. Look for enough patterns and chance will provide one. Always ask how many were tried.
4. Repetition and criticism by others are the best filters we have.
5. Judge decisions by how they were made, not only by how they turned out.

**To think about:** Choose something you are quite sure of. If it were false, how would you have found out by now?
