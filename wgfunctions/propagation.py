import numpy as np
from collections.abc import Callable
import inspect

rng = np.random.default_rng(42)

def propagation(rng, inputs: list, f: callable, n: int) -> list[float]:
    """Docstring
    Description: 
        This function takes a list of distributions as inputs, draws distributons accordingly
        and computes a function f n times on these distributions. It also takes a random generator
        for distributions in need of such.
        
    Args:
        rng: random generator for distributions in need of such
        inputs: list of distributions to draw from, each element is a tuple of the form
            ("distribution_name", param1, param2, ...)
        f: function to compute on the drawn distributions
        n: number of times to compute f on the drawn distributions

    Returns:
        list of results of f computed on the drawn distributions

    Raises:
        TypeError: if the number of inputs does not match the number of parameters of f

    Example:
        >>> def f(x,y):
        >>>     return x*np.exp(-y)
        >>> inputs = [
        >>>     ("normal", 0.0, 1.0), # X is Normal with mean 0 and sigma 1
        >>>     ("poisson", 1.0), # Y is Poisson with mean 1]
        >>> propagation(rng, inputs, f, 5)
        >>> returns [ 0.01517097 -0.38258877  0.03736276  0.94056472 -0.71774573]     
        """
    parameters = []
    if not len(inputs) == len(inspect.signature(f).parameters):
        raise TypeError(f"Function takes {inspect.signature(f).parameters}" 
                        f"but {len(inputs)} was given")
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

def f(x,y):
    return x*np.exp(-y)

inputs = [
    ("normal", 0.0, 1.0), # X is Normal with mean 0 and sigma 1
    ("poisson", 1.0), # Y is Poisson with mean 1
]

print(propagation(rng, inputs, f, 5))