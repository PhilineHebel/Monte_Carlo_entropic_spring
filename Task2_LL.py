import numpy as np 
from Task1_LL import *

#---------------------
# Compute weights
#---------------------

def weights(f, rb_list=rb_list): 
    weights = [rb.boltzmann_weight(f) for rb in rb_list]
    return np.array(weights)  # shape(M,f)


#---------------------
# Plot weighted histograms
#---------------------

def weighted_histograms(f_vals):  
    fig, ax = plt.subplots(2, 1, sharex=True, height_ratios=[2, 1])
    for f in f_vals: 
        wgt = weights(f, rb_list)
        plot_incl_chi2(ax, lengths5, wgt, f)   # use rb.length()
    plt.show()



f_small = [0.01, 0.05, 0.1]
f_large = [0.1, 0.5, 1.0]

weighted_histograms(f_small)
weighted_histograms(f_large)


#--------------------
# Number of effective samples
#--------------------

def muEff(f, rb_list=rb_list):
    ws = weights(f, rb_list) # shape (M, f)
    sumw = ws.sum(axis=0)    # shape (f,)
    wTilde = ws / sumw       # shape(M, f)
    return 1./np.sum(wTilde**2, axis=0)

def plot_muEff(rb_list=rb_list): 
    f = np.linspace(0,0.4,100)
    fix, ax = plt.subplots()
    mu_eff = muEff(f, rb_list)/M 
    ax.plot(f, mu_eff)
    ax.set_xlabel('f')
    ax.set_ylabel(r'$\mu_{Eff}$ / M')
    plt.show()

plot_muEff()
