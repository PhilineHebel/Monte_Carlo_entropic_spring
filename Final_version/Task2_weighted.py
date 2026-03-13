import numpy as np 
from Task1_unbiased import plot_incl_chi2, M
from classes import *

#---------------------
# Compute weights
#---------------------

def weights(lengths=0, s_list=0, f=0, J=0, method='f'): 
    if method == 'f': 
        weight_list = [RubberBand().boltzmann_weight(f, l) for l in lengths]
    elif method == 'J': 
        weight_list = [CorrelatedRubberBand().boltzmann_weight(J, s) for s in s_list]
    return np.array(weight_list)  # shape(M,f)


def weighted_histograms(ax, lengths, s_list=0, f_vals=0, J=0, method='f'):
    if method == 'f':   
        for f in f_vals: 
            wgt = weights(lengths=lengths, f=f, method='f')
            plot_incl_chi2(ax, lengths, wgt, f)  
    elif method == 'J':  
        for j in J: 
            wgt = weights(s_list=s_list, J=j, method='J')
            plot_incl_chi2(ax, lengths, wgt, f_vals, j)
        

#--------------------
# Number of effective samples
#--------------------

def muEff(f=0, J=0, lengths=0, s_list=0, method='f'):
    if method == 'f':
        ws = weights(lengths=lengths, f=f, method='f') # shape (M, f)
    elif method == 'J': 
        ws = weights(s_list=s_list, J=J, method='J')
    sumw = ws.sum(axis=0)    # shape (f,)
    wTilde = ws / sumw       # shape(M, f)
    return 1./np.sum(wTilde**2, axis=0)


def plot_muEff(ax, lengths=0, s_list=0, method='f'): 
    if method == 'f': 
        f = np.linspace(0,0.4,100)
        mu_eff = muEff(lengths=lengths, f=f)/M 
        ax.plot(f, mu_eff)
        ax.set_xlabel('force')
        ax.set_ylabel(r'$\mu_{Eff}$ / M')
    elif method == 'J':
        j = np.linspace(0,0.4,100)    
        mu_eff = muEff(s_list=s_list, J=j, method='J')/M 
        ax.plot(j, mu_eff)
        ax.set_xlabel('J')
        ax.set_ylabel(r'$\mu_{Eff}$ / M')
 

def run(): #to call from main
    print("Running Task 2, applying weights to unbiased distribution, to simulate applied forces:")
