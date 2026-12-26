# Convention profile: the strand

**What it is.** A strand says what a world is about, in miniature, small enough to hold in one look: a story or something that happened, a Character and a Location. A person chooses the three; the world's mark names them. How they belong together is read from the fields the standard already has and is never stored a second time. A world has one strand or none, and a strand may begin with any one of the three. An empty strand is a world that has not started yet, never a broken one.

An older form, a strand of five, names a story, one of its Events and that Event's Location, and reads the hero off the story. A tool where a person picks the three writes a strand of three; a reader reads both ("The older form", below).

**The mark.** Profile `strand`, one extension field on the World: `x_strand`, an object of ids. A writer of a strand of three writes one of these four and fills in the rest as it comes:

    "x_strand": {"narrative": "<id>", "character": "<id>", "location": "<id>"}      begun with a story
    "x_strand": {"event": "<id>", "character": "<id>", "location": "<id>"}          begun with something that happened
    "x_strand": {"character": "<id>", "location": null}                             a Character, nothing else yet
    "x_strand": {"character": null, "location": "<id>"}                             a Location, nothing else yet

- **The member `character` tells the form.** A mark that has it, null included, is a strand of three. A mark without it is read as a strand of five. So a writer of three always writes `character`, null until there is one.
- **The opener is a Narrative or an Event, never both.** A writer sets one. When both are set, the Narrative is the opener and the Event's slot is empty.
- **Each member is a non-empty string, null or absent**, and null and absent both read as unset. At least one member is set. Anything else is no mark: a member that is the empty string, a number, an object or a list, or four members with none set. When the last one is let go, the writer removes the key.

What follows holds for both forms. An id that names no element in the reader's view is simply an empty slot, so a reader needs no format test (the doctor names a malformed id, rule 4). No reader trims a member: one of white space alone is a string like any other, it names no element, so its slot is empty. A value that is no mark never shows as a half-built strand. The value is an extension field: a tool that does not understand it carries it byte for byte (folder spec §3.3).

**The reading.** `strandOf(world, reader)` is the name of the reading, and the fixture beside this page holds its cases: a reader in a package is tested on them. It takes the elements inside the world and resolves the view through the lens profile's one reader, never a second copy of its rule. For a strand of three it answers these seven keys, as `reader` sees the world:

1. `narrative`, `event`, `character`, `location`: the element the mark names, when it is of that kind and in the reader's view; else null. **No link is asked for.** A person chose these three; when two of them have no tie, that is the next thing to say, not a reason to hide one. The Character is the one the mark names, whoever the story's `protagonist` is. An element the reader knows only as a stub (a guest's `known_of`) fills its slot.
2. `now`: the Character's `location`, when set and in the reader's view; null when the `character` slot is empty. Where they are now.
3. `same`: true when `now` and `location` are both set and equal, false when both set and different, null otherwise.
4. `ties`: how the elements in the filled slots belong together, by every link field the standard has from one of these elements to another (a Narrative's `events` has no row, since a story and an Event never fill their slots together). A list of `{from, field, to}`, `from` and `to` their ids: one entry for each row of this table whose two slots are filled and whose field, in the body the reader is served, names the other element, in the table's order:

| From | Field | To |
|---|---|---|
| Narrative | `protagonist` | Character |
| Narrative | `antagonist` | Character |
| Narrative | `narrator` | Character |
| Narrative | `characters` | Character |
| Event | `characters` | Character |
| Character | `location` | Location |
| Character | `birthplace` | Location |
| Location | `founders` | Character |
| Narrative | `locations` | Location |
| Event | `locations` | Location |

Two elements may have several ties: a Character born in a Location who is there now has two. `ties` is an empty list when there are none. When no slot is filled at all, the answer is the empty strand, the same six nulls as for no mark, and has no `ties`. A stub serves no links, so it is the `to` of a tie and never the `from`.

What follows holds for both forms. A slot holds only its own kind: wherever this page compares an element's type to a kind, the type is trimmed and compared without regard to case, as the room profile defines it; an id of another kind, in the mark or in a parent's list, leaves the slot empty; `same` compares ids, never names (two Locations may share a name). A multi-link's order is never read; one that is not a list reads as empty (a bare string in `events`, `locations`, `characters` or `founders` puts nothing in the list; below the owner the trim already serves one so). Each filled slot is `{id, type, name}`: `type` the kind the slot holds, never the spelling stored: a type's name as the API's routes and a folder's directories write it, singular and lowercase (`narrative`, `event`, `location`, `character`, and `location` for `now`), since the strand is handed to a reader that may hold nothing else of the world and an id is fetched by its type; the name as served, an empty string when the element has none, never null. The public rung reads the strand only of a world open to anyone, as the lens profile defines that rung; a resolved reader carries that already. An empty slot is what there is to do: a tool shows it as a slot, never as an error, and never fills one slot from another. No date is required and none is read: a dated Event shows up on the timeline that already exists.

**The older form: a strand of five.** A mark without the member `character`:

    "x_strand": {"narrative": "<id>", "event": "<id>", "location": "<id>"}

Only `narrative` is required; `event` and `location` may each be null or absent. The value is no mark when it is a bare string, when any of the three members is the empty string, when `narrative` is missing or not a string, or when `event` or `location` is anything but a string, null or absent (a number, an object): such a value never shows as a half-built strand. Its slots hang off the story, each through a link:

| Slot | Filled when it is in the reader's view and |
|---|---|
| `narrative` | the mark names it; when this slot is empty, so is every other |
| `event` | the mark names it and it is in the Narrative's `events` |
| `location` | the mark names it and it is in the Event's `locations`; empty when `event` is |
| `character` | it is the Narrative's `protagonist` |
| `now` | it is that Character's `location` |

`same` is read as above. The answer has six keys and no `ties`: that is how somebody who holds the answer alone knows the form, and here `location` is where the Event happened and `character` the story's protagonist. A reader who knows the story only as a stub fills `narrative` and no other slot, since a stub serves no `events` and no `protagonist`.

A mark of the older form stays as it is until a person chooses otherwise. Two kinds of tool may still write this form: one where a person picks a story alone, since it shows the story's protagonist, and where they are now, without being told; and one that takes a story, an Event in it, that Event's Location and a protagonist together.

**From five to three.** When a person who has a strand of five picks the three, the story stays the opener and `event` leaves the mark. `character` and `location` are the ones the person now chooses, and a tool offers them the two its slots already showed, the story's protagonist and the Event's Location. No element and no link is touched. So `{"narrative": "<story>", "event": "<event>", "location": "<location>"}` becomes `{"narrative": "<story>", "character": "<chosen>", "location": "<chosen>"}`.

**What an older reader shows of a strand of three.** A tool that knows only the older form carries the mark untouched. Begun with a story, it shows the story, the story's `protagonist` and where they are now, so the Character it shows can be somebody else than the one chosen; the Location's slot stays empty. Begun with anything else, it shows an empty strand and no error. Such a tool may then offer to start a strand, and what it writes takes the place of the three: the elements stay, and the choice of them is lost.

**What a writer must do.** The owner or a co-builder writes the mark on the World, with the first element's id at once and the others as they come, each the element's own. A tie is a field on an element, written as any other link is; the mark never says one. Taking a tie away leaves the mark as it is, and choosing another element for a slot changes the mark and no link. Choosing a strand for a world that already has elements is the owner's act, offered once and never made for them; a tool never picks one by itself. A tool that finds a value under `x_strand` which it cannot read as a mark says that something is there, and asks before it writes over it. Which of the three stands first when a tool draws them is the tool's choice: the opener when there is one, else the Character, else the Location, says it without a word in the mark.

**The rule for readers.**
1. The server serves `x_strand` by what the reader may see; a known-of stub is in view. The owner and a co-builder always read the key as stored. For every other reader, whether the world hides something or not:
   - **A strand of three**, any value with the member `character`, is served with its four members alone, each only when it names an element in that reader's view. `character` and `location` are null otherwise; `narrative` and `event` are left out otherwise. So it goes for a member that names nothing or a deleted element, and for an id not written as the address profile writes one. When both openers are set, `event` is never served, since it is not read. When no member is left there is no key, and none for a value that is no mark, whatever it holds. So it hands nobody the id of an element they may not see and does not say that one was there, and `strandOf` answers such a reader the same from the served mark as from the stored one. An empty slot may then be an element the reader may not see, so a tool does not tell them that nobody chose.
   - **A strand of five**, or a value of any other shape, is served as stored or not at all: as stored when the element it names as its story (an object's `narrative` member, or a bare string) is in the reader's view, with the ids of its Event and its Location, seen or not. When that story is out of view, or was hidden when it was deleted, there is no key. A value that names no element at all is served as stored.

   A reader that is handed a key it cannot resolve (a folder, an export) answers empty slots.
2. The strand is a front-door aid: a tool's home for a world shows it first when it is set, and an AI's first read of a world carries it beside the Charter, the Guide and the Domains (the charter profile), as what this world is about: the server's front door (`GET /me` and an agent's join reply) serves `reading_aids.strand`, the answer of `strandOf` as that key reads the world, so a world with no strand, or one whose key is withheld from that reader (rule 1), reads six null slots there and no error. It is never a gate: a world with no strand opens as it does today.
3. A lens, a graph, a list or a count treats the strand's elements as the ordinary elements they are; the strand marks nothing on them.
4. A doctor reports, scoped and by name: a mark whose shape is not the profile's, or whose set id is in no known format; a set id that is not of its kind or not in the world; a Character of the strand with no `location`; the same id in two slots; in a strand of three, both openers set, or two filled slots with no tie between them; in a strand of five, a set id that is not in its parent's list. Each is the next thing to make.

**Where it shows.** A surface that writes the strand draws the opener, the Character and the Location, an empty one as the next thing to make. A surface that only reads (a read-only home, a public page) may draw the filled slots alone, and still shows a half-built strand as the strand (one element is one). A strand of five is drawn with its five slots by the same rule.

**Ruled**: on the first draft, 2026-10-30: the concept Titus's (a miniature of a world; a story, not THE story; story first; then and now kept apart), the links read off the standard's YAML files, the three-id mark on a tool author's question about list order, the no-fallback reading; serial 98, with the fixture beside this page. Serial 99 (2026-10-30): only `narrative` is required, on a second tool author's seam (a strand begins when the story is chosen), with the strictness on the other two members a reader asked for. Serial 100 (2026-10-31): rule 2 made definite on a reader's point: the front door serves the reading as `reading_aids.strand`, and the charter profile's order names the strand fourth. Serial 101 (2026-10-31): the reader's rule under Where it shows, on a read-only home's question (empty slots are a writer's next step; a reader may draw the filled slots alone); no fixture change. Serial 123 (2026-11-13): a mark that names its story by the story's id in another case names no story, so every slot is empty (the address profile's "The same id"); one more case in the fixture. Serial 133 (2026-11-16): each filled slot carries `type` beside `id`, the kind the slot holds (`now` a `location`), since a reader handed the strand alone fetches an id by its type; wherever the page compares an element's type to a kind, the type is trimmed and compared without regard to case, as the room profile defines it; every filled slot in the fixture carries the key, and two more cases: a story whose type is stored as ` Narrative ` fills its slot as `narrative`, and so does one whose type is an ideographic space before `Narrative`, which only the room profile's own trim reads right. Serial 134 (2026-11-17): the empty string in any of the three members is no mark, `narrative` too, on a package author's read (one rule for the empty string, not one for two members and another for the third); no reader trims a member: one of white space alone is a string that names no element, so its slot is empty, and a non-empty `narrative` that names nothing, spaces alone among them, is a mark that leaves every slot empty (reading rule 1); the reason the page gives for the shapes that are no mark covers those shapes alone; thirteen more cases in the fixture: `event` a space, a tab or an ideographic space, `location` spaces, and both; the story's id with a space in front and the event's and the place's each with a space behind, each naming nothing, where a reader that trims would fill the slots; a `narrative` that is the empty string, no mark, and one of spaces, every slot empty; and one each for the three shapes the page named as no mark and no case held, an object member, a mark with no `narrative` and a `narrative` that is not a string. Serial 175 (2026-12-26): the strand of three, for a tool where a person picks the three, told by the member `character`: its slots filled with no link test and its `ties` read beside them; a mark without that member is read as before, and every earlier case in the fixture stands.
