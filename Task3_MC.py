from Task_fun_MC import *
import matplotlib.pyplot as plt
import numpy as np


def mean_extension(M, all_Bands):
    sum = 0
    for i in range(M):
        sum += all_Bands[i].L
    return sum / M

def analytic_point(N, a, beta, f):
    return N * a * np.tanh(beta * f * a)

def linear_point(N, a, beta, f):
    return f * beta * N * a**2

def standard_div(N, a, beta, f):
    return np.sqrt((N * a**2)/(np.cosh(beta * f * a)**2))



forces = np.linspace(0, 2.5, 30)
M = 1000
N = 100
a = 1
beta = 1

MC_solution = []
linear_fit = []
analytic_solution = []
std = []
for f in forces:
    BandList = []
    for i in range(M): BandList.append(RubberBand(fill_band(N, a, beta, f), N, a, beta))
    MC_solution.append(mean_extension(M, BandList))
    linear_fit.append(linear_point(N, a, beta, f))
    analytic_solution.append(analytic_point(N, a, beta, f))
    std.append(standard_div(N, a, beta, f))
                
analytic_solution = np.array(analytic_solution)
std = np.array(std)
#plt.plot(MC_solution, forces)
plt.plot(forces, linear_fit, label='linear_fit')
plt.plot(forces, analytic_solution, label='analytic_fit')
plt.fill_between(forces, analytic_solution - std, analytic_solution + std, alpha=0.3, label="±σ")
plt.scatter(forces, MC_solution, label='MC_solution')


plt.xlim(0, 2.5)
plt.ylim(-10, 150)
plt.legend()
plt.show()