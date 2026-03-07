import numpy as np
import matplotlib.pyplot as plt
from math import comb #binomial coefficient 

rng = np.random.default_rng(12345)

#--------------------------
# Initialize classes 
# ------------------------- 
class Link:
    def __init__(self, p_plus=0.5):
        self.p_plus = p_plus
        
    def direction(self):
        R = rng.random(1)
        if R > 0.5:
            return 1 #+ direction
        else:
            return 0 #- direction 

class RubberBand(Link):
    def __init__(self, N = 100, a = 1):
        self.N = N
        self.a = a
        self.length = None
    
    def n_positive(self):
        direction_list = []
        for i in range(self.N):
            direction_list.append(self.direction())
        return sum(direction_list)
    
    def length_L(self):
        self.length = int(self.a*(2*self.n_positive() - self.N))
        return self.length

# --------------------------
# Histrogran plot function 
# --------------------------

def compareTHandMC(axs, mcSamples, yTh):
    # Build the histogram
    # Allowed values gives our bins
    dx = 1
    lengths = [i * dx for i in range(-100, 101, 2)]

    # Put the bin edges half-way between x-values
    edges = [l - dx for l in lengths]
    edges.append(lengths[-1] + dx)

    # Make a histogram of the result
    counts, _ = np.histogram(mcSamples, bins = edges)

    # Normalize the histogram
    Pmc = counts / counts.sum()

    # theory curve 
    th_points = []
    for L in lengths:
        th_points.append(yTh(L))

    # Make the ratio mc/th for plotting
    ratio = [mc / th for mc, th in zip(Pmc,th_points)]

    # Make a chi2 test
    chi2 = 0
    ndf = 0
    for mc, th in zip(counts,th_points):
        pth = len(mcSamples) * th # calculate chi2 on counts. rescale th value
        if pth > 10: # guard against (almost) empty bins, changing this value significantly changes the chi value!
            chi2 += (mc - pth)**2 / pth
            ndf += 1
    ndf -= 1 # here you would subtract 1 per parameter, one for the normalization

    ax0 = axs[0]
    ax1 = axs[1]

    # Make the top plot
    ax0.step(lengths, Pmc, where='mid',label='Monte Carlo')
    ax0.plot(lengths, th_points, color='black', label='Exact solution')
    ax0.set_ylabel(r"P(L/a)")

    # Make the ratio plot
    ax1.step(lengths, ratio, where='mid')
    ax1.plot(lengths, [1 for _ in lengths], color='black')
    ax1.set_ylim(0.2, 1.8)
    # Put the chi2 on the plot
    s = f"{chi2/ndf:.3f}"
    ax1.text(0.12,0.92, r"$\chi^2/$ndf = "+s, horizontalalignment='center',
                verticalalignment='center', transform=axs[0].transAxes)

    ax1.set_xlabel(r"L/a")
    ax1.set_ylabel(r"Ratio MC/exact")

    ax0.legend()
    fname = f"plots/unbiased_distribution.png"
    fig.savefig(fname)
    print("saved", fname)
    return ax0, ax1

# -----------------------
# Theoretical distribution
# -----------------------

def binomial_coeff(L):
    N = RubberBand().N
    a = RubberBand().a
    
    n = int((L + a*N)/(2*a)) #inverse of length function
    microstates = comb(N, n) # math function that computes the binomial coefficient 
    return microstates

def exact_distribution(L):
    bino_coeff = binomial_coeff(L)
    P_L = bino_coeff/(2**RubberBand().N)
    return P_L

# ------------------------
# Monte Carlo sampling
# ------------------------

M = 1000000
mc_lengths = np.zeros(M)
#link = Link()

for i in range(M):
    L = RubberBand().length_L()
    mc_lengths[i] = L

# save sampled lengths to file
np.savetxt("mc_RubberBandLengths.txt", mc_lengths, fmt="%d") #fmt="%d" forces integer output

# make plot: 
fig, axs = plt.subplots(2, 1, sharex=True, height_ratios=[2, 1])
compareTHandMC(axs, mc_lengths, exact_distribution)


    
