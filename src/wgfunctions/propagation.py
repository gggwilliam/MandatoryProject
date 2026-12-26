import numpy as np
from collections.abc import Callable
import inspect
from wgfunctions.kinds import RandomInput

#rng = np.random.default_rng(42)

def propagation(rng: np.random.Generator, inputs: list[RandomInput], f: Callable, n: int) -> np.ndarray:
    """
    Description: 
        This function takes a list of RandomInput objects as inputs, 
        samples from each of them and computes a function f n times on these distributions. 
        It also takes a random generator
        for distributions in need of such. It does so by using pre-defined classes
        that samples correctly given the type of distribution. 
        
    Args:
        rng (np.random.Generator): random generator for distributions in need of such
        inputs (list[RandomInput]): list of RandomInput objects, e.g.
            [Normal(0.0, 1.0), Poisson(1.0)].
        f (callable): function to compute on the drawn distributions
        n (int): number of times to compute f on the drawn distributions

    Returns:
        np.ndarray: of results of f computed on the drawn distributions

    Raises:
        TypeError: if the number of inputs does not match the number of parameters of f
        ValueError: if n is not a positive integer

    Example:
        >>> def f(x,y):
        >>>     return x*np.exp(-y)
        >>> inputs = [
        >>>     (Normal(0.0, 1.0), # X is Normal with mean 0 and sigma 1
        >>>     (Poisson(1.0), # Y is Poisson with mean 1]
        >>> propagation(rng, inputs, f, 5)
        >>> returns [ 0.01517097 -0.38258877  0.03736276  0.94056472 -0.71774573]     
        """
    if not len(inputs) == len(inspect.signature(f).parameters):
        raise TypeError(f"Function takes {len(inspect.signature(f).parameters)} parameters "
                        f"but {len(inputs)} was given")
    if not isinstance(n, int) or n <= 0:
        raise ValueError(f"n must be a positive integer")
    results = []
    for i in range(n):
        parameters = []
        for input in inputs:
            parameters.append(input.sample(rng))

        results.append(f(*parameters))

    return np.array(results)

#def f(x,y):
#    return x*np.exp(-y)

#inputs = [
#    ("normal", 0.0, 1.0), # X is Normal with mean 0 and sigma 1
#    ("poisson", 1.0), # Y is Poisson with mean 1
#]

#print(propagation(rng, inputs, f, 5))

#for i in range(len(inputs)):
#        if inputs[i][0] == 'constant':
#            parameters.append(np.full(n, inputs[i][1]))
#        elif inputs[i][0] == 'normal':
#            parameters.append(rng.normal(inputs[i][1], inputs[i][2], size=n))
#        elif inputs[i][0] == 'poisson':
#            parameters.append(rng.poisson(inputs[i][1], size=n))
#        elif inputs[i][0] == 'empirical':
#            parameters.append(rng.choice(inputs[i][1], size=n))
#        elif inputs[i][0] == 'uniform':
#                parameters.append(rng.uniform(inputs[i][1], inputs[i][2], size=n))
#        else:
#            raise ValueError(f"Unknown distribution: {inputs[i][0]}")