import numpy as np
from Task1_LL import * 
from Task2_LL import * 
from Task3_LL import MonteCarlo_biased 

class CorrelatedRubberBand(RubberBand):

    def boltzmann_weight(self, J): 
        if not self.s:
            self.simulate()
        s_i = np.array(self.s[:-1])
        s_i_plus_one = np.array(self.s[1:])
        s_sum = sum(s_i * s_i_plus_one)

        return np.exp(self.beta * J * s_sum)
    

rb_list_3, lengths_3 = MonteCarlo_biased(0.1, 5000, method='CRB')

j_list = [0.5,1]
weighted_histograms(rb_list_3, lengths5, f_small)