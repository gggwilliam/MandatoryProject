#standards

import numpy as np

class Uniform:
    def __init__(self, low: int, high: int) -> None:
        self.low = low
        self.high = high

    def sample(self, rng: np.random.Generator) -> float: