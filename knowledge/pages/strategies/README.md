# Strategies

Every page here is written from the entries by `python -m geokb render`.

## accumulation

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`extent_along_direction`](extent_along_direction.md) | primitive | Length of a mask measured along one direction. |
| [`masked_sum`](masked_sum.md) | primitive | Total of a field over the cells of a mask, times the cell area. |
| [`negative_log_likelihood`](negative_log_likelihood.md) | primitive | One number for how badly a set of parameters explains a sample, under a chosen distribution family. |
| [`region_summary`](region_summary.md) | primitive | A few numbers that describe one group of elements, such as where it starts, how many it holds and its largest value. |
| [`sample_maximum`](sample_maximum.md) | primitive | The largest value of a sample. |
| [`sample_mean`](sample_mean.md) | primitive | The average of a sample. |
| [`transect_integrals`](transect_integrals.md) | primitive | Integral of a field along each of several lines drawn across a direction. |
| [`weighted_misfit_cost`](weighted_misfit_cost.md) | primitive | One number for how far a candidate is from the prior and from the observations, each weighted by its error covariance. |

## classification

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`connected_excess_test`](connected_excess_test.md) | algorithm | A name for three steps: mark the cells above k background standard deviations, find the largest group of marked cells that touch, and say yes when it is larger than noise alone makes it in a share α of fields. |
| [`exceeds_reference`](exceeds_reference.md) | primitive | Mark the elements whose value is above a reference value. |
| [`learned_scene_classifier`](learned_scene_classifier.md) | model | A fitted network that says whether a field holds a signal. |
| [`learned_segmentation`](learned_segmentation.md) | model | A fitted network that labels each cell from its neighbourhood. |
| [`peak_exceedance_test`](peak_exceedance_test.md) | algorithm | Say yes when the largest value of the field, in background standard deviations, is above a threshold set so that noise alone crosses it in a share α of fields. |
| [`threshold_above_background`](threshold_above_background.md) | primitive | Mark the cells that stand more than k background standard deviations above the median. |
| [`threshold_mask`](threshold_mask.md) | algorithm | A name for three steps: mark the cells above a threshold, group the marked cells that touch and keep one group, then grow that group by n cells. |

## estimation

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`bootstrap_interval`](bootstrap_interval.md) | algorithm | A name for a loop: draw a new sample from the sample, fit it, and repeat; the spread of the fits is the error. |
| [`empirical_null_quantile`](empirical_null_quantile.md) | primitive | The value a statistic exceeds with probability α when there is no signal, from simulated draws without one. |
| [`empirical_quantile`](empirical_quantile.md) | primitive | The value that a fraction q of a sample lies below. |
| [`ensemble_covariance`](ensemble_covariance.md) | primitive | Error covariance of an analysis, from the spread of an ensemble of analyses. |
| [`inverse_distance_weighting`](inverse_distance_weighting.md) | primitive | Average of the observations, each weighted by a power of its inverse distance to the cell. |
| [`l_moments_fit`](l_moments_fit.md) | primitive | Parameters chosen so that the family's first few L-moments equal those of the sample. |
| [`laplace_covariance`](laplace_covariance.md) | primitive | Error covariance of an estimate, from the curvature of the cost at its minimum. |
| [`learned_interpolator`](learned_interpolator.md) | model | A fitted network that maps sparse observations to a field and its uncertainty, such as 4DVarNet. |
| [`local_optimal_interpolation`](local_optimal_interpolation.md) | algorithm | Optimal interpolation of each cell from its m nearest observations only. |
| [`maximum_likelihood`](maximum_likelihood.md) | algorithm | A name for a loop and one last step: move the parameters downhill on the negative log-likelihood until it stops falling, then read their error from its curvature. |
| [`optimal_interpolation`](optimal_interpolation.md) | primitive | Best linear unbiased estimate of a zero-mean field from noisy point observations, with its error variance. |
| [`posterior_sampling`](posterior_sampling.md) | algorithm | Draw many sets of parameters, each in proportion to how well it explains the sample and how plausible it was beforehand; their spread is the error. |
| [`sample_mean_covariance`](sample_mean_covariance.md) | primitive | Mean and covariance of a set of samples, taken as an estimate of the population they come from. |

## filtering

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`flag_predicate`](flag_predicate.md) | primitive | Keep the elements whose quality flag passes. |
| [`minimum_run_length`](minimum_run_length.md) | primitive | Keep the marked steps of a sequence that sit in a run of at least L marked steps in a row. |
| [`nearest_observations`](nearest_observations.md) | primitive | The m points of a set that lie closest to a given location. |
| [`runs_declustering`](runs_declustering.md) | primitive | From each run of marked steps, keep the one with the largest value. |

## inversion

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`band_ratio_index`](band_ratio_index.md) | primitive | Ratio of an absorbing channel to a reference channel, as a unitless indicator of the absorber. |
| [`cross_sectional_flux`](cross_sectional_flux.md) | algorithm | A name for two steps: integrate the column mass along lines across the plume, then turn the mean mass per length into a source rate with the wind speed. |
| [`descent_update`](descent_update.md) | primitive | Move the candidate downhill along the gradient of the cost, by a quasi-Newton step. |
| [`gauss_newton_update`](gauss_newton_update.md) | primitive | Solve the linearised least-squares problem for the next state. |
| [`ime_flux`](ime_flux.md) | algorithm | A name for three steps: add up the plume's mass, measure the plume's length, and turn mass per length into a source rate with the wind speed. |
| [`iterative_least_squares`](iterative_least_squares.md) | algorithm | A name for a loop of three steps: compute what the instrument would see of the current state, compute how that changes with the state, and solve the linearised problem for the next state; repeat until the fit stops improving. |
| [`linear_amplitude_fit`](linear_amplitude_fit.md) | primitive | Amount of a known signature in each sample, by least squares weighted with a given background covariance. |
| [`matched_filter`](matched_filter.md) | algorithm | A name for two steps: estimate the background's mean and covariance from the samples themselves, then fit the amount of a known signature against that background. |
| [`steady_mass_balance`](steady_mass_balance.md) | primitive | Rate of a steady source from the mass found per unit length downstream and the speed that carries it away. |
| [`variational_assimilation`](variational_assimilation.md) | algorithm | A name for a loop of five steps: run a model forward, compute what the instruments would have seen, score the misfit, carry its gradient back through the model, and update the initial state; repeat until the misfit stops falling. |
| [`variational_assimilation_laplace`](variational_assimilation_laplace.md) | algorithm | A name for two steps: find the best initial state by variational assimilation, then read its error from the curvature of the misfit at that state. |

## matching

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`containment_join`](containment_join.md) | primitive | Pair each point with the outline it falls inside, or with none. |
| [`nearest_neighbour_match`](nearest_neighbour_match.md) | algorithm | Pair each element of one collection with the closest element of another, or with none if the closest is too far. |
| [`upwind_weighted_match`](upwind_weighted_match.md) | algorithm | Pair each element with the candidate that best explains it, scoring every nearby candidate by how far it is and how well it lines up with a given direction of travel. |

## ordering

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`sort_by_key`](sort_by_key.md) | primitive | Put the elements of a collection in order of a value each one carries, largest first. |
| [`top_k_selection`](top_k_selection.md) | primitive | The k elements of a collection with the largest value, in order. |

## simulation

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`model_trajectory`](model_trajectory.md) | model | The states a dynamical model passes through when started from a given initial state. |
| [`resample_with_replacement`](resample_with_replacement.md) | primitive | A new sample of the same size, drawn from the members of the sample with repeats allowed. |

## transformation

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`adjoint_gradient`](adjoint_gradient.md) | primitive | The gradient of the misfit with respect to the initial state, carried back through the model. |
| [`binary_dilation`](binary_dilation.md) | primitive | Grow a mask by n cells in every direction. |
| [`elementwise_difference`](elementwise_difference.md) | primitive | Subtract one collection from another, element by element. |
| [`forward_jacobian`](forward_jacobian.md) | primitive | How much each predicted measurement changes per unit change of each state element. |
| [`gev_return_period`](gev_return_period.md) | primitive | How many blocks pass on average between two block maxima above a level, from the parameters of a generalised extreme value distribution. |
| [`gpd_poisson_return_period`](gpd_poisson_return_period.md) | primitive | How long passes on average between two peaks above a level, from the rate of peaks over a threshold and a generalised Pareto distribution of their excess. |
| [`observation_operator`](observation_operator.md) | primitive | What the instruments would have measured if the state were the model's. |
| [`scale_by_constant`](scale_by_constant.md) | primitive | Multiply every value by one conversion factor. |

## traversal

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`connected_components`](connected_components.md) | primitive | Group the marked elements that touch each other, by visiting neighbours from each unvisited element. |
