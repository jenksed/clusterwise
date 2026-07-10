#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path

from build import build_site
from check_generated import compare_trees
from lib.project import ROOT, load_project
from lib.validation import validate_project
from link_check import check_site


FIXED_TIME = (2026, 1, 1, 0, 0, 0)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_reproducible_zip(source: Path, destination: Path) -> None:
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(item for item in source.rglob("*") if item.is_file()):
            relative = path.relative_to(source).as_posix()
            info = zipfile.ZipInfo(relative, FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())


def main() -> int:
    project = load_project(ROOT)
    validation = validate_project(project)
    if not validation.ok:
        print("Release stopped: source validation failed.")
        return 1
    tests = subprocess.run(["python3", "-m", "unittest", "discover", "-s", "tests", "-v"], cwd=ROOT, check=False)
    if tests.returncode:
        print("Release stopped: tests failed.")
        return tests.returncode
    version = project.registries["versions"]["site_version"]
    release_dir = ROOT / "release"
    release_dir.mkdir(exist_ok=True)
    archive_path = release_dir / f"clusterwise-{version}.zip"
    with tempfile.TemporaryDirectory(prefix="clusterwise-release-") as directory:
        workspace = Path(directory)
        fresh_site = workspace / "package" / "site"
        if build_site(fresh_site):
            return 1
        differences = compare_trees(fresh_site, ROOT / "site")
        if differences:
            print("Release stopped: committed site/ differs from source.")
            for item in differences:
                print(f"  ERROR {item}")
            return 1
        errors, _external = check_site(fresh_site)
        if errors:
            print("Release stopped: built-site link or offline checks failed.")
            for item in errors:
                print(f"  ERROR {item}")
            return 1
        package = workspace / "package"
        for filename in ("LICENSE", "ATTRIBUTION.md", "THIRD_PARTY_CONTENT.md"):
            shutil.copy2(ROOT / filename, package / filename)
        (package / "README.txt").write_text(
            "Clusterwise offline release\n\nServe the site directory with a basic HTTP server:\n\n"
            "  python3 -m http.server -d site 8080\n\nThen open http://localhost:8080.\n",
            encoding="utf-8",
        )
        files = sorted(path for path in package.rglob("*") if path.is_file())
        manifest = "\n".join(f"{sha256(path)}  {path.relative_to(package).as_posix()}" for path in files) + "\n"
        (package / "MANIFEST.sha256").write_text(manifest, encoding="utf-8")
        write_reproducible_zip(package, archive_path)
    print(f"Created {archive_path} ({archive_path.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
