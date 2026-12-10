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
    ("poisson", 1.0), n
]

print(inputs[0][1])

def propgation(x: list, y: int) -> list[float]:
    """Docstring"""
    for i in range(len(inputs)):
        if x[i][0] == 'constant':
            param1 = array = np.full(y, x[i][1])
        if x[i][0] == 'normal':
            param1 = rng.normal(x[0][1], x[0][2], size=y)
    
    if x[0][0] == 'poisson':

