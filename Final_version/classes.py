import numpy as np

#--------------------------
# seed for reproducability 
#--------------------------

rng = np.random.default_rng(12345)

#------------------------
# Initialize classes 
#------------------------

class Link:

    def __init__(self, a = 1, p_plus=0.5): 
        self.p_plus = p_plus
        self.a = a 

    def direction(self):
        R = rng.random()
        if R <= self.p_plus:
            d = 1; s = 1
        else: 
            d = 0; s = -1
        return d, s


class RubberBand:

    def __init__(self, link=None, N=100, beta=1, f=0):  
        self.beta = beta
        self.f = f
        self.N = N 
        self.link = link 
        self.structure = [] 
        self.s = []


    def simulate(self): 
        self.structure = []
        self.s = []            
        for i in range(self.N): 
            n_p, s_i = self.link.direction()
            self.structure.append(n_p)
            self.s.append(s_i)

        return self.structure
    

    def n_plus(self): 
        if not self.structure: 
            self.simulate()
        n_plus = sum(self.structure)

        return n_plus 


    def L(self):
        L = self.link.a * (2 * self.n_plus() - self.N)

        return L
    
    def boltzmann_weight(self, f, length):  
        w = np.exp(self.beta*f*length)

        return w
    


class CorrelatedRubberBand(RubberBand):

    def boltzmann_weight(self, J, s): 
        s_i = np.array(s[:-1])
        s_i_plus_one = np.array(s[1:])
        s_sum = sum(s_i * s_i_plus_one)

        return np.exp(self.beta * J * s_sum)