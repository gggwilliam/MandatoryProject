import numpy as np

rng = np.random.default_rng(42)

n = 10000

x = rng.normal(0.0, 1.0, size=n)
y = rng.poisson(1.0, size=n)



#def f(x: np.ndarray, y: np.ndarray) -> np.ndarray:
#    """Calculate f(x,y) = x * exp(-y)."""
#    return x * np.exp(-y)

#result = f(x,y) 

inputs = [
    ("normal", 0.0, 1.0),
    ("poisson", 1.0),
]

print(inputs[0][0])

#def propgation(x: list) -> list[float]:
#    """Docstring"""
#    if x[0][0] 
