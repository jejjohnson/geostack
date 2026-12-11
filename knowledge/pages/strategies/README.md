# Strategies

Every page here is written from the entries by `python -m geokb render`.

## accumulation

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`budget_residual`](budget_residual.md) | primitive | Add up everything that enters, leaves and is stored in a region, and see what is left over. |
| [`count_distinct_sketch`](count_distinct_sketch.md) | algorithm | Estimate how many different values a stream holds, in a few kilobytes, from the longest run of leading zeros seen among their hashes. |
| [`distributed_mean`](distributed_mean.md) | algorithm | A mean over more values than fit in memory: each worker reads its files and returns a sum and a count, and the pairs are added in any order. |
| [`exact_distinct_count`](exact_distinct_count.md) | primitive | Put every value in a hash set and count the set. |
| [`extent_along_direction`](extent_along_direction.md) | primitive | Length of a mask measured along one direction. |
| [`gauss_quadrature`](gauss_quadrature.md) | algorithm | Integrate a smooth function from its values at a few chosen points, placed so that polynomials of high degree come out exact. |
| [`group_by_aggregate`](group_by_aggregate.md) | primitive | Split rows by a key and reduce each group to one row. |
| [`histogram`](histogram.md) | primitive | Count how many values fall in each of a set of bins. |
| [`map_reduce`](map_reduce.md) | algorithm | Apply one function to every piece of a dataset, then combine the results two at a time; with one worker it is a single pass that keeps a running summary. |
| [`masked_sum`](masked_sum.md) | primitive | Total of a field over the cells of a mask, times the cell area. |
| [`negative_log_likelihood`](negative_log_likelihood.md) | primitive | One number for how badly a set of parameters explains a sample, under a chosen distribution family. |
| [`prefix_sum`](prefix_sum.md) | primitive | The running total of a sequence: each output is the sum of everything up to it. |
| [`region_summary`](region_summary.md) | primitive | A few numbers that describe one group of elements, such as where it starts, how many it holds and its largest value. |
| [`running_window_by_prefix_sums`](running_window_by_prefix_sums.md) | algorithm | A reduction over a sliding window from one pass: take the running total once, and each window's value is the difference of two totals. |
| [`sample_maximum`](sample_maximum.md) | primitive | The largest value of a sample. |
| [`sample_mean`](sample_mean.md) | primitive | The average of a sample. |
| [`stitch_patches`](stitch_patches.md) | algorithm | Put processed patches back into one array, blending them where they overlap. |
| [`transect_integrals`](transect_integrals.md) | primitive | Integral of a field along each of several lines drawn across a direction. |
| [`trapezoid_integration`](trapezoid_integration.md) | primitive | Integrate sampled values by joining neighbours with straight lines and adding the areas under them. |
| [`weighted_misfit_cost`](weighted_misfit_cost.md) | primitive | One number for how far a candidate is from the prior and from the observations, each weighted by its error covariance. |
| [`window_aggregate`](window_aggregate.md) | primitive | For each row, reduce the rows near it in some order, and keep every row. |

## classification

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`connected_excess_test`](connected_excess_test.md) | algorithm | A name for three steps: mark the cells above k background standard deviations, find the largest group of marked cells that touch, and say yes when it is larger than noise alone makes it in a share α of fields. |
| [`cusum_change_point`](cusum_change_point.md) | algorithm | Find when the level of a series shifted, by adding up its departures from a reference until the sum crosses a limit. |
| [`density_clustering`](density_clustering.md) | algorithm | Group the points that lie in crowded regions, and leave the points in sparse regions without a label. |
| [`exceeds_reference`](exceeds_reference.md) | primitive | Mark the elements whose value is above a reference value. |
| [`expected_loss_decision`](expected_loss_decision.md) | primitive | Choose the action whose loss, averaged over what might be true, is smallest. |
| [`fixed_threshold_decision`](fixed_threshold_decision.md) | primitive | Act wherever the probability of the event is above one half. |
| [`global_mixture`](global_mixture.md) | primitive | Fit two Gaussians to the values of the whole scene, and give each pixel the posterior probability of the class it most likely belongs to. |
| [`k_means`](k_means.md) | algorithm | Split points into k groups by moving k centres until each point belongs to its nearest centre. |
| [`learned_scene_classifier`](learned_scene_classifier.md) | model | A fitted network that says whether a field holds a signal. |
| [`learned_segmentation`](learned_segmentation.md) | model | A fitted network that labels each cell from its neighbourhood. |
| [`mcnemar_test`](mcnemar_test.md) | primitive | Decide whether two classifiers scored on the same samples differ, from the samples where one is right and the other wrong. |
| [`peak_exceedance_test`](peak_exceedance_test.md) | algorithm | Say yes when the largest value of the field, in background standard deviations, is above a threshold set so that noise alone crosses it in a share α of fields. |
| [`residual_structure_test`](residual_structure_test.md) | algorithm | Decide whether the misfit of a model looks like noise or has a pattern left in it, by testing the residuals for correlation with their neighbours and with the inputs. |
| [`split_based_mixture`](split_based_mixture.md) | algorithm | Cut the scene into tiles, keep the tiles whose histogram holds both classes, fit two Gaussians to their values, and give each pixel the posterior probability of the class it most likely belongs to. |
| [`standard_error_bound_test`](standard_error_bound_test.md) | primitive | Test code that draws random numbers by checking that a statistic of its output lies within a few standard errors of the value it should have. |
| [`threshold_above_background`](threshold_above_background.md) | primitive | Mark the cells that stand more than k background standard deviations above the median. |
| [`threshold_mask`](threshold_mask.md) | algorithm | A name for three steps: mark the cells above a threshold, group the marked cells that touch and keep one group, then grow that group by n cells. |
| [`two_proportion_z_test`](two_proportion_z_test.md) | primitive | Decide whether two groups succeed at different rates, from the share of successes in each. |
| [`union_find`](union_find.md) | algorithm | Keep track of which elements belong together as pairs are joined one at a time, and say whether two are in the same group. |

## estimation

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`binned_detection_fraction`](binned_detection_fraction.md) | primitive | Cut the predictor into bins and give, for each bin, the share of outcomes that were yes. |
| [`blocked_cross_validation`](blocked_cross_validation.md) | algorithm | Estimate how a model will do on new data by holding out whole blocks, in space, in time or by site, and never single samples. |
| [`bootstrap_interval`](bootstrap_interval.md) | algorithm | A name for a loop: draw a new sample from the sample, fit it, and repeat; the spread of the fits is the error. |
| [`cloud_shaped_holdout`](cloud_shaped_holdout.md) | algorithm | Hide observed values in the shapes real gaps take (the cloud mask of another day laid over a clear one), fill them again, and take the misfit there as the error of the gaps. |
| [`cohens_kappa`](cohens_kappa.md) | primitive | How far two raters agree beyond what they would by chance, given how often each uses each label, with an interval from resampling the scenes. |
| [`cubic_spline_interpolation`](cubic_spline_interpolation.md) | algorithm | Draw a smooth curve through known values with a cubic piece between each pair, joined so that slope and curvature have no jumps. |
| [`empirical_null_quantile`](empirical_null_quantile.md) | primitive | The value a statistic exceeds with probability α when there is no signal, from simulated draws without one. |
| [`empirical_quantile`](empirical_quantile.md) | primitive | The value that a fraction q of a sample lies below. |
| [`empirical_variogram`](empirical_variogram.md) | algorithm | Measure how unlike two values of a field are as a function of how far apart they were taken. |
| [`ensemble_covariance`](ensemble_covariance.md) | primitive | Error covariance of an analysis, from the spread of an ensemble of analyses. |
| [`eof_reconstruction`](eof_reconstruction.md) | algorithm | Fill the gaps of a stack of images with a few patterns in space and time: start the gaps at the mean, take the leading patterns of the whole stack, put back what they give in the gaps, and repeat until the gaps stop changing; the number of patterns is the one that best predicts values held out. |
| [`exponential_smoothing`](exponential_smoothing.md) | primitive | Follow a series with an average that gives each older value a fixed fraction less weight. |
| [`grid_convergence_test`](grid_convergence_test.md) | algorithm | Measure the order of a numerical scheme by running it on finer and finer grids against a known answer, and reading the slope of the error. |
| [`importance_sampling`](importance_sampling.md) | algorithm | Estimate an average over one distribution from draws of another, by weighting each draw by how much more likely it is under the first. |
| [`inverse_distance_weighting`](inverse_distance_weighting.md) | primitive | Average of the observations, each weighted by a power of its inverse distance to the cell. |
| [`l_moments_fit`](l_moments_fit.md) | primitive | Parameters chosen so that the family's first few L-moments equal those of the sample. |
| [`laplace_covariance`](laplace_covariance.md) | primitive | Error covariance of an estimate, from the curvature of the cost at its minimum. |
| [`learned_interpolator`](learned_interpolator.md) | model | A fitted network that maps sparse observations to a field and its uncertainty, such as 4DVarNet. |
| [`linear_error_propagation`](linear_error_propagation.md) | primitive | Carry the uncertainty of inputs to an output through the slope of the function that joins them. |
| [`linear_interpolation`](linear_interpolation.md) | primitive | Estimate a value between two known ones by drawing a straight line between them. |
| [`local_optimal_interpolation`](local_optimal_interpolation.md) | algorithm | Optimal interpolation of each cell from its m nearest observations only. |
| [`logistic_regression`](logistic_regression.md) | algorithm | Fit the probability of a yes-or-no outcome as an S-shaped function of one predictor, from many outcomes at known values of it. |
| [`maximum_likelihood`](maximum_likelihood.md) | algorithm | A name for a loop and one last step: move the parameters downhill on the negative log-likelihood until it stops falling, then read their error from its curvature. |
| [`median_and_mad`](median_and_mad.md) | primitive | The middle value of a sample, and a spread taken from the middle of the distances to it, which a few extreme members cannot move. |
| [`median_filter`](median_filter.md) | algorithm | Replace each cell by the middle value of its neighbourhood. |
| [`monte_carlo_estimate`](monte_carlo_estimate.md) | algorithm | Estimate an average over a distribution by averaging over random draws from it. |
| [`monte_carlo_propagation`](monte_carlo_propagation.md) | algorithm | Carry the uncertainty of inputs to an output by drawing inputs, pushing each draw through the function, and taking the spread of the outputs. |
| [`optimal_interpolation`](optimal_interpolation.md) | primitive | Best linear unbiased estimate of a zero-mean field from noisy point observations, with its error variance. |
| [`ordinary_least_squares`](ordinary_least_squares.md) | algorithm | Fit the weights of a linear model by making the sum of squared misfits as small as it can be. |
| [`percent_agreement`](percent_agreement.md) | primitive | The share of elements two raters label the same, with an interval from resampling the scenes. |
| [`periodogram`](periodogram.md) | algorithm | Estimate how the variance of a series is spread over frequencies, by averaging the squared Fourier amplitudes of overlapping, tapered segments. |
| [`persistence_weighted_mean`](persistence_weighted_mean.md) | primitive | Multiply the mean of the rates seen by the share of overpasses that saw the source: how often it is on, times how strongly. |
| [`posterior_sampling`](posterior_sampling.md) | algorithm | Draw many sets of parameters, each in proportion to how well it explains the sample and how plausible it was beforehand; their spread is the error. |
| [`random_holdout`](random_holdout.md) | algorithm | Hide observed values picked at random, fill them again, and take the misfit there as the error of the gaps. |
| [`residual_block_bootstrap`](residual_block_bootstrap.md) | algorithm | A name for a loop around a fit: take the misfits of the fit, draw them again in runs of neighbours, add them back to the fitted values, and fit again; the spread of the fits is the error of the weights. |
| [`running_statistics`](running_statistics.md) | primitive | Update a mean and a variance one value at a time, keeping three numbers and never the data. |
| [`sample_mean_covariance`](sample_mean_covariance.md) | primitive | Mean and covariance of a set of samples, taken as an estimate of the population they come from. |
| [`shrinkage_covariance`](shrinkage_covariance.md) | algorithm | Estimate a covariance from few samples by pulling the sample covariance part of the way towards a scaled identity, by an amount estimated from the same samples. |
| [`split_conformal_interval`](split_conformal_interval.md) | algorithm | Wrap any predictor in an interval that covers the truth with a chosen frequency, sized from the predictor's errors on held-out data. |
| [`stochastic_gradient_descent`](stochastic_gradient_descent.md) | algorithm | Fit the parameters of a model to a large dataset by stepping downhill on the loss of a small random batch at a time. |
| [`thinned_marked_point_process`](thinned_marked_point_process.md) | model | Model the emissions as events in time, each with a rate (its mark), seen only with the probability the detection curve gives for that rate; the posterior of how often events happen and how strong they are gives the total with an interval. |
| [`twin_experiment`](twin_experiment.md) | algorithm | Test a method where the truth is known: make a truth with a model, make observations of it, run the method on those, and compare with the truth. |
| [`variance_based_sensitivity`](variance_based_sensitivity.md) | algorithm | Say what share of an output's variance each uncertain input accounts for, alone and together with the others. |
| [`variational_inference`](variational_inference.md) | algorithm | Approximate a posterior by the member of a simple family that is closest to it, found by optimisation. |

## filtering

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`bloom_filter_membership`](bloom_filter_membership.md) | algorithm | Test whether a value may be in a set, using a few bits per stored value: it can say yes wrongly, and never no wrongly. |
| [`deduplicate_by_key`](deduplicate_by_key.md) | primitive | Keep one row for each key and drop the repeats. |
| [`distance_anti_join`](distance_anti_join.md) | primitive | Keep the points of one set that have no point of a second set within a radius. |
| [`exact_membership`](exact_membership.md) | primitive | Put every stored key in a hash set, and answer each query exactly. |
| [`flag_predicate`](flag_predicate.md) | primitive | Keep the elements whose quality flag passes. |
| [`index_range_scan`](index_range_scan.md) | algorithm | Fetch the rows whose key lies in a range by walking an ordered index, without reading the rest of the table. |
| [`minimum_run_length`](minimum_run_length.md) | primitive | Keep the marked steps of a sequence that sit in a run of at least L marked steps in a row. |
| [`morphological_opening`](morphological_opening.md) | algorithm | Remove from a mask every piece too small to hold a given shape, by eroding it and then dilating what is left. |
| [`nearest_observations`](nearest_observations.md) | primitive | The m points of a set that lie closest to a given location. |
| [`pruned_scan`](pruned_scan.md) | algorithm | A name for two steps on a table kept in pieces with no index: skip every piece whose stored smallest and largest key lie outside the range, then test each row of the pieces that are left. |
| [`range_pruning`](range_pruning.md) | primitive | Read only the pieces of a stored dataset (chunks, files or partitions) whose recorded extent can hold what was asked for. |
| [`reservoir_sampling`](reservoir_sampling.md) | primitive | Keep a fair sample of fixed size from a stream whose length is not known beforehand. |
| [`runs_declustering`](runs_declustering.md) | primitive | From each run of marked steps, keep the one with the largest value. |
| [`uncertainty_sampling`](uncertainty_sampling.md) | primitive | Pick for labelling the samples the current model is least sure about, as many as the labelling budget allows. |

## flow

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`max_flow`](max_flow.md) | algorithm | The most that can be sent from a source to a sink through a network whose edges have capacities. |
| [`min_cost_flow`](min_cost_flow.md) | algorithm | Send a required amount through a network at the least total cost, within the capacity of each edge. |

## inversion

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`analytical_bayesian_inversion`](analytical_bayesian_inversion.md) | model | Combine a prior estimate of the unknowns with observations through a linear forward model, in closed form: the posterior mean, its error variance, and the averaging kernel that says how much of each unknown the observations set. |
| [`band_ratio_index`](band_ratio_index.md) | primitive | Ratio of an absorbing channel to a reference channel, as a unitless indicator of the absorber. |
| [`cholesky_solve`](cholesky_solve.md) | algorithm | Solve a linear system with a symmetric positive definite matrix by writing the matrix as a triangle times its transpose, once, and then solving two triangular systems. |
| [`conjugate_gradient`](conjugate_gradient.md) | algorithm | Solve a linear system with a symmetric positive matrix using only products with that matrix, improving the answer at every step. |
| [`cross_sectional_flux`](cross_sectional_flux.md) | algorithm | A name for two steps: integrate the column mass along lines across the plume, then turn the mean mass per length into a source rate with the wind speed. |
| [`descent_update`](descent_update.md) | primitive | Move the candidate downhill along the gradient of the cost, by a quasi-Newton step. |
| [`gauss_newton_update`](gauss_newton_update.md) | primitive | Solve the linearised least-squares problem for the next state. |
| [`ime_flux`](ime_flux.md) | algorithm | A name for three steps: add up the plume's mass, measure the plume's length, and turn mass per length into a source rate with the wind speed. |
| [`iterative_least_squares`](iterative_least_squares.md) | algorithm | A name for a loop of three steps: compute what the instrument would see of the current state, compute how that changes with the state, and solve the linearised problem for the next state; repeat until the fit stops improving. |
| [`kalman_update`](kalman_update.md) | algorithm | Correct a forecast with a new observation, weighting each by how uncertain it is. |
| [`linear_amplitude_fit`](linear_amplitude_fit.md) | primitive | Amount of a known signature in each sample, by least squares weighted with a given background covariance. |
| [`matched_filter`](matched_filter.md) | algorithm | A name for two steps: estimate the background's mean and covariance from the samples themselves, then fit the amount of a known signature against that background. |
| [`steady_mass_balance`](steady_mass_balance.md) | primitive | Rate of a steady source from the mass found per unit length downstream and the speed that carries it away. |
| [`tikhonov_regularisation`](tikhonov_regularisation.md) | algorithm | Invert a linear operator while penalising large answers, so that directions the data cannot see are pulled to zero and not blown up. |
| [`truncated_svd_solve`](truncated_svd_solve.md) | algorithm | Invert a linear operator using only the directions it stretches enough to rise above the noise, and leave the rest at zero. |
| [`variational_assimilation`](variational_assimilation.md) | algorithm | A name for a loop of five steps: run a model forward, compute what the instruments would have seen, score the misfit, carry its gradient back through the model, and update the initial state; repeat until the misfit stops falling. |
| [`variational_assimilation_laplace`](variational_assimilation_laplace.md) | algorithm | A name for two steps: find the best initial state by variational assimilation, then read its error from the curvature of the misfit at that state. |

## matching

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`as_of_join`](as_of_join.md) | algorithm | Pair each row with the latest row of another table at or before its time. |
| [`ball_tree_radius_query`](ball_tree_radius_query.md) | algorithm | Build a tree that splits the stored points into nested regions, then for each query visit only the regions that reach within the radius. |
| [`binary_search`](binary_search.md) | primitive | Find where a value belongs in a sorted list by halving the range that can hold it. |
| [`containment_join`](containment_join.md) | primitive | Pair each point with the outline it falls inside, or with none. |
| [`content_addressed_cache`](content_addressed_cache.md) | primitive | Skip a computation when its result for the same inputs is already stored, by looking it up under a hash of those inputs. |
| [`dynamic_time_warping`](dynamic_time_warping.md) | algorithm | Align two series that show the same shape at different speeds, by stretching each in time until they differ least. |
| [`grid_index_search`](grid_index_search.md) | algorithm | Find the stored points near each query by looking only in the query's grid cell and the cells around it. |
| [`hash_lookup`](hash_lookup.md) | primitive | Find the record stored under a key by computing where it must be; done for every row of one table against another, it is a join on equal keys. |
| [`interval_tree_query`](interval_tree_query.md) | algorithm | Find every stored interval that overlaps a given one, without checking them all. |
| [`kd_tree_search`](kd_tree_search.md) | algorithm | Find the stored points nearest to each query by descending a tree that halves space along one coordinate at a time. |
| [`nearest_centroid_tracking`](nearest_centroid_tracking.md) | algorithm | Give a feature on one frame the label of the nearest feature on the frame before, within a search radius, and a new label otherwise. |
| [`nearest_neighbour_match`](nearest_neighbour_match.md) | algorithm | Pair each element of one collection with the closest element of another, or with none if the closest is too far. |
| [`overlap_tracking`](overlap_tracking.md) | algorithm | Give a feature on one frame the label of the feature it overlaps most on the frame before, and a new label when it overlaps none. |
| [`r_tree_search`](r_tree_search.md) | algorithm | Find the stored shapes whose bounding boxes meet a query box, by descending a tree of nested boxes. |
| [`recompute_on_request`](recompute_on_request.md) | primitive | Run the step again for every request, and keep nothing. |
| [`sort_merge_join`](sort_merge_join.md) | algorithm | Pair the rows of two tables that share a key, by sorting both on the key and walking down them together. |
| [`upwind_weighted_match`](upwind_weighted_match.md) | algorithm | Pair each element with the candidate that best explains it, scoring every nearby candidate by how far it is and how well it lines up with a given direction of travel. |

## ordering

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`heap_select`](heap_select.md) | primitive | Keep a collection so that its smallest element can always be taken next, while new elements keep arriving. |
| [`quickselect`](quickselect.md) | algorithm | Find the k-th smallest value of a collection without sorting the rest. |
| [`radix_sort`](radix_sort.md) | algorithm | Put integer keys in order by sorting on one digit at a time, never comparing two keys. |
| [`sort_by_key`](sort_by_key.md) | primitive | Put the elements of a collection in order of a value each one carries, largest first. |
| [`top_k_selection`](top_k_selection.md) | primitive | The k elements of a collection with the largest value, in order. |
| [`topological_sort`](topological_sort.md) | algorithm | Put the tasks of a workflow in an order in which every task comes after the tasks it needs. |

## simulation

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`euler_maruyama_step`](euler_maruyama_step.md) | primitive | Advance a state that is pushed by noise: one deterministic step, plus a random kick that grows with the square root of the step. |
| [`explicit_euler_step`](explicit_euler_step.md) | primitive | Advance a state by one step using its rate of change now. |
| [`fourier_neural_operator`](fourier_neural_operator.md) | model | Map a field to the field some time later with a network whose layers multiply the field's lowest Fourier modes by learned weights, trained on pairs from a model. |
| [`implicit_euler_step`](implicit_euler_step.md) | algorithm | Advance a state by one step using its rate of change at the end of the step, which means solving a system at every step. |
| [`lie_trotter_step`](lie_trotter_step.md) | algorithm | Advance a model with two processes by a full step of one and then a full step of the other, over and over. |
| [`linear_inverse_model`](linear_inverse_model.md) | model | Fit a linear operator that carries the leading patterns of the field from one day to the next, from the record itself, and apply it for as many days as the lead. |
| [`model_trajectory`](model_trajectory.md) | model | The states a dynamical model passes through when started from a given initial state. |
| [`operator_splitting_step`](operator_splitting_step.md) | algorithm | Advance a model with several processes by stepping each process alone, one after another, each with the method that suits it. |
| [`particle_advection`](particle_advection.md) | algorithm | Follow parcels through a velocity field by moving each one with the velocity where it is. |
| [`persistence_forecast`](persistence_forecast.md) | primitive | Forecast that the field at the lead is the field today. |
| [`resample_with_replacement`](resample_with_replacement.md) | primitive | A new sample of the same size, drawn from the members of the sample with repeats allowed. |
| [`runge_kutta_step`](runge_kutta_step.md) | algorithm | Advance a state by one step using four evaluations of its rate of change, combined so that the error falls with the fourth power of the step. |
| [`semi_lagrangian_advection`](semi_lagrangian_advection.md) | algorithm | Advect a field by asking, for each grid point, where the air there came from, and interpolating the old field at that place. |

## transformation

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`adjoint_gradient`](adjoint_gradient.md) | primitive | The gradient of the misfit with respect to the initial state, carried back through the model. |
| [`affine_georeference`](affine_georeference.md) | primitive | Go between the row and column of a raster cell and its map coordinates with six numbers. |
| [`backward_footprint`](backward_footprint.md) | algorithm | Build the matrix of how each observation responds to each unknown one observation at a time: run the model backwards from the observation, by its adjoint or by releasing particles back in time, and read off its sensitivity to every unknown at once. |
| [`binary_dilation`](binary_dilation.md) | primitive | Grow a mask by n cells in every direction. |
| [`bit_packed_mask`](bit_packed_mask.md) | primitive | Store a yes-or-no mask as one bit per cell, eight cells to a byte. |
| [`blended_beta_plane_geostrophy`](blended_beta_plane_geostrophy.md) | algorithm | Geostrophy that holds across the equator: the f-plane form away from it, a form with the second derivative of height and the latitudinal change of f at it, blended with a weight that falls off over about two degrees. |
| [`colour_mapping`](colour_mapping.md) | primitive | Turn each value of a field into a colour through a scale: limits, a normalisation, and a ramp of colours. |
| [`continuous_ranked_probability_score`](continuous_ranked_probability_score.md) | primitive | Score a probabilistic forecast against what happened with one number that rewards being both sharp and right, in the units of the variable. |
| [`convolution`](convolution.md) | primitive | Replace each value by a weighted sum of its neighbourhood, with the same weights everywhere. |
| [`datum_shift`](datum_shift.md) | algorithm | Move coordinates from one geodetic datum to another with three shifts, three small rotations and a scale. |
| [`dynamic_mode_decomposition`](dynamic_mode_decomposition.md) | algorithm | Find the patterns of a record that each oscillate at one frequency and grow or decay at one rate, from the best linear map that carries each snapshot to the next. |
| [`ecef_to_enu`](ecef_to_enu.md) | primitive | Express a position as east, north and up from a reference point, by a shift and a rotation. |
| [`eigen_decomposition`](eigen_decomposition.md) | algorithm | Find the directions a symmetric matrix only stretches, and by how much. |
| [`elementwise_difference`](elementwise_difference.md) | primitive | Subtract one collection from another, element by element. |
| [`elementwise_ratio`](elementwise_ratio.md) | primitive | Divide one collection by another, element by element, to get the ratio an outcome depends on. |
| [`f_plane_geostrophy`](f_plane_geostrophy.md) | primitive | Turn the slope of the sea surface into the surface current that balances it, with gravity and the Coriolis parameter at each latitude, and carry the error of the height through the same slope. |
| [`fast_fourier_transform`](fast_fourier_transform.md) | algorithm | Write evenly spaced samples as a sum of waves, and get the amplitude and phase of each. |
| [`fft_convolution`](fft_convolution.md) | algorithm | Convolve by going to Fourier space: transform the field and the kernel, multiply them wave by wave, and transform back. |
| [`finite_difference_derivative`](finite_difference_derivative.md) | primitive | Estimate a derivative on a grid from the difference between neighbouring values. |
| [`flux_divergence`](flux_divergence.md) | algorithm | Change each cell by what crosses its faces, using one flux per face for the two cells that share it. |
| [`footprint_emulator`](footprint_emulator.md) | model | Predict each observation's row of the Jacobian from the meteorology and where the observation is, with a network trained on rows that the transport model computed. |
| [`forward_jacobian`](forward_jacobian.md) | primitive | How much each predicted measurement changes per unit change of each state element. |
| [`geodesic_distance`](geodesic_distance.md) | algorithm | The length of the shortest path between two points on the ellipsoid, and the direction it leaves in. |
| [`geodetic_to_ecef`](geodetic_to_ecef.md) | primitive | Turn longitude, latitude and height into Cartesian coordinates with their origin at the Earth's centre. |
| [`geoid_height_correction`](geoid_height_correction.md) | primitive | Turn a height above the ellipsoid, as a satellite positioning system gives it, into a height above mean sea level by subtracting the geoid's height there. |
| [`gev_probability_ratio`](gev_probability_ratio.md) | primitive | How many times more likely a block maximum above a level is at one value of the covariate than at another, from the parameters of a generalised extreme value distribution whose location moves with the covariate. |
| [`gev_return_period`](gev_return_period.md) | primitive | How many blocks pass on average between two block maxima above a level, from the parameters of a generalised extreme value distribution. |
| [`gpd_poisson_return_period`](gpd_poisson_return_period.md) | primitive | How long passes on average between two peaks above a level, from the rate of peaks over a threshold and a generalised Pareto distribution of their excess. |
| [`green_function_superposition`](green_function_superposition.md) | algorithm | Get the response to many sources by adding up the response to each, when the response to one unit source is known. |
| [`hillshade`](hillshade.md) | primitive | Shade a terrain as if lit from one side, from the slope and aspect of each cell. |
| [`implicit_differentiation`](implicit_differentiation.md) | algorithm | Differentiate the minimiser of an inner cost with respect to its parameters from the condition that its gradient vanishes there, with one linear solve and no memory of the iterations. |
| [`map_projection`](map_projection.md) | algorithm | Turn longitude and latitude on the ellipsoid into flat coordinates in metres. |
| [`marching_squares_contours`](marching_squares_contours.md) | algorithm | Draw the lines along which a gridded field equals a given value, by finding where each cell edge crosses it. |
| [`mse_skill_score`](mse_skill_score.md) | primitive | Score a set of forecasts by how much smaller their squared error is than that of a reference forecast on the same cases, and say whether it is smaller at all. |
| [`nondimensionalise`](nondimensionalise.md) | primitive | Rewrite a problem in ratios that carry no units, so that fewer numbers describe it and their sizes say which terms matter. |
| [`observation_operator`](observation_operator.md) | primitive | What the instruments would have measured if the state were the model's. |
| [`perturbation_jacobian`](perturbation_jacobian.md) | algorithm | Build the matrix of how each observation responds to each unknown by running the forward model once with each unknown raised by a unit, and once without. |
| [`principal_components`](principal_components.md) | algorithm | Find the few patterns that hold most of the variance of a dataset, and describe each sample by how much of each pattern it has. |
| [`pyramid_downsample`](pyramid_downsample.md) | algorithm | Build coarser copies of a grid by averaging blocks of cells, each level at half the resolution of the one below. |
| [`reproject_resample`](reproject_resample.md) | algorithm | Put a field on another grid: for each cell of the new grid, find where it falls on the old one and estimate a value there. |
| [`run_length_encoding`](run_length_encoding.md) | primitive | Store a sequence as its values and how many times each repeats in a row. |
| [`scale_by_constant`](scale_by_constant.md) | primitive | Multiply every value by one conversion factor. |
| [`singular_value_decomposition`](singular_value_decomposition.md) | algorithm | Write a matrix as a rotation, a stretch along perpendicular directions, and another rotation. |
| [`solar_position`](solar_position.md) | algorithm | The Sun's zenith and azimuth angles at a place and an instant. |
| [`space_filling_key`](space_filling_key.md) | primitive | Turn a position in two or more dimensions into one number, so that places close together mostly get numbers close together. |
| [`sparse_matvec`](sparse_matvec.md) | primitive | Multiply a mostly-zero matrix by a vector, touching only the entries that are stored. |
| [`spectral_derivative`](spectral_derivative.md) | algorithm | Differentiate a periodic field by multiplying each of its waves by its wavenumber. |
| [`split_into_patches`](split_into_patches.md) | primitive | Cut a large array into pieces that fit in memory, each with a margin of its neighbours' cells. |
| [`terrain_parallax_correction`](terrain_parallax_correction.md) | algorithm | Move each pixel of a slant view to where its ground point really is, using the height of the terrain or of the cloud it shows. |
| [`time_scale_conversion`](time_scale_conversion.md) | primitive | Convert an instant between civil time (UTC) and a uniform time scale (TAI, GPS time) by adding the leap seconds in force at that date. |
| [`unrolled_differentiation`](unrolled_differentiation.md) | algorithm | Differentiate the result of an iterative solver with respect to its parameters by carrying the gradient back through every one of its K iterations. |

## traversal

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`breadth_first_search`](breadth_first_search.md) | primitive | Visit the nodes of a graph in order of how many edges they are from the start; on a table of links it is a recursive query that finds everything reachable. |
| [`connected_components`](connected_components.md) | primitive | Group the marked elements that touch each other, by visiting neighbours from each unvisited element. |
| [`depth_first_search`](depth_first_search.md) | primitive | Visit the nodes of a graph by following one path as far as it goes before backing up. |
| [`dijkstra_shortest_path`](dijkstra_shortest_path.md) | algorithm | The cheapest route from one node to every other, when no edge has a negative cost. |
| [`distance_transform`](distance_transform.md) | algorithm | For every cell, the distance to the nearest cell of a mask. |
| [`incremental_recompute`](incremental_recompute.md) | algorithm | After a change, rerun only the steps that depend on what changed, and reuse everything else. |
