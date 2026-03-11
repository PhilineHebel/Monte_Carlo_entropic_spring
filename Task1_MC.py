import matplotlib.pyplot as plt
import numpy as np
from scipy.special import binom 

rng = np.random.default_rng(12346)

class Link:
    def __init__(self, direction, a):
        self.a = a
        self.d = direction

            
class RubberBand:
    def __init__(self, band_links, N, a):
        self.band_links = band_links
        self.N = N
        self.a = a

    def length(self):
        sum = 0
        for link in self.band_links:
            #print("link: ", link)
            if(link.d == 1): sum += 1
            else: sum -= 1
        return sum * self.a
    


def microstates(L, N, a):
    n = int((L/a + N) / 2) 
    omega = binom(N,n)
    return omega

def theory(L, N, a, f):
    f = 0
    beta = 1

    if (L/a + N) % 2 == 0: 
        omega = microstates(L,N,a)
        if not f: 
            P = omega / 2**N
        else: 
            Z = sum(microstates(l,N,a) * np.exp(beta*f*l) for l in range(-N, N + 1, 2))
            P = omega * np.exp(beta*f*L) / Z
    else: 
        P = 0 
    return P

def histogram(axs, mcSamples, N , a, f=0):
    # Allowed values gives our bins
    dx = 2
    vals = [i * dx for i in range(-int(N/2), int(N/2) + 1)]

    # Put the bin edges half-way between x-values
    edges = [v - dx/2 for v in vals]
    edges.append(vals[-1] + dx/2)

    # Make a histogram of the result
    counts, _ = np.histogram(mcSamples, bins = edges)

    # Normalize the histogram
    Pmc = counts / counts.sum()

    # The theory baseline is calculated above
    yTh = [theory(L, N, a, f=f) for L in vals]

    # Make the ratio mc/th for plotting
    ratio = [mc / th for mc, th in zip(Pmc,yTh)]

    # Make a chi2 test
    chi2 = 0
    ndf = 0
    for mc, th in zip(counts,yTh):
        pth = len(mcSamples) * th # calculate chi2 on counts. rescale th value
        if pth > 5: # guard against (almost) empty bins
            chi2 += (mc - pth)**2 / pth
            ndf += 1
    ndf -= 1 # here you would subtract 1 per parameter, one for the normalization

    # Do the plotting
    # Make the top plot
    axs[0].step(vals, Pmc, where='mid',label='Monte Carlo')
    axs[0].plot(vals, yTh, color='black', label='Exact solution')
    # Make the ratio plot
    axs[1].step(vals, ratio, where='mid')
    axs[1].plot(vals, [1 for _ in vals], color='black')
    axs[1].set_ylim(0.8, 1.2)
    # Put the chi2 on the plot
    s = f"{chi2/ndf:.4f}"
    axs[0].text(0.12,0.92, r"$\chi^2/$ndf = "+s, horizontalalignment='center',
                verticalalignment='center', transform=axs[0].transAxes)

    axs[1].set_ylabel(r"Ratio MC/exact")
    axs[0].legend()

    plt.show()



def fill_ban(N, a):

    links_in_band = []

    for i in range(N):
        R = rng.random()
        if(0.5 < R): direction = 1
        else: direction = -1

        links_in_band.append(Link(direction, a))
    return links_in_band



N = 100
M = 100_000
a = 1

BandList =[]
all_BandLengths = []

for i in range(M): BandList.append(RubberBand(fill_ban(N, a), N, a))
for i in range(M): all_BandLengths.append(BandList[i].length())

fig1, ax_1 = plt.subplots(2, 1, sharex=True, height_ratios=[2, 1])
histogram(ax_1, all_BandLengths, N , a)

plt.show()


#print("len(links_in_band): ", len(links_in_band))
#print("len(BandList): ", len(BandList))

#plt.scatter(2, 1, sharex=True, height_ratios=[2, 1])