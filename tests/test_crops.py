import numpy as np
import pandas as pd
import pycocotools.mask as mask_coco
import pytest
from PIL import Image

from wildlife_tools.data import WildlifeDataset


def load_crop(tmp_path, pixels, mask, img_load):
    path = tmp_path / "photo.png"
    Image.fromarray(pixels).save(path)
    segmentation = mask_coco.encode(np.asfortranarray(mask))
    metadata = pd.DataFrame({"path": [str(path)], "identity": ["A"], "segmentation": [segmentation]})
    dataset = WildlifeDataset(metadata, img_load=img_load, load_label=False)
    return np.asarray(dataset[0])


@pytest.mark.parametrize("img_load", ["bbox_mask", "bbox_hide"])
def test_crop_uses_mask_bounds_even_for_black_pixels(tmp_path, img_load):
    pixels = np.full((6, 7, 3), 120, dtype=np.uint8)
    pixels[1, 2:6] = 0
    mask = np.zeros(pixels.shape[:2], dtype=np.uint8)
    np.testing.assert_array_equal(load_crop(tmp_path, pixels, mask, img_load), pixels)
    mask[1:5, 2:6] = 1
    mask[2, 3] = 0
    expected = pixels.copy()
    expected[mask == (1 if img_load == "bbox_hide" else 0)] = 0

    np.testing.assert_array_equal(load_crop(tmp_path, pixels, mask, img_load), expected[1:5, 2:6])


@pytest.mark.parametrize("img_load", ["bbox_mask", "bbox_hide", "crop_black"])
def test_single_pixel_and_empty_crop(tmp_path, img_load):
    pixels = np.zeros((4, 5, 3), dtype=np.uint8)
    mask = np.zeros(pixels.shape[:2], dtype=np.uint8)
    np.testing.assert_array_equal(load_crop(tmp_path, pixels, mask, img_load), pixels)

    pixels[-1, -1] = 240
    mask[-1, -1] = 1
    expected = np.full((1, 1, 3), 0 if img_load == "bbox_hide" else 240, dtype=np.uint8)
    np.testing.assert_array_equal(load_crop(tmp_path, pixels, mask, img_load), expected)


def test_mismatched_mask_size(tmp_path):
    pixels = np.ones((5, 5, 3), dtype=np.uint8)
    mask = np.ones((4, 4), dtype=np.uint8)
    with pytest.raises(ValueError, match="dimensions"):
        load_crop(tmp_path, pixels, mask, "bbox_mask")
