from Task_fun_MC import *
import matplotlib.pyplot as plt
import numpy as np


N = 100
M = 100_000
a = 1
beta = 1

BandList = []
for i in range(M): BandList.append(RubberBand(fill_band(N, a, beta), N, a, beta))


forces_1 = [0.01, 0.05, 0.1]
forces_2 = [0.1, 0.5, 1.0]

fig, ax_2 = plt.subplots(2, 1, sharex=True, height_ratios=[2, 1])
for f in forces_1: 
    histogram(ax_2, BandList, N , a, f)
plt.show()

fig, ax_3 = plt.subplots(2, 1, sharex=True, height_ratios=[2, 1])
for f in forces_2: 
    histogram(ax_3, BandList, N , a, f)

ax_3[0].set_ylim(top=0.15)
plt.show()

