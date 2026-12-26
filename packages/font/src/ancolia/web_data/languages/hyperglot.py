"""The languages Hyperglot says a font covers."""

import os
import re
import subprocess
import sysconfig
from pathlib import Path
from tempfile import TemporaryDirectory

from ancolia.paths import CACHE

_PROGRAM = str(Path(sysconfig.get_path("scripts"), "hyperglot"))
"""Next to the running Python, so it is found even when the environment is not active."""

_ENTRY_START = re.compile(r"^(?=[a-z]{3}:)", re.MULTILINE)
_ENTRY = re.compile(r"(?P<code>[a-z]{3}):.*?^  name: (?P<name>.+?)$", re.MULTILINE | re.DOTALL)


def covered_languages(font: Path) -> dict[str, str]:
    """Three-letter code -> name."""
    entries = map(_ENTRY.match, _ENTRY_START.split(_report(font)))
    return {entry["code"]: entry["name"] for entry in entries if entry}


def _report(font: Path) -> str:
    with TemporaryDirectory() as folder:
        report = Path(folder) / "report.yaml"
        command = [
            _PROGRAM,
            "-o",
            "primary",
            "--no-shaping",
            "-y",
            str(report),
            str(font.resolve()),
        ]
        # On Windows, the program fails to print names outside the encoding of the terminal.
        utf8 = {**os.environ, "PYTHONUTF8": "1"}
        # It leaves a cache of its own in the current folder.
        CACHE.mkdir(exist_ok=True)
        subprocess.run(command, check=True, capture_output=True, env=utf8, cwd=CACHE)
        return report.read_text(encoding="utf-8")
