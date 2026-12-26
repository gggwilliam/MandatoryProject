# Xxplo$ivE uncertainty propagation tools for future world leaders



## Why this exists
This package lets you estimate uncertainties using Montecarlo simulation. It solves the problem of deriving monstrous expressions that are not easily derived by eye or brainpower. It allows you to estimate the uncertainties as long as you know from which distributions the parameters come from. Empirical distributions are also possible. Implemented with classes, so no if/else-shite ya hear me! 

## Installation
Download src folder. 
Place it wherever you like (except in the trash bruv). 
Go navigate to that there folder where you done placed dat src. 
Activate your Conda environment.
Install using dat pip install -e.
DONE

## Main API
Initialize distributions like 
U = Normal(5, 1) and sample from it by U.sample(rng)
Then you can propagate the uncertainty by propagation(U)
DONE


write a little overview of the main things the user would interact with from your package:
- what is your equivalent of the `RandomInput` blueprint?
- what kinds of inputs do you provide and what do they do?
- what is your propagation function and how does it work?

## Minimal Example
construct a little coding example that shows your user how to quickly get started in practice.
Put it in a code-block to render nicely such as:
"```python
from yourpackage import ...
# your example ...
```"
