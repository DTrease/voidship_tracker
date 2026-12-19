# Star systems and worlds: survey generator reference

What the starmap's random system generator draws on, and where it came from. Main source: *Stars of Inequity* (SoI), the Rogue Trader world-generator book, ch. 1 (printed pp. 8-41). Page refs are printed page numbers. The campaign is rules-lite, so only the flavour is used: no stats.

**Lore tiers.** SoI is 40k Koronus Expanse material, so everything here is **tier 2** (read back to 30k) unless marked. Named goods, pirate types and ruin species chosen for 30k are **tier 4** (invented). Koronus-only names (Egarian, Yu'vath, Stryxis, Rak'Gol, Kroot, Footfall, Calixis) are left out.

## How the generator works (index.html, `genSystem`)

1. The **original pass** is unchanged: star name, class, worlds by zone (inner / middle / outer), names, types, moons, population, one hook. Every star keeps the worlds it had before.
2. A **survey pass** (`surveyNotes`, its own random stream) adds a system feature, hazards, and for each world its environment, yields and sometimes a landmark.
3. The xenos roll runs as before.
4. An **extras pass** (`surveyExtras`) may add derelict stations, starship graveyards, a pirate haven or an extra belt.

**Eta Crucis is pinned** (`PINNED`): the ship is there, so it skips passes 2 and 4 and stays exactly as surveyed. Saved or edited systems are never regenerated either.

## System features (SoI pp. 8-12)

About 70% of systems get one, shown first in the system note.

| Feature | Flavour | What the generator does |
|---|---|---|
| Bountiful | rich in ore | more yields on every world; may add a belt |
| Gravity tides | orbits churn, but in-system transit is swift | note only |
| Haven | worlds kind to life | breathable air more likely |
| Ill-omened | crews whisper of a curse | graveyards more likely |
| Pirate den | 5-8 raiders based in the system | adds a pirate haven station; raiders are renegades, ork freebooters, aeldari corsairs, traitor reavers, void-clans or crusade deserters (tier 4) |
| Ruined empire | an old civilisation's remains | ruins on some worlds; derelicts more likely |
| Starfarers | a non-compliant power holds the void | one inhabited world gets "natives sail the void" |
| Stellar anomaly | warp routes steady, realspace treacherous | note only |
| Becalmed warp (SoI: warp stasis) | transit and astropathy slowed | note only |
| Warp turbulence | navigators wary | one world may be engulfed by a warp storm |

## Hazards (SoI pp. 14-17)

Up to two per system, added to the system note: radiation bursts (augers blinded in the inner system), solar flares, dust clouds, gravity riptides.

## Derelicts and graveyards (SoI pp. 15-17)

- **Derelict station** (about 1 system in 7), shown as a void station: an STC defence or monitor station, a hollowed ork rok, an aeldari orrery or gate, a xenos defence station or listening post, an old night hab or an abandoned explorator outpost. Sometimes it holds salvage.
- **Starship graveyard** (1 in 10), shown as a debris field: a routed invasion, two fleets that destroyed each other, lost explorers, a plundered convoy, skirmish wreckage, or hulks of no common origin.

## Worlds (SoI pp. 19-23)

For each solid world the generator rolls:
- **Body:** small, small and dense, large and dense, vast or low-mass (plain large isn't shown), plus low-g or high-g.
- **Air:** airless, or thin / moderate / heavy, and pure / tainted / toxic / corrosive / deadly. Habitable types lean towards breathable air; death worlds lean towards toxic.
- **Climate:** burning, hot, temperate, warm, cold or frozen, set by type and by zone.

## Yields (SoI pp. 27-31): the trade goods seed

Shown as "yields a, b, c" (at most three per world). The categories are SoI's; the specific goods are tier 4 except where noted.

- **Industrial metals:** iron, copper, lead, nickel, tin, tungsten, titanium, cobalt, chromium, bauxite. Always in demand for the war machine.
- **Ornamentals:** gold, silver, platinum, crux-gems (SoI), firestones, star sapphires, black marble, obsidian glass, blood-garnets. Sold to nobles.
- **Radioactives:** uranium, thorium, radium, fissile ore. Bought quietly by esoteric Mechanicum orders.
- **Exotic materials:** adamantium ore, ceramite earths, promethium (SoI), shimmercrystal and liquid gold (SoI), void-pearls, singing quartz. Rare and precious.
- **Organics** (only on worlds with life):
  - curatives: healing moss, blood-coral and similar
  - juvenat compounds: life-extending, toxic raw
  - toxins: poisons for less savoury buyers
  - vivid accessories: pelts, ivory, plumage, dyes for noble fashion
  - exotic compounds: singing flowers and undying wood (SoI), combat-stimm resin, dream-pollen
- **Staples** (tier 4; SoI has none): grain, livestock, algae cakes, fish, timber, fibre, fungus, fruit. Mostly on agri-worlds.
- **Manufactures** (tier 4): forge, hive, civilised, fortress, pleasure and knight worlds export finished goods such as lasguns, void armour, servitors, munitions, textiles and regiments.
- **Relics:** dark age caches and xenos ruins. These are rare on dead or barren worlds and more common in ruined empire systems.
- **Belts:** belts yield minerals, and ice belts yield water ice or volatiles.

## Landmarks (SoI pp. 32-33)

About 40% of solid worlds get one: a canyon, caverns, a crater, a peak or range, a volcano, a glacier (cold worlds), an inland or quicksilver sea (wet worlds), a perpetual storm (worlds with air), or a reef or whirlpool (ocean worlds).

## The planet viewer (index.html, `viz.build`)

Worlds, gas giants and their moons are drawn as holograms in the ship schematic's style: a dark solid body, a tight glowing rim, scan lines about 5px apart, a bright outline and the occasional glitch bar (more often when the hull is damaged; none with reduced motion). Land is a shade brighter than the sea, with relief contours; gas giants are banded. Worlds with air (all giants; rocky worlds unless airless, dead, barren or tomb) get a faint rim halo and a slow dashed envelope (halo only on ringed giants). Stars (and binary companions) are holo too: a lit body with slowly churning granulation cells, a hot rim, the corona spikes and dashed envelope as before; a black hole is a dark sphere showing only its rim. Asteroids, ice and debris fields and shattered worlds are lumpy holo rocks (debris wreckage stays as line boxes). Only stations and hulks stay wireframe. The look was tried first in `docs/mockups/planet-holo.html`.

When a world is selected, the viewer shows:
- **Surface features:** up to four. The survey's own landmark, ruins, dark age vault or warp storm comes first. Then 0-3 more are drawn at random, from features typical of the world type plus impact basins, canyons, mountain ranges, volcanoes and rifts. Gas giants get great storms, storm bands or dark vortices. They're spread round the globe and labelled.
- **Coastlines:** for worlds with open water (ocean, jungle, agri, hive, civilised, feudal, death and similar, unless airless or burning). Seas and a bright coastline come from a seeded wave field in the shader. Ocean worlds get about 5% land (islands); the others get 30-50%.
- **Ice caps:** large on frozen worlds and ice worlds, smaller on cold ones, sometimes thin on temperate ones, and bigger where the note mentions a glacier.

Lore worlds keep their known features and get no invented coastlines. Eta Crucis keeps the old single-feature roll and no coastlines; only its drawing style changed to the hologram (the user's choice, 2026-12-17). All of this is drawn on every device from a seed; nothing is stored.

## Not used yet

- SoI's native beasts (pp. 34-39), inhabitant development levels (pp. 40-41) and territory traits (pp. 24-26).
- *The Navis Primer*, *Edge of the Abyss* and *The Frozen Reaches* (named Koronus worlds, useful as templates).

## Rarity pass (2026-12-19)

The Imperium holds about a million worlds among hundreds of billions of stars, and forge worlds number a few hundred to a thousand of them. That's 40k lore read back to 30k (tier 2). So most generated worlds are empty and useless. After the type roll, `rarify()` keeps each notable type only at its `KEEP` chance and turns the rest into barren worlds for their orbit, each with a fresh note. It uses its own random stream, so names, moons and the system note roll as before. The keep rates are invented to fit (tier 4).

| Measured over 180,000 generated worlds | Per million worlds |
|---|---|
| forge world | ~780 |
| knight world | ~190 |
| hive world | ~900 |

- Death, jungle, ocean and desert worlds keep their type but lose their population 85% of the time.
- Void stations stay, but 80% stand derelict.
- Not touched: GM records (saved systems), the listed worlds of canon systems, and Eta Crucis (`PINNED`). The generated filler worlds of canon systems are rarified too.
- In about 4,200 systems around Rattigon: 29 forge worlds, 1 knight world, 25 hive worlds. A port appears in about 16% of systems.

## Orbital stations and ports (decided 2026-12-19)

Who has a station follows what lives there (the rule is the user's; the odds are tier 4):

- **Always, a great station:** forge, hive, civilised, agri, fortress, knight and war worlds. At least a full port (never a waystation); every one is kept, with no cap.
- **Always, a small station:** mining, shrine, pleasure and cemetery worlds. Penal worlds get a gaol station that only trades convict labour.
- **Sometimes, a tithe station:** feudal (35%) and feral (25%) worlds, which have no spaceflight of their own.
- **Fuel rigs and mining camps:** gas giants and belts only where the survey shows rigs or miners, and only reliably when the system has people to run them (otherwise 15%).
- **Crewed void stations** trade 60% of the time; derelicts never (salvage only). Pirate havens always; ork and aeldari worlds 15%.
- **Closed:** a quarantined, overrun, vox-silent or warp-stormed world keeps its station, but it doesn't answer (shown as closed in trade).
- **Uninhabited worlds:** none, except the odd colony on a wild world.

Measured over 20,000 generated systems: 28% have a port (0.4 per system); before, 16%. Each port is also drawn in orbit of its world in the planet viewer, with the same model its trade berth uses (kit-built ports show as the Imperator station there). Applies to Eta Crucis too (the user's choice): Cinder gained a station.

### Built-up systems (2026-12-19)

A system's development is the sum of its open inhabited worlds: throneworld 10, forge 5, hive 4, fortress/civilised/war 3, knight/agri 2, each lesser inhabited world 1. Weights and odds are tier 4.

- **Development 3+:** great worlds get further stations (orbital docks, defence platforms, naval anchorages, foundries, naval yards, void docks), and the moons of inhabited worlds may carry a station.
- **Development 5+:** giants and belts get rigs and mining camps whether or not the survey mentions them.
- **Cap:** 4 ports for a quiet system, up to 14 for a built-up one; every great world keeps its main port.
- **Sol:** 14 stations (Terra 5, Mars 3, Phobos, Deimos, three gas-giant rigs, a belt camp). Generated systems are almost unchanged: 29% have a port, 0.4 per system, 0.2% have five or more.
- The planet viewer draws up to four of a world's stations and lists the rest.

### Canon stations and port types (2026-12-19)

**Canon stations (tier 1, Horus Heresy lore from memory: verify).** These are as they stand in 008.M31, and replace the matching rolled ports. Goods are tier 4.
- **Sol:** the Ring of Iron at Mars (closed, Mars in schism); the Phalanx over Terra (Imperial Fists, closed); the Jovian shipyards at Jupiter (open).
- **Calth:** the orbital yards, wrecked in the Word Bearers' attack.
- **Kiavahr:** Deliverance, the Raven Guard fortress-moon, once the tech-guilds' prison-mine (closed).
- **Nocturne:** Prometheus, the Salamanders' fortress-moon (closed).

The Rogue Trader books' named ports (Footfall, Port Wander, Damaris and the rest) are Koronus Expanse places, post-Heresy, so they are not on the map.

**Port types (tier 2, patterns from Rogue Trader; wording my own).** Each gives a short description and sometimes one extra good and a want. There is at most one of each type per system.
- **Freeport** (Footfall pattern): frontier systems only.
- **Naval watch station** (Port Wander's first role).
- **Last port before the dark** (Port Wander later): frontier systems only.
- **Colony beacon** (Grace pattern): small colony ports only; closed.
- **Family claim** (Stars of Inequity).
- **Merchant guild dock.**

About a quarter of rolled ports get a type. Descriptions show in the trade view even before orbit; the stock still needs orbit.
