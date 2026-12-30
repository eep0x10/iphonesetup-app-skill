"""Pacotes sintéticos: exercitam validações, não executam um app iOS."""

import hashlib
import importlib.util
from pathlib import Path
import plistlib
import tempfile
import unittest
import warnings
import zipfile


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "inspect_ipa.py"
SPEC = importlib.util.spec_from_file_location("inspect_ipa", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class InspectorTests(unittest.TestCase):
    def setUp(self):
        # Temporários ficam no projeto durante os testes; são removidos no teardown.
        self.temp = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1])
        self.addCleanup(self.temp.cleanup)
        self.ipa = Path(self.temp.name) / "App.ipa"
        self.checksum = Path(self.temp.name) / "App.ipa.sha256"
        self.info = {
            "CFBundleIdentifier": "com.example.meuapp",
            "CFBundleShortVersionString": "1.0",
            "CFBundleVersion": "2",
            "CFBundleExecutable": "MeuApp",
            "CFBundleSupportedPlatforms": ["iPhoneOS"],
            "MinimumOSVersion": "17.0",
        }

    def package(self, extension=None, executable=True, extra=None):
        with zipfile.ZipFile(self.ipa, "w") as archive:
            archive.writestr("Payload/MeuApp.app/Info.plist", plistlib.dumps(self.info))
            if executable:
                archive.writestr("Payload/MeuApp.app/MeuApp", b"synthetic executable fixture")
            if extension:
                root = "Payload/MeuApp.app/PlugIns/Widget.appex/"
                archive.writestr(root + "Info.plist", plistlib.dumps(extension))
                archive.writestr(root + extension["CFBundleExecutable"], b"synthetic extension fixture")
            if extra:
                archive.writestr(*extra)

    def extension(self):
        return dict(self.info, CFBundleIdentifier="com.example.meuapp.widget", CFBundleExecutable="Widget")

    def test_valid_device_package_and_extension(self):
        self.package(extension=self.extension())
        digest = hashlib.sha256(self.ipa.read_bytes()).hexdigest()
        self.checksum.write_text(digest.upper() + "  App.ipa\n", encoding="utf-8")
        result = MODULE.inspect_ipa(self.ipa, self.checksum)
        self.assertEqual(result["sha256"], digest)
        self.assertEqual(result["app"]["build"], "2")
        self.assertEqual(len(result["extensions"]), 1)
        self.assertTrue(result["checksum_compared"])

    def test_checksum_mismatch(self):
        self.package()
        self.checksum.write_text("0" * 64 + "  App.ipa", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "divergente"):
            MODULE.inspect_ipa(self.ipa, self.checksum)

    def test_invalid_checksum(self):
        self.package()
        self.checksum.write_text("not-a-hash", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "checksum inválido"):
            MODULE.inspect_ipa(self.ipa, self.checksum)

    def test_simulator_rejected(self):
        self.info["CFBundleSupportedPlatforms"] = ["iPhoneSimulator"]
        self.package()
        with self.assertRaisesRegex(ValueError, "Destino incompatível"):
            MODULE.inspect_ipa(self.ipa)

    def test_missing_executable_rejected(self):
        self.package(executable=False)
        with self.assertRaisesRegex(ValueError, "Executável ausente"):
            MODULE.inspect_ipa(self.ipa)

    def test_extension_version_mismatch(self):
        self.package(extension=dict(self.extension(), CFBundleVersion="1"))
        with self.assertRaisesRegex(ValueError, "divergem"):
            MODULE.inspect_ipa(self.ipa)

    def test_unrelated_extension_id(self):
        self.package(extension=dict(self.extension(), CFBundleIdentifier="com.example.other.widget"))
        with self.assertRaisesRegex(ValueError, "não deriva"):
            MODULE.inspect_ipa(self.ipa)

    def test_path_traversal_rejected(self):
        self.package(extra=("../outside", b"fixture"))
        with self.assertRaisesRegex(ValueError, "caminho inválido"):
            MODULE.inspect_ipa(self.ipa)

    def test_extension_without_plist_rejected(self):
        self.package(extra=("Payload/MeuApp.app/PlugIns/Widget.appex/Widget", b"fixture"))
        with self.assertRaisesRegex(ValueError, "não possui Info.plist"):
            MODULE.inspect_ipa(self.ipa)

    def test_duplicate_zip_member_rejected(self):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)
            self.package(extra=("Payload/MeuApp.app/Info.plist", plistlib.dumps(self.info)))
        with self.assertRaisesRegex(ValueError, "nomes duplicados"):
            MODULE.inspect_ipa(self.ipa)


if __name__ == "__main__":
    unittest.main()
