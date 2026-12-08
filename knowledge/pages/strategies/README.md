# Strategies

Every page here is written from the entries by `python -m geokb render`.

## accumulation

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`count_distinct_sketch`](count_distinct_sketch.md) | algorithm | Estimate how many different values a stream holds, in a few kilobytes, from the longest run of leading zeros seen among their hashes. |
| [`extent_along_direction`](extent_along_direction.md) | primitive | Length of a mask measured along one direction. |
| [`group_by_aggregate`](group_by_aggregate.md) | primitive | Split rows by a key and reduce each group to one row. |
| [`map_reduce`](map_reduce.md) | algorithm | Apply one function to every piece of a dataset, then combine the results two at a time; with one worker it is a single pass that keeps a running summary. |
| [`masked_sum`](masked_sum.md) | primitive | Total of a field over the cells of a mask, times the cell area. |
| [`negative_log_likelihood`](negative_log_likelihood.md) | primitive | One number for how badly a set of parameters explains a sample, under a chosen distribution family. |
| [`prefix_sum`](prefix_sum.md) | primitive | The running total of a sequence: each output is the sum of everything up to it. |
| [`pyramid_downsample`](pyramid_downsample.md) | algorithm | Build coarser copies of a grid by averaging blocks of cells, each level at half the resolution of the one below. |
| [`region_summary`](region_summary.md) | primitive | A few numbers that describe one group of elements, such as where it starts, how many it holds and its largest value. |
| [`running_statistics`](running_statistics.md) | primitive | Update a mean and a variance one value at a time, keeping three numbers and never the data. |
| [`sample_maximum`](sample_maximum.md) | primitive | The largest value of a sample. |
| [`sample_mean`](sample_mean.md) | primitive | The average of a sample. |
| [`stitch_patches`](stitch_patches.md) | algorithm | Put processed patches back into one array, blending them where they overlap. |
| [`transect_integrals`](transect_integrals.md) | primitive | Integral of a field along each of several lines drawn across a direction. |
| [`weighted_misfit_cost`](weighted_misfit_cost.md) | primitive | One number for how far a candidate is from the prior and from the observations, each weighted by its error covariance. |
| [`window_aggregate`](window_aggregate.md) | primitive | For each row, reduce the rows near it in some order, and keep every row. |

## classification

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`connected_excess_test`](connected_excess_test.md) | algorithm | A name for three steps: mark the cells above k background standard deviations, find the largest group of marked cells that touch, and say yes when it is larger than noise alone makes it in a share α of fields. |
| [`cusum_change_point`](cusum_change_point.md) | algorithm | Find when the level of a series shifted, by adding up its departures from a reference until the sum crosses a limit. |
| [`density_clustering`](density_clustering.md) | algorithm | Group the points that lie in crowded regions, and leave the points in sparse regions without a label. |
| [`exceeds_reference`](exceeds_reference.md) | primitive | Mark the elements whose value is above a reference value. |
| [`k_means`](k_means.md) | algorithm | Split points into k groups by moving k centres until each point belongs to its nearest centre. |
| [`learned_scene_classifier`](learned_scene_classifier.md) | model | A fitted network that says whether a field holds a signal. |
| [`learned_segmentation`](learned_segmentation.md) | model | A fitted network that labels each cell from its neighbourhood. |
| [`peak_exceedance_test`](peak_exceedance_test.md) | algorithm | Say yes when the largest value of the field, in background standard deviations, is above a threshold set so that noise alone crosses it in a share α of fields. |
| [`threshold_above_background`](threshold_above_background.md) | primitive | Mark the cells that stand more than k background standard deviations above the median. |
| [`threshold_mask`](threshold_mask.md) | algorithm | A name for three steps: mark the cells above a threshold, group the marked cells that touch and keep one group, then grow that group by n cells. |
| [`union_find`](union_find.md) | algorithm | Keep track of which elements belong together as pairs are joined one at a time, and say whether two are in the same group. |

## estimation

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`bootstrap_interval`](bootstrap_interval.md) | algorithm | A name for a loop: draw a new sample from the sample, fit it, and repeat; the spread of the fits is the error. |
| [`empirical_null_quantile`](empirical_null_quantile.md) | primitive | The value a statistic exceeds with probability α when there is no signal, from simulated draws without one. |
| [`empirical_quantile`](empirical_quantile.md) | primitive | The value that a fraction q of a sample lies below. |
| [`ensemble_covariance`](ensemble_covariance.md) | primitive | Error covariance of an analysis, from the spread of an ensemble of analyses. |
| [`exponential_smoothing`](exponential_smoothing.md) | primitive | Follow a series with an average that gives each older value a fixed fraction less weight. |
| [`inverse_distance_weighting`](inverse_distance_weighting.md) | primitive | Average of the observations, each weighted by a power of its inverse distance to the cell. |
| [`l_moments_fit`](l_moments_fit.md) | primitive | Parameters chosen so that the family's first few L-moments equal those of the sample. |
| [`laplace_covariance`](laplace_covariance.md) | primitive | Error covariance of an estimate, from the curvature of the cost at its minimum. |
| [`learned_interpolator`](learned_interpolator.md) | model | A fitted network that maps sparse observations to a field and its uncertainty, such as 4DVarNet. |
| [`linear_interpolation`](linear_interpolation.md) | primitive | Estimate a value between two known ones by drawing a straight line between them. |
| [`local_optimal_interpolation`](local_optimal_interpolation.md) | algorithm | Optimal interpolation of each cell from its m nearest observations only. |
| [`maximum_likelihood`](maximum_likelihood.md) | algorithm | A name for a loop and one last step: move the parameters downhill on the negative log-likelihood until it stops falling, then read their error from its curvature. |
| [`median_filter`](median_filter.md) | algorithm | Replace each cell by the middle value of its neighbourhood. |
| [`monte_carlo_estimate`](monte_carlo_estimate.md) | algorithm | Estimate an average over a distribution by averaging over random draws from it. |
| [`optimal_interpolation`](optimal_interpolation.md) | primitive | Best linear unbiased estimate of a zero-mean field from noisy point observations, with its error variance. |
| [`posterior_sampling`](posterior_sampling.md) | algorithm | Draw many sets of parameters, each in proportion to how well it explains the sample and how plausible it was beforehand; their spread is the error. |
| [`sample_mean_covariance`](sample_mean_covariance.md) | primitive | Mean and covariance of a set of samples, taken as an estimate of the population they come from. |

## filtering

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`bloom_filter_membership`](bloom_filter_membership.md) | algorithm | Test whether a value may be in a set, using a few bits per stored value: it can say yes wrongly, and never no wrongly. |
| [`deduplicate_by_key`](deduplicate_by_key.md) | primitive | Keep one row for each key and drop the repeats. |
| [`flag_predicate`](flag_predicate.md) | primitive | Keep the elements whose quality flag passes. |
| [`index_range_scan`](index_range_scan.md) | algorithm | Fetch the rows whose key lies in a range by walking an ordered index, without reading the rest of the table. |
| [`minimum_run_length`](minimum_run_length.md) | primitive | Keep the marked steps of a sequence that sit in a run of at least L marked steps in a row. |
| [`morphological_opening`](morphological_opening.md) | algorithm | Remove from a mask every piece too small to hold a given shape, by eroding it and then dilating what is left. |
| [`nearest_observations`](nearest_observations.md) | primitive | The m points of a set that lie closest to a given location. |
| [`range_pruning`](range_pruning.md) | primitive | Read only the pieces of a stored dataset (chunks, files or partitions) whose recorded extent can hold what was asked for. |
| [`reservoir_sampling`](reservoir_sampling.md) | primitive | Keep a fair sample of fixed size from a stream whose length is not known beforehand. |
| [`runs_declustering`](runs_declustering.md) | primitive | From each run of marked steps, keep the one with the largest value. |

## flow

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`max_flow`](max_flow.md) | algorithm | The most that can be sent from a source to a sink through a network whose edges have capacities. |
| [`min_cost_flow`](min_cost_flow.md) | algorithm | Send a required amount through a network at the least total cost, within the capacity of each edge. |

## inversion

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`band_ratio_index`](band_ratio_index.md) | primitive | Ratio of an absorbing channel to a reference channel, as a unitless indicator of the absorber. |
| [`conjugate_gradient`](conjugate_gradient.md) | algorithm | Solve a linear system with a symmetric positive matrix using only products with that matrix, improving the answer at every step. |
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
| [`as_of_join`](as_of_join.md) | algorithm | Pair each row with the latest row of another table at or before its time. |
| [`binary_search`](binary_search.md) | primitive | Find where a value belongs in a sorted list by halving the range that can hold it. |
| [`containment_join`](containment_join.md) | primitive | Pair each point with the outline it falls inside, or with none. |
| [`content_addressed_cache`](content_addressed_cache.md) | primitive | Skip a computation when its result for the same inputs is already stored, by looking it up under a hash of those inputs. |
| [`dynamic_time_warping`](dynamic_time_warping.md) | algorithm | Align two series that show the same shape at different speeds, by stretching each in time until they differ least. |
| [`grid_index_search`](grid_index_search.md) | algorithm | Find the stored points near each query by looking only in the query's grid cell and the cells around it. |
| [`hash_lookup`](hash_lookup.md) | primitive | Find the record stored under a key by computing where it must be; done for every row of one table against another, it is a join on equal keys. |
| [`interval_tree_query`](interval_tree_query.md) | algorithm | Find every stored interval that overlaps a given one, without checking them all. |
| [`kd_tree_search`](kd_tree_search.md) | algorithm | Find the stored points nearest to each query by descending a tree that halves space along one coordinate at a time. |
| [`nearest_neighbour_match`](nearest_neighbour_match.md) | algorithm | Pair each element of one collection with the closest element of another, or with none if the closest is too far. |
| [`r_tree_search`](r_tree_search.md) | algorithm | Find the stored shapes whose bounding boxes meet a query box, by descending a tree of nested boxes. |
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
| [`run_length_encoding`](run_length_encoding.md) | primitive | Store a sequence as its values and how many times each repeats in a row. |
| [`scale_by_constant`](scale_by_constant.md) | primitive | Multiply every value by one conversion factor. |
| [`space_filling_key`](space_filling_key.md) | primitive | Turn a position in two or more dimensions into one number, so that places close together mostly get numbers close together. |
| [`sparse_matvec`](sparse_matvec.md) | primitive | Multiply a mostly-zero matrix by a vector, touching only the entries that are stored. |
| [`split_into_patches`](split_into_patches.md) | primitive | Cut a large array into pieces that fit in memory, each with a margin of its neighbours' cells. |

## traversal

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`breadth_first_search`](breadth_first_search.md) | primitive | Visit the nodes of a graph in order of how many edges they are from the start; on a table of links it is a recursive query that finds everything reachable. |
| [`connected_components`](connected_components.md) | primitive | Group the marked elements that touch each other, by visiting neighbours from each unvisited element. |
| [`depth_first_search`](depth_first_search.md) | primitive | Visit the nodes of a graph by following one path as far as it goes before backing up. |
| [`dijkstra_shortest_path`](dijkstra_shortest_path.md) | algorithm | The cheapest route from one node to every other, when no edge has a negative cost. |
| [`distance_transform`](distance_transform.md) | algorithm | For every cell, the distance to the nearest cell of a mask. |
| [`incremental_recompute`](incremental_recompute.md) | algorithm | After a change, rerun only the steps that depend on what changed, and reuse everything else. |
