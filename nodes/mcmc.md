---
id: mcmc
type: method
title: Markov Chain Monte Carlo
level: detail
part_of:
- statistical-inference
requires:
- to: bayesian-inference
  strength: helpful
  why: Sampling posteriors is its most common use in statistics.
- to: law-of-large-numbers
  strength: essential
  why: Averages over the chain converge by an analogous law for Markov chains.
- to: markov-chain
  strength: essential
  why: Samples are the successive states of a Markov chain.
embodies:
- to: approximation
  why: A finite sample stands in for the exact distribution.
related_to:
- to: bayesian-inference
  label: makes practical
  why: It avoids computing the normalising constant of the posterior.
- to: boltzmann-distribution
  label: first used on
  why: The Metropolis algorithm was devised to sample the states of a physical system at a given temperature.
specializes:
- to: monte-carlo
  why: It is Monte Carlo in which the draws come from a Markov chain and are therefore dependent.
---

Draw dependent samples from a distribution that is hard to handle directly, by running a random process whose long-run distribution is the target. It made many realistic Bayesian models computable.
