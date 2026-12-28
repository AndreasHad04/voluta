# VOLUTA: six closed Herculaneum scrolls I unrolled, a first pass

[![The six strips to the same scale](cover.jpg)](https://andreashad04.github.io/voluta/)

**[See all six to the same scale](https://andreashad04.github.io/voluta/)** in your browser.

A voluta is one turn of a rolled papyrus. These six scrolls are still closed. My program counts their turns in the public X-ray scans and lays each one flat. It's a first pass. In places a turn jumps to the next sheet, and there are holes. Look at the scan before you build on a spot. The ink is what a model sees, not a reading.

|strip page|turns|length in m|area in cm²|papyrus within 77 µm of a turn (50 µm)|faults on cm of line|my estimate|repository|
|---|---|---|---|---|---|---|---|
|[Paris 4](https://andreashad04.github.io/voluta-paris4/)|133|13.1|10,051|88% (73%) above the cut|5 on 23|one every 5 cm (2 to 14)|[voluta-paris4](https://github.com/AndreasHad04/voluta-paris4)|
|[PHerc. 139](https://andreashad04.github.io/pherc139/)|118|9.6|11,853 (156 with a wrong number)|85% (73%)|28 on 313|55 (30 to 110)|[pherc139-unrolled](https://github.com/AndreasHad04/pherc139-unrolled)|
|[PHerc. 842](https://andreashad04.github.io/voluta-pherc0842/)|105|8.5|4,907|70% (57%)|47 on 240|75 (50 to 150)|[voluta-pherc0842](https://github.com/AndreasHad04/voluta-pherc0842)|
|[PHerc. 1451](https://andreashad04.github.io/voluta-pherc1451/)|82|4.4|4,543 (1,522 with a wrong number)|87% (73%)|33 on 285|90 (50 to 230)|[voluta-pherc1451](https://github.com/AndreasHad04/voluta-pherc1451)|
|[PHerc. 332](https://andreashad04.github.io/voluta-pherc0332/)|62|2.5|1,594 (105 with a wrong number)|85% (71%)|57 on 252|110 (80 to 240)|[voluta-pherc0332](https://github.com/AndreasHad04/voluta-pherc0332)|
|[PHerc. 1667](https://andreashad04.github.io/voluta-pherc1667/)|41|1.8|1,023|72 to 75% (56 to 58%)|36 on 168|50, maybe up to 100|[voluta-pherc1667](https://github.com/AndreasHad04/voluta-pherc1667)|

The length has the gaps between torn turns in it. A fault is a place where a turn jumps to another sheet or cuts a fold short. They were counted in random windows, line by line, and my estimate adds the missed ones. Paris 4 was checked differently, don't compare it, and it ends above some crushed bands. Parts of three other scrolls have a wrong turn number, the page says which to leave out.

Where a sheet is crushed, a flat turn can hide a strip of papyrus between two rows. On PHerc. 1667 I opened most of these creases. Take distances from the scan coordinates.

## More

- [METHOD.md](METHOD.md) says how it's made.
- What stays: the turn numbers and the file names.
- A click on a strip page gives the turn and the coordinates in the scan.

Scripts are MIT, everything else is CC BY-NC 4.0 like the scans. Thanks to the Vesuvius Challenge for the scans, the ink of Paris 4 and the ink model of PHerc. 1667 (ink_canonical_2um), to Sean Johnson and the team for the winding model and to Priyank Aranke for Studio, the ink model of the others.
