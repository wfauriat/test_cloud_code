# What Can Be Computed?

*Are there problems that no machine will ever solve?*

**Fields at the heart of it:** computer science, logic, mathematics\
**Fields it crosses:** philosophy of mind, cryptography, physics, operations research

---

## The question in a nutshell

Computers get faster every year. They play chess, translate, drive cars and predict the weather. It is natural to think that whatever they cannot do today, they will do tomorrow, given enough speed and cleverness.

This is false, and we have known it since 1936, before a single modern computer had been built. Some problems have a simple recipe. Some have a recipe that would take longer than the age of the universe. And some provably have *none at all*, for any machine, ever.

Where do the boundaries lie? And does human thought itself fall inside them, or outside?

## What is a recipe?

An **algorithm** is a recipe that leaves nothing to judgement: a finite list of clear steps, which anyone could follow without understanding what they are for. "Season to taste" would not do. The method for long multiplication that you learned at school is an algorithm. So is this way of finding a name in a paper directory of a million entries:

> Open in the middle. Is the name before or after? Throw away the wrong half. Repeat.

After one step, 500,000 names remain, then 250,000, and so on. Twenty steps are enough. Reading from the first page could take a million. Both methods are correct. One is 50,000 times faster. *What* is computed is one thing, *how* it is computed is another.

### The simplest possible computer

In 1936 the young mathematician Alan Turing asked what a person does when calculating with pencil and paper, and stripped it down to the bone. He imagined a machine with

- an unlimited paper tape divided into squares;
- a head that looks at one square at a time and can read, write or erase a symbol, then move left or right;
- a short list of rules, such as "if you see a 1 in state A, write 0, move right, go to state B".

```
        ┌───┬───┬───┬───┬───┬───┐
   ...  │ 1 │ 0 │ 1 │ 1 │   │   │  ...   tape
        └───┴───┴───┴───┴───┴───┘
                  ▲
               [state A]                  head + rules
```

That is all. It sounds like a toy. The astonishing thing is that *nothing more powerful has ever been found*. Your phone is faster and more comfortable, but there is no problem that it can solve and the **Turing machine**, given time and paper, cannot.

The claim that this holds for *anything* that we would call mechanical calculation is known as the **Church–Turing thesis**. It cannot be proved, because it connects an everyday notion ("recipe") with a precise one. But for nearly a century every serious proposal has fitted.

Turing found something else. One can build a single machine that reads *the description of any other machine* from its tape and then behaves like it. This is why you do not buy one computer for letters and another for music. Programs are just data. Much of the modern world follows from this idea.

## The first boundary: the impossible

Programs sometimes "hang": they run and run, and one does not know whether to wait or to give up. It would be marvellous to have a checking program, call it ORACLE, which looks at any program and tells us for certain: *"will stop"* or *"will run for ever"*.

Turing proved that ORACLE cannot exist. The proof is short enough to follow.

Suppose that ORACLE exists. Then I can use it to write a mischievous program, CONTRARY:

> CONTRARY asks ORACLE: "What will CONTRARY do?"\
> If the answer is "will stop", CONTRARY runs for ever.\
> If the answer is "will run for ever", CONTRARY stops.

What does ORACLE say about CONTRARY? If it says "will stop", it is wrong. If it says "will run for ever", it is also wrong. So ORACLE is wrong about at least one program, whoever wrote it and however clever they were. *There is no such program.*

This is the **halting problem**. Note what it does and does not say. For many particular programs we can very well tell whether they stop. What is excluded is one method that works for *all*. And it has a long shadow: many other general questions ("does this program ever do anything dangerous?", "do these two programs do the same thing?") have no universal method either. That is why there will never be a perfect virus scanner, or a tool that finds all bugs in all programs. It is a matter not of money, but of logic.

If this reminds you of the sentence "I am lying", you are on the right track. Kurt Gödel had used a similar trick in 1931 to show that no fixed set of axioms can prove all the truths of arithmetic. The two results are close relatives.

## The second boundary: the hopeless

Many problems are solvable in principle, but not before the Sun burns out.

You are organising a dinner for 20 people around a long table. Each has likes and dislikes. You want the best seating plan. A sure method: try them all and pick the best.

There are about 2.4 billion billion arrangements. A computer testing a billion a second would need some 77 years. For 25 guests: about 490 million years.

The trouble is not the speed of the computer but the *way the work grows* as the problem gets larger. This is what the theory of **computational complexity** studies. Compare some typical rates of growth, at a billion steps per second:

| Size of problem | Work grows like the size | like its square | doubles with each extra item |
|---|---|---|---|
| 10 | instant | instant | instant |
| 50 | instant | instant | 13 days |
| 100 | instant | instant | 40 thousand billion years |

Look at the last column. Buying a computer a thousand times faster allows you to add only *ten* items. Against this sort of growth, technology is helpless. Only a better *idea* helps, as with the directory.

So the important line does not run between fast and slow computers, but between problems whose work grows moderately and those for which it explodes.

## The million-dollar question

Some problems have an interesting lopsidedness. Solving a large sudoku can take hours. *Checking* a finished one takes a minute. Finding a seating plan in which no two enemies sit side by side may be hard. Checking a proposed plan is easy: walk round the table.

This raises a question that sounds almost childish:

> *If a solution can be checked quickly, can it also be found quickly?*

It is known as **P versus NP**. P stands, roughly, for problems that can be solved quickly, NP for those whose solutions can be checked quickly. Nearly everyone believes that the answer is no: finding is really harder than checking, just as composing a symphony is harder than enjoying one. Nobody has been able to prove it, and a prize of one million dollars awaits whoever settles it.

There is a surprise. Thousands of these hard problems, from timetables and lorry routes to the packing of containers, are *the same problem in disguise*. A quick method for any one of them could be converted into a quick method for all.

### Living on the difficulty

You might think that hard problems are bad news. But the security of your bank transactions depends on problems that are easy to check and hard to solve. It is easy to multiply two large prime numbers. Given only the result, it is, as far as we know, extremely hard to find the two factors. Try a small case: 47 × 59 takes a moment with a pencil. Now which two numbers were multiplied to give 2,021?

It works like a letter box: anyone can put a letter in; only the one with the key can take it out. Note the phrase "as far as we know". This security rests on nobody having found a quick method, not on a proof that there is none. (Nor is factoring known to belong to the great family of disguised problems just mentioned: it may be easier than they are.)

### Living with the difficulty

Timetables have to be made nonetheless. In practice one gives up something:

- **the best**, and accepts something good enough. For many problems one can get within a few per cent of the ideal quickly;
- **certainty**, and uses methods that nearly always work;
- **generality**, and exploits the peculiarities of the cases that actually arise.

It is a sound lesson for life as well.

## Would another kind of machine help?

Quantum computers are often described as trying all the answers at once. This is misleading. A quantum computer can indeed hold a combination of very many possibilities. But when you read the result, you get only *one*, at random. The art lies in arranging matters so that the wrong answers cancel each other out, like waves meeting crest to trough, and the right ones reinforce each other.

This works for certain problems with the right sort of pattern. Factoring large numbers is one of them, which would put much of today's cryptography at risk if large and reliable machines were built. That is why replacements are being introduced already. Another is simulating molecules. But for the general run of hard problems no such dramatic gain is known.

And one thing does not change. A quantum computer cannot solve the halting problem either. It may shift the *second* boundary. It leaves the *first* where it was.

## And we ourselves?

Now to the most personal part of the question. Is the human mind a computer?

**Yes, say some.** The brain is a physical system. The laws of physics, as far as we know, can be simulated by computation. So what the brain does can in principle be computed, and nothing stands in the way of thinking machines. In 1950 Turing proposed that we should simply see whether a machine can hold a conversation like a person's.

**No, say others.** Some appeal to Gödel: we can *see* that a certain sentence is true which a given formal system cannot prove, so we must be more than any formal system. Most logicians are not persuaded. We see that the sentence is true only on condition that the system is consistent, and we are not always able to see that. Besides, who says that *we* are consistent?

**It is the wrong question, say others still.** Perhaps a computer could *simulate* a mind completely. But a simulated storm makes nothing wet. Is a simulated understanding a real one? With storms the answer is clearly no. With calculation it is clearly yes: a simulated sum *is* a sum. On which side does thinking fall? That is where the real disagreement lies.

Notice also that the boundaries apply to us in practice. No human being has a universal method for the halting problem, and none of us will find the best seating plan for 50 guests by hard thought.

## How different fields hear the question

| Field | Its version |
|---|---|
| Computer science | Which problems can be solved efficiently? |
| Logic | Which questions can be decided by rule at all? |
| Mathematics | Is there a mechanical way to settle every conjecture? (No.) |
| Cryptography | Which problems are reliably hard? |
| Physics | Does nature allow more powerful computers? |
| Philosophy of mind | Is thinking computing? |
| Logistics, planning | How good a solution can we get in the time available? |

## Words worth keeping

- **Algorithm**: a finite list of steps requiring no judgement.
- **Turing machine**: the simplest machine that can compute whatever is computable.
- **Undecidable**: no algorithm gives the right answer in all cases.
- **Computational complexity**: how the work grows with the size of the problem.
- **P versus NP**: is finding a solution as easy as checking it?
- **Heuristic**: a method that usually works well, without a guarantee.

## What to take away

1. There are two boundaries: the impossible (no recipe exists) and the hopeless (the recipe takes too long).
2. Neither gives way to faster machines. The first does not give way to anything.
3. What counts is how the work *grows*. A better idea beats a better computer.
4. That finding is harder than checking is almost universally believed, and unproved.
5. Whether thought is computation is still open, and depends partly on whether simulating it is the same as having it.

**To think about:** The two numbers whose product is 2,021 are 43 and 47. How long did you look? And how long did it take you to check just now?
