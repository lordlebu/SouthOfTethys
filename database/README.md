# Canon database

This directory holds the structured record of South of Tethys. Each entity has a stable ID
and its own JSON file. The [manifest](index.json) gives the complete indexed inventory.
The linter checks alignment in both directions between those files and the manifest.

| Collection | Records |
| --- | --- |
| People and history | Characters, events, factions, artifacts and mythological traditions |
| Geography | Regions, places and settlements, with era-specific presence and states where recorded |
| Ecology | Fauna and flora, with clades, growth forms, biomes and links to base species where supported |
| Field diary | Field maps, points of interest, NPCs, happenings, sayings, storylines, discoveries, field questions and vocabulary |
| Foodways | The cultural context of food and remedies |

The [epoch table](timeline/epochs.json) sets the historical order. Shared vocabularies include
[cultures](cultures.json), [species](species.json), [clades](clades.json),
[growth forms](growth_forms.json) and [biomes](biomes.json). [Schemas](schemas/) define
the fields and allowed values for each record type.

## Authority and continuity

Primary records capture established canon. Secondary records preserve testimony and attributed
traditions, including accounts that can disagree. Draft records capture proposals for review.
Allowed statuses vary by schema. Some collections use `inferred` for an adopted reading. Cite the source and preserve its authority when editing a
record. The [decisions](../docs/decisions.md) document approved rulings, and [TODO](TODO.md)
keeps unresolved questions available for later review. Generated pages and retrieval are views
of the archive.

### Family relationships

Story lint and the memory map share normalization for declared kinship, including legacy
singular parent and child fields. Reciprocal links describe both sides of the same relationship.
The lint flags missing inverses and structural ancestry cycles in untyped parentage for review.
Drafts and sample fixtures cannot establish the inverse for a canon record.

Biological descent requires evidence. Reincarnation belongs in its dedicated field.
Cultivation can pass through teaching, and an inherited title can pass to a new holder. Neither
supplies evidence of parentage. First appearance supplies no birth date. See the
[family checks](VALIDATION.md#family-review-warnings) and the
[Narmada rulings](../docs/decisions.md#narmada-university--mortality-offices-and-transmission).

## Species placement, and what empty `biomes` means

Fauna and flora carry game-facing fields — `biomes`, `placement`, `rarity`, `mood`,
`journal_prompt` — that `utils/export_canon_bundle.py` projects into the game. `placement`
decides whether a species is ever met:

| placement | meaning |
|-----------|---------|
| `encounter` | a creature the player can meet on a tile |
| `flavour`   | a plant that dresses a tile |
| `lore`      | authored, described, never placed |

**An empty `biomes` list is ambiguous, and that ambiguity has already caused one wrong
call.** It can mean *nobody has tagged this yet*, or it can mean *this is deliberately
held out of play*. Before filling one in, check for `placement_note`: if that field is
present, the emptiness is a decision and the note explains it.

The remaining `lore` species are held for two settled reasons, not as a backlog:

- **Sky species** (`region_tethys_sky_routes`) — reserved. The floating islands are a
  planned future mode with their own biomes, and these are its content, waiting. They are
  not untagged; do not tag them into ground biomes to "use them up".
  `fauna_asura_tainted_gargoyle` is filed here rather than with the Asura set, because it
  lives on the islands' undersides.
- **Individually held** — `fauna_megalosaurus` is a specific Naraka portal event
  creature rather than ambient fauna, and `fauna_tendua_manticore` is bound to the
  desecration of Kavik's tower. Both carry a `placement_note`.

**Asura-tainted encounter species are placed deliberately.** Settlement and open-country
encounters use the rarity weighting in the game. Preserve authored habitat and rarity when
editing their records.

**`sentient` is taxonomy, not a placement rule.** It marks the avian-dinosaurid and other
sapient lineages — Cognitavi, Nagaraptor, Vajraptor, Silvanus, Sylvians, Kuktush. In-world
the Harappans regard them as animals, so a sentient species in the encounter table is
correct and should not be "fixed".

## Export and verification

The [exporter](../utils/export_canon_bundle.py) lists exported and withheld collections in
`BUNDLE` and `NOT_EXPORTED`. The game consumes three generated payloads, `species.json`,
`places.json` and `knowledge.json`, plus `canon.lock.json` in its `data/canon/` directory.
Character histories and the event graph stay in the archive. The game owns runtime adapters,
mechanics and making data.

The [validation guide](VALIDATION.md) covers schema and reference checks, genealogy warnings,
playability and the pinned export boundary. Editorial review establishes source authority,
identity, chronology and the meaning of testimony. Use the [authoring guide](AUTHORING.md)
for record creation, regeneration and any approved bundle sync.
