# Official Horus Heresy galaxy map

Tier 1 source (see the lore and sourcing rule in [CLAUDE.md](../../CLAUDE.md)), supplied by the user on 2026-11-22: the official Horus Heresy map of the galaxy. It is the basis of the Navigation starmap: every place it shows sits where it puts it.

The image is kept at `docs/ref/hh-galaxy-map.webp` (1200 x 800). It is Games Workshop artwork, so it is listed in `.gitignore` and stays out of the repository. This file holds only the positions read off it.

## How the map was read

- **Method:** labels were read by hand from enlarged, gridded copies of the image. The place point is the centre of its label; for a storm, the centre of its drawn outline.
- **Scale:** the core is the centre of the map's spiral (the ring of dense stars round Lastrati), at pixel (655, 420). Terra is the centre of the Segmentum Solar ring, at (387, 415). Terra is set 26,000 ly due west of the core, as before. That gives 97 ly per map pixel and a turn of about 1 degree.
- **Chart units:** 1 unit = 1,000 ly; east = +e, north = +n.
- **Accuracy:** about +/- 1,000 ly at best. The map is a painting, not a survey.

## Borders and regions

All of these are drawn as dashed lines in the "segmentums" overlay (on by default).

- **Segmentum Solar:** a ring round Terra, radius about 10,400 ly.
- **Four borders run out from the ring:**
  - Obscurus / Ultima to the north-east, out to the galaxy's northern edge.
  - Ultima / Tempestus to the south-east, through the Wrath of the Hungering Gyre to the southern edge.
  - Tempestus / Pacificus to the south-west.
  - Obscurus / Pacificus to the north-west, through the Ocularis Malifica.
- **Outer lines:**
  - A northern rim line. Isstvan, Abyss and Neo-geddon lie beyond it; the chart calls that "northern rim".
  - An eastern rim line. Beyond it lie the Ghoul Stars to the north and the Eastern Fringe to the south.
  - A long loop from the Solar ring up past Lucius, west under the Halo Stars, down the Pacificus side, and joining a southern rim line that ends at the Hungering Gyre. The Veiled Region lies beyond the southern rim.
- **Region names on the map, kept as labels:** halo stars, ghoul stars, eastern fringe, veiled region, the inter-galactic void, the dominion of storms, the thirteen realms, the death of reason, charadon sector, uhulis sector, mandragoran sector, golgothan wastes, and two prohibited zones ("area forbidden" in the north, "plague cordon enforced" in the east).
- **How a place's region was decided:** the Solar ring first. Otherwise, the direction from Terra: Ultima from -46 to 45 degrees, Obscurus to 135, Pacificus to 222, Tempestus to 314. Then the outer lines.
- **Judgement calls:**
  - Fenris sits on the Solar ring line, so its region is set to Obscurus, as lore has it.
  - Neo-geddon is beyond the northern rim, like Isstvan.

## Judgement calls on the places

- **Names copied as the map spells them**, except Cthonia, which keeps the usual spelling (the map has "Chthonia").
- **"Angehs":** the blackletter reading is uncertain.
- **"Unwit"** is Inwit with a decorated I.
- **Forge worlds** are the labels with a cog. That includes Sarum, which lore otherwise says little about.
- **Kept where they were:** places the map does not show keep their earlier positions. These are estimates, not map data: ullanor, murder, sixty-three nineteen, beta-garmon, phall and nuceria. Sotha keeps the same step east of Macragge as before, "on the eastern fringe of ultramar".
- **Campaign places (user's choice):** rattigon, where the ship is stationed, is 1,000 ly from calth on the line towards terra; the a3.4 waystation is 1,500 ly along the same line.
- **Lore for the new worlds:**
  - Most of the new worlds have no lore here. They are typed "charted world", and lore names none of their stars, so their stars and filler bodies are generated (flagged "auspex return").
  - Necromunda, Tallarn, Signus Prime and Chondax carry short canon notes.
  - Cypra Mundi's naval base is 40k lore (tier 2), flagged "archive fragment".
- **Cthonia** is now 3,400 ly from Sol, as the map places it, so the real stars round Sol no longer show in its local view.

## Positions

| place | group | region | map pixel (x, y) | chart (e, n) |
|---|---|---|---|---|
| rattigon | campaign | ultramar // ultima segmentum | not on map: 1,000 ly from calth towards terra | 19.98, -19.8 |
| a3.4 waystation | campaign | ultramar // ultima segmentum | not on map: 1,500 ly from calth towards terra | 19.52, -19.61 |
| sol | campaign | segmentum solar | 387, 415 | -26.0, 0.0 |
| ocularis malifica | other | segmentum obscurus | 322, 288 | -32.5, 12.2 |
| calth | campaign | ultramar // ultima segmentum | 867, 632 | 20.9, -20.2 |
| isstvan | campaign | northern rim | 586, 77 | -7.3, 33.1 |
| ullanor | other | ultima segmentum | not on map (kept) | -13.0, 8.0 |
| nikaea | other | segmentum solar | 482, 452 | -16.7, -3.4 |
| davin | other | ultima segmentum | 583, 437 | -7.0, -1.8 |
| laeran | other | ultima segmentum | 945, 470 | 28.2, -4.3 |
| murder | other | position unrecorded | not on map (kept) | 37.0, 11.0 |
| sixty-three nineteen | other | position unrecorded | not on map (kept) | 31.0, 24.0 |
| beta-garmon | other | segmentum solar | not on map (kept) | -20.0, -3.0 |
| phall | other | ultima segmentum | not on map (kept) | 3.0, 15.0 |
| sotha | other | ultramar // ultima segmentum | not on map (kept) | 25.3, -17.9 |
| caliban | legion homeworld | segmentum obscurus | 348, 228 | -30.1, 18.1 |
| chemos | legion homeworld | ultima segmentum | 577, 487 | -7.4, -6.6 |
| olympia | legion homeworld | ultima segmentum | 770, 396 | 11.1, 2.5 |
| chogoris | legion homeworld | ultima segmentum | 680, 495 | 2.6, -7.2 |
| fenris | legion homeworld | segmentum obscurus | 454, 337 | -19.6, 7.7 |
| inwit | legion homeworld | segmentum tempestus | 447, 535 | -20.0, -11.5 |
| nostramo | legion homeworld | ghoul stars | 907, 184 | 24.0, 23.3 |
| baal | legion homeworld | ultima segmentum | 671, 277 | 1.3, 13.9 |
| medusa | legion homeworld | segmentum obscurus | 282, 252 | -36.5, 15.6 |
| nuceria | legion homeworld | eastern fringe | not on map (kept) | 30.0, -13.0 |
| macragge | legion homeworld | ultramar // ultima segmentum | 870, 660 | 21.3, -22.9 |
| barbarus | legion homeworld | segmentum tempestus | 354, 676 | -28.7, -25.4 |
| prospero | legion homeworld | ultima segmentum | 527, 413 | -12.4, 0.4 |
| cthonia | legion homeworld | segmentum solar | 375, 448 | -27.1, -3.2 |
| colchis | legion homeworld | segmentum pacificus | 231, 326 | -41.3, 8.3 |
| nocturne | legion homeworld | ultima segmentum | 637, 565 | -1.5, -14.1 |
| deliverance | legion homeworld | segmentum tempestus | 506, 656 | -14.0, -23.2 |
| lucius | forge world | segmentum obscurus | 477, 194 | -17.7, 21.6 |
| stygies | forge world | segmentum pacificus | 237, 390 | -40.6, 2.2 |
| voss | forge world | segmentum solar | 326, 400 | -31.9, 1.3 |
| sarum | forge world | ultima segmentum | 590, 412 | -6.3, 0.7 |
| ryza | forge world | ultima segmentum | 535, 438 | -11.6, -2.0 |
| anvillus | forge world | ultima segmentum | 695, 367 | 3.8, 5.2 |
| phaeton | forge world | segmentum solar | 338, 475 | -30.6, -5.9 |
| graia | forge world | segmentum tempestus | 325, 555 | -31.8, -13.7 |
| gryphonne | forge world | segmentum tempestus | 484, 686 | -16.1, -26.1 |
| tigrus | forge world | ultima segmentum | 885, 498 | 22.4, -7.1 |
| accatran | forge world | ultima segmentum | 770, 548 | 11.4, -12.2 |
| neo-geddon | other | northern rim | 663, 39 | 0.1, 37.0 |
| kangda | other | segmentum obscurus | 274, 75 | -37.6, 32.8 |
| abyss | other | northern rim | 448, 90 | -20.7, 31.6 |
| opuscalus noctis | other | segmentum obscurus | 171, 136 | -47.5, 26.7 |
| morox | other | segmentum obscurus | 366, 167 | -28.5, 24.0 |
| hellion | other | segmentum obscurus | 220, 222 | -42.5, 18.4 |
| goth | other | segmentum obscurus | 541, 239 | -11.4, 17.3 |
| cypra mundi | other | segmentum obscurus | 415, 266 | -23.6, 14.5 |
| lamrys | other | ultima segmentum | 625, 251 | -3.2, 16.3 |
| bodt | other | ultima segmentum | 581, 274 | -7.4, 14.0 |
| sarcosa | other | segmentum pacificus | 206, 286 | -43.8, 12.2 |
| kayvas belt | other | ultima segmentum | 572, 321 | -8.2, 9.5 |
| khur | other | segmentum pacificus | 206, 352 | -43.7, 5.8 |
| seraphina | other | segmentum solar | 352, 363 | -29.5, 5.0 |
| lorin alpha | other | segmentum solar | 482, 381 | -16.8, 3.5 |
| chondax | other | ultima segmentum | 577, 369 | -7.7, 4.8 |
| lastrati | other | ultima segmentum | 643, 392 | -1.2, 2.7 |
| olmec | other | segmentum solar | 330, 428 | -31.5, -1.4 |
| sulis | other | ultima segmentum | 737, 463 | 8.0, -4.0 |
| vasalius | other | segmentum pacificus | 220, 452 | -42.1, -3.9 |
| shedim | other | segmentum solar | 440, 475 | -20.8, -5.7 |
| necromunda | other | segmentum solar | 430, 497 | -21.7, -7.9 |
| gehenna | other | segmentum tempestus | 288, 510 | -35.4, -9.4 |
| taras | other | segmentum tempestus | 360, 529 | -28.4, -11.1 |
| tallarn | other | segmentum tempestus | 461, 586 | -18.5, -16.4 |
| luth tyre | other | segmentum tempestus | 446, 612 | -19.9, -19.0 |
| galaspar | other | veiled region | 365, 720 | -27.6, -29.6 |
| finding of the lost son | other | segmentum pacificus | 190, 545 | -44.9, -13.0 |
| vayber | other | ultima segmentum | 722, 573 | 6.8, -14.7 |
| neverlight | other | ultima segmentum | 775, 653 | 12.1, -22.4 |
| bale | other | ultima segmentum | 765, 680 | 11.1, -25.0 |
| incalpeta terminus | other | ultima segmentum | 765, 748 | 11.3, -31.6 |
| saran luxor | other | eastern fringe | 970, 712 | 31.1, -27.7 |
| impetus | other | ultima segmentum | 853, 470 | 19.3, -4.5 |
| orpheus prime | other | ultima segmentum | 956, 510 | 29.4, -8.2 |
| constantium | other | eastern fringe | 1086, 497 | 41.9, -6.7 |
| signus prime | other | eastern fringe | 1035, 411 | 36.8, 1.6 |
| konig secundus | other | ultima segmentum | 930, 376 | 26.6, 4.8 |
| memlok | other | ultima segmentum | 952, 321 | 28.6, 10.1 |
| desperation | other | ghoul stars | 1027, 262 | 35.8, 16.0 |
| honourum | other | ultima segmentum | 790, 247 | 12.8, 17.0 |
| angehs | other | ultima segmentum | 819, 195 | 15.5, 22.1 |
| quai jinn | other | ultima segmentum | 842, 105 | 17.6, 30.9 |
| the maelstrom | other | ultima segmentum | 613, 435 | -4.0, -1.5 |
| wrath of the hungering gyre | other | segmentum tempestus // ultima border | 612, 668 | -3.7, -24.1 |
