import numpy as np 
from Task1_LL import *

#---------------------
# Plot weighted histograms
#---------------------


def weighted_histograms(f_vals):  
    fig, ax = plt.subplots(2, 1, sharex=True, height_ratios=[2, 1])
    for f in f_vals: 
        weights = [rb5.boltzmann_weight(f) for rb5 in rb_list]
        plot_incl_chi2(ax, lengths5,weights, f)
    plt.show()



f_small = [0.01, 0.05, 0.1]
f_large = [0.1, 0.5, 1.0]

weighted_histograms(f_small)
weighted_histograms(f_large)

#--------------------
# Number of effective samples
#--------------------
