import numpy as np
import pandas as pd

from wildlife_tools.similarity import MetadataIgnoreMask


def test_ignore_mask_follows_row_order_after_sorting():
    query = pd.DataFrame({"identity": ["A", "B"]})
    database = query.iloc[::-1]
    mask = MetadataIgnoreMask(cols_equal=["identity"])

    np.testing.assert_array_equal(mask.get_ignore_mask(query, database), [[False, True], [True, False]])


def test_ignore_mask_handles_filtered_and_repeated_indices():
    query = pd.DataFrame({"identity": ["A", "unknown", "B"]}, index=[3, 3, 9])
    database = pd.DataFrame({"identity": ["B", "unknown"]}, index=["first", "second"])
    mask = MetadataIgnoreMask(cols_unequal=["identity"])

    np.testing.assert_array_equal(
        mask.get_ignore_mask(query, database), [[True, False], [False, False], [False, False]]
    )
