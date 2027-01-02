# VOLUTA: seven closed Herculaneum scrolls I unrolled

[![The seven strips to the same scale](cover.jpg)](https://andreashad04.github.io/voluta/)

**[See all seven to the same scale](https://andreashad04.github.io/voluta/)** in your browser.

A voluta is one turn of a rolled papyrus. These seven scrolls are still closed. I unrolled them from the public X-ray scans, every turn has a number and lies flat. In places a turn jumps to the next sheet, and there are holes. Look at the scan before you build on a spot. The ink comes from models, so a mark can also be a fibre or a crack. On PHerc. MANB I haven't found any yet.

|strip page|turns|length in m|area in cm²|papyrus within 77 µm of a turn (50 µm)|faults on cm of line|my estimate|repository|
|---|---|---|---|---|---|---|---|
|[Paris 4](https://andreashad04.github.io/voluta-paris4/)|133|13.1|10,051|88% (73%) above the cut|5 on 23|one every 5 cm (2 to 14)|[voluta-paris4](https://github.com/AndreasHad04/voluta-paris4)|
|[PHerc. 139](https://andreashad04.github.io/pherc139/)|118|9.4|11,853 (156 with a wrong number)|85% (73%)|28 on 313|55 (30 to 110)|[pherc139-unrolled](https://github.com/AndreasHad04/pherc139-unrolled)|
|[PHerc. 842](https://andreashad04.github.io/voluta-pherc0842/)|105|8.5|4,907|70% (57%)|47 on 240|75 (50 to 150)|[voluta-pherc0842](https://github.com/AndreasHad04/voluta-pherc0842)|
|[PHerc. 1451](https://andreashad04.github.io/voluta-pherc1451/)|82|4.4|4,543 (1,983 with a wrong number)|87% (73%)|33 on 285|90 (50 to 230)|[voluta-pherc1451](https://github.com/AndreasHad04/voluta-pherc1451)|
|[PHerc. MANB](https://andreashad04.github.io/voluta-phercmanb/)|48|3.4|4,557|82 to 83% (63%)|24 on 527|38 (26 to 61)|[voluta-phercmanb](https://github.com/AndreasHad04/voluta-phercmanb)|
|[PHerc. 332](https://andreashad04.github.io/voluta-pherc0332/)|62|2.5|1,616 (694 with a wrong number)|84 to 85% (71 to 72%)|41 on 292|a good deal higher than 41|[voluta-pherc0332](https://github.com/AndreasHad04/voluta-pherc0332)|
|[PHerc. 1667](https://andreashad04.github.io/voluta-pherc1667/)|41|1.8|1,023, filled 1,102|72 to 75% (56 to 58%), filled 79% (62%)|36 on 168|50, maybe up to 100|[voluta-pherc1667](https://github.com/AndreasHad04/voluta-pherc1667)|

The length has the gaps between torn turns in it. Filled means the turns of PHerc. 1667 in version 1.1, many of their holes have new ground there, the faults are counted on the turns before that. A fault is a place where a turn jumps to another sheet or cuts a fold short. They were counted in random windows, line by line, and my estimate adds the missed ones. On PHerc. MANB the steps that are marked don't count. Paris 4 was checked differently, don't compare it, and it ends above some crushed bands. Parts of three other scrolls have a wrong turn number, the page says which to leave out.

Where a sheet is crushed, a flat turn can hide a strip of papyrus between two rows. On PHerc. 1667 I opened most of these creases. Take distances from the scan coordinates.

## More

- [METHOD.md](METHOD.md) says how it's made.
- [glue_joints](glue_joints) has 61 places where the sheets of five of these scrolls are glued, pairs of points to test a winding net, and a program that checks whether your turn numbers hold from bottom to top.
- What stays: the turn numbers and the file names.
- A click on a strip page gives the turn and the coordinates in the scan.

Scripts are MIT, everything else is CC BY-NC 4.0 like the scans. Thanks to the Vesuvius Challenge for the scans, the ink of Paris 4 and the ink model of PHerc. 1667 (ink_canonical_2um), to Sean Johnson and the team for the winding model, to Priyank Aranke for Studio, the ink model of four others, and to David Josey for the centre line of PHerc. MANB.
