# Extension profile: `x_identity_key`

**What it is.** One being in more than one world. A storytelling table casts a character from one world into another; each world keeps its own Character, with its own body, dates and life there. The key lets any tool answer one question: are these two the same being? On a Construct that carries a calendar, it answers whether two worlds' dates compare (rule 5).

**Key name.** `x_identity_key`: profile `identity`, field `key`. New profiles follow this grammar, `x_<profile>_<field>`.

**On which element.** A Character or a Creature, and a Construct that carries a calendar (where the calendar profile's convention puts one; it carries one as that profile's "On which element" says, by the field, whatever its supertype). A key on a Character or a Creature stays a being's, even if that element also carries a calendar. Another type joins when a real case needs it.

**The value.** A UUID string, minted fresh by the tool that casts the being into a second world. Never an element's id, never a name.

**How a reader uses it.**
1. Two elements carrying the same key, written the same (the address profile's "The same id"), in the same world or in different worlds, are the same being. On a calendar's element, they are the same calendar, never a being, so a reader that lists a being's appearances by key takes Characters and Creatures only. Nothing else is read from the value.
2. A value that is not, the whole of it with nothing before it or after it, in the address profile's form (its letters in either case) is ignored. A person who types "Identity key: 1" on two Characters has merged nothing.
3. An element with no key is one being in one world, unless the reveal profile's `Same person` joins it to another for the reader who asks. No tool may infer otherwise.
4. The key joins; it never merges. Events, Relations, locations and dates stay in the world they happened in, and a tool that joins two of a being's appearances reads two elements and writes to each in its own world.
5. The key says who, never when, with one exception. Two worlds' dates compare when the calendar that speaks in each, by the World's own rule, is carried by a Construct, and the two Constructs carry the same `x_identity_key` and the same value: then a step in one is the same step in the other. Otherwise they do not compare; a tool that lines them up keeps its own map from each world's time to its own.

**Two worlds' calendars (rule 5).** "The calendar that speaks by the World's own rule" is the calendar profile's reading of `x_calendar` (`profiles/calendar.md`, "Which calendar speaks"), never a person's own pick in one tool. "The same value" is the value as it is written, never as a reader fills it in, so two readers agree: a value stored as a JSON string is parsed first (strict JSON); `null` is the key absent; a whole number is its value however written (`10`, `10.0`, `1e1`); only the keys the calendar profile defines for the value's `version` are compared, at every depth (`grain` and the eras', the intercalary entries' and the bundles' keys too), and a key it does not define (a tool's own, which a writer must keep) is left out; every string is compared exactly as written; every list in its order. Two calendars that read alike but list their eras in another order do not compare: a false no costs a copy, a false yes a wrong date.

**What a writer must do.**
- **Minting is the caster's.** Whoever casts a being into a second world writes the same key on the new element as on the first, or a fresh key on both if the first had none. Whoever says two calendars are one writes the key either one has on the other, or a fresh key on both when neither has one. A key a calendar already has stays, so two that hold different keys stay two. No tool generates a key on its own initiative.
- **Keep it byte for byte**, like every extension field. A re-key never rewrites it, even if it happens to equal an id.
- **Reserve the prefix.** A tool that lets people add their own fields reserves `x_identity_` and shows the key read-only, so it cannot be typed, edited or deleted by accident.

**What it is not.** A link (no reference check, nothing dangles), a secret (a public world shows it), or a register of beings (the casting tool keeps that). An element a reader only knows of carries no extension fields, so a known-of stub cannot say whether it is the same being as one elsewhere.

**Example**, in Hyperion: the Consul is cast into a table's own world as "the Envoy". The caster writes one key on both:

```json
{ "name": "The Consul", "x_identity_key": "019a1f3c-2b4e-7d10-8c3a-6f2e9b0d4a71" }
{ "name": "The Envoy",  "x_identity_key": "019a1f3c-2b4e-7d10-8c3a-6f2e9b0d4a71" }
```

Readers today: the tools that cast beings between worlds. The profile is new; this line names each tool that reads it as one ships.

**Conformance.** `identity.fixture.json`, beside this page: 29 cases, 27 of two worlds' calendars (rule 5 and "Two worlds' calendars"), each with the worlds' own keys and elements and whether each pair of worlds' dates compare, and 2 of a being's appearances by key (rule 1). A reader conforms when it passes every case.

**Ruled**: 2026-11-13, serial 122: two keys are the same when they are written the same, as the address profile's "The same id" says, and a value that is not, the whole of it, in its form is ignored. 2026-12-17, serial 166: a Construct that carries a calendar takes a key, and two worlds' dates compare when the calendar that speaks in each is carried by a Construct and the two carry the same key and the same value; a key on a Character or a Creature stays a being's, and a reader that lists a being's appearances by key takes Characters and Creatures only; whoever says two calendars are one writes the key; 29 cases in `identity.fixture.json`. 2026-12-28, serial 177: rule 3 names its one exception, the reveal profile's `Same person`.
