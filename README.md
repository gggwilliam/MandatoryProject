# Xxplo$ivE uncertainty propagation tools for future world leaders

## Why this exists
This package lets you estimate uncertainties using Montecarlo simulation. It solves the problem of deriving monstrous expressions that are not easily derived by eye or brainpower. It allows you to estimate the uncertainties as long as you know from which distributions the parameters come from. Empirical distributions are also possible. Implemented with classes, so no if/else-shite ya hear me! 

## Installation
Download repo and hyperfocus on dat src folder. 
Place it wherever you like (except in the trash bruv). 
Go navigate to that there folder where you done placed dat src and go dive into dat there folder. 
Activate your Conda environment.
Install using dat pip install -e.
DONE.

## Main API
Initialize distributions like 
U = Normal(5, 1) and sample from it by U.sample(rng)
Then you can propagate the uncertainty by propagation(rng, [U], f, n)
RandomInput is the base class. Every other class is implemented with the same blueprint, initialized with the proper values, and then sampled from. 
It gots: 
Constant - ein konstantes verdie.
Empirical - data from actual life.
Model - das Model.
Normal - Gau$$.
Poisson - most toxic distribution.
Uniform - most boring distribution.

DONE.


## Minimal Example

```python
from wgfunctions.standards import Normal, Poisson
from wgfunctions.propagation import propagation
from wgfunctions.kinds import Constant, Empirical, Model
import numpy as np

rng = np.random.default_rng()

def f(a,b):
	return a+b

results = propagation(rng, [Normal(4,1), Poisson(2)], f, 3)

print(results)

```
