# Ship parts for barter

Every ship component and upgrade in the Rogue Trader books, rewritten as barter stock for the Trade section: one short description each, which ports would spare it, and whether it fits our Sword-class frigate. Rules-lite: no Power, Space or weapon profiles (those are in [SHIP_COMPONENTS.md](SHIP_COMPONENTS.md) for anyone who wants them).

Compiled 2026-12-24 from `sources/_text/` (gitignored). Descriptions are in our own words.

| Code | Book | Pages |
|---|---|---|
| RT | *Rogue Trader Core Rulebook* | 199-208 |
| BFK | *Battlefleet Koronus* | 31-43 |
| ITS | *Into the Storm* | 156-164 |
| HA | *Hostile Acquisitions* | 69-79 |

The other 18 books only reuse these parts in NPC ship stat blocks. Their one-off xenos fits (ork 'eavy gunz, eldar pulsar lances, rak'gol and stryxis gear) are left out: they belong to named enemy ships, not to port stock.

**Totals:** 210 parts. 130 fit the Sword (94 as new fits, 36 as swaps for a fitted part), 9 are what it carries now, 71 don't fit (69 need a bigger hull or a slot it lacks; 2 are left out of 30k).

## Lore tier

- All of it is **tier 2** (Rogue Trader is 40k, read back to 30k). Descriptions are **tier 4** where they go beyond the books.
- **30k column:** `ok` = fine in 008.M31; `rename` = Calixis or Koronus maker, sell it under another name (tier 4); `reskin` = depends on Emperor worship, the Inquisition or other post-Heresy bodies, so it needs a 30k version; `no` = leave out of 30k stock. `verify` = my guess, check canon.

## Columns

- **Fits:** `yes` = a new fit for the Sword; `swap` = replaces the fitted part of that type (trade-in); `fitted` = already aboard; `no` = wrong hull or slot (reason given).
- **At:** the tracker's component location (`COMP_AT`): plasma, engines, bridge, crew, defense, broadside, prow, cargo, wings, hangar, none.
- **Sold at:** port kinds from `tradeOf` (forge, fortress, hive, civ, station, pirate, ork, eldar) plus **salvage** (wrecks, vaults, ruins: found, not bartered).
- **Rarity:** common, scarce, rare, relic (archeotech), xenos (xenotech). From the books' SP and availability.

## How a part trades (proposal, tier 4)

1. **On offer:** a port lists a part like any other line, kind `part`, amount `one`, with its description under it. Ports offer parts sparingly: a forge or naval port has 0 to 2, a station or pirate dock rarely more than 1.
2. **Quality:** each offered part carries a die, rolled once with the port's stock: poor d4, common d6, good d8, best d10. Relics and xenotech come d8 to d12. It becomes the component's quality die on fitting.
3. **Details:** tapping the line shows what it fits (a free mount, or the fitted part it replaces), its location and its quality die.
4. **Terms:** the port's "they want" line is the guide. The barter itself is settled at the table with the GM. No currency, no sums, no offer flow on the page.
5. **Mount:** the drawer lists the ship's mounts the part can go in (a weapon either dorsal mount, an array the auger mount), each marked free or "replace <part>". Picking a used mount asks first; confirming puts the new part there as a component with its die and removes the old one from the ship. The port line then reads "mounted".

The mockup is in [docs/mockups/trade-parts.html](../mockups/trade-parts.html).

## Essential components

The Sword carries one of each. Buying a new one is always a swap.

### Plasma drives (at: plasma)

| Part | Fits | Sold at | Rarity | 30k | Description | Ref |
|---|---|---|---|---|---|---|
| jovian class 1 drive | no (transports) | forge, station | common | ok | the merchantman's drive. cheap, steady, short of power. | RT 199 |
| lathe class 1 drive | no (transports) | forge | scarce | rename | a hungrier, roomier transport drive with power to spare. | RT 199 |
| jovian class 2 drive | fitted | forge, station | common | ok | the standard escort drive. what the sword runs on now. | RT 199 |
| jovian class 3 drive | no (light cruisers) | forge | common | ok | light cruiser plant. | RT 199 |
| jovian class 4 drive | no (cruisers) | forge | common | ok | cruiser plant. | RT 199 |
| jovian 8-series drive | swap (8.1) | forge, fortress | scarce | ok | rugged pattern, built heavy. keeps burning through hits that stall others. | BFK 31 |
| jovian 4.5 warcruiser drive | no (light cruisers up) | forge | rare | ok | overpowered plant for lance-heavy ships. | ITS 156 |
| lathe 2b escort drive | swap | forge | rare | rename | sprint-tuned drive. faster, sharper in the turn. | ITS 156 |
| mezoa theta-7 drive | no (civil transports) | forge | rare | ok | racing drive for couriers. quick, and it fails badly. | BFK 31 |
| saturnine 4a ultra drive | no (battlecruisers) | forge | rare | ok | battleship power in a cruiser frame. | BFK 33 |
| saturnine class 5 drive | no (grand cruisers) | forge | rare | ok | grand cruiser plant. | BFK 33 |
| viperdrive pirate engine | swap | pirate | rare | rename | pirate copy of a racing drive. very fast, very fragile: one bad hit and it dies. | HA 69 |

### Warp engines (at: engines)

| Part | Fits | Sold at | Rarity | 30k | Description | Ref |
|---|---|---|---|---|---|---|
| strelov 1 warp engine | fitted | forge, station | common | ok | standard escort warp drive. | RT 199 |
| strelov 2 warp engine | no (light cruisers up) | forge | common | ok | standard cruiser warp drive. | RT 199 |
| miloslav g-616.b warp engine | swap | forge, salvage | rare | ok | crusade-era experiment. halves the jump, draws the warp's eye. | BFK 31 |
| miloslav h-616.b warp engine | no (light cruisers up) | forge, salvage | rare | ok | the same, for cruisers. | BFK 31 |
| markov 1 warp engine | swap | forge | scarce | ok | finely tuned. voyages run a little shorter. | ITS 156 |
| markov 2 warp engine | no (light cruisers) | forge | scarce | ok | the same, for light cruisers. | ITS 156 |
| albanov 1 warp engine | swap | forge, civ | scarce | ok | slow and safe. twice the journey, a far calmer passage. | HA 69 |
| klenova class m warp engine | swap | pirate, station | rare | rename | plots known routes on its own cogitators. no navigator needed; the navigator houses loathe it. | HA 69 |

### Geller fields (at: engines)

| Part | Fits | Sold at | Rarity | 30k | Description | Ref |
|---|---|---|---|---|---|---|
| geller field | fitted | forge, station | common | ok | the field between the crew and the warp. | RT 199 |
| warpsbane hull | swap | forge | rare | reskin | warded hull. the navigator sees two warp fates and picks the lesser. (its saint-statue focus needs a 30k ward.) | RT 199 |
| belecane 90.r field | swap | forge | scarce | rename | sharpens the navigator's sight, but flickers under strain. | BFK 32 |
| emergency geller field | swap | forge, fortress | scarce | ok | snaps on by itself if the ship falls into the warp unready. | ITS 156 |
| geller void integrant | no (transports, raiders) | forge | rare | ok | geller field and void shield in one housing. lose one, lose both. | HA 70 |

### Void shields (at: defense)

| Part | Fits | Sold at | Rarity | 30k | Description | Ref |
|---|---|---|---|---|---|---|
| single void shield array | fitted | forge, fortress | common | ok | one layer of void between the hull and the guns. | RT 199 |
| multiple void shield array | no (cruisers) | forge, fortress | common | ok | two layers, for cruisers. | RT 200 |
| triple void shield array | no (grand cruisers) | forge | rare | ok | grand cruiser field decks. | BFK 32 |
| glimmer void shield | swap | forge, station, pirate | common | ok | cheap and light. some hits slip through. | BFK 32 |
| glimmer multiple array | no (cruisers) | forge | common | ok | the same, two layers. | BFK 32 |
| repulsor shield | swap | forge | scarce | ok | pushes dust and ice aside. no drag in nebulae or rings. | ITS 156 |
| repulsor array | no (cruisers) | forge | scarce | ok | the same, two layers. | ITS 157 |
| castellan shield | swap | salvage | relic | ok | dark age shield that can flare to double strength for a moment. | ITS 161 |
| castellan array | no (cruisers) | salvage | relic | ok | the same, two layers. | ITS 161 |

### Bridges (at: bridge)

| Part | Fits | Sold at | Rarity | 30k | Description | Ref |
|---|---|---|---|---|---|---|
| combat bridge | fitted | forge, fortress | common | ok | standard fighting bridge. quick to repair while it holds. | RT 200 |
| command bridge | swap | forge, fortress | scarce | ok | a captain's bridge. sharper orders, truer gunnery; fragile wiring. | RT 200 |
| commerce bridge | no (transports) | civ, hive | common | ok | a merchant's bridge, laid out for trade. | RT 200 |
| armoured bridge | swap | fortress | common | ok | armoured command deck. keeps working under fire. | RT 200 |
| ship master's bridge | no (cruisers) | fortress | scarce | ok | a master's bridge for a great ship. | RT 200 |
| exploration bridge | swap | forge | scarce | ok | survey bridge. better augury, better charting. | ITS 157 |
| fleet flag bridge | no (battlecruisers up) | fortress | rare | ok | a flagship's bridge that steadies the whole squadron. | BFK 32 |
| flight command bridge | no (light cruisers up) | fortress | scarce | ok | runs attack craft wings. | BFK 32 |
| invasion bridge | no (cruisers) | fortress | scarce | ok | directs fire on planets below. | BFK 32 |
| bridge of antiquity | swap | salvage | relic | ok | ancient bridge whose machine spirit steadies every hand and voice. | RT 207 |
| smuggler's bridge | no (transports) | pirate | scarce | ok | looks like an honest merchant's. hides vox codes for the wrong people. | HA 70 |

### Life sustainers (at: crew)

| Part | Fits | Sold at | Rarity | 30k | Description | Ref |
|---|---|---|---|---|---|---|
| m-1.r life sustainer | fitted | forge, station | common | ok | keeps them breathing. the air is stale and they complain of it. | RT 200 |
| vitae life sustainer | swap | forge, hive, civ | common | ok | clean air at last. | RT 200 |
| clemency life sustainer | swap | forge, civ | scarce | ok | generous plant. the crew breathe easy and survive breaches better. | BFK 32 |
| ancient life sustainer | swap | salvage | relic | ok | dark age air plant. healthier crew, fewer lost. | RT 206 |
| euphoric life sustainer | swap | pirate, hive | scarce | ok | laces the air with calm. content crew, dull reflexes; withdrawal when it stops. | HA 71 |

### Crew quarters (at: crew)

| Part | Fits | Sold at | Rarity | 30k | Description | Ref |
|---|---|---|---|---|---|---|
| pressed-crew quarters | swap | hive, penal | common | ok | cramped holds for pressed hands. morale suffers. | RT 200 |
| voidsmen quarters | fitted | forge, station | common | ok | proper berths for a void crew. | RT 200 |
| bilge-rat quarters | swap | hive, station | common | ok | squalid warrens, but the crew who live there are hard to kill. | BFK 33 |
| clan-kin quarters | swap | station, belt | scarce | ok | berths for void-born clans. loyal, and fierce against boarders. | ITS 157 |
| cold quarters | swap | forge | scarce | ok | cryo-berths for spare hands, thawed as crew are lost. | ITS 157 |
| slave quarters | swap | pirate | common | ok | barely room to lie down. morale falls for good. | HA 71 |

### Augur arrays (at: prow, external)

| Part | Fits | Sold at | Rarity | 30k | Description | Ref |
|---|---|---|---|---|---|---|
| m-100 auger array | fitted | forge, station | common | ok | standard fleet augur. | RT 201 |
| m-201.b auger array | swap | forge, fortress | common | ok | better array. sees a little further. | RT 201 |
| r-50 auspex multi-band | swap | forge, station | common | ok | surveyor's array. good for hazards, weak for hunting. | RT 202 |
| deep void array | swap | forge | scarce | ok | long-range array for the dark between stars. | RT 202 |
| bg-15 assault scanners | swap | fortress | common | ok | targeting augurs for bombardment. | BFK 33 |
| x-470 ultimo array | swap | forge, fortress | common | ok | loud, powerful array. sees far, and is seen far. | BFK 33 |
| logis-targeter | swap | salvage | relic | ok | dark age targeting cogitator. sees and aims true. | RT 207 |
| w-240 passive array | swap | forge, pirate | scarce | ok | listens rather than shouts. scans while running silent. | HA 71 |

## Weapons

The Sword has two dorsal mounts: one holds the sunsear laser battery, one (`battery2`) is free. It has no prow, keel or flank slots, so lances, tubes and landing bays don't fit as the books have it. (The tracker's prow lance upgrade is a house rule already.) Weapons go **at: broadside**.

### Macrobatteries

| Part | Fits | Sold at | Rarity | 30k | Description | Ref |
|---|---|---|---|---|---|---|
| thunderstrike macrocannons | yes | forge, fortress, station | scarce | ok | old, light battery. cheap to feed. | RT 203 |
| mars macrocannons | yes | forge, fortress | scarce | ok | the common battery of the fleets. reliable, heavy shells. | RT 203 |
| mars macrocannon broadside | no (flank slot) | forge, fortress | scarce | ok | a full broadside of mars guns. | RT 203 |
| sunsear laser battery | fitted (a second fits) | forge, fortress | scarce | ok | fleet laser battery. long reach. | RT 203 |
| ryza plasma battery | yes | forge | rare | ok | plasma battery. brutal, hot, burns through to the next system. | RT 203 |
| stygies macrocannons | yes | forge | scarce | ok | shells that strip armour for the next salvo. | BFK 34 |
| disruption macrocannons | yes | forge, pirate | rare | ok | kill power, not hull. for taking prizes. | BFK 34 |
| disruption broadside | no (flank slot) | forge | rare | ok | the same, a full broadside. | BFK 34 |
| hecutor plasma battery | no (light cruisers up) | forge | rare | ok | very long-range plasma battery. | BFK 34 |
| hecutor plasma broadside | no (battlecruisers up) | forge | rare | ok | the same, a full broadside. | BFK 34 |
| bombardment cannons | no (light cruisers up) | fortress | very rare | ok | siege guns for breaking worlds. | BFK 34 |
| jovian missile battery | yes | forge, fortress | scarce | ok | missile racks. heavy salvo, slow reload. | ITS 158 |
| mezoa macrocannons | yes | forge | scarce | ok | a harder-hitting mars pattern. | ITS 158 |
| pyros melta-cannons | yes | forge | rare | ok | short-range melta. every hit starts fires. | ITS 158 |
| grav-culverin broadside | no (flank slot) | forge | scarce | rename | gravity guns that trade punch for reach. | ITS 158 |
| sunsear las-broadside | no (flank slot) | forge | scarce | ok | a full broadside of lasers. | ITS 158 |

### Lances

| Part | Fits | Sold at | Rarity | 30k | Description | Ref |
|---|---|---|---|---|---|---|
| starbreaker lance | no (prow) | forge | rare | ok | a weaker copy of the titanforge. | RT 203 |
| titanforge lance | no (prow) | forge | rare | ok | the standard lance. a spear of light through any armour. | RT 203 |
| titanforge lance battery | no (prow) | forge | rare | ok | two titanforge lances. | RT 203 |
| sunhammer lance | no (prow) | forge | rare | ok | long-range titanforge. | ITS 158 |
| sunhammer lance battery | no (prow) | forge | rare | ok | two of them. | ITS 158 |
| mezoa hybrid lance | no (prow) | forge | very rare | ok | short-range lance that hits terribly hard. | BFK 35 |
| mezoa hybrid lance battery | no (light cruisers up) | forge | very rare | ok | two of them. | BFK 35 |
| voidsunder lance battery | no (light cruisers up) | forge | very rare | ok | a cruiser's prow lance. | BFK 35 |
| godsbane lance | no (battlecruisers up) | salvage | very rare | ok | near-relic. reaches further than any lance should. | BFK 34 |
| godsbane lance battery | no (battlecruisers up) | salvage | very rare | ok | two of them. | BFK 35 |
| las-burner | yes | forge, pirate | rare | ok | a small ship's mini-lance. short reach; useful at boarding range. | BFK 35 |

### Nova cannons, tubes, torpedoes, bays

| Part | Fits | Sold at | Rarity | 30k | Description | Ref |
|---|---|---|---|---|---|---|
| mars nova cannon | no (cruiser prow) | forge | very rare | ok | a cruiser's spinal gun. one shell, one blast. | BFK 36 |
| ryza nova cannon | no (cruiser prow) | forge | relic | ok | bigger blast; a bad miss can hurt its own ship. | BFK 37 |
| voss torpedo tubes | no (prow or keel) | forge, fortress | scarce | ok | light tubes, salvo of two. | BFK 37 |
| gryphonne torpedo tubes | no (prow or keel) | forge, fortress | scarce | ok | the small-ship standard, salvo of four. | BFK 37 |
| mars torpedo tubes | no (light cruisers up) | forge, fortress | rare | ok | salvo of six. | BFK 37 |
| fortis torpedo tubes | no (light cruisers up) | forge | very rare | ok | salvo of six, faster off the rail. | BFK 37 |
| plasma torpedoes | no (needs tubes) | fortress, forge | rare | ok | the standard warhead. | BFK 37 |
| boarding torpedoes | no (needs tubes) | fortress | very rare | ok | carries a boarding party instead of a warhead. | BFK 37 |
| melta torpedoes | no (needs tubes) | forge | relic | ok | every hit starts a fire. | BFK 37 |
| virus torpedoes | no (needs tubes) | fortress | relic | ok | life-eater plague. kills the crew, not the ship. | BFK 37 |
| vortex torpedoes | no (needs tubes) | salvage | relic | ok | warp-tear warhead. | BFK 37 |
| jovian escort bay | no (flank slot) | forge, fortress | scarce | ok | a small hangar for one squadron. | BFK 36 |
| jovian landing bay | no (cruisers) | forge, fortress | rare | ok | a cruiser hangar. | BFK 36 |
| lathe landing bay | no (cruisers) | forge | rare | rename | open-mouthed hangar; vents if it loses power. | BFK 36 |
| hold landing bay | no (transports) | civ | rare | ok | a transport's main hold made into a hangar. | BFK 36 |
| grapple cannon | no (raiders) | pirate | rare | ok | harpoons on chain-cables. drags a prize close for boarding. | HA 71 |

## Supplemental components

Each takes room the Sword may not have spare: with four cargo bays it is nearly full, so the GM may ask for a bay as trade-in for anything large.

### Cargo and passengers (at: cargo)

| Part | Fits | Sold at | Rarity | 30k | Description | Ref |
|---|---|---|---|---|---|---|
| cargo hold and lighter bay | yes | civ, hive, station | scarce | ok | a hold with lighters to run cargo down to the surface. | RT 203 |
| compartmentalised hold | yes | civ, hive | scarce | ok | sealed holds for mixed cargo. | RT 203 |
| main cargo hold | no (transports) | civ | scarce | ok | a transport's great hold. | RT 203 |
| luxury passenger quarters | yes | civ, pleasure | scarce | ok | staterooms for paying guests. the crew resent them. | RT 203 |
| barracks | yes | fortress | rare | ok | quarters and armouries for troops. | RT 203 |
| brig | yes | fortress, penal | scarce | ok | cells for prisoners. the crew behave better. | BFK 37 |
| ship's stores | no (light cruisers up) | forge, station | rare | ok | stocks spare parts for long repairs. | BFK 37 |
| shadowblind bays | yes | pirate | rare | ok | hidden holds behind false bulkheads. | ITS 159 |
| xenos habitats | yes | eldar, station | scarce | verify | quarters fitted for alien guests. | ITS 159 |
| evacuation bay | yes | pirate | scarce | ok | a hold that can blow its whole cargo into the void in an instant. | HA 71 |

### Augments (at: none unless noted)

| Part | Fits | Sold at | Rarity | 30k | Description | Ref |
|---|---|---|---|---|---|---|
| augmented retro-thrusters | yes | forge | rare | ok | extra thrusters. a nimbler ship. | RT 203 |
| reinforced bulkheads | yes | forge, fortress | rare | ok | heavier inner walls. more hull to lose. | RT 203 |
| armour plating | yes | forge, fortress | rare | ok | extra plate over the hull. tougher, a little slower to turn. | RT 204 |
| armoured prow | no (cruisers) | fortress | rare | ok | a cruiser's ram-prow of solid adamantium. | RT 204 |
| reinforced prow (at: prow) | yes | forge, fortress | scarce | ok | thicker bow plate, good for ramming. | ITS 159 |
| tenebro-maze | yes | forge | rare | ok | a labyrinth of corridors that baffles boarders. | RT 205 |
| auxiliary plasma banks (at: plasma) | yes | forge | scarce | ok | extra reactor banks. more power; they burn if hit. | ITS 159 |
| field bracing | yes | forge | rare | ok | integrity fields that hold the frame together. | BFK 38 |
| flak turrets (at: defense) | yes | fortress, forge | scarce | ok | more turrets against torpedoes and craft. | BFK 38 |
| defensive countermeasures (at: defense) | yes | fortress | rare | ok | one-use chaff and decoys. | BFK 38 |
| fire suppression | yes | forge, station | rare | ok | foam and venting to fight fires. | BFK 38 |
| lux net | yes | forge | rare | ok | a solar sail for power while at rest in a system. | BFK 38 |
| minelayer bay | no (transports, cruisers) | fortress | scarce | ok | lays minefields. | BFK 38 |
| power ram | no (light cruisers up) | fortress | rare | ok | an energised ram. | BFK 38 |
| drop pod launch bays (at: hangar) | yes | fortress | rare | ok | pods to drop troops on a world below. | ITS 159 |
| empyrean mantle (at: defense) | yes | forge | rare | ok | baffles that hide the ship while it runs silent. | ITS 159 |
| variable figurehead (at: prow) | yes | pirate | rare | ok | a bow figure that can change its shape, and the ship's look. | HA 71 |

### Facilities (one each; at: crew unless noted)

| Part | Fits | Sold at | Rarity | 30k | Description | Ref |
|---|---|---|---|---|---|---|
| extended supply vaults (at: cargo) | yes | civ, hive, station | rare | ok | deep stores. twice as long in the void. | RT 205 |
| crew reclamation facility | yes | forge | scarce | ok | turns the dead into stock. fewer losses, grim mood. | RT 205 |
| munitorium (at: broadside) | yes | fortress | rare | ok | magazines and loaders. harder-hitting guns; explodes if hit. | RT 205 |
| temple-shrine | yes | shrine | scarce | reskin | a shrine for the crew. in 30k: a hidden lectitio cult chapel, or an imperial truth hall. | RT 205 |
| librarium vault | yes | civ, throne | scarce | ok | a library of records and lore. | RT 205 |
| trophy room | yes | civ, pleasure | scarce | ok | a hall of trophies to impress visitors. | RT 206 |
| observation dome | yes | civ, forge | scarce | ok | a window on the stars. cheers the crew. | RT 206 |
| murder-servitors | yes | pirate, forge | rare | ok | killing machines for hit-and-run raids. | RT 206 |
| cloudmining facility | no (transports) | gas, belt | scarce | ok | harvests comets for water. | BFK 39 |
| jamming system (at: defense) | yes | fortress | scarce | rename | floods augurs with noise. hard to target, impossible to hide. (book name: hydraphur) | BFK 39 |
| manufactorum | no (light cruisers up) | forge | rare | ok | a small workshop deck. | BFK 39 |
| medicae deck | yes | civ, hive | scarce | ok | surgeons and theatres. | BFK 39 |
| melodium | yes | civ, pleasure | scarce | ok | music halls. a calmer, kinder crew. | BFK 39 |
| plasma scoop (at: plasma) | yes | forge, gas | very rare | ok | refuel from gas giants. risky. | BFK 40 |
| pilot's chamber (at: hangar) | yes | fortress | scarce | ok | training halls for craft pilots. | BFK 40 |
| salvage systems | no (transports, cruisers) | station, pirate | very rare | ok | cutting rigs to strip wrecks. | BFK 40 |
| small craft repair deck | no (light cruisers up) | forge | scarce | ok | recovers and mends lost craft. | BFK 40 |
| spacedock piers | no (big transports) | forge | relic | ok | docks for four ships. a station in its own right. | BFK 40 |
| arboretum | yes | agri, civ | scarce | ok | gardens that feed the crew and clean the air. | ITS 160 |
| asteroid mining facility (at: cargo) | yes | mining, belt | very rare | ok | rigs to mine asteroids. very large. | ITS 160 |
| astropathic choir-chambers | yes | throne, civ | scarce | ok | chambers that strengthen an astropath's call. | ITS 160 |
| broadband hymn-casters | no | -- | scarce | no | jams the vox with hymns. needs a creed that 30k lacks. | ITS 161 |
| auto temple | no | -- | -- | no | a temple that drops to a world below. needs a creed that 30k lacks. | HA 72 |
| laboratorium | yes | forge | very rare | ok | cogitators and auspex for studying artefacts. | HA 72 |
| pharmacia | yes | hive, pleasure, pirate | scarce | ok | brews any drug it has a pattern for. | HA 72 |
| sensorium | yes | pleasure | scarce | ok | pleasure halls for the crew. frowned upon. | HA 72 |

## Archeotech

Relics of the dark age. Not bartered at ordinary ports: found in vaults and wrecks, or held by a forge that will want a great deal for one. In 30k this tech is rare, not lost (tier 2 inference).

| Part | Fits | Sold at | Rarity | 30k | Description | Ref |
|---|---|---|---|---|---|---|
| modified drive (at: plasma) | swap | salvage, forge | relic | ok | a drive reworked by a lost art. smaller and faster. | RT 206 |
| teleportarium (at: none) | yes | salvage, forge | relic | ok | teleports boarding parties across the void. | RT 207 |
| cypra-pattern drive (at: plasma) | swap | salvage | relic | ok | a near-silent drive. | BFK 42 |
| warp antenna (at: engines) | yes | salvage, forge | relic | ok | crusade-era rig that finds the astronomican's light. | BFK 42 |
| warp sextant (at: engines) | yes | salvage | relic | ok | measures the warp. truer sight for the navigator. | BFK 42 |
| plasma-accelerated tubes | no (prow or keel) | salvage | relic | ok | torpedo tubes that hurl their load faster and truer. | BFK 42 |
| jovian nova cannon | no (cruiser prow) | salvage | relic | ok | fires vortex shells. explodes if damaged. | BFK 42 |
| cogitator interlink (at: bridge) | yes | salvage, forge | relic | ok | links the ship's cogitators. a better crew. | ITS 161 |
| energistic conversion matrix (at: plasma) | yes | salvage | relic | ok | turns spare power into speed. | ITS 161 |
| gyro-stabilisation matrix (at: bridge) | yes | salvage | relic | ok | steadies every manoeuvre. | ITS 162 |
| staravar laser macrobattery (at: broadside) | yes | salvage | relic | ok | a dark age laser battery of terrible reach. | ITS 162 |
| star-flare lance | no (light cruisers up) | salvage | relic | ok | a lance that hits again and again. | ITS 162 |
| emergency energy reserves (at: plasma) | yes | salvage, forge | relic | ok | keeps guns or engines alive when crippled. may explode. | HA 73 |
| graviton flare (at: none) | yes | salvage | relic | ok | throws out gravitons that blind every augur in the system. | HA 73 |
| null bay (at: cargo) | yes | salvage | relic | reskin | psy-dead cells for a hundred psykers. (in 30k: legion or custodes interest, not the inquisition.) | HA 73 |
| suspension chambers (at: crew) | yes | salvage, forge | relic | ok | puts half the crew to sleep to stretch the stores. | HA 73 |
| witch augur (at: prow) | yes | salvage | relic | ok | lets the navigator sense ships in the warp nearby. | HA 73 |

## Xenotech

Forbidden in Imperial ports. Found in xenos ruins or bartered, rarely, from eldar or worse. A port of the Imperium will refuse a ship that carries one if it is seen.

| Part | Fits | Sold at | Rarity | 30k | Description | Ref |
|---|---|---|---|---|---|---|
| ghost field (at: defense) | yes | eldar, salvage | xenos | ok | eldar shadow-field. hard to hit; replaces the void shield. | RT 207 |
| shard cannon battery (at: broadside) | yes | salvage | xenos | ok | alien battery that never loses power. | RT 207 |
| runecaster (at: engines) | yes | eldar, salvage | xenos | ok | eldar wayfinder. voyages half as long. | RT 207 |
| micro-laser defence grid (at: defense) | yes | salvage | xenos | ok | a mesh of tiny lasers. more turrets. | RT 207 |
| gravity sails (at: none) | yes | eldar, salvage | xenos | ok | sails that ride gravity. faster, nimbler. | RT 207 |
| chameleon hull (at: none) | yes | pirate, salvage | xenos | ok | a hull that changes its colours and markings. | HA 74 |
| dark cannon (at: broadside) | yes | salvage | xenos | ok | fires a fog of particles that blinds the target's guns. | HA 74 |
| energy drain matrix (at: broadside) | yes | salvage | xenos | ok | a web that leeches a target's engines. explodes if opened. | HA 74 |
| grav repulsors (at: none) | yes | salvage | xenos | ok | black octahedra that push rocks and torpedoes away. | HA 74 |
| mimic engine (at: plasma) | swap | salvage | xenos | ok | a drive that can sing like any other ship's. | HA 74 |
| recovery chambers (at: crew) | yes | salvage | xenos | ok | ooze-filled pods that heal almost anything. luck runs thin after. | HA 74 |
| shadowfield (at: defense) | yes | eldar, salvage | xenos | ok | a cloud of false shapes. replaces the void shield. | HA 75 |
| warp disruptor (at: engines) | yes | salvage | xenos | ok | broadcasts a psyker's agony to drown warp messages. | HA 75 |
| warp gate map (at: bridge) | yes | eldar, salvage | xenos | ok | a map of alien gates. they rarely lead where they say. | HA 75 |
| xenos librarium (at: crew) | yes | salvage | xenos | ok | alien texts and artefacts. heresy to own. | HA 75 |

## Upgrades

Improvements to existing systems. They take no slot; fitted as no-location components (at: none) unless noted.

| Part | Fits | Sold at | Rarity | 30k | Description | Ref |
|---|---|---|---|---|---|---|
| atomics | yes | fortress | relic | ok | a single world-killing warhead. each one bought separately. | ITS 162 |
| cherubim aerie | yes | civ, throne | scarce | verify | flocks of servo-cherubs to carry messages. | ITS 162 |
| crew improvements | yes | hive, civ | common | ok | better food, berths and pay. a happier crew. | ITS 163 |
| displays of wealth | yes | civ, pleasure | rare | ok | gilt and grandeur to impress guests. | ITS 163 |
| servitor crew | yes | forge | rare | ok | servitors in place of men. tireless, unthinking. | ITS 163 |
| starchart collection | yes | throne, civ, station | relic | ok | a navigator's library of charts. shorter voyages. | ITS 163 |
| armsmen detachment | yes | fortress | -- | reskin | a company of elite soldiers aboard. (book: storm troopers, post-heresy; in 30k solar auxilia or army veterans.) | ITS 163 |
| turbo-weapon battery | yes | forge | rare | ok | one battery tuned to fire at long range without loss. | ITS 163 |
| vaulted ceilings | yes | civ, throne | rare | ok | grand halls. costs room, lifts spirits. | ITS 164 |
| arrester engines (at: plasma) | yes | forge | rare | ok | baffles that brake hard. need careful upkeep. | HA 76 |
| distributed cargo hold (at: cargo) | yes | pirate | rare | ok | cargo hidden all through the ship. cramped and awkward to repair. | HA 76 |
| disciplinarium | yes | penal, fortress | scarce | ok | punishment chambers. fear for order. | HA 76 |
| mimic drive (at: plasma) | yes | pirate, forge | rare | ok | makes the drive read as a cruiser's on augurs. | HA 77 |
| overload shield capacitors (at: defense) | yes | forge | relic | ok | lets the void shield come back at once after a collapse. | HA 77 |
| resolution arena | yes | hive, pirate | scarce | ok | a ring where the crew settle feuds. | HA 77 |
| secondary reactors (at: plasma) | yes | forge, pirate | rare | ok | a burst of speed, at a cost to the engines. | HA 77 |
| superior damage control | yes | forge, fortress | rare | ok | sealants, fire-proofing and spares. breaches and fires hurt less. | HA 78 |
| targeting matrix (at: broadside) | yes | forge | rare | ok | gunnery cogitators. truer fire with every battery. | HA 78 |

## What a port would spare (suggested pools)

For a later build into `tradeOf`. Only parts that fit the Sword, so a port never offers what can't be used. Salvage keeps its own lists (`TWRECK`, `TWONDER`, `TXREL`); the relic and xenos parts above could join those.

- **forge:** mars, thunderstrike, mezoa, stygies macrocannons; jovian missile battery; armour plating; reinforced bulkheads; m-201.b, deep void, x-470 arrays; vitae, clemency sustainers; command, exploration bridges; markov 1, albanov 1 engines; jovian 8-series drive; glimmer, repulsor shields; flak turrets; auxiliary plasma banks; fire suppression; targeting matrix; servitor crew.
- **fortress:** mars macrocannons, thunderstrike; armour plating; armoured bridge; m-201.b, bg-15 arrays; flak turrets; countermeasures; barracks; brig; superior damage control; emergency geller field.
- **hive / civ:** vitae sustainer; cargo hold and lighter bay; compartmentalised hold; luxury quarters; medicae deck; arboretum; crew improvements; extended supply vaults.
- **station:** thunderstrike macrocannons; glimmer shield; r-50 array; fire suppression; cargo hold and lighter bay; clan-kin quarters; starchart collection (rare).
- **pirate:** viperdrive; klenova engine; disruption macrocannons; las-burner; shadowblind bays; evacuation bay; variable figurehead; distributed cargo hold; mimic drive; chameleon hull (rare); murder-servitors.
