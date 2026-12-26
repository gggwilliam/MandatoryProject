import numpy as np
from typing import Any # import a type hint that allows any kind of variable type
from collections.abc import Callable

#Pseudocode:"
#Ill implement the classes as asked for constant, empirical and model.
#ll make sure they alle sample randomly acording to their specific class

class RandomInput: 
    def sample(self, rng: np.random.Generator) -> Any:
        """Basic class for representing random variables
        
        Args:
            rng: random number generator
            
        Returns: 
            Any
            
        """
        ... # leave unspecified - this is going to be different across different kinds of inputs

class Constant(RandomInput):
    def __init__(self, value: Any) -> Any:
        """Initializes a constant
        
        Args:
            value (Any): the constant you want to set
            
        Returns:
            None
            
        Example:
            U = Constant(0.5)
            >>> 
            
        """
        self.value = value

    def sample(self, rng: np.random.Generator) -> Any:
        """Samples the constant
        
        Args: 
            rng: random number generator
            
        Returns: 
            Any: the constant you set, either float or int
            
        Example:
        U.sample(rng)
        >>> 0.5"""
        return self.value


class Empirical(RandomInput):
    def __init__(self, observations):
        """Initializes empirical distribution
        
        Args:
            observations (list): list of empirical observations
            
        Example:
            U = Empirical([0,3,2,1,4])
            >>>
            
        """
        self.observations = observations

    def sample(self, rng: np.random.Generator) -> Any:
        """Samples randomly from the empirical distribution
        
        Args:
            rng: random number generator
            
        Returns: 
            Any: random value from the observations
            
        Example:
            U.sample(rng)
            >>> 3
    """
        return rng.choice(self.observations)
        

class Model(RandomInput):
    def __init__(self, model: Callable[[np.random.Generator], Any]) -> None:
        """Initializes model distribution
        
        Args:
            model: model function
            
        Example:
            U = Model(f)
            >>>
            
        """
        self.model = model

    def sample(self, rng: np.random.Generator) -> Any:
        """Samples randomly from the model distribution
        
        Args:
            rng: random number generator
            
        Returns:
            Any: a random number from the model distribution
            
        Example:
            U.sample(rng)
            >>> 4
            
        """
        return self.model(rng)