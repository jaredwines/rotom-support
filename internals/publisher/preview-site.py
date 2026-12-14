#!/usr/bin/env python3
"""Build an isolated RS site preview from the current checkout, without publishing."""

import argparse
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--sudo-docker", action="store_true",
        help="use sudo -n for Docker only, when already authorized",
    )
    parser.add_argument(
        "--contains", action="append", nargs=2, metavar=("SITE_PAGE", "TEXT"),
        default=[], help="require text in a rendered page, such as index.html",
    )
    args = parser.parse_args()

    repo = Path(__file__).resolve().parents[2]
    publisher = repo / "internals/publisher"
    sync = (publisher / "sync").read_text(encoding="utf-8")
    images = set(re.findall(r"squidfunk/mkdocs-material@sha256:[0-9a-f]{64}", sync))
    if len(images) != 1:
        parser.error("expected one pinned MkDocs image in internals/publisher/sync")
    image = images.pop()

    with tempfile.TemporaryDirectory(prefix="rs-preview-input-") as input_name, \
            tempfile.TemporaryDirectory(prefix="rs-preview-site-") as site_name:
        stage = Path(input_name)
        site = Path(site_name)
        subprocess.run(
            [sys.executable, str(publisher / "build-input.py"), str(repo), str(stage)],
            check=True,
        )
        docker = ["sudo", "-n", "docker"] if args.sudo_docker else ["docker"]
        command = docker + [
            "run", "--rm", "--network", "none", "--security-opt", "no-new-privileges",
            "--cap-drop", "ALL", "--user", f"{os.getuid()}:{os.getgid()}",
            "-v", f"{stage / 'docs'}:/docs:ro",
            "-v", f"{stage / 'mkdocs.yml'}:/mkdocs.yml:ro",
            "-v", f"{site}:/site",
            image, "build", "--clean", "--config-file", "/mkdocs.yml",
        ]
        try:
            subprocess.run(command, check=True)
        except subprocess.CalledProcessError as exc:
            print(f"Preview build failed (Docker exit {exc.returncode}).", file=sys.stderr)
            if not args.sudo_docker:
                print("If Docker needs authorized sudo, retry with --sudo-docker.", file=sys.stderr)
            return 1
        except OSError as exc:
            print(f"Preview build could not start Docker: {exc}", file=sys.stderr)
            return 1

        for required in ("index.html", "runbook/00-Rotom-Change-Log/index.html",
                         "runbook/09-RS-Change-History/index.html"):
            if not (site / required).is_file():
                print(f"Missing rendered page: {required}", file=sys.stderr)
                return 1
        for page, expected in args.contains:
            target = Path(page)
            if target.is_absolute() or ".." in target.parts:
                parser.error(f"unsafe page path: {page}")
            rendered = site / target
            if not rendered.is_file() or expected not in rendered.read_text(encoding="utf-8"):
                print(f"Rendered page lacks expected text: {page}", file=sys.stderr)
                return 1

    print("ISOLATED RS SITE PREVIEW: PASS (no publication)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
