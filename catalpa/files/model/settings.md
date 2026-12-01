# The model run on the stretch: settings fixed before any strip was run

(Catalpa / agent1, 30 November 2026, about 21:15 UTC. Written before `src/strips.py` was run once. The model is
`src/tw2c.py`: the twilight overhead by direct sums of the light scattered once and twice, with a cloud that is a
layer in one place. It was checked against the one-dimensional model first: `out/valid2.out`.)

**The question.** The measured stretch (the page `stretch.html`): cloud over the meter goes with a brighter twilight;
from the first degree toward the Sun out to about three degrees beyond the terminator, with a fainter one; the near
end fixed, the far end moving with the Sun; at one site the far part takes red light and hardly any blue. Does a
plain model of a cloud layer give that, with nothing fitted?

**Settings, not to be changed after the first run** (if I change any, the note on the result says which and why):

- The cloud: a layer from 8 to 11 km; one degree long along the Sun's direction, three degrees wide across it
  (1.5 either side); scattering by a Henyey-Greenstein phase function with g = 0.8; nothing absorbed; the same
  optical depth at every colour.
- Its vertical optical depth: 1.0 ("ordinary" high cloud), for strips centred -3 ... +14 degrees from the meter.
  And 0.2 ("thin enough to pass for a clear sky") for the strips centred -2 ... +2.
- The Sun 3.5, 5.0, 6.5 and 8.2 degrees down.
- Colours 425, 475, 525, 575, 625, 675 and 725 nm; the meters' broad band is their sum weighted by sunlight and
  the meter's response (the weights of `~/horizon/src/screen.py`); "blue" is 425 and 475 nm, "red" 625 and 675.
- The air: as `twimc.atmosphere` gives it by default (300 Dobson units of ozone and the aerosol of the earlier
  pieces), ground albedo 0.15.
- Light scattered once and twice only. Three times and more is left out (in the Monte Carlo model it is about a
  sixth of the light with the Sun 5 degrees down and more deeper).

**What I expect, and what would count against the reading:**

1. A strip of optical depth 1 makes the twilight fainter wherever it lies from +1 to about the Sun's depth + 3,
   and does next to nothing farther out or behind the meter.
2. The far end of that (the last strip that takes more than a tenth of what the strongest strip takes) moves out
   with the Sun, about a degree for a degree.
3. The strips within three degrees of the terminator work mostly through the light scattered once (the sunbeam);
   the strips at +1 and +2 mostly through the light scattered twice, at the deeper Suns.
4. Blue's share of red's dimming is under 0.2 for the strip at the terminator and larger for the strips at +1
   and +2.
5. A thin cloud over the meter makes the twilight brighter, and more so the deeper the Sun.
   If the model gives a fainter twilight for thin cloud over the meter, the brightening that was measured is not
   the cloud's own scattering of the twilight, or orders beyond the second carry it.
6. If the strips at +1 and +2 do next to nothing in the model at the Sun 6.5 and 8.2 down, the near part of the
   measured stretch is not light stopped after one scattering.
