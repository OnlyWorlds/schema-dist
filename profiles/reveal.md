# Convention profile: the reveal (what a reader has met)

**What it is.** A book, a campaign or a serial kept as a world, and a reader partway through it. The profile says what that reader has met: which elements a tool may show them. A convention on what exists: no new field and no extension key.

**The book and its parts.** A book is a Narrative; its parts, chapters and scenes are Narratives inside it, each naming the one it stands in by `parent_narrative`, placed among its siblings by `order` (the standard's own "Position of this narrative within a parent narrative's sequence"). So a count that starts again in each part is lawful, and so is a first chapter at 0. An element's `type` is read trimmed and folded, like the room profile's pairs. An `order` that is not a whole number reads as missing, as on the map-space page. A `parent_narrative` that is no text, or that names no Narrative the reader holds, is none: that Narrative is the top of a book of its own.

1. **Before, among the children of one Narrative.** One child is before another when both have an `order` and the other's is greater. Of two with the same `order`, or of which either has none, neither is before the other.
2. **Before, in the book.** Everything inside a Narrative, at any depth, is before it: standing at a Narrative is having finished it. A Narrative is never before what is inside it. Of two Narratives A and B of which neither is inside the other, A is before B when, under the nearest Narrative that holds them both, the child that is A or holds A is before the child that is B or holds B. Where no Narrative holds them both they are in two books, and neither is before the other.
3. **No reading.** A Narrative that is its own ancestor has no reading, and nothing inside it has: a reader says so and shows nothing of it. Nor has an id that is no Narrative, or one the reader does not hold.

**The rule for readers.** A reader that stands at a Narrative has met:

4. that Narrative and every Narrative before it;
5. what each of those Narratives links, in any link field of the standard but `parent_narrative`, by id, whether or not the reader holds the element;
6. and for a Relation that is met and held, its `actor` and its `characters`, by id: a Relation brings its own people.

Nothing else is met. A link in those fields from something met to something that is not is left out; a Narrative's `parent_narrative` is kept as it is.

**A thing told and later taken back.** An Event is written as what it was when it was told, never as what it turned out to be. When a later chapter tells that it was never so, a Narrative with supertype `Taken back` (trimmed and folded like the room profile's pairs), wherever it stands in the book, names it in `events`; a Relation that was never so, in `relations`. A reader shows the Event, or the Relation, as taken back when that Narrative is where they stand or is before it; every other reader has it as it was told. Which are taken back is every id that Narrative's `events` and `relations` name, held or not. What people did because of it stays as it is: it happened.

**An Event, or a Relation, that a later chapter takes back looks like every other until that chapter**, in what it carries and in what it lacks. A mark on it, or a field that only it is missing, tells the reader at the earlier chapter what the book has not told yet.

**One person under two names.** Whom a book keeps apart until it joins them, so that a reader has met both before, is a Character of their own. The chapter that tells it links a Relation with supertype `Same person` (trimmed and folded like the room profile's pairs). All whom its `actor` and its `characters` name, by id, held or not and whatever the id is of, are one person to a reader who has met the Relation and holds it, and to whom it is not taken back; and so are all whom several such Relations join, one with the other. Which name is shown is the tool's own.

**A later name.** An element's own `name` is met with the element: what the book calls it there, or a few plain words for it. What it is called later stands in a Narrative with supertype `Named` (trimmed and folded like the room profile's pairs), inside the chapter or the scene that tells it, with no `order`: its `name` is the later name, and its list fields of the standard link the one element it names. To a reader who stands at that Narrative, or after it, the element has that name as well. One that so links no id, or more than one, or whose `name` is no text or only white space, names nothing. Which name is shown is the tool's own.

**What a writer must do.** What may be taken back stands in an Event, or a Relation, of its own: one that holds a true thing and a false one cannot be taken back by half.

Who somebody will turn out to be, or what anything will be called, is told by nothing before the book tells it, a shared `x_identity_key` least of all: what happens at the inn links the priest, never the count, and nothing marks out that more is to come of somebody. Each joining has a Relation of its own. A Narrative that takes back links nothing true in its `events` or its `relations`: all that those two name is taken back.

**What it is not.**
- What a met element's own fields tell: this page hides elements, never a field or a part of one. An element's `description` is the same at the fifth chapter and the last; a link between two that are met is there from wherever both are met, whenever the book tells it; an `end_date` says that a Relation ends.
- What silence gives away: a row of quiet evenings can name the poisoner, and no rule of reading mends that.
- Which of two things told is the current one (a suitor at one chapter, a husband at a later one): a reader that has met both shows both. Which holds now is the world's clock where the book gives a time (`end_date`), and otherwise the tool's own.
- Who may see a world: that is the platform's and the hidden mark's.
- A Map: no Narrative links a Map, a Pin or a Marker, so none is met. A Map's Pins name what is coming.
- An Event, an Object, a Creature or anything else that is no Character, kept apart as two until the book joins them: this page has no word for it. Somebody who was only ever a lie stays somebody one has heard of.
- A number that is wrong, or a chapter hung in the wrong part: those read as another book, and they can give away. A number that is lost, or a parent that is lost, never adds to what is met by a reader who had a reading.

**Conformance.** `reveal.fixture.json`, beside this page: 89 small worlds, read standing at each of their Narratives, and at four ids in all that are no Narrative: 394 rows. For each row it gives the ids met and, of those, the ids shown as taken back, the groups of two or more ids that are one person where there are any, and the later names each id has there where there are any (one that is the element's own name is among them), each compared as a set, and the links left out where there are any; or that there is no reading (8 rows). A reader conforms when it gives the same sets; the shape it gives them in, and what it says beside them, is its own.

**Ruled**: 2026-12-24, serial 173, from two cutters of one book that read alike, a fixture built from the page, and a reader written from the page alone. 2026-12-28, serial 177: one person under two names, tried on a whole novel and on four smaller worlds, with two readers written from the page alone; 15 cases more. 2026-12-28, serial 178: a later name, tried by a stranger's story of seven chapters and on a whole novel, with two readers written from the page alone; 16 cases more.
