# Convention profile: grew from

**What it is.** An element, or a whole world, can say what it came out of: a Character out of a drawing somebody made by hand, a Narrative out of a Character, a world out of a page of notes. One extension key, on an element or on the World. Nothing here adds a type or a field to the standard.

**The key.** `x_grew_from` is a list of objects. An entry names what this came out of directly, and the order says nothing: what the seed itself grew from stands at the seed. An entry names its seed in one of two ways.

**A seed that is an element of the same world** is named by its address as it is written inside a world (the address profile), and nothing beside it tells what it is:

```json
{ "at": "ow://character/019b7c10-4a11-7c3e-9f02-5d1be0a7c101", "part": "the one question she asks" }
```

`part` looks at this side, never at the seed's. A song grew from a page about a man who makes room for his brother: its `part` is "the berth that is left free", which is in the song. "The man who makes room" is in the page, and stays there.

**Any other seed** (a drawing, a sentence said aloud, an element of another world) has a `what`:

```json
{ "what": "an ink drawing of a face that never was", "by": "Victor Hugo, a person", "part": "the mossy head, the dark mouth", "at": "https://…" }
```

```json
{ "what": "something said at the table", "words": "Nobody has ever seen the miller sleep.", "by": "Mara, a person" }
```

On the World, for a world made from a book or from somebody's notes:

```json
{ "what": "two notebooks from the first campaign", "by": "Mara, a person" }
```

| Key | What a writer puts there |
|---|---|
| `what` | what the seed is, in a few words that can stand alone. Every seed outside this world has it: without it the entry says nothing. A seed inside this world never has it |
| `words` | the sentence itself, if the seed was said or written |
| `by` | whose the seed is, never who made this element out of it |
| `part` | which part of this element came from there. Of a seed that is not for everybody it gives away nothing, since somebody who may not see the seed may still read this element |
| `at` | the seed's address in this world; for any other seed, where it is, if that can be said |

**The rules for readers.** A reader gives an element's seeds as a set. Asked about an element it does not find or may not show, it gives none, and does not say which. Two that come out the same, key for key and character for character, are one seed.

1. **What counts.** The value is a list; anything else says nothing, and so does an entry that is no object. A key's value is read trimmed, as the room profile defines trimmed. One that is no string, or is empty once trimmed, is as if left out.
2. **A seed in this world.** An `at` points into this world when it has `ow://` or `onlyworlds://` anywhere in it, or `onlyworlds.com` and an id, in any letter case. Two are not meant: one that is as a whole an address that holds another world's id, and a link to a file on `media.onlyworlds.com`. (Such a link begins with `https://media.onlyworlds.com/`. An id inside a longer text is one with its hyphens, as an address writes it, in either letter case.) An id and nothing more points into this world too: in either letter case, with its hyphens or without, alone, in braces or after `urn:uuid:`.
   - **The seed** is an element, and with it `part`, when the whole `at` is the address of an element, without a world's slug, the reader finds an element of that type and id in the world it reads, it may show it, and it is not the element the entry stands on. A moment or a lens in the address changes nothing. A reader gives neither `what` nor `words` nor `by`, whatever stands there.
   - **In every other case the entry says nothing**, and a reader does not tell that there is a seed: an `at` that is no address, an address with a world's slug in it, a tool's own link, the address of this world itself, an id alone, an element the reader does not find or may not show, the element the entry stands on.
   - **An id that gives it away.** An entry that has in it, in any of the five keys, the id of an element the reader knows and may not show says nothing, whatever else it is. (May not show: it is hidden from whoever asks, or a proposal nobody asked for.)
   - A reader that cannot tell its own world's id (it knows none, or one that is not written as the address profile writes ids) takes an address with any world's id for one of this world.
3. **Any other seed.** The entry says its `what`, and with it `words`, `by`, `part` and `at`, each when it is there, trimmed and otherwise as written. Without a `what` it says nothing.
4. **What can be pressed.** The `at` of such a seed when it begins with `ow://` or `https://`, has something after that, and holds no white space. Any other is text.
5. **The world's own seeds.** What stands on the World is read by the same rules, and is the world's. It is no seed of any one element.

**What a seed says, and what it does not.** It is somebody's word: that this grew from that, never that the seed is proved, nor that a person made what grew from it. Where no entry speaks, for a whole element or for the rest of one whose entry names a `part`, nobody has said anything: not that there was no seed, and not that the author made it all up.

**What a writer does.**

- A seed of the same world: its `at` is `ow://<type>/<id>`, and it has no `what`, `words` or `by`. Whoever may see the seed reads them there.
- An element of another world: its `at` is `ow://<world id>/<type>/<id>`, and it has a `what`.
- A link copied from an address bar, the site's or a tool's, and the name a server gives an element (`onlyworlds://…`) are the `at` of neither.
- Whoever may open the element can read the whole of an entry. What they should not know is left out of it: a line from somebody's private page, a secret, a file's path on somebody's computer.
- When `by` names an AI, the value says so: "Juniper, an AI". Of a person it may be said or left open.
- A tool fills in a person's name only when that person, or whoever makes the entry, says so.
- An AI that makes an element out of something writes the entry without being asked.
- When a world gets new ids, an `at` that names one of its elements moves with it, the world's id inside it too, and an `at` into another world stays as it is.

**What another page rules.** Whether a reader may show an element is the folder format's (its hidden mark) and the review profile's: an element that is still a proposal is no seed unless the reader was asked for proposals. One that the reader only knows of (`known_of`) it may name. What a share of a world carries is the folder format's (README, "Handing a world on"). The key stands with the keys of the other profiles: a tool that keeps those off a page it publishes keeps this one off too.

**What it is not.** Not the source of a fact: that is the Narrative that tells it. Not the same being in another world: that is the identity profile. Not who typed it, nor who made it in the author's name: that is the element's author, where a server keeps one. Not a list of everything that had some influence.

**Conformance.** `grew-from.fixture.json`, beside this page: small worlds, each with the seeds a reader gives for one element or for the World, compared as a set. A reader conforms when it gives the same seeds with the same keys; how it words the line is its own.

**Ruled**: 2027-01-02, serial 183, from a drawing followed back by six readers, a fixture built from the page, and a reader written from the page alone.
