from Task_fun_MC import *
import matplotlib.pyplot as plt
import numpy as np


N = 100
M = 100_000
a = 1
f = 0.1

BandList = []

for i in range(M): BandList.append(RubberBand(fill_ban(N, a), N, a, 1))

fig1, ax_1 = plt.subplots(2, 1, sharex=True, height_ratios=[2, 1])
histogram(ax_1, BandList, N , a, f)

plt.show()


#print("len(links_in_band): ", len(links_in_band))
#print("len(BandList): ", len(BandList))

#plt.scatter(2, 1, sharex=True, height_ratios=[2, 1])
