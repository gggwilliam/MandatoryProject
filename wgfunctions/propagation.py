import numpy as np

rng = np.random.default_rng(42)

n = 10000

x = rng.normal(0.0, 1.0, size=n)
y = rng.poisson(1.0, size=n)

inputs = [
    ("normal", 0.0, 1.0),
    ("poisson", 1.0),
]

def f(x,y):
    if x == 'n':
    return x * np.exp(-y)
result = f(x,y) 