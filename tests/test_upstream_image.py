"""Keep the image used by the upgrade paths consistent."""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
IMAGE = "automaticrippingmachine/automatic-ripping-machine"


class UpstreamImageTest(unittest.TestCase):
    def test_all_upgrade_paths_use_official_image(self):
        for path in (".docker/Dockerfile", ".github/scripts/upstream_watch.sh",
                     ".github/workflows/build-base.yml", "tools/Update-ArmAddon.ps1"):
            with self.subTest(path=path):
                text = (ROOT / path).read_text(encoding="utf-8")
                self.assertIn(IMAGE, text)
                self.assertNotIn("1337server/automatic-ripping-machine", text)

    def test_addon_targets_prepared_base_and_version(self):
        text = (ROOT / "arm/Dockerfile").read_text(encoding="utf-8")
        version = re.search(r'io\.jmbrenot\.upstream\.arm="(\d+\.\d+\.\d+)"', text)
        self.assertIsNotNone(version)
        self.assertIn(f"FROM ghcr.io/jmbrenot-infra/arm-hass-addon:arm-{version.group(1)}", text)

    def test_supported_architectures_match_base_build(self):
        config = (ROOT / "arm/config.yaml").read_text(encoding="utf-8")
        self.assertNotIn("  - aarch64", config)


if __name__ == "__main__":
    unittest.main()
