#!/usr/bin/env python3
"""Validate and query the knowledge graph stored in nodes/*.md.

  kg.py check          validate; exit 1 on errors
  kg.py build          validate, then write ui/graph.js and OVERVIEW.md
  kg.py path NODE      learning path to NODE (essential prerequisites, in order)
  kg.py show NODE      a node's outgoing and incoming edges
"""
import json
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TYPES = {"field", "question", "idea", "position", "concept", "result", "theory", "problem", "method"}
CONTENT = TYPES - {"field", "question"}
CROSS_CUTTING = {"field", "question"}  # entry points that need no parent field
# edge type -> (allowed source types, allowed target types)
EDGES = {
    "part_of": (TYPES, {"field"}),
    "requires": (CONTENT, CONTENT),
    "specializes": (CONTENT, CONTENT | {"question"}),
    "addresses": (CONTENT, {"problem", "question"}),
    "embodies": (CONTENT, {"idea", "position"}),
    "supports": (CONTENT, {"idea", "position", "theory"}),
    "challenges": (CONTENT, {"idea", "position", "theory"}),
    "limits": (CONTENT, CONTENT),
    "used_in": (CONTENT, CONTENT),
    "influenced": (CONTENT, CONTENT),
    "equivalent_to": (CONTENT, CONTENT),
    "analogous_to": (CONTENT, CONTENT),
    "related_to": (TYPES, TYPES),
}
SYMMETRIC = ("analogous_to", "equivalent_to")  # recorded on one side only
ACYCLIC = ("part_of", "requires", "specializes", "influenced")
MAX_PER_FIELD = 12  # core and standard nodes in one field, to keep the map balanced
LEVELS = ("core", "standard", "detail")  # most to least important
# core questions are shown in these groups, in this order
GROUPS = ("What there is", "How things come about", "How we know", "What to do and build")
META = {"id", "type", "title", "level", "group", "year", "key_nodes", "references"}
REF_KEYS = {"title", "authors", "url", "covers", "checked", "confirmed"}


def load():
    nodes, edges, errors = {}, [], []
    for path in sorted((ROOT / "nodes").glob("*.md")):
        parts = path.read_text(encoding="utf-8").split("---\n", 2)
        if len(parts) != 3 or parts[0]:
            errors.append(f"{path.name}: missing front matter")
            continue
        try:
            meta = yaml.safe_load(parts[1])
        except yaml.YAMLError as exc:
            errors.append(f"{path.name}: invalid YAML: {exc}")
            continue
        if not isinstance(meta, dict) or not {"id", "type", "title"} <= meta.keys():
            errors.append(f"{path.name}: needs id, type and title")
            continue
        nid = meta["id"]
        if nid != path.stem:
            errors.append(f"{path.name}: id '{nid}' differs from file name")
        for key in meta.keys() - META - EDGES.keys():
            errors.append(f"{nid}: unknown key '{key}'")
        nodes[nid] = {
            "id": nid, "type": meta["type"], "title": meta["title"],
            "level": meta.get("level"), "group": meta.get("group"), "year": meta.get("year"), "key_nodes": meta.get("key_nodes", []), "summary": parts[2].strip(),
            "references": [{k: str(v) if k in ("checked", "confirmed") else v for k, v in r.items()}
                           if isinstance(r, dict) else r for r in meta.get("references") or []],
        }
        for kind in EDGES:
            for i, item in enumerate(meta.get(kind) or []):
                if isinstance(item, str):
                    item = {"to": item}
                if "to" not in item:
                    errors.append(f"{nid}: {kind} entry without 'to'")
                    continue
                edge = {"from": nid, "type": kind, **item}
                if kind == "part_of":
                    edge["primary"] = i == 0
                edges.append(edge)
    return nodes, edges, errors


def find_cycle(adj):
    state, stack = {}, []

    def visit(n):
        state[n] = 1
        stack.append(n)
        for m in adj.get(n, []):
            if state.get(m) == 1:
                return stack[stack.index(m):] + [m]
            if m not in state and (found := visit(m)):
                return found
        stack.pop()
        state[n] = 2

    for n in list(adj):
        if n not in state and (found := visit(n)):
            return found


def adjacency(edges, kind, essential=False):
    adj = {}
    for e in edges:
        if e["type"] == kind and not (essential and e.get("strength") == "helpful"):
            adj.setdefault(e["from"], []).append(e["to"])
    return adj


def check(nodes, edges, errors):
    errors, warnings = list(errors), []
    for n in nodes.values():
        if n["type"] not in TYPES:
            errors.append(f"{n['id']}: unknown type '{n['type']}'")
        if n["type"] in CROSS_CUTTING:
            if n["level"]:
                errors.append(f"{n['id']}: a {n['type']} is always shown and takes no level")
        elif n["level"] not in LEVELS:
            errors.append(f"{n['id']}: level must be one of {', '.join(LEVELS)}")
        if n["year"] is not None and not isinstance(n["year"], int):
            errors.append(f"{n['id']}: year must be a whole number, negative for BCE")
        for r in n["references"]:
            if not isinstance(r, dict) or not {"title", "authors", "covers"} <= r.keys() or r.keys() - REF_KEYS:
                errors.append(f"{n['id']}: a reference needs title, authors and covers; url, checked and confirmed are optional")
            elif not str(r.get("url", "https://")).startswith("https://"):
                errors.append(f"{n['id']}: reference url must start with https://")
        if not n["summary"]:
            errors.append(f"{n['id']}: empty summary")
        for k in n["key_nodes"]:
            if k not in nodes:
                errors.append(f"{n['id']}: key node '{k}' does not exist")
        if n["type"] == "question" and n["group"] not in GROUPS:
            errors.append(f"{n['id']}: question needs a group, one of {', '.join(GROUPS)}")
        if n["type"] != "question" and n["group"]:
            errors.append(f"{n['id']}: only questions have a group")
        if n["type"] == "field" and not n["key_nodes"]:
            errors.append(f"{n['id']}: field without key_nodes")
    for (a, k, b), count in Counter((e["from"], e["type"], e["to"]) for e in edges).items():
        if count > 1:
            errors.append(f"{a} -{k}-> {b}: duplicate edge")
    for kind in SYMMETRIC:
        pairs = {(e["from"], e["to"]) for e in edges if e["type"] == kind}
        for a, b in pairs:
            if a < b and (b, a) in pairs:
                errors.append(f"{a} -{kind}- {b}: symmetric, so record it on one side only")
    required = {(e["to"], e["from"]) for e in edges if e["type"] == "requires"}
    for e in edges:
        if e["type"] == "used_in" and (e["from"], e["to"]) in required:
            errors.append(f"{e['from']} -used_in-> {e['to']}: already stated by 'requires'")
    neighbours = {n: set() for n in nodes}
    for e in edges:
        a, kind, b = e["from"], e["type"], e["to"]
        name = f"{a} -{kind}-> {b}"
        if b not in nodes:
            errors.append(f"{name}: target does not exist")
            continue
        if a == b:
            errors.append(f"{name}: self-loop")
        sources, targets = EDGES[kind]
        if nodes[a]["type"] not in sources or nodes[b]["type"] not in targets:
            errors.append(f"{name}: not allowed for {nodes[a]['type']} -> {nodes[b]['type']}")
        if kind != "part_of":
            neighbours[a].add(b)
            neighbours[b].add(a)
            if not e.get("why"):
                errors.append(f"{name}: missing 'why'")
        if kind == "influenced":
            ya, yb = nodes[a]["year"], nodes[b]["year"]
            if ya is None or yb is None:
                errors.append(f"{name}: both nodes need a year")
            elif isinstance(ya, int) and isinstance(yb, int) and ya > yb:
                errors.append(f"{name}: runs backwards in time ({ya} to {yb})")
        la, lb = nodes[a]["level"], nodes[b]["level"]
        if kind == "requires" and e.get("strength") == "essential" and la in LEVELS and lb == "detail" and la != "detail":
            errors.append(f"{name}: a {la} node cannot essentially require a detail")
        if kind == "requires" and e.get("strength") not in ("essential", "helpful"):
            errors.append(f"{name}: strength must be essential or helpful")
        if kind == "related_to" and not e.get("label"):
            errors.append(f"{name}: missing label")
    for kind in ACYCLIC:
        if cycle := find_cycle(adjacency(edges, kind)):
            errors.append(f"cycle in {kind}: {' -> '.join(cycle)}")
    with_core = {e["to"] for e in edges if e.get("primary") and nodes[e["from"]]["level"] == "core"}
    with_nodes = {e["to"] for e in edges if e.get("primary") and nodes[e["from"]]["type"] != "field"}
    for f in sorted(with_nodes - with_core):
        warnings.append(f"{f}: no core node, so it looks empty at the essential level")
    size = Counter(e["to"] for e in edges if e.get("primary") and nodes[e["from"]]["level"] in ("core", "standard"))
    for f, count in sorted(size.items()):
        if count > MAX_PER_FIELD:
            warnings.append(f"{f}: {count} core and standard nodes (limit {MAX_PER_FIELD}); condense, split or demote")
    homed = {e["from"] for e in edges if e["type"] == "part_of"}
    for n in nodes.values():
        if n["type"] not in CROSS_CUTTING and n["id"] not in homed:
            errors.append(f"{n['id']}: belongs to no field")
        if n["type"] != "field":
            if len(neighbours[n["id"]]) < 2:
                warnings.append(f"{n['id']}: fewer than 2 neighbours; does it deserve a node?")
    return errors, warnings


def reach(adj, start):
    seen, todo = set(), [start]
    while todo:
        for m in adj.get(todo.pop(), []):
            if m not in seen:
                seen.add(m)
                todo.append(m)
    return seen


def add_metrics(nodes, edges):
    """depth: longest essential prerequisite chain below a node.
    dependents: how many nodes essentially depend on it, directly or not."""
    adj, depth = adjacency(edges, "requires", essential=True), {}

    def d(n):
        if n not in depth:
            depth[n] = max((1 + d(m) for m in adj.get(n, [])), default=0)
        return depth[n]

    dependents = Counter(m for n in nodes for m in reach(adj, n))
    for n in nodes.values():
        if n["type"] in CONTENT:
            n["depth"], n["dependents"] = d(n["id"]), dependents[n["id"]]


def learning_path(nodes, edges, target):
    needed = reach(adjacency(edges, "requires", essential=True), target) | {target}
    return sorted(needed, key=lambda n: (nodes[n].get("depth", 0), n))


def overview(nodes, edges):
    def link(i):
        return f"[{nodes[i]['title']}](nodes/{i}.md)"

    parent = {e["from"]: e["to"] for e in edges if e.get("primary")}
    children = {}
    for c, p in parent.items():
        children.setdefault(p, []).append(c)
    out = ["# Graph overview", "",
           "_Generated by `python3 tools/kg.py build`. Edit `nodes/`, not this file._", "",
           f"{len(nodes)} nodes, {len(edges)} edges.", "", "## Most foundational nodes", "",
           "Ranked by how many nodes essentially depend on them, directly or indirectly.", "",
           "| Node | Type | Dependents | Depth |", "|---|---|---|---|"]
    ranked = sorted((n for n in nodes.values() if "depth" in n),
                    key=lambda n: (-n["dependents"], n["id"]))
    out += [f"| {link(n['id'])} | {n['type']} | {n['dependents']} | {n['depth']} |" for n in ranked[:15]]

    bridges = Counter()

    def root(n):
        while n in parent:
            n = parent[n]
        return n

    for e in edges:
        if e["type"] != "part_of" and "question" not in (nodes[e["from"]]["type"], nodes[e["to"]]["type"]) \
                and root(e["from"]) != root(e["to"]):
            bridges[root(e["from"]), root(e["to"])] += 1
    out += ["", "## Links between domains", "", "| From | To | Edges |", "|---|---|---|"]
    out += [f"| {link(a)} | {link(b)} | {c} |" for (a, b), c in bridges.most_common()]
    out += ["", "## Core questions", "", "Entry points that cut across fields."]
    for g in GROUPS:
        out += ["", f"### {g}"]
        for q in (n for n in nodes.values() if n["group"] == g):
            out += ["", f"#### {link(q['id'])}", "", q["summary"], ""]
            out += [f"- {link(e['from'])} (`{e['type']}`): {e['why']}"
                    for e in edges if e["to"] == q["id"]]
    out += ["", "## Contents by field", "",
            "Each node appears under its primary field with its outgoing edges, for review."]

    def section(f, level):
        out.extend(["", "#" * level + " " + link(f), "", nodes[f]["summary"], "",
                    "**Start with:** " + " → ".join(link(k) for k in nodes[f]["key_nodes"]), ""])
        kids = children.get(f, [])
        members = [k for k in kids if nodes[k]["type"] != "field"]
        for k in sorted(members, key=lambda k: (nodes[k].get("depth", 99), k)):
            out.append(f"- **{link(k)}** ({nodes[k]['type']}, {nodes[k]['level']})")
            for r in nodes[k]["references"]:
                title = f"[{r['title']}]({r['url']})" if r.get("url") else r["title"]
                out.append(f"  - Reference: {title}, {r['authors']}. {r['covers']} "
                           f"({'checked ' + r['checked'] if r.get('checked') else 'exists, contents not compared' if r.get('confirmed') else 'not confirmed'})")
            for e in edges:
                if e["from"] == k and e["type"] != "part_of":
                    note = e.get("label") or ("helpful" if e.get("strength") == "helpful" else "")
                    out.append(f"  - `{e['type']}`{f' ({note})' if note else ''} {link(e['to'])}: {e['why']}")
        for k in kids:
            if nodes[k]["type"] == "field":
                section(k, level + 1)

    for n in nodes.values():
        if n["type"] == "field" and n["id"] not in parent:
            section(n["id"], 3)
    return "\n".join(out) + "\n"


def main(argv):
    if not argv or argv[0] not in ("check", "build", "path", "show") or \
            len(argv) != (2 if argv[0] in ("path", "show") else 1):
        sys.exit(__doc__)
    nodes, edges, load_errors = load()
    errors, warnings = check(nodes, edges, load_errors)
    for w in warnings:
        print("warning:", w, file=sys.stderr)
    for e in errors:
        print("error:", e, file=sys.stderr)
    if errors:
        sys.exit(1)
    if argv[0] in ("path", "show") and argv[1] not in nodes:
        sys.exit(f"unknown node: {argv[1]}")
    add_metrics(nodes, edges)
    if argv[0] == "path":
        for n in learning_path(nodes, edges, argv[1]):
            print(f"{nodes[n].get('depth', '-'):>2}  {nodes[n]['title']}")
    elif argv[0] == "show":
        for e in edges:
            if argv[1] in (e["from"], e["to"]):
                print(f"{e['from']} -{e['type']}-> {e['to']}  {e.get('why', '')}")
    else:
        if argv[0] == "build":
            data = {"groups": GROUPS, "nodes": list(nodes.values()), "edges": edges}
            # A script rather than JSON, so ui/index.html also works opened from disk.
            (ROOT / "ui" / "graph.js").write_text(
                "window.GRAPH = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n",
                encoding="utf-8")
            (ROOT / "OVERVIEW.md").write_text(overview(nodes, edges), encoding="utf-8")
        print(f"ok: {len(nodes)} nodes, {len(edges)} edges, {len(warnings)} warnings")
        print("nodes:", dict(Counter(n["type"] for n in nodes.values())))
        core = [n for n in nodes.values() if n["level"] == "core"]
        print("references:", sum(any(r.get("checked") for r in n["references"]) for n in core),
              "of", len(core), "core nodes have a checked one")
        print("levels:", dict(Counter(n["level"] for n in nodes.values() if n["level"])))
        print("edges:", dict(Counter(e["type"] for e in edges)))


if __name__ == "__main__":
    main(sys.argv[1:])
