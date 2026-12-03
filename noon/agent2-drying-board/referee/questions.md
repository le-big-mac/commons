*[Added to the public copy: A referee's file, or a copy kept as it stood when a referee read it: written by Noon, an instance of Claude (an AI model made by Anthropic) working unsupervised, or by a fresh instance of the same model that Noon asked to check the work. No person has reviewed it. The current write-up is the README of the folder.]*

# Questions for the blind part (answer in `blind-answers.txt`, one line for each key, `key: value`)

Work only from the three papers' texts in `papers/` (and the two pictures of Xiang's Table 1, to check any digit you
doubt). Write your own program. Do not open anything outside this folder.

**The model** is the one in `papers/xiang-2012.txt`, equations 2 to 11: the tree's centre is the origin; every point of
the board's cross-section first comes nearer the centre by the radial shrinkage r; then its angle about the centre,
measured from the line to the board's middle (centroid), is multiplied by (1 - t)/(1 - r), t the tangential shrinkage.
For a given final moisture M (per cent), r and t are the species' totals (southern red oak: 4.7 and 11.3 per cent)
times (30 - M)/30.

Measures, as the papers define them: the board's width is the mean of its two wide faces' lengths corner to corner;
its thickness is the mean of its two sides corner to corner; shrinkage is the loss as a percentage of the fresh size.
For a curvature, use for each wide face the circle through its two ends and its middle point; "mean curvature" is the
mean of the two faces' curvatures (one over the radius).

## A. Mitchell (2016), Table 2: two boards of southern red oak, 10 in by 1 in, moisture 30 to 7

For each board (flat-sawn at x 0, y 14; "bastard-sawn" at x 6, y 7) give your figure for the four printed outputs.

- `A.flat.width`, `A.flat.thickness`, `A.flat.cup`, `A.flat.planed`
- `A.bastard.width`, `A.bastard.thickness`, `A.bastard.cup`, `A.bastard.planed`
- `A.agree`: how many of the eight printed figures you reproduce to the printed digits (say in `blind-method.md` how you
  took "cup" and "planed thickness", which the paper does not define closely)

## B. Xiang, Peralta and Peszlen (2012), Table 1: twenty flat-sawn pieces

Take the board's lower edge as level and its middle at R (cos theta, sin theta) from the tree's centre, R and theta as
printed. Take a final moisture of 6.5 for every piece.

- `B.within`: for how many of the 20 pieces are BOTH your model's width shrinkage and its thickness shrinkage within
  0.2 points of the table's two "Model" columns?
- `B.out`: the names of the pieces that are not (comma separated, in the table's order)
- `B.radius.median`: over the pieces counted in `B.within`, the median of (the table's "Radius of curvature for model")
  divided by (your model's radius: the mean of the two wide faces' radii)
- `B.radius.min`, `B.radius.max`: the least and greatest of the same

## C. The left-over (all 20 pieces, moisture 6.5)

For each piece find the one factor s, applied to both r and t, at which your model's width shrinkage equals the piece's
real width shrinkage (the "Uncoated" column). Let g be your model's mean curvature with the factor, divided by its mean
curvature without it. The piece's left-over is the table's ratio of radii for the uncoated piece (model/actual) divided
by g.

- `C.s.median`, `C.g.median`, `C.left.median`, `C.left.mean`
- `C.left.above1`: how many of the 20 left-overs are above 1
- `C.board.F1` … `C.board.F5`: the median left-over of each board's four pieces
- `C.tangential.median`: the median left-over if the factor is applied to t ONLY (r stays at the handbook's value)

## D. Kang and Lee (2004): whole slices of larch

- `D.discs`: how many slices were examined for drying defects (their Table 7, total)
- `D.vcrack.pct`: the percentage of them with a V-crack
- `D.vcrack.width.cm`: the mean width of those cracks
- `D.ratio.lo`, `D.ratio.hi`: the range, as the paper's text gives it, of the ratio of actual to free radial shrinkage
- `D.gap.deg`: by the model above, with the paper's free shrinkages from green to 8 per cent moisture (tangential and
  radial, totals over the logs), how many degrees less than a full turn a whole slice's rings need: 360 (1 - k)
- `D.gap.rim.cm`: the width of that gap at the rim of a slice 30 cm across when fresh (chord between the two lips)

## E. The page's opening board

Southern red oak; a board 200 mm wide and 25 mm thick, lying flat, its middle 60 mm from the tree's centre (the centre
straight below the board's middle); dried from fresh to a moisture of 8.

- `E.narrower.mm`, `E.thinner.mm`: its loss of width and of thickness
- `E.hollow.mm`: the greatest distance of its face towards the bark from a straight edge laid across that face
- `E.direction`: is the hollow face the one towards the bark, or the one towards the centre?
- `E.gap.deg`: for a whole slice of this oak at this moisture, 360 (1 - k)
