import matplotlib.pyplot as plt 
import numpy as np 

import Task1_unbiased as T1
import Task2_weighted as T2
import Task3_directF as T3


# Loading lengths from text files
lengths = np.loadtxt("RubberBandLengths/unbiased_RubberBandLengths.txt")


# ------------------
# plotting for Task 1; unbiased
# ------------------

fig, axs = plt.subplots(2, 1, sharex=True, height_ratios=[2, 1])
T1.plot_incl_chi2(axs, lengths)
f_path = "plots/unbiased_distribution.png"
fig.savefig(f_path)
print("saved", f_path)


#--------------------
# plotting for Task 2; weighted
#--------------------


f_small = [0.01, 0.05, 0.1]
f_large = [0.1, 0.5, 1.0]

fig, axs = plt.subplots(2, 1, sharex=True, height_ratios=[2, 1])
T2.weighted_histograms(axs, f_small, lengths)
f_path = f"plots/weighted_distribution_small_f.png"
fig.savefig(f_path)
print("saved", f_path)

fig, axs = plt.subplots(2, 1, sharex=True, height_ratios=[2, 1])
T2.weighted_histograms(axs, f_large, lengths)
f_path = f"plots/weighted_distribution_large_f.png"
fig.savefig(f_path)
print("saved", f_path)


# sample size ratio
fig, axs = plt.subplots()
T2.plot_muEff(axs,lengths)
f_path = "plots/sample_size_ratio.png"
fig.savefig(f_path)
print("saved", f_path)


# ------------------
# plotting for Task3; direct forces
# ------------------

#forces = np.linspace(0, 2.5, 50)
fig, axs = plt.subplots()
T3.plot_mean_ext(T3.forces, M=5000, ax=axs, k_eff = T3.k_eff, k_theory= T3.k_theory)
T3.lin_fit(T3.forces, np.array(T3.ext), f_max=0.5, ax= axs)
axs.set_ylim(0,120)
f_path = "plots/mean_length_vs_plot.png"
fig.savefig(f_path)
print("saved", f_path)

