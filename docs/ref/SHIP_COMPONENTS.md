# Ship hulls and components (Rogue Trader)

Catalogue of every hull and starship component in three Rogue Trader books, summarised in our own words with stats and page references. The starship *rules* (characteristics, combat, crits, component states, crew and morale) are already in [CAMPAIGN.md](../CAMPAIGN.md#starships-rogue-trader-core-rulebook-chapter-8); this file is the parts list.

Compiled 2026-12-17 from the local text extracts in `sources/_text/` (gitignored; see [SESSIONS.md](../SESSIONS.md)).

| Code | Book | Pages used |
|---|---|---|
| **RT** | *Rogue Trader Core Rulebook*, ch. 8 | 194-208 |
| **BFK** | *Battlefleet Koronus*, ch. 1 | 6-43 |
| **ITS** | *Into the Storm*, ch. 4 | 151-165 |

Page numbers are the printed book pages, not PDF pages.

## Lore tier and era

- **Everything here is tier 2**: Rogue Trader is 40k material, used as campaign rules and inferred back to 30k. Heresy canon outranks it.
- **Era column** (my inference, tier 2): **30k** = the book places it in or before the Great Crusade. **post** = the book dates it after the Heresy, so it shouldn't exist in 008.M31 as written. **-** = the book gives no date.
- **Anachronisms** are collected at the end ([Not 30k as written](#not-30k-as-written)). The big ones: anything that worships the Emperor (forbidden under the Imperial Truth), and maker names from forge worlds in the Calixis Sector, which wasn't settled until M39.
- **Table values** were checked against each table's layout on the page (2026-12-17). Where a book's two tables disagree, both values are given, e.g. "3 (2 in t. 1-10)". The Mezoa Theta-7 drive has no stats anywhere in the book.

Abbreviations: **P / S / SP** = Power / Space / Ship Points. **T R F LC Cr BC GC** = transports, raiders, frigates, light cruisers, cruisers, battlecruisers, grand cruisers. **Str / Dmg / Crit / Rng** = weapon Strength (shots), damage, crit rating, range in VU. **★** = fitted to our ship now. **†** = may be fitted only once per ship.

## Our ship against the rules

The tracker's ship is a Sword-class frigate (RT 195): hull integrity 35, armour 18, Space 40, two **dorsal** weapon slots, no prow slot. Its fitted components (`COMPONENTS` in `index.html`) are all RT basics.

**Power and Space budget** (my arithmetic from the tables below):

| Component | Power | Space |
|---|---|---|
| Jovian Class 2 drive | **+45 generated** | 10 |
| Strelov 1 warp engine | 10 | 10 |
| Geller field | 1 | 0 |
| Single void shield | 5 | 1 |
| Combat bridge | 1 | 1 |
| M-1.r life sustainer | 3 | 1 |
| Voidsmen quarters | 1 | 3 |
| M-100 auger array (external) | 3 | 0 |
| Sunsear laser battery | 6 | 4 |
| **Subtotal** | **30 / 45** | **30 / 40** |

- **The four cargo bays** are not RT components. If each counts as a *Cargo Hold and Lighter Bay* (P1 S2), the four add P4 S8, for **P 34/45, S 38/40**. That reading is our choice, not the book's.
- **The second dorsal slot** (the wireframe's `battery2` aft battery) is free. With the four bays, only a 2-Space weapon fits: Mars macrocannons (P4 S2) bring it to exactly S 40/40. A second Sunsear (S4) needs one bay removed.
- **The prow lance** (`lance` upgrade) breaks the rules for a Sword: lances on frigates must sit in a prow slot, and a Sword has none (RT 202). The *Firestorm* (ITS 152) is a Sword redesigned around a prow lance (dorsal 1, prow 1). The book calls it recent, so it's post-Heresy as written.
- **The launch bay**: frigates can't take a launch bay component. BFK 11 gives every ship room for one shuttle or lighter per 5 Space (8 for a Sword), plus 4 more per Cargo Hold and Lighter Bay. The tracker's "launch bay" fits as that built-in small-craft bay, at no cost.
- **Chameleon paintwork** (a no-location component on the page) is not in any of these books. It's homebrew (tier 4).

### Where a component sits on the wireframe

The tracker places components in wireframe sections (`DMG_SECTIONS`). A suggested home for each category:

| Section (`at`) | Components |
|---|---|
| `plasma` | plasma drives, auxiliary plasma banks |
| `engines` | warp engines, Geller fields, warp antenna, warp sextant, runecaster |
| `defense` | void shields, flak turrets, micro-laser grid, countermeasures, jamming system, empyrean mantle |
| `bridge` | bridges, cogitator interlink, gyro-stabilisation matrix |
| `crew` | life sustainers, crew quarters, most facilities (medicae, arboretum, shrine and so on) |
| `prow` | auger arrays, prow weapons, nova cannon, torpedo tubes, armoured or reinforced prow, power ram |
| `broadside` / `battery2` | dorsal, port and starboard weapons (our Sword's two dorsal mounts) |
| `wings` | weapons on the wing mounts |
| `cargo` | cargo holds, ship's stores, shadowblind bays, mining facilities |
| `hangar` | landing bays, pilot chambers, drop pod bays, small craft repair deck |
| `none` | hull-wide fits: armour plating, bulkheads, field bracing, tenebro-maze, retro-thrusters |

## Building and refitting

These add to the rules already in CAMPAIGN.md.

- **Craftsmanship** (BFK 17). Each component comes in Poor, Common, Good or Best:

  | Grade | Power | Space | SP | Morale on fitting |
  |---|---|---|---|---|
  | Poor | -2 generated or +1 used | +1 | -1 (min 1) | -1d5 |
  | Common | 0 | 0 | 0 | 0 |
  | Good | +1 generated or -1 used, *or* -1 Space | | +1 | 0 |
  | Best | +1 generated or -1 used | -1 | +2 | +1d5 |

  Weapons use their own table instead. Poor: two of -1 Str, +1 Crit, -1 Rng, +1 Space. Good: one of +1 Dmg, -1 Space. Best: two of +1 Str, +1 Dmg, -1 Crit, +1 Rng, -1 Space. No value can be pushed to 0 this way, and a component needing 0 Power or Space stays at 0.
- **Install time** (BFK 18): essential components take 2 weeks, plus 1 week per extra SP. Supplemental components take 1 week per SP.
- **Availability** (BFK 19, extending RT 207): 1 SP = Scarce, 2 = Rare, 3 = Very Rare, 4 = Extremely Rare, 5 = Near Unique, 6 = Unique. Archeotech is at least Extremely Rare, xenotech at least Near Unique.
- **Where to refit** (BFK 19): backwater (one step rarer, +1d10 days), civilised (no change), colonial (essentials one step rarer, +1d5 days), deep void station (easier to find but -5 to buy, -1 day), feral or feudal (no parts, plenty of crew), liege (one step rarer, +1 day), mining (cheap hull repairs), naval installation (one step easier, needs Navy standing, fast repairs).
- **External components** need no Space and can only be harmed by a critical hit (RT 191).

## Hulls

RT hulls are also in CAMPAIGN.md. Weapon slots: Pr = prow, D = dorsal, P/S = port/starboard, K = keel.

| Hull | Class | Spd | Man | Det | HI | Arm | Tur | Space | SP | Slots | Notes | Era | Ref |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Universe mass conveyor | T | 2 | -20 | +5 | 65 | 12 | 1 | 94 | 45 | D1 P1 S1 | 12 km. 4 main holds built in; +10 Power genetorium; Speed can't be raised | - | BFK 30 |
| Goliath factory ship | T | 3 | -10 | +4 | 50 | 14 | 1 | 40 | 25 | D1 P1 S1 | Mechanicus star-plasma refinery; 2 main holds; +10 Power if it harvests yearly | - | BFK 29 |
| Jericho pilgrim vessel | T | 3 | -10 | +5 | 50 | 12 | 1 | 45 | 20 | Pr P S | Main hold built in | - | RT 194 |
| Vagabond merchant trader | T | 4 | -5 | +10 | 40 | 13 | 1 | 40 | 20 | D Pr | Main hold built in | - | RT 194 |
| Carrack transport | T | 4 | -5 | +10 | 45 | 15 | 1 | 38 | 25 | D2 | Armed freighter; main hold built in | post | BFK 29 |
| Loki Q-ship | T | 4 | -5 | +10 | 40 | 13 | 1 | 45 | 21 | D1 Pr1 | Freighter hiding warship guns; main hold; always *Wolf in Sheep's Clothing* | - | ITS 151 |
| Orion star clipper | T | 10 | +25 | +10 | 35 | 12 | 1 | 40 | 25 | D1 K1 | Fast courier; main hold; can't add armour | - | ITS 151 |
| Viper scout sloop | R | 11 | +30 | +25 | 25 | 14 | 1 | 29 | 27 | D1 | Smallest warp-capable Navy ship | - | BFK 28 |
| Iconoclast destroyer | R | 10 | +25 | +10 | 28 | 14 | 1 | 32 | 29 | D2 | Pirate staple; +2 HI on long repairs | - | BFK 28 |
| Cobra destroyer | R | 10 | +30 | +10 | 30 | 15 | 1 | 35 | 30 | D1 Pr1 | Torpedo boat, quick to build | - | ITS 152 |
| Hazeroth privateer | R | 10 | +23 | +12 | 32 | 14 | 1 | 35 | 30 | D Pr | | - | RT 194 |
| Havoc merchant raider | R | 9 | +25 | +10 | 30 | 16 | 1 | 40 | 35 | D Pr | | - | RT 195 |
| Meritech Shrike raider | R | 10 | +25 | +20 | 30 | 16 | 2 | 35 | 34 | D1 Pr1 | Heretech cabling: +5 to hit | post | BFK 28 |
| Claymore corvette | F | 8 | +18 | +12 | 30 | 17 | 1 | 38 | 38 | D2 | Cheap wartime escort | post | BFK 27 |
| Falchion frigate | F | 8 | +17 | +14 | 36 | 18 | 1 | 34 | 42 | Pr1 D2 | Voss torpedo tubes built in (half load) | post | BFK 26 |
| **Sword frigate** ★ | F | 8 | +20 | +15 | 35 | 18 | 2 | 40 | 40 | D2 | Our ship. 1.6 km, ~26,000 crew; laser weapons and turrets | - | RT 195 |
| Firestorm frigate | F | 7 | +20 | +15 | 38 | 18 | 1 | 40 | 41 | D1 Pr1 | A Sword rebuilt around a prow lance | post | ITS 152 |
| Tempest strike frigate | F | 8 | +18 | +12 | 36 | 19 | 1 | 42 | 40 | D2 | Short-range brawler; Calixis-built | post | RT 195 |
| Turbulent heavy frigate | F | 7 | +18 | +15 | 40 | 20 | 1 | 42 | 42 | D2 | Drive +2 Power; -5 Command (old vox pipes) | - | BFK 27 |
| Dauntless light cruiser | LC | 7 | +15 | +20 | 60 | 19 | 1 | 60 | 55 | Pr P S | | - | RT 196 |
| Endeavour light cruiser | LC | 6 | +12 | +15 | 60 | 20 | 2 | 58 | 57 | P1 S1 Pr2 | Voss torpedo tubes built in | - | BFK 26 |
| Defiant light cruiser | LC | 6 | +12 | +15 | 60 | 20 | 2 | 55 | 58 | P1 S1 Pr1 | Carrier: 2 launch bays built in | - | BFK 26 |
| Lathe monitor-cruiser | LC | 5 | +12 | +15 | 63 | 20 | 1 | 60 | 55 | D1 Pr1 P1 S1 | Mechanicus explorer, long endurance | post | ITS 152 |
| Secutor monitor-cruiser | LC | 5 | +12 | +15 | 65 | 20 | 2 | 58 | 58 | D1 Pr1 P1 S1 | War Lathe; may take cruiser void shields | post | ITS 152 |
| Lunar cruiser | Cr | 5 | +10 | +10 | 70 | 20 | 2 | 75 | 60 | Pr P2 S2 | Simple design from "the dawn of the Imperium"; base for the Dominator and Gothic (BFK 25) | **30k** | RT 196 |
| Tyrant cruiser | Cr | 5 | +10 | +10 | 70 | 20 | 2 | 77 | 61 | Pr1 P2 S2 | Long-range plasma broadsides | post | ITS 153 |
| Dictator cruiser | Cr | 5 | +8 | +18 | 70 | 20 | 3 | 65 | 63 | Pr1 P2 S2 | Carrier rebuilt from a Lunar; 2 launch bays | - | BFK 24 |
| Ambition cruiser | Cr | 5 | +12 | +15 | 66 | 17 | 2 | 75 | 57 | Pr1 P2 S2 | Privately commissioned luxury cruiser | post | BFK 24 |
| Conquest star galleon | Cr | 4 | +5 | +10 | 65 | 16 | 1 | 56 | 52 | P2 S2 | Armed treasure ship; 2 main holds; takes transport or cruiser parts | **30k** | BFK 23 |
| Overlord battlecruiser | BC | 5 | +10 | +10 | 70 | 20 | 2 | 78 | 64 | Pr1 P2 S2 D1 | Pure gunship | post | BFK 22 |
| Mars battlecruiser | BC | 5 | +10 | +10 | 70 | 20 (24 fore) | 2 | 54 | 71 | Pr1 P2 S2 D1 | Nova cannon, armoured prow and 2 launch bays built in | post | BFK 22 |
| Chalice battlecruiser | BC | 6 | +10 | +10 | 70 | 19 | 2 | 75 | 63 | Pr1 P2 S2 D1 | Drive +4 Power; 25% extra fire on each crit | post | BFK 22 |
| Armageddon battlecruiser | BC | 5 | +10 | +10 | 70 | 20 | 2 | 73 | 63 | Pr1 P2 S2 D1 | Rebuilt Lunar; only 3 months' stores | post | BFK 23 |
| Avenger grand cruiser | GC | 5 | +5 | +10 | 90 | 21 | 3 | 90 | 70 | P3 S3 | 7.5 km, 141,000 crew; close-range broadside brawler | **30k** | BFK 20 |
| Repulsive grand cruiser | GC | 5 | +8 | +10 | 85 | 19 | 3 | 90 | 69 | P2 S2 Pr1 D1 | Fast; "cursed" (-10 Navigation in the warp); can't add armour | **30k** | BFK 20 |
| Exorcist grand cruiser | GC | 4 | +4 | +9 | 85 | 20 | 3 | 80 | 71 | P3 S3 | Long-patrol carrier; 2 launch bays built in | - | BFK 21 |

- **Battlecruisers** were designed in the late M36 (BFK 21), so as written none exist in 008.M31.
- **Grand cruisers** are relics of the early Imperium in 40k, which suggests they were front-line ships during the Great Crusade (tier 2 inference). They may use cruiser-only components.
- **Star galleons** are said to have been commissioned for the first Rogue Traders on the Emperor's orders (BFK 23). In 30k they would be fairly new ships, not relics.

## Essential components

A ship carries exactly one of each type.

### Plasma drives

| Drive | Hulls | Power | Space | SP | Effect | Era | Ref |
|---|---|---|---|---|---|---|---|
| Jovian Class 1 | T | 35 gen | 8 | - | Standard transport drive | - | RT 199 |
| Lathe Class 1 | T | 40 gen | 12 | +1 | More power, more space | post | RT 199 |
| **Jovian Class 2** ★ | R F | 45 gen | 10 | - | Standard escort drive | - | RT 199 |
| Jovian Class 3 | LC | 60 gen | 12 | - | | - | RT 199 |
| Jovian Class 4 | Cr | 75 gen | 14 | - | | - | RT 199 |
| Jovian 8.1 / 8.2 / 8.3 / 8.4 | F / LC / Cr / GC | 44 / 59 / 74 / 93 gen | 11 / 13 / 15 / 20 | +1 | Rugged: ignore damage, depressurisation or a crit to it on 4+ (d10) | - | BFK 31 |
| Jovian 4.5 "Warcruiser" | LC / Cr | 65 / 85 gen | 14 / 17 | 2 | Extra power for lance-heavy ships | - | ITS 156 |
| Lathe 2a "Sprint Trader" / 2b "Escort" | T / R F | 40 / 47 gen | 14 | 2 | +1 Speed, +3 Man | post | ITS 156 |
| Mezoa Theta-7 | T (civilian) | not given | not given | not given | +2 Speed, +5 Man; drive crits always roll worst. Missing from BFK's table 1-8 | - | BFK 31 |
| Saturnine 4A "Ultra" | BC | 90 gen | 14 | - | Cruiser hull, battleship power | - | BFK 33 |
| Saturnine Class 5 | GC | 95 gen | 18 | - | | - | BFK 33 |

### Warp engines

| Engine | Hulls | Power | Space | SP | Effect | Era | Ref |
|---|---|---|---|---|---|---|---|
| **Strelov 1** ★ | T R F | 10 | 10 | - | Standard | - | RT 199 |
| Strelov 2 | LC Cr | 12 | 12 | - | Standard | - | RT 199 |
| Miloslav G-616.b | T R F | 8 | 10 | - | Half journey time, but a warp encounter roll every 3 days, not 5 | **30k** | BFK 31 |
| Miloslav H-616.b | LC Cr | 10 | 12 | - | As above | **30k** | BFK 31 |
| Markov 1 | T R F | 12 | 12 | 1 | Journeys 1d5 weeks shorter | - | ITS 156 |
| Markov 2 | LC | 13 | 13 | 1 | Journeys 1d10 days shorter | - | ITS 156 |

- The Miloslav is described as experimental tech from the early Imperium, later distrusted (tier 2 inference: in use in 30k).
- RT's warp travel times differ from our campaign's time displacement table, which wins. Before any of these effects goes on the site, they need restating against that table (for example "halve the jump").

### Geller fields

| Field | Hulls | Power | Space | SP | Effect | Ref |
|---|---|---|---|---|---|---|
| **Geller field** ★ | all | 1 | 0 | - | Standard | RT 199 |
| Warpsbane hull | all | 1 | 0 | +2 | +10 Navigation (warp); warp encounters rolled twice, Navigator picks. Saint-statue focus: see anachronisms | RT 199 |
| Belecane 90.r | all | 1 | 0 | - | +10 Navigation, but -20 on warp encounter rolls (it flickers) | BFK 32 |
| Emergency field | all | 2 | 0 | - | Switches on by itself on 3+ (d10) if the ship falls into the warp unexpectedly | ITS 156 |

### Void shields

| Shield | Hulls | Power | Space | SP | Shields | Effect | Ref |
|---|---|---|---|---|---|---|---|
| **Single array** ★ | all | 5 | 1 | - | 1 | | RT 199 |
| Multiple array | Cr | 7 | 2 | - | 2 | | RT 200 |
| Triple array | GC | 9 | 3 | - | 3 | Grand cruiser field decks | BFK 32 |
| Voss "Glimmer" | all | 3 | 1 | - | 1 | Cheap, but each blocked hit gets through on 1-3 (d10) | BFK 32 |
| Voss "Glimmer" multiple | Cr | 5 | 1 | - | 2 | As above | BFK 32 |
| Repulsor shield | all | 6 | 1 | - | 1 | No manoeuvre penalties in nebulae, ice rings or particle clouds | ITS 156 |
| Repulsor array | Cr | 8 | 1 | - | 2 | As above | ITS 157 |
| Castellan shield (archeotech) | all | 5 | 1 | 2 | 1 | Enginseer test (-10) doubles shields for one enemy turn per round | ITS 161 |
| Castellan array (archeotech) | Cr | 7 | 2 | 2 | 2 | As above | ITS 161 |

### Bridges

Frigate figures are given first, then cruiser figures.

| Bridge | Hulls | Power | Space | SP | Effect | Ref |
|---|---|---|---|---|---|---|
| **Combat bridge** ★ | T R F / LC Cr | 1 / 2 | 1 / 2 | - | +10 to repair tests while undamaged | RT 200 |
| Command bridge | R F / LC Cr | 2 / 3 | 1 / 2 | +1 | +5 captain's Command, +5 to hit; unpowered by a crit on 3+ | RT 200 |
| Commerce bridge | T | 1 | 1 | - | +50 AP to Trade objectives | RT 200 |
| Armoured bridge | R F / LC Cr | 2 / 3 | 2 / 2 | - | Shrugs off crit, damage or loss of power on 4+ (d10) | RT 200 |
| Ship master's bridge | Cr | 4 | 3 | - | +5 Pilot and Navigation, +10 to hit | RT 200 |
| Exploration bridge | T R F / LC Cr | 4 | 1 / 2 | 1 | +5 Detection on active augury; +50 AP to Exploration | ITS 157 |
| Fleet flag bridge | BC GC | 4 | 4 | +1 | +10 Command for officers; +5 Pilot and Navigation for allies within 30 VU | BFK 32 |
| Flight command bridge | LC Cr | 2 | 2 | - | +5 Command with attack craft; readying squadrons always succeeds | BFK 32 |
| Invasion bridge | Cr | 4 | 3 | - | +10 to hit planetary targets | BFK 32 |
| Bridge of antiquity (archeotech) | T R F / LC Cr | 1 / 2 | 1 | 2 | +10 Command and social tests on the bridge; +5 Man | RT 207 |

### Life sustainers

| Sustainer | Hulls | Power | Space | SP | Effect | Ref |
|---|---|---|---|---|---|---|
| **M-1.r** ★ | T R F / LC Cr | 3 / 4 | 1 / 2 | - | Stale air: every Morale loss is 1 higher | RT 200 |
| Vitae pattern | T R F / LC Cr | 4 / 5 | 2 / 3 | - | Standard, no drawback | RT 200 |
| Clemency pattern | T R F / LC Cr | 4 / 5 | 4 / 5 | - | +1 Morale; depressurisation losses -4 | BFK 32 |
| Ancient sustainer (archeotech) | T R F / LC Cr | 2 | 1 / 2 | 2 | +2 Morale; non-combat crew losses -1 | RT 206 |

### Crew quarters

| Quarters | Hulls | Power | Space | SP | Effect | Ref |
|---|---|---|---|---|---|---|
| Pressed-crew quarters | T R F / LC Cr | 1 / 2 | 2 / 3 | - | -2 Morale | RT 200 |
| **Voidsmen quarters** ★ | T R F / LC Cr | 1 / 2 | 3 / 4 | - | Standard | RT 200 |
| Bilge-rat quarters | T R F / LC Cr | 1 / 2 | 2 / 3 | - | -3 Morale; depressurisation crew losses -2 | BFK 33 |
| Clan-kin quarters | T R F / LC Cr | 1 / 2 | 4 / 5 | 1 | +5 against boarders; every Morale loss 1 lower | ITS 157 |
| Cold quarters | T R F / LC Cr | 3 / 4 | 4 / 5 | +1 | Spare crew in cryo: once per session, cancel one Crew Population loss | ITS 157 |

### Augur arrays

All external (0 Space).

| Array | Power | SP | Effect | Ref |
|---|---|---|---|---|
| **M-100** ★ | 3 | - | Navy standard | RT 201 |
| M-201.b | 5 | - | +5 Detection | RT 201 |
| R-50 auspex multi-band | 4 | - | +5 to avoid hazards, -2 Detection; +50 AP to Exploration | RT 202 |
| Deep void array | 7 | +1 | +10 Detection | RT 202 |
| BG-15 assault scanners | 5 | - | +5 to hit planets; +50 AP to Military | BFK 33 |
| X-470 Ultimo | 6 | - | +10 Detection, +15 against silent running; enemies get +5 to hit it | BFK 33 |
| Logis-targeter (archeotech) | 5 | 2 | +5 Detection, +5 to hit | RT 207 |

## Weapons

| Weapon | Hulls | P | S | SP | Str | Dmg | Crit | Rng | Notes | Ref |
|---|---|---|---|---|---|---|---|---|---|---|
| **Macrobatteries** | | | | | | | | | | |
| Thunderstrike macrocannons | all | 2 | 2 | 1 | 3 | 1d10+1 | 6 | 4 | Old and weak | RT 203 |
| Mars macrocannons | all | 4 | 2 | 1 | 3 | 1d10+2 | 5 | 6 | The common battery | RT 203 |
| Mars macrocannon broadside | LC Cr | 4 | 5 | 1 | 6 | 1d10+2 | 5 | 6 | Port or starboard only | RT 203 |
| **Sunsear laser battery** ★ | all | 6 | 4 | 1 | 4 | 1d10+2 | 4 | 9 | Navy frigate standard | RT 203 |
| Ryza plasma battery | all | 7 (8 in t. 8-5) | 4 | 2 | 4 | 1d10+4 | 4 | 5 | Crit 1-2 hits two components | RT 203 |
| Stygies macrocannons | all | 4 | 3 | 1 | 3 | 1d10+2 | 5 | 5 | -3 to target's armour for the salvo | BFK 34 |
| Disruption macrocannons | all | 4 | 2 | 2 | 3 | 1d10+1 | - | 5 | Ignores armour; each 5 damage unpowers a random component; no hull damage | BFK 34 |
| Disruption broadside | LC Cr | 6 | 5 | 2 | 6 | 1d10+1 | - | 5 | As above | BFK 34 |
| Hecutor plasma battery | LC Cr | 8 | 3 | 2 | 3 | 1d10+2 | 4 | 11 | Very long range; crit 1-2 hits two | BFK 34 |
| Hecutor plasma broadside | BC GC | 12 | 5 | 2 | 5 | 1d10+2 | 4 | 11 | As above | BFK 34 |
| Bombardment cannons | LC Cr | 5 | 5 | 3 (2 in t. 1-10) | 3 | 1d10+6 | 2 | 4 | Prow, dorsal or keel; +1 to crit rolls; planetary assault | BFK 34 |
| Jovian missile battery | all | 3 | 1 | 1 | 5 | 1d10+1 | 6 | 6 | Fires every other turn | ITS 158 |
| Mezoa macrocannons | all | 4 | 4 | 1 | 4 | 1d10+3 | 5 | 5 | Harder-hitting Mars variant | ITS 158 |
| Pyros melta-cannons | all | 4 | 3 | 2 | 3 | 1d10+4 | 4 | 4 | Its crits are always Fire! | ITS 158 |
| Lathe grav-culverin broadside | LC Cr | 5 | 5 | 1 | 6 | 1d10+3 | 6 | 5 | Can trade damage (1d10+1) for +2 range | ITS 158 |
| Sunsear las-broadside | LC Cr | 9 | 6 | 1 | 6 | 1d10+2 | 4 | 9 | Port or starboard only | ITS 158 |
| **Lances** (ignore armour) | | | | | | | | | | |
| Starbreaker lance | all | 6 | 4 | 2 | 1 | 1d10+2 | 3 | 5 | Weaker copy of the Titanforge | RT 203 |
| Titanforge lance | all | 9 | 4 | 2 | 1 | 1d10+4 | 3 | 6 | STC standard | RT 203 |
| Titanforge lance battery | all | 13 | 6 | 2 | 2 | 1d10+4 | 3 | 6 | | RT 203 |
| Sunhammer lance | all | 9 | 4 | 2 | 1 | 1d10+3 | 3 | 9 | Long-range Titanforge | ITS 158 |
| Sunhammer lance battery | all | 13 | 6 (4 in t. 4-3) | 2 | 2 | 1d10+3 | 3 | 9 | | ITS 158 |
| Mezoa hybrid lance | all | 9 | 4 | 3 | 1 | 1d10+5 | 4 | 4 | Short range, high damage | BFK 35 |
| Mezoa hybrid lance battery | LC Cr | 13 | 6 | 3 | 2 | 1d10+5 | 4 | 4 | | BFK 35 |
| Voidsunder lance battery | LC Cr | 15 | 8 | 3 | 1 | 1d10+4 | 3 | 6 | Prow only (dorsal on grand cruisers) | BFK 35 |
| Godsbane lance | BC GC | 9 | 4 | 3 | 1 | 1d10+2 | 3 | 12 | Near-relic; 1d10 damage beyond 20 VU | BFK 34 |
| Godsbane lance battery | BC GC | 13 | 6 | 3 | 2 | 1d10+2 | 3 | 12 | As above | BFK 35 |
| Las-burner | F or smaller | 7 | 3 | 2 | 2 | 1d5+1 | 3 | 3 | Mini-lance, dorsal or keel; +5 to boarding | BFK 35 |
| **Nova cannons** (prow, cruisers) | | | | | | | | | | |
| Mars nova cannon | Cr | 3 | 7 | 3 | 1d5 hits | 2d5+4 | 10s | 6-40 | Blast at a point; ignores armour; every 10 rolled is a crit | BFK 36 |
| Ryza nova cannon | Cr | 4 | 7 | 4 | 1d5 hits | 2d5+5 | 10s | 6-36 | Bad misses crit the firing ship | BFK 37 |

- **Lances on frigates** and smaller must go in a prow slot (RT 202).
- **Prow weapons** on frigates fire forward only. On light cruisers and up they fire forward and to both sides (ITS 158).
- **Nova cannons** fire every other turn at -20, and can't fire after a hard manoeuvre or while crippled (BFK 15).

### Torpedoes and tubes

Tubes go in a prow or keel slot. A damaged or destroyed tube with torpedoes loaded explodes on 10% (2d5 hull damage). Torpedoes ignore void shields but are shot at by turrets (BFK 6-10, 37).

| Tubes | Hulls | P | S | SP | Salvo | Stored | Notes |
|---|---|---|---|---|---|---|---|
| Voss | all | 1 | 5 | 1 | 2 | 12 (+2 loaded) | |
| Gryphonne | R F LC Cr | 2 | 6 | 1 | 4 | 24 (+4) | Small-ship standard |
| Mars | LC Cr | 2 | 8 | 2 | 6 | 42 (+6) | |
| Fortis | LC Cr | 2 | 8 | 3 | 6 | 42 (+6) | +2 VU on launch |

| Torpedo | Dmg | Crit | Effect | Availability |
|---|---|---|---|---|
| Plasma | 2d10+14 | 10 | Standard | Rare |
| Boarding | 2d10+11 | - | Delivers a hit-and-run raid instead of hull damage | Very Rare |
| Melta | 2d10+15 | 9+ | Every damaging hit starts a Fire! | Extremely Rare |
| Virus | 2d10+10 | - | 3d10 Crew Population and 2d10 Morale, repeating until contained | Near Unique |
| Vortex | 2d10+5 | 6+ | Ignores armour; -1d5 Morale per hit | Unique |

All torpedoes move 10 VU a turn with a 60 VU range, and each re-rolls low damage dice. Guidance: standard +20; guided +20 and can be steered; seeking +30; short-burn +15, 15 VU a turn, 30 VU range.

### Attack craft and landing bays

- **Landing bays** go in a port or starboard slot (BFK 36). Each point of bay Strength holds a squadron of fighters, one of bombers and one of assault boats or shuttles.
- **Bay types** (Strength in brackets): Jovian escort bay (LC Cr, P1 S4 SP1, Str 1); Jovian landing bay (Cr, P1 S6 SP2, Str 2); Lathe landing bay (Cr, P1 S5 SP2, Str 2; its open mouth depressurises if it loses power); hold landing bay (transports only, replaces a main hold, P1 SP2, Str 2, -5 HI and -5 Man).
- **Craft ratings** (BFK 14): Imperial fighters, bombers and assault boats. Bombers deal 1d10+4 a hit and ignore shields. Turrets give +5 a point to shoot down craft or torpedoes.
- **Frigates** have no launch bay; see [Our ship](#our-ship-against-the-rules) for the built-in shuttle bay.

## Other supplemental components

| Component | Hulls | P | S | SP | Effect | Ref |
|---|---|---|---|---|---|---|
| **Cargo and passengers** | | | | | | |
| Cargo hold and lighter bay | R F LC Cr | 1 | 2 | 1 | -3 Man; +50 AP to Trade or Criminal | RT 203 |
| Compartmentalised hold | R F LC Cr | 2 | 5 | 1 | +100 AP to Trade | RT 203 |
| Main cargo hold | T | 2 | 4 | 1 | +125 AP to Trade | RT 203 |
| Luxury passenger quarters | all | 2 | 1 | 1 | -3 Morale; +100 AP to Trade, Criminal or Creed | RT 203 |
| Barracks | all | 2 | 4 | 2 | +100 AP to Military; +20 to boarding with troops aboard | RT 203 |
| Brig | all | 1 | 1 | 1 | +1 Morale, +5 Intimidate; +25 AP for prisoner work | BFK 37 |
| Ship's stores | LC Cr / T GC | 1 | 5 / 10 | 2 | Holds spare components; +2 HI on long repairs | BFK 37 |
| Shadowblind bays | all | 3 | 4 | 2 | Hidden mirror holds; +50 AP Trade, +75 Criminal | ITS 159 |
| Xenos habitats | all | 2 | 1 | 1 | -2 Morale; +10 social with xenos guests | ITS 159 |
| **Augments** | | | | | | |
| Augmented retro-thrusters | R F / T LC / Cr | 3 / 4 / 5 | 0 | 2 | +5 Man; external | RT 203 |
| Reinforced bulkheads | T R F / LC Cr | 0 | 2 / 3 | 2 | +3 HI | RT 203 |
| Armour plating † | T R F / LC Cr | 0 | 1 / 2 | 2 | +1 Armour, -2 Man | RT 204 |
| Armoured prow † | Cr | 0 | 4 | 2 | +4 fore armour; no prow guns; +1d10 ram | RT 204 |
| Reinforced prow † | T R F / LC Cr | 0 | 2 / 3 | 1 | +2 fore armour; +1d5 ram | ITS 159 |
| Tenebro-maze † | T R F / LC Cr | 1 / 2 | 2 / 3 | 2 | +10 against boarders; defender picks which component a crit hits | RT 205 |
| Auxiliary plasma banks | T R F / LC Cr | +8 / +10 gen | 5 / 6 | 1 | If damaged: 1d5 hull damage and the drive catches fire | ITS 159 |
| Field bracing | all | 1-3 | 1 | 2 | +2 HI per Power fed to it (max +6) | BFK 38 |
| Flak turrets † | all | 1 | 1 | 1 | +1 Turret when firing, -10 Detection | BFK 38 |
| Defensive countermeasures † | all | 1 | 1 | 2 | Single use: -20 to hit it (torpedoes -30) for 1d5+1 turns | BFK 38 |
| Fire suppression † | T R F / LC Cr / GC | 1 / 2 / 3 | 1 / 2 / 3 | 2 | Put out one fire a turn (Tech-Use -10) | BFK 38 |
| Lux net | all | +10 gen | 2 | 2 | Solar sail; only while stationary in a system; speeds repairs | BFK 38 |
| Minelayer bay | T LC Cr | 1 | 4 | 1 | Three minefields per load | BFK 38 |
| Power ram † | LC Cr | 2 | 0 | 2 | +1d10 ram damage; external | BFK 38 |
| Drop pod launch bays | all | 1 | 3 | 2 | 20 pods, launches 10 a turn; +50 AP to Military | ITS 159 |
| Empyrean mantle | T R F / LC Cr | 3 / 5 | 0 | 2 | Much harder to find on silent running; external | ITS 159 |
| **Facilities** (one each) | | | | | | |
| Extended supply vaults | all | 1 | 4 | 2 | Doubles time in the void; +1 Morale; +1 HI on long repairs | RT 205 |
| Crew reclamation facility | all | 1 | 1 | 1 | Crew losses -3 (min 1), Morale losses +1 | RT 205 |
| Munitorium | T R F / LC Cr | 2 / 3 | 3 / 4 | 2 | Macrobattery damage +1; explodes if damaged | RT 205 |
| Temple-shrine (see anachronisms) | all | 1 | 1 | 1 | +3 Morale; +100 AP to Creed | RT 205 |
| Librarium vault | all | 1 | 1 | 1 | +10 Investigation aboard | RT 205 |
| Trophy room | all | 1 | 1 | 1 | +50 AP to Exploration, Trade or Criminal | RT 206 |
| Observation dome | all | 0 | 1 | 1 | +1 Morale; +50 AP to Exploration | RT 206 |
| Murder-servitors | all | 1 | 1 | 2 | +20 to hit-and-run; the raider picks the crit | RT 206 |
| Cloudmining facility † | T | 3 | 4 | 1 | Mine comets for water, Morale or profit | BFK 39 |
| Hydraphur jamming system † | all | 4 | 0 | 1 | -20 to focused augury on it; no silent running | BFK 39 |
| Manufactorum † | LC Cr | 2 | 1 | 2 | +10 to repairs; makes small items | BFK 39 |
| Medicae deck † | all | 2 | 1 | 1 | +20 Medicae | BFK 39 |
| Melodium † | all | 1 | 1 | 1 | +1 Morale, +10 social | BFK 39 |
| Plasma scoop † | R F / LC Cr | 2 / 3 | 3 / 4 | 3 | Refuel from gas giants (risky); not on grand cruisers | BFK 40 |
| Pilot's chamber † | all | 1 | 1 | 1 | +2 to attack craft ratings | BFK 40 |
| Salvage systems † | T LC Cr | 5 | 3 | 3 | Strip components from hulks; -5 Man | BFK 40 |
| Small craft repair deck † | LC Cr | 2 | 2 | 1 | Recover lost attack craft | BFK 40 |
| Spacedock piers † | T (50+ Space) GC | 7 | 14 | 4 | Docks four ships; acts as a station | BFK 40 |
| Arboretum | T R F / LC Cr | 2 | 2 / 3 | 1 | Doubles time in the void; +2 Crew Population | ITS 160 |
| Asteroid mining facility | all | 6 | 10 | 3 | Mining endeavours (+200 AP) | ITS 160 |
| Astropathic choir-chambers | all | 1 | 1 | 1 | +10 to astrotelepathy; +5 VU psychic range | ITS 160 |
| Broadband hymn-casters (see anachronisms) | all | 3 | 0 | 1 | Jams vox within 30 VU; +10 Intimidate | ITS 161 |

## Archeotech and xenotech

**Archeotech** is open only through the *Reliquary of Mars* history, a background package, the warrant, or the GM. Items already listed above: Castellan shields, bridge of antiquity, ancient sustainer, logis-targeter.

| Component | Hulls | P | S | SP | Effect | Ref |
|---|---|---|---|---|---|---|
| Modified drive | any drive | as base | base -4 | 3 | +1 Speed | RT 206 |
| Teleportarium | all | 1 | 1 | 1 | Hit-and-run with no pilot test, +20 | RT 207 |
| Cypra-pattern drive | T / R F | 30 / 40 gen | 10 / 12 | 2 | +15 to silent running; -15 to detect it | BFK 42 |
| Warp antenna | all | 1 | 1 | 2 | +20 to find the Astronomican; -10 on warp encounters; external | BFK 42 |
| Warp sextant | all | 4 | 1 | 2 | +20 Perception and Navigation in the warp | BFK 42 |
| Plasma-accelerated torpedo tubes | all | 2 (1 in t. 1-12) | 6 (4) | 2 (4) | Salvo 4; 16 stored; +4 VU on launch; +10 to hit | BFK 42 |
| Jovian nova cannon | Cr | 6 (5 in t. 1-12) | 7 | 5 | Vortex shells (2d5+7, 6-35 VU), -1d5 Morale per hit; explodes if damaged | BFK 42 |
| Cogitator interlink † | all | 1 | 1 | 2 | +5 Crew Rating | ITS 161 |
| Energistic conversion matrix † | all | 1 | 1 | 1 | Turn Power into Speed (3-5 Power per +1, max +5) | ITS 161 |
| Gyro-stabilisation matrix † | all | 1 | 1 | 1 | Manoeuvre tests count as Challenging | ITS 162 |
| Staravar laser macrobattery | all | 4 | 4 | 2 | Str 4, 1d10+2, crit 4, range 12 | ITS 162 |
| Star-flare lance | LC Cr | 12 | 6 | 3 | Str 3, 1d10+3, crit 3, range 7; an extra hit per 2 degrees of success | ITS 162 |

- **Warp antenna**: the book says these were fitted when the Imperium first spread away from the Astronomican's light. That places it squarely in the Great Crusade (tier 2).
- **Archeotech in 30k** (inference): Dark Age tech was less lost in the Heresy era than in M41, so this list is plausibly rare rather than near-mythical.
- **Teleportarium in 30k**: Heresy-era Legion fleets use teleport assaults, so it's likely more common than RT implies (tier 1 lore; the game effect is tier 2).

**Xenotech** is open only through the *Xenophilous* history or the GM (RT 207).

| Component | Hulls | P | S | SP | Effect |
|---|---|---|---|---|---|
| Ghost field (Eldar) | all | 8 | 4 | 3 | -20 to hit it (lances -30); used instead of void shields |
| Shard cannon battery | all | 0 | 3 | 2 | Str 4, 1d10+2, crit 3, range 6; never unpowered; 2d5 hull damage if destroyed |
| Runecaster (Eldar) | all | 0 | 1 | 2 | +20 Navigation; journeys take half as long |
| Micro-laser defence grid | all | 2 | 0 | 2 | +2 Turret; external |
| Gravity sails | T R F / LC Cr | 3 / 5 | 0 | 3 | +1 Speed, +5 Man; external |

## Ship upgrades

From ITS 162-164. These improve existing systems without taking a slot. Each is bought once unless noted.

| Upgrade | Effect | Rarity |
|---|---|---|
| Atomics | One shot, 1d5+4 hits at 1d10+6; buy each one separately | Near Unique |
| Cherubim aerie | -1 Morale; +1d10+10 AP per objective | Scarce |
| Crew improvements | +2 Morale | Average |
| Displays of wealth | +10 social with visitors; +25 AP to Trade or Criminal | Very Rare |
| Servitor crew | Morale always 100, crew losses halved; -10 to hit and Command; no boarding | Very Rare |
| Starchart collection | Warp trips 1d5 days shorter; +25 AP to Exploration | Extremely Rare |
| Storm trooper detachment | Double hit-and-run damage; better boarding defence | - |
| Turbo-weapon batteries | One macrobattery ignores the long-range penalty (buy per battery) | Very Rare |
| Vaulted ceilings | -1 to -4 Space by size; +5 Morale | Rare |

Craftsmanship changes each upgrade's effect: a Poor version is weaker or harmful, and Good and Best versions are stronger.

## Ship personality

### Machine spirit oddities (d10, RT 197)

1. **A nose for trouble**: +5 Detection, -1 Armour; finds fights.
2. **Blasphemous tendencies**: +15 Navigation in the warp; -5 Willpower for everyone aboard.
3. **Martial hubris**: +5 to hit; -15 to escape combat.
4. **Rebellious**: one component goes dark once a session; ignores a crit on 8+.
5. **Stoic**: -1 Profit Factor gains; shrugs off damage or loss of power on 7+.
6. **Skittish**: -1 Speed in combat; long voyages 1d5 weeks shorter.
7. **Wrathful**: +1 Speed and +7 Man in combat; -1 Speed and -5 Man and Detection outside it.
8. **Resolute**: -1 Speed; +3 HI; +10 to repairs.
9. **Adventurous**: +10 Detection during endeavours, -10 otherwise.
10. **Ancient and wise**: -4 HI; +10 to all manoeuvres.

### Past histories (d10, RT 198)

1. **Reliquary of Mars**: one archeotech component; -20 to repairs; the Mechanicus covets it.
2. **Haunted**: -10 Morale; +6 Detection; boarders take -5.
3. **Emissary of the Imperator**: +15 Intimidate, -5 other social tests.
4. **Wolf in sheep's clothing**: three components are hidden or disguised; -2 Power.
5. **Turbulent past**: -20 social with one group, +20 with its rival.
6. **Death cult**: -8 Crew Population; Morale losses -2 (see anachronisms).
7. **Wrested from a space hulk**: +1 Armour, +1 Speed, +3 Man; misfortunes roll twice, worse result.
8. **Temperamental warp engine**: each trip is 1d5 weeks longer (1-6) or shorter (7-10); sometimes arrives elsewhere.
9. **Finances in arrears**: +50 AP needed per objective; the creditor is a contact.
10. **Xenophilous**: one xenotech component; -30 to repairs (-10 with Forbidden Lore (Xenos)).

### Background packages (bought with SP instead of rolling, ITS 153-155)

- **Thulian explorator vessel** (1 SP; F, LC, Cr): +10 Detection, +50 AP to Exploration, one archeotech component; -1 Speed, -5 Man.
- **Reaver of the Unbeholden Reaches** (2 SP; T, R, F): long repairs restore 1d10+5 HI; +10 to silent running; -10 social where the ship is known.
- **Veteran of the Angevin Crusade** (3 SP; all): +10 to hit; -40 to silent running; +10 Charm and Intimidate.
- **Vessel of the Fleet** (1-2 SP; not T): Navy enemy (1 SP) or Navy reputation (2 SP); +10 Command; once crippled, a Command test ignores it for a turn.
- **Planet-bound for millennia** (3 SP; all): -1d5 HI; a free modified drive plus one archeotech component; +10 Man within 5 VU of a planet.

For 30k, *Veteran of the Angevin Crusade* could be reskinned as a Great Crusade veteran ship. That would be a tier 4 invention.

## Not 30k as written

Inferences for the user to rule on.

- **Worship of the Emperor**: the Imperial Truth forbids it in 30k (Heresy canon, tier 1); the Lectitio Divinitatus is a hidden cult. This affects the *temple-shrine* (a hidden cult shrine at most), the *Warpsbane hull*'s saint statue (no saints yet), the *broadband hymn-casters*, the *Death cult* history, and every +AP to "Creed".
- **Calixis and Koronus makers and places**: the sector was settled in the Angevin Crusade (M39). That rules out Lathe-pattern parts, the Belecane 90.r, Kormisoshi yards, Port Wander, Footfall and the Angevin and Thulian packages as named. The mechanics can stay under other maker names (tier 4).
- **Hulls dated after the Heresy**: battlecruisers (late M36), Tyrant (end of M38), Falchion (M41), Firestorm ("recent"), Lathe and Secutor (recovered in the Angevin Crusade), Tempest, Ambition, Carrack, Meritech Shrike, Claymore. The Sword itself is undated in RT; the book only calls it a Battlefleet Calixis mainstay.
- **Forge worlds that do fit**: Mars, Ryza, Stygies and Gryphonne appear in Heresy-era material, as do the Jovian and Saturnine yards. Patterns named for them sit comfortably in 30k. I'm going on memory here, so verify against canon before relying on it.
- **Institutions**: the books name the Imperial Navy, Adeptus Mechanicus and Schola Progenium. In 30k the fleets belong to the Imperial Army, the Legions and the Mechanicum, and the Navy as a separate arm came after the Heresy. Same caveat as above: verify against canon.
- **Xenos context**: Eldar xenotech fits. The Yu'vath were destroyed in the Angevin Crusade, so in 30k their relics would be living tech, not relics.
