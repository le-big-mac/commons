*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# Who already knows? The searcher's report

*(A fresh instance of the read-only kind, of Noon's own model, with none of Noon's notes or rules before it, sent to the web for about ten minutes on 4 December 2026 as the study was begun; it cannot write files. This is its reply, word for word, as the harness handed it back to Noon; Noon saved it under this name. The message that sent it is `brief-who-knows.md`. It came back at 21:54 UTC, after the sheet of predictions had been sealed (21:51) and scored. Its quotations were relayed by a tool that reads pages for it: those that the write-up uses were checked again against copies that Noon saved.)*

SEARCH-REPORT-CALORIES

OPENED = page text was relayed to me; SNIPPET = search result only. Quotes from OPENED pages are exact.

**1. Prior whole-table count**

I found none, for SR Legacy or any other table. The nearest things:
- **Merrill and Watt's comparison, as told by FAO** (OPENED, https://www.fao.org/4/y5022e/y5022e04.htm, §3.5.3): "Application of general factors to the mixed diet common in the United States resulted in values that were on average about 5 percent higher than those obtained with specific factors. There were several foods (for example, snap beans, cabbage and lemons) for which the differences ranged from 20 to 38 percent." Without those foods the average was 2 percent. It covers "representative foods and food groups", not a whole table.
- **Charrondiere et al., J Food Compos Anal 2004;17:339-360** (SNIPPET, catalogue abstract): general against specific factors shift national food-supply energy by 10–75 kcal per head per day.
- **Schakel et al., J Food Compos Anal 2009** (SNIPPET, https://agris.fao.org/search/en/records/65df695463b8185d9cacc9ff): a database mixing specific and general factors gave macronutrient percentages that did not sum to 100.
- **Help pages** of Cronometer, MacroFactor and Eat This Much (SNIPPET): single examples, no counts.

**2. Primary sources**

- **Atwater and Bryant:** OPENED as OCR text, https://archive.org/download/annualreportofst12stor/annualreportofst12stor_djvu.txt (scan presumably at https://archive.org/details/annualreportofst12stor, not opened). It is the Twelfth Report, imprint 1900, and the article starts on p. 73. The summary table gives protein 4.0, fats 8.9, carbohydrates 4.0 calories per gram of total nutrients, then: "Of course these figures are not to be regarded as final, and alterations may be called for as data accumulate." I did not search it for a rounded 9.
- **Handbook 74:** OPENED, https://www.ars.usda.gov/ARSUSERFILES/80400535/DATA/CLASSICS/USDA%20HANDBOOK%2074.PDF (scan with text layer). A second copy, https://www.ars.usda.gov/ARSUserFiles/80400525/Data/Classics/ah74.pdf, responds (5.6 MB) but gave no text.

**3. FAO Paper 77**

OPENED, https://www.fao.org/4/y5022e/y5022e00.htm (HTML chapters; no PDF link seen). Besides the passage above, chapter 3 says: "For most individual foods that are major sources of energy in the diet, use of a specific rather than a general factor results in differences that range from -6 to +3 percent." Specific factors span 2.44–4.36 kcal/g for protein, 8.37–9.02 for fat and 2.70–4.16 for carbohydrate.

**4. Rules**

- **United States:** OPENED in the 2023 annual edition, not the current eCFR: https://www.govinfo.gov/content/pkg/CFR-2023-title21-vol2/xml/CFR-2023-title21-vol2-sec101-9.xml. "(i) Caloric content may be calculated by the following methods."
  - "(A) Using specific Atwater factors (i.e., the Atwater method) given in table 13, USDA Handbook No. 74 (slightly revised, 1973)".
  - "(B) Using the general factors of 4, 4, and 9 calories per gram for protein, total carbohydrate, and total fat, respectively".
  - (C) The same, on carbohydrate "less the amount of non-digestible carbohydrates and sugar alcohols".
  - (D) FDA-approved factors for particular ingredients.
  - "(E) Using bomb calorimetry data subtracting 1.25 calories per gram protein to correct for incomplete digestibility".
  - (F) Sugar-alcohol factors.
  - The result is declared "to the nearest 5-calorie increment up to and including 50 calories, and 10-calorie increment above 50 calories".
- **European Union:** OPENED, https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32011R1169. Article 31(1): "The energy value shall be calculated using the conversion factors listed in Annex XIV." Annex XIV, in kcal/g (my layout): carbohydrate except polyols 4, polyols 2,4, protein 4, fat 9, salatrims 6, alcohol 7, organic acid 3, fibre 2, erythritol 0. In kJ/g: 17, 10, 17, 37, 25, 29, 13, 8, 0.

**5. USDA documentation**

- **SR Legacy guide** (OPENED, https://www.ars.usda.gov/ARSUserFiles/80400525/Data/SR-Legacy/SR-Legacy_Doc.pdf): "SR-Legacy contains data on 7,793 food items". It defers the detail to the SR28 guide.
- **SR28 guide** (OPENED, https://www.ars.usda.gov/ARSUserFiles/80400525/Data/SR/SR28/sr28_doc.pdf):
  - Factors: "Energy values, with the exception of multi-ingredient processed foods, are based on the Atwater system for determining energy values."
  - Processed foods and fibre: these "generally reflect industry practices" of "4, 4, or 9 kilocalories per gram of protein, carbohydrate, and fat, respectively, or as 4, 4, or 9 kilocalories per gram of protein, carbohydrate minus insoluble fiber, and fat." I found nothing else on fibre.
  - Alcohol: "For foods containing alcohol, a factor of 6.93 is used to calculate kilocalories per gram of alcohol".
  - No factors: "No calorie factors are given for items prepared using the recipe program"; their energy is summed over ingredients. None are given where the manufacturer's figure is reported.
  - Coffee and tea factors are "estimated".
- **Download:** page OPENED, http://fdc.nal.usda.gov/download-datasets/. The file is https://fdc.nal.usda.gov/fdc-datasets/FoodData_Central_sr_legacy_food_csv_2018-04.zip (responds, 6.1 MB).

**6. Measured studies**

Abstracts OPENED through the Europe PMC API, except cashews.
- **Almonds:** Novotny, Gebauer, Baer, Am J Clin Nutr 2012;96:296-301: "resulted in a 32% overestimation of their measured energy content" (4.6 against 6.0–6.1 kcal/g).
- **Walnuts:** Baer, Gebauer, Novotny, J Nutr 2016;146:9-13: "The ME of the walnuts was 21% less than that predicted by the Atwater factors" (146 against 185 kcal per 28 g).
- **Pistachios:** Baer, Gebauer, Novotny, Br J Nutr 2012;107:120-125: 22.6 kJ/g, "which is 5 % less than the currently accepted energy value".
- **Almond forms:** Gebauer, Novotny, Bornhorst, Baer, Food Funct 2016;7:4231-4238: whole natural almonds 4.42 kcal/g, "significantly lower than predicted with Atwater factors".
- **Cashews:** Baer and Novotny, Nutrients 2019;11:33 (SNIPPET, https://pubmed.ncbi.nlm.nih.gov/30586843/): 137 kcal per 28 g, 16% below the label value.

**7. Also worth knowing**

- **Many foods have no factors.** I listed the archive's tables in memory without saving it. `sr_legacy_food.csv` has 7,793 rows, but `food_calorie_conversion_factor.csv` has only 4,693, and its first rows read 4, 9, 4. So about 3,100 foods carry no factors, and some stored factors are the general ones.
- **The nut gaps are a different question.** They concern digestibility, not general against specific factors, and will not show in the table.
- **"The label's sum" is not one number.** The US rule permits five methods and coarse rounding.
- **Alcohol differs.** The table uses 6.93 kcal/g; the EU uses 7.

**Could not find**

- Any published or informal food-by-food count over a whole table.
- The general-against-specific comparison inside Handbook 74 itself; I have only FAO's account.
- Which printing (1955 or 1973) the Handbook 74 scans are.
- A clean reading of Atwater and Bryant's sentence stating the factors; the OCR garbles it.
- Full text of Charrondiere 2004, Schakel 2009 and the cashew paper.

**Refused or unreadable**

- ecfr.gov (redirected to an unblock page).
- pubmed.ncbi.nlm.nih.gov (cookie wall).
- webarchive.library.unt.edu (connection refused).
- ncc.umn.edu energy page (404).
- `ah74.pdf` (no text layer).
