from Task1_PH import *

# -------------------
# calculate p+ from Boltzmann factor for specific force 
#--------------------

def p_plus(f):
    return 0.5 * (1 + np.tanh(RubberBand().beta * f * RubberBand().a))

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
    sigma = np.sqrt((sum(Ls_at_f - mean_Ls))/M)
    return sigma

def plot_mean_L(f, M):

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




if __name__ == "__main__":
    M = 5000
    f_list = np.linspace(0,2.5, 20)
    #generate_samples(f_list, M) #only run once 

    lengths = np.loadtxt("mc_RubberBandLengths.txt")

    '''
    # make plot: 
    fig, axs = plt.subplots(2, 1, sharex=True, height_ratios=[2, 1])
    compareTHandMC(axs, mc_lengths, exact_distribution)
    f_path = "plots/direct_force_distribution_test.png"
    fig.savefig(f_path)
    print("saved", f_path)
    '''