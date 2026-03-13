import numpy as np 
from scipy.special import binom 
import matplotlib.pyplot as plt 
import os

from classes import *

#-------------------------
# Analytical solution
#-------------------------

def microstates(L, N, a):
    n = int((L/a + N) / 2) 
    omega = binom(N,n)
    return omega

def theory(L, f = 0):
    N = RubberBand(Link()).N
    a = Link().a 
    beta = 1

    if (L/a + N) % 2 == 0: 
        omega = microstates(L,N,a)
        if not f: 
            P = omega / 2**N
        else: 
            Z = sum(microstates(l,N,a) * np.exp(beta*f*l) for l in range(-N, N + 1, 2))
            P = omega * np.exp(beta*f*L) / Z
    else: 
        P = 0 
    return P 


#----------------------------
# Length Histograms and computing chi^2 / ndf
#----------------------------

def plot_incl_chi2(ax, lengths, weights=None, f=0, J=0):
    
    # Build the histogram
    # Allowed values gives our bins
    dx = 2
    vals = [i * dx for i in range(-int(N/2), int(N/2) + 1)]

    # Put the bin edges half-way between x-values
    edges = [v - dx/2 for v in vals]
    edges.append(vals[-1] + dx/2)

    # Make a histogram of the result
    counts, _ = np.histogram(lengths, bins = edges, weights=weights)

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
            pth = len(lengths) * th # calculate chi2 on counts. rescale th value
            if pth > 5: # guard against (almost) empty bins
                chi2 += (mc - pth)**2 / pth
                ndf += 1
        ndf -= 1 

    ax1, ax2 = ax[0], ax[1]
    if not J: 
        ax1.step(vals, Pmc, where='mid',label=f'Monte Carlo, f={f}', fillstyle='none')
        ax1.plot(vals, yTh, label=f'Exact solution, f={f}', linewidth = 1)
    if J: 
        ax1.step(vals, Pmc, where='mid',label=f'Monte Carlo, f={f}, J={J}', fillstyle='none')
        ax1.plot(vals, yTh, label=f'Exact solution, f={f}', linewidth = 1)
    ax1.set_ylim(0, np.max(yTh)+0.02)
    # Make the ratio plot
    if f == 0:
        ax2.step(vals, ratio, where='mid', fillstyle='none')
    else:
        ax2.step(vals, ratio, where='mid', fillstyle='none', label = f"f={f}")
        ax2.legend()
    ax2.plot(vals, [1 for _ in vals], color='black', linestyle = "--")
    ax2.set_ylim(0.8, 1.2)
    # Put the chi2 on the plot
    if weights is None:
        s = f"{chi2/ndf:.3f}"
        ax1.text(0.12,0.92, r"$\chi^2/$ndf = "+s, horizontalalignment='center',
                    verticalalignment='center', transform=ax1.transAxes)

    ax2.set_ylabel(r"Ratio MC/exact")
    ax1.legend()


# -----------------------
# generating text file with lengths only when it does not exist yet, unbiased
# -----------------------

M = 1_000_000
N = RubberBand().N
link = Link()

path = f"RubberBandLengths/unbiased_RubberBandLengths.txt"
os.makedirs("RubberBandLengths", exist_ok=True)
if os.path.exists(path) == False:
    lengths = [RubberBand(link).L() for _ in range(M)]
    np.savetxt(path, lengths, fmt="%d") #fmt="%d" forces integer output
    print(f"Monte Carlo simulated rubber band lengths were generated and saved in {path}.")

