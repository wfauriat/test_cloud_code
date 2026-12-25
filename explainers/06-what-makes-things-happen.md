# What Makes Things Happen?

**Fields at the heart of it:** philosophy, statistics, medicine and the social sciences\
**Fields it crosses:** physics, biology, engineering, law, history

---

## The question in a nutshell

On days when more ice cream is sold, more people drown. The figures are quite clear. Should we ban ice cream to save lives?

Of course not. Hot days send people both to the ice-cream stand and into the water. The two rise together, but neither brings about the other.

Here everyone sees the trick, because everyone knows about summer. But suppose the headline is "People who eat breakfast are slimmer", "Children from homes with many books do better at school", or "Countries that eat more chocolate win more Nobel prizes". The form is exactly the same. This time the hidden summer may be harder to spot.

We observe that things go together. What we want to know is which of them *bring others about*. We need this to explain the past, to predict what will follow if we act, and to decide who is responsible. The odd thing is that we never see causing as such. We see one thing, and then another.

## Hume's uncomfortable remark

In the eighteenth century David Hume looked closely at one billiard ball striking another. What do we observe? The first ball moves, touches the second, and the second moves. We see *before and after*, and *contact*. Look as hard as you like, and you will not see a third thing, the "making it happen".

So what is causation? Hume's answer, on the usual reading, is that it is no more than regular succession: things like this are always followed by things like that. The sense of necessity is something our minds add out of habit.

This **regularity** view is admirably modest. But it has trouble with a simple case. Day is always followed by night. Does day cause night? The barometer drops regularly before the storm. Does the barometer cause the storm? Regular succession seems not to be enough.

## A better test: what if we stepped in?

Here is a simple idea with large consequences. *A causes B if, by changing A, you could change B.*

Take the barometer. Grab the needle and force it up. Does the storm stay away? No. So the barometer is a sign of the storm, not a cause.

```
         air pressure falls
          /              \
         ▼                ▼
   barometer drops     storm comes

   Force the barometer's needle: the storm does not care.
   Change the air pressure: both change.
```

This is known as the **interventionist** view. It separates two questions that are constantly mixed up:

| Seeing | Doing |
|---|---|
| Among people who take vitamin pills, how many are healthy? | If I *made* people take vitamin pills, how many would be healthy? |
| Tells me what to expect | Tells me what to do |

People who choose to take vitamins may also be richer, more careful and fonder of exercise. Seeing them healthy tells me little about the pill. Drawing arrows as above, and asking what would happen if one box were changed by hand, is now a precise method used in medicine, economics and computer science.

Some philosophers object that "changing A" is itself a causal notion, so that causation is being explained by causation. True. But the test does not have to define the word to be useful.

### And what would have happened otherwise?

A close relative is the "what if" test. I took an aspirin and my headache went. Did the aspirin do it? That depends on what *would have happened* had I not taken it. Perhaps the headache was about to stop anyway.

Here lies the basic difficulty of the subject: for any one person at any one time, we can see only one of the two stories. Either I took the aspirin or I didn't. The other story is lost for good.

## How to find causes in practice

### Toss a coin

If we cannot compare me with myself, let us compare groups. Take 2,000 patients and toss a coin for each. Heads: the new medicine. Tails: a harmless imitation.

Why the coin? Because the coin knows nothing. It does not favour the young, the rich or the optimistic. So the two groups will be alike on average in *every* respect, including those we never thought of. If they end up different, only the treatment is left to explain it (or chance, whose size can be calculated).

The **randomised experiment** was developed in the twentieth century, largely by the statistician Ronald Fisher, first in agriculture. It is among the most useful inventions in the history of knowledge, and it consists of deliberately giving up control over who gets what.

### When a coin is not allowed

Nobody will make 1,000 randomly chosen teenagers smoke for forty years. How, then, do we know that smoking causes cancer?

By piling up evidence that rival explanations cannot cope with. Smokers got lung cancer far more often. The more they smoked, the more often. Those who stopped saw their risk fall relative to those who went on. Cancer followed smoking with a delay, across countries, and in both sexes. Substances in smoke damage cells. Someone might still suggest a hidden factor, say a gene that makes people both like smoking and get cancer. But calculation showed that such a factor would have to be implausibly strong.

The general lesson: **more data of the same kind does not help**. If the vitamin-takers differ from others in hidden ways, studying a million of them gives you the wrong answer with great precision. What helps is a better *design*, or knowledge of how the data arose.

### Three ways to be fooled

- **A common cause.** Summer makes both ice cream sales and drownings rise. (The technical word is *confounding*.)
- **The arrow is reversed.** Neighbourhoods with more police have more crime. Perhaps police are sent where crime is.
- **We picked our cases oddly.** Among film stars, talent and beauty may seem to be opposed. But to become a star one needs at least one of the two. We never see those who have neither.

## Causes in different sciences

### Physics: do causes disappear?

The basic equations of physics contain no word for "cause". They say how the state at one time is linked to the state at another, and they mostly work in either direction. In 1814 Laplace drew the conclusion that the whole present state of the world, together with the laws, fixes everything that follows (**determinism**). Then the "cause" of anything is the entire previous state of the universe, which is not much help to a detective.

There are even ways of writing the laws in which nature seems to choose, among all possible paths, the one that is best in a certain sense. Yet physicists still talk of causes in the laboratory. One suggestion is that causes belong to our point of view as *agents*: beings who can change one thing and not another.

### Biology: "in order to"

Why do hearts beat? "Because electrical signals make the muscle contract." Also: "In order to pump blood". The second answer mentions a *purpose*, and seems to explain the present by something in the future.

Darwin removed the mystery. In the past, animals whose hearts pumped blood a bit better left more offspring. That is why there are hearts now. The purpose is shorthand for a long history of ordinary causes. *Variation, then selection* produces things that look designed for an end.

### Engineering: aiming without a mind

A thermostat "tries" to keep the room at 20 degrees. Open a window and it "fights back". No wish is involved, only a loop:

```
      ┌──────────────────────────────────────┐
      ▼                                      │
  heater on/off ──► room temperature ──► thermometer
                                         compares with 20°
```

This is **feedback**: the result of an action is used to adjust the next action. In the 1940s a movement called *cybernetics* argued that feedback can account for goal-seeking in machines and animals alike. Notice that in a loop the question "which is the cause?" has no simple answer. The heating affects the temperature, and the temperature affects the heating. Many quarrels ("I shout because you don't listen", "I don't listen because you shout") have this form.

### People: reasons or causes?

Why did Anna open the window? "Because nerve signals made her muscles contract." True, but not what we were asking. "Because she wanted some air." That is her *reason*.

Are reasons a kind of cause? Donald Davidson argued that they must be. Anna might have two good reasons to open the window (fresh air, and annoying her brother), and act on only one of them. What makes it *the* reason for which she acted? That it was the one that brought the action about. Others reply that reasons do something different: they make an act *understandable*, they show the point of it, as one explains a move in chess. They do not push from behind.

The debate matters for the social sciences: should they look for causes, as physicists do, or for meanings?

## One event, many causes

A car skids on a wet bend and hits a tree. What was the cause?

- The police: he was driving too fast.
- The road engineer: the bend is badly built.
- The mechanic: the tyres were worn.
- The meteorologist: it had been raining.
- The psychologist: he had just quarrelled with his wife.

None of them is wrong. Take away any one, and the accident might not have happened. We single out as "the" cause the factor that was unusual, or that someone could or should have changed. So *which* cause we name depends partly on what we want: to punish, to repair, or to prevent. The facts about what depends on what are not up to us. The choice of what to put in the headline is.

## What makes an explanation good?

To predict is not yet to explain. The falling barometer predicts the storm excellently. What more do we want? There are three suggestions.

- **Show that it follows from a general law.** "Of course the pipe burst: water expands when it freezes."
- **Show what brings it about.** Here is the mechanism, step by step.
- **Show that it belongs with other things.** Tides, orbits and falling apples are all gravity.

Different fields lean toward different ones. The modern version of the question is pressing: machines can now predict many things extremely well without being able to say why. If all you need is an umbrella, prediction is enough. If you want to *change* the outcome, you need the cause.

## How different fields hear the question

| Field | Its version |
|---|---|
| Philosophy | What is it for one thing to cause another? |
| Statistics | When can we conclude from "goes with" to "brings about"? |
| Medicine | Does this treatment work? |
| Physics | Do the basic laws contain causes at all? |
| Biology | How can there be purposes without a purpose-giver? |
| Engineering | What happens when effects act back on causes? |
| History, law | Which of many causes mattered, and who is responsible? |

## Words worth keeping

- **Correlation**: two things tend to vary together.
- **Confounding**: a common cause makes two things vary together.
- **Intervention**: changing something from outside, to see what follows.
- **Counterfactual**: what would have happened otherwise.
- **Randomised experiment**: letting chance decide who gets which treatment.
- **Feedback**: an effect that acts back on its own cause.

## What to take away

1. Going together is not bringing about. Look for the hidden summer.
2. Ask: "If I changed this *by hand*, would that change?"
3. More data does not cure a bad comparison. Design does.
4. Purposes in nature can be explained by selection and by feedback, with no mysterious pull from the future.
5. Events have many causes. The one we name also reveals what we care about.

**To think about:** You arrive late because the train broke down. But you had taken the last train that could get you there in time. What caused your lateness?
