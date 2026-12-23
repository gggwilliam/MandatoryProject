import numpy as np
from typing import Any # import a type hint that allows any kind of variable type

class RandomInput:
    """Basic class for representing random variables""" 
    def sample(self, rng: np.random.Generator) -> Any:
        ... # leave unspecified - this is going to be different across different kinds of inputs
