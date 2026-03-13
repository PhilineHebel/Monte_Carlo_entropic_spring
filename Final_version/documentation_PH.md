
To simulate a rubber band a `Link` and a `RubberBand` class are created. It is defined that each rubber band consists of 100 links that can either point in the positive or in the negative direction. 
The probability for each direction is 50 %, which is implemented by employing numpy's ramdom number generator.

The unbiased distribution and the theoretical curve can be seen in the figure below:

![unbiased_distribution](plots/unbiased_distribution.png)
*Figure: Theoretical curve and unbiased histogram of Monte Carlo sampled rubber band lengths.*

This was plotted for a sample size of $M = 100,000$. The ratio plot shows the deviation from the theoretical curve. It is visible that this is greatest when the sample size for that specific length is the smallest. For these bins a small variation has greater impact. 

A clear correlation between theoretical curve and the Monte Carlo generated distribution is visible. 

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

For greater forces there will be very little overlab between the unbiased and the biased distribution. \
Since the sample size approches zero rapidly for forces greater than ~ 0.1 the reweighing technique fails for greater forces. This is visible in the figure below, where the theoretical and simulated distributions no longer align. 

![weighted_distribution_large_f](plots/weighted_distribution_large_f.png)
*Figure: Theoretical curves and reweighted histogram of Monte Carlo sampled rubber band lengths for large forces.*

For greater forces a direct simulation has to be used. The simulated rubber bands are generated with a probability for a link to point in the positive direction of 
$$p_+(f) = \frac{w_+}{w_+ + W_-} = \frac{1}{2}(1 + \tanh (\beta f a)).$$

The mean extention (or length) for a sample size of $M = 5000$ was computed for various forces between 0 and 2.5. This can be seen below.

![mean_length_vs_force](plots/mean_length_vs_force.png)
*Figure: Mean extention for various lengths. This is compared to the analytical solution and to the linear approximation (Hooke's law). The standard deviation shows the spread of the length distribution.*

It can be seen that the simulated mean lengths align well with the analytical solution. Hooke's law is a good approximation up to a force of approximately $f = 0.5$. \
From the spandard deviation it is visible that the spread of lengths in one sample decreases for increasing force. This is the case because the probability for greater lengths increases with force.  