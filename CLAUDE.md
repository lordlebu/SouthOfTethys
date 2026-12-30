# CLAUDE.md

Guidance for Claude Code working in this repository.

## Repository map

Canon lives in `database/`. Its manifest records **v3.16.0, 1118 entities**.
The sibling game owns mechanics, making, presentation and player state.

- [Database architecture](database/README.md) and [authoring](database/AUTHORING.md)
- [Design rulings](DESIGN.md), [owner decisions](docs/decisions.md) and [open questions](database/TODO.md)
- [Validation](database/VALIDATION.md), [publishing](docs/PUBLISHING.md) and [handoff rules](AGENTS.md)
- [Session craft](.claude/skills/session-craft/SKILL.md) for workspace and branch procedures

## Game art handoff

Mixed art forms are intentional. For game art, inspect the actual element and approved reference;
follow the established style or ask the owner when uncertain. Show representative samples of new/
replacement art, including code-native drawings, for selection before applying it. Preserve
accepted exceptions. Requests for options stay review-only until selected. The game owns these
views; visual changes do not by themselves require canon or export changes. Current choices and
implementation references live in [docs/twin-cities.md](docs/twin-cities.md).

## Commands

Follow the [authoring guide](database/AUTHORING.md#4-run-the-gate) for validation and generation.
Run the canon exporter in dry-run mode to review the projection before any approved sync.
See the [API guide](services/api/README.md#deploying) for retrieval setup and deployment.

## The rules

Keep the game’s generated `data/canon/` bundle tied to the exporter and lock. The game owns its
adapters. Keep authored species order and stable IDs. See
[species placement](database/README.md#species-placement-and-what-empty-biomes-means).

**One branch at a time, and never `main`.** Work stays on a single feature branch until it
merges. A new piece of work does not get a new branch because it feels separate — it goes on the
branch already open, and the whole lot is reviewed as one pull request. Cut the next branch only
once the previous one has merged.

See [session craft](.claude/skills/session-craft/SKILL.md) for the push gate and merged branches.

The ruleset protects `main` and requires the PR's `validate` check to pass.

**Large source media goes in the git-ignored `dump/`.** Track production inputs read by
schemas, scripts or workflows and assets approved for delivery. Stage intended files explicitly.

Report the PR URL and verified head as required by [AGENTS.md](AGENTS.md).
Review the [publishing guide](docs/PUBLISHING.md) for the required check and manual Vercel workflow.

## Two things that are easy to get wrong

**`check_playability.py` simulates.** It starts from nothing and repeatedly does whatever has
become possible until nothing more opens. The obvious implementation — "is this requirement
obtainable somewhere?" — passes a dependency cycle, and one shipped. It knowingly duplicates
`holds` and `observed` from the game's `src/journey.ts`; change one, change both. It walks
discoveries, words, questions and entry only: making left with v3.0.0, and the game's own
`test/criticalPath.test.ts` asks what each map can make.

**A requirement means two different things.** Climbing a rung needs what it stands on to be
*understood*. Forming a reading of a question, or hearing a line, needs only that it has been
*observed*. A hypothesis is built from what you have seen, not what you have finished — and
under one uniform rule the wrong-but-early reading of a question becomes unreachable, which
destroys the mechanic.

## Authoring a field map

The first three maps averaged roughly six to eight points of interest, six to nine discoveries
running three to seven rungs, one to three field questions, two or three people, **~1,700 words
of prose**, about twenty JSON entities.

The typing is not the constraint. Each map needs a **thesis** that is not a repeat: Lothal
teaches looking and carries the Mask Family; Narmada shows a record that begins at the wound;
Dwarka is where local knowledge is simply right, and is a cold desert around a harbour whose sea
left inside living memory.

**The Dry Harbour prototype was retired** because it was a fourth variation on reading the
ground with no story in it — the other three each carry one. Its Glass Scar and Caravan Ground
moved to Dwarka, which reused those desert features. See `docs/decisions.md`.

A field map also declares a **`relief`** — `delta`, `island`, `plateau` or `basin` — which is the
only thing canon says about the *shape* of a map, as distinct from what it is made of. One shaping
rule cannot produce a harbour, an island and a plateau, and trying made every map a dome that was
hardest to walk exactly in the middle where the walking happens.

A field map with neighbours names where it is left from, **`departs_from`**. A map that settles has
one **homestead**, which is the game's since v3.0.0 (`data/making/homesteads.json` there): its
holders, words and places are canon's ids, and its worries should still carry the map's thesis. The
Aravali has none, by the owner's ruling: it is the crossing.

A region can only hold a map if its biomes are `renderable` in `database/biomes.json`. **That
gate has moved**: the game now has painted ground for `lava_field`, `snow`, `sky_island` and
`sky_underside`, so the Ganges Lava Sea and the Tethys Sky Routes are no longer blocked on art.
What still blocks the sky is authorial rather than technical — every species in those biomes is
`placement: lore` on purpose, so a map there would be country with nothing living in it.

One thing to know before putting a new biome in a map's `seed_biomes`: that list is a **climate
palette**, and the classifier divides elevation and moisture among everything in it. Adding
`lava_field` to a map would make roughly a third of it lava. The four new grounds reach the map as
*patches* stamped after classification instead, which is why `snow` appears in the Narmada's
palette and covers 77 tiles rather than a band of the map.
