import unittest
from unittest.mock import patch

import numpy as np

from ocr_utils import extract_text


class ExtractionTests(unittest.TestCase):
    @patch("ocr_utils.pytesseract.image_to_string")
    @patch("ocr_utils.cv2.imread", return_value=None)
    def test_unreadable_image_skips_ocr(self, read, recognize):
        self.assertEqual(extract_text("missing.png"), "")
        recognize.assert_not_called()

    @patch("ocr_utils.pytesseract.image_to_string")
    @patch("ocr_utils.cv2.imread")
    def test_threshold_and_cleanup(self, read, recognize):
        read.return_value = np.array([[[150] * 3, [151] * 3]], dtype=np.uint8)
        recognize.return_value = "v2.1\n Search now supports PDF files. \n\nOwner: Mira"
        self.assertEqual(extract_text("capture.png"), "Search now supports PDF files. Owner: Mira")
        np.testing.assert_array_equal(recognize.call_args.args[0], [[0, 255]])

    @patch("ocr_utils.pytesseract.image_to_string", return_value=" \n12345\n")
    @patch("ocr_utils.cv2.imread", return_value=np.zeros((1, 1, 3), dtype=np.uint8))
    def test_no_usable_lines(self, read, recognize):
        self.assertEqual(extract_text("blank.png"), "")
