import numpy as np
from collections.abc import Callable

rng = np.random.default_rng(42)

#n = 10000

x = rng.normal(0.0, 1.0, size=n)
y = rng.poisson(1.0, size=n)



#def f(x: np.ndarray, y: np.ndarray) -> np.ndarray:
#    """Calculate f(x,y) = x * exp(-y)."""
#    return x * np.exp(-y)

#result = f(x,y) 

#inputs = [
    ("normal", 0.0, 1.0),
    ("poisson", 1.0), n
]

#print(inputs[0][1])

def propagation(rng, inputs: list, f: callable, n: int) -> list[float]:
    """Docstring"""
    parameters = []
    if not len(inputs) == len(inspect.signature(f).parameters):
        raise TypeError(f"Function takes {inspect.signature(f).parameters} 
                        but {len(inputs)} was given")
    for i in range(len(inputs)):
        if inputs[i][0] == 'constant':
            parameters.append(np.full(n, inputs[i][1]))
        elif inputs[i][0] == 'normal':
            parameters.append(rng.normal(inputs[i][1], inputs[i][2], size=n))
        elif inputs[i][0] == 'poisson':
            parameters.append(rng.poisson(inputs[i][1], size=n))
        elif inputs[i][0] == 'empirical':
            parameters.append(rng.choice(inputs[i][1], size=n))
    return f(*parameters)
    
    

