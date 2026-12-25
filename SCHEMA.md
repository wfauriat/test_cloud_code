# Knowledge graph schema (v0)

One Markdown file per node in `nodes/`. The YAML header holds the type and outgoing
edges; the body is a short summary. The file name is the node id.

The purpose is to **map** how fields are organised. Learning paths are derived from the map.

## Scope

For how this map relates to other ways of ordering knowledge, see [ORDERING.md](ORDERING.md).


The map is for grasping the core, structuring ideas, concepts and problems of each field, and
how they connect and descend from one another. Breadth and connection matter more than depth:

- A new or suggested topic normally gets 3 to 8 nodes, at the depth of its neighbours.
- Prefer a node that links several fields to one that refines a single field.
- Variants, sub-positions, individual authors and software belong in the summary of a broader node.
- A field holds at most 12 core and standard nodes; the checker warns beyond that.

## Node types

| Type | Meaning |
|---|---|
| `field` | An area of study. Has `key_nodes`, an ordered short curriculum |
| `question` | A core question that recurs across fields; a sibling of `field` as an entry point |
| `idea` | A guiding principle or way of thinking |
| `position` | A stance that can be held and disputed |
| `concept` | A defined object or notion |
| `result` | A theorem, or a finding that has been proved, derived or observed |
| `theory` | A body of principles or laws that is proposed, tested, and used to explain a range of facts |
| `problem` | A question that methods or positions respond to |
| `method` | A procedure |

## Levels

Every node except fields and questions has a `level`, assigned by judgement:

| Level | Meaning |
|---|---|
| `core` | A newcomer to the field should meet it first |
| `standard` | Expected in a normal introduction |
| `detail` | A refinement, special case or example |

A `core` or `standard` node cannot essentially require a `detail`. Each field that holds
nodes should have at least one `core` node. How much depends on a node is measured
separately, by `dependents`.

## Groups of core questions

Every question has a `group`, which says what kind of question it is. The groups are shown in
this order:

| Group | Asks |
|---|---|
| `What there is` | What the world contains and is made of |
| `How things come about` | Causes, order and change |
| `How we know` | What can be known, and on what grounds |
| `What to do and build` | Choosing, valuing and making |

A core question should give its fields their shape: they would look different if it were answered
another way, or never asked. A difficulty met mainly through techniques is a `problem`.

## Years

`year` is the approximate date of the formulation that matters for the map's lineage, negative
for BCE. It is needed only for nodes joined by `influenced`. Many ideas have older roots or
several authors, so read it as "about", not as a claim of priority.

## References

A node may list `references`, each with a `title`, `authors` and `covers` (what it is useful
for), and optionally a `url`. Set `checked` to a date only once the source has been opened and
compared with the summary. Set `confirmed` to a date if the
source was only found in a catalogue: it exists, but its contents were not compared. With neither,
the reference is shown as not confirmed.

## Edge types

Edges are written on the source node and read "source *type* target".

| Edge | Meaning | Constraint |
|---|---|---|
| `part_of` | Belongs to a field; the first one listed is primary | acyclic |
| `requires` | Target is needed to understand the source; `strength` is `essential` or `helpful` | acyclic |
| `specializes` | Source is a particular case of the target (including a problem that is one form of a core question) | acyclic |
| `addresses` | Source responds to a problem or core question | target is a problem or question |
| `embodies` | Source expresses an idea or position | target is an idea or position |
| `supports` | Source gives a reason to accept the target | target is an idea, position or theory |
| `challenges` | Source gives a reason to doubt the target | target is an idea, position or theory |
| `limits` | Source sets a bound on what the target can do or guarantee | |
| `used_in` | Source is applied in the target, without being needed to understand it | not where the target already `requires` it |
| `influenced` | Source led historically to the target | acyclic; both nodes need a `year`, and it cannot run backwards |
| `equivalent_to` | The two amount to the same, under the conditions given in `why` | symmetric, recorded on one side only |
| `analogous_to` | The two share a structure or pattern without one deriving from the other; `why` says what is shared | symmetric, recorded on one side only |
| `related_to` | Last resort, when no other type fits | needs a `label` |

Every edge except `part_of` has a one-sentence `why`. If it cannot be written, drop the edge.

`requires` means conceptual need, not formal foundation. Probability can be learned
without measure theory, so that link is a `related_to` labelled "formal foundation".

## Computed, never written by hand

- `depth`: longest chain of essential prerequisites below a node
- `dependents`: number of nodes that essentially depend on it, directly or not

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
