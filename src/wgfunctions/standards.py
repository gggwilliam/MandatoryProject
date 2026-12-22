#standards

import numpy as np

class Uniform:
    def __init__(self, low: float, high: float) -> None:
        self.low = low
        self.high = high

    def sample(self, rng: np.random.Generator) -> float:
        return rng.uniform(self.low, self.high)

class Poisson:
    def __init__(self, lam: float) -> None:
        self.lam = lam

    def sample(self, rng: np.random.Generator) -> int:
        return rng.poisson(self.lam)
