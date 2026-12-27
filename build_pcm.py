"""Build the KiCad PCM release assets using only the Python standard library."""
import hashlib
import json
from pathlib import Path
import re
import sys
import time
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parent
out = root / "dist"
out.mkdir(exist_ok=True)
tag = sys.argv[1]
if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag):
    sys.exit("Expected a release tag like v0.1.0")
base = f"https://github.com/kronborg6/kicad-libraries/releases/download/{tag}/"
meta = json.loads((root / "package.json.in").read_text(encoding="utf-8"))
version = dict(version=tag[1:], status="testing", kicad_version="10.0")
meta["versions"] = [version]
stamp = int(time.time())


def encode(data):
    return (json.dumps(data, indent=2) + "\n").encode()


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def resource(path):
    return dict(url=base + path.name, sha256=digest(path), update_timestamp=stamp)


# Keep the source nickname for manual installs. PCM adds its default prefix.
symbol = root / "Symbol/Kronborg_Modules.kicad_sym"
source = symbol.read_text(encoding="utf-8")
link = 'Kronborg_Modules:ESP32-C6_SuperMini'
if source.count(f'(property "Footprint" "{link}"') != 1:
    sys.exit("Check SuperMini symbol footprint assignment")
packaged = source.replace(f'"{link}"', f'"PCM_{link}"')
files = sorted(root.glob("Kronborg_Modules.pretty/*.kicad_mod"))
if not files:
    sys.exit("Missing footprint library")
icon = root / "resources/icon.png"
archive = out / "kronborg-kicad-libraries.zip"
with ZipFile(archive, "w", ZIP_DEFLATED) as z:
    z.writestr("metadata.json", encode(meta))
    z.write(icon, "resources/icon.png")
    z.write(root / "LICENSE", "resources/LICENSE")
    z.writestr("symbols/" + symbol.name, packaged.encode("utf-8"))
    for path in files:
        z.write(path, "footprints/" + path.relative_to(root).as_posix())
    size = sum(item.file_size for item in z.infolist())

version.update(download_url=base + archive.name, download_sha256=digest(archive),
               download_size=archive.stat().st_size, install_size=size)
packages = out / "packages.json"
packages.write_bytes(encode({"packages": [meta]}))
icons = out / "resources.zip"
with ZipFile(icons, "w", ZIP_DEFLATED) as z:
    z.write(icon, meta["identifier"] + "/icon.png")
(out / "repository.json").write_bytes(encode(dict(
    name=meta["name"], packages=resource(packages), resources=resource(icons))))
