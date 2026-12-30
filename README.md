# South of Tethys

> “The gates remember what mortals forget.”

**A world built like a database and read like a book.**

South of Tethys is a story-as-code worldbuilding engine for Jambhudweepa, an island whose cities,
forests and routes change across six eras. The archive follows people, places and living lineages
from the age of the Vanaras to the country that survived the Great Shattering.

**v3.16.0 · 1118 entities · indexed structured records**

The [manifest](database/index.json) includes draft records and retained fixtures.

## The six epochs

| Epoch | What the archive follows |
| --- | --- |
| Prehistoric Foundations & Age of Vanaras | Early peoples, environments and the Vanaran world |
| Deep Antiquity | The older courts, Asura histories and traditions of the Gates |
| Era of Human Migrations | Journeys, settlements and the transmission of practices |
| Civilization Dawn (Lothal Era) | The civic world of Lothal, its households and its neighbours |
| The Age of Machinery | Industrial powers, political movements and the country before the Shattering |
| Post-Cataclysmic Era (The Great Shattering) | Survivors, altered places and the traces they can still read |

The [epoch table](database/timeline/epochs.json) defines the order. The Shattering's cause remains
unresolved.

## Narmada University Chronicles

The University keeps accounts of the Asuras, ancestral transmissions, the Harappan convergence
and the Nine Traditions. Its scholars work with conflicting witnesses, inherited titles and gaps
in the record. Read for the difference between established canon, secondary testimony and draft
reconstruction. Some manuscript claims have entered the structured archive with their evidence
and status. Others remain proposals. [Explore the chronicles](docs/books/narmada-university/README.md).

## Characters, genealogy and cultures

Character records preserve identities, aliases, affiliations and declared family ties. The linter
and memory map share relationship normalization. An inherited office, a cultivation teaching and
a reincarnation each carry a different kind of continuity from parentage. An epoch of first
appearance supplies no birth date. [Canon architecture](database/README.md).

## Flora, fauna and evolution

The bestiary records species, their habitats and their lineages. Clades and growth forms give
authors a shared vocabulary. Explicit evolutionary variants can refer to a base species.
Placement rules determine which species the game draws from the living archive.
[Bestiary](https://lordlebu.github.io/SouthOfTethys/bestiary.html).

## Atlas, timeline and memory map

The atlas reads the places and states of each era and draws maps where the archive gives enough
geography. The timeline orders events by epoch and causal links. The memory map shows recorded
attendance and affiliations, then declared family ties. [Reader’s guide](docs/README.md).

## Story-as-code architecture

Each authored entity has a stable ID in the structured database. Versioned records feed the
published book, retrieval and a selected game bundle. The game adapts that bundle and owns
mechanics, presentation and player state. [Database](database/README.md) ·
[Design rulings](DESIGN.md) · [Retrieval service](services/api/README.md).

## Varuna’s Field Diary

Play through the post-Shattering world. A journey makes discoveries available through encounters,
observations and questions. The diary gives those discoveries somewhere to accumulate as the
traveller works out what happened. [Play the game](https://lordlebu.github.io/4000BCESaraswathy/).

## Contributing and validation

Start with the source and its authority. Use the authoring guide to choose a record type, then
validate IDs, references, relationships and the export boundary. Story validation runs on pushes
and pull requests. [Authoring](database/AUTHORING.md) · [Validation](database/VALIDATION.md) ·
[Contributor handoff](AGENTS.md).

## Published resources

- [Book](https://lordlebu.github.io/SouthOfTethys/) ·
  [Atlas](https://lordlebu.github.io/SouthOfTethys/atlas.html) ·
  [Timeline](https://lordlebu.github.io/SouthOfTethys/timeline_mermaid.html) ·
  [Memory map](https://lordlebu.github.io/SouthOfTethys/memory_map.html)
- [Lore reader](https://south-of-tethys-canon.vercel.app/) ·
  [Chroma and local indexing](services/chroma/README.md) · [Vidur Portal](vidur_portal/README.md) ·
  [Model archive](model/README.md)
- Pages and the canon service use separate workflows. The Vercel workflow requires manual
  dispatch with owner authorization. [Publishing guide](docs/PUBLISHING.md).
