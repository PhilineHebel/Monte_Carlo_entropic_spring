from Task1_PH import *

# -------------------
# calculate p+ from Boltzmann factor for specific force 
#--------------------

def p_plus(f):
    return 0.5 * (1 + np.tanh(RubberBand().beta * f * RubberBand().a))

# ---------------------
# theortical mean L
# ---------------------

def th_mean_L(f):
    mean_L = RubberBand().N * RubberBand().a * np.tanh(RubberBand().beta * f * RubberBand().a)
    return mean_L 

#----------------------
# mean extension and standard deviation
#----------------------

def mean_extension(Ls_at_f):
    M = len(Ls_at_f)
    mean_L = 1/M * sum(Ls_at_f)
    return mean_L

def std_dev(mean_L, Ls_at_f):
    M = len(Ls_at_f)
    mean_Ls = np.full(len(Ls_at_f), mean_L)
    sigma = np.sqrt(sum((Ls_at_f - mean_Ls)**2)/M)
    return sigma

# --------------------
# generating samples & plot
# --------------------
def save_mean_L(f, M):

    mc_lengths = np.zeros(M)

    rband = RubberBand(force = f) 
    link = Link(p_plus=p_plus(rband.force))

    for i in range(M):
        L = RubberBand(link).length_L()
        mc_lengths[i] = L

    # save sampled lengths to file
    np.savetxt(f"RubberBandLengths_at_Forces/Lengths_force_{f:.3f}.txt", mc_lengths, fmt="%d") #fmt="%d" forces integer output

def generate_samples(f_list, M):
    for f in f_list:
        plot_mean_L(f, M)


def plot_mean_L(ax, slope = None, intercept = None):
    f_list = np.linspace(0,2.5, 20)
    f_th_list = np.linspace(0,2.5, 200)
    th_vals = [th_mean_L(f) for f in f_th_list]
    mean_L = np.zeros_like(f_list)
    std = np.zeros_like(f_list)
    for i, f in enumerate(f_list):
        lengths = np.loadtxt(f"RubberBandLengths_at_Forces/Lengths_force_{f:.3f}.txt")
        mean_L[i] = mean_extension(lengths)
        std[i] = std_dev(mean_L[i], lengths)
    
    #ax.errorbar(f_list, mean_L, yerr=std,fmt = "o", capsize= 10, ecolor = "b", label = "Simulation")
    #ax.plot(f_list, mean_L, marker = "o", linestyle = "--")
    #ax.fill_between(f_list, mean_L + std, mean_L - std, facecolor='blue', alpha=0.5)
    #plt.errorbar()
    #ax.plot(f_th_list, th_vals, label = "Theoretical curve")
    ax.set_xlabel("force")
    ax.set_ylabel("mean extension (N)")

    if slope is not None: #add linear fit & shaded standard deviation
        x_vals = np.linspace(0,2.5, 200)
        y_vals = [slope*x + intercept for x in x_vals]
        ax.plot(x_vals, y_vals, label = f"Linear approximation: {slope:.2f}x + {intercept:.2f}")
        ax.plot(f_list, mean_L, marker = "o", linestyle = "--", label = "Simulation")
        ax.fill_between(f_list, mean_L + std, mean_L - std, facecolor='blue', alpha=0.2, label = "Standard deviation")
        ax.set_ylim(0,110)
    else: # add theoretical curve 
        ax.plot(f_th_list, th_vals, label = "Theoretical curve")
        ax.errorbar(f_list, mean_L, yerr=std,fmt = "o", capsize= 5, label = "Simulation")
    
    ax.legend()
    

    


def linear_fit(f_list, ax, plot = False):
    fs = f_list[:5] #from plot, linear in this region
    mean_L = np.zeros_like(fs)
    std = np.zeros_like(fs)
    for i, f in enumerate(fs):
        lengths = np.loadtxt(f"RubberBandLengths_at_Forces/Lengths_force_{f:.3f}.txt")
        mean_L[i] = mean_extension(lengths)
        std[i] = std_dev(mean_L[i], lengths)
    
    slope, intercept = np.polyfit(fs, mean_L, 1)
    x_vals = np.linspace(0, fs[-1], 20)
    y_vals = [slope*x + intercept for x in x_vals]

    if plot is True:
        ax.errorbar(fs, mean_L, yerr=std,fmt = "o", capsize= 10, ecolor = "b", label = "Simulation")
        ax.plot(x_vals, y_vals, label = f"Linear fit: {slope:.2f}x + {intercept:.2f}")
        ax.legend()
    return slope, intercept



if __name__ == "__main__":
    M = 5000
    f_list = np.linspace(0,2.5, 20)
    #generate_samples(f_list, M) #only run once 


    fig, axs = plt.subplots(figsize=(5,4))
    plot_mean_L(axs)
    f_path = "plots/meanL_vs_force.png"
    fig.savefig(f_path)
    print("saved", f_path)

    fig, axs = plt.subplots(figsize=(5,4))
    linear_fit(f_list, axs, plot=True)
    f_path = "plots/effectice_spring_constant.png"
    fig.savefig(f_path)
    print("saved", f_path)

    fig, axs = plt.subplots(figsize=(5,4))
    plot_mean_L(axs, slope = linear_fit(f_list, axs)[0], intercept = linear_fit(f_list, axs)[1])
    f_path = "plots/meanL_vs_force_linfit.png"
    fig.savefig(f_path)
    print("saved", f_path)

    k_eff = 1/linear_fit(f_list, axs)[0]
    k_th = 1/(RubberBand().beta*RubberBand().N*RubberBand().a**2)
    print(f"Effective spring constant: k_eff = {k_eff:.4f}")
    print(f"Theoretical spring constant: k_th = {k_th:.4f}")

    '''
    # make plot: 
    fig, axs = plt.subplots(2, 1, sharex=True, height_ratios=[2, 1])
    compareTHandMC(axs, mc_lengths, exact_distribution)
    f_path = "plots/direct_force_distribution_test.png"
    fig.savefig(f_path)
    print("saved", f_path)
    '''