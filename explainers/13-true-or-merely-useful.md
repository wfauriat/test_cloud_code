# True, or Merely Useful?

*If a theory works, does it matter whether it is true?*

**Fields at the heart of it:** philosophy of science, physics, engineering\
**Fields it crosses:** statistics, machine learning, economics, medicine, mathematics

---

## The question in a nutshell

Look at the map of an underground railway. The lines are straight, the stations are evenly spaced, and the river has been tidied into a few neat bends. As a picture of the city it is false in almost every respect. As a guide for getting from one station to another it is perfect. If you "corrected" it by putting every curve back, it would become *truer* and *worse*.

So is the map right or wrong? The question sounds odd. We want to answer: "it is good for what it is for".

Now ask the same about science. Are our best theories like photographs of reality, or like the underground map? If a theory predicts everything we can check, does it matter whether the things it speaks of exist? And if it does not predict well, does it help that it is "deeper"? The answers divide philosophers. They also guide, every day, how engineers, doctors and economists judge their models.

## All models are wrong

A **model** is a simplified description made for a purpose. The word covers a toy train, a set of equations for the climate, and a dressmaker's dummy. Every model leaves things out, and this is not a defect. A map on the scale of one to one, as large as the country itself, would be of no use to anyone.

The statistician George Box put it in a phrase that has become proverbial: *all models are wrong, but some are useful*.

Take a falling stone. The usual school formula ignores the air. It is false, since there is air. For a stone dropped from a balcony the error is negligible. For a feather, the formula is useless.

```
  model:  "ignore the air"

  stone from a balcony     error tiny         ✔ use it
  skydiver                 error enormous     ✘ (the air is the whole point)
  feather                  hopeless           ✘
```

The same sentence is an excellent model or a ridiculous one, depending on the question. So "is this model true?" often has to be replaced by "true *enough*, for *what*?"

But this cannot be the end of the matter. For we also want to say that the Earth *really* goes round the Sun, that this is not just a convenient way of talking.

## Two attitudes to theories

### The instrument

**Instrumentalism** says that a theory is a tool for organising what we observe and predicting what we shall observe. A hammer is not true or false. It drives nails or it does not.

The attitude has a distinguished past. The preface to Copernicus' great book of 1543, added without his consent by the theologian Osiander, told readers not to worry: the author was not claiming that the Earth *really* moves, only that the calculations come out well. It has a distinguished present too. Many physicists faced with the oddities of quantum theory answer that the theory gives the right numbers, and that one should not ask for more. The attitude is often summed up as "shut up and calculate".

Its strength is that it promises only what can be checked.

### The picture

**Scientific realism** says that our best theories are at least approximately *true*, including what they say about things that we cannot see.

Its main argument: otherwise success would be a miracle. Suppose a friend draws you a plan of a house he claims to have visited. You follow it in the dark, and each door and each step is where the plan says. You could say: "The plan is merely useful." But surely the best explanation is that he *was* there.

### Who is right? Consider the evidence

*For the realist: predictions of new things.* A theory that merely sums up the known is easy to make. But general relativity predicted that starlight would be bent by the Sun, by a definite amount, before anyone had measured it. In 1919 it was measured. A pure "summary" could hardly have known that.

*For the sceptic: the graveyard.* The history of science is littered with successful theories that turned out to be false. Heat was once a fluid. Light travelled through an ether. These theories, too, worked for a time. Why should ours be the exception?

*A middle way: the structure survives.* When theories are replaced, the *things* they speak of may vanish, but the *relations* often remain. The ether is gone, yet the equations for light are still in use. Perhaps what science gets right is how things are connected, rather than what they ultimately are. It is like an old map on which the sea monsters are invented, but the coastline is good.

*And a warning about evidence.* Two different theories can fit the same facts. In ancient astronomy, a sufficiently clever system of circles upon circles could follow the planets quite well, with the Earth at rest. If two theories predict the same, observation alone cannot choose between them. Something else must: simplicity, fit with other knowledge, fruitfulness. Are these signs of truth, or simply of our taste?

## Predicting and understanding

A rooster crows, and then the sun rises. A very reliable predictor! But the crowing explains nothing about the sunrise.

So usefulness itself has two sides:

- **To predict** is to say what will happen.
- **To explain** is to say why.

They often go together, but not always. The theory of evolution explains a great deal and predicts little in detail. In the other direction, modern machine-learning programs predict many things superbly (from pictures, from past purchases) without offering a reason that anyone can follow.

Does it matter? A famous sort of case shows how it might. In the 1990s researchers trained a program to predict which patients with pneumonia were at high risk. It learned that patients *with asthma* had a *lower* risk of dying. In the data this was perfectly true. The reason was that asthma patients were sent straight to intensive care, and therefore did well. Used to decide whom to send home, the rule would have been deadly.

The program was *useful for predicting* as long as nothing changed. It was *false about why*, and this shows as soon as one acts upon it. Here is a good practical test:

| You want to... | Is "it works" enough? |
|---|---|
| predict, while everything stays as it is | often yes |
| intervene and change something | no, you need to know what causes what |
| apply it to new circumstances | no, you need to know why it worked |
| be able to fix it when it fails | no |

Truth, one might say, is *usefulness in situations we have not thought of yet*.

## How practitioners check

Engineers cannot wait for philosophers to agree. They have two distinct questions, and it is worth learning to separate them:

- **Verification**: *Are we solving the equations correctly?* (Has the computer made mistakes?)
- **Validation**: *Are these the right equations, for this use?* (Does the result agree with reality?)

A simulation of a bridge may be calculated without a single error and still be worthless because nobody thought of the wind. It passes the first test and fails the second. And validation is always *for a purpose*. A model that has been validated for ordinary traffic has not been validated for an earthquake.

Statisticians have their own device. To know whether a model is any good, do not ask how well it fits the data it was built from. Keep some data aside, and ask how well it does on *those*. It is the difference between a student who recites the exercises and one who can solve a new one. Note that this measures *usefulness for predicting*. It leaves truth out of account, and it works well all the same. It also has a limit: the data set aside come from the same world as the rest. If the world changes, the test has told you nothing.

## Newton: useful, and not true?

Newton's laws make a splendid test case. We know since Einstein that they are not exactly right. Yet we send probes to other planets with them. What shall we say?

- *An instrumentalist*: this proves my point. False, and wonderfully useful.
- *A realist*: they are *approximately* true, and we can say exactly where and why. For slow objects and weak gravity, Einstein's equations turn into Newton's. The new theory explains the success of the old.

The second answer suggests that truth may come in degrees, or in layers. "The Earth is flat" is wrong. "The Earth is a sphere" is wrong too: it is slightly flattened. But as Isaac Asimov remarked, anyone who thinks that these two are *equally* wrong is more wrong than both of them put together.

## The strange usefulness of mathematics

Mathematics adds a twist. Again and again, mathematicians have developed something for its own beauty, and generations later it turned out to be just what physics required. The ellipses studied by the ancient Greeks became the orbits of the planets. Curved geometries, once a curiosity, became the language of gravity. "Imaginary" numbers are at home in quantum theory.

The physicist Eugene Wigner spoke in 1960 of the *unreasonable effectiveness* of mathematics. Why should an invention of the human mind fit the world so well?

- Perhaps because the world *is* mathematical at bottom.
- Perhaps because mathematics grew out of the world in the first place (counting, measuring) and has kept the family likeness.
- Perhaps because we notice the successes and forget the large part of mathematics that has never been applied to anything. Selection may account for some of the miracle.

## Does engineering need truth?

It is tempting to think that science finds truths and engineering applies them. History is not so tidy. Steam engines worked long before anyone understood heat. In fact people came to understand heat largely *by puzzling over steam engines*. Cathedrals stood without a theory of structures.

Engineers have a knowledge of their own: rules of thumb, safety margins, a feeling for materials. Much of it is not "true" in the sense of a law. "Make it three times as strong as you calculate" describes nothing in nature. It is a wise way of dealing with what one does not know.

## How different fields hear the question

| Field | Its version |
|---|---|
| Philosophy of science | Is success evidence of truth? |
| Physics | Do quantum states describe reality or our predictions? |
| Statistics, machine learning | Is it enough that it predicts well? |
| Engineering | Is this model good enough for this purpose? |
| Economics | May a model rest on unrealistic assumptions if it predicts? |
| Medicine | It works, but do we need to know how? |
| Mathematics | Why do our inventions fit the world? |

## Words worth keeping

- **Model**: a simplified description made for a purpose.
- **Instrumentalism**: theories are tools for predicting.
- **Scientific realism**: our best theories are approximately true.
- **Underdetermination**: more than one theory fits the facts.
- **Verification / validation**: solving the equations right / solving the right equations.

## What to take away

1. A good model leaves things out. The question is whether it leaves out what matters *here*.
2. Success is evidence for truth, but the past contains many successful errors.
3. Predicting and explaining are different services. Ask which one you need.
4. "It works" may be enough as long as nothing changes. To intervene, or to move to new ground, you need to know why.
5. "Wrong" has degrees, and they matter.

**To think about:** A medicine helps most patients and nobody knows how it works. Would you take it? Would you want your doctor to tell you that nobody knows?
