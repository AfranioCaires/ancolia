"""House style that the linter has no rule for."""

import ast

import pytest

from ancolia.paths import PROJECT

MODULES = sorted((PROJECT / "src").rglob("*.py"))
LONGEST_MODULE = 200


@pytest.mark.parametrize("path", MODULES, ids=lambda path: path.relative_to(PROJECT).as_posix())
def test_module_is_short_and_has_no_else(path):
    text = path.read_text(encoding="utf-8")
    assert len(text.splitlines()) <= LONGEST_MODULE
    branches = [node for node in ast.walk(ast.parse(text)) if getattr(node, "orelse", None)]
    assert [node.lineno for node in branches] == []
