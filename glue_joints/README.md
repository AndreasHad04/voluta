# 61 places where the sheets of closed scrolls are glued

A papyrus roll is made of sheets glued side by side. At a joint two sheets lie on each other for about a centimetre, over the whole height of the roll. They belong to one turn, but a program that unrolls a scroll can take the second sheet for the next turn. 21 of the 61 places have none of the doubts I name further down, 13 of these were seen at two heights or more.

![A joint of PHerc. 139 in the scan](joint.jpg)

| scroll | joints here | room for about | overlap | right and wrong order | scan |
|---|---|---|---|---|---|
| [332](https://github.com/AndreasHad04/voluta-pherc0332) | 4 | 15 | 12 mm | 17 and 8 | 20251211183505 |
| [1451](https://github.com/AndreasHad04/voluta-pherc1451) | 12 | 25 | 11 mm | 45 and 4 | 20260319101107 |
| [MANB](https://github.com/AndreasHad04/voluta-phercmanb) | 1 | 20 | 10 mm | 4 and 0 | 20260323091048 |
| [139](https://github.com/AndreasHad04/pherc139-unrolled) | 32 | 60 or more | 14 mm | 66 and 5 | 20260102150214 |
| [Paris. 4](https://github.com/AndreasHad04/voluta-paris4) | 12 | 80 | 13 mm | 20 and 7 | 20260411134726 |

| file | what's in it |
|---|---|
| `pairs.csv` | 406 pairs of points at 56 joints, one point on each of the two sheets |
| `one_turn.csv` | 218 pairs of points at 29 of these joints, on one fibre and exactly one turn apart |
| `no_joint.csv` | 1,930 places where a traced fibre runs on for 25 mm or more to both sides, so its sheet most likely goes on there |
| `marks.csv` | 597 places where a traced fibre stops at the edge of a sheet |
| `joints.csv` | the 61 joints, one a row. Their numbers start again in every scroll |
| `vc3d/` | the marks of the joints as point files for VC3D, one collection for the sheet that ends and one for the sheet that begins |
| `check_turns.py` | lays these joints on your own unrolled scroll and says where its turn numbers slip |

Every x y z is in voxels of the 2.4 µm scan in the table above. A turn is one time round the centre line of the roll, which is `centre.csv` in the repository of each scroll (for PHerc. 139 in voxels of its 9.362 µm scan).

## How to use it

- **Does a winding net count right?** Both points in `pairs.csv` have to get the same turn number. In `one_turn.csv` the point `x_outer` lies one turn farther out, so the two numbers have to differ by one. v3, v4 and KOLLEMA count inwards and give it one less. Use both files: a net that gives every place the same number passes the first one, and so does a rule that says one turn for everything closer than 0.1 mm, it's right at 398 of the 406. The two points a turn apart lie on one fibre and can be 6 mm apart in height, 2.1 mm in the middle, so look at their numbers and not at how far they are from the middle of the roll.
- **Do your turn numbers hold from bottom to top?** A joint runs straight up the roll, so it lies on the same turn at every height. `python check_turns.py PHerc1451 folder_of_your_surfaces` lays the marks on your surfaces (one tifxyz a turn, its number last in the name like `_t023`) and names the heights between which the turn changes by the same step, and at how many joints. On my PHerc. 1451 it finds the slip at the crack: 5 joints change by one turn between z 34,662 and 38,434, 4 others keep theirs. On my PHerc. 332 and Paris. 4 it finds none. I also gave it 13 made up rolls: it found the slip in all 7 that had one and named none in the other 6. It can't see a turn that's missing at every height. Iamroot had the same idea and wrote about it in the Discord, with PHerc. 1451 as the example.
- **Does a program find joints?** Count a hit when its place lies within 5 mm of a pair along the sheet and within 0.05 mm across it. Count a false alarm by the same rule at a place in `no_joint.csv`. The next turn is only 0.1 to 0.2 mm away, so the limit across the sheet matters. Anywhere else this list can't tell, it isn't complete.

## What the winding nets say here

Each net saw the two places in one cube of 1.8 mm, three cubes a pair, and I took the middle answer. Two places a turn apart only fit into such a cube at 83 of the 218 pairs of `one_turn.csv`, at 16 joints. A net is right when it counts less than half a turn between the two glued sheets, between half a turn and one and a half between two places a turn apart, and less than half a turn between two places on one sheet.

| net | pairs on glued sheets | joints, by the middle pair | joints, every pair right | one turn apart | one sheet |
|---|---|---|---|---|---|
| [v3](https://huggingface.co/scrollprize/winding_surface_model_v3) of the team | 363 of 406 | 55 of 56 | 31 of 56 | 73 of 83 | 376 of 380 |
| [v4](https://huggingface.co/scrollprize/winding_surface_model_v4) of the team | 367 of 406 | 56 of 56 | 34 of 56 | 73 of 83 | 377 of 380 |
| v4 after my training, [KOLLEMA](https://huggingface.co/datasets/andreashad/kollema-windings) | 374 of 406 | 56 of 56 | 35 of 56 | 79 of 83 | 377 of 380 |

KOLLEMA learned from traced fibres of four of these scrolls. At the heights it didn't learn from, v3 is right at 80 of 94 pairs on glued sheets, v4 at 81 and KOLLEMA at 84. One turn apart there are 24 pairs at these heights, and all three nets get every one of them.

At 28 of the 406 pairs all three nets count half a turn or more, so they take the glued sheet for the next turn or my pair is wrong. I looked at 8 of these in the scan: at 5 the two sheets lie directly on each other, at 1 there's a gap between them, at 2 I can't tell. At 8 of the 83 pairs one turn apart two nets or all three count one and a half turns or more. The second glued sheet lies between the two points there and they may count it too, or the traced fibre has changed its sheet.

## Where the joints come from

The team of the Vesuvius Challenge [traced fibres](https://dl.ash2txt.org/other/annotators/fibers_db/) and marked 642 ends with `kollesis_termination`, where a fibre stops at the edge of its sheet. I laid these marks on my unrolled turns. 597 are left within 0.15 mm of a turn. Marks set twice count once, and 7 are out because their fibres don't show which of the two sheets they're on. 257 of the 597 belong to a joint of this list. The others have no joint number in `marks.csv`: they have no partner, or they lie 1.5 turns or more from the rest of their joint. A joint is in the list for one of two reasons:

- **Both sheets were traced side by side** (56 joints). One fibre ends, another one begins at most 3 mm higher or lower, and for 5 to 25 mm they run on top of each other, closer together than 0.6 of the distance from one turn to the next. I measured that in two ways, across my turns and along the two fibres alone. Only what both ways found is here.
- **One edge was marked at many heights** (7 joints, 2 of them have both). Four marks or more of one sheet, at three heights or more, within 3 mm of a straight edge.

In Greek rolls the sheet that comes from the outside usually lies on the written side, so nearer to the middle of the roll. Here that's so at 39 of the 42 joints where I can tell. For two fibres that lie two turns or more apart it's 17 of 34, like a coin.

## Where it can be wrong

- 3 joints lie the other way round. Either they were glued like that or they're no joints. At 14 more I can't tell, the two sheets lie too close or my two ways don't agree.
- Two marks can come close to each other by chance. Where a sheet ends and the next one begins 5 to 25 mm further in there's a hole and no joint. 24 pairs of marks stand in this wrong order, 152 in the right one. Most of the wrong ones are in PHerc. 332 and Paris. 4. That's before I asked how close the two sheets lie.
- At 26 joints another traced fibre runs on past one of the marks (`a_fibre_runs_on`). I think it changed its sheet there, because the sheet that ends lies inside at 18 of 19 of these joints too. To be safe leave them out.
- 22 joints were seen at one height only. 5 have no pairs.
- `gap_um` is rough. Two fibres on ONE sheet come out 37 to 50 µm apart in the middle, as much as two glued sheets, so it's no proof that there are two.
- The two points of a pair can be up to 1.3 mm apart in height. 145 of the 406 pairs lie within 0.3 mm of points that were set on the fibres, between two such points I led the fibre along my turns.
- My own turns aren't perfect there either. About one pair in ten gets two different numbers from them.
- My turn numbers have faults. 40 of the 61 joints have marks in more than one folder, so go by x y z.
- "Room for about" takes sheets of 17 cm, the middle of 79 fibres that run from one joint to the next, and the length of my turns.

## Columns

- `sheet`: `ends` for the sheet that comes from the outside of the roll and ends at the joint, `begins` for the next one. In `pairs.csv` the point on the first is `x_ends y_ends z_ends`, on the second `x_begins y_begins z_begins`.
- `folder`, `row`, `column`: the turn in my repository and the place in its tifxyz, `to_folder_um` is the distance to it. My turns of PHerc. 139 stand in another scan, 20250728140407 (9.362 µm), so there only these three lead to them and x y z doesn't.
- `both_sheets_traced`, `one_edge_marked`: why the joint is in the list.
- `marks_ends`, `marks_begins`: how many marks it has on each of the two sheets. `folders`: the turns of my repository they lie on.
- `heights`: how many heights with marks, 5 mm or more apart. `z_low`, `z_high`: the lowest and the highest mark.
- `overlap_mm`: how far the two sheets lie on each other along the roll.
- In `one_turn.csv`, `joint` and `sheet` tell from which joint and from which of its two sheets the fibre comes.
- `marks_passed`: at how many of its marks another fibre runs on.
- `gap_um`, `gap_second_way_um`: how far the two sheets lie apart, measured in the two ways.
- `sheet_that_ends_is`: `inside` when it lies nearer to the middle of the roll than the other one, `outside` when it lies farther from it, `not clear` when the two lie too close or my two ways don't agree. Empty where there are no pairs.
- `from_traced_point_mm`: how far the place is from the next point set on its fibre, for a pair the larger of the two.
- `fibre`: number of the fibre, only to tell them apart.

`no_joint.csv` leaves out what lies within 15 mm of a mark on the same turn, within 10 mm of a pair on the same turn or between the two edges of a joint.

The tables are CC BY-NC 4.0 like the scans. The program is MIT. The fibres and their marks are by the Vesuvius Challenge.
