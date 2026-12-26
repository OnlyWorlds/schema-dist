# Convention profile: ties to a Location (who lives there, who holds it, who works there)

**What it is.** Who lives at a Location, who owns or holds it, who runs it or works there, and where an Institution is based, each written as a Relation, and what a reader works out from them: a Character's home, an Institution's homes, and for a Location who holds it, who works there and who is at home there. A convention on what exists: no new field and no extension key.

**The words.** Profile `location-ties`. A tie is a Relation whose `supertype` is one of three words: `Home`, `Holding`, `Staff`. The word is read trimmed and folded like the room profile's pairs, the whole word: `Homes`, `Household` and `Staffing` are not this page's. A `Holding` or a `Staff` carries the tie's own word in `subtype` (Owner, Tenant; Caretaker, Jailer), which a reader gives back trimmed as the room profile trims and otherwise as written, or as nothing when it is left out, no string, or empty once trimmed; a `Home` has no `subtype`, and one written there says nothing.

**Who a tie joins.** One side is whoever has the tie: the one `actor` names; or, when `actor` names nobody, each one `institutions` names. When `actor` names somebody, the tie's `institutions` say nothing on this page. The other side is the Location: `locations` names exactly one. A tie that names no Location, or more than one, or nobody on the first side, says nothing. A field is read by its position, and whoever it names is given by id as written: a reader looks nothing up, and answers the same whether or not it holds that element.

**The rule for readers.** A reader takes ties only from the Relations of the three words, and answers as sets: the same tie written in two Relations is there once.

1. **Who a field names.** An `actor`, or an entry of `institutions` or `locations`, that is no string, or the empty string, names nobody; a key left out names nobody. A list that is no list names nobody. An id twice in one list is there once. An id is never trimmed.
2. **When a tie counts.** Ties are read against the world's now, as the calendar page says it. In a world that says its now, a tie counts from its `start_date` on and is over from its `end_date` on, the day itself included; a tie with no `start_date` has begun, and one with no `end_date` is not over. In a world that says none, every `start_date` has begun and every `end_date` has ended. A whole number is a number with no fraction, however it is written (12 and 12.0 are one); a date that is no whole number is no date. Only ties that count are read below.
3. **A Character's home.** A `Home` whose `actor` names somebody says that Character lives at its Location. A Character has one home at a time. Of their `Home`s that count, the one with the latest `start_date` gives it: its Location is their home, unless another that counts, at a different Location, has the same `start_date` or has no `start_date`; then the world does not say where they live. Where none of them has a `start_date`: the one Location they all name, or, where they name more than one, not said.
4. **`location` is never a home.** A Character with no `Home` that counts has no home said, whatever their `location` holds: `location` is where they are now.
5. **An Institution's homes.** A `Home` whose `actor` names nobody says each Institution it names is based at its Location. An Institution may have several: every one that counts.
6. **Who holds a Location, and who works there.** A `Holding` says its first side owns or holds the Location; a `Staff` says its first side runs it or works there. For a Location a reader gives each as a set of pairs, who and the tie's word: the same holder under two words is two pairs.
7. **Who is at home at a Location.** The Characters whose home it is by rule 3, and the Institutions based there by rule 5. A Character whose home the world does not say is at home nowhere.
8. **No home is read from anything else.** Not from an Event's `locations` or their order, not from `birthplace`, not from a Family's or an Institution's own fields. A reader that guesses one says so as its own.

**What another page leaves out.** A Relation the reader may not see (the folder format's hidden mark, the key `hidden`) and one that is still a proposal (the review profile's `x_review_proposed`) are no tie here unless the reader was asked for them: each by its own page's rule, which this page does not rule again. One case stands as the witness.

**What a writer must do.** Give the Relation a name that says the tie whole ("The guild owns the Mill"): a reader that lists a Relation shows its name and nothing else. Write `start_date` and `end_date` when known; an ending sets the `end_date` and removes nothing. A move home in a world that writes dates: the old `Home` gets its `end_date` and a new one starts, which may name the move's Event in `events`. A house a Character owns or holds beside their home, a summer house say, is a `Holding` and not a second `Home`: of two `Home`s that count, at different Locations, rule 3 takes the later as the home, or says none where their dates do not settle it. In a world that writes no dates at all nothing can be ended, so the move changes the one `Home`'s Location, and the move's Event, named in that `Home`'s `events`, keeps where they lived before. A `Home` is written when someone has said the Character lives there, whether they were seen to arrive or it was only told. A world that writes a tie to start or end in its future sets its `time_current`, to any number but 0: in a world that says no now every start reads as begun and every end as ended.

**What it is not.** A Character's `location`, which is where they are now. An Object made to sit in an owner's `objects`: that says only "owns", through a field for what somebody has. A Title: a post the world keeps as a thing of its own, with its authority and its issuer, is a Title and its holder's span a tenure; a tie is not a post. Somewhere a person sleeps on some nights is a habit and stays in text.

**Example.** Mara lives at Mill Cottage and is today at Low Ferry; the guild owns the Mill, where Tam is the caretaker, and the guild is based at the Guildhall:

```json
{ "type": "character", "name": "Mara", "location": "<Low Ferry's id>" }
{ "type": "relation", "name": "Mara lives at Mill Cottage", "supertype": "Home", "actor": "<Mara's id>", "locations": ["<Mill Cottage's id>"] }
{ "type": "relation", "name": "The guild owns the Mill", "supertype": "Holding", "subtype": "Owner", "institutions": ["<the guild's id>"], "locations": ["<the Mill's id>"] }
{ "type": "relation", "name": "Tam is caretaker of the Mill", "supertype": "Staff", "subtype": "Caretaker", "actor": "<Tam's id>", "locations": ["<the Mill's id>"] }
{ "type": "relation", "name": "The guild is based at the Guildhall", "supertype": "Home", "institutions": ["<the guild's id>"], "locations": ["<the Guildhall's id>"] }
```

Readers today: Atlas.

**Conformance.** `location-ties.fixture.json`, beside this page: small worlds, each with its `time_current` or none, and for each the home of every Character (a Location, or not said), the homes of every Institution, and for every Location who holds it, who works there and who is at home there, each compared as a set. A reader conforms when it gives the same; the shape it gives them in, and what it says beside them, is its own.

**Ruled**: 2026-12-25, serial 174, from the questions of a tool that exports towns and of a game that asks who is at home. 2026-12-26, serial 176: a house owned or held beside the home is a `Holding`, said to a writer; the rules and their cases stand as they were.
