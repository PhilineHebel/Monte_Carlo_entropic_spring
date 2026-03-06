import numpy as np
import matplotlib.pyplot as plt
from math import comb #binomial coefficient 

rng = np.random.default_rng(12345)


class Link:
    def __init__(self, p_plus=0.5):
        self.p_plus = p_plus
        
    def direction(self):
        R = rng.random(1)
        if R > 0.5:
            return 1 #+ direction
        else:
            return 0 #- direction 

class RubberBand:
    def __init__(self, link: Link, N = 100, a = 1):
        self.link = link
        self.N = N
        self.a = a
        self.length = None
    
    def n_positive(self):
        direction_list = []
        for i in range(self.N):
            direction_list.append(self.link.direction())
        return sum(direction_list)
    
    def length_L(self):
        self.length = self.a*(2*self.n_positive() - self.N)
        return self.length



def exact_distribution(N,n):
    bin_coeff = comb(N,n)
    P_L = bin_coeff/(2**N)
    return P_L

#link = Link()
#print(RubberBand(link).length_L())
M = 1e6



    
