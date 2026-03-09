import numpy as np 
from scipy.special import binom 
import matplotlib.pyplot as plt 

#--------------------------
# seed for reproducability 
#--------------------------

rng = np.random.default_rng(12345)

#------------------------
# Initialize classes 
#------------------------

class Link:

    def __init__(self, a = 1, p_plus = 0.5): 
        self.p_plus = p_plus
        self.a = a 

    def direction(self):
        R = rng.random()
        if R <= self.p_plus:
            d = 1
        else: 
            d = 0
        return d


class RubberBand:

    def __init__(self, link: Link, N = 100):  
        self.N = N 
        self.link = link 
        self.structure = None 


    def simulate(self): 
        self.structure = []
        for i in range(self.N): 
            n_p = self.link.direction()
            self.structure.append(n_p)

        return self.structure
    

    def n_plus(self): 
        structure = self.simulate()
        n_plus = sum(structure)

        return n_plus 


    def L(self):
        L = self.link.a * (2 * self.n_plus() - self.N)

        return L
    
    def boltzmann_weight(self, f, L = None): 
        beta = 1   # ?? 
        if L is None: 
            w = np.exp(beta*f*self.L())
        else: 
            w = np.exp(beta*f*L)

        return w


#-------------------------
# Analytical solution 
#-------------------------

def microstates(L, N, a):
    n = int((L/a + N) / 2) 
    omega = binom(N,n)
    return omega

def theory(L, f = None):
    N = RubberBand(Link()).N
    a = Link().a 
    beta = 1

    if (L/a + N) % 2 == 0: 
        omega = microstates(L,N,a)
        if f is None: 
            P = omega / 2**N
        else: 
            Z = sum(microstates(l,N,a) * np.exp(beta*f*l) for l in range(-N, N + 1, 2))
            P = omega * np.exp(beta*f*L) / Z
    else: 
        P = 0 
    return P 


#----------------------------
# Plotting and computing chi^2 / ndf
#----------------------------

def plot_incl_chi2(ax, samples, weights=None, f=None):
    
    # Build the histogram
    # Allowed values gives our bins
    dx = 2
    vals = [i * dx for i in range(-int(N/2), int(N/2) + 1)]

    # Put the bin edges half-way between x-values
    edges = [v - dx/2 for v in vals]
    edges.append(vals[-1] + dx/2)

    # Make a histogram of the result
    counts, _ = np.histogram(samples, bins = edges, weights=weights)

    # Normalize the histogram
    Pmc = counts / counts.sum()

    # The theory baseline is calculated above
    yTh = [theory(L,f=f) for L in vals]

    # Make the ratio mc/th for plotting
    ratio = [mc / th for mc, th in zip(Pmc,yTh)]

    if weights is None: 
        chi2 = 0
        ndf = 0
        for mc, th in zip(counts,yTh):
            pth = len(samples) * th # calculate chi2 on counts. rescale th value
            if pth > 5: # guard against (almost) empty bins
                chi2 += (mc - pth)**2 / pth
                ndf += 1
        ndf -= 1 

    ax1, ax2 = ax[0], ax[1]
    ax1.step(vals, Pmc, where='mid',label='Monte Carlo', fillstyle='none')
    ax1.plot(vals, yTh, color='black', label='Exact solution')
    ax1.set_ylim(0,0.1)
    # Make the ratio plot
    ax2.step(vals, ratio, where='mid', fillstyle='none')
    ax2.plot(vals, [1 for _ in vals], color='black')
    ax2.set_ylim(0.8, 1.2)
    # Put the chi2 on the plot
    if weights is None:
        s = f"{chi2/ndf:.3f}"
        ax1.text(0.12,0.92, r"$\chi^2/$ndf = "+s, horizontalalignment='center',
                    verticalalignment='center', transform=ax1.transAxes)

    ax2.set_ylabel(r"Ratio MC/exact")
    ax1.legend()

    plt.show()

#----------------------------
# Monte Carlo simulation
#----------------------------

if __name__ == '__main__': 

    M = 100_000
    N = 100
    l5 = Link()
    rb5 = RubberBand(l5)

    samples5 = []
    weights = []

    for _ in range(M):
        L = rb5.L()
        samples5.append(L)
        weights.append(rb5.boltzmann_weight(L, 0.1))

    fig1, ax_1 = plt.subplots(2, 1, sharex=True, height_ratios=[2, 1])
    plot_incl_chi2(ax_1, samples5)

    fig2, ax_2 = plt.subplots(2, 1, sharex=True, height_ratios=[2, 1])
    plot_incl_chi2(ax_2, samples5, weights, f=0.1)
