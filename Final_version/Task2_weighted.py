import numpy as np 
from Task1_unbiased import plot_incl_chi2, M
from classes import *

#---------------------
# Compute weights
#---------------------

def weights(f, lengths): 
    weights = [RubberBand().boltzmann_weight(f, l) for l in lengths]
    return np.array(weights)  # shape(M,f)

def weighted_histograms(ax, f_vals, lengths):  
    for f in f_vals: 
        wgt = weights(f, lengths)
        plot_incl_chi2(ax, lengths, wgt, f)  

#--------------------
# Number of effective samples
#--------------------

def muEff(f, lengths):
    ws = weights(f, lengths) # shape (M, f)
    sumw = ws.sum(axis=0)    # shape (f,)
    wTilde = ws / sumw       # shape(M, f)
    return 1./np.sum(wTilde**2, axis=0)

def plot_muEff(ax, lengths): 
    f = np.linspace(0,0.4,100)
    mu_eff = muEff(f, lengths)/M 
    ax.plot(f, mu_eff)
    ax.set_xlabel('force')
    ax.set_ylabel(r'$\mu_{Eff}$ / M')
 


def run(): #to call from main
    print("Running Task 2, applying weights to unbiased distribution, to simulate applied forces:")
