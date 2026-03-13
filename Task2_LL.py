import numpy as np 
from Task1_LL import *

#---------------------
# Compute weights
#---------------------

def weights(rb_list, f = 0, J=0): 
    if not J: 
        weights = [rb.boltzmann_weight(f) for rb in rb_list]
    else: 
        weights = [rb.boltzmann_weight(J) for rb in rb_list]
    return np.array(weights)  # shape(M,f)


#---------------------
# Plot weighted histograms
#---------------------

def weighted_histograms(rb_list, lengths, f_vals=0, J=0):  
    fig, ax = plt.subplots(2, 1, sharex=True, height_ratios=[2, 1])
    if not J: 
        for f in f_vals: 
            wgt = weights(rb_list, f=f)
            plot_incl_chi2(ax, lengths, wgt, f)   
    else: 
        for j in J: 
            wgt = weights(rb_list, J=j)
            plot_incl_chi2(ax, lengths, wgt, f_vals, j)   



#--------------------
# Number of effective samples
#--------------------

def muEff(f, rb_list):       # where f or j are used, respectively!
    ws = weights(rb_list,f) # shape (M, f)
    sumw = ws.sum(axis=0)    # shape (f,)
    wTilde = ws / sumw       # shape(M, f)
    return 1./np.sum(wTilde**2, axis=0)

def plot_muEff(rb_list, M, method='f'): 
    fig, ax = plt.subplots()
    if method == 'f':
        f = np.linspace(0,0.4,100)    
        mu_eff = muEff(f, rb_list)/M 
        ax.plot(f, mu_eff)
        ax.set_xlabel('f')
        ax.set_ylabel(r'$\mu_{Eff}$ / M')
    elif method == 'J':
        j = np.linspace(0,0.4,100)    
        mu_eff = muEff(j, rb_list)/M 
        ax.plot(j, mu_eff)
        ax.set_xlabel('J')
        ax.set_ylabel(r'$\mu_{Eff}$ / M')
    plt.show()


if __name__ == '__main__': 
    f_small = [0.01, 0.05, 0.1]
    f_large = [0.1, 0.5, 1.0]

    weighted_histograms(rb_list, lengths5, f_small)
    weighted_histograms(rb_list, lengths5, f_large)
    plot_muEff(rb_list, M)
