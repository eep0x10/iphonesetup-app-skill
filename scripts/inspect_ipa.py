#!/usr/bin/env python3
"""Inspeção estrutural de IPA, sem extração e sem dependências externas."""

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import plistlib
import re
import sys
import zipfile
from xml.parsers.expat import ExpatError


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def inspect_ipa(path: Path, checksum_path: Path | None = None) -> dict:
    actual_hash = sha256(path)
    if checksum_path is not None:
        tokens = checksum_path.read_text(encoding="utf-8-sig").split()
        if not tokens or not re.fullmatch(r"[a-fA-F0-9]{64}", tokens[0]):
            raise ValueError("Arquivo de checksum inválido; esperado SHA-256 no início.")
        if tokens[0].lower() != actual_hash:
            raise ValueError("SHA-256 divergente; interrompa a entrega.")

    with zipfile.ZipFile(path) as archive:
        entries = archive.infolist()
        names = [entry.filename for entry in entries]
        if len(names) != len(set(names)):
            raise ValueError("O ZIP contém nomes duplicados.")
        for name in names:
            parts = PurePosixPath(name).parts
            if name.startswith("/") or "\\" in name or ".." in parts:
                raise ValueError("O ZIP contém um caminho inválido.")
        main_plists = [name for name in names if re.fullmatch(r"Payload/[^/]+\.app/Info\.plist", name)]
        if len(main_plists) != 1:
            raise ValueError("Esperado exatamente um Payload/Nome.app/Info.plist.")
        main_path = main_plists[0]
        app_root = main_path.rsplit("/", 1)[0]

        def read_bundle(info_path: str, is_main: bool = False) -> dict:
            entry = archive.getinfo(info_path)
            if entry.file_size > 2 * 1024 * 1024:
                raise ValueError("Info.plist excede o limite de inspeção de 2 MiB.")
            info = plistlib.loads(archive.read(entry))
            if not isinstance(info, dict):
                raise ValueError("Info.plist deve conter um dicionário.")
            fields = ("CFBundleIdentifier", "CFBundleShortVersionString", "CFBundleVersion", "CFBundleExecutable")
            for key in fields:
                if not isinstance(info.get(key), str) or not info[key].strip():
                    raise ValueError(f"Campo ausente ou inválido: {key} em {info_path}.")
            platforms = info.get("CFBundleSupportedPlatforms", [])
            if not isinstance(platforms, list) or (is_main and "iPhoneOS" not in platforms) or "iPhoneSimulator" in platforms:
                raise ValueError(f"Destino incompatível com iPhoneOS em {info_path}.")
            executable = info["CFBundleExecutable"]
            if "/" in executable or "\\" in executable or executable in (".", ".."):
                raise ValueError("Nome de executável inválido.")
            executable_path = info_path.rsplit("/", 1)[0] + "/" + executable
            if executable_path not in names or archive.getinfo(executable_path).file_size == 0:
                raise ValueError(f"Executável ausente ou vazio em {info_path}.")
            return {
                "bundle_id": info["CFBundleIdentifier"],
                "version": info["CFBundleShortVersionString"],
                "build": info["CFBundleVersion"],
                "minimum_ios": info.get("MinimumOSVersion"),
                "platforms": platforms,
            }

        app = read_bundle(main_path, is_main=True)
        extension_plists = sorted(name for name in names if name.startswith(app_root + "/PlugIns/")
                                  and re.fullmatch(re.escape(app_root) + r"/PlugIns/[^/]+\.appex/Info\.plist", name))
        extension_roots = {name.split("/", 4)[3] for name in names
                           if name.startswith(app_root + "/PlugIns/") and len(name.split("/")) >= 4
                           and name.split("/")[3].endswith(".appex")}
        if len(extension_roots) != len(extension_plists):
            raise ValueError("Uma extensão .appex não possui Info.plist.")
        extensions = []
        identifiers = {app["bundle_id"]}
        for info_path in extension_plists:
            extension = read_bundle(info_path)
            if (extension["version"], extension["build"]) != (app["version"], app["build"]):
                raise ValueError("Versão/build da extensão divergem do app principal.")
            if not extension["bundle_id"].startswith(app["bundle_id"] + "."):
                raise ValueError("Bundle ID da extensão não deriva do app principal.")
            if extension["bundle_id"] in identifiers:
                raise ValueError("Bundle ID repetido no pacote.")
            identifiers.add(extension["bundle_id"])
            extensions.append(extension)
        return {
            "sha256": actual_hash,
            "checksum_compared": checksum_path is not None,
            "app": app,
            "extensions": extensions,
            "scope": "Estrutura e metadados; assinatura, entitlements e funcionamento não verificados.",
        }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ipa", type=Path, help="IPA a inspecionar, sem extraí-lo")
    parser.add_argument("--sha256-file", type=Path, help="Arquivo com SHA-256 no início, gerado junto ao IPA")
    args = parser.parse_args()
    try:
        result = inspect_ipa(args.ipa, args.sha256_file)
    except (OSError, ValueError, KeyError, zipfile.BadZipFile, plistlib.InvalidFileException, ExpatError) as error:
        print(f"Falha: {error}", file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
