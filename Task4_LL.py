import numpy as np
from Task1_LL import * 

class CorrelatedRubberBand(RubberBand):

    def boltzmann_weight(self, J): 
        if not self.s:
            self.simulate()
        s_i = np.array(self.s[:-1])
        s_i_plus_one = np.array(self.s[1:])
        s_sum = sum(s_i * s_i_plus_one)
        
        return np.exp(self.beta * J * s_sum)