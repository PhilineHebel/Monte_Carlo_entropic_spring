from Task_fun_MC import *
import matplotlib.pyplot as plt
import numpy as np


N = 100
M = 100_000
a = 1
f = 3
beta = 1

BandList = []

for i in range(M): BandList.append(RubberBand(fill_band(N, a, beta), N, a, 1))

fig1, ax_1 = plt.subplots(2, 1, sharex=True, height_ratios=[2, 1])
histogram(ax_1, BandList, N , a, f)

plt.show()


#print("len(links_in_band): ", len(links_in_band))
#print("len(BandList): ", len(BandList))

#plt.scatter(2, 1, sharex=True, height_ratios=[2, 1])

'''
git branch
git add Task_fun_MC.py Task1_MC.py Task2_MC.py
git status
git commit -m "Function Name Change"
git push origin Lena_Philine_Martin
'''
