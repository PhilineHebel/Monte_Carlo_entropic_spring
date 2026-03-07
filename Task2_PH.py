from Task1_PH import *

# -------------------
# construct weighted distribution
# -------------------
def three_forces_plot(f1, f2, f3, lengths, fname):
    lengths = np.loadtxt("mc_RubberBandLengths.txt")
    weights1, weights2, weights3 = np.zeros_like(lengths), np.zeros_like(lengths), np.zeros_like(lengths)

    for i,l in enumerate(lengths):
        weights1[i] = RubberBand().weight(f1, l)
        weights2[i] = RubberBand().weight(f2, l)
        weights3[i] = RubberBand().weight(f3, l)

    fig, axs = plt.subplots(2, 1, sharex=True, height_ratios=[2, 1])
    compareTHandMC(axs, lengths, exact_distribution, weights1, f1)
    compareTHandMC(axs, lengths, exact_distribution, weights2, f2)
    compareTHandMC(axs, lengths, exact_distribution, weights3, f3)
    f_path = f"plots/{fname}.png"
    plt.savefig(f_path)
    print("saved", f_path)

#------------------------
# effective sample size 
#------------------------

def mu_eff(lengths, f):
    weights = np.zeros_like(lengths)
    for i,l in enumerate(lengths):
        weights[i] = RubberBand().weight(f, l)
    
    w_tilde = weights / weights.sum()
    return 1/np.sum(w_tilde**2)

def sample_size_ratio_plot(ax, lengths):
    fs = np.linspace(0, 1, 50)
    mus = np.zeros_like(fs)
    for i,f in enumerate(fs):
        mus[i] = mu_eff(lengths, f)
    sample_size_ratio = mus / M
    ax.plot(fs, sample_size_ratio)
    ax.set_xlabel("force")
    ax.set_ylabel(r"$\mu_{eff}$/M")

lengths = np.loadtxt("mc_RubberBandLengths.txt")

if __name__ == "__main__":

    # small force
    f1, f2, f3 = 0.01, 0.05, 0.1
    three_forces_plot(f1, f2, f3, lengths, "weighted_distribution_small_f")

    # intermediate force
    f1, f2, f3 = 0.1, 0.2, 0.3
    three_forces_plot(f1, f2, f3, lengths, "weighted_distribution_intermediate_f")

    #large forces
    f1, f2, f3 = 0.1, 0.5, 1
    three_forces_plot(f1, f2, f3, lengths, "weighted_distribution_large_f")


    # sample size ratio
    fig, axs = plt.subplots(figsize=(5,4))
    sample_size_ratio_plot(axs,lengths)
    f_path = "plots/sample_size_ratio.png"
    fig.savefig(f_path)
    print("saved", f_path)

