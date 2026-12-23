import numpy as np
from typing import Any # import a type hint that allows any kind of variable type
from collections.abc import Callable

class RandomInput:
    """Basic class for representing random variables""" 
    def sample(self, rng: np.random.Generator) -> Any:
        ... # leave unspecified - this is going to be different across different kinds of inputs

class Constant(RandomInput):
    def __init__(self, value):
        self.value = value

    def sample(self, rng: np.random.Generator) -> Any:
        return self.value


class Empirical(RandomInput):
    def __init__(self, observations):
        self.observations = observations

    def sample(self, rng: np.random.Generator) -> Any:
        return rng.choice(self.observations)
        

class Model(RandomInput):
    def __init__(self, model: Callable[[np.random.Generator], Any]) -> None:
        self.model = model

    def sample(self, rng: np.random.Generator) -> Any:
        return self.model(rng)