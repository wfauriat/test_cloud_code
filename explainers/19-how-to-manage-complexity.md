# How to Manage Complexity?

**Fields at the heart of it:** computing, engineering, systems science\
**Fields it crosses:** physics, mathematics, biology, psychology, economics, management

---

## The question in a nutshell

You press a key and a letter appears on the screen. Between the two, billions of tiny switches did exactly the right thing in exactly the right order. Nobody on Earth understands the whole process in every detail: not the people who built it, nor the most brilliant engineer. Yet it works, millions of people use it, and it can be repaired and improved.

How is this possible? Our heads are small. We can keep only a few things in mind at once. And yet we build and run airliners, hospitals, cities, and software with tens of millions of lines. We must have found tricks for dealing with what is too large for us.

There are surprisingly few of these tricks, and they are the same in quite different fields. Each of them has a price.

## Why things get out of hand

### It is not the number of parts, but of connections

A sack of sand contains millions of grains and is not complicated. A family of six can be very complicated. What makes the difference is how strongly the parts *affect each other*. Count the possible pairs:

| Parts | Possible connections |
|---|---|
| 5 | 10 |
| 10 | 45 |
| 100 | 4,950 |
| 1,000 | 499,500 |

Ten times as many parts give about a hundred times as many connections. This is why doubling a team does not double its output, since more and more time goes into talking. And it is why a program ten times as long is much more than ten times as hard to understand.

### And our heads are small

In 1956 the psychologist George Miller published an essay on "the magical number seven, plus or minus two": roughly how many items we can hold in mind at once. Later research suggests that it may be nearer four. Try to remember

> 1 9 4 5 1 7 8 9 1 4 9 2

Difficult. Now try 1945, 1789, 1492. The same digits, and it is easy, because each group has become *one* thing. We cannot enlarge the number of slots, but we can put more into each. That is, in miniature, the whole art of managing complexity.

### Two kinds of complexity

The software engineer Fred Brooks drew a distinction that is useful far beyond computing.

- **Essential** complexity belongs to the matter itself. A tax law for a varied society cannot be entirely simple.
- **Accidental** complexity has been added by us: awkward forms, old habits, tools that do not fit together.

Better tools and tidying up remove the second kind. The first has to be *organised*, because it cannot be removed. Someone who promises to make everything simple has usually only hidden part of it, or left something out.

## Four great tricks

### Trick 1: hide the details (abstraction)

To drive a car you need a steering wheel, pedals and a few signs. You need not know anything about combustion. The controls are an **abstraction**: they show you what you need for your purpose and hide the rest. When the engine is replaced by an electric motor, you can still drive.

A good abstraction is like a good waiter: you say what you want, and you need not go into the kitchen. Numbers are abstractions (three apples, three days: *three*). So is money. So is the word "dog".

### Trick 2: divide it up sensibly (modularity)

If a light bulb fails, you change the bulb and not the house. This works because bulb and house touch at only one, precisely defined place: the socket.

**Modularity** means dividing a system into parts that have much to do with themselves and little with each other. The place where they touch is called the *interface*. As long as you respect it, you may do as you please on your own side.

Herbert Simon explained the benefit with a parable. Two watchmakers make equally good watches with 1,000 parts each. Tempus puts them together piece by piece; if he is interrupted, the unfinished watch falls to pieces and he has to start all over again. Hora builds small units of ten parts, joins ten of them into a larger unit, and ten of those into a watch. If he is interrupted, he loses only a little. When the telephone keeps ringing, Hora prospers and Tempus goes out of business. Simon calculated that Tempus could need several thousand times as long.

He added that this may be why nature also builds in this way. Cells, organs, organisms: stable units survive the interruptions.

The art lies in *where* one cuts. In the kitchen: plates near plates and spices near spices. Things that change together belong together. A company that puts sales and complaints in different buildings, and has every complaint cross the street four times, has cut in the wrong place.

### Trick 3: build in levels (hierarchy)

The third trick stacks the first two. Take your computer:

```
   ┌────────────────────────────┐
   │  letter, photo, game       │   what you see
   ├────────────────────────────┤
   │  programming language      │   what the programmer sees
   ├────────────────────────────┤
   │  operating system          │   shares out memory and devices
   ├────────────────────────────┤
   │  processor                 │   carries out simple instructions
   ├────────────────────────────┤
   │  logic gates               │   and, or, not
   ├────────────────────────────┤
   │  transistors               │   switches
   └────────────────────────────┘
   Each level uses only the one directly below.
```

At each level there is a language of its own, and whoever works there may forget the levels further down. That is why no one has to understand the whole. It is enough that for each level there is *someone* who understands it, and that they agree on the boundaries.

Books (letters, words, sentences, chapters), armies and living things are built similarly.

### Trick 4: look from further away (coarse-graining)

A glass of water contains more molecules than there are glasses of water in all the seas. To follow them is hopeless, and unnecessary. Two or three numbers, such as *temperature*, *pressure* and *volume*, are enough for nearly every purpose.

This trick differs from the first. We do not hide something that another person deals with. We *average*, and it turns out that the individual details do not matter to the large scale. Weather maps, unemployment figures and election forecasts work in the same way. The method is dependable when the details really do cancel out. It fails when a small thing makes a big difference: one spark in a dry forest, one person with an infectious disease at a large wedding.

## The bill

Each trick hides something, and one day what is hidden may matter.

**Abstractions leak.** You are working on a file "as if" it were on your own computer. In fact it is a thousand kilometres away. Usually you do not notice. When the connection becomes slow, the hidden part comes through. Then you need to understand precisely what the abstraction was meant to spare you. The better it works, the fewer people are left who know what is underneath.

**Interfaces become rigid.** The socket on the wall can hardly be changed any more, since millions of devices depend on it.

**The cut separates what belongs together.** A patient is sent from the heart specialist to the kidney specialist to the diabetes specialist. Each is excellent. No one sees the patient.

**Averages conceal.** One can drown in a river whose average depth is one metre.

So the wise question is not "How do I get rid of complexity?" but "*Where do I put it, and who looks after it there?*"

## Who is in control?

How do you *steer* something complex? Two answers from quite different quarters.

**Match it.** The cyberneticist Ross Ashby stated a law in 1956 that sounds dry and has far-reaching consequences: *a controller needs at least as many different responses as there are different disturbances*. A goalkeeper who can dive only to the left will not stop shots to the right. One rule from head office for 500 very different branches is bound to fail somewhere. There are only two ways out: make the controller richer (more discretion locally), or make the world poorer (standard forms, uniforms, fixed menus). Bureaucracy is largely the second method.

**Leave it alone.** The economist Friedrich Hayek noted that no central office could ever gather the knowledge needed to supply a city. It is scattered among millions of people. *Prices* pass on what matters: if something becomes scarce, it becomes dearer, and everyone adjusts without knowing why. The complexity is not mastered by anyone. It is spread out. It works well under certain conditions and badly where important things have no price, such as clean air.

Most real systems mix the two: a frame from above, freedom of movement within it.

## Good enough

There are problems that would defeat any computer: to find the very best timetable for a large school, one would have to go through more possibilities than there are atoms in the universe. Reasonable people do not even try. Herbert Simon introduced the term **bounded rationality**: a reasonable being takes into account that its time, knowledge and brainpower are limited. One looks for a solution that is *good enough*, and then goes home.

Science too lives by this. Take the simplest model that serves the purpose. Solve that. Note carefully what has been left out. Add something if necessary. An old joke has a physicist asked to help a dairy farmer begin: "Let us assume a spherical cow..." The joke is good, and the method is not at all bad, provided one remembers in the end that cows have legs.

## What exactly *is* complexity?

It is an honest admission that there is no single definition. The word covers different things:

- *many parts* (a jumbo jet);
- *many interactions* (an ecosystem);
- *hard to describe briefly* (a page of random letters);
- *hard to calculate* (the best timetable);
- *hard to predict* (the weather, although its equations fit on a page).

They do not always go together. A pendulum hanging from another pendulum has two parts and moves unpredictably. Before one looks for a remedy, one should ask which of these one is dealing with.

## A short procedure

1. **What can go?** First remove what we ourselves have made complicated.
2. **Where are the thin places?** Cut where there are few connections.
3. **What does this side need to know about the other?** Say it clearly. Keep the rest to yourself.
4. **What has been hidden, and who takes care of it?**
5. **What is good enough?**
6. **What happens when a part fails?** Does it stay where it is, or does it spread?

## How different fields hear the question

| Field | Its version |
|---|---|
| Computing | How do we write programs that no one can read as a whole? |
| Engineering | How do we divide the work so that the parts fit together? |
| Physics | Which details can be averaged away? |
| Mathematics | Which general structure do all these cases share? |
| Biology | Why are living things made of cells, organs and organisms? |
| Psychology | How does a small mind cope with a large world? |
| Economics | Who coordinates when no one has the overview? |
| Management | How much do you decide at the top, and how much on the spot? |

## Words worth keeping

- **Abstraction**: showing what matters for a purpose and hiding the rest.
- **Module / interface**: a self-contained part / the place where parts meet.
- **Hierarchy**: levels upon levels, each with its own language.
- **Coarse-graining**: replacing many details by a few averages.
- **Leaky abstraction**: what was hidden comes through after all.
- **Bounded rationality**: being reasonable within limited time and attention.

## What to take away

1. Connections, rather than parts, make things complicated.
2. Four tricks help nearly everywhere: hide, divide, stack, step back.
3. Every simplification hides something. Know what, and who looks after it.
4. Some complexity belongs to the matter itself. It can be organised, not abolished.
5. "Good enough" is often the most sensible aim, not the second best.

**To think about:** Think of something in your life that has become too complicated. Is it the matter itself, or is it what has grown up around it?
