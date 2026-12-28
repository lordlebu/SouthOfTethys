# SouthOfTethys Design Rulings

## Core Principle

**`database/` is the single source of truth** for structured canon.
All tools (Vidur Portal, Chroma, publishing pipeline, future generators) should read from it.

## Architecture

Narrative sources and owner rulings ground the structured records. The database feeds the book,
atlas, timeline, memory map, retrieval index and the game’s selected bundle. See the
[database guide](database/README.md) for the layers and [publishing](docs/PUBLISHING.md)
for how their outputs are delivered.

## The game is a viewer for the canon

`4000BCESaraswathy` — *South of Tethys: Jambhudweepa Adventure* — is not a separate
product that happens to share a setting. **The canon and the published book are the
primary work; the game is the beautiful way to browse them.** The walk is an interface.

That settles a question the bestiary raised and left open for a long time: 300-odd species
against an MVP asking for six. Scale is a *feature*, not a problem to curate away. Breadth
is the point, and the encounter tables should keep reaching for more of the canon rather
than narrowing to a tasteful subset.

Consequences worth stating, because they are easy to get backwards:

- Species are added to canon first, always. The game receives them by export.
- A species that cannot yet be placed is not waste — it is in the book and answerable by
  the portal. `placement: "lore"` is a real state, not a backlog.
- The two published sites are halves of one thing: the book at `lordlebu.github.io/SouthOfTethys`
  and the walk at `lordlebu.github.io/4000BCESaraswathy`.

## Rulings — Varuna's Field Diary

Phase 00 of the plan asked for three answers to be recorded here as rulings rather than
opinions, because content authored against the wrong one has to be rewritten. They were
settled 2026-08-11 and are binding.

**The era is Epoch 5, the last age** — `epoch_post_cataclysm`. Four hundred and eleven years
after the Shattering. This decides who is alive, that the Naraka rifts are open and crossed
through the Dwarka gates, and what Varuna carries. Every field-diary entity authored so far
declares it.

**Field maps are authored anchors on procedural ground.** Canon names a region, its biome
palette and its points of interest; `generateWorld` lays the terrain; `world/fieldMap.ts`
places the anchors. Nobody hand-draws a tilemap, and Garudasaur's Ledge is still a specific
place rather than a cave the generator invented.

**The game reads canon at build time.** The bundle under `data/canon/` is inlined by Vite, so
a malformed file is a build failure rather than a blank panel. The retrieval service is for
cross-referencing and is strictly optional — with `VITE_CANON_API` unset the game makes no
network call at all.

### Deviations from the plan, and why

**There is no `instance` entity type.** The plan named one as the third scale below region.
It became `sub_locations` on a point of interest instead: the gated depths of Kavik's Tower
are the tower, not separate places that happen to sit inside it, and giving them their own
entity would have meant every one carrying a duplicate of its parent's region, epoch and
terrain. `requires` on a sub-location does the gating the plan wanted.

## Rulings — geography and eras

Settled 2026-08-27, before any place was entered. All four were cheap to decide then and
expensive afterwards, which is why they were taken first.

**`y` increases southward on the 0-100 grid.** `y = 0` is north. Lothal sits at (28, 50),
Dwarka at (16, 64) — south and west of it — and the Narmada Plateau at (52, 42), inland. The
Aravali Crossing at (51, 30) is the northernmost map: **amended 2026-09-27 by the owner**, "the
Aravali is the top-most part of insular India, and connects to Asia by the floating islands and
the train line." Narmada was first placed at (58, 20), north of everything, before the Aravali
existed and before the regions were traced off the drawn map; that pin sat outside its own region
for a month. This is the screen convention rather than the latitude one, and it
is chosen because SVG's `y` already grows downward: the game's overworld screen and every atlas
view render the grid directly, with no flip anywhere.

This ratifies rather than invents. `field_map.schema.json` already said it — *"North to south,
screen order — 0 is the top"* — where only the three authors of field maps would ever read it.
The ruling moves it somewhere binding. The reference drawing disagrees:
`dump/Partial_map.png` puts Dwarka north-west of Lothal.
The drawing is a NotebookLM render of the lore and is reference, not authority. The three
coordinates are load-bearing in the shipped game and cannot move; the convention was fitted to
them rather than the other way round.

**A named place that is not walkable is a `place`, not a `settlement`.** `settlement` keeps its
narrow meaning: somewhere people live that canon models in detail. There are two, and each has
a field map. `place` is the fourth tier below region → field map → point of interest, and it is
where the hundreds of named locations across the lore live. Its folder is in `NOT_EXPORTED`
from the commit that created it. `point_of_interest` was the trap worth naming: it already
carries `epochs`, a description and an arrival line, so it looks exactly right — and it is keyed
to a walkable field map and ships to the game.

**An entity with no epoch exists in every era.** Silence means timeless, not unplaced. This
also ratifies an existing line rather than inventing one: `field_map.schema.json` says *"Absent
means the place exists in every era"* on its `epochs` field, and nothing outside that schema
had ever repeated it. It is what fauna already meant too: 346 of the 363 entities without an epoch are species, and that was a
deliberate call — a crocodile is not an era-specific thing. The alternative would have required
dating all 346 before any of them appeared in an atlas at all.

**A place states its identity once and its changes only where they happen.** Coordinates and id
are stated once, because a city does not move. `epochs` carries presence, following the
convention points of interest already use. A per-epoch `states` block is optional and exists for
the few places that genuinely transform — Dwarka is a working harbour in Civilization Dawn and a
drowned gate after the Shattering. Most of several hundred places never change and stay
eight-line files. One entity per place per epoch was rejected: it multiplies hundreds by six and
makes "is this the same place?" unanswerable.

**Read geography in its own era.** The initial August 2026 ruling limited mapping to the
post-cataclysm world. The owner’s September 30 amendment added the
[Age of Machinery chart](docs/lore/world_pre_shattering_2026-09-30.json). Its locations are
recorded as states for `epoch_current`. Earlier era views use their own dated geography.
The atlas may still omit a map for an era without enough evidence.

**The Great Shattering has no event, and is not going to get one.** Settled 2026-08-27.
**Still holds, narrowed 2026-09-30:** canon now records what the Age of Machinery's own papers
*reported* -- the canal drain, the Dwarka Gate drilling, the spore-blight, the red fog -- and the
day three survivors lived through at the Great Junction, each saying plainly that why the world
broke is not settled. The owner: "causes are unclear still." What canon still refuses is an
account of the cause.

Canon holds the Shattering's *consequences* everywhere — a drowned Dwarka, a half-buried
Lothal, a hollow university, a lava sea where a river was — and deliberately holds no account
of the thing itself. It is what the player works out by playing: a slow drip across
discoveries, which are the ladder of understanding the game is built on, rather than a
paragraph canon hands over at the start.

This is why `event_the_great_shattering` does not exist. A generated chapter has already
proposed it once, as a predecessor for the Survival Train story, and an edge to an unwritten
event is not an edge. **If a document offers to author it, the answer is no.** The mystery is
load-bearing: the game's whole mechanic is arriving at an understanding, and an era whose
central catastrophe is stated up front has nothing left to arrive at.

The discovery ladder carries clues the player can encounter. Maps show the geography recorded
for each era and give no account of the cause. The schematic grid and era-specific chart
positions describe different slices of the archive. Preserve their separate frames, including
the post-Shattering game anchors. Keep sky routes outside ground extents.

## Contribution rule

Use the [authoring workflow](database/AUTHORING.md) for stable IDs, the manifest and reviewed
exports. Follow [owner decisions](docs/decisions.md) when a source or design question arises.
