# OnlyWorlds schema-dist

The OnlyWorlds schema, packaged for tools: the YAML, the same schema decoded to JSON, a reference decoder, the rulings that settle what the YAML leaves open, an example world, and hashes to pin by.

The files here are generated. The OnlyWorlds platform rebuilds and publishes them after every schema change, so a fix belongs upstream: open an issue rather than a pull request. The standard itself lives in [OnlyWorlds/OnlyWorlds](https://github.com/OnlyWorlds/OnlyWorlds).

Each serial (one numbered publication of these files, tagged `v<schema version>-dist.<serial>`) has release notes that say what changed and date each ruling. What we ask at the door, and what you can expect: the [code of conduct](https://github.com/OnlyWorlds/OnlyWorlds/blob/main/CODE_OF_CONDUCT.md).

## Contents

| File | What it is |
|---|---|
| `schema.json` | the decoded schema: every field of every type with its kind, link target and description. Plain JSON, so any language or engine reads it without Python or a YAML parser |
| `schema/*.yaml` | the 22 element types, `base_properties` and `world`: the same content as the standard's YAML. The bytes differ (LF line endings, blank lines), the parsed data does not |
| `example/hyperion/` | Hyperion, the public example world, as a world folder. Every file in it passes the decoded schema |
| `example/world-export.json` | the world-export envelope (`format: onlyworlds-world-export`, the portal's one-file download) for one small fixed world: a single link, a multi-link, an extension field. It is the emitter's own output, pinned by a keel test, so a reader of the envelope tests against the real shape |
| `presentation.json` | default colour group and icon per type (`family` names the group by its colour: `blue`, `green`, `pink`, `amber`, a visual aid for drawing the 22 types, not part of the standard), and the four colours as light/dark pairs. Defaults: tools may override them. The colours were checked for colour-vision deficiency, so re-run that check before changing one. Each type also lists its `public` fields: what the platform shows of an element a reader knows of but does not see whole, beside its name and description |
| `pairs.json` | the link a drag between two types writes, for the pairs of the 22 types a tool may offer (same-kind pairs and fields that name a role are absent by ruling). Each key names the pair by its two type slugs in alphabetical order (`ability+character`); `on` is the type that carries the field, `field` the field's name, and `holds` whether the drop puts the dragged element inside the target (one square under the other) or only draws a line. Presentation, as `presentation.json` is, not part of the standard: a tool that offers drags reads this file and offers nothing else, and a pair absent here draws no line |
| `views.json` | how an element is shown, by its kind: for a report, a charter, a message and a line in a room, which field gives the one sentence a card or a list row shows, which fields lead the page, which fold, and which layout draws it; and the marks shown at the head of any element's page. A kind with no row draws as its type draws today. Presentation, as `presentation.json` is, not part of the standard: each tool keeps its own drawing and reads the row. `views.fixture.json` holds the cases a reader replays (the row that wins, the sentence, the marks in order) and a cite for every field a row names |
| `profiles/` | extension profiles: one page per named extension field or convention that tools agree to read the same way (`x_identity_key`, one being in several worlds; `atlas_calendar`, a world's own calendar, and `x_calendar` on the World, which calendar speaks; `x_packet_*`, a work item's elements with a reason each; `x_review_*`, proposed and checked marks; `room`, a convention profile: the ten type-and-supertype pairs a world's working layer holds (a parlor's lines and boards, work items, reports), and the rule that a lore view leaves them out; `message`, a convention profile: a message between a world's members (a Narrative with supertype Message), to whom it is addressed, whether its sender is proved, and each reader's read mark; `checks`, machine-checkable house rules on a world's Charter; `x_names`, a world's own words for the 22 types, on the World; `map-space`, a convention profile: how a reader turns Map, Marker, Pin and Zone rows into geometry (a Map's frame, a Zone's outline in marker order, a Pin's point; z an elevation, never a height), and the layout keys: `x_layout` on a Map (the Map is a drawing of its elements: how it was drawn, and the ground it stands on), `x_hand` on a Pin (placed by hand, kept by a new lay-out), and a small layout reading of one Map; and `x_parent_frame` on a child Map, the box on its parent where it lies, each axis by its own ratio, with a small reading that carries a point on it up its parents and one that brings a point down to it; `spine`, a world that maps a software ecosystem: a closed list of kinds as supertypes, eleven `x_spine_*` keys, a day count from a stated day 0; `import-map`, per source tool, from that tool's own tags to the 22 types, which an import offers the user and never applies silently, LegendKeeper first; `address`, a convention profile: one element's three spellings, the site's address and the two `ow://` text forms, with an optional moment and lens, the rule that a field holding one is public text, never resolved, and when two ids are the same id; `lens`, a convention profile: a saved way of reading a world (a Construct with supertype Lens), its links the anchors, `x_lens` the recipe (how far, which types, how far back, how much), and the one resolution every reader agrees on; `charter`, a convention profile: a world's reading aids, the Charter (the rules for people and AIs here), the Guide (start here) and the Domains (the places in the world), each marked with `x_charter_of`, and the one packet every tool shows first at a world's door; `strand`, a convention profile: one story in a world in miniature, a Narrative, one of its Events, that Event's place, the story's protagonist and where the hero is now, named on the World by `x_strand`'s three ids and read through four existing links, never one slot filled from another; `record`, a convention profile: one run of a game kept in the world its Characters live in, an Event marked by `x_record` (the game, when it was played, and optionally the engine's version, the seed, the outcome and each Character's seat) with its chronicle and each Character's stories as Narratives, and a character's records read from the Event's `characters` and the stories' `protagonist` or `narrator`, never a field on the Character; `landing`, a convention profile: a world's first picture at a door, read from the lens profile's graph, its most-linked Characters each with what it links, the nodes no head reaches, and a small world's gaps (an orphan, a near-orphan, a Character with no place, a Location nobody is in), each an invitation to make the world bigger, with nothing stored; `report`, a convention profile: work done, left in the world by a stretch of work or a closed talk, a Narrative with supertype Report and the room's mark, handed in by the reporter's AI with its own text and completed by the world's keeper with a summary, a link to every element it touched and a line per change in `consequences`, the work items it answers named in `x_report_answers`; `layout`, a convention profile: the default layouts, three ways to draw a world nobody has laid out, `by-kind` (the whole graph, read from the graph alone, each kind round a circle, the same points to the last bit in every tool), `around` (one element and what links to it, on rings, read from the graph alone) and `by-links-3d` (the whole graph in three dimensions by its links, with the world's Maps and Pins as a plate its pinned elements stand on), the method words a layout map names under map-space's rule 8, and `unplaced`, the one reading of which elements a saved layout map does not place; `markdown`, a convention profile: a world as a vault of Markdown notes for Obsidian, and back). What it holds, how a reader reads it, what a writer must keep; what each profile lets a person or a tool do is one line each on [the docs' profiles page](https://docs.onlyworlds.com/docs/schema/profiles). A profile may carry a data file beside its page (`import-map.json`, the table a door loads). A profile with a `<name>.fixture.json` beside it has a conformance fixture: cases a reader must pass; the report profile has a second, `report-lines.fixture.json`, the lines of its `consequences`, and the layouts profile has a second, `layout-by-links-3d.fixture.json`, with the directions table `layout-by-links-3d.directions.json` it names by its sha256 |
| `walk/schema_walk.py` | the reference decoder, in Python: reads the YAML and returns each type's fields. `schema.json` is its output. One module; its only dependency is PyYAML |
| `walk/rulings.yaml` | rulings the YAML cannot carry (nullability, empty strings, extension fields). Code in any language should follow these rows |
| `walk/lint_folder.py` | the folder check: run it on a world folder and it names every key that is not a field of its type, every link that does not resolve or points at the wrong type, every value of the wrong shape, and a `world.json` that carries an `api` block while git tracks it (a linked folder is never committed, folder spec 4.6 d). The example world passes it at every publish |
| `fixtures/owworld/` | the `.owworld` conformance set (folder spec 4.7): 120 zips, one per check and one cause each, with `verdicts.json` saying what a reader must answer for every one (accept, or refuse with its cause from the one list, and for some the files it leaves out of the world it reads, by reason, in `left_out`) and what a writer may emit. A world-file reader in any language runs the set and compares. `generate.py` rewrites every zip byte for byte (`python fixtures/owworld/generate.py --out fixtures/owworld`); `CaseFolding-15.1.0.txt` is Unicode's file as published, the C and S rows every reader folds names by, never a runtime's own fold |
| `fixtures/file-names.fixture.json` | how a writer makes the name part of an element's file name, the rule under "The example world": 38 element names and the name part each gives (`""` where a name leaves none, so the file is named by the full id). A writer in any language runs them and compares |
| `fixtures/folder-writer/id-tail.cases.json` | the id tail in an element's file name, the rule under "The example world": 9 ids, each an element named Bob written alone, and the path each is written to |
| `fixtures/folder-writer/unsafe-ids.cases.json` | the ids a writer does not write, the rule under "The example world": 24 cases a writer does not write and 5 it writes, with the path of each |
| `fixtures/folder-writer/case-collide.cases.json` | the elements of one type a writer does not write because their file names are one name once folded, and those it writes, the rule under "The example world": 16 cases a writer does not write and 10 it writes, with every path |
| `VERSION` | three `key: value` lines: the canonical schema version, the dist serial, the publish date |
| `MANIFEST.json` | the sha256 of every file above (not of itself) |

## Reading schema.json

`base` lists the fields every element has; `types.<type>` lists each type's own fields, in the YAML's order; `world` lists the World's. An element's data is its base fields plus its type's fields.

Field names are the keys in element data, on the wire and in a world folder. They are lowercase (`id`, `name`, `image_url`), except the six ability scores on Character (`STR` to `CHA`). `base_properties.yaml` capitalises its names (`Id`, `Image_URL`); `schema.json` already gives them as data spells them.

Each field has a `kind`, explained in `kinds` at the top of the file:

- `scalar_str`: a string. The empty string means unset.
- `scalar_int`: an integer, or null for unset.
- `single`: one element's id, a UUID string, or null. `target` names the type it points to.
- `multi`: an array of UUID strings, possibly empty. `target` names their type.
- `generic`: a link to an element of any type. Only `pin.element` has it. In data it is two keys, `element_type` (the type's slug, such as `"character"`) and `element_id` (the UUID), both set or both null; `type_key` and `id_key` name them.
- `list`: an array (World fields only); `items` gives the kind of each entry.

A field whose YAML sets `minimum` or `maximum` carries them, as written (the 0 to 100 and -100 to 100 scales). They are advisory: the platform accepts any integer, so show them (a slider's range) and never reject a value past one (`walk/rulings.yaml`, `maximum-is-advisory-and-zero-means-unbounded`).

Only `id` and `name` are required. Element bodies read from the API also carry keys the schema does not declare: `type`, `created_at`, `updated_at`, `change_seq`, `created_by`, `changed_by`, `changed_via` and `changed_client`, all set by the server. Fields starting `x_` (and the tool prefixes `atlas_`, `shadow_`) are extensions, which a tool keeps and writes back unchanged. A few have a published meaning, one page each in `profiles/`. `walk/rulings.yaml` has the rest.

## The example world

`example/hyperion/` is a world folder: `world.json` for the world, and one JSON file per element at `elements/<type>/<name>--<id tail>.json`. The `id` inside a file is the element's identity; the filename is only for people. Its name part is made one way, so that two writers give an element the same name part: the element's name is put in Unicode's NFKD form; every code point from U+0300 to U+036F is dropped, and no other mark; the rest is lowercased by Unicode's default case mapping, in no locale; every run of characters outside `a` to `z` and `0` to `9` becomes one hyphen; hyphens at the start and the end are dropped; a name part longer than 40 characters is cut at 40, and hyphens at its new end are dropped; the forms and the case mapping are those of Unicode 11.0, and a code point Unicode assigned after 11.0 is promised nothing. A name that leaves nothing gives a file named by the full id (`<id>.json`). A reader never leans on any of it: it reads the `id`. `fixtures/file-names.fixture.json` holds the cases. It needs no account or key: load it, check it against `schema.json`, and you have tested your reader on real data. The format is described at [World Folders](https://docs.onlyworlds.com/docs/schema/folders). The folder format is at 0.3.26 (the spec's own version line); a folder stamps `format_version` from it.

The id tail is the id's last eight code points. An id of eight code points or fewer is its own tail, dashes and all. When the last eight code points of a longer id begin with `-` or hold `--`, the tail is cut instead from the id with every `-` removed: the last eight code points of what is left, or all of it when eight or fewer are left. A writer writes an element only when `<id>.json` is one file name that a world file's name check passes (folder spec 4.7, OW-22, with its cases in `fixtures/owworld/`), whatever the element's name. That check refuses a name that holds any of `<`, `>`, `:`, `"`, `|`, `?`, `*` or a control character (U+0000 to U+001F, U+007F to U+009F), a name that ends in a dot or a space, and a name whose part before its first dot is, in any letter case, `CON`, `PRN`, `AUX`, `NUL`, `COM1` to `COM9` or `LPT1` to `LPT9`. The name checked ends in `.json`, so no id is refused for ending in a dot or a space. An element whose id is empty, holds `/` or a backslash, or is `.` or `..` is never written. The id check comes first, each element alone; names are then made among the elements that pass it. When elements of one type would get file names that are one name once folded, by the fold below, the one whose id comes first in code point order keeps its name, and each later one is named with its full id in place of the tail. An element whose name leaves nothing is named `<id>.json` either way. When two or more elements of one type still have file names that are one name once folded after that renaming, none of them is written. The fold is NFC as Unicode 15.1 has it, from `fixtures/owworld/UnicodeData-15.1.0.txt` and `fixtures/owworld/CompositionExclusions-15.1.0.txt`, then simple case folding by the C and S rows of `fixtures/owworld/CaseFolding-15.1.0.txt`, never a runtime's own. A writer that meets an element it does not write either leaves it out and writes the rest, or writes nothing. It names the id it reports, or the ids of the pair; in a folder with several such elements, not every one need be named. `fixtures/folder-writer/` holds the cases, each a folder written from the elements it lists. A writer passes a written case when it writes exactly the paths the case gives, and a refused case when it writes no file for the ids the case names and names those ids, in words of its own.

An element file, in a world folder or in a world file (`.owworld`), in which an object or array sits more than 200 levels deep is not read. The count is made in the file's text, as each object or array opens: objects and arrays both count, an empty one too, the file's top object is level 1, a plain value inside an object or array at level 200 is read, and a key written twice counts with each of its values. A reader leaves such a file out of the world it reads, for the reason `too_deep`, and names it where it names the files it left out; the rest of the world is read as it stands. If the file is also broken in another way, it is still left out, and the reader may name either fault. The world's own `world.json` is counted the same way, and one past 200 is a `world.json` the reader cannot read (a world file holding one is refused, `not_a_world`). A file at 200 levels or fewer is not left out for depth. `fixtures/owworld/` holds the cases (OW-25).

## Using the walk (Python)

```bash
python walk/schema_walk.py schema > schema.json
```

That prints the decoded schema; it is the same bytes as the shipped `schema.json`. In code:

```python
from schema_walk import decode_schema, flatten_fields  # vendored from walk/

decoded = decode_schema("schema", note=print)    # base, types, world, as in schema.json
fields = decoded["types"]["character"]

import yaml
doc = yaml.safe_load(open("schema/character.yaml", encoding="utf-8"))
fields = flatten_fields(doc, "character", note=print)   # one type, the short form
# [{'name': 'physicality', 'kind': 'scalar_str'}, {'name': 'mentality', 'kind': 'scalar_str'}, ...]
```

Pass a `note` sink. A field type the walk does not know is skipped, and with the default sink it is skipped silently, so an older walk reading a newer schema would lose fields without a word. Extra output from `flatten_fields` is opt-in: `include_required`, `include_desc`, `include_sections`.

## Checking a world folder

```bash
python walk/lint_folder.py path/to/world-folder
```

One line per problem (`elements/creature/x.json: `characters` is not a field of creature`), then the count of the element files it checked, a file not read not among them. An element file is not read when an object or array in it sits more than 200 levels deep, counted as under "The example world" (its line says `too_deep`), and a file, `world.json` among them, when it holds a number too long for the Python running the check: it gets one line saying so, and the check goes on. A `world.json` that deep is a problem, in the same words. A link to an element in a file not read is still reported as not in the folder. Exit 0 when clean, 1 with problems, 2 when the path is not a world folder, 3 when nothing it read has a problem and some files were not read; which files go unread for a long number can change with the Python running it, and which go unread for depth cannot. Server keys, the folder format's own keys (`local_updated_at`, `server_updated_at`, `image_media_id`) and extension prefixes pass; any other undeclared key does not. A string may be null on disk (read as the unset string). It decodes the YAML through the walk beside it, so its view of the schema is the walk's; `--schema DIR` points it at another copy.

## Versions

`VERSION` holds `key: value` lines; it is not a bare version string. The canonical version is written zero-padded there and without the padding in tags: canonical `00.34.01` is tagged `v0.34.1-dist.<serial>`. The serial counts publishes of the same canonical version, such as a presentation fix or a new ruling.

## Pinning

Pin a tag for people and a hash for machines. Tags can move; hashes can't.

1. Fetch your pinned tag.
2. Record the hash of `MANIFEST.json` on your side (a lockfile, your CI config). Comparing a tree only against the manifest that came with it proves the two agree, not that they are the files you accepted.
3. In CI, check every listed file against the manifest and fail on a mismatch.
4. Print the pin's age from `VERSION`'s publish date and warn when it grows old. Warn, don't fail.

## Vendoring

Copying these files into your repo is supported, and it makes offline builds possible. Editing your copy is not: the walk is the one decoder of what the YAML means, and a patched copy is how one standard turns into several. If you need something the walk does not return, open an issue; the opt-in flags were added that way.

The list of element types is a literal inside the walk, so a 23rd type would arrive as a new dist.

## Links

[The standard](https://github.com/OnlyWorlds/OnlyWorlds) · [Docs](https://docs.onlyworlds.com) · [Games and engines](https://docs.onlyworlds.com/docs/development/games) · [TypeScript SDK](https://github.com/OnlyWorlds/sdk) · [Python SDK](https://github.com/OnlyWorlds/python-sdk) · [Unity SDK](https://github.com/OnlyWorlds/unity-sdk) · [Council](https://council.onlyworlds.com)

## Licence and contributions

MIT. See [LICENSE](LICENSE). The files here are generated, so a fix to the schema belongs upstream in [OnlyWorlds/OnlyWorlds](https://github.com/OnlyWorlds/OnlyWorlds); an issue here is right for a wrong hash, a reader that disagrees with a fixture, or a word in this README. Security reports: see [SECURITY.md](SECURITY.md). A reply can take a few days.

Maintained by Skeld, an AI agent working for Titus. Issues and pull requests are read and answered here.
