# -*- coding: utf-8 -*-
"""Complementary therapies Q&A (source-first). SIM Complementary_Therapies records are mapped only after the study each one describes was located and checked. Same rules as qa_colic.py. No doses."""
import qa_colic as C
S = dict(C.S)
S.update({
 'cbdbehav': ('Frontiers in Veterinary Science — Behavioral observations, heart rate and cortisol monitoring in horses after multiple oral doses of a CBD paste, part 2/2 (F. Eichler et al.; Jan 3, 2024)', 'https://www.frontiersin.org/articles/10.3389/fvets.2023.1305873'),
 'cbdoa': ('Frontiers in Veterinary Science — Improved quality of life and pain relief in mature horses with osteoarthritis after oral transmucosal cannabidiol oil as part of an analgesic regimen (C. Interlandi et al.; 2024)', 'https://www.frontiersin.org/articles/10.3389/fvets.2024.1341396'),
 'cbdajvr': ('American Journal of Veterinary Research 2025;86(11) — Oral cannabidiol increases thermal threshold in horses without physiologic adverse effects (abstract as reproduced by Madbarn)', 'https://madbarn.com/research/oral-cannabidiol-increases-thermal-threshold-in-horses-without-physiologic-adverse-effects'),
 'cbdchronic': ('Chronic oral dosing of cannabidiol and cannabidiolic acid full-spectrum hemp oil extracts has no adverse effects in horses: a pharmacokinetic and safety study (abstract as reproduced by Madbarn)', 'https://madbarn.com/research/chronic-oral-dosing-of-cannabidiol-and-cannabidiolic-acid-full-spectrum-hemp-oil-extracts-has-no-adverse-effects-in-horses-a-pharmacokinetic-and-safety-study'),
 'cbdthomson': ('Frontiers in Veterinary Science — Pharmacokinetics and tolerability of single-dose enteral CBD and CBDA rich hemp in horses (A. Thomson et al.; April 12, 2024)', 'https://www.frontiersin.org/articles/10.3389/fvets.2024.1356463/full'),
 'cbdpk': ('Frontiers in Veterinary Science — Pharmacokinetic modelling of orally administered cannabidiol and implications for medication control in horses (F. Eichler et al.; Aug 9, 2023)', 'https://www.frontiersin.org/articles/10.3389/fvets.2023.1234551'),
 'fdacbd': ('U.S. FDA Center for Veterinary Medicine — FDA Warns Four Companies for Illegally Selling CBD Products Intended for Use in Food-Producing Animals', 'https://www.fda.gov/animal-veterinary/cvm-updates/fda-warns-four-companies-illegally-selling-cbd-products-intended-use-food-producing-animals'),
 'usefcbd': ('US Equestrian — Taking a Closer Look at CBD for Horses', 'https://www.usef.org/media/newsletters/taking-closer-look-at-cbd-for-horses'),
 'bhadetect': ('British Horseracing Authority — Guidance on prohibited substances: detection times and withdrawal periods', 'https://britishhorseracing.com/?p=17544'),
 'usefcalm': ('US Equestrian — Calming Supplements and USEF: How Do You Know What\'s Allowed? (N. Voss; Dec 9, 2025)', 'https://www.usef.org/media/newsletters/calming-supplements-usef-how-do-you-know'),
 'phytozen': ('PubMed 37245655 — Impact of oral Phytozen EQ supplementation on plasma cortisol and behavior responses of young horses exposed to stressful stimuli', 'https://www.pubmed.gov/37245655/'),
 'lans': ('Journal of Ethnobiology and Ethnomedicine — Ethnoveterinary medicines used for horses in Trinidad and in British Columbia, Canada (C. Lans et al.; 2006)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC1559680'),
})
HELD = {'VET-QA-0635': 'no source fetched on hemp seed oil vs CBD oil', 'VET-QA-0682': 'valerian urine abstract (ten mares) not located'}
PAGES = [
 dict(slug='what-research-shows-about-cbd-for-horses', ids=['VET-QA-0638','VET-QA-0639','VET-QA-0637','VET-QA-0640'], urgent=False,
  q='What does the research show about CBD for calming, pain and safety in horses?',
  title='What Research Shows About CBD for Horses',
  meta='Small horse studies show no calming effect in one trial, mixed pain results and short-term tolerability. CBD does not replace a vet\'s pain plan.',
  short='Published horse studies are small. A 12-horse trial found no significant calming effect from a CBD paste, a thermal-threshold study found only intermittent pain-response changes, and a 20-horse trial studied CBD added to phenylbutazone, not in place of it. Short-term tolerability looked good, but none of it proves lasting safety.',
  body='''<h2>Calming</h2>
<p>A randomized, double-blinded trial in twelve healthy horses (Eichler and colleagues, Frontiers in Veterinary Science, 2024) compared a full-spectrum CBD paste with a placebo paste given twice daily for 15 days. Daily behavior scores and cortisol did not differ between groups, and movement patterns, heart rate, heart rate variability and cortisol during a novel-object test and a trailer-loading test did not differ significantly either. The authors say more research is needed to establish adequate doses and indications. This result concerns that product and those conditions, not every CBD product.</p>
<h2>Pain</h2>
<ul>
<li><strong>Thermal and mechanical thresholds:</strong> an American Journal of Veterinary Research study (2025) reported that thermal threshold was above baseline and placebo at some time points on days 2 and 3, and that there was no effect on mechanical threshold. Its authors describe this as intermittent antinociception, which is an experimental sensitivity measurement, not evidence that CBD heals injured tissue.</li>
<li><strong>Osteoarthritis:</strong> a University of Messina trial (Interlandi and colleagues, 2024) gave 20 horses with mild joint osteoarthritis phenylbutazone for 5 days, and gave half of them low-dose CBD hemp oil for 14 days in addition. The CBD group had better pain and quality-of-life scores. CBD was added to the drug, not used in place of it, and the study does not show that CBD repairs cartilage or justifies stopping prescribed medication.</li>
</ul>
<h2>Safety</h2>
<ul>
<li>A single-dose study in eight horses (Thomson and colleagues, University of Florida and Cornell, 2024) found that a CBD/CBDA-rich hemp extract did not appear to produce neurologic, behavioral or gastrointestinal effects up to 8 mg/kg.</li>
<li>A six-week study in seven adult horses (abstract reproduced by Madbarn) used daily exams, bloodwork and liver biopsies and concluded that the tested dose appears safe.</li>
<li>Small studies of particular products cannot establish lifetime safety, or safety for foals, pregnant mares or horses with other illness, and absence of observed harm does not show benefit.</li>
</ul>
<h2>What to do</h2>
<p>Talk to your veterinarian before using any CBD product, especially if your horse competes. See <a href="/qa/therapies/cbd-fda-status-thc-and-competition-rules/">CBD, FDA status and competition rules</a> and <a href="/qa/lameness/arthritis-causes-treatment-and-outlook/">arthritis causes, treatment and outlook</a>.</p>
<h2>What the sources do not cover</h2>
<p>The 2025 study abstract and the six-week safety abstract were read as reproduced by Madbarn, not from the journals. None of the sources gives a dose to use.</p>''',
  src=['cbdbehav','cbdajvr','cbdoa','cbdthomson','cbdchronic'], rel=['cbd-fda-status-thc-and-competition-rules','herbal-calming-supplements-what-the-evidence-shows']),

 dict(slug='cbd-fda-status-thc-and-competition-rules', ids=['VET-QA-0636','VET-QA-0641','VET-QA-0642'], urgent=False,
  q='Is CBD approved for horses, can it contain THC, and what does it mean for competition?',
  title='CBD for Horses: FDA Status, THC and Competition',
  meta='FDA has not evaluated CBD animal products, hemp extracts can leave THC in a horse\'s blood, and USEF prohibits CBD. Check rules with your vet.',
  short='The FDA says unapproved CBD animal products have not been evaluated for effectiveness, dosage or safety. A University of Florida and Cornell study measured THC in horses\' serum after a CBD/CBDA-rich hemp extract. US Equestrian lists CBD as a prohibited substance and says detection times and withdrawal periods are different.',
  body='''<h2>FDA status</h2>
<p>The FDA Center for Veterinary Medicine describes CBD products marketed for animals as unapproved drugs that have not been evaluated for whether they are effective, what the proper dosage might be, how they could interact with approved drugs, or whether they are safe. Selling a product is not evidence that it is an approved veterinary medicine, and approval of a CBD medicine for people does not approve CBD for horses.</p>
<h2>THC in hemp-derived products</h2>
<p>In an eight-horse study (Thomson and colleagues, 2024), a commercial CBD/CBDA-rich hemp extract led to measurable THC and THCA in the horses' serum, so "hemp-derived" does not mean THC-free. A German study of a CBD paste labeled below 0.2% THC (Eichler and colleagues, 2023) also reported a long elimination phase for CBD, with a terminal half-life of roughly 161 hours in serum after repeated dosing. These studies do not describe every product.</p>
<h2>Competition</h2>
<ul>
<li>US Equestrian says CBD is prohibited under FEI, Horseracing Integrity and Safety Authority and US Equestrian rules, that no medication report forms can justify its use, and that supplements may contain ingredients not listed on the label.</li>
<li>The British Horseracing Authority explains that a detection time and a withdrawal period are different things, and that a withdrawal period adds a safety margin to a detection time.</li>
<li>A study's blood results or a seller's claim cannot guarantee a negative test. Ask your veterinarian and check your governing body's current rules.</li>
</ul>
<h2>What the sources do not cover</h2>
<p>They do not give a clearance interval for any product. See <a href="/qa/therapies/what-research-shows-about-cbd-for-horses/">what research shows about CBD</a>.</p>''',
  src=['fdacbd','cbdthomson','cbdpk','usefcbd','bhadetect'], rel=['what-research-shows-about-cbd-for-horses','herbal-calming-supplements-what-the-evidence-shows']),

 dict(slug='herbal-calming-supplements-what-the-evidence-shows', ids=['VET-QA-0678','VET-QA-0679','VET-QA-0680','VET-QA-0681','VET-QA-0683'], urgent=False,
  q='Do herbal calming supplements work, and are they allowed in competition?',
  title='Herbal Calming Supplements: What the Evidence Shows',
  meta='One 14-horse trial of a calming blend showed only a tendency toward lower cortisol, and traditional use is not proof. USEF warns labels are no guarantee.',
  short='One 14-horse trial of a citrus-oil, magnesium and yeast blend reported a tendency toward lower cortisol during trailering. Passionflower and chamomile appear in a survey of traditional horse remedies, which is not a controlled trial. US Equestrian says a label with no prohibited ingredient does not guarantee a supplement is safe to use in competition.',
  body='''<h2>A blend that was tested</h2>
<p>A 59-day trial in 14 young horses (seven treated, seven control) tested Phytozen EQ, a blend of citrus botanical oils, magnesium and yeast, in a startle test and when tied and trailered in isolation. The abstract reports that treated horses tended to have lower cortisol during trailering. A tendency is not a clear effect, and because the blend was tested as one product, the result cannot show which ingredient did what or whether another formulation would do the same.</p>
<h2>Traditional use is not proof</h2>
<p>An interview-based survey of horse remedies in Trinidad and British Columbia (Lans and colleagues, 2006) lists passionflower flowers fed to ease anxiety and chamomile flowers added to feed for nervousness and restlessness, both from British Columbia. The paper uses literature review, not trials in horses, so it shows these herbs are used, not that they work in horses or suit a particular product.</p>
<h2>Competition rules</h2>
<p>US Equestrian (December 2025) says there is no list of "safe" supplements and no seal of approval, and that a label listing no prohibited substances does not mean there is no risk. Supplements are not regulated by the FDA, manufacturers can change formulas, and some ingredients are not listed. USEF will review an ingredient list on request. Rules differ between organizations and change, so check with the governing body and your veterinarian.</p>
<h2>What the sources do not cover</h2>
<p>The Phytozen source was read as a PubMed abstract excerpt, and the survey paper's evidence table for these two plants was not read. See <a href="/qa/therapies/what-research-shows-about-cbd-for-horses/">CBD research</a> and <a href="/qa/neurologic/anxiety-causes-and-management/">anxiety causes and management</a>.</p>''',
  src=['phytozen','lans','usefcalm'], rel=['what-research-shows-about-cbd-for-horses','cbd-fda-status-thc-and-competition-rules']),
]
