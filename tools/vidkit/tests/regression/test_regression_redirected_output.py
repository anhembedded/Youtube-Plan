import io
import sys
import unittest

from vidkit.project.impl.cli import _utf8_output


class TestRedirectedOutput(unittest.TestCase):
    def test_regression_vietnamese_findings_print_when_output_is_redirected_on_windows(self):
        """Video 06, 2026-11-13 (VK-48): `video-make` with its output in a file stopped with `UnicodeEncodeError` on the first finding written in Vietnamese, because a redirected
        stream on Windows is cp1252; the command now writes UTF-8 to a redirected stream."""
        raw, saved = io.BytesIO(), sys.stdout
        sys.stdout = io.TextIOWrapper(raw, encoding="cp1252")
        try:
            _utf8_output()
            print("BÁO THÂN PHẬT · SAMBHOGAKĀYA")
            sys.stdout.flush()
            written = raw.getvalue()
        finally:
            sys.stdout = saved
        self.assertEqual(written.decode("utf-8").strip(), "BÁO THÂN PHẬT · SAMBHOGAKĀYA")


if __name__ == "__main__":
    unittest.main()
