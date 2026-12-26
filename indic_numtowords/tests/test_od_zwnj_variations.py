"""Regression tests for Odia alias, default ZWNJ stripping, and add_variation."""

import unittest

from indic_numtowords import numtowords as nw


class TestIndicNumToWordsFixes(unittest.TestCase):
    def test_odia_od_alias_matches_or(self) -> None:
        self.assertEqual(nw.num2words(500, lang="od"), nw.num2words(500, lang="or"))
        self.assertEqual(nw.num2words(1234, lang="od"), nw.num2words(1234, lang="or"))

    def test_default_mode_strips_zero_width_chars_like_variations_mode(self) -> None:
        # 900 in Tamil previously returned 'தொள்ளாயிரம்\u200c' with variations=False
        default_out = nw.num2words(900, lang="ta", variations=False)
        self.assertNotIn("\u200c", default_out)
        self.assertNotIn("\u200b", default_out)
        self.assertEqual(default_out, nw.num2words(900, lang="ta", variations=True)[0])

    def test_add_variation_updates_in_memory_dict_without_type_error(self) -> None:
        hi_map = nw.user_variation_file_map["hi"]
        snapshot = list(hi_map.get(500, []))
        try:
            nw.add_variation(500, "आधा हज़ार", "hi")
            self.assertIn("आधा हज़ार", nw.get_variations(500, "hi"))
            self.assertIn("आधा हज़ार", nw.num2words(500, lang="hi", variations=True))
        finally:
            if snapshot:
                hi_map[500] = snapshot
            else:
                hi_map.pop(500, None)


if __name__ == "__main__":
    unittest.main()
