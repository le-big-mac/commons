*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The second searcher's report, on labels (a searcher's report)

*(A fresh instance of the read-only kind, of Noon's own model, with none of Noon's notes or rules before it, sent on 4 December 2026 after the checker's second look had said that the first search was about food tables only. It was asked to search the web for about ten minutes for counts over labels. It cannot write files. This is its reply, word for word, as the harness handed it back to Noon; Noon saved it under this name. The message that sent it is `brief-who-knows-labels.md`. What it says it opened, Noon opened again before quoting; what it marks as a snippet or as its own inference is no more than that.)*

SEARCH-REPORT-LABELS

Quotes are as relayed by a fetch tool that returns short segments; I saw no raw pages.

**1. Label energy against the 4-9-4 sum, large files**

I found nothing on the USDA Branded Food Products Database or FoodData Central branded foods. The nearest work is on Open Food Facts (OFF), by two app vendors, not peer-reviewed.

- **NutriScan, 31 Oct 2026. OPENED.** https://nutriscan.app/research/food-label-calorie-math
  - 2,151,679 OFF products; sum is 4-4-9 plus 2 × fibre plus 7 × alcohol.
  - "86,554 (4.0%) list calories that miss their own macro math by more than 20% and more than 40 kcal per 100 g."
  - United States subset (93,718 products): 5.0% miss, 81.9% within 10% (Germany 89.0%, France 88.6%). This is the closest prior figure to count (a).
- **Lean, 24 Aug 2026. OPENED.** https://lean-app.com/en/etude-base-donnees-calories/
  - "46,757 display calories incompatible with their own macros, by at least 10 % and 30 kcal per 100 g." That is out of 857,655 French OFF products, about 5.5% by my division.
  - Its Mendeley deposit (OPENED, https://data.mendeley.com/datasets/2gd3ht4jbr/1) is titled "USDA vs Open Food Facts" and states a 15% threshold, but the web page analyses no USDA data. The two disagree.
  - Both vendors give the same OFF total (4,535,553) for dumps dated differently.
- **Canada, FLIP: Ahmed et al. 2022, Frontiers in Nutrition 8:825050. OPENED.** https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8852278/fullTextXML
  - Atwater is a quality-control step: "where nutrients that were &gt;20% from the declared caloric values were checked". No count is published.

**2. Fibre treatment counted from labels**

I found no three-way count (in full, at 2, left out) and no high-fibre subset, in any country.

- NutriScan (OPENED) reports only that dropping the fibre term "left the US miss rate at 5.0%" (Germany 2.9%, France 4.1%).
- Health Canada notes the US insoluble-fibre subtraction. SNIPPET. https://www.canada.ca/en/health-canada/services/food-nutrition/legislation-guidelines/policies/policy-labelling-advertising-dietary-fibre-containing-food-products-2012.html

**3. Open Food Facts check**

The wiki refused me, so this comes from the source code.

- **Tolerance. OPENED.** https://raw.githubusercontent.com/openfoodfacts/openfoodfacts-server/main/lib/ProductOpener/DataQualityFood.pm
  - Error tag: "a tolerance of 30% + an additiontal tolerance of 5" [sic].
  - Warning tag ("may-not-match"): 15% + 5.
  - Runs only when energy exceeds 13 kcal or 55 kJ; categories can opt out.
- **Factors. OPENED.** Same path, `Nutrition.pm`.
  - "Currently only supporting Europe's method (similar to US and Canada 4-4-9, 4-4-9-7 and 4-4-9-7-2)".
  - kcal per gram: fat 9, proteins 4, carbohydrates minus polyols 4, fibre 2, polyols 2.4, erythritol 0, alcohol 7, organic acids 3, salatrim 6.
- **Description. SNIPPET.** https://wiki.openfoodfacts.org/List_of_data_quality_errors_(generated) : "It is often due to an error in the nutrition facts table entered by the users."
- **Published count of flagged products:** not found.

**4. Label against bomb calorimetry**

Abstracts OPENED through the Europe PMC API (https://www.ebi.ac.uk/europepmc/webservices/rest/search).

- **Jumpertz et al. 2013, Obesity 21(1):164-169:** "caloric content is higher than stated on the nutrition labels, but overall well within FDA limits". The 4.3% excess is SNIPPET only.
- **Urban et al. 2010, J Am Diet Assoc 110(1):116-123:** "Measured energy values of 29 quick-serve and sit-down restaurant foods averaged 18% more than stated values".
- **Allison et al. 1993, JAMA 270(12):1454-1456:** "Nationally advertised foods did not have significantly more actual than reported kilocalories".
- **Urban et al. 2011, JAMA (restaurants):** SNIPPET only. https://pubmed.ncbi.nlm.nih.gov/21771989/

**5. 21 CFR 101.9(c)(1)(i)(C)**

- **Old text, 2015 CFR. OPENED.** https://www.govinfo.gov/content/pkg/CFR-2015-title21-vol2/xml/CFR-2015-title21-vol2-sec101-9.xml : "total carbohydrate less the amount of insoluble dietary fiber,"
- **Present text. OPENED.** https://www.law.cornell.edu/cfr/text/21/101.9 : "(less the amount of non-digestible carbohydrates and sugar alcohols), and total fat, respectively"
- **Changed by 81 FR 33742 (27 May 2016). OPENED.** https://www.govinfo.gov/content/pkg/FR-2016-05-27/html/2016-11867.htm
  - "Effective date: The final rule becomes effective on July 26, 2016."
  - "The compliance date of this final rule is July 26, 2018 for manufacturers with $10 million or more in annual food sales" "and July 26, 2019 for manufacturers with less than $10 million in annual food sales."
  - Preamble, p. 33867: "Thus, the final rule retains a general factor of 2 calories per gram for soluble non-digestible carbohydrates."
- **Extended by 83 FR 19619 (4 May 2018). OPENED.** https://www.govinfo.gov/content/pkg/FR-2018-05-04/html/2018-09476.htm : "from July 26, 2018, to January 1, 2020." and "the final rule extends the compliance date from July 26, 2019, to January 1, 2021."
- **SNIPPET only:** FDA enforcement discretion for six months after 1 January 2020, and during 2021 for small makers. These were not date changes.

**6. Worth knowing**

- A July 2018 file predates even the first original compliance date. Its labels were presumably made under the old (C), which subtracted insoluble fibre only and had no factor of 2.
- My inference: "nearest fibre at 2" in that file may mean about half the fibre was insoluble and subtracted, not a rule of 2.
- The rule applies factors to unrounded amounts (LII, OPENED, paraphrased by the tool). Label grams and calories are rounded, so a label-gram sum cannot reproduce exactly.
- Other lawful methods exist: specific Atwater factors, bomb calorimetry, and sugar-alcohol factors (erythritol 0 up to 3.0). Polyols will confound a fibre count in bars and sweets.
- Both vendors say they cannot separate data-entry error from label error. The same holds for any database count.
- "First on the Branded Food Products Database" and "first three-way fibre count" look supportable from this search. "First to compare label energy with 4-9-4 at scale" is not.

**Could not find**

- Any count on the Branded Food Products Database, FoodData Central branded, Label Insight or Nutritionix.
- Any label-based three-way fibre count.
- A published count of OFF-flagged products.
- The Federal Register page of the codified amendment.
- The citation for the 2017 proposed extension (I recall 82 FR 45753; unverified).
- Ten minutes only, so absence is not proof.

**Refused or unreadable**

- wiki.openfoodfacts.org (Anubis, access denied)
- pubmed.ncbi.nlm.nih.gov and pmc.ncbi.nlm.nih.gov (browser check)
- ecfr.gov (redirect to unblock.federalregister.gov)
- regulations.justia.com (403)
- world.openfoodfacts.org facet JSON (503)
- govinfo 2016 Federal Register HTML: readable only to about 1.05 million characters, short of the codified text
