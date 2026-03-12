import numpy as np 
from Task1 import * 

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


def plot_mean_ext(force, M, ax= None, k_eff = None, k_theory = None):
    mean_ex = []
    std_dev = []
    theory_ext = []
    for f in force: 
        _, L = MonteCarlo_biased(f, M)
        m_ext, sigma = mean_extension(L, M)
        mean_ex.append(m_ext)
        std_dev.append(sigma)
        thY = theory2(f)
        theory_ext.append(thY)
    lower_bound = np.array(mean_ex) - np.array(std_dev)
    upper_bound =  np.array(mean_ex) + np.array(std_dev)
    if ax is not None:
        ax.plot(force, mean_ex, label = 'MC solution')
        ax.plot(force, theory_ext, ls = 'dotted', label = 'analytic solution')
        ax.fill_between(force, lower_bound, upper_bound, label=r'$\sigma$', facecolor='grey', alpha=0.4)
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

def MonteCarlo_biased(force, M):
    N = 100

    rb = RubberBand(f=force)
    p_plus_b = p_plus(rb)
    l_biased = Link(p_plus=p_plus_b)

    rb_list_b = [RubberBand(link=l_biased, f=force) for _ in range(M)]

    
    lengths_b = [rb.L() for rb in rb_list_b]

    return rb_list_b, lengths_b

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

'''
if __name__ == '__main__': 

    forces = np.linspace(0, 2.5, 50)
    fig, ax = plt.subplots()
    ext = plot_mean_ext(forces, M=5000, ax=ax)

    a, _ = lin_fit(forces, np.array(ext), f_max=0.5, ax=ax)
    k_eff = 1/a
    k_theory = 1 / (RubberBand().beta * RubberBand().N * Link().a**2)
    ax.text(0.05,145, rf'$k_{{eff}}$ = {k_eff:.4f}, $k_{{th}}$ = {k_theory}')
    print(f'From fitting: k_eff = {k_eff:.4f} \nFrom theory: k_theoy = {k_theory}')
    
    plt.show()
'''