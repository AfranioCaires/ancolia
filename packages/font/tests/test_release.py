"""The release workflow raises the version in several files; they must agree."""

import json
import tomllib

from ancolia import __version__
from ancolia.opentype.naming import VERSION
from ancolia.paths import PROJECT, WEBFONT


def test_every_file_has_the_same_version():
    project = tomllib.loads((PROJECT / "pyproject.toml").read_text(encoding="utf-8"))
    package = json.loads((WEBFONT / "package.json").read_text(encoding="utf-8"))
    assert project["project"]["version"] == package["version"] == __version__


def test_the_font_carries_the_version():
    major, minor, patch = __version__.split(".")
    assert f"{major}.{minor}{int(patch):02d}" == VERSION
