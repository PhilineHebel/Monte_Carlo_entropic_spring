# Project Documentation

by: Marie-Philine Hebel,  Martin Cloven & Lena Emily Linsner

## Abstract
These simulations revolve around creating a rubber band in one dimension and using Monte Carlo methods to estimate the distribution of how its length would change when a force is applied along either the + or - direction.

## Theory

When the rubber band is not effected by any forces we can describe the probability distribution $P(L)$ for the length of the rubber band for a given link length $a$ and number $N$ of links in each band to be:
$$
P(L) =
\Omega(N,n)/2^N
$$
with the binomial coefficient
$$
\Omega(N,n) = 
\dfrac{N!}{n!(N - n)!}.
$$
To calculate the length $L$ of the rubber band we use the relation between its total number of links $N$ and number of links pointing in the + direction $n$:
$$
L = 
a(2n - N).
$$
When adding forces into the system, each force $f$ is described as:
$$
f = 
\dfrac{k_BT}{Na^2}L
$$
where $k_B$ is the Boltzmann constant, $T$ is the temperature and $L$ is the total length of the rubber band. 


For a rubber band with no forces applied to it, the likelyhood that a link faces either the + or - direction is 50 %. When a force is applied this likelyhood changes to:
$$
p_+(f) = 
\dfrac{1}{2}(1+\tanh(\beta fa))
$$
with $\beta = (1/k_BT)$. 

To calculate the average length $\langle L \rangle (f)$ of $M$ randomly generated rubberbands at a force $f$ we use:
$$
\langle L \rangle (f) = 
\dfrac{1}{M} \sum_i^M L_i(f).
$$

The mean can also be calculated analytically from:
$$
\langle L \rangle (f) =
N a \tanh(\beta f a)
$$
where if applied forces are close to 0, its Taylor expansion
$$
\langle L \rangle (f) \approx 
\dfrac{Na^2}{k_BT}f
$$
can instead be used.
For the Monte Carlo solution, its standard deviation $\sigma$ is given by:
$$
\sigma = \sqrt{\dfrac{1}{M} \sum_{i=1}^M\left(L-\langle L \rangle \right)^2}, \quad \text{where} \quad
\langle L \rangle = \dfrac{1}{M}\sum_{i=1}^M L_i.
$$

The energy of a rubber band with a given length $L$ and a constant force $f$ applied to it is given by
$$
E(L) = E_0  - fL,
$$
where $E_0$ is the internal energy of the band. 

In real polymers, each link is affected by its nearest neighbours, as they tend to align with each other. This can be described using a stiffness or rigidity $J$ and changing the expression of the energy of a given microstate accordingly. Here, a large $J$ means nearest neighbours tend to align with each other, as this is energetically favoured. 

Introducing a term $s_i$, where $s_i$ = -1 for a link in the - direction, and $s_i$ = 1 for a link in the + direction, the energy corrected by nearest neighbour interaction becomes:
$$
E(L) = E_0  - fL -J \sum_{i=1}^N s_is_{i+1}, \quad \text{where } L = a \sum_{i=1}^N s_i \quad .
$$

## Rediscovering Hooke's law with Monte Carlo 

To simulate a rubber band a `Link` and a `RubberBand` class are created. It is defined that each rubber band consists of 100 links that can each either point in the positive or in the negative direction. 
The probability for each direction is 50 %, which is implemented by employing numpy's ramdom number generator.

The unbiased distribution and the theoretical curve can be seen in the figure below:

![unbiased_distribution](plots/unbiased_distribution.png)
*Figure: Theoretical curve and unbiased histogram of Monte Carlo sampled rubber band lengths.*

This was plotted for a sample size of $M = 1,000,000$. The ratio plot shows the deviation from the theoretical curve. It is visible that this is greatest when the sample size for that specific length is the smallest. For these bins a small variation has greater impact. 

A clear correlation between theoretical curve and the Monte Carlo generated distribution is visible. 

### Pulling with a force 

If a small pulling force is applied on the right, this can be simulated by reweighting the unbiased sample. A weight of $$w(\text{microstate}) = e^{\beta f L}, ~~~~~ \beta = \frac{1}{k_B T}$$
is assigned to each microstate. This equips positive lengths with an increasingly greater weight. \
The theoretical curve is given by 
$$P_f(L) = \frac{\Omega (N,n) e^{\beta f L}}{Z(f)}, ~~~~~ Z(f) = \sum_L \Omega (N,n) e^{\beta f L}. $$
The resulting distributions are displayed below:

![weighted_distribution_small_f](plots/weighted_distribution_small_f.png)
*Figure: Theoretical curves and reweighted histogram of Monte Carlo sampled rubber band lengths for small forces.*

Generally, the effective sample size $$\mu_{eff} = \frac{1}{\sum_i \tilde w_i ² }\text{   with:   } \tilde w_i = \frac{w_i}{\sum_j w_j}$$ will decrease. This can be seen in the figure below:

![sample size](plots/sample_size_ratio.png)
*Figure: Sample size ratio of the original sample size and the effective sample size $\mu_{eff}$ after reweighing.*

For greater forces there will be very little overlap between the unbiased and the biased distribution. \
Since the sample size approches zero rapidly for forces greater than ~ 0.1 the reweighing technique fails for greater forces. This is visible in the figure below, where the theoretical and simulated distributions no longer align. 

![weighted_distribution_large_f](plots/weighted_distribution_large_f.png)
*Figure: Theoretical curves and reweighted histogram of Monte Carlo sampled rubber band lengths for large forces.*

### Direct Simulation 

For greater forces a direct simulation has to be used. The simulated rubber bands are generated with a probability for a link to point in the positive direction of 
$$p_+(f) = \frac{w_+}{w_+ + W_-} = \frac{1}{2}(1 + \tanh (\beta f a)).$$

The mean extention (or length) for a sample size of $M = 5000$ was computed for various forces between 0 and 2.5. This can be seen below.

![mean_length_vs_force](plots/mean_length_vs_force.png)
*Figure: Mean extention for various lengths. This is compared to the analytical solution and to the linear approximation (Hooke's law). The standard deviation shows the spread of the length distribution.*

It can be seen that the simulated mean lengths align well with the analytical solution. Hooke's law is a good approximation up to a force of approximately $f = 0.5$. \
From the spandard deviation it is visible that the spread of lengths in one sample decreases for increasing force. This is the case because the probability for greater lengths increases with force.  

### Introducing nearest-neighbor corrections

As we take nearest-neigbour interactions into account, the Boltzmann weight is adapted to: 
$$w(\text{microstate}) = e^{\beta (f L+J \sum_{i=1}^{N-1}s_is_{i+1})}, ~~~~~ \beta = \frac{1}{k_B T}.$$

Introducing a stiffness parameter $J$ enhances the applied force: For a negative force, the greater $J$, the more the $P(L)$ distribution of the biased and reweighted samples shifts to the left, as shown in the figure below. 

![corr_rb_weighted_neg_force](plots/corr_rb_weighted_neg_force.png)
*Figure: Reweighted histograms for a biased MC sample ($f = -0.1$) for different values of $J>0$.*

The opposite is true for a positive force, where the distribution shifts to the right, as shown below. 

![corr_rb_weighted_pos_force](plots/corr_rb_weighted_pos_force.png)
*Figure: Reweighted histograms for a biased MC sample ($f = 0.15$) for different values of $J>0$.*

For both negative and positive applied forces we also see a broadening of the distribution for increased values of $J$. \
In general, we see that for large $J$, the reweighted distribution breaks down as just a single bin is filled. This is also illustrated by plotting $\mu_{eff} / M$ vs $J$: Similar to what has been shown when reweighting a unbiased simulation for $f$ happens for reweighting an uncorrelated set of samples for $J$. For $J~0.1$, the reweighting breaks down rapidly, as shown in the plot below. 

![corr_rb_sample_size_ratio_pos_force](plots/corr_rb_sample_size_ratio_pos_force.png)
*Figure: Sample size ratio of the effective sample size and $M$ for a positive force. For a negative force, the plot is comparable.*

This can be interpreted as most/all of the links aligning for large enough $J$, as this becomes energetically the most favorable state. As $J$ increases, the domains with aligning neighbours become larger, until a maximum alignment is achieved, i.e. all segments pointing left (for a negative force) or right (for a positive force). 

