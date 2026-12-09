"""Smoke and package-isolation hygiene tests."""

from __future__ import annotations

import ast
from pathlib import Path

SRC_ROOT = Path(__file__).resolve().parents[1] / "src"

FORBIDDEN_IMPORTS = {
    "fenics",
    "dolfin",
    "dolfinx",
    "firedrake",
    "skfem",
    "gmsh",
    "triangle",
    "meshpy",
    "pymc",
    "emcee",
    "gpy",
    "gpytorch",
    "chaospy",
    "salib",
    "openturns",
    "uqpy",
    "botorch",
    "optuna",
    "sklearn",
    "scikit_learn",
}


def _imported_top_level_modules(py_file: Path) -> set[str]:
    tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
    found: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                found.add(alias.name.split(".")[0].lower())
        elif isinstance(node, ast.ImportFrom) and node.module:
            found.add(node.module.split(".")[0].lower())
    return found


def test_packages_importable() -> None:
    import ufe
    import uqfe_adapter
    import uqkit

    assert ufe.__version__ == "0.1.0"
    assert uqkit.__version__ == "0.1.0"
    assert uqfe_adapter.__version__ == "0.1.0"


def test_package_isolation_and_no_forbidden_imports() -> None:
    for pkg_name, disallowed in [
        ("ufe", FORBIDDEN_IMPORTS | {"uqkit"}),
        ("uqkit", FORBIDDEN_IMPORTS | {"ufe"}),
        ("uqfe_adapter", FORBIDDEN_IMPORTS),
    ]:
        pkg_dir = SRC_ROOT / pkg_name
        for py_file in pkg_dir.rglob("*.py"):
            imported = _imported_top_level_modules(py_file)
            violations = imported & disallowed
            assert not violations, f"{py_file} imports disallowed modules: {sorted(violations)}"
