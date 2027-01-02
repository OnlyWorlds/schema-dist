"""Check a world folder against the decoded schema: `ow lint`, as a walk file.

    python walk/lint_folder.py PATH/TO/WORLD-FOLDER [--schema DIR]

Reads `world.json` and every `elements/<type>/*.json` under the folder (a name that ends in
`.json` in exactly that case and does not begin with a dot, as the readers take one, and
none under a dot-named folder or one named exactly `__MACOSX`, `.DS_Store` or `Thumbs.db`;
any other file is passed over) and reports, one line each: a file outside the 22 type folders, a missing or
duplicate UUID `id`, a key that is not a field of its type (the shape one real
world's profile found three hundred of: `creature.characters`,
`event.location`, `event.actor`), a value of the wrong shape for its kind, and
a link that does not resolve inside the folder or resolves to the wrong type.
Server-managed keys (`type`, `created_at`, `updated_at`, `change_seq`,
`created_by`, `changed_by`, `changed_via`, `changed_client`, `doors`, `came_in`) and marks (`hidden` when
it is true or false, `known_of` when it is true, `x_served_trimmed` when it is a list), the key a
tool sends back (`left_out_seal` when it is a string that is not empty), the key a door derives
(`date_labels` when it is an object), the folder format's own
keys (`local_updated_at`, `server_updated_at`, `image_media_id`) and extension prefixes (`x_`,
`atlas_`, `shadow_`) pass; nothing else undeclared does, and a mark, `left_out_seal` or
`date_labels` that holds anything else, `null` among them, is a problem. A string field may be null on disk (read as "",
the unset string). A known-of stub (`known_of: true`, folder
spec 4.4) passes with only the keys it keeps; one that writes an unset field
is reported. `records/` (spec 4.5) is not elements and is not read. A `world.json`
whose `format_version` is newer than FORMAT_VERSION below gets one warning line,
never a problem; an older or absent stamp passes. The review profile's two marks
(`x_review_proposed`, `x_review_checked`) are read too, as warnings that never fail a
folder: a value that counts as present and is not an object (its rule 4), and each key the
profile's table names that an object mark lacks (its rule 5). An element's `id`, the
world's `id` and a link that is a UUID written other than lowercase in the hyphenated
8-4-4-4-12 form (upper case, no hyphens, braces, `urn:uuid:`) get one warning line each,
never a problem (the address profile's "The same id": inside a world it is another id);
the lookups stay as written. A multi-link, or an extension list a profile reads as links
(`x_spine_depends_on`, `x_lens_leads_to`: the lens profile's closed table), that names one
element more than once gets one warning line per element, with how many times, never a
problem (each names each element once; a reader reads a repeat once, in its first place);
entries are compared as written, so `[a, A]` is no repeat. An element file in which an
object or array sits more than 200 levels deep (objects and arrays both count, the file's
top object at 1) is not read, and its line says so with the reason `too_deep`; a `world.json`
that deep is a problem in the same words, as one that does not parse is. The check counts
the depth in the text itself, so the verdict is the same on every Python. A file with a number longer than this Python converts is not read either, and
a newer Python on another system may read it. Either way the file gets one line saying it was
not read, and the check goes on: a third verdict beside clean and a problem. The last line is
the count it checked, so an empty report is a result and not a silence. Exit 0 clean, 1
with problems, 2 when the folder is not a world folder, 3 when nothing it read has a problem
but a file was not read.

The same function gates the published example world (publish_dist.py), so the
check a stranger runs is the check the dist itself passed. Decoding goes
through schema_walk.py, the one decoder; this file adds no reading of the
YAML of its own, and imports the walk only when run as a command, so a program that imports
`lint_folder()` and decodes the schema itself loads no YAML and gets no sys.path change. `--schema` defaults to the `schema/` directory beside this
file's parent, which is where both keel and the dist keep it.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import uuid
from pathlib import Path

# The folder format's version this lint was written against: the folder spec's
# own version line, the one source. It moves when the spec's version moves, and
# publish_dist.py writes the dist README's version sentence from it. 0.3.35 (2027-01-01, serial
# 181) says what a world file made for somebody else carries (the README's "Handing a world on"):
# a rule of the file's writer, and nothing in a folder changes by it. 0.3.34
# (2026-12-20, serial 169) says a path with a segment that is exactly `__MACOSX`, `.DS_Store` or
# `Thumbs.db`, compared as written, is never part of a world at any depth: a reader ignores it and a
# writer never emits it. This lint passes over a file under such a folder as it passes over one
# under a dot-named folder (OS_NAMES); the two names that are files never end in `.json` and were
# already passed over in silence. 0.3.33
# (2026-12-17, serial 166) says a string field's text may hold CommonMark: a reader shows it as it
# is or drawn, which fields it draws being its own, and a reader that draws draws at most the set
# the README names, never raw HTML and never a fetched image, its paragraphs as CommonMark has them
# and its code blocks fenced ones. This lint reads no text and gained no check. 0.3.32
# (2026-12-14, serial 161) says a multi-link's order is part of its value: a list that holds the
# same ids in another order is another value, a writer writes the entries in the order it holds
# them, and a tool that decides whether a list has changed compares it place by place. This lint
# compares nothing and gained no check. 0.3.31
# (2026-12-11, serial 158) says an extension key that holds null says what the key left out says,
# unset: a reader reads the two alike, a writer may keep the null or leave the key out, and a
# comparer of two folders counts a null key and the key left out equal; only null reads so (an
# empty string, list or object is a value; what an empty value or a null inside a value means is
# for the key's profile). It also says a key a door derives (`date_labels`) is computed each
# time a door serves a body, stored nowhere by the platform and never carried by a write. This lint gained no check for the null: it already passes an extension key whatever it
# holds. It passes `date_labels` when it is an object, and any other value is a problem
# (DERIVED_KEYS), as a mark that holds the wrong shape is. 0.3.30
# (2026-12-09, serial 156) says a world file's name check refuses the 22 device names and no
# other (`COM0`, `LPT0` and a name with a superscript digit pass); that an id given to a writer
# two or more times in one type is one element, as it was last given; that an id given under
# two or more types is written under none of them; and that of three or more elements whose
# file names are still one name once folded after the renaming, a writer names at least the two
# whose ids come first in code point order. This lint names no files and gained no check: its duplicate-id problem
# already reports one id in two files anywhere in a folder, under one type or two. 0.3.29
# (2026-12-07, serial 155) says an element's file may keep `left_out_seal`, the key a tool sends
# back with a write, byte for byte; this lint passes it when it is a string that is not empty
# (SENT_BACK_KEYS). 0.3.28
# (2026-12-07, serial 154) says a world file's name check refuses a name that is not well-formed
# Unicode, so an id that holds half of a surrogate pair gives no file name and its element is
# not written; this lint names no files and gained no check. 0.3.27
# (2026-12-06, serial 153) says which keys of an element are the world's own fields, and the
# distribution lists the keys the server adds in `server_fields.json`; this lint gained no
# check. 0.3.26 (2026-11-30, serial 150) says how a writer names and refuses element files: the id tail is
# the id's last eight code points, cut from the id with its dashes removed when that cut begins
# with `-` or holds `--`; an id whose `<id>.json` is not one file name a world file's name check
# passes is not written; two elements of one type whose file names are one name once folded are
# not written; this lint names no files and gained no check. 0.3.25
# (2026-11-25, serial 148) says an element file in which an object or array sits more than 200
# levels deep is not read, `too_deep`; this lint counts the depth itself (_too_deep). 0.3.24
# (2026-11-14, serial 128) says a multi-link names each element once: a reader served a
# list that names one element twice reads it once, in its first place, a writer served
# one writes it back as served, and a writer that builds a list builds it with each
# element once; this lint warns on a repeat, never a problem (_repeat_warnings). 0.3.23
# (2026-11-14, serial 126) points the in-prose reference line at the address profile;
# this lint reads no prose and gained no check. 0.3.22 (2026-11-12) says what a draft
# world is and that a writer adds no `world` key to an element file (already reported
# as no field of its type).
FORMAT_VERSION = "0.3.35"
# The three names an operating system writes into a folder a person opens or zips (folder spec
# 4.7, OW-4, 0.3.34): a path with a segment that is exactly one of them, compared as written, is
# never part of a world at any depth.
OS_NAMES = ("__MACOSX", ".DS_Store", "Thumbs.db")

# Keys an element body carries that the schema does not declare: the type
# slug and the server-managed fields (elements/serialize.py READONLY_FIELDS
# minus `world`, which bodies never carry). Extension prefixes as served.
BODY_EXTRA_KEYS = {"type", "created_at", "updated_at", "change_seq", "created_by",
                   "changed_by", "changed_via", "changed_client", "doors", "came_in"}
# The key a tool sends back with a write (server_fields.json's `sent_back`): an opaque string
# naming, sealed, the ids left out of a copy served to a reader who is not served everything. A
# file keeps it byte for byte with that copy's values; it must be a string, and a seal is never
# empty (checked below). Apart from BODY_EXTRA_KEYS, which a package holds equal to the
# `server_fields` list.
SENT_BACK_KEYS = {"left_out_seal"}
# The keys a door derives (server_fields.json's `derived`): computed by a door each time it serves
# a body and added to it, as `date_labels`, the words for a body's dates in the world's calendar,
# at the platform's MCP server. The platform stores it nowhere; a write never carries it. A file
# may hold it.
# It must be an object (checked below), as a mark must hold its one shape. Apart from
# BODY_EXTRA_KEYS and SENT_BACK_KEYS, which the packages hold equal to the file's other lists.
DERIVED_KEYS = {"date_labels"}
# Keys the folder format itself puts in an element file (folder spec section 5,
# the linked-folder guidance): Atlas's two sync stamps and the media id. A
# linked folder carries them on every edited element; the first run on the
# founder's Atlas folders flagged all 1,669 of one world's elements (2026-10-12).
# `hidden` (folder spec 4.8, 2026-10-23): what the source hid stays hidden in the
# folder; a converter door writes it, a push withholds the element until keel
# takes the mark on a create. Must be a boolean (checked below).
FOLDER_KEYS = {"local_updated_at", "server_updated_at", "image_media_id", "known_of",
               "hidden"}
EXTENSION_PREFIXES = ("x_", "atlas_", "shadow_")
# The extension lists a profile reads as links (the lens profile's closed table of declared
# links, which the spine profile's x_spine_depends_on is in): the repeat warning reads them
# as it reads a multi-link (serial 128); nothing else of them is checked here.
LINK_EXTENSIONS = ("x_lens_leads_to", "x_spine_depends_on")
# A known-of stub (folder spec 4.4) keeps these and leaves every unset field out
# (rule 1); a field keel marks public (presentation.json's `public` lists) may also be there, set. The
# lint cannot tell public from not without keel's wrapper, so it flags only
# what rule 1 forbids outright: an unset value written into a stub.
STUB_KEEPS = {"id", "type", "name", "description", "supertype", "subtype", "image_url",
              "created_at", "updated_at", "change_seq"}
# The review profile's two marks (profiles/review.md) and the keys its table names for
# each. A value that counts as present and is not an object (rule 4), and an object mark
# that lacks a key the table names (rule 5), are each a warning: "nothing repairs it", so
# neither ever fails a folder.
REVIEW_MARKS = {"x_review_proposed": ("by", "evidence", "expires"),
                "x_review_checked": ("by", "at", "against")}
# White_Space as the room profile defines it: the 25 code points with Unicode's
# White_Space property (keel's core.room.WHITE_SPACE; Python's str.strip() strips more).
WHITE_SPACE = ("\u0009\u000a\u000b\u000c\u000d \u0085  "
               "           "
               "    　")

# An id as a writer writes it (the address profile's "The same id"): the address profile's
# form, lowercase, hyphenated 8-4-4-4-12. An `id`, the world's `id` or
# a link that is a UUID in another spelling (upper case, no hyphens, braces, `urn:uuid:`)
# is a warning, never a problem: the lookups below stay as written.
ID_FORM = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")


class Report:
    """What a lint found: the problems, one line each, and what it looked at."""

    def __init__(self) -> None:
        self.problems: list[str] = []
        self.warnings: list[str] = []  # printed, never counted: the exit code is the problems'
        # Files not read (serial 146; depth by the count, serial 148): neither clean nor a problem.
        self.unread: list[str] = []
        self.files = 0
        self.types: set[str] = set()

    def add(self, line: str) -> None:
        self.problems.append(line)

    @property
    def summary(self) -> str:
        line = (f"checked {self.files} element files in {len(self.types)} types: "
                f"{len(self.problems)} problems")
        return line + (f", {len(self.unread)} not read" if self.unread else "")


def is_uuid(value) -> bool:
    if not isinstance(value, str):
        return False
    try:
        uuid.UUID(value)
    except ValueError:
        return False
    return True


# A file that is not read is neither an element nor a problem (serial 146). Two causes, each
# with its own words. Depth (serial 148): an object or array more than MAX_DEPTH levels deep,
# objects and arrays both counted and the file's top object at 1, counted in the text before
# any parse, so the verdict is the number's and never this Python's. A number longer than this
# Python converts (a bare ValueError, which is no JSONDecodeError): another Python may read it.
# A file that is not JSON or not UTF-8 is a problem.
MAX_DEPTH = 200
TOO_DEEP = ("not read, too_deep: an object or array in it sits more than 200 levels deep "
            "(its top object at 1), so nothing is said about it here")
NOT_READ = ("not read: the Python running this check cannot hold a number in it (a number too "
            "long for it), so nothing is said about it here")


def _too_deep(text: str) -> bool:
    """Whether any object or array in `text` sits past MAX_DEPTH, the top one at 1. One pass
    over the characters, with no recursion: a bracket inside a string is not counted, and a
    backslash in a string takes the character after it, so an escaped quote does not end the
    string."""
    depth = 0
    in_string = escaped = False
    for c in text:
        if in_string:
            if escaped:
                escaped = False
            elif c == "\\":
                escaped = True
            elif c == '"':
                in_string = False
        elif c == '"':
            in_string = True
        elif c in "[{":
            depth += 1
            if depth > MAX_DEPTH:
                return True
        elif c in "]}":
            depth -= 1
    return False


def _parse(text: str) -> object:
    """json.loads with room for MAX_DEPTH levels above wherever the recursion limit was set: a
    decoder written in Python spends frames on each level, and a limit set low must not turn a
    file of 200 levels into one not read. The limit is put back after."""
    limit = sys.getrecursionlimit()
    sys.setrecursionlimit(limit + 4 * MAX_DEPTH)
    try:
        return json.loads(text)
    finally:
        sys.setrecursionlimit(limit)


def _load(path: Path) -> tuple[str, object]:
    """Read one JSON file: ("ok", value), ("problem", the line's words) or ("unread", the
    line's words)."""
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as e:
        return "problem", f"not JSON ({e})"
    if _too_deep(text):
        return "unread", TOO_DEEP
    try:
        return "ok", _parse(text)
    except json.JSONDecodeError as e:
        return "problem", f"not JSON ({e})"
    except ValueError:
        return "unread", NOT_READ


INSIDE = ("inside a world it is another id than the lowercase one (address profile, The same id)")
WORLD_ID = "a world's id is a UUID in that form, and a writer writes it lowercase (address profile)"


def _spelling_warning(report, where: str, field: str, value, why: str = INSIDE) -> None:
    """One warning line when `value` is a UUID written other than lowercase in the
    hyphenated form; nothing for one in the form, and nothing for a value that is no UUID
    (a problem elsewhere says that)."""
    if is_uuid(value) and not ID_FORM.fullmatch(value):
        report.warnings.append(
            f"{where}: `{field}` {value!r} is not lowercase in the 8-4-4-4-12 form: {why}")


def version_tuple(value) -> tuple[int, ...] | None:
    """`"0.3.20"` -> (0, 3, 20); None for anything that is not dotted integers."""
    if not isinstance(value, str):
        return None
    try:
        return tuple(int(p) for p in value.split("."))
    except ValueError:
        return None


def git_tracks(path: Path) -> bool:
    """True when a git repository tracks `path` (folder spec 4.6 d: a world.json
    that carries an `api` block is a linked folder and is never committed)."""
    try:
        r = subprocess.run(["git", "-C", str(path.parent), "ls-files", "--error-unmatch",
                            path.name], capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        return False
    return r.returncode == 0


def _json_files(elements: Path) -> list[Path]:
    """The files under `elements/` the check looks at, sorted: a name that ends in `.json` in
    exactly that case and does not begin with a dot, as the readers take them (serial 146).
    Compared by the name as written, never by the disk's own matching, so one folder gives
    one count on every system (a glob for `*.json` ignores case on Windows, not on Linux).
    A file anywhere under a folder inside `elements/` whose name begins with a dot (a tool's
    own, `.trash/`, `.obsidian/`) is passed over too: a tool's folder never fails a world. So
    is one under a folder named exactly `__MACOSX`, `.DS_Store` or `Thumbs.db` (OS_NAMES,
    serial 169): an operating system wrote it, and it is never part of a world.
    Any other file is passed over in silence, as a file of another kind always was; of these,
    one that is not directly in a type folder is reported below, as before. The order is the
    path below `elements/` as written, compared by code point, never the system's comparison of
    path objects (which ignores case on Windows): which file of a repeated id is kept, and so
    what is reported, is the same on every system."""
    if not elements.is_dir():
        return []
    return sorted((p for p in elements.rglob("*") if p.is_file() and p.name.endswith(".json")
                   and not any(part.startswith(".") or part in OS_NAMES
                               for part in p.relative_to(elements).parts)),
                  key=lambda p: p.relative_to(elements).as_posix())


def lint_folder(src: Path, decoded: dict) -> Report:
    """Check the folder at `src` against `decoded` (decode_schema's output)."""
    report = Report()
    world_path = src / "world.json"
    if not world_path.exists():
        report.add("world.json: missing")
    else:
        kind, world = _load(world_path)
        if kind == "problem":
            report.add(f"world.json: {world}")
            world = {}
        elif kind == "unread" and world == TOO_DEEP:
            # Serial 148: a world.json past 200 is one the check cannot read, as one that does not
            # parse, so it is a problem, in the words an element file's line uses.
            report.add(f"world.json: {world}")
            world = {}
        elif kind == "unread":
            report.unread.append(f"world.json: {world}")
            world = {}
        if kind == "unread":
            pass
        elif not isinstance(world, dict) or not world.get("id") or "name" not in world:
            report.add("world.json: needs `id` and `name`")
        else:
            _spelling_warning(report, "world.json", "id", world["id"], WORLD_ID)
        if isinstance(world, dict) and world.get("api") and git_tracks(world_path):
            report.add("world.json: carries an `api` block and git tracks it; a linked "
                       "folder is never committed (folder spec 4.6 d), keep the key "
                       "outside the repository")
        stamp = world.get("format_version") if isinstance(world, dict) else None
        known = version_tuple(FORMAT_VERSION)
        seen = version_tuple(stamp)
        if seen is not None and seen > known:
            report.warnings.append(
                f"world.json: format_version {stamp} is newer than this lint knows "
                f"({FORMAT_VERSION}): update the lint, or read the spec for what changed")

    base = {f["name"]: f for f in decoded["base"] if f["name"] != "world"}
    bodies: dict[str, tuple[str, dict, str]] = {}
    elements = src / "elements"
    for path in _json_files(elements):
        rel = path.relative_to(src).as_posix()
        slug = path.parent.name
        if slug not in decoded["types"] or path.parent.parent != elements:
            report.files += 1
            report.add(f"{rel}: not under elements/<one of the 22 types>/")
            continue
        kind, body = _load(path)
        if kind == "unread":
            # Not among the files checked, and its folder not a type checked on its account
            # (serial 146): the count line counts what was read.
            report.unread.append(f"{rel}: {body}")
            continue
        report.files += 1
        report.types.add(slug)
        if kind == "problem":
            report.add(f"{rel}: {body}")
            continue
        if not isinstance(body, dict):
            report.add(f"{rel}: not a JSON object")
            continue
        if not is_uuid(body.get("id")):
            report.add(f"{rel}: no UUID `id`")
            continue
        _spelling_warning(report, rel, "id", body["id"])
        if body["id"] in bodies:
            report.add(f"{rel}: duplicate id {body['id']} (also {bodies[body['id']][2]})")
            continue
        bodies[body["id"]] = (slug, body, rel)

    for slug, body, rel in bodies.values():
        fields = dict(base)
        for f in decoded["types"][slug]:
            if f["kind"] == "generic":
                fields[f["type_key"]] = {"kind": "generic_type"}
                fields[f["id_key"]] = {"kind": "generic_id"}
            else:
                fields[f["name"]] = f
        if body.get("type", slug) != slug:
            report.add(f"{rel}: `type` is {body['type']!r}, folder says {slug!r}")
        _review_warnings(report, rel, body)
        if "known_of" in body:
            if body["known_of"] is not True:
                report.add(f"{rel}: `known_of` is {body['known_of']!r}; a stub says true, a whole element leaves it out")
            else:
                for key, value in body.items():
                    if key not in STUB_KEEPS and key != "known_of" and value in ("", None, []):
                        report.add(f"{rel}: known-of stub writes unset `{key}`; a stub leaves unset fields out")
        for key, value in body.items():
            if key == "hidden" and not isinstance(value, bool):
                report.add(f"{rel}: `hidden` must be true or false, not {value!r}")
                continue
            # `x_served_trimmed` (folder spec 4.4 rule 6) is kept exactly as served, like
            # `known_of`: the names of the fields keel trimmed for the reader. A folder keeps
            # it and never sends it up; here it must be a list. It starts `x_`, so the
            # extension pass below would wave any shape through: check it first.
            if key == "x_served_trimmed" and not isinstance(value, list):
                report.add(f"{rel}: `x_served_trimmed` must be an array of field names, not {value!r}")
                continue
            if key in SENT_BACK_KEYS:
                if not isinstance(value, str) or value == "":
                    report.add(f"{rel}: `{key}` must be a string that is not empty, not {value!r}")
                continue
            if key in DERIVED_KEYS:
                if not isinstance(value, dict):
                    report.add(f"{rel}: `{key}` must be an object, not {value!r}")
                continue
            if key in LINK_EXTENSIONS and isinstance(value, list):
                _repeat_warnings(report, rel, key, value)
            if key in BODY_EXTRA_KEYS or key in FOLDER_KEYS \
                    or key.startswith(EXTENSION_PREFIXES):
                continue
            spec = fields.get(key)
            if spec is None:
                report.add(f"{rel}: `{key}` is not a field of {slug}")
                continue
            kind = spec["kind"]
            # A string is "" or content (rulings: string-empty-is-unset); on disk
            # null reads as "" too, since the platform takes null on a write and
            # serves "" back. Atlas writes null for an empty text field.
            if kind == "scalar_str" and value is not None and not isinstance(value, str):
                report.add(f"{rel}: `{key}` should be a string")
            elif kind == "scalar_int" and value is not None and (
                    not isinstance(value, int) or isinstance(value, bool)):
                report.add(f"{rel}: `{key}` should be an integer or null")
            elif kind == "single" and value is not None:
                _check_link(report, rel, key, value, spec["target"], bodies)
            elif kind == "multi":
                if not isinstance(value, list):
                    report.add(f"{rel}: `{key}` should be an array")
                else:
                    for v in value:
                        _check_link(report, rel, key, v, spec["target"], bodies)
                    _repeat_warnings(report, rel, key, value)
            elif kind == "generic_type" and value not in (None, "") \
                    and value not in decoded["types"]:
                report.add(f"{rel}: `{key}` {value!r} is not a type slug")
            elif kind == "generic_id" and value is not None:
                tkey = next(f["type_key"] for f in decoded["types"][slug]
                            if f["kind"] == "generic" and f["id_key"] == key)
                _check_link(report, rel, key, value, body.get(tkey), bodies)
    return report


def _review_warnings(report, rel, body) -> None:
    """The review profile's marks, as warnings (never problems). Rule 1: absent, null and an
    empty value (a string with nothing left after trimming White_Space, [] or {}) are no
    mark, and say nothing. Rule 4: any other value that is not an object is a doubt, never
    repaired. Rule 5: an object mark that lacks a key the table names, one line per key."""
    for key, names in REVIEW_MARKS.items():
        if key not in body:
            continue
        value = body[key]
        if value is None or (isinstance(value, str) and not value.strip(WHITE_SPACE)) or (
                isinstance(value, (list, dict)) and not value):
            continue
        if not isinstance(value, dict):
            report.warnings.append(
                f"{rel}: `{key}` holds {value!r}, not an object: a doubt, never repaired "
                "(review profile, rule 4)")
            continue
        for name in names:
            if name not in value:
                report.warnings.append(
                    f"{rel}: `{key}` has no `{name}` (review profile, rule 5)")


REPEAT = "a multi-link names each element once, and a reader reads it once, in its first place"


def _repeat_warnings(report, rel: str, key: str, values: list) -> None:
    """One warning line for each element a multi-link names more than once, in the order of
    its first place, never a problem: the lint never repairs, a reader reads the repeat once,
    and keel stores each element once. Entries are compared as written (the address profile's
    "The same id"): `[a, A]` is two values, and `A` gets its own spelling line. A value that is
    not a string is reported by _check_link and not counted here."""
    counts: dict[str, int] = {}
    for v in values:
        if isinstance(v, str):
            counts[v] = counts.get(v, 0) + 1
    for v, n in counts.items():
        if n > 1:
            report.warnings.append(f"{rel}: `{key}` names {v} {n} times: {REPEAT}")


def _check_link(report, rel, key, value, target, bodies) -> None:
    _spelling_warning(report, rel, key, value)
    if not is_uuid(value):
        report.add(f"{rel}: `{key}` holds {value!r}, not a UUID")
    elif value not in bodies:
        report.add(f"{rel}: `{key}` -> {value} is not in the folder")
    elif target and bodies[value][0] != target:
        report.add(f"{rel}: `{key}` -> a {bodies[value][0]}, expected {target}")


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("folder", type=Path, help="a world folder (holds world.json and elements/)")
    ap.add_argument("--schema", type=Path,
                    default=Path(__file__).resolve().parent.parent / "schema",
                    help="the schema YAML directory (default: the one beside this walk)")
    args = ap.parse_args(argv)
    src = args.folder
    if not src.is_dir() or not (src / "world.json").exists() and not (src / "elements").is_dir():
        print(f"{src}: not a world folder (no world.json, no elements/)")
        return 2
    if not args.schema.is_dir():
        print(f"{args.schema}: no schema directory; pass --schema DIR")
        return 2
    # The walk is imported here, not at the top: importing this file (a package vendors it and calls
    # lint_folder() with its own decode) then has no side effect, puts nothing on sys.path and loads
    # no PyYAML (a top-level insert put this folder first on sys.path for the whole process, so a
    # package that vendors this file saw `import errors` find its own file, 2026-10-25).
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from schema_walk import decode_schema  # noqa: E402
    notes: list[str] = []
    decoded = decode_schema(args.schema, note=notes.append)
    for n in notes:
        print(f"walk note: {n}")
    report = lint_folder(src, decoded)
    for w in report.warnings:
        print(w)
    for u in report.unread:
        print(u)
    for p in report.problems:
        print(p)
    print(report.summary)
    return 1 if report.problems else 3 if report.unread else 0


if __name__ == "__main__":
    sys.exit(main())
