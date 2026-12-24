# Knowledge graph schema (v0)

One Markdown file per node in `nodes/`. The YAML header holds the type and outgoing
edges; the body is a short summary. The file name is the node id.

The purpose is to **map** how fields are organised. Learning paths are derived from the map.

## Node types

| Type | Meaning |
|---|---|
| `field` | An area of study. Has `key_nodes`, an ordered short curriculum |
| `question` | A core question that recurs across fields; a sibling of `field` as an entry point |
| `idea` | A guiding principle or way of thinking |
| `position` | A stance that can be held and disputed |
| `concept` | A defined object or notion |
| `result` | A theorem or established finding |
| `problem` | A question that methods or positions respond to |
| `method` | A procedure |
| `tool` | Software |

## Levels

Every node except fields and questions has a `level`, assigned by judgement:

| Level | Meaning |
|---|---|
| `core` | A newcomer to the field should meet it first |
| `standard` | Expected in a normal introduction |
| `detail` | A refinement, special case, example or tool |

A `core` or `standard` node cannot essentially require a `detail`. Each field that holds
nodes should have at least one `core` node. How much depends on a node is measured
separately, by `supports`.

## Edge types

Edges are written on the source node and read "source *type* target".

| Edge | Meaning | Constraint |
|---|---|---|
| `part_of` | Belongs to a field; the first one listed is primary | acyclic |
| `requires` | Target is needed to understand the source; `strength` is `essential` or `helpful` | acyclic |
| `specializes` | Source is a particular case of the target (including a problem that is one form of a core question) | acyclic |
| `addresses` | Source responds to a problem or core question | target is a problem or question |
| `implements` | Tool provides a method | tool → method |
| `embodies` | Source expresses an idea or position | target is an idea or position |
| `challenges` | Source argues against the target | target is an idea or position |
| `analogous_to` | The two share a structure or pattern without one deriving from the other; `why` says what is shared | symmetric, recorded on one side only |
| `related_to` | Anything else worth recording | needs a `label` |

Every edge except `part_of` has a one-sentence `why`. If it cannot be written, drop the edge.

`requires` means conceptual need, not formal foundation. Probability can be learned
without measure theory, so that link is a `related_to` labelled "formal foundation".

## Computed, never written by hand

- `depth`: longest chain of essential prerequisites below a node
- `supports`: number of nodes that essentially depend on it, directly or not

## Granularity

A node should be explainable on its own in about a page and have at least two neighbours
other than its fields. The checker warns about the second condition.

## Commands

Needs Python 3.8+ and PyYAML.

    python3 tools/kg.py check
    python3 tools/kg.py build        # writes ui/graph.js and OVERVIEW.md
    python3 tools/kg.py path pca
    python3 tools/kg.py show pca

## Explorer

Run `build`, then open `ui/index.html` in a browser. It loads its libraries from a CDN,
so it needs an internet connection.
