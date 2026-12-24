# Convention profile: the family (who is whose parent)

**What it is.** Who is whose parent and who is married to whom, written as Relations, and what a reader works out from those two: a Character's children, their brothers and sisters. A convention on what exists: no new field and no extension key.

**The pairs.** Profile `family`. A parent: a Relation with supertype `Kinship` and subtype `Parent`. A marriage: `Kinship` / `Marriage`, the two people in `characters`, no `actor`. The two words of a pair are read trimmed and folded like the room profile's pairs, the whole word: `Parents`, `Betrothal`, a `Parent` under another supertype and a `Kinship` with no subtype are not this page's.

**A parent.** `actor` is the parent, `characters` the child or children; two parents are two Relations. It records a fact and no one's view of it. By blood or by adoption alike, as a Character's `family` already reads; which of the two is told in `background`. A Character has as many parents as Relations name: one, two, three.

**The rule for readers.** A reader holds only the Relations of the two pairs, and answers each Character's ties one step each way, each as a set: the same tie written in two Relations, or an id twice in one list, is there once.

1. **Who a field names.** An `actor`, or an entry of `characters`, that is no string, or an empty one, names nobody; a key left out names nobody. A `characters` that is no list names nobody. Whoever a tie joins is given by id, whether or not the reader holds their element.
2. **Parents and children.** A Character's parents are the `actor` of every parent Relation whose `characters` names them; their children are the `characters` of every parent Relation whose `actor` they are. Nobody is their own parent or child: where `characters` names the actor too, that entry says nothing. A parent Relation that names no child says nothing.
3. **A parent nobody named.** A parent Relation that names a child and whose `actor` names nobody is one parent nobody named. A parent nobody named is one more parent of each child its Relation names. Two such Relations are two parents, never one.
4. **Siblings are read, not written.** Two Characters who share a parent are siblings: whole when they share two or more parents, half when they share exactly one, each has another, and every parent that only one of the two has is named. Of any other two it is not told which.
5. **Spouses.** The people of a marriage are those its `actor` and its `characters` name, together. When they are exactly two people, each is the other's spouse; any other number makes nobody a spouse. An `end_date` does not undo a marriage: the dates stay on the Relation.
6. **A loop is read as written.** People who are said to be their own ancestors are each other's parent and child, one step each way; nothing is mended.
7. **No other tie is a parent's.** A tie whose direction or parents nobody knows stays `Kinship` / `Blood`, which needs no `actor`; a reader draws no parent, child, spouse or sibling from it, nor from a `Kinship` / `Child` or a `Kinship` / `Sibling`, whatever its fields hold.

**What another page leaves out.** A Relation the reader may not see (the folder format's hidden mark, the key `hidden`) and one that is still a proposal (the review profile's `x_review_proposed`) are no tie here unless the reader was asked for them: each by its own page's rule, which this page does not rule again. One case stands as the witness.

**What a writer must do.** Write a parent from the parent only: there is no `Child`. A parentage that is claimed or doubted is no `Parent`: it is told in the text of a `Kinship` / `Blood` Relation, or as what someone believes. A marriage's `start_date` and `end_date` are written when known.

**What it is not.** A Character's `family` field, which names the Family they belong to: a Family is a group, and this page is the tie between two people. A parent who is a Creature is not carried: `actor` is one Character.

**Example.** Ada and Bo are married, and Cy is their child:

```json
{ "type": "relation", "supertype": "Kinship", "subtype": "Parent", "actor": "<Ada's id>", "characters": ["<Cy's id>"] }
{ "type": "relation", "supertype": "Kinship", "subtype": "Parent", "actor": "<Bo's id>",  "characters": ["<Cy's id>"] }
{ "type": "relation", "supertype": "Kinship", "subtype": "Marriage", "characters": ["<Ada's id>", "<Bo's id>"] }
```

Readers today: the SDK's `familyTree` and the Python package's `family_tree`; Atlas draws from the first.

**Conformance.** `family.fixture.json`, beside this page: 24 small worlds, and for each of their 88 Characters the parents, the number of parents nobody named, the spouses, the children and the siblings (whole, half, and those of whom it is not told), each compared as a set. A reader conforms when it gives the same sets; the shape it gives them in, and what it says beside them, is its own.

**Ruled**: 2026-12-24, serial 172, from the folder format's section 4.6 (e2) of 2026-12-22 and the cases two readers already held.
