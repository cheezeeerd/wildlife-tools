import numpy as np
import pytest

from wildlife_tools.inference import KnnClassifier, TopkClassifier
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


def test_knn_only_counts_scored_neighbors():
    labels = np.array(["A", "B", "B"])
    scores = np.array([[0.9, -np.inf, -np.inf], [0.2, 0.7, np.nan], [np.nan, 0.0, -np.inf]])

    predictions, values = KnnClassifier(labels, k=3, return_scores=True)(scores)

    np.testing.assert_array_equal(predictions, ["A", "B", "B"])
    np.testing.assert_allclose(values, [0.9, 0.7, 0.0])


def test_knn_reports_a_query_with_no_scored_neighbors():
    classifier = KnnClassifier(np.array(["A", "B"]), k=1)
    with pytest.raises(ValueError, match="query 1"):
        classifier(np.array([[0.5, 0.7], [np.nan, -np.inf]]))


def test_topk_ranks_scored_identities_first():
    labels = np.array(["A", "B", "A"])
    scores = np.array([[np.nan, 0.1, 0.8], [np.nan, 0.2, -np.inf]])

    predictions, values, indices = TopkClassifier(labels, k=2, return_all=True)(scores)

    np.testing.assert_array_equal(predictions[:, 0], ["A", "B"])
    np.testing.assert_array_equal(indices[:, 0], [2, 1])
    np.testing.assert_allclose(values, [[0.8, 0.1], [0.2, -np.inf]])
    with pytest.raises(ValueError, match="return_all=True"):
        TopkClassifier(labels, k=2)(scores)
