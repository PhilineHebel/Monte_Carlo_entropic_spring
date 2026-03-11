import matplotlib.pyplot as plt
import numpy as np
# Set up the pseudo-random number generator with a seed for reproducibility
rng = np.random.default_rng(12345)

class Link:
    def __init__(self, direction):
        self.d = direction

            
class Rubberband:
    def __init__(self, band_links, N, a):
        self.band_links = band_links
        self.N = N
        self.a = a

    def __len__(self):
        sum = 0
        for link in self.band_links:
            #print("link: ", link)
            if(link.d == 1): sum += 1
            else: sum -= 1
        return np.abs(sum * self.a)
    
N = 100
a = 1
links_in_band = []
for i in range(N):
    R = rng.random()
    if(0.5 < R): direction = 1
    else: direction = -1

    links_in_band.append(Link(direction))


band = Rubberband(links_in_band , N, a)
print("len(links_in_band): ", len(links_in_band))
print("len(band): ", len(band))