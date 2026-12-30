# Decisions and open calls

Choices made across the two repos that the code cannot explain on its own, and the questions
still waiting on a human.

`ROADMAP_NEXT.md` is what happens next. `database/TODO.md` is which entities are missing. This
is *why things are the way they are*, and what I decided on my own authority that someone
should check.

Both repos are on `feature/canon-bundle`.

---

## Decisions taken

**`play` is the fourteenth affordance, and instruments are the eleventh item kind.**
`affordances.json` says in its own note that a new word arrives by a deliberate edit there and a
line here, rather than by an item quietly claiming one — this is that line. It was added because
canon already had instruments in its prose and no way to say what one is *for*: Kunch carries cut
canes, and the delta counts an interval in cane rather than in numbers.

It is passive — "Played" — like `eat` and unlike the rest. The active forms in that list are things
an object does to something else: a blade cuts, a rope binds. An instrument does nothing at all
until somebody picks it up.

Three to start with, and they are deliberately three *costs* rather than three sounds. The reed
flute is cane and an afternoon, made on the walk out of the ground you were standing on. The
**bamboomer** is a hand of canes bound at the grip, tuned by shortening so it only ever goes up.
The sitar is seasoned timber over a dried sky-balloon shell with a sympathetic course underneath —
a year, a maker who has ruined several, and the only one of the three that affords `trade`.

**The bamboomer is not called a boomwhacker, and the reason is trademark rather than taste.** That
is a registered name belonging to a company that has sold tuned plastic tubes since the 1990s, and
canon names objects in-world — *Reed raft*, *Salt sled*, *Fire rattle*.

It took two goes. "Cane chime" was first and was the wrong fix: safe, accurate, and saying nothing.
"Bhoomwhacker" was second and was reaching — it rhymed, but it got there by borrowing *bhoomi* for
a meaning the delta does not otherwise use, and it kept the modern "-whacker" that made the
original unusable in the first place. **Bamboomer is the material and the noise in one word**,
which is more than either of the other two instruments manages: a flute is named for what it is
made of, a sitar for its shape, and this for both at once.

**The affordance vocabulary is declared twice and both copies must be edited.** `affordances.json`
carries the word and its note; `schemas/item.schema.json` carries an enum of the same values, and
the schema is what the lint validates against. Adding `play` to the first alone fails three items
with *"'play' is not one of …"*, which is the right failure and a confusing one if you have just
written the note explaining the word. Worth folding the enum into a `$ref` at some point; until
then, two files.


**Canon exports canon's shape; the game adapts it.** The exporter emits `species/places/
knowledge/world.json` in canon's own vocabulary, and the game owns `src/content/*.ts` to
translate. The earlier direction — canon emitting the engine's `Creature`/`Flora` shape — made
canon's schema hostage to a TypeScript interface in another repo.

**A requirement means two different things, on purpose.** Climbing a rung requires what it
stands on to be *fully understood*; forming a reading of a field question requires only that
the evidence has been *observed* (rung ≥ 1). A hypothesis is built from what you have seen, not
from what you have finished. Under one uniform rule, `question_silver_water`'s moon reading —
which exists to be available early and wrong — was gated behind already being right.

**Weather is engine-side and seed-derived.** Same seed, same sky at the same hour, for every
player. `world/weather.ts` takes an hour count rather than a timestamp so it does not depend on
`game/dayNight.ts`, keeping the layering one-way.

**`full_moon` and `flood` are in canon's weather enum and are not generated.** One is a phase
of the moon, the other a state of the land. Rolling them out of a weather table would make
`question_silver_water`'s moon reading true by coincidence, which is the thing that question is
about. Either needs its own model to be gateable.

**Two clocks, two vocabularies, one explicit mapping.** `dayNight.ts` labels the sky for the
journal (`first light`, `noon`); canon enumerates `dawn | morning | afternoon | evening |
night`. `game/moment.ts` maps between them in a written-out table. `noon` folds into `afternoon`
because canon has no midday. A raw sky label passed into a condition check matches nothing and
fails silently.

**Field maps seed from their own id.** Lothal is the same Lothal for every player — a
documented island, not a roguelike.

**`saveJourney` takes `progress` optionally.** It defaults to the stored value, so the data
layer could land without editing `App.tsx` and the UI instance can adopt it whenever.

**Species calls made on my reading of the lore**, each reversible:
- *Cognitavi* treated as an avian dinosaurid, following the user's correction.
- Naraka creatures reach this realm through the Dwarka gates, which is what `crosses_at`
  records; Megalosaurus was reclassified on that basis.
- `Estemmenosuchus Executioner` moved on my reading alone — worth a second opinion.
- Asura settlement rate sits at 11.1%. That number is my calibration, not canon.

### Second round, after the game was played

Seven phases shipped and then somebody walked the map. Six things were wrong and not one was
visible to 460 tests, because a suite checks that things work rather than that they are worth
doing. These are the calls made in response.

**A field map declares its own landform.** Canon gained `relief` — `delta`, `island`, `plateau`,
`basin` — because one shaping rule cannot produce a harbour, an island and a plateau. It was
producing a dome on every map: elevation rose toward the centre, high ground classifies as hills
and forest at travel cost 2, and the average tile went from 1.15 at the rim to 1.98 in the middle.
Every map was hardest exactly where the walking happens.

Two constants in the engine's shapers are easy to get backwards and both were, at a cost of
several hours:

- *Raise the interior, never lower the rim.* They look equivalent — the difference is a constant
  and normalisation runs afterwards — but the sea threshold is a fixed fraction of the normalised
  range, so subtracting drags the world under water. Land went from 63–86% across twenty
  procedural seeds to 27–75%.
- *An easy middle means mid elevation and **low** moisture.* The only window yielding `plains`,
  the sole cheap non-coastal biome, is elevation 0.36–0.66 with moisture under 0.50. Raising
  moisture toward the middle — the intuitive way to make a delta feel like a delta — makes it more
  expensive, not less.

**Reachability is carved after placement, not shaped before it.** "The places are reachable
however far out they sit" cannot be a function of position, because placement happens later and
depends on the terrain. The engine eases the ground along the routes between placed points of
interest instead, so a valley is literally the path between two places rather than a landform one
happens to sit in. Narmada keeps cliffs in the middle because the line between the University and
the quarry is walkable through them.

**Dwarka was dried out: the sea left, not the land.** It was an island city; it is now a cold
desert around a dead harbour, with seawalls standing in dust and a market still opening on a tide
that stopped arriving. Six passes of engine tuning failed to make a wetland-dominant map walkable,
because wetland, forest and hills are all travel cost 2 and no shaping can invent cheap ground that
the palette does not contain. One lore change fixed it: travel cost went from 1.60 rising to 1.97
across the map, to a flat 1.10 falling to 1.06.

It cost five rewritten rungs across three chains and nothing else, because every discovery there
already read what water *did* rather than what it does. **When the engine keeps fighting the
content, the content may be the thing that is wrong.**

**The Dry Harbour was retired.** Four maps became three. It was a fourth variation on reading the
ground with no story in it, where the other three each carry one: Lothal the Mask Family, Dwarka
the Asura gate and the wrong-way skeleton, Narmada the University.

Nineteen entities, and checked rather than assumed to be safe — the only reference from anywhere
else in canon was Narmada listing it as a neighbour. The Glass Scar and Caravan Ground moved to
Dwarka, which is now the only map with desert in its palette, and both read better there: a seam
of fused sand pointing at a doorway things come through is a question, where the same seam in an
empty desert was a curiosity. Two rungs that dated themselves against the retired fossil channel
now date against the seawalls, which measure the same departure from the other side.

**The traveller carries a kit, not an inventory.** Bedroll, lamp, notebook and staff — fixed from
the start, never dropped, never spent. Consumables would open lamp oil, rope and dry tinder, which
is real resource pressure and also a survival game's spine; this one opens "Combat is absent by
design".

The bedroll answers a measured problem rather than a wanted feature: a full in-game day bought 23
steps of walking while the furthest tile from any shelter measured 72, so a traveller could be
three days from a roof through no fault of their own. That is not a hard choice, it is a trap. The
tile was rescaled so a day buys about eighty steps, and the bedroll covers the corners that are
still further than a day on rough ground.

Canon owns none of it and has no item concept at all — its only `artifacts` are the three story
masks. Canon says what exists in the world; the game says what the traveller brought.

**The mask thread reaches the event and never a name.** `discovery_chamber_below` gives Varuna a
sealed room under the tower, a shelf cut for the shape the stair niche also held, soot in a room
with no chimney, and mortar that dates it after the collapse. It does not give him a person, and
the last rung says so: *"I cannot say who, or when, or whether it was the same hands."*

Canon knows the answer — `event_tendua_crisis` names Nila, `event_mask_retrieval` names Asha,
iKnaya and Varna — and `discovery_mask_niche`'s own note says it *"should stay unanswered for a
long time; the diary needs entries the player cannot finish."* Rather than trust that,
`lint_story.py` now checks the rung prose of any discovery whose notes say "stay unanswered"
against canon's whole cast list. Prose is the one place nothing else looks.

**`helps` must be spoken.** A second new check refuses a discovery that names somebody in `helps`
when that person has no line requiring it. The first solarpunk chain shipped with four discoveries
naming three people and not one line acknowledging any of it — the camp's spring was turned around
and nobody mentioned it, which is exactly why none of it landed when the game was played. The
check found four more silent helps on its first run, on the other two maps.

---

### Third round, opening the lore layer (2026-08-27)

Canon is about to grow by hundreds of places across six epochs, almost none of which is meant
to ship. These are the calls that make that safe to do.

**The export boundary is a check now, not a convention.** `utils/check_export_boundary.py`
requires every folder under `database/` to be named in `BUNDLE` or in `NOT_EXPORTED`. A folder
in neither is an error, because the natural way to add a `place` type is to create the
directory and never think about the exporter again. It found one on its first run: `timeline`
had been withheld by omission rather than by decision -- the exporter's own comment claimed the
epoch table was excluded while the list did not mention it.

**Hashes, not `canon_version`.** The guard pins what the bundle hashes to, because the version
cannot do that job: `main` and `feat/flora-growth-forms` both declare `1.11.0` and produce a
different `species.json`, and it is the branch's copy that is committed in the game. A version
nobody bumps identifies nothing. Drift against the game repo is *reported and not fatal* --
canon does not own the game's working tree, and CI does not check it out.

**The three overworld coordinates are pinned in the linter.** `src/content/overworldMap.ts`
builds that whole screen out of Lothal (28, 50), Dwarka (16, 64), Narmada (52, 42) and, since
2026-09-27, the Aravali (51, 30), the topmost map by the owner's ruling: node
positions, distances, the viewBox fitted to their extent, and which way the outermost labels
lean. Moving one crashes nothing -- it silently rescales the screen, and the geometry tests in
both repositories check the arithmetic rather than the data it runs on. Canon may place new
things anywhere; these are what everything else is placed relative to. Narmada moved from
(58, 20) to (52, 42) the same day, into its own region: it had been north of the Aravali.

**An event edge must be stated from both ends.** Only `successors` is read when the timeline is
drawn, so an edge declared on the predecessor side alone exists in canon and never appears in
the picture -- right to a reader, missing to the renderer. The one asymmetry in canon leaned the
harmless way and is now symmetric.

**Epoch order comes from the table, read at runtime.** Both generators carried a private copy
keyed on `"civilization_dawn"` while every event says `"epoch_civilization_dawn"`, so every
lookup missed, fell through to the `99` default, and alphabetical-by-id was the only sort that
ever ran. Both copies had also drifted from `epochs.json` in the same direction: each named an
`age_of_vanaras` that is not declared, and neither knew about `epoch_prehistoric`. Ordering now
lives once, in `canon_epochs`, because the bug *was* two copies that had drifted apart.

**Kahn's algorithm rather than networkx.** Twelve nodes do not justify a dependency, and the
cycle detection that would be the real reason to reach for one falls out of the algorithm
anyway. networkx is installed here only transitively; `story-validation.yml` installs
`requirements.txt` and nothing else, so using it would have meant adding it there.

**Mermaid for what stays small, SVG for what scales.** Six epochs and twelve events are
Mermaid's job. Geography is not: hundreds of places make a graph nothing can lay out and nobody
can read, and no styling fixes it. The map view, when it is built, is generated SVG over the
existing 0-100 grid -- no projection maths, diffable, dependency-free. Leaflet with
`CRS.Simple` is the upgrade path if pan and zoom over an illustrated basemap is ever wanted; it
exists for exactly this non-geographic case. `folium` never did: it wants real lat/lon.

**Generated artifacts are written straight into `docs/`, and `timeline/` is gone.** This one
had a mechanism nobody had found. CI regenerated the timeline on every push, and `docs/` stayed
stale anyway, because **`jekyll-gh-pages.yml` builds and deploys `./docs` exactly as committed
with no generation step**, while `ci.yml`'s `deploy-docs` regenerates first. Both target the
same `github-pages` environment, so whichever ran last won -- and half the time that was the
stale committed copy. Regenerating into a directory whose committed contents are also published
is a race, and it had been losing. **The rest of that mechanism was found later the same day
and is recorded below: the two workflows did not merely race, they published different things,
and `ci.yml` no longer deploys at all.** One tracked location cannot drift from itself, and both
workflows now publish identical bytes in either order. `DESIGN.md`'s ruling is amended to match
rather than quietly contradicted.

**The cartography pipeline is deleted, not labelled.** `generate_map.py`, `cartography/` and
the published GeoJSON drew Jambhudweepa, the Himalayas, Saltbluff Plateau and Verdant Hollow --
a world canon does not contain. The previous entry below chose to list them as known-stale
rather than delete; that was right while a regeneration was plausible, and it is not: canon
states coordinates for three field maps on an abstract grid, and nothing correct can be
generated from that. Geography returns as canon entities first. `folium` left
`requirements.txt` with its only consumer.

---

### Fourth round, the making layer (2026-08-30)

Canon gained six entity types and 226 entities, taking it to v2.0.0: `materials`, `items`,
`processes`, `recipes`, `vehicles` and `foodways`. These are the calls behind them.

**Weapons are nouns and canon has no word for damage** (decided 2026-08-30, by the owner).
The game states combat is absent by design in four places. Canon models weapons fully --
material, maker, wielder, worth -- and `affordances.json` gives it `cut` and `deter` and no
vocabulary in which harm can be expressed. Enforced by lint rather than remembered, because
`strike`, typed in good faith six months from now, is exactly the thirteenth value a declared
vocabulary exists to catch. Changing this means editing that file and recording it here.

**Material classes are tags, borrowed from Minecraft data packs.** A recipe names `#fibre`,
not 347 species. The argument is maintenance rather than elegance: a recipe layer that
enumerates its inputs is editable for about a month, and one that asks for a class accepts a
reed canon has not written yet.

**Species did not gain a `yields` field.** The plan for this work called for one on ~60
species. Materials already name their species through `won_from`, and stating the same fact
twice is what the faction ruling forbids -- the faction owns `members` and a character does
not name one back, so the two cannot drift. The alternative considered and refused was
deriving yields from `flora.uses` and `fauna.clade`, which is the heuristic that made an owl a
ghost and three mongooses into crabs.

**`flora.uses` was left alone.** It looked like the material vocabulary in embryo and is not:
over half its values -- `shade`, `warning_marker`, `navigational_landmark` -- are not
substances and cannot be carried. It answers what people *do* with a plant. Folding it in
would have destroyed a distinction rather than declared one. It remains an undeclared
vocabulary and is a reasonable thing to declare later, on its own terms.

**Food is split across the boundary.** A dish is an `item` whose output happens to be edible,
so it ships. What a loaf *means* on the day the river comes over the bank is a `foodway`, and
does not. The plan proposed a `dishes/` type; that was wrong on this repository's own
precedent, which splits `place` from `point_of_interest` on whether a player can stand there
and `character` from `npc` on whether they speak.

**Named vessels stay `place` entities.** The Battered Ekranoplan, the Kelpfang, the
Leviathan's Rib and the Survival Train are unique and have stories. `vehicles/` holds the
repeatable kinds, and names its famous examples in `exemplars` -- one-directional, so the
vessel does not name the vehicle back.

**The bundle has a weight budget, and it is enforced.** 560 KB raw at the time (now 350 KB
gzipped -- see *The bundle is weighed as it is downloaded*), in
`check_export_boundary.py`. Vite inlines every byte into the page, which is the argument that
already keeps characters, events and 41 places out; before this it was a number somebody
noticed in a dry run and forgot. The budget was hit during this work, which is what forced the
next call.

**`canon` and `sources` are withheld from `crafting.json` only.** Provenance is for the canon
book and the retrieval service, which read `database/` directly, and nothing in the game has
ever read either. 18 KB. This is a *boundary* decision rather than a *shape* one -- the rule
that canon exports canon's own shape exists to stop canon tracking the game's data model, and
choosing which facts cross at all is what NOT_EXPORTED already does per folder. The same
argument holds for species, places and knowledge and would save more; it was not applied to
them because those feed a game with 600-odd passing tests, and that change belongs in a commit
where those are being run.

**Two gaps in the gate were found and closed while doing this.** The index check walked the
manifest, so a whole folder the manifest had never heard of was invisible -- 46 materials
passed a green lint before that check existed. And the craft closure in
`check_playability.py` is a fixpoint for the same reason the discovery walk is: a rope whose
recipe needs a loom and a loom whose recipe needs a rope both exist, both name real
ingredients, and neither can ever be first. That cycle was real in the first draft.

---

### `uses` on a plant is declared (2026-08-31)

The last free-text vocabulary in canon, and it had reached 51 distinct values across 27 plants
with 44 of them used exactly once -- `ritual`, `ritual_offering` and `ritual_wood` for one idea,
and five separate words for food. Twenty-one values now, in `database/plant_uses.json`, pinned
against the schema enum in both directions the way clades and growth forms already were.

**Not folded into `material_classes.json`, and that is the whole reason it survived the making
layer.** A material class says what you can carry away; a use says what the plant is *for*, and
more than half of these are not substances -- shade, boundary, landmark. The making layer left
`uses` alone on exactly this argument and recorded that it was reasonable to declare later on its
own terms. This is that.

Distinctions were kept where they are real, on the ruling `species.json` already carries.
`memory` stays apart from `ritual` because canon means the oracle fig literally; `psychoactive`
stays apart from `physic` because filing a dream-inducer under medicine would have canon claiming
it is a treatment. Where a declared word lost a fact -- a flood crop, a ship timber, a wound
salve -- the fact moved into the plant's `notes` rather than being dropped.

**`region_aravali` gained biomes** in the same pass, from the species canon already places there.
It was the last region with an `extent` on the atlas and no biomes, which meant nothing could be
laid out in it; `region_gedrosian_desert` had the same gap and was closed the same way. Both were
on `database/TODO.md`.

---

### Counts are ignored on purpose, and the game holds the other end (2026-08-31)

`check_playability.py` decides a recipe is reachable by asking whether its ingredient *classes*
can be obtained at all, and ignores every `count` in every recipe. Canon could not answer the
other question if it wanted to: `found_in` says which biomes hold a material, and nothing
anywhere says how much of it there is, because canon does not model a world's stock.

**It is sound only because the game's `gather` does not use a tile up.** Walking back gives the
same reeds again, so there is no quantity a patient walker cannot reach and "obtainable" and
"obtainable four times" are one question. That is two design decisions leaning on each other
across a repository boundary with nothing written down, which is how a gate starts lying: the day
gathering depletes, this closure keeps passing recipes nobody can afford and says nothing.

Both ends are now stated, and the game's end is pinned by a test rather than a comment.

**The one rule written down twice is checked rather than trusted.** `World.affords` here and
`affordsOf` in the game resolve the same `base_item` chain in two languages, because canon has to
prove a recipe performable before it exports. Both carried a "change one, change both" comment,
which is a convention. The exporter now emits canon's own resolution in `crafting.json`, and the
game asserts its answer equals it for all 66 items -- so the two fail together instead of drifting
apart. About 2 KB, and it was verified to fire by breaking the override rule on the game's side.

This does not close the duplication of `holds`, `observed` and the craft closure itself, which
remain conventions. It closes the one that is a pure function of exported data, which is the only
one a fixture can reach.

---

## Open — needs a human call

| Question | Why it is open |
|---|---|
| Where does `full_moon` belong? | It is in the `weather` enum but is not weather. Probably its own field with a lunar cycle behind it. |
| How long should a weather spell last? | Currently 3 in-game hours (~7.5 real minutes). Pure playtest question; it is the knob most likely to be wrong. |
| ~~Which region gets the *fourth* field map?~~ | **Answered: the Aravali** (2026-09-08). The Aravali Crossing, and it is the first map that is a *sequence* rather than a country — shore, water, islands, far shore. It also made the question's own premise obsolete: the Ganges Lava Sea and the Tethys Sky Routes were listed as blocked on art, and both are renderable now. What blocks the sky today is authorial, not technical. |
| Which region gets the *fifth*? | The Shattered Sea is the ready one. The Ganges Lava Sea is buildable now that `lava_field` both renders and is stamped, and would be the first map whose ground is basalt rather than the first with basalt in it. The Tethys Sky Routes need 26 species moved off `placement: lore` before a map there is anything but empty country. |

**`species` is a declared vocabulary** (decided 2026-08-29, by the owner). Twelve values in
`database/species.json`, checked by lint, the same treatment `culture` got. Characters only:
fauna and flora answer "what is this" through `clade` and `base_species`, which is a different
question. The near-identical pairs -- `asura`/`asura_tainted`, `vanara`/`vanara_spirit` -- were
deliberately **not** merged. Declaring a vocabulary is about catching the thirteenth value typed
by accident, not about flattening twelve real distinctions into eight; collapsing a pair is an
authoring decision made on the characters.

**A drawn place must name its epochs** (decided 2026-08-29). `in_era` reads silence as "present
in every era", which is right for the 346 species relying on it and wrong for a city. All sixteen
placed places were silent, so all six atlas eras drew the same map with Harappa standing among
the Vanaras. `kind` now answers the question: ground takes all six eras, something people raised
begins when they raised it, and where canon dates a place canon wins over the rule of thumb. The
check asks only of a place actually drawn -- 22 places canon has not located may stay undated.

**The memory map is sliced per era, and a character may act outside their own** (decided
2026-08-29). It draws characters, the events of that era they were present at, and the factions
and cultures holding them; grouping is by faction where there is one and culture otherwise,
because Mermaid subgraphs cannot overlap and a person has both.

Two things came out of building it. **Membership is one-directional on purpose**: the faction
owns `members` and a character does not name one back, so the two cannot drift -- unlike the
event edges, which have no natural owner and therefore are mirrored. The plan had called the
missing reverse field a blocker; it is not one.

And **`epoch` on a character is when they first appear, not the only era they may act in.**
Filtering the map by dating alone drew the Post-Cataclysm as empty, while the Survival Train
happens there and its three participants are dated to the Current era and the Migrations. Varuna
walking into the era after the Shattering is the game's whole premise. A character is in an era
if canon dates them to it *or* they are present at something in it.

**The Prehistoric era gets no map** (decided 2026-08-29, by the owner: *"way too old"*).
`dump/Partial_map.png` shows a living Harappa and a standing university -- it is a picture of the
Civilization Dawn world, and the 0-100 grid traced off it describes that arrangement. The Age of
Vanaras predates every landmark the map is built from, so placing anything on it would claim a
geography canon does not have. The census still lists what the era holds; only the picture is
withheld. This is a stronger state than the Post-Cataclysm's, which still draws its points
because the three field-map anchors genuinely are cataclysm-shaped -- that era has lost its
coastline, not its arrangement.

**Guyuk is two lives** (decided 2026-08-29, by the owner). One character was a participant in
events four epochs apart: a teenage Tushara nomad in the Migrations, and a passenger on the
Survival Train after the Shattering. `character_guyuk` keeps the Migrations and Civilization
Dawn, and `character_guyuk_reborn` -- Guyuk the Seed-Gleaner -- carries the same seed-mind into
the Post-Cataclysm, linked by a new `reincarnation_of` field.

Deliberately **not** a key under `relations`, which is kinship. A rebirth is not a relative: the
Seed-Gleaner is not descended from the Storm-Bone Khan, she is her.

The document proposing this stated two reasons that are not true, and they are worth recording so
they are not re-derived. It said the overlap "fails the project's story-pathway and playability
compilers" -- `check_playability.py` passed before the change and after it. And it said it had
removed a forbidden `event_the_great_shattering` from the timeline; that event has never existed
in canon. The change is worth making on story grounds, which is the reason that survives: canon
should say whether it means one long life or two.

Only one event actually changed. The document also proposed re-creating three events canon
already holds -- one of them a duplicate of `event_naraka_portal` an article apart -- and two new
ids, `character_varuna_guardian` and `character_mitra_guardian`, for the Varuna and Mitra canon
already has. Varuna is the game's player character. That is the "Professor Onko" duplication a
second time.

**The Ammonite Man is a character** (decided 2026-08-29). He was `mythology_ammonite_man` and was
named as a participant in four events, which is not something a domain-and-aspect record does.
Moved to `character_ammonite_man`, six files repointed. This is the second time -- Owlman was the
first -- so the gate now refuses any event naming a `mythology_` id among its participants.

Credit where it is due: an outside reader (Gemini) spotted this. Its other two claims were wrong.
It reported both `event_fang_vs_scale_wars` and `event_asura_gondwana_intervention` as using
`myth_owlman`; both already used `character_owlman`, and the string `myth_` appears nowhere in
`database/`. And it asserted that the `mythology/` folder maps to a `myth_` prefix, citing
`myth_bhuta_kana_origin` as the correct form -- the mapping is `mythology_`, and that citation is
precisely the draft error corrected when the Jambenson book was ingested. It appears to have been
reading the drafts in `dump/` as though they were canon. The right conclusion for the wrong
reason is still worth acting on, but the reasoning did not survive checking.

**The Mask of Varkesh happens after Kavik dies** (decided 2026-08-29, by the owner). It was
ingested into Deep Antiquity off the draft, following the Shadow Pact. It belongs in Civilization
Dawn after `event_exile_of_shaashak`, which is what its own text was already saying: the
expedition reads the relic out of Kavik's stone tablets, and Shaashak only has those once he is
assassinated and she is exiled. The draft dated it and canon's own chronology disagreed; canon
was right.

**Kunti and Jambanson** (decided 2026-08-29). The conflict is real and is stated once, in
`dump/daedrasura-and-kunti-lore.md`: Shukradeva and Daedrasura weaponise her against the
Seedbearer to unpick his memory-seed work. It was captured as prose in her `notes`, which cannot
draw an edge, so she rendered orphaned. Now `event_kunti_against_jambanson`, running into the
Moon-Seed planting.

Worth recording: that document cites "The Mythic Legacy and Ritual Order of Jambenson" as a
source for her, and that book contains no mention of Kunti. Hers is a single-document character.

**Arin and Mira were never written into anything** (fixed 2026-08-29). Khadi's two daughters
carried kinship and a faction seat and appeared in no event, so the memory map drew them isolated.
They are in three of canon's events by its own prose: Arin clashes with Mehme in the market square
and Mira answers with prophecy, Arin questions Mehme's right to lead, Mira sails on the mask
expedition and stands at the tower summit holding the Mask of Tethys. Added to `event_stone_pact`,
`event_tendua_crisis` and `event_mask_retrieval`. Nila was missing from the Stone Pact for the same
reason and went in with them.

**Mira and Meera were already distinct** (checked 2026-08-29). Mira Starchild is Kia, Civilization
Dawn, Khadi's daughter; Meera of the Aravalis is Jharwa, the Migrations, sole survivor of the
massacre. They share no event, no culture and no epoch, and the document asking for the separation
proposed an Aravali event whose id was new and whose title, epoch and seven-person cast --
Vara-Ma, Orek and Thren included -- are what `event_aravali_massacre` already holds. Nothing to
separate; it was separate.

**The ekranoplan is canon, and has no crew** (added 2026-08-29). A rusted ground-effect craft
bought off delta salvagers at Vanga, flown at the Antarctic Ice Wall with a Vengi langur in the
cargo hold that finds the emergency fuel shut-off. Current era, between the Gondwana teleportation
and the Survival Train.

It is the **first event in canon with nobody in its cast**, and deliberately so: its source says a
nameless crew, and inventing three names to make a graph tidier is the wrong trade. It draws in the
timeline and not in the memory map, which is the honest outcome. The craft itself is
`place_ekranoplan`, `kind: vessel` -- the kind canon already keeps for the Kelpfang and the
Survival Train, somewhere that moves and is lived in.

**A place can inherit its position** (decided 2026-08-30). Canon names far more places than it
has ever surveyed: seventeen were named by events and drawn on no map, because only what was
legible on `Partial_map.png` ever got coordinates and everything authored since had none. Each
era's chapter mentioned ground its own map did not show.

`within` names what contains a place and the atlas resolves a position from the parent --
coordinates, or the middle of an outline -- **drawn hollow rather than filled**, so the map never
claims a precision canon does not have. One hop only: a chain would let an unplaced place borrow
from another unplaced place and land somewhere nobody chose.

Thirteen were given a parent canon actually supports. Five were not, and stay unplaced on purpose
-- `place_ancient_courts`, `place_gondwana`, `place_grassland_sanctuary`,
`place_ironfang_mountains` and `place_island_of_lund`. Guessing a container for those is
authoring geography, which is not the tooling's to do.

Switching inheritance on immediately reproduced the bug that produced the epochs rule: the Narmada
University Library appeared in Deep Antiquity, because `within` makes a place drawn and an undated
drawn place is in every era. The check now counts `within`, and reaches settlements as well as
places.

**Varuna is one being in two vessels** (decided 2026-08-30). Incorporating the Chess of Fate needed
the god to act, and `character_varuna` is species `deity_in_mortal_shell` -- "the ancient god of the
waters, bound during Epoch 5 to a mortal human frame". The captain *is* Varuṇa. So
`character_varuna_of_the_deep` holds the Prehistoric god and Captain Varuna carries
`reincarnation_of` back to him, exactly as Guyuk does.

`mythology_varuna` stays where it is. A mythology entity is the story told about someone, which is
what that folder is for; what it cannot be is a participant, and the gate refuses that now. The
myth points at the character instead.

**And so is Mitra** (2026-08-30). Giving Varuna a deity left Mitra half-modelled: also
`deity_in_mortal_shell`, also dated to the era the game is played in, and with no deity to be the
shell of. His own notes already called him "Varuna's divine partner". `character_mitra_of_the_oath`
holds that half -- Varuṇa keeps Ṛta by cold water and pressure, Mitra keeps it by agreement, which
is the same job done the opposite way.

The field's name is now doing two jobs and the schema says so. Guyuk the Seed-Gleaner is genuinely
reborn; Varuna and Mitra are **bound**, which is not the same thing. `deity_in_mortal_shell` is the
species that says a god is wearing a frame, and `reincarnation_of` is what says which god. Two of
the three uses are bindings, so reading the field name too literally would mislead.

**The explorer culture** (decided 2026-08-30, by the owner). Varuna, Rathak, Ruvan, Mitra and both
Guyuks. It is the one culture in canon that is not a people: every other entry names a lineage you
are born into, and this one names a way of moving through the world, which is why the same word
fits a Tushara nomad girl, a whale-blimp commander and a god in a mortal frame. Six holders across
four eras, the largest culture after `harappan`.

`narmada_survivor` was dropped -- invented for exactly one character who no longer holds it.
`tushara` and `trader` are kept with zero holders and a note each: they are real peoples named
across the prose, and a declaration is not a headcount.

**The front doors are checked, not remembered** (2026-08-30). `README.md` said v1.6.0 and 504
entities while the manifest said v1.26.0 and 588; `CLAUDE.md` said v1.13.0 and 517. Both are the
first thing a person or a model reads about this repository, and both had been wrong for weeks.
Nothing updates a number written in prose, and nobody notices a stale one because it looks like a
fact. The linter compares both against `index.json` now.

---

## Handover — the state at the end of the memory-map programme

Written 2026-08-30, closing the second programme. The first was *Drawing the Era Atlas*; this one
was *The Snippet Pipeline*.

**What exists.** Canon is 588 entities across 16 folders at v1.26.0. The book has four generated
views -- the timeline, the event graph, the atlas and the memory map -- each built from canon,
each sliced per era, each regenerated by a command in `CLAUDE.md` and by CI. `lint_story.py`
carries 38 checks; `check_playability.py` simulates a real playthrough; `check_export_boundary.py`
pins the game's bundle by hash.

**How a chapter gets in.** Put the document in `dump/` and run `ingest_draft.py` on that one file.
Nothing walks `dump/` on its own -- it is git-ignored and old documents are never reprocessed. The
checker catches nine error classes, and the drafts have produced every one of them repeatedly:
invented epoch ids, `myth_` for `mythology_`, a `status` outside the enum, undeclared cultures and
species, references to nothing, id collisions, duplicate event titles an article apart, honorific
duplicates of an existing person, and a `mythology_` id named as a participant.

**The habit that produced most of the value.** Five modelling errors this programme were invisible
in the JSON, passed lint and passed playability, and were found by looking at a drawing: six
identical era maps, an empty Post-Cataclysm, Guyuk standing in three eras, Manjalaya alone in a
pact her own summary says she was summoned into, and Khadi's daughters in no event at all. Each
became a lint rule. **Generate the view, look at it, then write the check** is the loop that
works here.

**What a next iteration should know.**

- *The drafts are confidently wrong about this repository.* Several arrived citing rules that do
  not exist -- that `mythology/` maps to a `myth_` prefix, that a chronological overlap fails the
  playability compiler, that a forbidden event needed removing which had never been authored.
  Three separate documents stated they were "schema-compliant with all cross-references
  resolving" and none was. Check the claim, never the assertion.
- *Prefer enriching to overwriting.* Four characters would have been replaced by partial redrafts
  that dropped canon fields. `ingest_draft.py` reports a collision; the right answer is usually to
  take the new prose into `notes` and keep everything else.
- *A place needs a position or a parent.* `within` exists so a chapter can name ground without
  inventing coordinates for it.
- *The game is a separate repository and a separate branch.* Never hand-edit its `data/canon/`.
  Re-export, then prove the per-biome pools are unchanged before trusting it -- array order is the
  seed contract, and the proof is cheap.

**What is deliberately unfinished** is in `database/TODO.md`: five unplaceable places, five
characters present at nothing, one castless event, and four events with no causal edge. None is a
defect. Each needs a ruling rather than a commit.

---

## Resolved

**The four geography and era rulings** (decided 2026-08-27). `y` increases southward, so the
screen convention wins and no renderer needs a flip; a named-but-unwalkable location is a new
`place` type rather than a stretched `settlement`; an entity with no epoch exists in *every*
era, because that is what fauna already meant; and a place states identity once with per-epoch
`states` only where it genuinely transforms. All four are written up in `DESIGN.md` as binding
rulings, with the reasoning and what each one rejected.

They were taken before a single place was entered. Every one of them is cheap now and expensive
after a hundred files exist, and the y-axis in particular cannot be revisited at all: the three
pinned field-map coordinates are load-bearing in the shipped game, so the convention had to be
fitted to them.

**Early eras get no map, and the atlas says so** (decided 2026-08-27). Five of six eras
render a timeline, an event graph and a census, and no map at all. The three field maps are the
only coordinates canon holds and their layout describes the world after the Collapse.

The argument that settled it was not about the grid. **The Cataclysm has not been worded yet** —
`epoch_post_cataclysm` is a single paragraph marked `status: authoring`, and no event sits in it.
Authoring pre-cataclysm coordinates would mean inventing the shape of the catastrophe in order to
place cities relative to it, and shipping nineteen positions that the fiction had never claimed.

Cheap to reverse, precisely because nothing has been entered against it — which is the opposite of
the y-axis ruling, and the reason this one could wait where that one could not.

**The Dragon's Spine episode is kept, and marked** (decided 2026-08-27). Four entities across
four folders — `event_dragon_spine`, `character_honan`, `mythology_gorvaxx`,
`place_ironfang_mountains` — were written to exercise the tooling rather than to tell the story.
They were very nearly deleted and are kept instead, because that spread is a genuinely useful
thing to test against: an orphan event, the only mythology tied to one, a character in an epoch
with almost nothing else in it, and a place derived from a bare location string.

Kept means marked. `sample: true` sits on the entity where a reader will see it, the linter
enforces that nothing outside the episode references it, and every generated view labels it. The
epoch note for Deep Antiquity, which used to narrate the forging in prose, no longer does — so
the whole thing still comes out with a four-file delete on the day it stops being useful.

The alternative was a `notes` convention, which nothing enforces. A fixture nobody can distinguish
from canon is how a test becomes load-bearing by accident.

**One workflow publishes the book, and it builds it** (decided 2026-08-27). `ci.yml` no longer
deploys Pages. It and `jekyll-gh-pages.yml` had been racing for the same `github-pages`
environment while publishing *different things*: the Jekyll workflow runs a real build over
`docs/`, and `ci.yml` called `upload-pages-artifact` on the directory with no build at all,
serving raw markdown and ignoring `_config.yml`, the nav and `_includes/`.

So the live site was a built site or a folder of `.md` files depending on which job finished
last. That is the deeper half of why the published book stayed stale while CI regenerated it on
every push — the earlier finding was that the stale copy sometimes won, and this is why it could
win at all.

**And Mermaid renders on the site now.** `docs/_includes/head-custom.html` loads it, which is the
hook `pages-themes/minimal` provides for exactly this. Five diagrams across the timeline and the
atlas had been publishing as source. It degrades to that same source if the CDN is unreachable,
which is the failure mode worth having.

It took two goes, and the first failure is the instructive one. The include targeted
`div.language-mermaid`, on the assumption that kramdown wraps a fence the way Rouge does — and
Rouge has no mermaid lexer, so kramdown falls through to a bare `<pre><code class="language-...">`
and emits no wrapper at all. The selector matched nothing, the diagrams kept publishing as code
blocks, and **from inside the repository that is indistinguishable from success**: the file is
there, the workflow is green, the page returns 200. Only fetching the built page and counting the
elements shows it. Both shapes are handled now, and the lesson is the one this project keeps
relearning — a check that cannot fail is not a check, and neither is a fix nobody looked at.

**The Great Shattering stays a mystery** (decided 2026-08-27). No `event_the_great_shattering`,
now or later. Canon keeps the consequences and withholds the account: the player works it out by
playing, dripped through `discoveries`, which is the mechanic the whole game is built on.

This reverses the recommendation that had been standing here. Writing the Shattering was being
called the keystone — the one authoring job that would unblock maps for five eras. It would also
have spent the central mystery of the era the game is set in, to gain a map. The trade is bad and
the withholding is the point.

It also settles the atlas ruling properly. Early eras get no map, and the reason is no longer
"nobody has written the *before* yet" — it is that the *before* is part of what the player is
meant to piece together. Nothing is pending; the page says so.

**The landmark loop stays** (decided 2026-08-13). The compass bearing to a great banyan and the
arrival page it ends in predate points of interest, and there are now two notions of arriving
somewhere. Retiring the older one was offered three times and declined: it is the shape the
original game had, it still works, and every one of its tests passes. Do not remove it as
tidying — it goes only if a design reason appears, not a consistency one.

**How much a field map costs, measured rather than guessed.** Across the four authored so far:
six points of interest each, six to nine discoveries running 31–50 rungs, one to three
questions, two or three people, and **1,450–2,200 words of prose** — about 1,700 on average,
plus roughly twenty JSON entities and their wiring.

The typing is not the constraint. Each map needs a *thesis* that is not a repeat of another's:
Lothal teaches looking, Narmada shows a record that begins at the wound, Dwarka is where the
locals are right, the Dry Harbour is out of date rather than mysterious. Finding five more of
those is the real work.

**And nine maps is not currently reachable.** Of the seven regions:

| Region | State |
|---|---|
| Saraswati Delta | two maps — Lothal, Dwarka |
| Narmada Plateau, Gedrosian Desert | one map each |
| Shattered Sea | **buildable** — `sea` and `forest` both render |
| Aravali | **built** — The Aravali Crossing, the fourth field map |
| Ganges Lava Sea | **buildable** — `lava_field` renders *and* is stamped; see below |
| Tethys Sky Routes | **buildable** — the sky biomes render and the Aravali stamps them. What still blocks it is authorial: 26 of the 42 sky species are `placement: lore` on purpose, so a map there would be country with almost nothing living in it |

The ceiling is now nine, not seven, and no map on the list would look wrong. What limits the last
two is authored content rather than art.

**Ladders are as long as they need to be** (decided 2026-08-12). An earlier note treated seven
rungs as a target and 3-of-18 as a shortfall. It is not one: a rung is one rewrite of a diary
entry, and a discovery gets as many as the understanding actually takes. The observed spread is
3–7, clustered at 4–5, and that is the shape, not a gap. Read the height from `lastRung()` and
never assume a fixed ladder.

**`climate` belongs to canon** (decided 2026-08-12). Weights live on the field map over the
four weathers the world actually produces; the schema refuses `flood` and `full_moon`. The
delta keeps the engine's old assumption, the plateau is mistier because the scarp holds cloud.
The engine's `DELTA_CLIMATE` is now only a fallback for a map that forgot to say.

**`lava_field` was declared and unused, and 40 species were mis-filed because of it.** The
Ganges Lava Sea is active volcanic rift cooling into jagged black basalt plains, and its fauna
are armoured, heat-resistant and often fused with volcanic minerals. The region now names
`lava_field`, and the 36 species that were filed under `mountains` name it too — kept alongside
`mountains` rather than replacing it, because `lava_field` was **not renderable yet**, and a
species with no renderable biome becomes `lore` and stops being placed at all.

**Closed, and it took three steps rather than the one this entry expected** (2026-09-08). The
entry assumed a tile texture was the whole of it. It was the first third.

1. *The tile shipped* — and nothing appeared. A tile makes a biome drawable; it does not put any of
   it on a map.
2. *The game had no stamp for it.* The engine's classifier only emits eight terrain biomes, and
   `lava_field` is not one: it is a **place**, stamped onto finished ground afterwards, the way the
   snow drifts and the floating islands are. Nobody had written that stamp, so Dwarka generated
   **zero tiles of basalt on every seed** while four points of interest quietly took their
   second-choice terrain — including both Asura gates, which canon puts *on* the rock.
3. *The pairing was undone, and the undoing found the real damage.* All 31 species carrying
   `lava_field` carried the identical pair `lava_field, mountains` — no variation at all, which is
   the signature of `import_bestiary.py` rather than of anybody's judgement. It had swept up eight
   polar species along with two dozen genuinely volcanic ones, and the first evening the ground
   existed the game offered a **glacial ribbon-seal on warm basalt in a cold desert**.

The rule this leaves, and it is the general one: **a biome nothing draws hides its own data
errors.** Canon can be internally consistent, pass every gate, and still be wrong in a way only
rendering reveals. `lint_story.py` now refuses a species whose name states one climate while its
biome list states another — thin evidence, deliberately, because these imported entries have no
descriptions to read.

**`world.json` is no longer exported.** 46 KB of characters, events, settlements, factions,
artifacts, mythology and the epoch table that nothing imported. Vite inlines the bundle into
the page, so it was weight on every load. It returns when something reads it; a test asserts
the shipped set is exactly three files.

**The duplicated requirement semantics are accepted.** `holds` and `observed` exist in both
`src/journey.ts` and `utils/check_playability.py`. **Revisit only if a third consumer of these
rules appears** — at that point generating one from the other, or moving the check into the
game repo, starts to pay for itself. Until then the cost is two files to keep in step, and the
comment at the top of `check_playability.py` names the other one.

**`utils/check_playability.py` checked reachability, not order** — it asked "is this
requirement obtainable somewhere?", which passes a cycle: A's last rung needs B, B's last rung
needs A, both obtainable, neither ever first. That shipped, and the game's finishability test
caught it instead. Rewritten as a simulation that starts from nothing and does whatever
becomes possible until nothing more does; the two bogus rung-count constants are gone and the
summary now counts what actually finished. It is a CI gate in `story-validation.yml`, and it
duplicates two rules from the game's `src/journey.ts` — a real cost, accepted so canon can be
checked before export. Change the semantics in one, change them in both.

**Entering a gated sub-location** is now `canEnter` / `blockedFrom` in `src/journey.ts`.

## The retrieval service deploys itself

**Canon changes now rebuild and ship the index** (`.github/workflows/deploy-canon-service.yml`,
2026-08-13). It had drifted twice: the live service answered from a 420-chunk index for two
whole field maps while `/health` reported `ok: true` throughout — the index it had was healthy,
it was simply old, and nothing anywhere compared it to canon.

Three things about it that are easy to get wrong:

- **Production is a file upload from `dist-vercel/`, not a git build.** Vercel's own *Redeploy*
  button re-ships the stored snapshot, so it picks up changed environment variables and never
  picks up a new index. That is why the workflow runs the CLI.
- **The bundle carries no `.vercel` link**, so the project is named by `VERCEL_ORG_ID` and
  `VERCEL_PROJECT_ID` in the environment. Those are identifiers, not credentials; only
  `VERCEL_TOKEN` is secret.
- **The ONNX embedder is warmed before building.** chromadb hardcodes its model cache to the
  home directory and downloads 86MB on first use, which fails on a serverless filesystem — so
  the extracted model travels inside the bundle, and `build_deploy.py` refuses to run without
  a warm cache rather than shipping one that will 500 on its first request.

The last step asks the live `/health` whether its index covers canon, because a green deploy
with a stale index is precisely the failure this exists to prevent.

## Kept deliberately, not maintained

**The Hugging Face model `lordlebu/4000BCSaraswaty` is stock GPT-2 and nothing uses it**
(decided 2026-08-13: leave it, document it). It has not been updated in a year because the
approach was abandoned, not neglected — a 124M base model with no instruction tuning cannot
write to a brief, which is why the service moved to retrieval plus an instruction-tuned model
chosen by `CANON_LLM`.

Three things follow, and all three are easy to trip over:

- `model/README.md` is the card HF displays, and it used to claim "a custom causal language
  model for SouthOfTethys worldbuilding". It now says what the weights actually are. Editing
  anything under `model/` triggers `push-hf-model.yml`, so that correction reaches HF on merge.
- `vidur_portal/snippet_processor.py` has a path bug: `LOCAL_CONFIG` resolves *two* levels
  above the repo, so the local copy is never found and it downloads from the Hub instead. It
  does not matter today — the Hub copy is GPT-2 and the exception fallback is also `gpt2`, so
  every path ends at the same model — but it will mislead whoever reads it next.
- The GitHub Actions secret `HF_TOKEN` is a **write** token whose only consumer is that
  workflow. Nothing else needs write access; the service uses a separate inference-scoped token.

If the HF presence is ever worth something, publishing canon as a **dataset** is the version
with value in it — `dataset_card.md` and `dataset_infos.json` already exist unused.

## Deferred work

**The published map and timeline were stale placeholders — settled 2026-08-27.** The timeline
was regenerated and the map deleted; see the third round above. The judgement recorded here at
the time — list them as known-stale rather than delete, because a reader who follows a link to
fiction that contradicts canon is worse off than one told the artifact is not rebuilt yet — is
what eventually argued for deleting the map outright, once it was clear no regeneration could
replace it.

The estimate that the timeline was "a regeneration" was right about the data and wrong about
the cause. The generator had been producing correct canon on every push for months; a second
deploy workflow was publishing the committed copy over it.

**`origin/feature/canon-cleanup-and-design`** — 13 commits, unmerged, predates this work.

**`world.json` is exported and imported by nothing** — 46 KB of characters, events,
settlements and factions shipped into the browser bundle for later phases. Correct for now,
but it is dead weight rather than something quietly in use, and `test/adapterCoverage.test.ts`
records that deliberately.

**`unlocks` on a vocabulary word is decorative.** `word_kia_uvai` claims it unlocks
`discovery_silver_water`, but that ladder's rung actually requires `word_kia_thal`. Nothing
enforces `unlocks`, so it drifts freely. Wire it to something or drop it.

---

## The ground that gives — settled 2026-09-05

**A material may only be gathered where something it is won from lives.** Enforced by
`lint_story.py`, and it found twenty-five materials that disagreed with their own sources.
The worst was `material_ammonite_shell`: gathered in `coast` and `sea`, won from two ammonites
that live in `lava_field` and `mountains`. **Not one biome in common** — so the shell could be
picked up in every biome the animal cannot survive in, and in none of the ones it can.

Nothing reported this for as long as it existed, because each file is internally consistent and
the contradiction only lives *between* them. That is the whole argument for the rule: a check
that reads two entities together is the only thing that could ever have seen it.

**A subset check rather than equality, and the asymmetry is the rule.** A material naming fewer
biomes than its sources reach is under-supplied and harmless — the species is there, you simply
cannot take that from it here. A material naming a biome none of its sources reach is the bug.
Requiring equality would have forced fourteen edits that fix nothing.

Three materials are listed in the linter as travelling without their source: leviathan bone and
oyster shell wash up on a coast, and salt crusts a pan the saltbush never grew in. Each says so
in its own `notes`. **They are exceptions by id rather than by rule**, because the moment this
becomes a pattern somebody will use it to mean "and also anywhere convenient".

**The ammonite was settled as a fossil**, in the mountains where canon puts the animal, rather
than as a shell on a beach. It is the first honest case of `renews: never` and it decided the
pattern for the other twenty-four: **where a material and its species disagree, the species is
the authority.** A species entity says where a living thing can be; a material's `found_in` was
in most cases a guess written next to it.

**The beedu was a river fish.** `material_river_fish` named `fauna_beedu` alongside the
estuary archer-fish — and the beedu is a desert manta ray that glides over dunes on gas-filled
bladders. It was caught in weirs because two ids sat in one list. It now has
`material_beedu_bladder_oil`, which is what canon's own description of the animal was already
describing, and `material_river_fish` names the two ordinary river fish it always meant. The
sacred stepwell koi stays out of the weir.

**`renews` says whether a material comes back; it does not say how fast.** New field, new
vocabulary in `database/renewal_rates.json`, pinned against the schema in both directions like
`material_classes.json` before it. Canon says salt-crust returns faster than sandalwood and
never says in how many days, because **the length of a day is a question about play**. The game
turns `seasonal` into a number and owns that number.

The alternative was letting the game infer renewal from `rarity`, which answers a different
question: a leviathan is rare because few of them exist, and a quarried block of basalt is not
rare at all and is still gone once it is cut.

**This does not yet unblock depletion.** `check_playability.py` still ignores every `count`,
which is sound only while the game's tiles are inexhaustible. Teaching that closure to count is
the next phase and must land before the game depletes anything.

---

## Nothing runs out — settled 2026-09-05

**The plan for this was wrong, and measuring first is what caught it.** It said "teach the
closure to count": multiply out every recipe's `count` and prove the world holds enough. That
check would have been almost entirely noise and would have missed the fault that actually
reaches a player.

Depletion breaks the count-blind bargain in `make()` only *partly*. A material that regenerates
is still inexhaustible to a patient walker — waiting is not running out — so `fast`, `seasonal`
and `slow` keep the old bargain exactly as written. **Only `renews: never` can strand anybody**,
and that is 11 materials, 7 of which a recipe wants.

Measured against what the maps hold, every margin is comfortable — 350 flint on Lothal against a
knife needing 2 — with one exception that is not a counting problem at all: **Dwarka holds
exactly one shilajit.** A single point of failure, not a shortfall. So the check that earns its
place asks *can a player be locked out*, not *does the world hold enough*.

**Canon cannot count stock and does not try.** `found_in` says which biomes hold a material and
nothing says how much, because stock depends on a seed canon has never seen. What canon can see
without simulating anything is the *shape* of a lock-out: a material that never renews, that a
recipe needs, that a map offers in only one of its biomes, and that nothing can make more of.

**The fourth clause is the one that matters, and reading the recipes is what found it.**
`recipe_smelt_copper` takes 2 native copper and returns 3 — smelting *makes* copper rather than
spending it. A check that counted ingredients and ignored outputs would have reported copper as
the worst case on two maps. Sabotaging the recipe to break even makes it appear immediately,
which is how that clause is verified.

Reported rather than enforced, and deliberately: seven materials are concentrated in one kind of
ground today — shilajit, tin ore and basalt in hills, ammonite and the glasses in mountains — and
that is a design choice while tiles are inexhaustible. It becomes a fault the day a node can be
emptied. When phase 4 lands, this list and the no-depletion pin in the game's
`test/makingMatters.test.ts` have to be read together.

Worth knowing before more maps are authored: **the whole `stone` and `glass` classes are
`never`**, and stone is what knives, adzes and querns are made of.

---

## Hands at work — settled 2026-09-07

**Canon does not gain `taken_by` or `wariness`. The game derives both, and canon takes them only
once the exceptions are known.**

The game now puts a gesture between deciding to take something and having it: you stoop over a
plant, stalk an animal, or work the ground. Two fields were proposed for canon to carry that —
`taken_by` on materials, naming how a thing comes away, and `wariness` on fauna, saying how hard
an animal is to approach. Both were declined for now, deliberately, and this records why so the
question is not reopened from scratch.

**The split is not in doubt; the timing is.** Both would be legitimate canon: how a material is
taken and how wary an animal is are facts about the world, not about play — the same test that
puts `renews` here and `DAYS_TO_RETURN` in the game. Difficulty numbers were rejected outright on
that test and are not revisited by this entry.

**Why derive first.** The game already answers both questions from fields canon holds:

- the gesture falls out of `won_from` alone — a material with a plant source is stooped over, an
  animal source is stalked, and no source at all is worked out of the ground. Measured across the
  62 materials that is 34 / 13 / 15, with no awkward remainder;
- wariness stands in as `rarity` plus what `routine.ts` already says the animal is *doing* at this
  hour, which is a better answer than a static field would give — a feeding animal and a hunting
  one differ, and one number per species cannot say that.

Authoring a field before the derivation has been played is how a schema acquires a column that
nobody can fill honestly. Canon has paid for that once already: `source_index` was allowed to be
absent, absent meant "sorts last", and twenty-five new plants silently moved what grew on saved
ground. A field authored on a guess is the same shape of debt.

**What would promote them.** The derivation is wrong somewhere, and the exceptions are the
specification. When a material's gesture has to be special-cased in `gestures.ts`, or a species
needs a wariness the routine cannot express, that case is the evidence — and a field authored
from a list of real exceptions says something true, where one authored from a guess says whatever
seemed reasonable on the day.

`src/content/gestures.ts` states the same reasoning at the point it derives, so somebody changing
that code meets the decision without coming here first. `routine.ts` already derives a species'
rhythm the same way and for the same stated reason, which is the precedent this follows.

## A failed stalk still gives — settled 2026-09-07

**The plan for the activity layer contradicted itself, and the floor won.**

Its phase one said of stalking: *"Fail and it leaves — the node is untouched, not emptied."* Three
paragraphs earlier the same plan said a minigame varies *"how much and how well, never whether"*.
Both cannot hold. The second is the older ruling, it is carried in `tiers.ts`, and
`test/nodes.test.ts` fails by name if it is reversed — so the code implements the floor and a
clumsy stalk still hands over what the tile promised.

**Why the floor rather than the flight.** Gathering is the only way a material enters a satchel, so
a failure roll does not sit in front of one gesture — it sits in front of every recipe downstream
of it, and stacks multiplicatively with depletion. A cozy game varies how much, not whether.

**The stalk already has a real refusal that costs nothing extra.** `routine.ts` decides whether the
animal is even present: resting or sheltering means you find sign rather than the animal, the row
is blocked, and the journal names a better hour to come back. That is the "you did not get it"
experience, and it is *teachable* — a hidden die on the attempt is not, because a player cannot
practise against it.

So the fail state lives in **when you go**, not in whether the dice liked you. That is the same
shape as the rest of this game: the wrong hour is a thing you can learn, and learning is the
mechanic.

This is recorded because the plan was approved with both sentences in it, and the conflict was
resolved in a commit rather than out loud. Anyone reading that plan against the code will find the
difference and should find this rather than assume an oversight.

## Animals that move — settled 2026-09-22

Four quests wanted an animal you can walk up to, and canon had never had one: a creature was a
property of a tile, true of every matching tile at once and true of it for ever. Four calls came
out of building it, and each overturned or narrowed something.

**`milk` is a twenty-first material class.** `flesh` is "meat, fish and eggs" and every one of
those ends an animal; `oil` is pressed seed and rendered fat, which is a thing done to a body. A
milking leaves the animal standing and lets you come back tomorrow. That distinction is what a game
without combat is built on, so it is a class rather than a stretched `oil` — and the class
vocabulary is mirrored in `material.schema.json` and `recipe.schema.json`'s tag enum, both of which
the lint checks.

**Vasuki sheds; a viper is milked.** The 2024 Kutch madtsoiid has no venom apparatus, so asking it
for venom was the one part of the ask the fiction would visibly strain against. Split across two
animals instead: the shed skin is *found* rather than taken, which sidesteps doing anything to a
living animal, and the venom comes off the desert vipers canon already had. The `poison` class then
settles what venom is for and settles it narrowly — nothing can be made of a poison but medicine,
because `affordances.json` has no word for harm — so the antivenin is the sanctioned use and a
weapon is structurally unsayable.

**The pet market is not a pet market.** The ask was to capture a frilled shringasaurus and sell it.
"Catch" and "capture" are the two verbs this game removed, and `collection.ts` is deliberately not
progression — a market that pays for captured animals points the one system built to be free of
consequence at a reward. So `question_kept_animal` asks whether the animal *can* be kept and
resolves that it cannot: the frill is full of vessels and is how it sheds heat, so a pen against a
wall cooks it slowly. The Tide Market's ledger carries the same entry four times in nine years,
always a juvenile, never a sale or a grown animal. A player who arrives meaning to sell one leaves
having worked out that the trade cannot work. **No currency was invented and no barter counter was
built** — the quest stopped needing one.

**`maru` is a declared culture.** It was already a language with a word list and a herder, and a
recipe needed to say whose knowledge it is. `harappan` would have been a lie about a people three
hundred miles downriver.

### What the gates could not see

`check_playability.py` asks whether a material is obtainable *somewhere* — whether a species that
yields it shares a biome with a map. Three materials passed that and were unobtainable in practice,
because the game picks a tile's creature by rendezvous hash **weighted by rarity** and then rolls
again on the material's own rarity, and the two multiply. Measured over twelve seeds: shed
snakeskin and viper venom on **zero** tiles.

Three separate causes, none of them a typo: a `mythic` animal yielding a `rare` material; a biome
(`plains`) that the wrong map grows most of, which put a Narmada giraffid on 45 Dwarka tiles; and
Dwarka growing **20 desert tiles out of 4096** while every venomous snake in canon is desert-only,
which no rarity setting could fix and which widened `won_from` to all four vipers.

The game side now carries a guard with a floor measured rather than picked. This is written down
because the gate is not wrong — it answers the question it asks — and the next person to author a
material won from an animal should know that question is narrower than it sounds.

## A dugout at Lothal — settled 2026-09-23

Rivers are becoming slow going on foot (the game's *Roads and Wet Ground* plan: travel cost 3,
where it was 1, the same as plains). That collides with Lothal's thesis, which is that the delta
is walked by following the channels — its route easing turns marsh *into* river on purpose. Rather
than make Lothal an exception to the river rule, Lothal gets a boat: on foot the channels are hard,
in a dugout they are the fastest ground on the map, and "follow the water" becomes literal.

**The boat was already canon.** `vehicle_log_dugout` — one trunk, burnt and adzed hollow — crosses
`river`, `wetland` and `coast`. Nothing new was authored except the fact that one is *here*.

**That fact is a noun, so it is canon's: `vehicles` on a field map.** "There are dugouts at
Lothal" says what exists; boarding, steering, speed and mooring say what a player does. The field
is optional, absent means none, and only Lothal carries it.

**The calls, so the next reader does not have to reconstruct them:**

- **It is presence, not an unlock and not a recipe.** A listed vehicle is lying ready when the
  traveller arrives. An unlisted one still exists and can still be built where the game supports
  making. Reading the list as "the only craft allowed here" would be wrong.
- **In the kit from the first morning.** Decided by the owner for the game, and revised once:
  the first ruling had the dugout found moored and then kept; the second, which shipped, has it in
  the kit from the start on a map that lists it. Stepping from any bank into the river boards it,
  with no button, and stepping onto dry land or a bridge leaves it. That is the *kit* model —
  fixed, never dropped, never managed — and not an inventory. It is a game rule (the game's
  `game/afloat.ts`), and canon records it here only so the field is not later mistaken for "one
  boat at one mooring" or for something the traveller has to earn.
- **Scoped to the map that lists it.** The kit does not carry Lothal's dugout onto Dwarka. A map
  that should have one says so in its own `vehicles`.
- **Guarded against the silent failure.** `lint_story.py` refuses an id that is not a vehicle, and
  a vehicle none of whose `crosses` biomes is in the map's `seed_biomes`. Without that, a boat on a
  dry map is valid in both files and simply never offered — the same between-the-files shape as a
  material gathered where its source never lives.
- **Canon lands first.** The exporter carries the field in `places.json` unchanged, and the game's
  adapter reads it. `proportion` shipped the other way round once — the game reading a field that
  existed only in a working tree here — and this is ordered to avoid repeating that.

## Strangers' names, and whose events are whose — settled 2026-09-25

The game put strangers on every road (the carriers, drovers and pilgrims in its
`content/travellers.ts`) and needed to call them something. A name is a noun, so it is canon's.

- **Given names live on the culture.** `harappan` and `kia` carry twelve `given_names` and
  `maru` sixteen -- Malu, Kolu, Dholu and Solu added at the owner's request -- in `database/cultures.json`: the three peoples canon has alive on the field maps
  in `epoch_post_cataclysm`. Silvershore stragglers and Tamralinga traders are also of this era
  and carry none yet; nobody asked for them to be met.
- **Written in each people's sound, and checked against everybody.** Harappan codas like Kavik
  and Orek, Kia clipped like Bekh and Thrali, Maru nasal like Moonj and Marn. Every name was
  grepped against canon and the game first. Three near-misses were changed: Pila and Ilu beside
  Ila, Saru beside Sura, Kesh beside the Mask of Vaṛkesh. The lint now refuses a given name that
  is a word in any entity's name, or that two peoples share.
- **Ungendered, deliberately.** Canon's own people's names carry no gender, and the game's face
  pool is split by gender while its prose calls every stranger *they*. A gendered name list would
  be the one place those two could contradict each other.
- **Exported as `peoples` in `places.json`**, only the cultures that carry names. The other two
  dozen cultures are lore the game never reads, and the bundle budget is a lore/play split.
  Bumped to 2.29.0 because the bundle's bytes changed.

**Recorded, not built: authored game events.** The owner ruled that an event true of the world
(a dream the delta has, a visitor with a question) is canon's, and one that happens to one
player is the game's. When the first is authored it needs a new entity type, and **`event_` is
taken**: it is this repository's timeline history, 37 entities with `successors` edges the
timeline draws. A game-facing type must use another name, so the timeline and the road never
share a prefix.

## How the three peoples look — settled 2026-09-25

Until now canon recorded no appearance for anybody, and the game's art obeyed that literally:
every portrait and face prompt asked for plain undyed cloth and no jewellery, because anything else
would have been the art inventing what canon had not said. The strangers on the road wear dyed
cloth, so the prompts and the game had quietly come to disagree. The owner has now said how the
three peoples alive on the field maps dress, and it lives on each culture in `cultures.json`.

- **`dress` is canon.** Harappan settlers wear dyed cotton and, when they have it, gold, silver and
  lapis lazuli; their families take wives from beyond the realm. The Kia wear flowers and dress
  their hair with care, men and women both, and their women are full-figured. The Maru are newer
  nomads who dress for the upland in fur and skin over wool and felt.
- **`art_reference` is not canon about the world.** It names real-world peoples (Gujarat, Sindh,
  Punjab, Bengal, Odisha; Maharashtra, the Konkan, Kerala, Austronesian peoples; Himachal, Nepal,
  Tibet) as a painter's reference for faces and builds, and says so in every entry. Nobody in this
  world is those peoples. Kept apart so the difference cannot blur.
- **Not exported.** The game reads neither field at runtime; its art prompts are written from them
  by hand, in the game's `docs/face-prompts.md`. The bundle is unchanged and needs no version bump.

## The Asura-Tainted Princess wakes — settled 2026-09-26

The owner gave her history: the forbidden union of Varunesh (Tukulti-Vishra) and Manjalaya
(Vishaili), the unicorn bled into a Dwarka Gate, her exile to a windswept plateau over the Tethys as
a living warning, and her waking after the Cataclysm, when Narakalok fractured and half-breeds in
Bahlika, Kush and Hyrkania woke the old asuras. It fits what canon held without contradiction; it is
on her character, her parents' epithets and the `asura_hybrid` culture.

- **Met at the Cloud Stair, on the Narmada.** The owner first placed her at the Dwarka portal, then
  moved her: the road's nomads walk the Narmada and not Dwarka. The Narmada is the plateau, and the
  Cloud Stair — a stair that keeps going after the scarp stops — is its anomaly.
- **`npc_asura_princess`, linked to her character**, with two lines: a greeting, and her interest in
  cultivation and food. The second hands over `question_terrace_purpose`, whose sound answer is
  contour irrigation for a population nobody recorded, which she is old enough to have seen. That is
  what records meeting her in the diary; it is the question Marn already gives, so nothing new becomes
  reachable. Her quest is deliberately unwritten.
- **No language**, so she is understood from the first word: she has had a very long time to learn how
  people talk.
- **That she walks up to you is the game's**, not canon's: a verb. Canon holds who she is and what she
  says.

Bahlika, Kush and Hyrkania are named in her notes only; none is an entity yet.

## Written happenings — settled 2026-09-26

The game's plan asked who owns an authored event (Q3), and the owner took the recommendation: **a
split**. What is true of the world — a dream a map has, somebody on the road, what a camp is doing
when you arrive — is canon's. What the game weaves from whatever is on a tile — tracks, weather,
road company — stays the game's, and never grants knowledge.

- **A new type, `happening_`, in `database/happenings/`.** Not `event_`: that prefix is the
  timeline, and a happening is what can happen to one player in the game's era. It says **where**
  (maps, and for an arrival the points), **on what occasion** (night, arriving, road, working — the
  game's own four), **what must have been seen** (observed, as a line asks, not understood), the
  prose, and up to three choices, each granting what a line's `gives` may grant.
- **Canon never says which day or how often.** Same ruling as `renews`: the length and rhythm of
  play are the game's. A written happening wins over a woven one whenever it can happen.
- **Exported in `places.json`**, beside the people standing in the same places, with `notes`
  withheld.
- **`check_playability.py` counts their grants**, since a written happening is unrationed and
  certain once its map is walked, and refuses a grant that is not a discovery, word, question or
  recipe, or an `at` off the happening's own maps.
- **Three drafts, for the owner to rewrite or approve**, one per map's thesis, each granting only
  what another route already reaches: *The tower, standing* (a Lothal dream of Kavik's tower and
  the empty niche), *Counting years* (a Narmada herder who names years, and gives `anu-shivit`), and
  *Where you stop* (a caravan at Dwarka's Caravan Ground, which has stood empty since it moved from
  the Dry Harbour). The herder and the drover are nobody canon names, on purpose.

**The bundle budget, collected on again.** The three took `places.json` to 558.9 KB of the 560 KB
budget, so `notes` is now withheld from regions, field maps, points of interest and NPCs as well,
after reading every game importer of `places.json`: none reads it. 526.2 KB, with 34 KB spare.

## The Violet-Horned Clan, and the princess's one task — settled 2026-09-27

The owner gave the asuras their Epoch 5 identity: a sovereign, peaceful people, **the Violet-Horned
Clan** (the Dolmen-Keepers), who heal poisoned ground, keep the fallen asura dolmens, farm basalt
terraces, trade with the Maru, and hold the Asura-Tainted Princess as their elder.

- **On the existing `asura_hybrid`, not a new `culture_asura_solarpunk`.** The owner's text proposed
  the new id. Canon's culture ids carry no prefix, and `asura_hybrid` is already the princess's
  people: a second id would have made her the elder of a people she does not belong to. The clan is
  that people's Epoch 5 life, written into its `note`, `dress` and `art_reference`.
- **Checked against canon before writing.** The Crimson Blood-Weed, the Garudasaur, the Permian
  poison, Daedrasura, the Asura Planets, Mithra and the Ark (the Survival Train) all exist
  already, and the text agrees with them. The dolmens, the Naraka-Vani and the amethyst are new,
  and live in the note only: nothing structured names them yet.
- **Twelve given names, drafted for the owner to rewrite**, in the sound of canon's asura names
  (Varunesh, Manjalaya, Vishaili), and passed through the lint's check against every name in canon.
- **The princess's one task**: cook her the Fourteen (`item_choddo_shak`), in return for her
  friendship. A priced line, as Uma's and Pell's are. It has to give something only she gives, or a
  player who already held the gift would never be offered the trade, so her friendship teaches a new
  recipe, **root tea** (ginger and ashwagandha root, cooked), the clan's drink. The owner's turmeric
  and "Garudasaur root" are not materials in canon; the note says so.
- **Friendship at the end**: `discovery_terrace_water` now helps her, and a new line of hers leads to
  it, as the lint requires of any help. She will not settle: she stays with her people.

No places were added. The clan's villages are described in the note; a settlement entity waits until
something needs to stand in one.

## Settling In: homesteads and cart points — settled 2026-09-27

The game's endgame: help a map's people, then settle there with their backing. Canon holds the nouns
and the game the verbs, so two new things were added here, and nothing about how settling plays.

- **`homestead_`, not `settlement_`.** `settlement_` is history: Kavik's Lothal, a city with
  founders and an epoch. A homestead is what one traveller builds in the game's era. It declares:
  - its grounds, and who holds each (a morol, a dada, never a chief);
  - each holder's worries, and what answers each (a word of their tongue, a finished discovery, a
    helped person vouching, a thing carried);
  - three stages of materials and backers.

  It never says how long anything takes. One a map at most. The lint refuses a ground off its map,
  or a holder who is never at the ground. Playability refuses a worry nothing reachable answers,
  a stage no one can build, and more backers than the map can help. Notes are withheld from the bundle.
- **Each map's worries carry its thesis.** On Lothal, Hasme and Drel fear what nobody has looked at.
  On Dwarka, Ushi and Jarro are right before the traveller is, because local knowledge is simply
  right there. On the Narmada, Ardhi trusts a record that begins at the wound, and Tolla fears the
  wind the mill will turn. Six new people, each drafted for the owner to rewrite, each with an
  opening line that gives a word or a question, as the game requires.
- **The Aravali has no homestead, on the owner's word:** "it is all about crossing the sea." It is
  the topmost map, joined to Asia by the floating islands and the line (canon 2.33.0 moved the
  Narmada's pin below it).
- **`departs_from` on every field map with a neighbour**: the one or two places the cart leaves from.
  The lint refuses a map with neighbours and none.
- **`epochs` is withheld from the bundle.** The two new homesteads took it to 562.1 KB against the 560
  budget. The game reads no epoch anywhere, so it joined `canon` and `sources` in `WITHHELD`, and the
  bundle is 553.1 KB. The next overflow cannot be solved with a field; see the game's retrospective.
- **The hive is canon because the owner drew it.** The Narmada's last stage mentions a hive on a
  thatched stand, so the picture and the text agree.

The game's `docs/settling-in.md` is the record of the plan, and its `docs/retrospective.md` looks
back over both repositories from their first commits.

## What things look like, and what is not an animal — settled 2026-09-29

The game's art plan listed the species canon could not describe without inventing them, and the
ones that ran into the rule that nothing in this world is a threat. The owner answered both in one
set of notes, kept whole at `docs/lore/lorework-2026-09-29.md` and cited by everything below.

- **`appearance` is a new field on fauna and flora**: the body, colour and texture, in prose a
  painter can work from, never the pose. 28 species carry one. It is **withheld from the bundle**,
  because the game draws paintings and has never read a description of how a thing looks. Adding
  all 28 changed the bundle by nothing, which is the check that the withholding holds.
- **The Asura war beasts are painted calm.** They were bred by the Asura tens of millions of years
  ago and are now rare, tamed or feral, and no longer tied to them. The scutosaurs graze or haul
  stone in harness; the gorgonopsids and the dimetrodon rest saddled or tethered; the rajasaurus
  sleeps over a temple arch. Their journal lines were rewritten to say so. They stay animals.
- **The Colossal Void-Devourer is not an animal.** It is one construct raised from bones, not a
  species, so it left `fauna/` for `artifacts/` as a relic: an overgrown skeleton set in basalt. A
  player no longer meets it on the road.
- **The Nagaraptor, the Vajraptor and the two Naga were people all along.** Culture, tool use and
  political agency. They left `fauna/` for three factions -- the Taj Nagaraptors, the Vajraptor
  Canopy Sentinels and the Naga Clan -- and two lore-only cultures, `taj` and `vajraptor`, which
  carry no given names so the game deals no strangers of them. They want portraits and lines, not
  plates. The Nagaraptors and the Naga are unrelated; the belief that they are is its own myth,
  `mythology_naga_raptor_fallacy`, with Onko's paper and Digha Jani's correction.
- **The tendua and the manticores are animals**, of a Permian simian-felid line, on the owner's word.
- **The lore repository is free to grow.** The whole of `database/` is 3.5 MB; the Vercel deploy is
  94 MB, 79 of it the bundled embedding model, against a 250 MB function limit. Nothing needed
  disabling. What constrains lore is the game's 560 KB bundle, and the answer to that is a lore-only
  field withheld at export, as `appearance` is -- not a smaller canon. (The 560 has since become
  350 KB gzipped; see *The bundle is weighed as it is downloaded*.)

Still open: the five horror plants (the siege trees, the flesh-vine, the blood-weed, the blood
orchid), which the notes did not reach.

## Two shores: Mainland Asia north of the Aravali — settled 2026-09-29

The owner's ruling: the large mammals, elephants and bears specifically, live in Asia, not on
Jambhudweep, and are met north of the Aravali. Jambhudweep leans instead toward giant flightless
birds, early freshwater whales, crocodylomorphs, critically rare Permian and Triassic relicts and
giant amphibians, which it shares with Gondwana.

- **"Laurasia" is `mainland_asia`**, the continent canon already had (`place_mainland_asia`,
  "across the Tethys Sea", Harappa's side). It gained the alias rather than a second name.
- **`landmasses` on a species restricts it; absent means anywhere its biomes are.** Four live only
  in Mainland Asia: the Straight-Tusked Elephant, the Laurasian Cave Bear, the new Laurasian Wolf
  and the woolly bactrian croc. Twenty-three are Jambhudweep's and Gondwana's and never cross north:
  the gorgonopsids, scutosaurs, dimetrodons and shringasaurs, the Postosuchus, the two giant
  salamanders, the voays and baurusuchids and the camel-crocs, the walking whale and the river
  dolphin, and the two elephantbirds. Everything else still crosses freely.
- **`landmass_edges` on a field map says which edge is another landmass**; the game finds the ground
  by flooding from that edge through land until it meets the sea. The Aravali's is `north:
  mainland_asia`, and the flood stops exactly at the strait. Canon names the edge and never a row
  count, the way `renews` names an ordering and never a number of days.
- **The ids stay; the names move.** `fauna_narmada_straight_tusk` and `fauna_narmada_cave_bear` key
  saves, plates and the art manifest, so they keep their ids and change their names, with the old
  ones as aliases. The traces stay true: the Narmada's straight-tusks are working animals walked
  south by their drivers (Moonj is one), and the archive's doorway tusks came south in trade. The
  bear no longer climbs the Narmada cliffs for honey.
- **The lint refuses a species whose landmasses no field map reaches**, because a restriction to
  unreached ground would remove it from play and pass every other check.
- **The bias is authored, not weighted.** Jambhudweep's own kinds are to dominate by number, as more
  of them are written; the relicts stay rare because they are critically so.

The game's `test/landmass.test.ts` walks every tile of the four maps: the Asian four are met only on
the northern shore -- the wolf on 40 tiles, the elephant on 16, the bear on 4 -- and no relict is
ever met there. The woolly bactrian croc lives only on mountains, and the northern shore has 23
mountain tiles, so it is not met yet.

## The Age of Machinery, charted — settled 2026-09-30

The owner's pre-Shattering chart (`docs/lore/world_pre_shattering_2026-09-30.json`, kept whole)
and the Epoch 4 and 5 sections of `SouthOfTethys.txt` came in together. **Lore only, on the owner's
word**: the game is set in the last, solarpunk era, so nothing here reaches it. Every new entity is
in a folder the exporter withholds, and the three new species are `placement: lore`. The bundle is
byte-for-byte the same, so **the version stays 2.38.0**: canon's version is what the game's bundle
is stamped with, and bumping it for lore the game never reads would force a game commit that
changes nothing. The entity count moves to 1095.

- **The chart is the map for its era, and `Partial_map.png` is for the earlier ones.** Each place's
  position is a `states` entry for `epoch_current`, scaled per axis from the chart's 2004 by 3246
  pixels to the 0-100 grid. The atlas gained a charted era: the Age of Machinery draws only what
  its chart places, with the peoples as squares, at the chart's portrait proportions, and no traced
  coastline under it.
- **68 places.** 13 were canon and gained their era's position (Harappa, Mohenjodaro, Sihauli --
  the chart's Sinauli -- Lothal, North Dwarka, the Narmada University Library, Vengi and more); two
  canon regions took theirs in their notes; the rest are new. Four are marked `confirmed: false`,
  as the chart marks them '?'. The chart's Dwarka is not North Dwarka, so it is its own place.
  New kinds: `peak`, `mine`, `site`, `lake`.
- **Nine nations are factions**, each with `epochs` and a `seat`, and each place the chart colours
  names its holder as `held_by`. Three have culture `unknown` because canon has not named their
  people yet: the Coral Monarchies, Prince Vijaya's realm and the colonial holdings.
- **38 peoples are cultures with `homelands`**, lore only because they carry no given names.
- **The four faults are events as they were reported**, each saying the cause is not settled. The
  Meru dig stays a question on its place: "not named in the chronicles as a cause".
- **The distant Hyborian-named powers are beyond the chart**: places with no position, on the
  owner's ruling. **The great war was two wars**: the Great Coal & Dolmen War between the Union and
  the Rail-Khanates, then the continental Great Marrow & Coal War.
- **The Founding Three** (Kael, Ananya, Devraj) and Kavi are characters, their story is six events
  from the day the ground broke to the Ark, and the Aravali Yurt Sanctuary, the Kelpfang-II and the
  shrine are places. Kael is recorded as the man he was, without the name he left.
- **The River Whale is its own animal**, on the owner's ruling, beside the river dolphin; with the
  Mountain Lake Whale and the Proto-Tendua it is lore only.

Open: the peoples of three nations; where the "?" places really sit; the Aranya rainforests (the
chart) and the Aranta (canon) may be one forest. The rest of `SouthOfTethys.txt` -- the bestiary,
the characters, the Kia, the Mask Family -- was already canon from earlier ingests.

## The bundle is weighed as it is downloaded — settled 2026-09-30

The owner's ruling: a 560 KB ceiling on what canon may send the game is no way to grow lore, and
the answer should be what the rest of the industry does.

Measured first. The bundle was 569 KB of raw JSON and **116 KB gzipped**, which is what a player
downloads; the game around it is 30 MB of paintings and a 348 KB engine. The gate was weighing the
wrong thing, and had forced a withholding on nearly every content batch since the making layer.

- **The budget is 350 KB gzipped**, as `BUNDLE_BUDGET_GZ_KB` in `check_export_boundary.py`.
  Transfer size is the unit Lighthouse, size-limit and bundlesize all budget in. The number is an
  anchor rather than a choice: *the data may not outweigh the engine that draws it*. At 114 KB
  today canon can roughly triple.
- **The game holds the same number against the built file.** Canon's data is now its own chunk,
  `canon-*.js`, beside Phaser's, so a canon release no longer re-downloads the app; the game's
  `check:size` budgets it at 350 KB gzipped and the app's own code at 200.
- **What was withheld stays withheld.** `WITHHELD`, `WITHHELD_NOTES` and `withhold_lore_species`
  drop what the game never reads, and that is dead weight at any limit. The earlier entries in this
  file that say "560 KB" record why each was found; none is undone.
- **Past 350 the answer is loading on demand.** Everything in the bundle is read before the first
  frame. Lore a player *opens* does not have to be: a pack exported as its own file and fetched
  behind an `import()` costs nothing until it is asked for. That is a third side of the export
  boundary, and it is deliberately **not built yet** -- nothing in the game reads characters,
  events or eras, and a pack with no reader is the unused weight the old rule was right about.

Open: the reader. A lore pack needs a view in the game to open it, and what that view is -- a
codex, the canon panel working offline, pages of the travel journal -- is a design call.

## The lore reader is the portal on Vercel — settled 2026-09-30

Open since the bundle budget moved to gzipped weight: canon can hold far more than the game ships,
and nothing let a person read the rest. The owner's ruling: the reader is the Vercel deployment
already in use, not a view inside the game.

- **`/` on `south-of-tethys-canon.vercel.app` is now a page**, `services/api/portal.html`: search by
  name at once and by meaning through `/search`, browse by kind, and read any entry whole, with the
  ids its notes name turned into links. Two read-only routes feed it, `/entities` and `/entity/{id}`.
- **It costs the game nothing.** Nothing is bundled; the page is served by the deployment that
  already carries `database/` for retrieval, and `deploy-canon-service.yml` republishes it with every
  canon change. This is the lazy lore pack the budget entry anticipated, without the game having to
  load it at all.
- **It shows everything, `notes` included -- the owner's ruling, 2026-10-01: "as much data as
  possible".** Much of canon's prose lives in `notes`, beside authoring rationale -- who ruled what and
  when. The repository is public, so nothing is revealed that was not already. Nothing is withheld
  from the portal, which is the opposite of the game's bundle and on purpose: the bundle withholds
  for weight, and the portal has none to save.
- **itch.io's origin was missing from CORS**, and is now in code. The published game's canon panel
  failed every request on itch.io while working on Pages, because the embed is served from
  `html-classic.itch.zone`, not `itch.io`. Written into `main.py` as `PUBLISHED_ORIGINS` so it reaches
  Vercel through git rather than living only in a dashboard setting.

The game's canon panel links each entry it names into the portal (game #227).

**And it is guarded against being used up, on the same ruling.** The deployment is on Vercel's
free Hobby plan: hard caps of a million function calls and four hours of CPU a month, and running
out pauses the project rather than billing anyone. Paused, both the portal and the game's canon
panel are gone until the month turns. So:

- `/`, `/entities`, `/entity/{id}` and `GET /search` send `Cache-Control` with a day at the edge,
  and Vercel answers repeats without calling the function. A deploy starts a fresh cache, which is
  the only time the answers change.
- Searching runs the embedding model, the one thing that spends CPU. A query is cut to 200
  characters, an instance remembers its last 500 answers, and one address gets 30 searches a minute
  before a 429. Counted per instance, so a speed bump rather than a wall -- enough to stop one loop
  spending the month.
- `/ask` spends money at Hugging Face, not Vercel's CPU, and has been behind a key from the start.

If the portal ever outgrows the free plan, the answer is a static export of `database/` to a CDN,
which serves reading for nothing; only search needs a function.

## Roads and Hands, phase 0: where you arrive, and what each map can make — settled 2026-10-01

**`arrives_at` on a field map.** The game set an arriving traveller down at `departs_from[0]`,
because the schema said that was what the first cart point meant. On the Aravali that is the First
Pier -- a floating island in the middle of the strait -- while the map's own `arrival` prose and the
Rail-Head's description both put the arrival at the Rail-Head, *the map's one ordinary place*.
Leaving and arriving are different questions there, so canon now says both: `arrives_at` is one
point of interest on the map, absent means the old default, and the lint refuses one that is not on
its own map, as it does a cart point. It passes to the game as itself; canon exports its own shape.

**A per-map making report in `check_playability.py`.** The making check pooled every biome and every
kind of place in the world, counted a material held if any map biome was in its `found_in`, and
assumed every recipe known. "What the gates could not see" above is one consequence; three more
were measured for this plan:

- **Placement was ignored.** The game takes a material with `won_from` only from a species *standing
  on the tile*, and stands only `encounter` fauna and (from the game's Roads and Hands fix)
  `flavour` or `encounter` flora. Read that way before the fix, thirteen materials won from
  `encounter` plants -- ginger, mango, ashwagandha and ten more -- were obtainable nowhere, and every
  gate here was green.
- **Teaching was ignored.** A recipe with `taught_by` must be heard from a line, and a line is said
  on one map. Thrali teaches dried fish on Lothal, which has no salt: the salt crust is won from a
  desert saltbush. Okhi teaches ink and palm-leaf sheets on the Narmada, which cannot fire a pot,
  because grog needs a broken storage jar and only Bekh, on Lothal, teaches the jar.
- **Homesteads were judged world-wide**, when a homestead is built on its own map by its own people.
  (Every stage turns out to be buildable on its own ground today, Lothal's reed-rope tower included.)

The report simulates each map from nothing -- that map's ground read the game's way, the common
recipes plus whatever a line there can teach, that map's kinds of place -- and says why each taught
recipe and homestead stage that does not come out is stuck. **It is printed, not enforced**: its
findings are real content gaps that Phase 1 fills (fibre cord, sea salt), and a gate that fails
before the content exists teaches people to ignore it. `MAKING_PER_MAP_GATES` is the one switch.
The world-wide check is unchanged and still gates.

Two simplifications are on purpose and named in the code. A species restricted to a landmass counts
as placed on any map that reaches that landmass, where the game asks per tile; and the report asks
what can be had *at all*, so it is as blind to rarity as the rest of this file.

## Sayings on the road — settled 2026-10-01

The game's cutscenes -- the opening, the rides between maps, camp firesides, dawn, arrivals,
settling -- carry short proverbial lines: nomadic-migration sayings of the peoples of South of
Tethys, some written after Rigvedic hymns. The owner drafted thirty-three and ruled on three things:

- **They are canon, one entity per saying, in `database/sayings/`, and they reach the game.** A
  saying is a noun: something a people holds, true of the world whether or not anybody hears it.
  When it is said is a verb, and stays the game's -- canon gives only `occasions` (`opening`,
  `dawn`, `departure`, `road`, `crossing`, `arrival`, `night`, `fireside`, `settling`) and,
  sometimes, `field_maps`. It never says which scene or how often, as it never says how long
  `renews` takes. Exported because the cutscenes are the only thing that reads them; a lore-only
  folder would have needed the game to hold its own copy, which is the hand-edited bundle the
  canon/game split exists to prevent. **In `places.json`, beside `happenings`**: a saying belongs
  to the maps and the road between them, as a happening does; nothing in it is learned, which is
  what `knowledge.json` holds. `carried_by` crosses as a bare culture id: the Vedda are not among
  the bundle's `peoples`, which carries only cultures with `given_names`, so the credit the game
  shows is `attribution`, never a lookup.
- **On screen, the credit is in-world only** -- `attribution`, "Vedda saying", "Vedda
  waking-call". The real-world inspiration is kept as `inspired_by`, shown by the lore portal and
  **withheld from the bundle** alongside `sources`, since it is the same kind of fact. It must say
  the line is an **original composition after** its source, never a translation or a quotation; the
  schema refuses a note that does not begin so.
- **Lines were edited to fit canon.** No horses -- Jambhudweep has none, so "wake the horses" is
  "wake the oxen", which the ox-cart already makes true -- and ungendered: "our fathers" is "our
  mothers and fathers", "he who knows the stars" is "whoever knows". Each change is recorded in
  that saying's `notes`, which are withheld from the bundle as a happening's are.

`carried_by` is checked against `database/cultures.json` by the lint, as `culture` and `known_by`
are. **The sayings belong to the lore's peoples.** The owner's "should be vedda" of 1 October was
read as "every saying is the Vedda's", and all thirty-three were given to them; on 2 October the owner
said that was not the intent and asked for the fictional ones to be spread across the lore's tribes.
Twelve stay the Vedda's -- the Walking Song, the ancestor and migration lines, and every line written
after a Rigvedic hymn, since the Vedda carry Ṛta in this canon. The rest went where each belongs: star
and wind to the Tushara steppe-riders, grass and felt tents and the scarp road to the Maru herders,
rivers and the travelling fire to the Kia rafters, settling and hospitality to the Harappans, sand to
the Gedrosian dune-scavengers, the crossing to the Aravali glass-herbalists, the listening bones to the
Violet-Horned Clan, the sea to the Sea-Drifters, and the ancestors no one leaves to the Shaka-rauka --
the sleeping stranger's own people. Each carries `carried_by` and an in-world credit.

## Roads and Hands, phase 1: every map can be finished from its own ground — settled 2026-10-01

The owner played Lothal and could neither raise the settlement nor make half of what it offers. Phase
0 built the instruments -- the game's `test/criticalPath.test.ts`, which asks of every map across
twelve seeds whether what its people teach and what its homestead needs come out of what its ground
gives **reliably** (10 of 12 seeds, 3 tiles each), and canon's per-map report. This is the content
that empties them. Canon 2.41.0. The principle throughout: make canon truer, not recipes weaker, and
keep each map's thesis.

**The owner's three rulings.**

- **Hand-twisted fibre cord is the first lashing.** `item_fibre_cord`, made by `recipe_fibre_cord`
  from two `#fibre`, known to everybody, by hand, anywhere. The recipe schema has no ingredient
  alternatives (an ingredient is one tag, one material or one item), so the canon way is a second
  recipe for each tool: `recipe_stone_adze_corded` (basalt, cord, `#timber`) and
  `recipe_bow_drill_corded` (`#timber`, cord, a flint knife kept). Two recipes making one output
  already had precedent in the two oil presses. The corded bow drill takes any springy `#timber`
  rather than bamboo, which is truer of a bow drill and is what lets Dwarka, with almost no bamboo,
  drill a bead. **Sinew stays the stronger lashing**: the sinew recipes are untouched, and the
  spear, harpoon, sinew bow and sitar still ask for sinew. Sinew lashing's note no longer says no
  plant fibre will substitute; it says a cord holds and has to be retied.
- **Reed rope is twisted by hand.** It used `process_spinning`, which needs `work` because spinning
  draws thread on a whorl -- a real tool, so spinning was right and the filing was wrong. A rope
  rolled on the thigh needs no whorl. **New process: `process_twisting`**, no needs, no site.
  Reed rope and fibre cord use it; the husk hawser and the hunting sling stay spun. This is the one
  new process id, and the game keys gestures, verbs, benches and marks to process ids, so it needs
  `process_twisting` in `PROCESS_GESTURE` (`stoop` -- patient and rhythmic), `PROCESS_VERB`
  ("Twist it"), a bench in `stations.ts` and a mark in the thing icons. Its fallbacks (`stoop`,
  "Make it") keep it playable meanwhile; its coverage tests fail until then, on purpose.
- **Sea salt on Lothal.** `material_sea_salt`: class `salt`, from the ground (no `won_from`), on the
  `coast`, common, renews `fast`. Lothal is a harbour on a gulf known for its salt pans. Being ground
  it lies on every coast, Dwarka's and the Aravali's included; Dwarka keeps its salt crust and its
  salt-glass as its own, and nothing of Dwarka's was moved or removed.

**The gaps that were mine to design.**

- **Lothal, bedroll** (Uma's). The test blamed tree pitch, and was wrong: `recipe_tree_pitch` already
  makes it on Lothal. The real block was goat hide, which a delta does not have. The painted deer
  already gave antler and sinew, so it now gives **`material_deer_hide`** too, and the bedroll asks
  for `#hide` rather than goat hide. Truer twice: an animal that gives sinew gives its skin, and a
  bedroll needs a hide, not a goat.
- **Lothal, bone harpoon** (Thrali's). `material_fish_bone` was the sawfish's alone -- a rare animal
  -- on a coast full of fish. Renamed **Fish bone** and won from the three fish that already give
  `river_fish` as well. The sawfish's barbed rostral teeth stay in its note as the best of it.
- **Lothal, salt box** (Bekh's). Bekh's own line says "wood for salt", and means any wood; sandalwood
  was the recipe's, not hers, and made a keeper's everyday box something nobody on Lothal could find.
  It asks for `#timber` -- on the delta, mangrove. The sandalwood comb stays the sandalwood craft.
- **Lothal, dried fish** -- sea salt, above.
- **Dwarka.** Measured, Dwarka's desert is about **thirty tiles** of some 2,300: the
  map's palette lists desert first, and still the "cold high desert" generates as mostly plains
  (about 1,000) and dead coast (about 830). Why is the game's generator's question, and is reported
  there; canon did not move the map. What canon did:
  - **`flora_palmyra_palm`** (*Borassus flabellifer*, the tala), on `plains` and `settlement`, now a
    source of palm husk. The fan palm of the dry plains of Gujarat and the Deccan, and the palm whose
    leaves the old books are written on. It gives Dwarka husk for Pell's hawser and rope span and for
    the foundation, and gives the Narmada's archive its own pages. Canon `draft`, for the owner.
  - **`material_ammonite_shell` is a fossil from the ground**, no longer won from the living
    ammonites. Its note always called it fossilised and it `renews: never`, the textbook fossil;
    taking it off a rare animal, with a rare roll on top, left Sura teaching a pendant from a shell
    almost nobody saw. It stays rare, in `lava_field` and `mountains`, and is now found on Dwarka's
    lava ground reliably -- the Kutch coast is ammonite country. It also gives Sura's shell bead its
    `#shell`.
  - **The homestead's last stage** needed bamboo cane and date fruit, neither reliably on Dwarka. It
    needs **palm husk and sandstone**: vanes of husk matting, plaited as the harbour plaited its sails
    (the owner's vane art reads as matting on spokes), and a still-house on a sandstone footing. The
    date palms stay in the prose and the owner's art -- as offsets carried up by the market, because
    a date palm is grown from its mother and not its stone -- so nothing a player must find. The
    foundation (sandstone, husk) and the tower (mangrove, husk hawser) were already right once husk
    could be had.
- **Narmada.** **Okhi teaches the bone awl and the storage jar**, in one new line: the archive's oldest
  volumes came up out of the ground in sealed jars, and a palm-leaf book is pricked with an awl and
  threaded. That unblocks Vessa's tally stick, Okhi's field diary, and -- through the jar, grog and
  the pot -- her palm-leaf sheets and ink, and Marn's tanning. Sura and Bekh still teach them too.
  **Lamp black already had a source**, `recipe_lamp_black` (oil burned in a lamp), and every map
  with a settlement made it; the test's "grows nowhere" read the ground and not the recipes. What
  stopped the ink was the pot.
- **The Narmada's tower** was lashed with sinew. A homestead may not wait on a hunt (the rule now in
  `AUTHORING.md`), so it is lashed with goat-hair fibre cord, which the herders have in plenty.

**Kept on purpose: the princess's price.** Root tea is ginger and ashwagandha, both on the Narmada,
but the princess teaches it only for the Fourteen, which wants salt, and the plateau has none. Salt
is the lowland's and the Maru carry it up to trade, so the traveller brings it from the coast or
brings the dish ready cooked -- which is what makes it her task. `MAKING_PER_MAP_KEPT` names it, and
the owner may overrule: a plateau rock salt would close it. The game's test does not see prices, so
it does not list this.

**`MAKING_PER_MAP_GATES` is True.** The per-map report gates from 2.41.0, with that one named
exception; an exception that stops failing is itself a failure. The game's `KNOWN_GAPS` is empty for
all four maps, measured.

**The rule for homesteads**, in `AUTHORING.md`: a stage may need only a material its own map gives
reliably, and items made by recipes known from the start or taught there, with no hunted or rare input
in the chain.

## A network blip does not fail a deploy — settled 2026-10-02

Deploy run 36835256037, after #152 merged, stopped at its first step: `pip install
"chromadb>=0.5.0" jsonschema`. Nothing in the repository was involved. The same install had passed
at 06:42 that morning for #151, no package it resolves released between the two runs, and the same
resolution still succeeds on Python 3.11 (80 packages, ChromaDB 1.5.9). A transient fault between
the runner and PyPI is the reading that fits; the log could not be read without a GitHub login.

The owner asked for the deploy to be hardened rather than only re-run:

- **pip retries.** `PIP_RETRIES: 5` and `PIP_TIMEOUT: 60` on the deploy job and on `validate` in
  `story-validation.yml`. pip reads both from the environment. `validate` is the check `main`
  requires, so a blip there blocks every merge, not just one deploy.
- **ChromaDB capped below 2** in the deploy, `services/api/requirements.txt` (which the Vercel
  bundle installs from) and `services/chroma/requirements.txt`. The index, the bundle and `/health`
  are built against 1.x; an open floor let an overnight 2.0 break the deploy the same way. Raising
  the cap is a deliberate change made with a deploy watched, not a thing that happens to us.

## Roads and Hands, phase 3: the opening — settled 2026-10-02

A new journey used to go from the front door straight onto the map, on a tile the generator picked,
with nothing said. Lothal now carries a `prologue`: the Walking Song alone, then four painted plates
-- the delta road at first light, the kit, Lothal rising out of the reeds, the kilns -- each with two
lines and a Vedda saying, before the player stands at the Camp in the Kilns.

- **Second person, nobody named** (owner, 1 October): the traveller is whichever of five the player
  chose, seen from behind in every plate. Captain Varuna, Mitra and the Survival Train stay lore.
- **Plates and text, not film.** No animation pipeline exists, and painted stills with short lines are
  the form the genre loves (Firewatch, The Banner Saga). The game draws a stand-in until each painting
  lands.
- **The first craft is not Uma's mat.** Her reed mat needs a loom frame and a working tool -- flint
  knife, adze, frame, then the mat -- which is far too long for the first ten minutes. The game's
  guided morning twists reed into rope first (no tool), then knaps a flint knife, and pins Uma's mat
  as the morning's goal so the dock carries the rest.
- Lint refuses a prologue saying that is not a saying, and an opening saying not meant for an opening.

## Roads and Hands, phase 4: the roads between maps — settled 2026-10-02

Crossing between maps was a button and a scene restart, with the clock reset (fixed in phase 0) and
nothing said. Every map now names its roads: four roads, each stated from both ends.

| Road | By | Who sees you off |
|---|---|---|
| Lothal and North Dwarka | elephantbird cart, along a river that is no longer there | Kunch; Jarro |
| Lothal and the Narmada | elephantbird cart, up the scarp | Kunch; Marn |
| Lothal and the Aravali | coastal dhow, by sea | Thrali; Hesh, whose "It runs when it runs. Sit down." was already canon |
| The Narmada and the Aravali | elephantbird cart, down the herders' track | Marn; Hesh |

- **The carts are drawn by elephantbirds, because the owner's paintings say so.** Every cart road the
  owner painted, and the opening's road at first light, has a shaggy ratite in the shafts -- canon's
  Steppe-Plumed Elephantbird, tamed by merchants for burden. The roads were first written as ox carts;
  the art was right and the prose moved (`vehicle_elephantbird_cart`, the prologue's first plate, Kunch's
  line). The ox cart stays in canon, so the Vedda sayings that wake the oxen are still true.
- **Canon says what the road is; the game says how long it takes** (owner's answer to Q7: set out at
  dawn, arrive by evening). No duration is written here, as `renews` never writes days.
- **A `journey` occasion** for happenings on a road. Two are drafted for the owner: *The ferry song*
  on the sea road, a counting song that still names a river nobody can place, and *Where the sea
  was* on the road to Dwarka, which carries the map's thesis before the traveller arrives. The other
  two roads take the game's woven road events until written ones exist.
- Lint holds a road to a neighbour, a neighbour to a road, a keeper to a cart point, the two ends to
  one vehicle and one painting, and a journey happening to one road.

## Storylines, walkers and the people who join — settled 2026-10-02

The owner's direction, with the paintings in hand: Guyuk becomes a walker once her arc is done, the
Asura princess has an arc and stays back, and all the travellers in the roster walk together and can
be switched between at will. Varuna and Mithra walk from the first morning; Guyuk makes three.

- **A new folder, `storylines/`**, reaching the game. An arc is ordered beats, each a story card at a
  place, a night or a step on the road, with what it requires and what it asks to be handed over.
- **Guyuk is Guyuk the Seed-Gleaner** (`npc_guyuk_seed_gleaner`, of `character_guyuk_reborn`): the
  herbalist of this age, who does not remember being a nomad. The nomad girl is another age and stays a
  trace, by the epoch rule. She has no `found_at`: the arc brings her. Her three seeds are her requests
  -- rice from the delta, then mustard from the plateau and dates from Dwarka -- and she teaches the
  seed ball, which nobody else does.
- **The princess's arc opens on the Fourteen**, her existing task, by the root tea it teaches; her
  second quest is her people's terraces, answered by the terrace reading canon already holds.
- **Shaka is a barbarian found asleep** on the Aravali (`happening_the_sleeping_stranger`), not
  Shakariman the surveyor. **The cataclysm painting** goes to the lore portal, never the game.

## Roads and Hands, phase 5: camps you notice — settled 2026-10-02

A camp used to pitch for three days with nothing to say it was there, drawn as one fire ring and one
yurt whatever its kind. The game now draws each kind from the owner's props, spread over the tiles
round the fire, with a column of smoke above the fog; a night slept beside one is a camp night. Canon
adds what is told at the fire: `camps` on a `night` happening, and eight fireside stories, two for
each of the four kinds the owner kept. The owner asked for the generic camp art to be kept: the old
fire ring is at the heart of every camp, the old yurt stands in for a kind's shelter in about one camp
in three, and a struck camp leaves its ring cold on the ground for a few days.

## The Aravali's cards, spread across the crossing — settled 2026-10-04

The owner found three written cards landing together on the Aravali: Guyuk's rumour on the first
step, the strait from the rim at the First Pier a few steps on, and the sleeping stranger on the
next day's road, wherever that was. A written happening is never rationed, so nothing kept them apart.
They are now spread by place, north across the map in the order it is walked:

- **Guyuk's rumour** stays the first road step after arriving.
- **Alms on the step** (`happening_alms_on_the_step`), new: on reaching the Alms Step, the temple on
  the first sky island. Drafted for the owner to rewrite; the owner paints it. Guyuk's own beat at
  the Alms Step comes first when it is due, as story beats always do.
- **The strait from the rim** moves to the Far Landing, the second island and the last of
  Jambhudweepa, off the First Pier the Alms Step shares an island with.
- **The sleeping stranger** becomes an arrival at the Kept Stones, the one place on the north bank and
  the far end of the map -- where a man walked down from the far north would be found.

An arrival is asked once, on first reaching a place, so spacing them by days would lose them; place
is what spaces them.

## Zebu, Soma and the chariot — settled 2026-10-04

The owner's asks, with the plan page at <https://claude.ai/artifact/FvWpowUY5WUZQoPFkYz9Bc>. Three of the
four paintings the Plates and Scenes page held for a decision became animals (v3.5.0):

- **The zebu** (`fauna_zebu`), brought across the strait from Mainland Asia by people. It carries no
  `landmasses`: it is on both shores because it was led, which is the one way a large northern
  mammal crosses. Common on plains, settlements and hills. The painting shows almost no hump
  because it is a cow, on the owner's word: the bull carries the tall hump and goes in the traces.
- **The Panchet Broad-Head** (`fauna_panchet_broad_head`), a temnospondyl of river and wetland,
  `["jambhudweepa", "gondwana"]` like every relict, and `rare` rather than critically rare, on the
  owner's word, because it is meant to be met.
- **The Southern Sea-Gull** (`fauna_southern_sea_gull`), the owner's "fix": a coastal gull the game
  places, beside the sky-only Sky-Gull. Its prose follows the painting, which has no red bill spot.

**Meru was already canon.** `dump/world_pre_shattering.json` is byte-for-byte the chart ingested on
30 September, so nothing was re-ingested; Meru's notes now carry where soma grew.

**Soma is lore, on the owner's word that the game does not need it yet.** `flora_soma` is
`placement: lore`, grown on Meru's north face once and in its foothills now. The pressing is
`foodway_soma_pressing`, the Aravali glass-herbalists' custom, and its method is in the custom's
notes because recipes are the game's since v3.0.0. Its `dish`, `item_soma_juice`, is named ahead of
the game: foodways are not exported, so neither repository's check resolves it, and the custom's
notes say so. The day the game wants soma, it authors the item, a stalk material and the recipe, and
the plant becomes `encounter`. The one thing that ships is Ila's line about it.

**The game's half** is in its own repository: zebu milk, kulfi held to the Narmada by a `made_on`
rule (nothing in the satchel spoils, so carried ice would otherwise set it anywhere), and the Sinauli
wagon as a wanderer that is a vehicle, kept near the Caravan Ground, drawn by a zebu bull, with a
card once a journey that waits until the traveller has walked a while.

**Sudama drives it, for Jarro** (`npc_sudama`), on the owner's word. A new field says so: `drives`
on an NPC names the game's vehicle, and a driver may stand nowhere, as somebody a storyline brings
may -- `check_playability.py` accepts either. The game reads it to name the driver on the card.
Jarro, who keeps the Caravan Ground's well, names Sudama in a line; the round is how the well is
kept. Canon does not say which people Sudama is from.

## Firsts: the boat is lent, the line is ridden once — settled 2026-10-03

**The owner's rulings.** On Lothal the dugout is no longer in the kit from the first morning: Thrali
lends it, at the Camp in the Kilns or the Drowned Dockyard, and only from the third day, so the delta
is waded before it is paddled and a player has seen the water take them to the knee. The first ride
on the Aravali's line gets the same kind of moment, with Hesh. Both are `firsts` on their field map
(v3.2.0): who, where, the painting, the lines, and for the loan what Thrali says if asked too soon.

**The split is the usual one.** Canon says who and where and in what words; the game owns when (the
third day is a number) and what the card does. `vehicle_` ids are the game's and are resolved by its
`gameOwned` test, like every other game-owned id canon names.

## A rung waits only on understanding — settled 2026-10-02

**The owner's ruling**, the first phase of *A Lighter Game* (the game's `docs/a-lighter-game.md`).
Twelve rungs waited for an hour or a weather (`conditions`) and six for a tool in hand (`needs_tool`).
Both fields are gone from the discovery schema and from the eighteen rungs that carried them (v3.1.0):
a rung needs what it stands on to be understood, and nothing else. An entry may still say "on a clear
night" -- that is context, and it costs the player no wait. `check_playability.py` loses the
unproduced-weather check with them, because nothing can wait on a weather any more.

The six tool gates had never worked in play: the game asked whether a rung could be climbed without
saying what the traveller carried, so those rungs were unclimbable. Removing the gate fixed that.

## Making moves to the game; canon keeps the world — settled 2026-10-02

**The owner's ruling**, on seeing a contract test between the two repositories find twenty places
where canon claimed a map could do something the game did not: move the crafting system to the
game, and let canon say what grows in what climate, for reference. And then, the same afternoon:
*the lore should focus on providing context about the world and should not be used to make granular
calculations in the game.*

**What moved (v3.0.0).** `materials/`, `items/`, `processes/`, `recipes/`, `vehicles/` and
`homesteads/` -- 293 entities -- with their schemas and the three vocabularies they draw on
(`affordances.json`, `material_classes.json`, `renewal_rates.json`). The game holds them in
`data/making/`, byte for byte what it already read, and the authored notes that never shipped are
kept in its `docs/making-notes.md`. Homesteads went with making because a building stage is a list
of made things.

**What it removed here.** The making half of `check_playability.py` (the fixed point, the per-map
report, `needs_here` mirroring the game's cook fire), eleven making checks in `lint_story.py`, the
`crafting.json` bundle and its `conformance` answer key, the workshop and apothecary books, and the
retrieval index's making folders. The cookbook stays, built from the customs alone.

**What still crosses.** Canon names game-owned ids in 44 places (a line that teaches a recipe or
asks for an item, Lothal's dugout, a custom's dish); the game names canon's in 201 (a material's
source species, a homestead's map, holders, words, places). `GAME_OWNED_PREFIXES` in the lint
leaves the first unresolved here, and the game's `test/gameOwned.test.ts` resolves both.

**The rule for what comes next:** a number, a cost or a rule belongs in the game; who, where, what
and why belong here.

## Satchel and Hearth: wood from trees, fire from fuel, kinds over species — settled 2026-10-02

The owner played the Narmada and could not make a container: the carry basket wanted bamboo, and 30 of
707 forest tiles held any. Forests gave nothing on four tiles in five, a satchel of dung cakes could not
cook, and the trunks drawn on the map were good for nothing. The game's plan is
`docs/satchel-and-hearth.md` there; canon's half, on the owner's rulings:

- **Windfall wood** (`material_windfall_wood`): timber and fuel, common, `renews: fast`, won from every
  placed tree and palm. Whatever a tree lets fall, so no tree is felled for it and it comes back as fast
  as weather does. The game makes it certain wherever a tree stands, and wherever a fallen log is drawn.
- **A recipe names a species only where the species is the point.** AUTHORING.md already said so; five
  recipes did not follow it. The loom frame, mud shoes, hide tent and grain bin take any `#timber`, and
  the carry basket any `#fibre`. The flute, chime, weir, spear and harpoon keep cane: they want it hollow
  or springing.
- **A homestead stage may ask for a kind**, `{"tag": "#timber", "count": 3}`, as a recipe's ingredient
  may. The Narmada's tower and sails take any timber; their prose now says cane and whatever straight
  poles the woods gave up.
- **A cook fire is fuel, or a hearth.** Cooking's need for something that burns is met by any carried
  `fuel`, lit from the traveller's lamp, or by a settlement's or a road stop's hearth.
  `check_playability.py` mirrors the game's `crafting.fireFor` in `needs_here`; change one, change both.

## Saraswati twin cities — settled 2026-11-14

The owner's mainland replacement, living-remnant theme, initial population and content,
Dwarka-scale cities, SNES art and combined wall/natural boundaries are recorded in
[twin-cities.md](twin-cities.md). Canon owns their nouns and writing; the game owns the
64×64 layout, road and rail, ostrich tram and rendering. This does not relocate historical
Gedrosian entities or change the established epochs of Harappa and Mohenjodaro.

The next approved stages put causeway conversations first, graphics immediately after,
then a small expansion. The first batch adds two residents, three places and six happenings
through existing schemas and discoveries; future work can extend it without a new
progression system. Canon v3.7.0 records these additions.

## Implementation handoff integrity

On 5 December 2026, game [PR #298](https://github.com/lordlebu/4000BCESaraswathy/pull/298) merged
the original S2 tree while the approved Meru S2B and S2C code and art were still local.
[PR #299](https://github.com/lordlebu/4000BCESaraswathy/pull/299) recovered those files byte for
byte. Both repositories now require verification of the published PR diff, exact-head CI and the
post-merge main tree. Use the checklist in [AGENTS.md](../AGENTS.md#implementation-handoff-integrity).

## The Soma party walks south to Meru — settled 2026-12-05

The owner placed Aravali at the northern end of Jambhudweep, Narmada in the central region, and
Mount Meru south of the island’s midpoint. Ila’s party makes the interim journey on foot, starting
at The Rail-Head and arriving at Mount Meru Base Camp. The account gives a direction and two
places for this expedition. It establishes no measured distance, railway service or public route.

The game owns the provisional clock costs. The narrated foot journey uses five in-game days per
leg. A twelve-hour railway leg is a provisional gameplay target for separate S4 approval.

## Security

Two Hugging Face tokens were exposed during setup and must be treated as burned: one pasted
into chat, one printed unmasked by an inspection script I wrote. **Confirm both are revoked.**

`.gitignore:14` covers `.env.*`, verified, so `.env.local` is not tracked.

## Private expeditions on the old river road · 14 December 2026

The owner authorized private Gorur Gari expeditions in both directions between
the Camp in the Kilns at Lothal and the Caravan Ground at North Dwarka.
The Elephantbird passenger service retains its keeper, vehicle and illustrated
crossing. The separate private permission allows the party to explore the road
on playable maps. It grants no access on other roads or waterways.

## Narmada University — mortality, offices and transmission

The owner’s chronicle review distinguishes a life from the history of a name. Preserve the
six epochs in their declared order. A tradition may recall a mortal bearer without dating
that person. The time between two accounts supplies no evidence of longevity, biological
descent or reincarnation.

- **Courts and Asuras.** [Volume III, §VI](books/narmada-university/03-daedrasura-inheritance.md)
  and the August Kunti ruling establish Shukradeva’s part in the manipulation. He was human.
  Keep the secondary event’s date separate from Daedrasura’s dossier. The
  [court rulings](pashupati_jharwa_eight_decision_audit.md) support Pashupati and his son
  Varunesh. Preserve the undated seat, concealed witnesses and protected Princess record.
- **Naga history.** [The convergence register](books/narmada-university/harappan-convergence/23-character-and-tribal-epoch-register.md)
  now distinguishes the historical ruler Rakshak Takshak from the older serpent ancestry
  account. No pedigree follows. The Vedda guilds received the eastern teaching from later
  custodians. The southern exchange followed Jharwa passage without requiring a royal audience.
- **Transmission.** The [atlas](books/narmada-university/ancestral-transmissions/00-ancestral-transmission-atlas.md)
  indexes the names under which practices were remembered. Secondary testimony records the
  tradition itself. Illustrative portraits, individual disputes and suggested later affiliations
  remain proposals. Prajāpati is a religious office or institution.
- **Meru.** [Volume XIII, §§I and VIII](books/narmada-university/13-hidden-valley-of-meru.md)
  separates the foothill observations from the draft ascent. Indra defeated the original
  Yaksha guardian. Mariçi continued as a title without requiring blood succession. Keep
  Indra’s celestial identity, the glass-herbalists’ permission and the prohibition on trade.
- **Four Marbles.** [The island register](books/narmada-university/nine-traditions/14-character-event-register.md#vi-the-two-islands)
  distinguishes author-directed events from the draft voyage. Vālisena and Śārdūla were mortal
  descendants of the isolated community. Both died peacefully after transmitting spiritual
  and primal cultivation respectively. Jaher Era’s public career stands independently of
  the withdrawn genealogy. Her species, biological parents and any cultivation remain open.
  No testimony here settles the cause of the Shattering.

## Meru second commission

The University may send a later party up from the passage beside Base Camp and back by the same way. Woodland, alpine camps, snow ridges, the high cave and the concealed valley are real places. The northern scar remains a viewpoint. The route has no surveyed world coordinates. The cause of the Shattering and the nature of the concealment remain open.

The Gandharvas are a distinct people related to the Yakshas. No biological classification or precise kinship is implied. They share custodial authority with a later holder of the title Mariçi. Conduct and a direct assessment both matter. Entry, hospitality and a gift are separate decisions.

True Soma survives in the valley. Descent from the lost northern stand remains unproven. Visitors may receive a voluntary gift in custody but may never harvest, buy, sell or barter it. The two foothill encounter sites and the glass-herbalists’ single-stalk permission remain unchanged. [Volume XIII](books/narmada-university/13-hidden-valley-of-meru.md) describes possible outcomes, without presuming a successful expedition.
