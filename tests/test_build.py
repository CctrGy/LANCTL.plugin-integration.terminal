import importlib.util
import zipfile
from pathlib import Path


def test_package_excludes_repository_and_development_files(tmp_path):
    root = Path(__file__).resolve().parents[1]
    spec = importlib.util.spec_from_file_location("plugin_build", root / "tools/build.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    package = tmp_path / "plugin.lcp"
    module.pack(package)
    with zipfile.ZipFile(package) as archive:
        names = archive.namelist()
    assert "plugin.info" in names and "main.exec" in names
    assert all(
        name.split("/")[0]
        in {"plugin.info", "main.exec", "README.md", "api", "assets", "config", "meta"}
        for name in names
    )
