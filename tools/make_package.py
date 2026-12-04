#!/usr/bin/env python3
"""Assemble the release folder of Colossus Addon Mod - Ordinances.

    python tools/make_package.py                  # -> release-package/Colossus Addon Mod - Ordinances (V 3.3)/
    python tools/make_package.py -o out
    python tools/make_package.py --names          # print folder/archive names (key=value) and exit

The release folder holds the a_CAM folder built by tools/build_dat.py and the files in
package/, copied unchanged. The version comes from the VERSION file (MAJOR.MINOR.PATCH);
names drop a .0 patch, so 3.3.0 gives "(V 3.3)" and "..._V_3.3.zip".

Requires Python 3.8+ and no third-party modules.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSION_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)(-[0-9A-Za-z.]+)?$")


def read_version():
    with open(os.path.join(REPO, "VERSION"), encoding="ascii") as fh:
        version = fh.read().strip()
    if not VERSION_RE.match(version):
        sys.exit(f"error: VERSION must look like 3.3.0 or 3.3.0-rc.1, not {version!r}")
    return version


def names(version):
    major, minor, patch, pre = VERSION_RE.match(version).groups()
    short = f"{major}.{minor}" + ("" if patch == "0" else f".{patch}") + (pre or "")
    return {
        "version": version,
        "folder": f"Colossus Addon Mod - Ordinances (V {short})",
        "archive": f"Colossus_Addon_Mod_-_Ordinances_V_{short}.zip",
    }


def main():
    ap = argparse.ArgumentParser(description="Assemble the release folder.")
    ap.add_argument("-o", "--output", default=os.path.join(REPO, "release-package"),
                    help="directory that receives the release folder (default: ./release-package)")
    ap.add_argument("--names", action="store_true", help="print the release names and exit")
    args = ap.parse_args()

    info = names(read_version())
    if args.names:
        for key, value in info.items():
            print(f"{key}={value}")
        return 0

    target = os.path.join(args.output, info["folder"])
    if os.path.exists(target):
        shutil.rmtree(target)
    os.makedirs(target)
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable, os.path.join(REPO, "tools", "build_dat.py"), "-b", tmp], check=True)
        shutil.copytree(os.path.join(tmp, "a_CAM"), os.path.join(target, "a_CAM"))
    for entry in sorted(os.listdir(os.path.join(REPO, "package"))):
        src = os.path.join(REPO, "package", entry)
        dst = os.path.join(target, entry)
        if os.path.isdir(src):
            shutil.copytree(src, dst)
        else:
            shutil.copy2(src, dst)
    print(target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
