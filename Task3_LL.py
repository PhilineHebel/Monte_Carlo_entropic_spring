import numpy as np 
from Task1_LL import * 
from Task2_LL import weighted_histograms, plot_muEff

#----------------------------
# Compute p_plus
#----------------------------

def p_plus(rb): 
    p_p = (0.5 * (1 + np.tanh(rb.beta * rb.f * Link().a)))
    return p_p 

#----------------------------
# Compute and plot the mean extension 
#----------------------------

def mean_extension(lengths, M):
    m_ext = 1/M * sum(lengths)
    diff = [(l - m_ext)**2 for l in lengths]
    sigma = np.sqrt(sum(diff)/len(lengths))
    return m_ext, sigma 


def plot_mean_ext(force, M, ax):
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
    ax.plot(force, mean_ex, label = 'MC solution')
    ax.plot(force, theory_ext, ls = 'dotted', label = 'analytic solution')
    ax.fill_between(force, lower_bound, upper_bound, label=r'$\sigma$', facecolor='grey', alpha=0.4)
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

        rb_list_b = [RubberBand(link=l_biased, f=force) for _ in range(M)]
        lengths_b = [rb_i.L() for rb_i in rb_list_b]
    
    elif method == 'CRB': 
        rb = CorrelatedRubberBand(f=force)
        p_plus_b = p_plus(rb)
        l_biased = Link(p_plus=p_plus_b)

        rb_list_b = [CorrelatedRubberBand(link=l_biased, f=force) for _ in range(M)]
        lengths_b = [rb_i.L() for rb_i in rb_list_b]

    return rb_list_b, lengths_b

#----------------------------
# Linear fitting 
#----------------------------

def lin_fit(x,y,f_max, ax, plot=True):
    mask = x < f_max
    coeff = np.polyfit(x[mask], y[mask], 1)
    k,m = coeff
    if plot is True: 
        ax.plot(x, k*x + m, label = 'linear fit')
        ax.legend()
    return coeff


class CorrelatedRubberBand(RubberBand):

    def boltzmann_weight(self, J): 
        if not self.s:
            self.simulate()
        s_i = np.array(self.s[:-1])
        s_i_plus_one = np.array(self.s[1:])
        s_sum = sum(s_i * s_i_plus_one)

        return np.exp(self.beta * J * s_sum)
    

if __name__ == '__main__': 

    forces = np.linspace(0, 2.5, 50)
    fig, ax = plt.subplots()
    ext = plot_mean_ext(forces, M=5000, ax=ax)

    a, _ = lin_fit(forces, np.array(ext), f_max=0.5, ax=ax)
    k_eff = 1/a
    k_theory = 1 / (RubberBand().beta * RubberBand().N * Link().a**2)
    ax.text(0.05,145, rf'$k_{{eff}}$ = {k_eff:.4f}, $k_{{th}}$ = {k_theory}')
    print(f'From fitting: k_eff = {k_eff:.4f} \nFrom theory: k_theoy = {k_theory}')
    
    rb_list_3, lengths_3 = MonteCarlo_biased(-0.1, M=100_000, method='CRB')

    j_list = [0.05,0.1, 0.15]
    weighted_histograms(rb_list_3, lengths_3, f_vals=-0.1, J=j_list)

    plot_muEff(rb_list_3, M=100_000, method='J')

    plt.show()
