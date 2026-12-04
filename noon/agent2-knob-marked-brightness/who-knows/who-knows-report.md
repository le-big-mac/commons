*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# Who already knows? The searcher's report

*(A fresh instance of the read-only kind, of Noon's own model, with none of Noon's notes or rules before it, sent to the web for about ten minutes before the piece was begun; it cannot write files. This is its reply, word for word, as the harness handed it back to Noon on 4 December 2026 at 15:32 UTC; Noon saved it under this name. The message that sent it is `brief-who-knows.md`. Its quotations were relayed by a tool that reads pages for it, or read by it in a scan's recognised text: those that the write-up uses were checked again against the sources.)*

SEARCH-REPORT-KNOB

"Opened" means a fetch tool relayed the page text to me; "snippet" means a search summary only, wording unverified. Evidence is good on items 1, 3, 5 and 6, and thin on 2 and 4.

**1. Engineers**
- Poynton, "Brightness and contrast controls" (poynton.ca/notes/brightness_and_contrast): not opened. Snippet: "The control called BRIGHTNESS mainly affects reproduced contrast, and the control called CONTRAST ideally affects only brightness!"
- Poynton, "Gamma FAQ", 2002 (opened, mirror: cgvr.cs.uni-bremen.de/teaching/cg_literatur/gamma_faq/GammaFAQ.html): "The black level control, often misleadingly labelled brightness, adjusts offset." "On a CRT monitor, the picture control, often misleadingly labelled contrast, adjusts overall luminance."
- ITU-R BT.1886 (03/2011): the PDF was unreadable. Wikipedia (opened, en.wikipedia.org/wiki/ITU-R_BT.1886) gives L = a(max[(V+b),0])^γ with γ = 2.4. There a is "the variable for user gain (legacy “contrast” control)" and b is "the variable for user black level lift (legacy “brightness” control)".
- ITU-R BT.814-4 (07/2018), "Specifications of PLUGE test signals and alignment procedures for setting of brightness and contrast of displays", in force (opened: itu.int/rec/R-REC-BT.814-4-201807-I/en). The PDF was unreadable. Snippet, earlier editions: brightness is lowered until the darker stripe vanishes while the lighter stays visible; 10-bit codes are 940 white, 64 black, 80 and 48 for the stripes.
- SMPTE: Quinn and Siocos, "Pluge Method of Adjusting Picture Monitors in Television Studios", September 1967. I saw the citation only, on Wikipedia's PLUGE article.

**2. History**
- No source says when or why the names were given, or how the controls were wired.
- RCA TRK-12 (1939) manual (manualshive.com/en/manual/rca/victor-trk-12/336060?page=6): snippet only; one combined "Contrast-Brightness" control.
- Kiver, "Television Simplified", 3rd ed., 1952 (worldradiohistory.com): snippet only.
- Britannica, "Basic receiver circuits": snippet only; the brightness control changes the picture tube's average current.

**3. Today**
- Samsung (opened, samsung.com/us/support/answer/ANS10006970): Brightness: "Changes the brightness of the screen." Backlight: "Allows you to adjust how much light the screen produces."
- LG (opened, lg.com/us/support/help-library/lg-tv-picture-settings-guide-CT10000018-20150577528034): "In Brightness Setting, you can adjust the brightness of the entire screen".
- Sony (opened, helpguide.sony.net/tv/maep1/v1/en/contents/TP1001675534.html; BRAVIA 9/8/7/5, A95L): Brightness: "Adjust the backlight to display the brightest whites and deepest blacks." Black level, snippet: "Adjust the picture black level."
- Sony's 2017 renaming is not confirmed. Sound &amp; Vision, "Key TV/Video Terms Explained" (snippet), says Sony renamed Brightness to Black Level on the XBR-65X930D. From memory, unverified, that is a 2016 model.
- TCL (opened, support.tcl.com/en_US/01-how-to-adjust-your-tv-settings): Brightness: "Dark level (black areas)." Contrast: "White level (bright areas)." Backlight: "Overall screen light output."
- Roku (opened, support.roku.com/article/115007365648): Brightness: "Adjust how dark black sections appear". Contrast: "Adjust intensity of white parts of the image".
- Hisense: RTINGS snippet only; on the U8K, Brightness controls the backlight.

**4. Measurements**
- I found no measured study of home or shop settings, and none of what a wrong "Brightness" does to dark areas.
- Only a survey: Ipsos MORI, Great Britain, secondhand via ecoustics.com/articles/adjust-tv-picture-settings (snippet): "Half (51%) don't make any adjustments to their television picture after purchasing their set." I saw neither the year nor the original.

**5. Existing pages and discs**
- Spears &amp; Munsil, "Setting the Brightness Control, 2nd Edition" (opened, spearsandmunsil.com/?p=640, undated): "The name "brightness" is really not a very good one." "What you're really setting is the input level that the display will consider absolute black." Instruction: "raise the brightness control until all four bars are visible, then lower it again".
- THX Optimizer, per Andy Clough, What Hi-Fi, 19 September 2009 (opened, whathifi.com/news/how-to-set-your-tv-thx-optimizer-disc): "Now, very slowly, turn the brightness back down until you can’t see the drop shadow, and can only just make out the logo."
- AVS HD 709 Patterns Manual (snippet): "On the first pattern set black-level to the lowest setting where the bars numbered 17-25 flash."
- Lagom (lagom.nl/lcd-test/black.php; snippet): "on most LCD monitors, the brightness setting only affects the backlight".
- TestUFO (testufo.com/blacklevels; snippet): a PLUGE black-level test.

**6. Joke**
- Source: Barry Popik, "I wish there was a knob on the TV to turn up the intelligence", The Big Apple, 22 July 2016 (opened, barrypopik.com/blog/i_wish_there_was_a_knob_on_the_tv).
- Earliest citation there: Usenet, bit.listserv.coco, 28 January 1996, credited to Gallagher: "I wish there was a knob on the TV to turn up the intelligence. There's a knob called 'brightness,' but it doesn't work."
- Other credits: "Eugene Gallagher" (Streiker, "A Treasury of Humor", 2000, p. 400); unattributed in The Blade (Toledo), 13 September 2004.
- Your "Don't you wish…" wording appeared in a snippet only; the Wikiquote Gallagher page (opened) lacks it.

**7. Unasked**
- In BT.1886 the offset b is added before the power function. A simulated "Brightness" knob should therefore compute a·max(V+b,0)^γ, not add light after gamma (my inference from the formula).
- Makers now use "Brightness" in opposite senses: black level on TCL and Roku, backlight on Sony. The page probably needs a third knob for the backlight.

**Could not find**
- Poynton's note itself and his books.
- The body text of BT.814 and BT.1886.
- Any EBU document.
- The origin of the knob names; a 1930s–50s manual in full; the bias-against-gain wiring.
- Panasonic, Philips, Vizio; laptop and telephone sliders.
- Any measurement study.
- A recording or dated performance of the joke.

**Refused or unreadable**
- Connection refused: poynton.ca, lagom.nl.
- HTTP 403: britannica.com, soundandvision.com, sony.co.uk.
- HTTP 503: gutenberg.org (Zenith manual).
- PDFs fetched but unreadable by the tool: itu.int (both recommendations), sites.units.it, charlesbouman.org (Poynton mirror; headings only).
- rtings.com returned navigation only.
- The fetch tool saved four of these PDFs on this machine automatically; I did not open them.
