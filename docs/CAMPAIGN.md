# Campaign sources

Rules and setting facts supplied by the user for this campaign. They are **tier 2** sources (see the lore and sourcing rule in [CLAUDE.md](../CLAUDE.md)): Heresy canon outranks them, and they win over 40k lore inferred back to 30k. Add new material as its own section.

## Time displacement (warp travel)

Supplied 2026-11-22 (page from a rulebook, "Time Displacement").

- Time passes at different and highly variable rates in real space and in the warp. The crew cannot know how long a jump took until it ends.
- **Warp time** = time felt on board. **Real time** = time passed in real space.

| Light years | Min warp time | Max warp time | Min real time | Max real time |
|---|---|---|---|---|
| 1 | 2 mins | 6 mins | 43 mins | 4.5 hrs |
| 5 | 7 mins | 30 mins | 3.5 hrs | 1 day |
| 10 | 14 mins | 1 hr | 7 hrs | 2 days |
| 50 | 1.25 hrs | 4.75 hrs | 1.5 days | 9 days |
| 100 | 2.25 hrs | 9.5 hrs | 3 days | 3 weeks |
| 500 | 12 hrs | 2 days | 2 weeks | 3 months |
| 1,000 | 1 day | 4 days | 1 month | 6 months |
| 5,000 | 5 days | 3 weeks | 5 months | 3 years |

- Example: a 100 ly jump feels like 2.25 to 9.5 hours on board, while 3 days to 3 weeks pass in real space.
- The table covers the jump only. Getting from the start planet out to the jump point takes days to weeks at sub-light speed, and about as long again to reach the destination after dropping out.
- The Imperium is about 75,000 ly across. Crossing it takes about 75 to 300 days of warp time and 6 to 40 years of real time.
- Distances between table rows are not given; interpolating between them is an inference, not part of the source.

### Fit for warp jump calculations

Approved by the user 2026-11-22 as tier 2 data. Use this, not the raw table, for warp jump calculations on the website.

Every column is directly proportional to jump distance `d` (light years): `time = rate * d`. The rates are the 1,000 ly row:

| Bound | Per 1,000 ly | Per light year | Constant (hours per ly) |
|---|---|---|---|
| Min warp time | 1 day | 1.44 min | 0.024 |
| Max warp time | 4 days | 5.76 min | 0.096 |
| Min real time | 30 days | 43.2 min | 0.72 |
| Max real time | 180 days | 4.32 hrs | 4.32 |

- Matches the table within 5% in most cells. Largest misses: min warp at 1 ly (fit 1.4 min, table 2 min) and max real at 100 ly (fit 18 days, table 3 weeks) and 5,000 ly (fit 2.5 yrs, table 3 yrs).
- Reproduces the 75,000 ly crossing: 75 to 300 days warp time, 6.2 to 37 years real time (source: 75 to 300 days, 6 to 40 years).
- Covers the jump only, not sub-light transit to and from jump points.
- Not decided yet: how a jump picks a value inside each range, and the sub-light transit duration.

## Starships (Rogue Trader core rulebook, chapter 8)

Supplied 2026-11-22: *Rogue Trader Core Rulebook*, ch. 8 "Starships" (book pp. 187-228). Summarised in our own words; see the book for full text and tables.

**Era caveat.** The book is set in M41 (Calixis Sector, Koronus Expanse). Its rules and ship stats are campaign rules. Its places, institutions and history (Port Wander, Footfall, Battlefleet Calixis, ships "launched in M36", etc.) do not apply in 008.M31 and should not be used as setting facts.

**Not captured:** the "Extended Repairs" section (end of the chapter) did not come through in the PDF text. The firing-arc diagrams are pictures only.

### Ship characteristics

- **Speed**: void units (VU) moved per combat turn. 1 VU is about 10,000 km.
- **Manoeuvrability** and **Detection**: bonuses added to the crew's Pilot or Scrutiny tests.
- **Void Shields**: each shield cancels one incoming hit per attacking ship per round.
- **Armour**: subtracted from each salvo's total damage.
- **Hull Integrity**: the ship's wounds. Each point lost also costs 1 Crew Population and 1 Morale.
- **Power** (from the plasma drive) and **Space** (from the hull): budgets that every component draws on.
- **Turret Rating**: anti-torpedo and anti-boarding defence. Each point gives -10 to enemy hit-and-run piloting and +10 to boarding defence.
- **Weapon Capacity**: weapon slots by location (prow, dorsal, port, starboard, keel).
- **Crew Population** and **Morale**: both start at 100 (percent). Some components raise the maximum.

### Hulls

| Hull | Class | Speed | Man. | Det. | Hull Int. | Armour | Turrets | Space | Weapon slots | SP |
|---|---|---|---|---|---|---|---|---|---|---|
| Jericho pilgrim vessel | transport | 3 | -10 | +5 | 50 | 12 | 1 | 45 | prow, port, stbd | 20 |
| Vagabond merchant trader | transport | 4 | -5 | +10 | 40 | 13 | 1 | 40 | dorsal, prow | 20 |
| Hazeroth privateer | raider | 10 | +23 | +12 | 32 | 14 | 1 | 35 | dorsal, prow | 30 |
| Havoc merchant raider | raider | 9 | +25 | +10 | 30 | 16 | 1 | 40 | dorsal, prow | 35 |
| **Sword frigate** | frigate | 8 | +20 | +15 | 35 | 18 | 2 | 40 | 2 dorsal | 40 |
| Tempest strike frigate | frigate | 8 | +18 | +12 | 36 | 19 | 1 | 42 | 2 dorsal | 40 |
| Dauntless light cruiser | light cruiser | 7 | +15 | +20 | 60 | 19 | 1 | 60 | prow, port, stbd | 55 |
| Lunar cruiser | cruiser | 5 | +10 | +10 | 70 | 20 | 2 | 75 | prow, 2 port, 2 stbd | 60 |

- **Sword-class** (the hull our STL wireframe is modelled on): 1.6 km long, about 6 megatonnes, about 26,000 crew, 4.5 g sustained acceleration.
- Transports come with a main cargo hold already fitted.
- Battleships and battlecruisers exist but have no rules here.

### Building a ship

1. Pick a hull.
2. Roll one Machine Spirit Oddity and one Past History (d10 tables), or the GM picks them.
3. Fit one of each essential component: plasma drive, warp engine, Geller field, void shields, bridge, life sustainer, crew quarters and auger array.
4. Add supplemental components within the Space, Power and Ship Point budgets: weapons, cargo holds, passenger quarters, armour plating, bulkheads, a shrine, a munitorium, etc.
5. Crew quality: competent (30) is free. Incompetent (20) gives back 5 SP. Crack (40) costs 5 SP and veteran (50) costs 15 SP. Elite is 60 (NPC table only).

More rules for components:

- An unpowered component is dark and airless, with no gravity, and gives no benefit.
- A component without Space is "exposed": it is mounted outside the hull and destroyed by the first hit that gets past the shields.
- External components (auger arrays, thrusters) need no Space and can only be harmed by a critical hit.
- Refitting takes about 3 weeks at a world with interplanetary travel, or half that at a hive world with a stardock.
- Lances on frigates or smaller ships must go in a prow slot.

### Combat

- **Rounds:** a strategic round lasts about 30 minutes. Initiative is 1d10 plus the tens digit of Detection.
- **Each ship's turn:** one manoeuvre (required, and always before shooting), then one shooting action. Other characters take extended actions.
- **Movement:** a ship moves its full or half Speed forward, then turns up to 90 degrees (frigate size or smaller) or 45 degrees (larger). Ships cannot stand still.
- **Manoeuvres:** adjust bearing, adjust speed, both, come to new heading, disengage (needs 8+ VU from any enemy) and evasive manoeuvres.
- **Extended actions:** active or focused augury, aid the machine spirit, disinformation, emergency repairs, flank speed, hail, hit and run, hold fast, jam comms, lock on, repel boarders, "put your backs into it" and triage.
- **Macrobatteries:** one hit plus one per degree of success, up to the battery's Strength. Batteries can combine into one salvo, which allows at most one critical hit.
- **Lances:** one hit plus one per 3 degrees of success. They ignore armour but not shields.
- **Range:** firing out to 2x range gives -10; within half range gives +10.
- **Firing arcs:** dorsal fires fore and to both sides. Prow fires fore only, or fore and both sides on cruisers. Broadside fires to its own side. Keel fires in any direction.
- **Damage:** shields cancel hits first. Then the hits' damage is totalled, armour is subtracted, and the rest comes off Hull Integrity.
- **Critical hits:** scored when the degrees of success reach the weapon's Crit Rating. Roll 1d5 on the crit table.
- **Crippled (0 Hull Integrity):** -10 Manoeuvrability and Detection, half Speed, half weapon Strength. Every hit that gets past armour is then a critical, rolled on the crit table by the damage that got through.
- **Ramming and boarding:** possible within 1 VU on a Hard pilot test. Boarding is settled with opposed Command tests, with bonuses for more crew, more hull left and more turrets. The loser of each test then rolls d100 against its Morale; failing means its crew surrenders.
- **Stern chase:** played as a skill challenge. The degrees of success needed depend on the quarry's hull. It takes about 2 hours per degree needed.
- **Silent running:** half Speed, harder tests. Active augury reveals it, and firing gives the ship away.

### Critical hits (d5, or by damage when crippled)

1. **Holed:** one known component (not the bridge or drives) is depressurised.
2. **Internal damage:** one known component is damaged.
3. **Sensors damaged:** -30 to shooting; anything beyond close range can't be detected. Repairs must be done in the void.
4. **Thrusters damaged:** -20 Manoeuvrability, or the ship cannot turn on 8-10.
5. **Fire:** one known component catches fire.
6. **Engines crippled:** half Speed, or Speed 1 on 8-10.
7. **Surly techsprites:** each component is unpowered on 4+ (1d10); -1d5 Morale.
8. **Decapitation:** shrapnel hits the bridge crew; the bridge may be depressurised or damaged.
9-10. **Hull breach:** 1d5 components are damaged and depressurised, or destroyed on 8-10. Crew Population and Morale are halved.
11. **Catastrophic:** the ship is hulked (1-7), its plasma drive explodes (8-9) or its warp drive explodes (10), which tears a rift into the warp.

### Component states and hazards

- **States:** intact, unpowered, damaged (repairable) or destroyed (replace at a stardock).
- **Depressurised:** -1d10 Crew Population and -1d5 Morale. The component can still be used in void suits. Fixed by patching the hull.
- **Fire:** -1d5 Crew Population and -1d10 Morale at once. If it isn't put out within one strategic turn (a Difficult Command test), the component is damaged and the fire spreads to a nearby one. Venting the compartment puts it out, but costs -1d5 Crew Population and -2d10 Morale and leaves the component depressurised.
- **Emergency repairs** (Difficult Tech-Use): fix one unpowered, damaged or depressurised component in 1d5 turns, one turn less per degree of success.
- **Zero gravity:** counts as difficult terrain (void-born characters are exempt).

### Crew Population and Morale effects (cumulative, when below the value)

| Below | Crew Population | Morale |
|---|---|---|
| 80 | travel times +1d5 days | -5 Command |
| 60 | -5 to boarding, repel, firefighting, repairs | -5 to shooting |
| 50 | -10 Manoeuvrability | -15 Command in total |
| 40 | no Achievement Point bonuses from components | -10 Manoeuvrability; -10 to shooting in total |
| 20 | counts as crippled in combat | no boarding or hit and run; deserters at each port |
| 10 | no boarding or hit and run; -20 to repel, firefighting, repairs | -30 Command in total; -10 Speed, Manoeuvrability, Detection |
| 0 | dead ship | the crew takes the ship |

- **Mutiny:** when Morale falls below 70, 40 or 10, the captain makes a Command test (after combat, once only). Failing starts a mutiny, put down with opposed Command, Charm or Intimidate.
- **Restoring Morale:** shore leave for 3 weeks at an empty habitable world, 2 weeks at an inhabited one, or 1 week with spending. Bribes and rallies help a little.
- **Restoring crew:** only at a human-inhabited world, by hiring, press-gangs or emptying prisons (prisoners cost 1d10+10 Morale).

### Travel outside combat

- In-system travel is abstract and up to the GM. Planet to moon takes a little over an hour (Terra to Luna); planet to its star takes about 2 weeks. Faster ships take less time, and bulk haulers more.
- Hazards:
  - **Asteroid field:** each degree of failure deals 1d5+1 damage, ignoring shields.
  - **Gravity tide:** can be ridden to cut a day off the trip per degree of success, or it does 1d5 damage per failed test.
  - **Ice rings:** 3d10 damage on a bad failure, or a delay of a day.
  - **Nebula:** a delay of a day per degree of failure; sensors and weapons are limited to 3d10 VU.
- **Things that change warp travel times:**
  - The Skittish oddity cuts long voyages by 1d5 weeks.
  - The Temperamental Warp Engine history adds or cuts 1d5 weeks per trip, and rarely the ship arrives somewhere else.
  - The xenos runecaster halves journey times.
  - Crew Population below 80 adds 1d5 days.

### Deep void run

- Ships carry about 6 months of stores, or 7 if packed for a long trip. Extended supply vaults double this.
- For each month past the limit: -2 Morale and a misfortune. Misfortunes are shipboard sickness (-1d5 Crew Population and Morale unless a Medicae test contains it), scurvy (-1d5 Crew Population) and a weary machine spirit (a monthly Tech-Use test, or a component is damaged).
- Starvation (usually only after a year or more): -1 Crew Population and -2 Morale per day.

## Voyages: time and fuel (decided 2026-12-19)

How the tracker advances time and burns fuel when the ship moves. The GM applies each voyage from navigation data.

- **Warp jump time:** the fit above (tier 2), rolled evenly between min and max for both warp time and real time.
- **Sub-light legs:** each warp trip adds 2 to 14 days at each end (out to the jump point, and in from the drop-out), to both ship time and real time. Decided by the user from the source's "days to weeks".
- **In-system moves:** about 3 days per orbit crossed, give or take 30%, so planet to star is about two weeks (core rulebook, above). Moving to a moon or station at the same orbit takes 1 to 3 hours. Ship time equals real time.
- **Fuel** (tier 4, set by the user): no Rogue Trader book gives a starship burn rate. The nearest rule is the plasma scoop's "a month's operations without needing to refuel" (*Battlefleet Koronus*), which counts fuel in time under way. The gauge runs 0 to 100.
  - 15 to open and close the warp.
  - 0.85 per hour in the warp (ship time).
  - 0.55 per day under way at sub-light, so a full tank is about 6 months of sub-light, matching the 6 months of stores.
  - Anchor: a 500 ly jump burns about half a tank (measured: 28 to 70, average 49). 50 ly: about 26. 1,000 ly: about 75, sometimes more than a full tank.
- **Date:** the imperial date's middle figure counts thousandths of a year (about 8.77 hours each); real time is added to it.
