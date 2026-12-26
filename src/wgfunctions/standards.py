#standards

#Pseudocode: ill implement some of the standard 
#distributions, uniform, poisson, and normal as asked. 
#Ill make sure they sample correclty according to their type. 

import numpy as np

class Uniform:
    def __init__(self, low: float, high: float) -> None:
        """Initializes uniform distribution
        
        Args:
            low (float): lowest value
            high (float): highest value
            
        Returns:
            None
            
        Raises:
            None
            
        Example: 
            experiment_A = Uniform(0,1)
            >>> 
            
        """
        self.low = low
        self.high = high

    def sample(self, rng: np.random.Generator) -> float:
        """Samples from a uniform distribution
        
        Args: 
            rng (np.random.Generator): random number generator
            
        Returns:
            float: a random number from the distribution
            
        Example:
            experiment_A.sample(rng)
            >>> 0.5

        """
        return rng.uniform(self.low, self.high)

class Poisson:
    
    def __init__(self, lam: float) -> None:
        """Initializes poisson distribution
                    
        Args:
            lam (float): mean of poission
                        
        Example: 
            experiment_A = Poisson(1)
            >>> 
                        
        """
        self.lam = lam

    def sample(self, rng: np.random.Generator) -> int:
        """Samples from a poisson distribution
                
        Args: 
            rng (np.random.Generator): random number generator
                    
        Returns:
            int: a random number from the distribution
                    
        Example:
            experiment_A.sample(rng)
            >>> 2
        
        """
        return rng.poisson(self.lam)

class Normal:
    def __init__(self, mean: float, std: float) -> None:
        """Initializes normal distribution
                            
        Args:
            mean (float): mean of the normal distribution
            std (float): the standard deviation of the normal distribution
                                
        Example: 
            experiment_A = Normal(9.2, 2.1)
            >>> 
                                
        """
        self.mean = mean
        self.std = std

    def sample(self, rng: np.random.Generator) -> float:
        """Samples from a normal distribution
                        
        Args: 
            rng (np.random.Generator): random number generator
                            
        Returns:
            float: a random number from the distribution
                            
        Example:
            experiment_A.sample(rng)
            >>> 8.9
                
        """
        return rng.normal(self.mean, self.std)

    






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
