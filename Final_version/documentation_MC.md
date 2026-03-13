# Documentation for branch

## Abstract
These simulations revolve around creating a rubber band in 1 dimension and using Monte Carlo methods to estimate the distribution of how its length would change when a force is applied along either the + or - direction.

## Theory

When the rubber band is not effected by any forces we can discribe the probability distribution $P(L)$ for a rubber band by for a given distance $a$ between lengths and number $N$ of links in each band to be:
$$
P(L) =
\Omega(N,n)/2^N
$$
with the binomial coefficient
$$
\Omega(N,n) = 
\dfrac{N!}{n!(N - n)!}.
$$
To calculate the length $L$ of the rubber band we use the relation between it total number of links $N$ and number of links pointing in the + direction $n$ making:
$$
L = 
a(2n - N).
$$
When adding forces into the system where each force $f$ is discribes as:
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

To calculate the average length $\langle L \rangle (f)$ of the randomly calculated rubberbands $M$ we at a force $f$ we calculate over their mean by:
$$
\langle L \rangle (f) = 
\dfrac{1}{M} \sum_i^M L_i(f).
$$

The mean can also by calculated analytically from:
$$
\langle L \rangle (f) =
N a \tanh(\beta f a)
$$
where if applied forces are close to 0, its taylor expansion:
$$
\langle L \rangle (f) \approx 
\dfrac{Na^2}{k_BT}f
$$
can instead by used.
For the Monte Carlo solution, its standard deviation $\sigma$ is given by:
$$
\sigma = \sqrt{\dfrac{1}{M} \sum_{i=1}^M\left(L-\langle L \rangle \right)^2}, \quad \text{where} \quad
\langle L \rangle = \dfrac{1}{M}\sum_{i=1}^M L_i.
$$
<!-- \sigma^2 (L) = \dfrac{Na^2}{\text{cosh}^2(\beta fa)} -->

