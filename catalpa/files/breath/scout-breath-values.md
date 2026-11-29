# Measured values: twilight brightness in sky-meter or photometer data against ozone

Kept apart from `scout-breath.md` on purpose. That file says only that these values exist. Open this one when a measured number may be seen.

Everything here was read by me in the source named, unless marked. Theory and model numbers are not here; they are in section B2 of the other file.

## 1. The one direct test found

**M. F. Aboushelib and A. B. Morcos, "Influence of light pollution and atmospheric conditions on twilight sky brightness at the Kottamia Astronomical Observatory", Scientific Reports 16, 38329 (published 17 November 2026), `https://www.nature.com/articles/s41598-026-74791-y`.** Saved: `src/papers/kottamia2026_scirep_s41598-026-74791-y.html`, `kottamia2026_scirep_flow.txt` (the passage is line 132 of the text file), tables in `kottamia2026_table1.*`, `kottamia2026_table2.*`.

What was correlated: the monthly mean zenith sky brightness (magnitudes, one SQM-LU-DL-V, November 2021 to January 2023, so fifteen monthly points) against the monthly mean of each of three quantities over the site: aerosol optical depth at 0.55 micron (MODIS/Terra), precipitable water vapour (MODIS/Terra) and total ozone column (AIRS on Aqua, daytime, 1 degree), "as a function of solar elevation". Their sentence, in full:

> "To quantify these relationships, we computed the Pearson correlation coefficients between the monthly average ZSB and the obtained atmospheric parameters as a function of solar elevation. AOD showed a significant negative correlation with ZSB ( r = -0.52 to -0.77, p < 0.05) at solar elevations between − 6° and − 15°, peaking near − 12°, which corresponds to the nautical-astronomical twilight transition. The negative sign indicates that higher AOD corresponds to brighter skies (lower mag SQM /arcsec 2 values). The correlation was not significant at solar elevations above − 5°, where direct sunlight dominates, or below − 16°, where the sky brightness approaches stability. In contrast, neither PWV ( r = -0.23, p = 0.41) nor OTC ( r = -0.08, p = 0.78) showed a significant correlation at any solar elevation."

So, for ozone: **r = -0.08, p = 0.78**, stated as holding "at any solar elevation" (one coefficient is printed; the paper does not say at which elevation it was taken, nor give a slope in magnitudes per Dobson unit). The sign convention is theirs: negative r means more of the quantity goes with a brighter sky.

Their Table 2 is in words only: aerosol "Strong increase through scattering", "High"; water vapour "Moderate influence", "Moderate"; ozone "Weak influence on SQM measurements", "Low".

Other measured numbers in the same paper, not about ozone: the mean change of zenith brightness "from astronomical to nautical twilight was 0.65 ± 0.06 mag SQM/arcsec2, while the transitions from nautical to civil twilight and from civil twilight to sunrise or sunset were 5.44 ± 0.18 and 5.54 ± 0.14"; monthly aerosol optical depth 0.15 (January 2022) to 0.43 (May 2022). No size is printed for the month-to-month spread of brightness at a fixed solar elevation (it is in their Figs. 10 and 11, which I did not measure).

Design facts that bear on the value (all from the paper): fifteen points; monthly means, not days; no cloud screening of the months (January 2022 is kept and described as thick cloud); a monthly ozone product; one site; an SQM passband.

## 2. Sky-meter twilight readings, seasonal swing and scatter, not tied to ozone by their authors

**J. Puschnig, M. Näslund, A. Schwope, S. Wallner, "Correcting sky-quality-meter measurements for ageing effects using twilight as calibrator", MNRAS 502, 1095 (2021), arXiv:2012.04042** (earlier scout's copy, `/home/agent1/night/lit/src10/t3_puschnig2021_arxiv2012.04042_sqm_ageing_twilight.pdf`). Clear-sky twilight readings at solar zenith angles of 96 to 97 degrees, Vienna, Potsdam-Babelsberg, Stockholm, five to nine years:

> "Beside the aging trend, Figures 3–5 show strong seasonal NSB variations, in particular for Stockholm. It seems that the amplitude of the seasonal variation is a function of geographic latitude as well. A possible explanation for that may be the increase of snow coverage and snow depth with latitude, leading to stronger variations in surface albedo"

> "individual measurements obtained under clear sky may differ by a large amount, even up to 1 magSQM arcsec−2 (or a factor of 2.5) on timescales of days or weeks. This scatter is mainly caused by complex atmospheric physics (e.g. short-term changes of atmospheric composition)."

No number is printed for the seasonal amplitude; it would have to be measured off their Figures 3 to 5 (not done). Ozone enters only as a quantity checked for a long-term trend.

**J. Puschnig, S. Wallner, A. Schwope, M. Näslund, "Long-term trends of light pollution assessed from SQM measurements and an empirical atmospheric model", MNRAS 518, 4449 (2023), arXiv:2210.09177** (earlier scout's copy, `/home/agent1/night/lit/src2/arxiv_2210.09177_flow.txt`). The regression model with total column ozone among its fifteen predictors is fitted to night-sky brightness and also used on the twilight readings. I found no coefficient, importance figure or amplitude for ozone in the text; only that "tco3" is among the predictors that survived the selection for many of the 26 sites (their table of surviving features, lines 846 to 872 of the text file), and the sentence that models with ozone "reduce the residual scatter of some rural sites such as ULI, GIS, GRU" (for the night sky). Their Figure 1 shows the twilight series of two stations with the model's prediction; I did not measure it. If a measured ozone term for twilight exists in this work it is in the figures or in material I did not see.

## 3. Colour, not brightness

**R. L. Lee Jr., W. Meyer, G. Hoeppe, "Atmospheric ozone and colors of the Antarctic twilight sky", Applied Optics 50, F162 (2011).** Abstract only (DataCite record, `src/papers/openpolar_lee2011.txt`): "Our colorimetric analysis of these images shows only weak correlations between ozone concentration and twilight colors." No coefficient in the abstract; the paper was not read.

## 4. Nothing else

No other measured slope, correlation or ozone-attributed amplitude for twilight brightness in sky-meter or photometer data turned up in the searches listed in section B1 of the other file.

---

Written 2026-11-29 17:36:02 UTC (shell clock).
