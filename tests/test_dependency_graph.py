"""The dependency graph between the stack's repositories obeys its rules.

``scripts/dependency_graph.py`` reads every submodule's ``pyproject.toml`` and
imports and checks them against the rules on ``docs/api/dependency_graph.md``.
These tests fail on a broken rule not in ``KNOWN``, on a ``KNOWN`` entry that
is fixed (so the list only shrinks), and on a stale diagram in the page or the
README. It reads files only, so it runs in every environment.
"""

from __future__ import annotations

import ast
import importlib.util
import sys
from dataclasses import replace
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "dependency_graph.py"
if not (ROOT / "references" / "geostack" / "pipekit" / "pyproject.toml").exists():
    pytest.skip("the submodules are not checked out", allow_module_level=True)

_spec = importlib.util.spec_from_file_location("dependency_graph", SCRIPT)
assert _spec is not None and _spec.loader is not None
dg = importlib.util.module_from_spec(_spec)
sys.modules["dependency_graph"] = dg  # dataclasses look their module up
_spec.loader.exec_module(dg)

GRAPH = dg.build()


def test_no_new_violation_and_none_fixed() -> None:
    new, gone = dg.check(GRAPH)
    assert not new, f"the graph breaks a rule (docs/api/dependency_graph.md): {new}"
    assert not gone, f"{gone} are fixed: remove them from KNOWN in {SCRIPT.name}"


def test_every_repository_has_a_tier() -> None:
    for repo, layer in GRAPH.repos.items():
        assert repo in dg.TIERS[layer], f"{repo}: add it to TIERS ({layer})"


@pytest.mark.parametrize("page", dg.PAGES, ids=lambda p: p.name)
def test_page_is_current(page: Path) -> None:
    assert dg.render(page, GRAPH) == page.read_text(encoding="utf-8"), (
        f"{page.relative_to(ROOT)} is stale: run `make dependency-graph`"
    )


def test_the_cycle_check_is_live() -> None:
    # a re-export of geoops from pipekit (a counterfactual) must close a cycle
    # through geotoolz → pipekit
    edges = [(e.source, e.target) for e in GRAPH.edges] + [("pipekit", "geotoolz")]
    # geophysix and radiomax lie on it too: geotoolz → radiomax → … → pipekit
    loops = dg.sccs(list(GRAPH.repos), edges)
    assert any({"geotoolz", "pipekit"} <= set(loop) for loop in loops)


def _with_dependency(source: str, target: str) -> dg.Graph:
    """The graph with one more base dependency, source → target."""
    pkg = GRAPH.pkgs[source]
    pkgs = {**GRAPH.pkgs, source: replace(pkg, base=pkg.base | {target})}
    return dg.graph(pkgs, GRAPH.imports)


def _with_import(
    source: str, target: str, where: str, *, eager: bool = False
) -> dg.Graph:
    """The graph with one more module-level import, in a new file."""
    imp = {p: dict(found) for p, found in GRAPH.imports.items()}
    new = dg.Import(target, where, "module", eager)
    imp[source][target] = [*imp[source].get(target, []), new]
    return dg.graph(GRAPH.pkgs, imp)


def test_a_reverse_layer_edge_is_caught() -> None:
    broken = _with_dependency("gaussx", "plumax")
    assert ("upward", "gaussx", "plumax") in dg.violations(broken)


def test_geostack_may_import_geonumerics_but_not_the_reverse() -> None:
    for user in ("geotoolz-ops", "xrtoolz-ops"):
        found = dg.violations(_with_dependency(user, "gridax"))
        assert not any(key[1:] == (user, "gridax") for key in found)
    assert ("upward", "gridax", "geotoolz-ops") in dg.violations(
        _with_dependency("gridax", "geotoolz-ops")
    )
    # each guard is rendered from the same ranks
    _, source = dg.guard("gridax", GRAPH)
    assert '"geoops": "geotoolz-ops"' in source.split("ALLOWED")[0]  # forbidden
    _, source = dg.guard("geotoolz", GRAPH)
    assert '"gridax": "gridax"' not in source.split("ALLOWED")[0]
    assert '"gridax": "gridax"' in source


def test_core_sits_below_geonumerics_and_geostack() -> None:
    # Core repositories keep their submodule directory but rank below both
    assert GRAPH.repos["pipekit"] == GRAPH.repos["functax"] == "core"
    for user in ("geotoolz-ops", "gridax"):
        found = dg.violations(_with_dependency(user, "functax"))
        assert ("upward", user, "functax") not in found
    assert ("upward", "functax", "geotoolz-ops") in dg.violations(
        _with_dependency("functax", "geotoolz-ops")
    )
    # two Core repositories of one tier still may not import each other
    assert ("tier", "gaussx", "pipekit") in dg.violations(
        _with_dependency("gaussx", "pipekit")
    )
    _, source = dg.guard("gaussx", GRAPH)
    assert '"pipekit": "pipekit"' in source.split("ALLOWED")[0]  # forbidden


def test_a_second_package_edge_between_known_repositories_is_new() -> None:
    new, _ = dg.check(_with_dependency("pipekit-cycle", "geotoolz-cloud"))
    assert ("upward", "pipekit-cycle", "geotoolz-cloud") in new


def test_a_second_undeclared_import_is_new() -> None:
    new, _ = dg.check(_with_import("radtrax", "filterax", "src/radtrax/new.py"))
    assert set(new) == {("undeclared", "radtrax:src/radtrax/new.py", "filterax")}


def test_an_extra_does_not_declare_what_import_runs() -> None:
    # vardax is an extra of plumax: enough for an optional module only
    where = "src/plumax/new.py"
    key = ("undeclared", f"plumax:{where}", "vardax")
    assert key not in dg.violations(_with_import("plumax", "vardax", where))
    eager = _with_import("plumax", "vardax", where, eager=True)
    assert key in dg.violations(eager)


def test_eager_modules_follow_module_level_imports(tmp_path: Path) -> None:
    pkg = tmp_path / "src" / "pkg"
    (pkg / "sub").mkdir(parents=True)
    (pkg / "__init__.py").write_text("from . import a\nfrom .sub import b\n")
    (pkg / "a.py").write_text("def f():\n    from . import lazy\n")
    (pkg / "sub" / "__init__.py").write_text("")
    (pkg / "sub" / "b.py").write_text("from ..c import x\n")
    for name in ("lazy", "c", "optional"):
        (pkg / f"{name}.py").write_text("")
    parsed = {}
    for f in dg._files(pkg):
        module, package = dg._dotted(f, pkg)
        parsed[module] = dg._imports(ast.parse(f.read_text()), package)
    assert dg._eager(parsed, [pkg]) == {"pkg", "pkg.a", "pkg.sub", "pkg.sub.b", "pkg.c"}


def test_a_stub_import_is_a_typing_only_edge(tmp_path: Path) -> None:
    pkg = tmp_path / "src" / "gaussx"
    pkg.mkdir(parents=True)
    (pkg / "__init__.py").write_text("")
    (pkg / "__init__.pyi").write_text("from pipekit import Operator\n")
    pkgs = {**GRAPH.pkgs, "gaussx": replace(GRAPH.pkgs["gaussx"], modules=[pkg])}
    pkgs["gaussx"] = replace(pkgs["gaussx"], path=tmp_path)
    imp = dg.imports(pkgs)
    assert imp["gaussx"]["pipekit"][0].how == "typing"
    found = dg.violations(dg.graph(pkgs, imp))
    assert ("tier", "gaussx", "pipekit") in found
    assert not any(k[0] == "undeclared" and k[2] == "pipekit" for k in found)


def test_poetry_optional_dependencies_are_extras() -> None:
    project = {
        "dependencies": {
            "python": ">=3.11",
            "numpy": ">=1",
            "Pydantic": {"version": ">=2", "optional": True},
        },
        "extras": {"web": ["requests"]},
    }
    assert dg.declared(project) == ({"python", "numpy"}, {"pydantic", "requests"})


def test_a_stale_tier_is_caught(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(dg.TIERS["geoml"], "gone", 0)
    assert ("stale-tier", "gone", "geoml") in dg.violations(GRAPH)


def test_every_edge_of_a_longer_cycle_is_red() -> None:
    # a counterfactual geoops → plumax closes geotoolz → plumax → radtrax → geotoolz
    g = _with_dependency("geotoolz-ops", "plumax")
    lines = dg.mermaid(g, "```mermaid").splitlines()
    drawn = [line.split() for line in lines if "-->" in line or "-.->" in line]
    loop = {"geotoolz", "plumax", "radtrax"}
    on_loop = {str(i) for i, (a, _, b) in enumerate(drawn) if {a, b} <= loop}
    style = next(line for line in lines if "linkStyle" in line)
    assert set(style.split()[1].split(",")) == on_loop
    assert len(on_loop) >= 3


IMPORTS = """
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    import a
else:
    import b
if not TYPE_CHECKING:
    import c
else:
    import d
try:
    import e
except ImportError:
    import f
else:
    import g
finally:
    import h
def lazy():
    import i
"""


def test_imports_are_classified_by_branch() -> None:
    found = dict(dg._imports(ast.parse(IMPORTS)))
    del found["typing.TYPE_CHECKING"]  # from m import a gives m and m.a
    assert found == {
        "typing": "module",
        "a": "typing",
        "b": "module",
        "c": "module",
        "d": "typing",
        "e": "guarded",
        "f": "guarded",
        "g": "guarded",
        "h": "module",
        "i": "lazy",
    }


def test_namespace_and_single_file_roots_are_found(tmp_path: Path) -> None:
    (tmp_path / "src" / "ns" / "inner").mkdir(parents=True)
    (tmp_path / "src" / "ns" / "inner" / "mod.py").write_text("")
    (tmp_path / "src" / "single.py").write_text("")
    (tmp_path / "src" / "tests").mkdir()
    (tmp_path / "src" / "tests" / "test_x.py").write_text("")
    roots = dg._roots({}, tmp_path)
    assert [dg._module_name(r) for r in roots] == ["ns", "single"]
    hatch = {
        "tool": {"hatch": {"build": {"targets": {"wheel": {"packages": ["src/ns"]}}}}}
    }
    assert dg._roots(hatch, tmp_path) == [tmp_path / "src" / "ns"]


@pytest.mark.parametrize("repo", sorted(GRAPH.repos))
def test_every_guard_renders(repo: str) -> None:
    path, source = dg.guard(repo, GRAPH)
    assert path.endswith("test_dependency_rules.py")
    # run its freshness check as if it sat at its path in the submodule: it
    # rediscovers the packages and their roots the way this script does
    where = dg.repo_path(repo) / path
    namespace = {"__file__": str(where), "__name__": "guard"}
    exec(compile(source, str(where), "exec"), namespace)
    namespace["test_packages_are_current"]()


def test_xrtoolz_may_import_geotoolz_but_not_the_reverse() -> None:
    # inside geotoolz, the xrtoolz packages sit in package tier 2 above the rest
    assert dg.tier_of(GRAPH.pkgs["xrtoolz-ops"]) == 2
    assert dg.tier_of(GRAPH.pkgs["geotoolz-ops"]) == 1
    assert not any(k[0] == "package-tier" for k in dg.violations(GRAPH))
    assert ("package-tier", "geotoolz-ops", "xrtoolz-ops") in dg.violations(
        _with_dependency("geotoolz-ops", "xrtoolz-ops")
    )
    seeded = _with_import("geotoolz-ops", "xrtoolz-ops", "src/geoops/seeded.py")
    assert ("package-tier", "geotoolz-ops", "xrtoolz-ops") in dg.violations(seeded)
    # the case a cycle check misses: xrproducts depends on no geotoolz-catalog
    assert ("package-tier", "geotoolz-catalog", "xrtoolz-products") in dg.violations(
        _with_dependency("geotoolz-catalog", "xrtoolz-products")
    )


def test_the_package_cycle_check_is_live() -> None:
    # a re-export of xrops from pipekit-ops (a counterfactual) closes a cycle
    # through xrtoolz-ops → geotoolz-ops → pipekit-ops
    pairs = [(e.source, e.target) for e in GRAPH.pkg_edges]
    comps = dg.sccs(list(GRAPH.pkgs), [*pairs, ("pipekit-ops", "xrtoolz-ops")])
    loop = {"geotoolz-ops", "pipekit-ops", "xrtoolz-ops"}
    assert any(loop <= set(comp) for comp in comps)


def test_a_stale_package_tier_is_caught(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(dg.PACKAGE_TIERS, "geotoolz", {"gone": 2})
    assert ("stale-package-tier", "gone", "geotoolz") in dg.violations(GRAPH)


def test_the_geotoolz_guard_rejects_xrops_in_geoops() -> None:
    path, source = dg.guard("geotoolz", GRAPH)
    where = dg.repo_path("geotoolz") / path
    namespace = {"__file__": str(where), "__name__": "guard"}
    exec(compile(source, str(where), "exec"), namespace)
    seeded = namespace["ROOT"] / "packages/geotoolz-ops/src/geoops/seeded.py"
    namespace["_modules"] = lambda roots: {
        "geoops.seeded": (seeded, [("xrops", "module", 1)])
    }
    with pytest.raises(AssertionError, match="imports xrops"):
        namespace["test_no_import_points_up"]("geotoolz-ops")
    namespace["test_no_import_points_up"]("xrtoolz-products")  # the reverse is fine


def test_a_guard_catches_a_stale_import_root() -> None:
    path, source = dg.guard("pipekit", GRAPH)
    where = dg.REFS / "geostack" / "pipekit" / path
    namespace = {"__file__": str(where), "__name__": "guard"}
    exec(compile(source, str(where), "exec"), namespace)
    pyproject, roots = namespace["PACKAGES"]["pipekit-train"]
    namespace["PACKAGES"]["pipekit-train"] = (pyproject, roots[:-1])
    with pytest.raises(AssertionError, match="regenerate"):
        namespace["test_packages_are_current"]()


def test_layer_figure_is_current() -> None:
    """The README's layered figure is drawn from the page's graph: regenerate it."""
    path = ROOT / "docs" / "images" / "overview" / "make_figures.py"
    spec = importlib.util.spec_from_file_location("make_figures", path)
    assert spec is not None and spec.loader is not None
    figures = importlib.util.module_from_spec(spec)
    sys.modules["make_figures"] = figures  # dataclasses look their module up
    spec.loader.exec_module(figures)
    svg = path.parent / "dependency_graph.svg"
    assert figures.dependency_graph().render() == svg.read_text(encoding="utf-8"), (
        "docs/images/overview/dependency_graph.svg is stale: run make dependency-graph"
    )


def _split_gauss_flows(monkeypatch: pytest.MonkeyPatch) -> dg.Graph:
    """The graph as if gauss_flows were split in two (gauss_flows#173): the maps
    in Core tier 1 and the models, which build on them, in GeoML tier 0."""
    monkeypatch.setitem(
        dg.PACKAGE_LAYERS, "gauss_flows", {"gauss-flows-maps": ("core", 1)}
    )
    whole = GRAPH.pkgs["gauss-flows"]
    base = dg.repo_path("gauss_flows")
    maps = dg.Package(
        "gauss-flows-maps",
        "gauss_flows",
        "core",
        base / "packages" / "gauss-flows-maps",
        modules=[base / "packages" / "gauss-flows-maps" / "src" / "gauss_flows_maps"],
    )
    models = replace(whole, name="gauss-flows-models", base=whole.base | {maps.name})

    def renamed(names: set[str]) -> set[str]:
        return {models.name if n == whole.name else n for n in names}

    pkgs = {
        k: replace(v, base=renamed(v.base), extras=renamed(v.extras))
        for k, v in GRAPH.pkgs.items()
        if k != whole.name
    }
    pkgs |= {maps.name: maps, models.name: models}
    imp = {
        k: {(models.name if t == whole.name else t): ims for t, ims in v.items()}
        for k, v in GRAPH.imports.items()
        if k != whole.name
    }
    imp |= {maps.name: {}, models.name: GRAPH.imports[whole.name]}
    return dg.graph(pkgs, imp)


def _with_edge(g: dg.Graph, source: str, target: str) -> dg.Graph:
    pkg = g.pkgs[source]
    pkgs = {**g.pkgs, source: replace(pkg, base=pkg.base | {target})}
    return dg.graph(pkgs, g.imports)


def test_a_package_may_import_a_lower_layer_in_its_own_repository(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    split = _split_gauss_flows(monkeypatch)
    assert split.repos["gauss_flows"] == "geoml"
    assert split.pkgs["gauss-flows-maps"].layer == "core"
    assert dg.tier_of(split.pkgs["gauss-flows-maps"]) == 1
    assert dg.tier_of(split.pkgs["gauss-flows-models"]) == 0
    found = dg.violations(split)
    # models (GeoML 0) builds on maps (Core 1), which is not a package-tier edge
    assert not any(k[1:] == ("gauss-flows-models", "gauss-flows-maps") for k in found)
    assert not any(k[0] == "stale-package-layer" for k in found)
    # the reverse points up a layer
    broken = _with_edge(split, "gauss-flows-maps", "gauss-flows-models")
    assert (
        "upward",
        "gauss-flows-maps",
        "gauss-flows-models",
    ) in dg.violations(broken)
    # the tier table names the package under Core tier 1 and the repository in GeoML
    table = dg.tier_table(split).splitlines()
    assert any(
        row.startswith("| Core | 1 |") and "gauss_flows (gauss-flows-maps)" in row
        for row in table
    )
    assert any(r.startswith("| GeoML | 0 |") and "gauss_flows" in r for r in table)


def test_a_mixed_layer_guard_has_one_list_per_package(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    split = _split_gauss_flows(monkeypatch)
    path, source = dg.guard("gauss_flows", split)
    where = dg.repo_path("gauss_flows") / path
    namespace = {"__file__": str(where), "__name__": "guard"}
    exec(compile(source, str(where), "exec"), namespace)
    forbidden, inside = namespace["FORBIDDEN"], namespace["FORBIDDEN_INSIDE"]

    def lists(dist: str) -> dict[str, str]:
        return forbidden | inside.get(dist, {})

    # maps may not use models, geonnax or argminax; models may use maps
    assert {"gauss_flows", "geonnax", "argminax"} <= set(lists("gauss-flows-maps"))
    assert "gauss_flows_maps" not in lists("gauss-flows-models")
    assert "argminax" not in lists("gauss-flows-models")
    assert "geonnax" in lists("gauss-flows-models")

    def seed(dist: str, target: str) -> None:
        mod = "gauss_flows_maps" if dist == "gauss-flows-maps" else "gauss_flows"
        seeded = namespace["ROOT"] / f"packages/{dist}/src/{mod}/seeded.py"
        found = {f"{mod}.seeded": (seeded, [(target, "module", 1)])}
        namespace["_modules"] = lambda roots: found
        namespace["test_no_import_points_up"](dist)

    for target in ("gauss_flows", "geonnax", "argminax"):
        with pytest.raises(AssertionError, match=f"imports {target}"):
            seed("gauss-flows-maps", target)
    seed("gauss-flows-models", "gauss_flows_maps")  # the models build on the maps
    with pytest.raises(AssertionError, match="imports geonnax"):
        seed("gauss-flows-models", "geonnax")


def test_a_stale_package_layer_is_caught(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(dg.PACKAGE_LAYERS, "gauss_flows", {"gone": ("core", 1)})
    assert ("stale-package-layer", "gone", "gauss_flows") in dg.violations(GRAPH)
