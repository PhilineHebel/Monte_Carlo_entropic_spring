import numpy as np 
import os
from classes import *

#----------------------------
# Compute p_plus
#----------------------------

def p_plus(rb): 
    p_p = (0.5 * (1 + np.tanh(rb.beta * rb.f * Link().a)))
    p_m = 1 - np.array(p_p)
    return p_p 

#----------------------------
# Compute and plot the mean extension 
#----------------------------

def mean_extension(lengths, M):
    m_ext = 1/M * sum(lengths)
    diff = [(l - m_ext)**2 for l in lengths]
    sigma = np.sqrt(sum(diff)/len(lengths))
    return m_ext, sigma 


def plot_mean_ext(forces, M, ax= None, k_eff = None, k_theory = None):
    mean_ex = []
    std_dev = []
    theory_ext = []
    for f in forces: 
        MonteCarlo_biased(f, M)
        L = np.loadtxt(f"RubberBandLengths/Lengths_force_{f:.3f}.txt")
        m_ext, sigma = mean_extension(L, M)
        mean_ex.append(m_ext)
        std_dev.append(sigma)
        thY = theory2(f)
        theory_ext.append(thY)
    lower_bound = np.array(mean_ex) - np.array(std_dev)
    upper_bound =  np.array(mean_ex) + np.array(std_dev)
    if ax is not None:
        ax.plot(forces, mean_ex, marker = "o", linestyle = "None", label = 'MC solution')
        ax.plot(forces, theory_ext, ls = '--', lw = 3, label = 'analytic solution')
        ax.fill_between(forces, lower_bound, upper_bound, label=r'$\sigma$', facecolor='grey', alpha=0.4)
        ax.text(0.05,145, rf'$k_{{eff}}$ = {k_eff:.4f}, $k_{{th}}$ = {k_theory}')
        ax.legend()
        ax.set_xlabel('force')
        ax.set_ylabel(r'$\langle L \rangle$')
        ax.set_ylim(-12, 155)
        ax.set_xlim(0, 2.5)

    return mean_ex

#----------------------------
# Analytic solution
#----------------------------
def theory2(force):
    N = RubberBand().N
    beta = RubberBand().beta # might be an issue 
    a = Link().a
    return N*a*np.tanh(beta*force*a)

#----------------------------
# Monte Carlo simulate biased sample 
#----------------------------

def MonteCarlo_biased(force, M, method='RB'):
    N = 100

    if method == 'RB': 
        rb = RubberBand(f=force)
        p_plus_b = p_plus(rb)
        l_biased = Link(p_plus=p_plus_b)

        path = f"RubberBandLengths/Lengths_force_{force:.3f}.txt"
        os.makedirs("RubberBandLengths", exist_ok=True)
        if os.path.exists(path) == False:
            rb_list_b = [RubberBand(link=l_biased, f=force) for _ in range(M)]
            lengths_b = [rb.L() for rb in rb_list_b]
            np.savetxt(path, lengths_b, fmt="%d") #fmt="%d" forces integer output
            print(f"Monte Carlo simulated rubber band lengths for force {force:.3f} were generated and saved in {path}.")

    elif method == 'CRB': 
        rb = CorrelatedRubberBand(f=force)
        p_plus_b = p_plus(rb)
        l_biased = Link(p_plus=p_plus_b)

        path_l = f"CorrelatedRubberBand/Lengths_force_{force:.3f}.txt"
        path_s = f"CorrelatedRubberBand/S_force_{force:.3f}.txt"
        os.makedirs("CorrelatedRubberBand", exist_ok=True)
        os.makedirs("CorrelatedRubberBand", exist_ok=True)
        if os.path.exists(path_l) == False:
            rb_list_b = [CorrelatedRubberBand(link=l_biased, f=force) for _ in range(M)]
            lengths_b = [rb_i.L() for rb_i in rb_list_b]
            s_i = [rb_i.s for rb_i in rb_list_b]
            np.savetxt(path_l, lengths_b, fmt="%d") #fmt="%d" forces integer output
            np.savetxt(path_s, s_i, fmt="%d") 
            print(f"Monte Carlo simulated correlated rubber band lengths for force {force:.3f} were generated and saved in {path_l}.")
            print(f"Monte Carlo simulated correlated rubber band lengths for force {force:.3f} were generated and saved in {path_s}.")


#----------------------------
# Linear fitting 
#----------------------------

def lin_fit(x,y,f_max, ax = None):
    mask = x < f_max
    coeff = np.polyfit(x[mask], y[mask], 1)
    k,m = coeff
    if ax is not None: 
        ax.plot(x, k*x + m, label = 'linear fit')
        ax.legend()
    return coeff


forces = np.linspace(0, 2.5, 50)
ext = plot_mean_ext(forces, M=5000)
a, _ = lin_fit(forces, np.array(ext), f_max=0.5)
k_eff = 1/a
k_theory = 1 / (RubberBand().beta * RubberBand().N * Link().a**2)
print(f'From fitting: k_eff = {k_eff:.4f} \nFrom theory: k_theoy = {k_theory}')


#----------------------------
# Simulation for Task4
#----------------------------

MonteCarlo_biased(-0.1, M=100_000, method='CRB')
MonteCarlo_biased(0.15, M=100_000, method='CRB')

