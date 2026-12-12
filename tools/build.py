"""Build only plugin payload; never package Git, tests, tools or secrets."""

import argparse
import json
import shutil
import tempfile
from pathlib import Path

from lanctl.core.plugins.package import build_package

ROOT = Path(__file__).resolve().parents[1]


def pack(output=None, signing_key=None):
    info = json.loads((ROOT / "plugin.info").read_text(encoding="utf-8"))
    target = Path(output) if output else ROOT / "dist" / f"{info['id']}-{info['version']}.lcp"
    with tempfile.TemporaryDirectory(prefix="lanctl-plugin-build-") as temporary:
        staging = Path(temporary) / "payload"
        staging.mkdir()
        for name in ("plugin.info", "main.exec", "README.md", "api", "assets", "config"):
            source = ROOT / name
            if source.is_dir():
                shutil.copytree(source, staging / name)
            elif source.is_file():
                shutil.copy2(source, staging / name)
        return build_package(staging, target, overwrite=True, signing_key=signing_key)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--signing-key", type=Path)
    args = parser.parse_args()
    print(pack(args.output, args.signing_key)["path"])
