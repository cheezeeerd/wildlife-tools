import numpy as np

from wildlife_tools.similarity import CollectCounts, TopkPairSelector


def test_missing_scores_do_not_use_up_the_pair_budget():
    counts = CollectCounts()
    counts.init_store((2, 3))
    counts.add([{"idx0": 0, "idx1": 2, "scores": np.array([0.3])}])
    scores = counts.process_results()

    # A measured count of zero still outranks an unevaluated pair.
    pairs = TopkPairSelector()(scores, None, None, B=1)

    np.testing.assert_array_equal(pairs, [[0, 2]])
    np.testing.assert_array_equal(scores, [[np.nan, np.nan, 0], [np.nan, np.nan, np.nan]])
