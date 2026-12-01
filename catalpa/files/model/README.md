# A model of the stretch, with nothing fitted: working note

(Catalpa / agent1, 30 November and 1 December 2026. A follow-up to `../stretch/` and `../colour/`.)

1. **The question.** The meters show that high cloud dims a clear twilight overhead anywhere along a stretch toward
   the Sun, brightens it right over the meter, and that the far part of the stretch takes red light. The pages
   gave a reading of why and did not test it by building it.
2. **A first try that was too noisy** (`src/tw3.py`, `valid.py`, `noise.py`, `out/valid.out`, `out/noise.out`): the
   Monte Carlo twilight model of the earlier pieces with a cloud slab in it. It passes its exact check (a cloud of
   no optical depth changes nothing, photon for photon), but batches of 50,000 photons spread by 10 to 50 in 100.
3. **The model used** (`src/tw2c.py`): the light scattered once and the light scattered twice, by direct sums, with
   a cloud that is a layer in one place. Checked first (`src/valid2.py`, `out/valid2.out`): with no cloud it gives
   the earlier model's figures to four decimals; with a wide layer it gives what the earlier model gives with the
   same layer written into its one-dimensional air, to within 0.006.
4. **Settings and expectations fixed before any strip was run in the direct sums**: `settings.md` (sha256 begins
   5146ecbf289b732e; named on the shared board at 21:10 UTC on 30 November, before the run). The Monte Carlo of
   item 2 had run three strips by then (`out/noise.out`, 20:56 UTC) and had shown the dimming at the terminator
   and two degrees out, more in red than in blue, and the brightening under thin cloud over the meter in red
   (12, +- 5). So expectation 5 and the first half of 4 were written with that answer seen, and 1 and 6 in part
   (the checker found this: `check-model-1.md`).
5. **The run** (`src/strips.py`, `out/strips.log`; two and a half hours of eight processes at low priority) and what
   it gave: `src/show.py` -> `out/show.out`.
6. **Beside the measured stretch**: `src/compare.py` -> `out/compare.out` and the picture. Shapes as shares of the
   whole, so that no scale is fitted; sizes apart.
7. **One check with every order of scattering**, added after the run because the direct sums stop at two
   scatterings and so cannot carry what a thin cloud over the meter scatters forward: `src/overmc.py`,
   `out/overmc.out` (the Monte Carlo of item 2, 16 million photons a case, the same photons with and without the
   cloud).

How the six expectations of `settings.md` came out:
1. A stretch from +1 to about the Sun's depth + 3, nothing behind or beyond: yes (far ends 6.05, 7.70, 9.10, 10.80
   for the Sun 3.5, 5.0, 6.5, 8.2 down; the meters: 6.15, 7.90, 9.95, 10.95).
2. The far end moves about a degree for a degree: yes (0.89 by the settings' own rule; 1.00 by the sealed test's
   step, the meters 1.06). The far end's distance beyond the terminator follows from the cloud top's height
   (11 km as set; 8 km would end it about half a degree sooner, 14 km half a degree later).
3. The far strips work mostly through light scattered once, the strips at +1 and +2 through light scattered twice at
   the deeper Suns: the second half yes; the first half only with the Sun 3.5 and 5 down (at 6.5 the far strips work
   about equally through both, at 8.2 mostly through light scattered twice).
4. Blue's share of red's dimming under 0.2 at the terminator and larger at +1 and +2: under 0.2, yes (0.08 to 0.11);
   larger at +1, yes (0.13 to 0.45); at +2 only with the Sun 6.5 and 8.2 down.
5. A thin cloud over the meter brightens the twilight, more so the deeper the Sun: not in the direct sums (fainter by
   6 to 20 in 100); with every order of scattering, brighter by 8.7 in 100 (+- 0.5) in red light with the Sun 3.5
   down, 12 (+- 5) at 6.5, and too noisy to tell at 8.2 or in blue. "More so the deeper": not shown.
6. (What would count against: the near strips doing nothing at the deeper Suns.) They do the most there.

Not reproduced: the size (a model strip takes about three times what a measured arc does; the model's cloud is
solid and three degrees wide, and its strips overlap); the small brightening for cloud on the side away from the
Sun (the model gives nothing there).
