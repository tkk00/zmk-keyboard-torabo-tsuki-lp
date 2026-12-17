import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
KEYMAP = REPO_ROOT / "config" / "keymap.keymap"


def behavior_body(keymap: str, label: str) -> str:
    return keymap.split(f"{label} {{")[1].split("};", 1)[0]


class ModTapTimingTests(unittest.TestCase):
    """Every mod-tap shares one timing setup; layer-taps stay immediate."""

    def test_all_mod_taps_share_the_misfire_guard(self):
        keymap = KEYMAP.read_text(encoding="utf-8")

        for label in ("mt: mod_tap", "jp_backslash_mt: jp_backslash_mt"):
            body = behavior_body(keymap, label)
            self.assertIn('flavor = "balanced";', body, label)
            self.assertIn("tapping-term-ms = <200>;", body, label)
            # No idle guard: Shift/Ctrl must work right after typing.
            self.assertNotIn("require-prior-idle-ms", body, label)
            # Tap, then press again and hold within 175 ms: key repeat instead of the modifier.
            self.assertIn("quick-tap-ms = <175>;", body, label)

    def test_layer0_home_row_win_keys(self):
        keymap = KEYMAP.read_text(encoding="utf-8")
        layer0 = keymap.split("layer_0 {")[1].split("};", 1)[0]
        home_row = layer0.split("bindings = <")[1].split(">;")[0].strip().splitlines()[2]
        self.assertIn("&mt LEFT_WIN S", home_row)
        self.assertIn("&mt LEFT_WIN F", home_row)

    def test_layer_taps_are_not_delayed(self):
        keymap = KEYMAP.read_text(encoding="utf-8")

        for label in ("jp_minus_lt: jp_minus_lt", "trackpad_lt: trackpad_layer_tap"):
            body = behavior_body(keymap, label)
            self.assertNotIn("require-prior-idle-ms", body, label)
            self.assertNotIn("quick-tap-ms", body, label)


if __name__ == "__main__":
    unittest.main()
