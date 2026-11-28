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

S.update({
 'eswtbostrom': ('Animals 2022;12(22):3124 — Systematic Review of Complementary and Alternative Veterinary Medicine in Sport and Companion Animals: Extracorporeal Shockwave Therapy (A. Boström, A. Bergh, H. Hyytiäinen, K. Asplund; Nov 12, 2022)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9686741'),
 'eswtaaep': ('AAEP — Position Statement on the Use of Extracorporeal Shockwave Therapy (ESWT)', 'https://aaep.org/resource/position-statement-on-the-use-of-extracorporeal-shockwave-therapy-eswt/'),
 'eswtmcclure': ('AAEP — Extracorporeal Shock Wave Therapy in Horses: What We Know (S. McClure, DVM, PhD, DACVS, DACVSMR)', 'https://old.aaep.org/horsehealth/extracorporeal-shock-wave-therapy-horses-what-we-know'),
 'eswtfrisbie': ('American Journal of Veterinary Research 2009;70(4):449-454 — Effect of ESWT on experimentally induced osteoarthritis in middle carpal joints of horses (D. Frisbie, C. Kawcak, C. McIlwraith)', 'https://pubmed.ncbi.nlm.nih.gov/19335099/'),
 'eswtfrisbiehorse': ('The Horse — Shock Wave a Valid Treatment for Osteoarthritis, Study Finds', 'https://thehorse.com/?p=52799'),
 'eswtlischer': ('Schweizer Archiv für Tierheilkunde 2006;148(10):561-568 — Treatment of chronic proximal suspensory desmitis in horses using focused electrohydraulic shockwave therapy (C. Lischer et al.)', 'https://pubmed.ncbi.nlm.nih.gov/17076464/'),
 'eswtnavic': ('Veterinary Surgery 2005;34(6):554-558 — Investigation of the immediate analgesic effects of ESWT for navicular disease in horses (abstract as reproduced by Madbarn)', 'https://madbarn.com/research/investigation-of-the-immediate-analgesic-effects-of-extracorporeal-shock-wave-therapy-for-treatment-of-navicular-disease-in-horses'),
 'eswtback': ('Equine Veterinary Journal 2020;52(2):250-257 — ESWT raises mechanical nociceptive threshold in horses with thoracolumbar pain (L. Trager et al.)', 'https://pubmed.ncbi.nlm.nih.gov/31393628'),
 'eswtwound': ('Journal of the American Veterinary Medical Association 2009;234(9):1154-1161 — Effects of ESWT on wounds of the distal portion of the limbs in horses (D. Morgan et al.)', 'https://www.pubmed.gov/19405886/'),
 'eswtwound2': ('American Journal of Veterinary Research 2010 — Effects of unfocused ESWT on healing of wounds of the distal forelimb in horses (A. Silveira et al.)', 'https://read.qxmd.com/read/20113232/effects-of-unfocused-extracorporeal-shock-wave-therapy-on-healing-of-wounds-of-the-distal-portion-of-the-forelimb-in-horses'),
 'eswtbosch': ('Equine Veterinary Journal 2009;41(4):335-341 — Effect of focused ESWT on collagen matrix and gene expression in normal tendons and ligaments (G. Bosch et al.)', 'https://repub.eur.nl/pub/17619'),
 'eswtproc': ('AAEP / Equine Veterinary Education, May 2019 — review of ESWT in horses (rules and tendon findings)', 'https://pubs.aaep.org/0A4370h/EVEMay2019/html/73.html'),
})
PAGES.extend([
 dict(slug='how-shockwave-therapy-works-and-what-evidence-shows', ids=['VET-QA-0759','VET-QA-0760','VET-QA-0762','VET-QA-0772','VET-QA-0774'], urgent=False,
  q='What is shockwave therapy for horses, how strong is the evidence, and who should perform it?',
  title='Shockwave Therapy for Horses: What It Is and the Evidence',
  meta='Shockwave uses acoustic pressure waves, not electricity. A 2022 review found the evidence limited. The AAEP says licensed vets should treat.',
  short='Extracorporeal shockwave therapy sends acoustic pressure waves into tissue; it is not an electric shock. A 2022 systematic review found the evidence for horses limited, with promising results for some ligament problems, osteoarthritis and short-term pain relief. The AAEP says it is generally considered safe when given by licensed veterinarians.',
  body='''<h2>What it is</h2>
<p>The AAEP describes shockwave therapy as a non-invasive treatment that uses acoustic waves to deliver mechanical energy to musculoskeletal tissue. Dr. Scott McClure (AAEP) explains that a shock wave is an acoustic pressure wave, and that true extracorporeal shock waves differ from radial pressure waves, which are created by a pneumatically driven device striking a surface. A result obtained with one type does not establish the same result for the other.</p>
<h2>How strong is the evidence?</h2>
<p>A 2022 systematic review (Boström and colleagues, <em>Animals</em>) found 27 relevant horse articles. It concluded that the evidence for clinical effects in horses, dogs and cats is limited: studies were few, most were small, many had methodological problems, and favorable results were often not replicated independently. Some results for short-term pain relief, ligament problems and osteoarthritis appear promising and deserve higher-quality studies. The AAEP position statement says shockwave has demonstrated efficacy for certain chronic soft tissue conditions such as suspensory ligament desmitis, tendonitis and osteoarthritis.</p>
<h2>How many sessions?</h2>
<p>The review found that treatment typically involved one to three sessions at one- to three-week intervals. No single course is established for every condition, so a protocol from one study is not a prescription for another injury or device.</p>
<h2>Who should perform it</h2>
<p>The AAEP says shockwave is generally considered safe when administered by licensed veterinarians. Ask your veterinarian which conditions and device suit your horse.</p>
<h2>What the sources do not cover</h2>
<p>They do not give costs, sedation practices or energy settings for a specific injury. See <a href="/qa/therapies/shockwave-results-for-specific-conditions-in-horses/">results for specific conditions</a> and <a href="/qa/therapies/shockwave-safety-contraindications-and-masking-pain/">safety and masking pain</a>.</p>''',
  src=['eswtaaep','eswtmcclure','eswtbostrom'], rel=['shockwave-results-for-specific-conditions-in-horses','shockwave-safety-contraindications-and-masking-pain']),

 dict(slug='shockwave-results-for-specific-conditions-in-horses', ids=['VET-QA-0765','VET-QA-0763','VET-QA-0766','VET-QA-0767','VET-QA-0768'], urgent=False,
  q='What do studies show for shockwave therapy on arthritis, suspensory injuries, navicular pain, back pain and wounds?',
  title='Shockwave Therapy for Horses: Results by Condition',
  meta='Studies show possible short-term pain relief but no proof of cartilage repair or cure. Results differ for arthritis, suspensory, navicular, back and wounds.',
  short='Study results are mixed and small. In induced carpal arthritis shockwave reduced lameness without changing the disease course. In chronic suspensory desmitis, forelimbs did better than hindlimbs. A single treatment did not change lameness in navicular disease. Back-pain thresholds rose in 12 horses without a control group, and lower-leg wound results were mixed.',
  body='''<h2>Arthritis</h2>
<p>In a controlled experiment at Colorado State University (Frisbie and colleagues, 2009), 24 horses had osteoarthritis induced in one carpal joint and received sham treatment, a comparison drug or shockwave. A report in The Horse says shockwave significantly reduced lameness but did not alter the course of the disease. The model was induced arthritis, not every naturally occurring joint problem, and the result does not support a cartilage-rebuilding or cure claim.</p>
<h2>Suspensory ligament</h2>
<p>A Swiss clinical report (Lischer and colleagues, 2006) treated 52 horses with chronic proximal suspensory desmitis, 34 in a forelimb and 22 in a hindlimb. Of the hindlimb horses, 40.9% were back in full work at six months and 18.2% at one year. The authors reported a high recurrence rate in the hindlimb. Because there was no control group, the study cannot show that shockwave caused recovery or predict an individual horse's outcome.</p>
<h2>Navicular disease</h2>
<p>A prospective study of nine horses with navicular disease (<em>Veterinary Surgery</em>, 2005) measured ground reaction forces after one shockwave treatment and concluded that a single treatment applied that way did not influence lameness. It addressed the immediate effect of one session, not a full course or another device.</p>
<h2>Back pain</h2>
<p>Trager and colleagues (<em>Equine Veterinary Journal</em>, 2020) gave 12 horses with thoracolumbar pain three treatments two weeks apart. Pressure-pain thresholds rose in 10 of the 12 horses over 56 days, but multifidus muscle size did not change. The study was non-randomized, had no control group and was small, so it does not show correction of the underlying problem or a lasting cure.</p>
<h2>Lower-leg wounds</h2>
<ul>
<li>A randomized controlled trial in six horses (Morgan and colleagues, 2009) found treated wounds healed faster on average than the 90 days for untreated wounds, but bacterial culture results did not differ.</li>
<li>A six-horse trial of unfocused shockwave (Silveira and colleagues, 2010) found no effect on wound size or epithelialization, though treated wounds had less exuberant granulation tissue.</li>
<li>Both used experimentally created wounds, so neither shows that shockwave clears infection or replaces veterinary wound care.</li>
</ul>
<h2>What the sources do not cover</h2>
<p>Several sources were read as abstracts, one through Madbarn's reproduction. See <a href="/qa/therapies/how-shockwave-therapy-works-and-what-evidence-shows/">what shockwave is and the evidence</a> and <a href="/qa/lameness/arthritis-causes-treatment-and-outlook/">arthritis causes and outlook</a>.</p>''',
  src=['eswtfrisbie','eswtfrisbiehorse','eswtlischer','eswtnavic','eswtback','eswtwound','eswtwound2'], rel=['how-shockwave-therapy-works-and-what-evidence-shows','shockwave-safety-contraindications-and-masking-pain']),

 dict(slug='shockwave-safety-contraindications-and-masking-pain', ids=['VET-QA-0764','VET-QA-0769','VET-QA-0839'], urgent=False,
  q='What are the risks and contraindications of shockwave therapy, and does a sound-looking horse mean it healed?',
  title='Shockwave Therapy Safety, Contraindications and Masked Pain',
  meta='The AAEP lists tumors, bleeding disorders, pregnancy and growth plates as contraindications and warns shockwave can mask pain. Do not rush back to work.',
  short='The AAEP lists malignant tumors in the treatment area, bleeding disorders or anticoagulant use, pregnant mares and epiphyseal growth plates as contraindications. It warns that pain masking can lead to reinjury, so looking sound is not proof of healing. A pony study found collagen disorganization after treating normal tendons, and the authors urged caution.',
  body='''<h2>Contraindications (AAEP position statement)</h2>
<ul>
<li>Malignant tumors in the treatment area.</li>
<li>Bleeding disorders or anticoagulant therapy.</li>
<li>Pregnant mares.</li>
<li>Areas over epiphyseal growth plates.</li>
</ul>
<h2>Masked pain</h2>
<p>The AAEP says an ethical concern with shockwave is the risk of masking pain, which could lead to reinjury of compromised tissue and endanger horse and rider. A horse that looks sound after treatment has not necessarily healed, and only your veterinarian can clear a return to work.</p>
<h2>Normal tissue and side effects</h2>
<ul>
<li>In six sound Shetland ponies (Bosch and colleagues, 2009), treated normal tendons and ligaments showed disorganized collagen three hours later, with remnants still visible after six weeks. The authors advised caution, and the study does not show that every treatment of an injured tendon is harmful or that treating healthy tissue prevents injury.</li>
<li>A review of the pony work reported mild swelling and pain on palpation in the treated tendon region for two to three days afterward, though none of the ponies became lame.</li>
</ul>
<h2>Competition rules</h2>
<p>The AAEP-published review notes that FEI regulations (2016) do not permit shockwave during an event or in the five days before it, and that US Equestrian guidelines had separate limits. Rules change, so confirm the current ones with your governing body.</p>
<h2>What the sources do not cover</h2>
<p>They do not describe redness, bruising, sedation practice or costs. See <a href="/qa/therapies/how-shockwave-therapy-works-and-what-evidence-shows/">what shockwave is</a>.</p>''',
  src=['eswtaaep','eswtbosch','eswtproc'], rel=['how-shockwave-therapy-works-and-what-evidence-shows','shockwave-results-for-specific-conditions-in-horses']),
])

HELD.update({
 'VET-QA-0761': 'BEMER/MagnaWave/ultrasound comparison: no source fetched yet; revisit with PEMF and ultrasound pages',
 'VET-QA-0770': 'redness/bruising as side effects not found in sources read',
 'VET-QA-0771': 'sedation practice: equine review not located',
 'VET-QA-0773': 'pulse count vs energy: no source fetched',
 'VET-QA-0775': 'HISA 30/14-day shockwave rule: HISA text not located; searches returned only state and older rules',
 'VET-QA-0838': 'provider price quotes: named-provider pages not fetched; not publishing prices',
})

S.update({
 'laserhilt': ('Animals 2020;10(8):1327 — Effects of High Intensity Laser Therapy in the Treatment of Tendon and Ligament Injuries in Performance Horses', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7459490'),
 'laserspavin': ('Journal of Equine Veterinary Science 2022 — A Case Series of 11 Horses Diagnosed with Bone Spavin Treated with High Intensity Laser Therapy (Zielińska, Śniegucka, Kiełbowicz)', 'https://pubmed.ncbi.nlm.nih.gov/36470513/'),
 'laserled': ('Equine Veterinary Journal 2021;53:143-148 — Effect of infrared and red monochromatic light on equine wound healing (Michanek et al.)', 'https://research.slu.se/en/publications/effect-of-infrared-and-red-monochromatic-light-on-equine-wound-he/'),
 'laserback': ('Journal of Equine Veterinary Science 2020;86:102891 — Effects of Low-Level Laser Therapy and Chiropractic Care on Back Pain in Quarter Horses (Donnell, Frisbie, Haussler, Manchon)', 'https://pubmed.ncbi.nlm.nih.gov/32067657/'),
 'laserclip': ('Irish Veterinary Journal 2007;60:295-299 — Depth of penetration of low level laser therapy through the equine tendon in vivo (T. Ryan, R. Smith)', 'https://pubmed.ncbi.nlm.nih.gov/21851694/'),
 'laserheat': ('Animals 2022;12(10):1253 — Photothermal Effects of High-Intensity Laser Therapy on the Superficial Digital Flexor Tendon Area in Clinically Healthy Racehorses', 'https://mdpi.com/2076-2615/12/10/1253'),
 'laserfda': ('FDA — Frequently Asked Questions About Lasers (hazard classes)', 'https://www.fda.gov/radiation-emitting-products/laser-products-and-instruments/frequently-asked-questions-about-lasers'),
})
PAGES.extend([
 dict(slug='laser-and-light-therapy-for-horses-what-studies-show', ids=['VET-QA-0709','VET-QA-0710','VET-QA-0711','VET-QA-0708','VET-QA-0712'], urgent=False,
  q='What do studies show for laser and LED light therapy in horses (tendons, arthritis, back pain, wounds)?',
  title='Laser and Light Therapy for Horses: What Studies Show',
  meta='Small studies suggest pain relief from laser for tendon, hock and back problems, but red and infrared LED did not speed wound healing in one controlled trial.',
  short='Evidence is small and condition-specific. A 26-horse randomized study found less pain and swelling with high-intensity laser for tendon and ligament injuries, but no change in lesion echogenicity. An 11-horse hock series and a 61-horse back trial were encouraging. An 8-horse wound trial of red and infrared LED found no clinically relevant benefit.',
  body='''<h2>Tendon and ligament injuries</h2>
<p>In a randomized study of 26 horses with tendinopathies, high-intensity laser therapy (HILT) was compared with no treatment. The authors reported analgesic and anti-swelling effects, visual lameness reduction and a lower ultrasound lesion percentage, but no difference in change of lesion echogenicity. Pain, swelling, imaging appearance and structural healing are different outcomes, so less pain does not show that the tendon has healed or is ready for unrestricted work.</p>
<h2>Hock arthritis (bone spavin)</h2>
<p>A case series of 11 horses with bone spavin (Zielińska and colleagues, 2022) gave each horse 10 HILT sessions over 14 days. Four horses improved by two lameness grades and four by one grade; no horse was sound on the spavin flexion test afterward. With no comparison group, the series cannot separate the treatment effect from other factors, and it does not show cartilage regrowth or a cure.</p>
<h2>Back pain</h2>
<p>A randomized trial of 61 competing Quarter Horses with thoracolumbar pain (Donnell and colleagues, 2020) compared laser, chiropractic and combined care. The report states that the low-level laser, as applied in the study, produced significant reductions in back pain, epaxial muscle hypertonicity and trunk stiffness. This supports possible benefit under those conditions, not a promise for every cause of back pain.</p>
<h2>Wounds and LED light</h2>
<p>In a randomized, blinded controlled trial (Michanek and colleagues, 2021), eight healthy horses each had a 2 cm wound on each side of the neck; one wound received pulsating red (about 637 nm) and near-infrared (about 956 nm) light and the other served as a control. The results did not indicate any clinically relevant positive effect on healing of those experimental wounds. The finding applies to that device and protocol.</p>
<h2>What the sources do not cover</h2>
<p>They do not give a return-to-work time, a dose, or evidence for other devices. Several records of this kind describe a "laser" and an "LED blanket" as interchangeable; these studies do not show that. See <a href="/qa/therapies/laser-light-therapy-safety-heat-and-device-classes/">laser safety, heat and device classes</a>.</p>''',
  src=['laserhilt','laserspavin','laserback','laserled'], rel=['laser-light-therapy-safety-heat-and-device-classes','how-shockwave-therapy-works-and-what-evidence-shows']),

 dict(slug='laser-light-therapy-safety-heat-and-device-classes', ids=['VET-QA-0718','VET-QA-0706','VET-QA-0713','VET-QA-0714'], urgent=False,
  q='Is laser therapy safe, does Class 4 mean better, and do clipping or coat affect delivery?',
  title='Laser Therapy for Horses: Safety, Heat and Laser Classes',
  meta='FDA laser classes rate hazard, not effectiveness. High-intensity laser raised skin temperature in racehorses, and clipping increased light transmission.',
  short='FDA laser classes describe hazard, not clinical results. FDA says Class 4 lasers are an immediate skin and eye hazard, including from reflected light. A racehorse study measured a significant skin-temperature rise after high-intensity laser, and an 810 nm study found clipping increased light transmission through the leg.',
  body='''<h2>Laser classes describe hazard</h2>
<p>FDA lists Class 3B lasers as an immediate skin hazard from the direct beam and an immediate eye hazard when viewed directly, and Class 4 lasers as an immediate skin and eye hazard from the direct or reflected beam that may also present a fire hazard. These are hazard classes. FDA's table does not rate them for treatment results, so a higher class does not by itself show a better outcome. Effectiveness depends on the device, the condition and how it is applied.</p>
<h2>Heating the skin</h2>
<p>A study of clinically healthy racehorses (<em>Animals</em>, 2022) measured the surface temperature over the superficial digital flexor tendon before and just after HILT and found a statistically significant increase. A warm surface does not show healing, and it shows why high-power devices need trained, careful use.</p>
<h2>Coat, clipping and light delivery</h2>
<p>In an in vivo study of 17 equine forelimbs using an 810 nm, 500 mW probe (Ryan and Smith, 2007), light reaching a sensor on the opposite side of the tendon was greater after clipping, and after clipping and cleaning with alcohol, than in the unprepared state. Alcohol without clipping did not increase transmission. Transmission was not affected by coat color, and it was associated with leg condition. The result is specific to that setup and is not a general instruction for any device.</p>
<h2>What the sources do not cover</h2>
<p>They do not specify protective eyewear, provider qualifications, session costs, or how a given LED product compares with a laser. See <a href="/qa/therapies/laser-and-light-therapy-for-horses-what-studies-show/">what studies show</a>.</p>''',
  src=['laserfda','laserheat','laserclip'], rel=['laser-and-light-therapy-for-horses-what-studies-show','how-shockwave-therapy-works-and-what-evidence-shows']),
])
HELD.update({
 'VET-QA-0702': 'PBM definition: no source fetched',
 'VET-QA-0703': 'LED blanket vs veterinary laser equivalence: no source fetched',
 'VET-QA-0704': 'red vs near-infrared: no source fetched',
 'VET-QA-0705': 'heat lamp vs PBM: no source fetched',
 'VET-QA-0707': 'cold laser safety: no source fetched',
 'VET-QA-0715': 'watts vs dose: no source fetched',
 'VET-QA-0716': 'dose-dependent PBM response: no source fetched',
 'VET-QA-0717': 'laser eyewear: no source fetched',
 'VET-QA-0719': 'FDA animal-device rules: FDA page not located',
 'VET-QA-0720': 'provider qualifications: no source fetched',
 'VET-QA-0837': 'provider price quotes: not publishing prices',
})

S.update({
 'bemerback': ('Journal of Equine Veterinary Science 2022;111:103867 — Effects of a Bio-Electromagnetic Energy Regulation Blanket on Thoracolumbar Epaxial Muscle Pain in Horses (Colorado State University)', 'https://pubmed.ncbi.nlm.nih.gov/35081474/'),
 'bemerbackaf': ('American Farriers Journal — Does the Bioenergy Blanket Help Back Pain in Horses?', 'https://www.americanfarriers.com/articles/13552-does-the-bioenergy-blanket-help-back-pain-in-horses'),
 'bemeranes': ('Animals 2024;14(24):3654 — Effect of BEMER Horse Therapy on Cardiopulmonary Function and Recovery Quality After Isoflurane Anesthesia in 100 Horses (Brandenberger et al.)', 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11672451/'),
 'bemervessel': ('Animals 2024;14(11):1538 — Infrared thermography and BEMER therapy in racing Thoroughbreds: a preliminary study (16 horses)', 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11171224/'),
 'bemertemp': ('Medycyna Weterynaryjna 2025;81(5):231-236 — Effect of BEMER physical vascular therapy on body surface temperature changes in racehorses: a pilot study', 'https://www.medycynawet.edu.pl/archives/summary/972-summary-2025/981-summary-052025/7000-summary-med-weter-81-5-231-236-2025'),
 'bemerex': ('Research in Veterinary Science 2022;144:108-114 — Effects of BEMER physical vascular therapy in horses under training (F. Dai et al.)', 'https://pubmed.ncbi.nlm.nih.gov/35114491/'),
 'pemfhock': ('The Horse — Pulsed Electromagnetic Field Therapy’s Effect on Equine Osteoarthritis (Colorado State University, six Thoroughbred mares)', 'https://thehorse.com/?p=136808'),
 'pemfhockyh': ('Your Horse — electromagnetic therapy and lame horses research', 'https://www.yourhorse.co.uk/?p=43463'),
 'pemfhoof': ('Equine Chronicle, Sept/Oct 2024 — PEMF therapy and thin soles (Matz et al., Journal of Equine Rehabilitation 2024)', 'https://equinechronicle.com/?p=284259'),
})
PAGES.extend([
 dict(slug='bemer-for-horses-what-the-studies-show', ids=['VET-QA-0624','VET-QA-0625','VET-QA-0626','VET-QA-0627','VET-QA-0630','VET-QA-0632','VET-QA-0633','VET-QA-0628','VET-QA-0629','VET-QA-0631'], urgent=False,
  q='What do published studies show about BEMER therapy in horses?',
  title='BEMER for Horses: What the Published Studies Show',
  meta='BEMER studies in horses are small. Back pain, vessel width and recovery results are limited, and one 100-horse trial found worse anesthesia recovery scores.',
  short='Published BEMER studies in horses are few and small. Eight horses with back pain improved on some measures without a control group. A 12-horse crossover trial did not confirm better exercise recovery. A 100-horse trial under anesthesia found worse recovery scores in the BEMER group.',
  body='''<h2>Studies found</h2>
<p>This page covers five equine BEMER studies: an eight-horse back pain cohort, a 12-horse exercise crossover trial, a 16-horse limb study, a 100-horse anesthesia trial and a 14-horse surface-temperature pilot.</p>
<h2>Back pain (eight horses)</h2>
<p>Colorado State University researchers treated eight working horses with back pain with a BEMER blanket for three consecutive days. The paper reports improved pressure-pain thresholds, postural stability and spinal flexibility; other measures showed no treatment effect. An American Farriers Journal summary says the authors acknowledged the lack of a control group and incomplete blinding, so the improvement cannot confidently be credited to BEMER alone.</p>
<h2>Circulation (16 horses)</h2>
<p>In a sham-controlled study of 16 Thoroughbreds wearing BEMER leg cuffs, ultrasound showed a significant increase in artery and vein diameter just after active therapy, while thermal imaging found no change in skin temperature in most areas. A 14-horse pilot (seven active, seven sham) found surface temperature was higher 15 minutes after active therapy than after sham. Vessel width and skin temperature do not by themselves show better healing or performance.</p>
<h2>Exercise recovery and relaxation (12 horses)</h2>
<p>A randomized, double-blinded, placebo-controlled crossover study of 12 warmblood horses (Dai and colleagues, 2022) found no significant effect on recovery of blood and behavior measures within one hour of moderate exercise. Horses had a lower LF/HF heart-rate-variability ratio while wearing the BEMER blanket and afterward, but the difference was not statistically significant. The authors state that substantial improvement in recovery was not confirmed.</p>
<h2>Under anesthesia (100 horses)</h2>
<p>In a randomized, investigator-blinded, placebo-controlled trial, 100 horses undergoing eye surgery under isoflurane received 15 minutes of BEMER or placebo blankets. The BEMER group had significantly higher recovery scores, which indicate worse recovery, while hemodynamic data did not differ. This applies to that anesthetic setting, not to ordinary use on a standing horse.</p>
<h2>What the sources do not cover</h2>
<p>None of these studies tests arthritis, tendon or ligament healing, or competition performance, and I did not find a BEMER study that does, so those benefits are not established here. Measurements such as vessel width, skin temperature, back flexibility or blood variables do not show faster race times, better scores or repair of an injured tendon. For regulatory status see <a href="/qa/therapies/pemf-devices-for-horses-fda-status-claims-and-practitioners/">PEMF devices: FDA status, claims and practitioners</a>. See <a href="/qa/therapies/magnawave-and-pemf-for-horses-what-studies-show/">MagnaWave and PEMF studies</a>.</p>''',
  src=['bemerback','bemerbackaf','bemervessel','bemertemp','bemerex','bemeranes'], rel=['magnawave-and-pemf-for-horses-what-studies-show','laser-and-light-therapy-for-horses-what-studies-show']),

 dict(slug='magnawave-and-pemf-for-horses-what-studies-show', ids=['VET-QA-0723','VET-QA-0722','VET-QA-0721','VET-QA-0724','VET-QA-0725','VET-QA-0726'], urgent=False,
  q='What do studies show for MagnaWave and other PEMF therapy on horse arthritis and thin soles?',
  title='MagnaWave and PEMF for Horses: What Studies Show',
  meta='Small PEMF studies show brief or no objective benefit: six arthritic mares improved at one hour by vet score only, and a hoof pilot showed no clear gain.',
  short='Two small PEMF studies are on record. In six mares with arthritis a vet reported less lameness an hour after one MagnaWave treatment, but sensor asymmetry scores did not improve. In a 10-horse hoof pilot, sole depth did not differ significantly from controls at the measured site.',
  body='''<h2>Arthritis (six mares)</h2>
<p>Colorado State University researchers gave six middle-aged Thoroughbred mares with osteoarthritis a single PEMF treatment of 30 minutes at power level two on a MagnaWave machine. A veterinarian who did not know their history gave flexion tests at one hour, one day and one week. Your Horse reports that the veterinarian saw improvement an hour after treatment, but none of the mares showed improvement in sensor-measured asymmetry scores. The authors' conclusion, as reported, is that PEMF can temporarily reduce lameness but does not appear to give long-term improvement. Six horses without a control group cannot show a lasting benefit.</p>
<h2>Thin soles (10 horses)</h2>
<p>A pilot study in <em>Journal of Equine Rehabilitation</em> (Matz and colleagues, 2024) used ten adult horses. The PEMF group was treated at 22 Hz for ten minutes three times a week for 30 days; the control group had no intervention. Equine Chronicle reports no significant differences between groups in sole depth under the apex of the proximal phalanx. A pilot of this size does not show that PEMF thickens soles.</p>
<h2>What the sources do not cover</h2>
<p>Neither study compared device settings, so neither can show a stronger setting works better. Neither tested tendon or ligament injuries, back pain, competition performance or recovery after exercise, and I did not find a MagnaWave study that did, so none of those benefits is established here. The six-mare arthritis study showed no lasting change in sensor measurements, and the hoof pilot did not measure soundness or return to work. This page makes no claims on pricing, pregnancy or colic guidance; see <a href="/qa/therapies/pemf-devices-for-horses-fda-status-claims-and-practitioners/">PEMF devices: FDA status, claims and practitioners</a>. See <a href="/qa/therapies/bemer-for-horses-what-the-studies-show/">BEMER studies</a>.</p>''',
  src=['pemfhock','pemfhockyh','pemfhoof'], rel=['bemer-for-horses-what-the-studies-show','laser-and-light-therapy-for-horses-what-studies-show']),
])
for k in ['VET-QA-0628','VET-QA-0629','VET-QA-0631','VET-QA-0634','VET-QA-0820','VET-QA-0821','VET-QA-0822','VET-QA-0823','VET-QA-0824','VET-QA-0825']:
    HELD[k]='BEMER: company/FDA/price or absence-of-evidence claim; no source fetched'
for k in ['VET-QA-0721','VET-QA-0724','VET-QA-0725','VET-QA-0726','VET-QA-0727','VET-QA-0728','VET-QA-0826','VET-QA-0827','VET-QA-0828','VET-QA-0829','VET-QA-0830','VET-QA-0831','VET-QA-0832','VET-QA-0833','VET-QA-0834']:
    HELD[k]='MagnaWave: manufacturer guidance/FDA/absence-of-evidence claim; no source fetched'
for k in ['VET-QA-0835','VET-QA-0836']: HELD[k]='MagnaWave prices/packages: not publishing'

S.update({
 'merckmanual': ('Merck Veterinary Manual — Manual Therapy in Veterinary Patients (Massage, Chiropractic Therapy), N. Robinson; reviewed Sept 2022, modified Mar 2026', 'https://www.merckvetmanual.com/management-and-nutrition/complementary-and-alternative-veterinary-medicine/manual-therapy'),
 'sr2021manip': ('Animals 2021;11(10):2787 — A Systematic Review of Musculoskeletal Mobilization and Manipulation Techniques Used in Veterinary Medicine (K. Haussler et al.)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8532674'),
 'chirolorello': ('Equine Veterinary Journal — Chiropractic effects on stride parameters and heart rate during exercise in sport horses (O. Lorello et al.; 38 hunter-jumpers)', 'https://pubmed.ncbi.nlm.nih.gov/38176911'),
 'chirohaussler': ('Haussler et al. — Efficacy of spinal manipulation and mobilisation on trunk flexibility and stiffness in horses: a randomised clinical trial (24 ridden horses)', 'https://agris.fao.org/search/ru/records/65de4df9b766d82b18fd03ee'),
 'chiroaaep': ('AAEP Proceedings 2018 — chiropractic evaluation and treatment of horses, Contraindications section', 'https://pubs.aaep.org/0A4370h/64thAnnCon2018/html/331.html'),
 'sr2022soft': ('Animals 2022;12(11):1440 — Systematic Review of CAVM in Sport and Companion Animals: Soft Tissue Mobilization (A. Bergh et al.)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9179335'),
 'massprot': ('Equine Veterinary Journal Supplement 2011 — The relationship between massage to the equine caudal hindlimb muscles and hindlimb protraction (Royal Veterinary College; 8 horses)', 'https://pubmed.ncbi.nlm.nih.gov/21059081'),
 'masscort': ('Animals 2025;15(6):789 — Effect of Massage on Stress Indicators in Recreational Horses: A Pilot Study (E. Jastrzębska et al.)', 'https://pubmed.ncbi.nlm.nih.gov/40150318/'),
})
PAGES.extend([
 dict(slug='chiropractic-for-horses-what-studies-show', ids=['VET-QA-0643','VET-QA-0645','VET-QA-0646','VET-QA-0647','VET-QA-0649'], urgent=False,
  q='What is equine chiropractic and what do studies show about back pain, flexibility and ridden work?',
  title='Chiropractic for Horses: What Studies Show',
  meta='Equine chiropractic uses a quick, small thrust at a joint. Evidence quality varies; one trial found riders felt better work but stride measures did not change.',
  short='Animal chiropractic usually means a high-velocity, low-amplitude thrust. A 2021 systematic review found large variability in the quality of evidence for pain, stiffness and muscle tightness in horses. A 24-horse trial found more passive trunk movement, and a 38-horse trial found riders perceived better work but stride measures did not change.',
  body='''<h2>What an adjustment is</h2>
<p>The Merck Veterinary Manual says terms like animal chiropractic and animal adjusting usually refer to a technique called high-velocity, low-amplitude thrusting. The 2021 systematic review defines manipulation as a non-repetitive, high-velocity, low-amplitude thrust at spinal or limb joints. Massage works on soft tissue and is a different method, so evidence for one does not carry over to the other.</p>
<h2>Strength of the evidence</h2>
<p>A 2021 systematic review (Haussler and colleagues, <em>Animals</em>) included 14 articles, 13 on horses and one on dogs, with seven cohort studies and seven randomized trials. It reported large variability in the quality of evidence for treating pain, stiffness and muscle hypertonicity in horses. Questions about indications and dosing remained open. This does not support a cure claim for back pain.</p>
<h2>Flexibility (24 ridden horses)</h2>
<p>A randomized trial from Colorado State University (Haussler and colleagues) assessed 24 actively ridden horses weekly for three weeks, with 12 treated and 12 controls. Spinal manipulation increased dorsoventral trunk displacement and applied force, which the authors read as greater passive spinal flexibility. They concluded that further research is needed on horses with objective measures of back pain, stiffness and poor performance.</p>
<h2>Ridden work (38 hunter-jumpers)</h2>
<p>In a blinded randomized crossover trial (Lorello and colleagues, <em>Equine Veterinary Journal</em>), 38 horses ridden in the hunter-jumper discipline were tested before and after chiropractic or sham treatment. Stride length, rate, symmetry and heart rate showed no significant change, but riders perceived a positive effect on the quality of the ridden work. A rider's impression and a measured stride difference are separate outcomes.</p>
<h2>What the sources do not cover</h2>
<p>They do not show correction of kissing spines, cures for colic, ulcers or fertility, how often to treat, or when to resume riding. See <a href="/qa/therapies/chiropractic-for-horses-safety-and-limits/">chiropractic safety and limits</a> and <a href="/qa/therapies/laser-and-light-therapy-for-horses-what-studies-show/">the 61-horse laser and chiropractic back trial</a>.</p>''',
  src=['merckmanual','sr2021manip','chirohaussler','chirolorello'], rel=['chiropractic-for-horses-safety-and-limits','massage-for-horses-what-studies-show']),

 dict(slug='chiropractic-for-horses-safety-and-limits', ids=['VET-QA-0644','VET-QA-0652','VET-QA-0653','VET-QA-0654'], urgent=False,
  q='Can a chiropractic adjustment injure a horse, does the spine go out of place, and when should it be avoided?',
  title='Equine Chiropractic: Risks, Limits and When to Avoid It',
  meta='Merck warns thrusts can injure weakened animals and calls out-of-place claims unsubstantiated. Avoid with fractures, infection or acute soft tissue injury.',
  short='The Merck Veterinary Manual says chiropractic thrusts are not always harmless and even milder ones can injure animals weakened by age, joint disease, low bone density or cancer. It calls claims that spinal bones move out of place unsubstantiated. AAEP proceedings advise against chiropractic with fractures, infections and neoplasia.',
  body='''<h2>Can an adjustment injure a horse?</h2>
<p>Yes. The Merck Veterinary Manual says a heavy-handed individual can seriously harm an animal, and even milder thrusts can injure animals weakened by age, joint pathology, osteopenia or neoplasia. Injuries usually arise from trauma to the spinal cord or brain involving blood vessels, discs or nervous tissue. The manual does not give a complication rate for horses.</p>
<h2>Does the spine go out of place?</h2>
<p>Merck says claims that spinal joints or other bones move out of place remain unsubstantiated. It also notes that horse vertebrae are large and surrounded by thick layers of muscle, tendon and ligament, which suggests that thrusts cannot actually reposition bones. Restricted motion is not the same as a bone being displaced.</p>
<h2>Mallets and blocks</h2>
<p>The manual describes more violent and less sophisticated methods applied to horses, which may incorporate mallets and blocks of wood. It also says limited or no data from well-designed studies support chiropractic for conditions advocates have claimed it treats.</p>
<h2>When not to use it</h2>
<p>AAEP proceedings (2018) state that chiropractic is not a cure-all and is not suggested for horses with fractures, infections, neoplasia, metabolic disorders or non-mechanical joint disorders, and is usually contraindicated in acute soft tissue injury. Horses with neurological disease need full evaluation to assess risk and benefit first. Ask your veterinarian to examine the horse before any adjustment.</p>
<h2>What the sources do not cover</h2>
<p>They do not cover practitioner credentials, state law, costs, sedation or return-to-work timing. See <a href="/qa/therapies/chiropractic-for-horses-what-studies-show/">what studies show</a>.</p>''',
  src=['merckmanual','chiroaaep'], rel=['chiropractic-for-horses-what-studies-show','massage-for-horses-what-studies-show']),

 dict(slug='massage-for-horses-what-studies-show', ids=['VET-QA-0729','VET-QA-0730','VET-QA-0731','VET-QA-0732','VET-QA-0734'], urgent=False,
  q='What is equine massage, and what does research show about movement and relaxation?',
  title='Massage for Horses: What Research Shows',
  meta='A 2022 review found equine massage research too weak for clear conclusions. Small studies saw more hindlimb reach and lower cortisol after massage.',
  short='Equine massage uses strokes, kneading, friction and percussion on soft tissue. A 2022 review found 11 massage or stretching studies, none at low risk of bias, and concluded the evidence is too weak for clear conclusions. A small crossover trial of eight horses found more hindlimb protraction after massage.',
  body='''<h2>What it is</h2>
<p>The Merck Veterinary Manual describes Swedish massage as including stroking and gliding, percussion, kneading and friction. Myofascial release is one of the soft-tissue techniques adapted from osteopathic manual medicine, in direct and indirect forms. A technique's name does not show that it removes adhesions or produces a clinical benefit.</p>
<h2>Strength of the evidence</h2>
<p>A 2022 systematic review (Bergh and colleagues) screened 1,189 publications and included 11, nine on massage and two on stretching, across cats, dogs and horses. Risk of bias was high in eight studies and moderate in three, so none was low risk. The authors concluded the documentation is not of sufficient quality to draw clear conclusions about clinical effect.</p>
<h2>Hindlimb movement (eight horses)</h2>
<p>A randomized crossover study from the Royal Veterinary College gave eight horses 30 minutes of massage to the caudal hindlimb muscles or sham treatment, a week apart. Massage significantly increased passive and active hindlimb protraction. This concerns those movement measures, not injury healing or performance.</p>
<h2>Relaxation (five horses)</h2>
<p>A 2025 pilot study (Jastrzębska and colleagues) compared five recreational horses without and with massage before riding. Saliva cortisol was significantly lower at key sampling intervals and conflict behaviors such as tail swishing fell from 121 to 85 occurrences. Five horses is too few to show that massage reliably calms horses.</p>
<h2>What the sources do not cover</h2>
<p>They do not show that massage flushes toxins, relieves clinical back pain, works the same as a massage gun, or needs a monthly schedule. See <a href="/qa/therapies/when-not-to-massage-a-horse/">when not to massage</a>.</p>''',
  src=['merckmanual','sr2022soft','massprot','masscort'], rel=['when-not-to-massage-a-horse','chiropractic-for-horses-what-studies-show']),

 dict(slug='when-not-to-massage-a-horse', ids=['VET-QA-0741','VET-QA-0742','VET-QA-0743'], urgent=False,
  q='When should massage be avoided on a horse (infection, swelling, surgical sites, fragile horses)?',
  title='When Not to Massage a Horse: Merck Contraindications',
  meta='Merck says never apply soft-tissue massage directly over infection, acute inflammation, tumors, recent surgical sites or thromboses. Ask your vet first.',
  short='The Merck Veterinary Manual says soft-tissue techniques should never be applied directly over infection, acute inflammation, tumors, recent surgical sites or incisions, or thromboses. Fragile or ill patients generally need briefer, gentler treatment with less pressure. A newly hot, swollen area needs a veterinarian first.',
  body='''<h2>Do not work directly over</h2>
<ul>
<li>Infection or skin infection.</li>
<li>Acute inflammation, such as a newly hot, swollen area.</li>
<li>Tumors.</li>
<li>Recent surgical sites and incisions.</li>
<li>Thromboses.</li>
</ul>
<p>This is the Merck Veterinary Manual's wording for soft-tissue techniques. It adds that massage may also not be ideal with bone fractures, burns, deep vein thromboses or cancer.</p>
<h2>Pressure and fragile horses</h2>
<p>For massage, patients who are especially fragile or ill generally require briefer and gentler treatments with less digital pressure and compression. The manual does not say that harder pressure works better. Deeper work is not automatically better.</p>
<h2>A hot, swollen area or new lameness</h2>
<p>A new hot, swollen area is not a case for massage until the cause is known. Call your veterinarian to examine the horse first. Massage cannot tell you why a horse is lame.</p>
<h2>What the sources do not cover</h2>
<p>They do not name specific pressure limits or state laws for massage providers. See <a href="/qa/therapies/massage-for-horses-what-studies-show/">what research shows</a>.</p>''',
  src=['merckmanual'], rel=['massage-for-horses-what-studies-show','chiropractic-for-horses-safety-and-limits']),
])
_held=['VET-QA-0648','VET-QA-0650','VET-QA-0651','VET-QA-0655','VET-QA-0656','VET-QA-0657','VET-QA-0658','VET-QA-0659','VET-QA-0660','VET-QA-0661','VET-QA-0840','VET-QA-0733','VET-QA-0735','VET-QA-0736','VET-QA-0737','VET-QA-0738','VET-QA-0739','VET-QA-0740','VET-QA-0744','VET-QA-0745','VET-QA-0746','VET-QA-0843','VET-QA-0844']
for k in _held: HELD[k]='chiro/massage: study, credential, law or price source not located/fetched'

S.update({
 'acumerck': ('Merck Veterinary Manual — Acupuncture in Veterinary Patients (N. Robinson; reviewed Sept 2022)', 'https://www.merckvetmanual.com/management-and-nutrition/integrative-complementary-and-alternative-veterinary-medicine/acupuncture-in-veterinary-patients'),
 'acuucd': ('UC Davis Center for Equine Health — Acupuncture in Horses', 'https://ceh.vetmed.ucdavis.edu/node/2936'),
 'acuscoping': ('Animal Health Research Reviews 2017;18(2):177-185 — A scoping review of the evidence for efficacy of acupuncture in companion animals (W. Rose et al.)', 'https://pubmed.ncbi.nlm.nih.gov/29224586/'),
 'acunavic': ('Canadian Journal of Veterinary Research 1989;53(2):239-243 — Electroacupuncture in the treatment of chronic lameness in horses and ponies: a controlled clinical trial', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC1255553'),
 'acuheaves': ('Equine Veterinary Journal 2004;36(6):489-494 — The effects of a single acupuncture treatment in horses with severe recurrent airway obstruction (D. Wilson et al.)', 'https://madbarn.com/research/the-effects-of-a-single-acupuncture-treatment-in-horses-with-severe-recurrent-airway-obstruction'),
 'acuback': ('JAVMA 2005;227(2):281-286 — Evaluation of electroacupuncture treatment of horses with signs of chronic thoracolumbar pain (H. Xie, P. Colahan, E. Ott)', 'https://pubmed.ncbi.nlm.nih.gov/16047667'),
 'acugait': ('Veterinary Anaesthesia and Analgesia 2017;44(1):154-162 — A pilot study of the effects of acupuncture treatment on objective and subjective gait parameters in horses (B. Dunkel et al.)', 'https://www.pubmed.gov/26946316/'),
 'acupress': ('Effect of a Single Acupressure Treatment on the Mechanical Nociceptive Thresholds of the Equine Epaxial Back Musculature (randomized crossover, ten horses)', 'https://core.ac.uk/outputs/684310322'),
 'acudn': ('Animals 2025;15(15):2207 — Clinical Effectiveness of Dry Needling on Myofascial Trigger Points in Horses: A Prospective Algometric Controlled Study (Calatayud-Bonilla, Carmona, Prades)', 'https://mdpi.com/2076-2615/15/15/2207'),
 'acuivas': ('International Veterinary Acupuncture Society (IVAS) — What is Veterinary Acupuncture?', 'https://www.ivas.org/?p=89'),
})
PAGES.extend([
 dict(slug='acupuncture-for-horses-what-studies-show', ids=['VET-QA-0608','VET-QA-0609','VET-QA-0610','VET-QA-0611','VET-QA-0612','VET-QA-0613','VET-QA-0614','VET-QA-0615','VET-QA-0616'], urgent=False,
  q='What is acupuncture for horses and what do studies show for back pain, lameness, navicular and heaves?',
  title='Acupuncture for Horses: What Studies Show',
  meta='Equine acupuncture studies are small and mixed: electroacupuncture eased back pain in 15 horses, but navicular and heaves trials found no benefit over controls.',
  short='Acupuncture usually means fine needles placed through the skin at selected points. A scoping review found a need for more high-quality trials. Small studies were mixed: electroacupuncture lowered back pain scores in 15 horses and changed gait in 8, while trials in navicular disease and heaves did not beat control groups.',
  body='''<h2>What it is</h2>
<p>UC Davis describes acupuncture as the insertion of fine needles through the skin at particular points to cause therapeutic effects. The Merck Veterinary Manual lists variations: electroacupuncture adds electrical stimulation, laser acupuncture uses light, and acupressure uses pressing techniques. Aquapuncture injects fluids such as vitamins, saline or herbs, and pharmacopuncture injects medications, so an injection called acupuncture is not necessarily drug-free.</p>
<h2>Overall evidence</h2>
<p>A 2017 scoping review of dogs, cats and horses (Rose and colleagues) identified 843 citations, including 179 experimental studies and 175 case reports or series, and called for more high-quality randomized trials. Results depend on the condition and method, and a result from one does not carry over to another.</p>
<h2>Back pain (15 horses)</h2>
<p>A University of Florida study (Xie, Colahan and Ott, 2005) randomly allocated 15 horses with chronic thoracolumbar pain to electroacupuncture (five treatments, every three days), phenylbutazone or saline. Pain scores in the electroacupuncture horses were significantly lower than baseline and than the other groups from the third treatment to 14 days after the last one. The study was small and some horses were reallocated after a washout, so it supports a possible benefit rather than proving one.</p>
<h2>Gait (8 horses)</h2>
<p>A randomized crossover pilot at the Royal Veterinary College (Dunkel and colleagues, 2017) gave eight horses three acupuncture treatments in 8 days. Treatment decreased hip hike difference under all test conditions and decreased subjective lameness scores, but the global score did not change significantly. A measured gait change does not show a condition has healed.</p>
<h2>Navicular disease</h2>
<p>A 1989 controlled trial of electroacupuncture, three times weekly for four weeks, included ten horses with navicular disease. Six improved, but there were no significant differences between treatment and control groups, so improvement over time cannot be credited to the treatment.</p>
<h2>Heaves</h2>
<p>In ten heaves-affected horses (Wilson and colleagues, 2004), a single acupuncture treatment during an attack caused no more improvement in lung function than handling the horse. The authors concluded acupuncture should not replace conventional treatment for heaves.</p>
<h2>What the sources do not cover</h2>
<p>They do not give how many sessions a horse needs, session length or costs. See <a href="/qa/therapies/acupuncture-safety-and-qualifications/">acupuncture safety and qualifications</a> and <a href="/qa/therapies/acupressure-and-dry-needling-for-horses-what-studies-show/">acupressure and dry needling</a>.</p>''',
  src=['acuucd','acumerck','acuscoping','acuback','acugait','acunavic','acuheaves'], rel=['acupuncture-safety-and-qualifications','acupressure-and-dry-needling-for-horses-what-studies-show']),

 dict(slug='acupuncture-safety-and-qualifications', ids=['VET-QA-0617','VET-QA-0622'], urgent=False,
  q='Who should perform acupuncture on a horse, and should it come before a veterinary diagnosis?',
  title='Horse Acupuncture: Who Should Perform It and When',
  meta='IVAS says acupuncture should never be given without a veterinary diagnosis and ongoing assessment, and should come from a licensed vet with formal training.',
  short='The International Veterinary Acupuncture Society says acupuncture should never be administered without a proper veterinary medical diagnosis and ongoing assessment by a licensed veterinarian. It says a veterinary acupuncturist must be a licensed veterinarian and should have formal training. The Merck manual says it is generally regarded as safe if performed correctly.',
  body='''<h2>Diagnosis first</h2>
<p>IVAS states that acupuncture should never be administered without a proper veterinary medical diagnosis and an ongoing assessment of the patient's condition by a licensed veterinarian. A horse with signs of colic needs a veterinarian to find the cause first. Acupuncture is not a way to decide whether colic is surgical.</p>
<h2>Who should do it</h2>
<p>IVAS lists two criteria for a veterinary acupuncturist: a licensed veterinarian, and formal training in veterinary acupuncture. Ask which license and which training the person holds, and confirm both with the licensing board and the training provider.</p>
<h2>Safety</h2>
<p>The Merck Veterinary Manual says that, if performed correctly, acupuncture is generally regarded as safe, but caution should be exercised and appropriate training is always indicated.</p>
<h2>What the sources do not cover</h2>
<p>They do not list complications, pain during needling or specific contraindications. See <a href="/qa/therapies/acupuncture-for-horses-what-studies-show/">what studies show</a>.</p>''',
  src=['acuivas','acumerck'], rel=['acupuncture-for-horses-what-studies-show','acupressure-and-dry-needling-for-horses-what-studies-show']),

 dict(slug='acupressure-and-dry-needling-for-horses-what-studies-show', ids=['VET-QA-0605','VET-QA-0606','VET-QA-0607','VET-QA-0799','VET-QA-0800'], urgent=False,
  q='What do studies show for acupressure and trigger-point dry needling in horses?',
  title='Acupressure and Dry Needling for Horses: Studies',
  meta='A ten-horse crossover found acupressure raised pressure tolerance over sham, mostly in the thoracolumbar area. A 98-horse dry needling study had no sham group.',
  short='Acupressure presses on points without needles. A ten-horse randomized crossover study found an immediate increase in pressure tolerance after acupressure compared with sham, mostly in the thoracolumbar region. In a 98-horse dry needling study, treated horses improved while untreated controls did not, but the controls received no sham needling.',
  body='''<h2>Acupressure</h2>
<p>The Merck Veterinary Manual lists pressing techniques (acupressure) as a method separate from needling. A randomized single-crossover trial of ten horses compared one acupressure treatment with sham treatment, measuring pressure thresholds before, right after and one day after. The results suggest an immediate increase in thresholds along the back muscles, most significantly in the thoracolumbar region. The comparison was against sham, not against needle acupuncture, so the study does not show acupressure works as well as needles.</p>
<h2>Dry needling</h2>
<p>Dry needling inserts a thin needle into a trigger point, a hypersensitive spot in a taut band of muscle. Merck notes that acupuncture needling is also called dry needling, so ask which approach a provider means. A 2025 prospective controlled study (Calatayud-Bonilla and colleagues) enrolled 98 horses with trigger points in the brachiocephalic neck muscle: 66 received weekly dry needling for three weeks and 32 received no intervention. The treated group showed reduced pain sensitivity and improved muscle function, while untreated horses showed no change. Because controls had no sham needling, part of the effect could come from handling or expectation, and the authors call for further robust studies on long-term effects.</p>
<h2>What the sources do not cover</h2>
<p>They do not say whether a muscle twitch shows treatment worked, or how common post-needling soreness is. See <a href="/qa/therapies/acupuncture-for-horses-what-studies-show/">acupuncture studies</a>.</p>''',
  src=['acumerck','acupress','acudn'], rel=['acupuncture-for-horses-what-studies-show','massage-for-horses-what-studies-show']),
])
for k in ['VET-QA-0618','VET-QA-0619','VET-QA-0620','VET-QA-0621','VET-QA-0623','VET-QA-0801','VET-QA-0802','VET-QA-0841','VET-QA-0842']:
    HELD[k]='acupuncture: IVAS/Merck/UC Davis specifics, study, duration or price source not located/fetched'

S.update({
 'wbvlame': ('Practical Horseman — Whole-body vibration treatment for lameness (summary of the Halsberghe eight-horse study)', 'https://practicalhorseman.com/whole-body-vibration-treatment-for-lameness/'),
 'wbvlactate': ('Frontiers in Veterinary Science 2025 — Acute whole-body vibration as a recovery strategy did not alter gluteus medius monocarboxylate-transporters, lactatemia, and acidosis induced by intense exercise in horses (Costa et al.)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11925038/'),
 'wbvplate': ('Effects of Whole Body Vibration on the Horse: Actual Vibration, Muscle Activity, and Warm-up Effect (2017; record listing)', 'https://lida.sport-iat.de/ta/Record/4044051?lng=en'),
 'wbvtheraplate': ('Quantification of frequency, amplitude, and transmission from equine whole body vibration platform (Read et al.; abstract listing)', 'https://katalog.lib.cas.cz/KNAV/EdsRecord/edo,163890867'),
 'wbvhumanplat': ('Journal of Rehabilitation Medicine 2014;46 — Variability of vibrations produced by commercial whole-body vibration platforms (human-use devices)', 'https://www.medicaljournals.se/jrm/content/abstract/10.2340/16501977-1868'),
 'wbvback': ('Otterbein University honors thesis — whole body vibration and back soreness in horses measured by pressure algometry (five horses)', 'https://digitalcommons.otterbein.edu/stu_honor/166'),
 'wbvmtsu': ('Middle Tennessee State University thesis abstract — Effects of whole body vibration on lameness, stride length, cortisol, and other parameters in healthy horses', 'https://jewlscholar.mtsu.edu/handle/mtsu/5709'),
 'wbvcarst': ('Polish Journal of Veterinary Sciences 2013 — Short-term whole body vibration exercise in adult healthy horses (Carstanjen et al.)', 'https://journals.pan.pl//Content/99167/PDF/29.pdf'),
 'wbvsmartpak': ('SmartPak Equine — Vibration Therapy for Horses (A. Kaneps, updated March 2024)', 'https://smartpakequine.com/learn-products/vibration-therapy-for-horses'),
 'wbvhoof': ('Research in Veterinary Science 2018 — Effect of two months whole body vibration on hoof growth rate in the horse: a pilot study (B. Halsberghe; PMID 29793151)', 'https://naturalequineessentials.squarespace.com/news/effect-of-two-months-whole-body-vibration-on-hoof-growth-rate-in-the-horse-a-pilot-study'),
 'wbvhoofcan': ('Horse Canada — summary of Equine Science Society abstracts on whole-body vibration (hoof growth, muscle metabolism, stride length)', 'https://horse-canada.com/?p=72862'),
 'wbvmsu': ('Mississippi State University Extension — Does vibration stimulation offer an effective therapeutic advantage to performance horses? (C. Cavinder)', 'https://extension.msstate.edu/publications/does-vibration-stimulation-offer-effective-therapeutic-advantage-performance-horses'),
 'ktvpn': ('Veterinary Practice News — Kinesiology taping: does it work? If so, how? (N. Robinson)', 'https://www.veterinarypracticenews.ca/?p=48412'),
 'ktfore': ('The effects of Kinesio Taping on the trajectory of the forelimb and the muscle activity of the M. brachiocephalicus and M. extensor carpi radialis in horses (PMC5699842)', 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5699842/'),
 'ktback': ('Animals 2020 — The effect of kinesiotape on flexion-extension of the thoracolumbar back in horses at trot (PMC7071056)', 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7071056/'),
 'ktabd': ('Equine Veterinary Journal 2022;54(5):973-978 — Application of kinesiology taping to equine abdominal musculature in a tension frame for muscle facilitation increases longitudinal activity at the trot (Biau and Burgaud)', 'https://pubmed.ncbi.nlm.nih.gov/34719053/'),
 'ktmnt': ('Journal of Veterinary Medical Research 2021-2022 — Evaluation of Kinesio taping applied to the equine thoracolumbar spine: clinical response and mechanical nociceptive threshold (Garcia Piqueres and Fores Jackson)', 'https://agris.fao.org/search/en/records/675adafb0ce2cede71d3763f'),
 'ktstifle': ('Journal of Equine Veterinary Science 2017;54:87-92 — Treatment with therapeutic bandages to control equine postarthroscopic tibio-patellofemoral swelling (Mattos et al.)', 'https://repositorio.unesp.br/handle/11449/174449'),
 'usmont': ('Veterinary Surgery 2013;42(3):243-249 — Muscle and tendon heating rates with therapeutic ultrasound in horses (Montgomery et al.; abstract record)', 'https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_1496897110'),
 'usadair': ('Frontiers in Veterinary Science 2019;6:177 — Effects of 1-MHz ultrasound on epaxial muscle temperature in horses (Adair and Levine)', 'https://www.frontiersin.org/articles/10.3389/fvets.2019.00177'),
 'ussusp': ('Case study of low-frequency therapeutic ultrasound (EQ Pro) for suspensory ligament injury in 23 sport horses, Clinica Equina San Biagio', 'https://core.ac.uk/download/289096939.pdf'),
 'usthehorse': ('The Horse — Therapeutic ultrasound settings for horses identified', 'https://thehorse.com/?p=15791'),
})
PAGES.extend([
 dict(slug='whole-body-vibration-for-horses-what-studies-show', ids=['VET-QA-0808','VET-QA-0809','VET-QA-0813','VET-QA-0817'], urgent=False,
  q='What is whole-body vibration for horses and do studies show benefits for lameness or recovery?',
  title='Whole-Body Vibration for Horses: What Studies Show',
  meta='Vibration plate studies in horses are small. Eight lame horses showed no average lameness change, and one session did not speed lactate recovery.',
  short='Whole-body vibration means a horse stands on a vibrating plate. In an eight-horse study of chronic lameness, average lameness did not change significantly after 30 or 60 days. One session after intense treadmill exercise did not improve lactate or acid-base recovery. Plates differ in the vibration they actually deliver.',
  body='''<h2>What it is</h2>
<p>Whole-body vibration is done with the horse standing on a vibrating plate. Plates range from single-horse units to whole stall floors, and a veterinary article on the topic notes that many horses tolerate the buzzing noise well.</p>
<h2>Plates are not interchangeable</h2>
<p>A 2017 study of one commercial plate reported that it delivered mainly forward-backward vibration, with an actual frequency of 7 or 11 Hz and a maximum peak-to-peak displacement of 9 mm. A separate study with accelerometers on a TheraPlate reported a maximum frequency of 64.2 Hz. A study of seven commercial plates made for people found that in most of them the actual frequency differed from the intended one. That study did not involve horses, but it shows why a setting number alone does not describe the dose. Ask which device and measured settings a study used before applying its result to another plate.</p>
<h2>Chronic lameness (8 horses)</h2>
<p>A pilot by Bart Halsberghe, as summarized by Practical Horseman, used eight client horses (four dressage, four eventing) with chronic or recurrent lameness. Each had two 30-minute sessions a day, five days a week, on top of normal exercise, and was assessed at the start and after 30 and 60 days. Averaged results showed no statistically significant change in lameness at either point. The report also described a statistically significant worsening in front-limb lameness, driven by one horse, and no significant hind-limb difference. Individually, some horses improved, some worsened and the rest did not change. With eight horses and no control group, this pilot cannot show that the plate helps or harms lameness.</p>
<h2>Recovery after hard exercise</h2>
<p>A 2025 study by Costa and colleagues concluded that a single whole-body vibration session did not enhance recovery of blood lactate or acid-base balance after intense treadmill exercise in horses.</p>
<h2>Back sensitivity, calm and tolerance</h2>
<p>A pilot in five horses without back pain gave 30-minute sessions five times a week for four weeks. Average back pressure thresholds did not differ significantly from baseline, though some individual measuring sites changed slightly. Middle Tennessee State University researchers reported an acute relaxation effect in stalled, healthy horses, and a study of seven adult sound horses given a 10-minute session found it well tolerated with no measured discomfort. None of these studied horses with painful backs or lameness.</p>
<h2>What the sources do not cover</h2>
<p>I did not find the results of studies in horses with thoracolumbar pain, the bone density result in exercising horses, or whether vibration can replace an active warm-up, so this page makes no claims on those. See <a href="/qa/therapies/vibration-plates-hoof-growth-and-bone-opening-studies/">hoof growth and bone studies</a>.</p>''',
  src=['wbvsmartpak','wbvplate','wbvtheraplate','wbvhumanplat','wbvlame','wbvlactate','wbvback','wbvmtsu','wbvcarst'], rel=['vibration-plates-hoof-growth-and-bone-opening-studies']),

 dict(slug='vibration-plates-hoof-growth-and-bone-opening-studies', ids=['VET-QA-0811','VET-QA-0816'], urgent=False,
  q='Do vibration plates speed hoof growth, and did TheraPlate research prove better lower-leg circulation or faster healing?',
  title='Vibration Plates: Hoof Growth and Bone Studies',
  meta='A ten-horse pilot found faster hoof growth during vibration, mostly in month one. The TheraPlate bone study did not measure blood flow or healing.',
  short='A ten-horse pilot reported faster front hoof growth during 60 days of vibration, mostly in the first 30 days, with no lasting effect after it stopped. Another group found no effect on hoof growth. A Mississippi State TheraPlate study measured bone openings in the metacarpal, not blood flow or healing time.',
  body='''<h2>Hoof growth</h2>
<p>In a pilot by Halsberghe, ten horses stood on a vibration plate for 30 minutes twice daily, five days a week, for 60 days on top of their usual exercise. Growth of both front hooves was measured at 30-day intervals from 30 days before treatment until 60 days after it ended. Mean hoof growth was significantly higher after 30 days (p &lt; 0.001) and after 60 days (p = 0.001) of vibration, with the increase mainly in the first 30 days. No lasting effect on growth was seen after vibration stopped. There was no separate control group, so each horse was compared with its own earlier growth.</p>
<p>A summary of Equine Science Society abstracts in Horse Canada reported a different result: 20 minutes a day, five days a week at 50-55 Hz for 12 weeks had no effect on hoof growth. The two results differ in protocol, and neither shows what a given owner will see.</p>
<h2>TheraPlate and the lower leg</h2>
<p>Mississippi State researchers studied TheraPlate in stall-rested horses and measured the nutrient foramen (a small opening in the bone that carries blood vessels) and dorsal cortical thickness in the metacarpal. Treated horses had a greater nutrient foramen area at days 28, 42 and 56; no difference was seen in dorsal cortical thickness. The extension article says this could imply improved blood flow and could help healing of injured lower-limb areas. That is the authors' suggestion: the study measured bone openings, not blood flow or healing time, so no measured healing benefit has been shown.</p>
<h2>What the sources do not cover</h2>
<p>I did not find results for muscle thickness during stall rest or bone density in exercising horses. See <a href="/qa/therapies/whole-body-vibration-for-horses-what-studies-show/">vibration studies on lameness and recovery</a>.</p>''',
  src=['wbvhoof','wbvhoofcan','wbvmsu'], rel=['whole-body-vibration-for-horses-what-studies-show']),

 dict(slug='kinesiology-tape-for-horses-what-studies-show', ids=['VET-QA-0694','VET-QA-0695','VET-QA-0696','VET-QA-0697','VET-QA-0698','VET-QA-0701'], urgent=False,
  q='What is kinesiology tape for horses and what do studies show about strides, the back, swelling and pain sensitivity?',
  title='Kinesiology Tape for Horses: What Studies Show',
  meta='Kinesiology tape studies in horses are small and mixed: no change in forelimb or back motion, more trot activity with abdominal tape, less swelling.',
  short='Kinesiology tape is thin elastic tape that stretches to allow movement, unlike rigid athletic tape. Studies in horses are small. One found no significant change in forelimb movement or muscle activity, one found no group change in back motion, one found more longitudinal activity at trot, and a 12-horse study found less swelling after arthroscopy.',
  body='''<h2>What it is</h2>
<p>A veterinary article describes kinesiology tape as thin, flexible, breathable tape that stretches to allow movement and provides sensory stimulation, unlike rigid athletic tape that limits motion. Tape on a horse sits over hair rather than skin, which makes it harder to keep in place.</p>
<h2>Forelimb and neck muscles</h2>
<p>A study of 19 horses and ponies applied tape in a muscle-facilitation pattern and measured forelimb trajectory and activity of the brachiocephalicus and extensor carpi radialis muscles. It found no significant differences between no tape, tape and after tape.</p>
<h2>Back movement (8 horses)</h2>
<p>Eight horses trotted in hand with and without tape on the abdominal muscles, with the aim of activating them as back flexors. Thoracolumbar flexion-extension showed no statistical difference. Some horses changed individually, but that does not show a reliable effect across horses.</p>
<h2>Abdominal tape and trot (11 horses)</h2>
<p>In a crossover study by Biau and Burgaud, 11 horses were tested with abdominal tape applied without tension and with a facilitation application. A trunk accelerometer showed greater longitudinal activity at trot in hand with the facilitation application, and the benefit was still present after a lunging session. Speed was not measured, so this is a specific movement finding, not proof of better performance.</p>
<h2>Back sensitivity (15 horses)</h2>
<p>A study applied tape over five spinous processes in 15 horses, once with 50% tension and once with none. Pressure thresholds rose significantly 60 minutes after taping in both tests, but the rise was not maintained 24 hours later after the tape was removed. A temporary change in sensitivity does not show that a back problem has healed.</p>
<h2>Swelling after arthroscopy (12 horses)</h2>
<p>Twelve horses underwent experimental arthroscopy of the stifle joint (tibio-patellofemoral), six taped and six untaped. The taped group had significantly less swelling at 24 hours, and the difference was recorded up to 72 hours, though thermography showed no temperature difference. The authors called the therapy potentially beneficial, which supports further study, not a general use of tape.</p>
<h2>What the sources do not cover</h2>
<p>I did not find studies of tape combined with pole work, an answer on whether tighter tape gives more relief, or how long tape can safely stay on.</p>''',
  src=['ktvpn','ktfore','ktback','ktabd','ktmnt','ktstifle'], rel=['massage-for-horses-what-studies-show']),

 dict(slug='therapeutic-ultrasound-for-horses-what-studies-show', ids=['VET-QA-0792','VET-QA-0794','VET-QA-0796'], urgent=False,
  q='What is therapeutic ultrasound for horses, how much does it heat tendons and back muscles, and what is known about suspensory injuries?',
  title='Therapeutic Ultrasound for Horses: What Studies Show',
  meta='Therapeutic ultrasound is a treatment, not the scan. A 3.3 MHz study heated tendons but not back muscles; a 23-horse suspensory series had no control group.',
  short='Therapeutic ultrasound delivers sound energy to tissue to produce thermal and non-thermal effects. It is not the imaging scan used to examine tendons. A 3.3 MHz study heated tendons to a therapeutic level but not back muscles, and a 1.0 MHz study raised back-muscle temperature by about 1 to 2.5 C.',
  body='''<h2>What it is</h2>
<p>Therapeutic ultrasound is described as a commonly used treatment for its thermal and non-thermal effects. It is a different use of the technology from the diagnostic scan used to look at tendon and ligament injuries. The Horse notes that heat from therapeutic ultrasound is meant to improve the stretchiness of collagen fibers and reduce pain, inflammation and spasm, and that the exact settings needed to heat horse tissue to therapeutic levels were not known when that article was written.</p>
<h2>Tendon heating (10 horses, 3.3 MHz)</h2>
<p>In a 2013 study (Montgomery and colleagues), temperature probes were placed in the superficial and deep digital flexor tendons of 10 horses. Continuous 3.3 MHz ultrasound for 10 minutes at 1.0 W/cm2 heated both tendons to a therapeutic temperature. The same frequency and intensity did not heat the back (epaxial) muscles to a therapeutic temperature, with a mean rise of 1.3 C at 1.0 cm and 0.7 C at 4 and 8 cm.</p>
<h2>Back-muscle heating (10 mares, 1.0 MHz)</h2>
<p>Adair and Levine (2019) treated the epaxial region of 10 mares with 1.0 MHz ultrasound for 10 minutes. At 1.0 W/cm2 the temperature rose 1.55 C at 1 cm, 1.18 C at 3 cm and 1.29 C at 5 cm. At 2.0 W/cm2 the rises were 2.48, 1.24 and 1.95 C at the same depths. The authors reported the greatest heating at 1.0 cm. Their introduction cites a 2 to 4 C increase as effective for flexibility, so heating varies with depth, frequency and intensity, and a temperature rise is not a treatment result.</p>
<h2>Suspensory ligament case series (23 horses)</h2>
<p>A case study at Clinica Equina San Biagio treated 23 client-owned sport horses with suspensory ligament injury using a low-frequency device (EQ Pro). Twenty returned to competition after a routine rehabilitation program, which the authors reported as an 87% success rate, with treatment averaging 3.3 weeks. Because there was no comparison group, it cannot separate the device from the rehabilitation or from natural healing, so 87% is not an expected success rate for other horses.</p>
<h2>What the sources do not cover</h2>
<p>I could not read the full text of the 2022 systematic review, so this page makes no claim about overall clinical evidence for tendon injuries. It does not cover continuous versus pulsed modes, sedation and overheating, or bone healing.</p>''',
  src=['usthehorse','usmont','usadair','ussusp'], rel=['shockwave-results-for-specific-conditions-in-horses','laser-and-light-therapy-for-horses-what-studies-show']),
])
HELD.update({
 'VET-QA-0810':'vibration: warm-up study found only as title/highlights; muscle-activity and temperature results not seen',
 'VET-QA-0812':'vibration: thoracolumbar pain study located by title only; results not seen',
 'VET-QA-0814':'vibration: 2020 bone mineral/turnover result not located',
 'VET-QA-0815':'vibration: 4-vs-4 back-muscle thickness result not seen',
 'VET-QA-0699':'tape: 2026 eleven-horse pole study not located',
 'VET-QA-0700':'tape: between-tension comparison and lack of untreated control not seen',
 'VET-QA-0793':'ultrasound: 2022 systematic review conclusion not readable (page blocked)',
 'VET-QA-0795':'ultrasound: continuous vs pulsed source not located',
 'VET-QA-0797':'ultrasound: sedation caution not seen in source text',
 'VET-QA-0798':'ultrasound: dog bone-healing evidence not located',
})

S.update({
 'hjdc': ('Pharmacokinetics of harpagoside in horses after intragastric administration of a Devil’s claw (Harpagophytum procumbens) extract (Axmann et al., 2019)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7379497'),
 'hjcurc': ('Equine Veterinary Education 2022;34(12):e591-e602 — Effect of an oral supplement containing curcumin extract (Longvida) on lameness due to osteoarthritis and gastric ulcer scores (Andrews et al.; abstract record)', 'https://www.infona.pl/resource/bwmeta1.element.wiley-eve-v-34-i-12-eve13616'),
 'hjcurcabs': ('Absorbine — LSU curcumin horse study results (manufacturer-hosted conference-version abstract, six Thoroughbreds)', 'https://absorbine.com/blogs/articles/new-optimized-curcumin-supplement-study-results'),
 'hjulcer': ('Louisiana State University repository — Effects of supplements containing turmeric and devil’s claw on equine gastric ulcer scores and gastric juice pH (St. Blanc et al., Equine Veterinary Education 2020)', 'https://repository.lsu.edu/vetmed_pubs/650'),
 'hjulcerker': ('Kentucky Equine Research — Gastric health of horses: effect of devil’s claw and turmeric', 'https://ker.com/?p=27139'),
 'hjulcerhorse': ('The Horse — summary of the turmeric and devil’s claw gastric ulcer study (label caution under NASC rules)', 'https://thehorse.com/?p=96496'),
 'hjcart': ('F1000Research 2013 — Curcumin reduces prostaglandin E2, matrix metalloproteinase-3 and proteoglycan release in the secretome of interleukin 1β-treated articular cartilage (PMID 24555068)', 'https://pubmed.ncbi.nlm.nih.gov/24555068/'),
 'hjcart2': ('F1000Research 2013, version 2 — equine cartilage explant and chondrocyte curcumin study, methods and cytotoxicity', 'https://f1000research.com/articles/2-147/v2'),
 'hjtama': ('Veterinary Medicine and Science 2022;8(5):1936-1945 — TamaFlex: a novel nutraceutical blend improves lameness and joint functions in working horses (Jain et al.)', 'https://doaj.org/article/fb2e9b09d6934aa0ab60a851171c1cad'),
 'botbos': ('Life 2023;13(3):750 — Dietary supplementation with Boswellia serrata, Verbascum thapsus and Curcuma longa in show jumping horses (Beghelli et al.)', 'https://pubmed.ncbi.nlm.nih.gov/36983904/'),
 'botbosprod': ('University of Bologna repository — Beghelli et al. 2023 record with product composition', 'https://cris.unibo.it/handle/11585/923333'),
 'resvhock': ('American Farriers Journal — Resveratrol benefits horses with hock lameness, researchers say (JAVMA randomized, blinded, placebo-controlled trial, 45 horses)', 'https://www.americanfarriers.com/articles/8848-resveratrol-benefits-horses-with-hock-lameness-researchers-say'),
 'resvhockhorse': ('The Horse — resveratrol after intra-articular triamcinolone in the lower hock joints (A. Watts and colleagues)', 'https://thehorse.com/?p=8914'),
 'resvcyto': ('International Journal of Molecular Sciences 2020 — Effects of orally administered resveratrol on TNF, IL-1β, leukocyte phagocytic activity and oxidative burst function in horses (PMC7073105)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7073105'),
 'rosehip': ('Comparative Exercise Physiology 2012;8(3/4):195-201 — The absorption of natural vitamin C in horses and anti-oxidative capacity: a randomised, controlled study on trotters during a three-month intervention period (Winther et al.; University of Copenhagen record)', 'https://test01.ku.dk/:obvius/pureproxy/3974268/en/publications/the-absorption-of-natural-vitamin-c-in-horses-and-anti-oxidative-'),
 'magedner': ('Equine Veterinary Journal 47(3):302-307 — Does a magnetic blanket induce changes in muscular blood flow, skin temperature and muscular tension in horses? (Edner et al.; AGRIS record)', 'https://agris.fao.org/search/fr/records/65df4394b766d82b1800ff1d'),
 'magedner2': ('Stable Management / University of Minnesota Extension — summary of the magnetic blanket study in ten healthy horses', 'https://stablemanagement.com/?p=6324'),
 'magedner3': ('The Horse — Magnetic blankets’ impacts on horses studied', 'https://thehorse.com/149687/magnetic-blankets-impacts-on-horses-studied/'),
 'magsteyn': ('Effect of a static magnetic field on blood flow to the metacarpus in horses (Steyn, Ramey, Kirschvink, Uhrig)', 'https://web.gps.caltech.edu/~jkirschvink/pdfs/HorseMagnet.pdf'),
})
PAGES.extend([
 dict(slug='herbal-joint-supplements-for-horses-what-studies-show', ids=['VET-QA-0684','VET-QA-0685','VET-QA-0686','VET-QA-0687','VET-QA-0688','VET-QA-0689'], urgent=False,
  q='What do studies show for turmeric, curcumin, devils claw and tamarind joint supplements in horses?',
  title='Herbal Joint Supplements for Horses: What Studies Show',
  meta='Herbal joint supplement studies test specific products: devils claw absorption in six horses, curcumin weight bearing in ten, ulcer scores in twelve.',
  short='Each study tested one product, not the herb in general. Devils claw research measured absorption in six horses, not pain relief. A curcumin product improved weight bearing in some of ten osteoarthritic horses, and a tamarind-turmeric blend reduced lameness in 22 horses. Turmeric and devils claw did not worsen ulcer scores in twelve horses.',
  body='''<h2>Read results as product results</h2>
<p>The trials below tested named products with set ingredients, so a result does not carry over to kitchen turmeric, a different extract or a different brand.</p>
<h2>Devils claw: absorption, not pain relief</h2>
<p>An Austrian study gave six horses a single dose of a devils claw extract (FB 8858) by nasogastric tube at two dose levels, 7 days apart, and measured harpagoside in blood plasma. Harpagoside could be detected for up to 9 hours, and the horses had no clinically detectable side effects. The study reports absorption data, so it does not show devils claw relieves arthritis pain or lameness.</p>
<h2>A curcumin product and weight bearing</h2>
<p>Andrews and colleagues at Louisiana State University studied a herbal supplement containing curcumin extract (Longvida) with other ingredients. Ten Thoroughbreds with naturally occurring chronic osteoarthritis were randomized in a two-period crossover to the supplement or no supplement for 30 days. Peak vertical force on the force platform was significantly higher in the lame limb of supplemented horses at day 15 and day 30, and the authors concluded the product improved weight bearing in some treated horses. The comparison was with no supplement, not with an anti-inflammatory drug, so the study does not show it works as well as one. An earlier conference version on the manufacturer site (six horses) reported no treatment effect on the veterinary lameness examination, and the supplement manufacturer hosts that page.</p>
<h2>Kitchen turmeric</h2>
<p>The product above contained a formulated curcumin extract plus other ingredients. Ordinary turmeric powder was not tested, so the result cannot be assumed to apply to it.</p>
<h2>Stomach ulcers (12 horses)</h2>
<p>Louisiana State University researchers gave a turmeric and devils claw supplement to Thoroughbreds that already had gastric ulcers on gastroscopy; 12 horses were assigned to supplement or control. Ulcer scores were significantly lower in both groups by the final scope, so the supplement did not worsen ulcers in this small group. The Horse notes that under North American Supplement Council rules, joint supplements with turmeric and devils claw must carry a label caution that they can be gastrointestinal irritants.</p>
<h2>Curcumin in laboratory cartilage</h2>
<p>A UK study used cartilage explants and cells from the fetlock joints of horses from abattoirs and veterinary practices. Non-toxic curcumin concentrations reduced release of inflammatory and cartilage-breakdown markers after IL-1 beta stimulation: proteoglycan and PGE2 at 3 micromolar and above, MMP-3 at 12 micromolar and above. No toxicity appeared in explants up to 25 micromolar over five days, and the study also tested concentrations that were toxic to cells. These are tissue-culture findings, not proof that feeding turmeric rebuilds cartilage.</p>
<h2>Tamarind and turmeric blend (22 horses)</h2>
<p>A 12-week single-center, randomized, blinded, placebo-controlled trial gave 22 lame horses (AAEP grade 2 to 4) 2.5 g a day of the blend NXT15906F6 (sold as TamaFlex) or placebo for 84 days. The abstract reports reduced lameness over time compared with placebo and lower inflammatory markers. It is evidence about that blend only, and I did not find the funding disclosures.</p>
<h2>What the sources do not cover</h2>
<p>I did not find horse evidence on yucca or on interactions between herbal joint supplements and bute or other drugs. Ask a veterinarian to review every ingredient against your horse medications. See <a href="/qa/therapies/resveratrol-boswellia-and-rosehip-for-horses-studies/">resveratrol, Boswellia and rosehip</a>.</p>''',
  src=['hjdc','hjcurc','hjcurcabs','hjulcer','hjulcerker','hjulcerhorse','hjcart','hjcart2','hjtama'], rel=['resveratrol-boswellia-and-rosehip-for-horses-studies','herbal-calming-supplements-what-the-evidence-shows']),

 dict(slug='resveratrol-boswellia-and-rosehip-for-horses-studies', ids=['VET-QA-0753','VET-QA-0755','VET-QA-0756','VET-QA-0757','VET-QA-0758'], urgent=False,
  q='What do horse studies show for resveratrol, Boswellia and rosehip supplements?',
  title='Resveratrol, Boswellia and Rosehip for Horses: Studies',
  meta='Resveratrol was studied with hock injections and in healthy horses; Boswellia and rosehip studies measured blood markers, not arthritis pain.',
  short='Horse research exists but is limited. Resveratrol was tested alongside hock corticosteroid injections and, separately, in healthy horses with no change in measured immune responses. A Boswellia blend and a rosehip powder were studied for blood markers, not arthritis pain.',
  body='''<h2>Resveratrol after hock injections (45 horses)</h2>
<p>A randomized, blinded, placebo-controlled trial followed 45 client-owned horses with lameness localized to the lower hock joints. All horses first received triamcinolone injections into the hock joints. They then took a resveratrol product (Equithrive Joint) or placebo twice daily for 4 months. The percentage of riders reporting better performance was significantly higher in the resveratrol group, and The Horse reports the resveratrol horses were significantly less lame at the recheck, both objectively and subjectively. Because every horse had the injections, the trial tests resveratrol as an add-on, not a replacement for veterinary joint treatment.</p>
<h2>Resveratrol in healthy horses (12 horses)</h2>
<p>A randomized, double-blinded, placebo-controlled study gave 12 healthy adult horses the manufacturer-recommended resveratrol dose or placebo for 3 weeks. It found no significant differences in phagocytosis, oxidative burst, or stimulated TNF and IL-1 beta production. This limits claims about anti-inflammatory effects of that product in healthy horses, and it does not rule out effects in horses with joint disease.</p>
<h2>Boswellia in a blend (show jumpers)</h2>
<p>A placebo-controlled blind study in show jumping horses tested a commercial supplement containing Verbascum thapsus leaf powder, Curcuma longa and Boswellia serrata extracts for 10 days. It measured serum proteins, antioxidant status and gene expression, and reported lower expression of several inflammatory genes (including IL-1 alpha and IL-6) in supplemented horses. Boswellia was one of three ingredients, and the study did not measure arthritis pain, so it does not show Boswellia alone relieves it.</p>
<h2>Rosehip and vitamin C (16 horses)</h2>
<p>A University of Copenhagen study randomly allocated 16 trotters to 25 g or 50 g of rosehip powder daily (about 125 mg and 250 mg vitamin C) for three months. At 250 mg, serum vitamin C rose significantly after 14 days; at 125 mg there was a trend that was not statistically significant after 84 days. The authors concluded the rosehip vitamin C is absorbed enough to raise serum levels at under 500 mg a day. The study measured blood vitamin C and oxidative activity, not arthritis pain or joint repair. The copy I found was hosted by a rosehip product seller, so funding is unclear.</p>
<h2>What the sources do not cover</h2>
<p>I did not find the aged-gelding Boswellia joint trial, so this page makes no claim about it. See <a href="/qa/therapies/herbal-joint-supplements-for-horses-what-studies-show/">herbal joint supplements</a>.</p>''',
  src=['resvhock','resvhockhorse','resvcyto','botbos','botbosprod','rosehip'], rel=['herbal-joint-supplements-for-horses-what-studies-show']),

 dict(slug='magnetic-blankets-and-wraps-for-horses-what-studies-show', ids=['VET-QA-0777','VET-QA-0778','VET-QA-0779','VET-QA-0781'], urgent=False,
  q='Do static magnetic blankets and wraps change blood flow, warmth or back pain sensitivity in horses?',
  title='Magnetic Blankets and Wraps for Horses: Studies',
  meta='A ten-horse trial found magnetic blankets no different from nonmagnetic ones for back blood flow, skin warmth, pressure sensitivity or behavior.',
  short='In a blinded crossover trial of ten healthy horses, magnetic blankets had no additional effect on back muscle blood flow, skin temperature, pressure sensitivity or behavior compared with nonmagnetic blankets. A separate study found magnetic wraps worn for 48 hours did not increase blood flow to the metacarpus.',
  body='''<h2>Blankets: the claims</h2>
<p>Magnetic horse blankets have rows of magnets sewn into the filling, and some manufacturers claim they increase blood flow, reduce muscle tension and help prevent and treat musculoskeletal injuries.</p>
<h2>Blanket trial (10 horses)</h2>
<p>Swedish researchers (Edner and colleagues) ran a prospective, randomized, blinded, placebo-controlled crossover study in 10 healthy horses. They measured back muscle blood flow by photoplethysmography, skin temperature, pressure sensitivity by algometry, and behavior. Active magnetic blankets did not produce additional significant effects compared with nonmagnetic blankets. Skin temperature rose similarly under both, so warmth under a magnetic blanket does not show the magnets are doing anything. Dr. Edner said an ordinary blanket probably increases blood flow as much as a magnetic one. The horses were healthy, so the study cannot show whether magnets help a horse with back disease.</p>
<h2>Leg wraps and blood flow</h2>
<p>Steyn and colleagues tested commercially available magnetic wraps in horses and concluded that the static magnetic field from wearing them for 48 hours did not increase blood flow to the portion of the metacarpus examined.</p>
<h2>Magnetic boots and tendon healing</h2>
<p>That wrap study measured blood flow to the metacarpus. It did not measure tendon repair, so it cannot support the claim that magnetic boots heal a bowed tendon, and I found no study that tested that claim.</p>
<h2>What the sources do not cover</h2>
<p>I did not find a comparison of magnet strengths (gauss ratings), or a source separating static magnets from pulsed electromagnetic field devices. For pulsed devices see <a href="/qa/therapies/magnawave-and-pemf-for-horses-what-studies-show/">MagnaWave and PEMF studies</a>.</p>''',
  src=['magedner','magedner2','magedner3','magsteyn'], rel=['magnawave-and-pemf-for-horses-what-studies-show','bemer-for-horses-what-the-studies-show']),
])
HELD.update({
 'VET-QA-0754':'botanicals: aged-gelding Boswellia-containing supplement trial not located (only a senior-horse supplement study of unknown ingredients seen)',
 'VET-QA-0690':'herbal: no source found on yucca in horses',
 'VET-QA-0691':'herbal: no source found on herb-drug interactions with bute',
 'VET-QA-0776':'magnets: no source found distinguishing static magnets from PEMF',
 'VET-QA-0780':'magnets: magnet-strength comparison/gauss claim not verified',
})

S.update({
 'strrose': ('University of Central Lancashire MSc thesis — The effect of stretching regimes on stride length and range of motion of the equine trot (N. Rose, 2008)', 'https://clok.uclan.ac.uk/8696'),
 'strrosehi': ('Horse Illustrated — Overuse of stretches could be harmful to horses (summary of the Veterinary Journal 2009 study)', 'https://www.horseillustrated.com/horse-news-2010-04-15-horse-stretching-research'),
 'strroseabs': ('The Veterinary Journal 2009;181(1):53-55 — Effects of a stretching regime on stride length and range of motion in equine trot (Rose et al.; abstract record)', 'https://manuscript.isc.ac/Inventory/10/1393357.htm'),
 'strdme': ('Equine Veterinary Journal 2011 — Dynamic mobilisation exercises increase cross sectional area of musculus multifidus (abstract record)', 'https://madbarn.com/research/dynamic-mobilisation-exercises-increase-cross-sectional-area-of-musculus-multifidus'),
 'strtabor': ('University of Plymouth thesis — The effect of dynamic mobilisation exercises on the equine multifidus muscle and thoracic profile (G. Tabor)', 'https://pearl.plymouth.ac.uk/fose-theses-other/145'),
 'strsaitua': ('Animals 2025 — Dynamic mobilization exercises improve activity and stride parameters measured with accelerometry in sedentary horses (Saitua et al.)', 'https://www.mdpi.com/2076-2615/15/20/2943'),
 'wtgreco': ('BMC Veterinary Research 2017 — Workload of horses on a water treadmill: effect of speed and water height on oxygen consumption and cardiorespiratory parameters (Greco-Otto et al.)', 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5704633/'),
 'wtvo2': ('Veterinary Record 2020;186(8):250 — Conditioning equine athletes on water treadmills significantly improves peak oxygen consumption', 'https://pubmed.ncbi.nlm.nih.gov/31511399/'),
 'wtnank': ('Equine Veterinary Journal 2016 — Water depth modifies back kinematics of horses during water treadmill exercise (Nankervis, Finney, Launder)', 'https://core.ac.uk/download/225896807.pdf'),
 'wttranq': ('Journal of Equine Veterinary Science 2022;115:104025 — Effect of water depth on limb and back kinematics in horses walking on a water treadmill (Tranquille et al.; PubMed record)', 'https://www.pubmed.gov/35649493/'),
 'wtconsensus': ('Animals 2021;11(2):305 — Consensus for the general use of equine water treadmills for healthy horses (Nankervis et al.)', 'https://mdpi.com/2076-2615/11/2/305'),
 'wthorse': ('The Horse — Healing waters? Equine underwater treadmills, swimming pools, and spas', 'https://thehorse.com/?p=115487'),
 'wtucd': ('UC Davis Center for Equine Health Horse Report — Healing waters?', 'https://cehhorsereport.vetmed.ucdavis.edu/node/1191'),
 'wtspa': ('Journal of Equine Veterinary Science 2001;21(4):188-193 — Response of twenty-seven horses with lower leg injuries to cold spa bath hydrotherapy (E. Hunt; abstract record)', 'https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/82314425'),
 'swleg': ('BMC Veterinary Research 2024;20:327 — Workload and spirometry associated with untethered swimming in horses (Leguillette et al.)', 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11264580/'),
 'swsanto': ('Frontiers in Veterinary Science 2021;8:752375 — Kinematic analysis during straight line free swimming in horses: Part 1, forelimbs (Santosuosso et al.)', 'https://www.pubmed.gov/34722709/'),
})
PAGES.extend([
 dict(slug='stretching-and-dynamic-mobilization-for-horses-studies', ids=['VET-QA-0783','VET-QA-0784','VET-QA-0785'], urgent=False,
  q='Does stretching lengthen a horses stride, is six days a week better than three, and can dynamic mobilization build the multifidus?',
  title='Stretching and Dynamic Mobilization for Horses: Studies',
  meta='In 18 horses, passive stretching did not lengthen the trot stride, and six days a week gave lower joint motion than three. Dynamic exercises grew the multifidus',
  short='In an 18-horse study, eight weeks of passive stretching did not significantly change trot stride length, and six days a week produced some lower joint ranges of motion than three days. Studies of dynamic mobilization exercises reported a larger multifidus muscle in horses on box rest and in racehorses in training.',
  body='''<h2>Passive stretching and stride length (18 horses)</h2>
<p>A study at Myerscough College in England (Rose and colleagues, The Veterinary Journal, 2009) divided 18 horses into three groups. One group got passive stretches six days a week, one three days a week for eight weeks, and a control group got ten minutes of human contact a day without stretches. All were trotted in hand and measured every two weeks. Stretching had no significant effect on stride length.</p>
<h2>Six days versus three days</h2>
<p>The authors found significant differences in range of motion between treatments in the shoulder, stifle and hock, which they said suggested some negative biomechanical effects of stretching six days a week. Horse Illustrated reported that the three-day group had higher range of movement than the other horses. The authors suggested daily stretching may be too intensive and cause delayed onset muscle soreness, and called for further study of frequency. Eighteen horses with one handler is a small study, so it shows more stretching is not automatically better, not what the best amount is.</p>
<h2>Dynamic mobilization and the multifidus</h2>
<p>Dynamic mobilization exercises (DME) are guided movements such as neck flexions and lateral bends. In a study published in Equine Veterinary Journal in 2011, three months of DME increased cross-sectional area and left-right symmetry of the multifidus muscles in the caudal thoracic and lumbar spine, and the authors suggested DME may help horses whose multifidus has atrophied from back pain. A University of Plymouth thesis reported that DME significantly increased multifidus size in Thoroughbred racehorses in training, with no significant change in controls. A 2025 study in 14 sedentary horses reported that eight weeks of daily DME improved activity and stride parameters measured by accelerometry. Larger muscle size shows a change in the muscle, not that back pain has resolved.</p>
<h2>What the sources do not cover</h2>
<p>I did not find a source for a single stretching routine suiting every injury or for how a routine should vary by injury type, so ask your veterinarian before stretching an injured horse. I also did not confirm the horse count or riding status in the 2011 study. See <a href="/qa/therapies/massage-for-horses-what-studies-show/">massage studies</a>.</p>''',
  src=['strrose','strrosehi','strroseabs','strdme','strtabor','strsaitua'], rel=['massage-for-horses-what-studies-show','water-treadmill-for-horses-what-studies-show']),

 dict(slug='water-treadmill-for-horses-what-studies-show', ids=['VET-QA-0692','VET-QA-0803','VET-QA-0804','VET-QA-0805','VET-QA-0807'], urgent=False,
  q='What do studies show about water treadmill depth, workload, back movement, fitness and session length for horses?',
  title='Water Treadmill for Horses: What Studies Show',
  meta='Water height changed workload more than speed in 15 horses. An 18-day trial raised peak oxygen use in six horses but not in three dry-treadmill controls.',
  short='On a water treadmill workload depends on water height and speed, with height mattering more in a 15-horse study. Water depth also changed back and pelvic movement. In a small trial, six horses raised peak oxygen consumption after 18 days while three dry-treadmill controls did not. A consensus guide says sessions are tailored, not standard.',
  body='''<h2>Depth and workload (15 horses)</h2>
<p>Water treadmill workload is a function of water height and belt speed. In a randomized study of 15 Quarter Horses, water height and its interaction with speed significantly affected oxygen consumption, tidal volume and heart rate, all peaking at the highest level and speed tested (water at the stifle, 1.39 m/s). Water height had a greater effect than speed, and the conditions were low-intensity exercise overall. Buoyancy reduces weight-bearing, but muscles also work harder moving through water, so deeper water is not automatically easier. Estimates of weight reduction vary: the Greco-Otto paper cites 10 to 30 percent depending on depth, and The Horse reports about 75 percent at hip level.</p>
<h2>Depth and back movement</h2>
<p>Nankervis and colleagues used a within-subject crossover design in healthy horses and found water depth modified back kinematics. A 2022 study (Tranquille and colleagues) of horses walking at 1.6 m/s found that limb movement responded to increasing depth until a threshold, after which the response levelled off and pelvic roll increased. More movement is a measured response, not proof of pain relief, and no single best depth is established.</p>
<h2>Fitness (9 Thoroughbreds)</h2>
<p>In a randomized trial of nine unfit Thoroughbreds, six horses worked daily for 18 days in stifle-height water and three worked on the treadmill without water. Peak oxygen consumption on a racetrack test rose 16.1 percent in the water group (P = 0.03) and did not change in the dry group. With three controls, this is a small result for that protocol.</p>
<h2>Session length</h2>
<p>An international consensus paper says sessions are tailored to the individual horse and goals by altering frequency, duration, water depth and belt speed. It does not give one standard session length, so a provider package or a research schedule does not fit every horse.</p>
<h2>Treadmill compared with pools</h2>
<p>Pools used for swimming have a depth of at least 12 feet to ensure complete buoyancy, and horses use their front legs for balance and push with the hind legs, according to the UC Davis Horse Report. A water treadmill uses water depth to set how much weight is carried. See <a href="/qa/therapies/swimming-for-horses-what-studies-show/">swimming studies</a>.</p>
<h2>Cold spa baths</h2>
<p>A 2001 case series reported on 27 horses with lower leg injuries treated in hypertonic cold-water spa baths at 5 to 9 C. All but two that went back into training returned to compete within six months without re-injury. With no control group, it cannot show the baths caused the recovery.</p>
<h2>What the sources do not cover</h2>
<p>I did not find the working group user guide text on staff training and handler numbers, so this page makes no claim there.</p>''',
  src=['wtgreco','wtvo2','wtnank','wttranq','wtconsensus','wthorse','wtucd','wtspa'], rel=['swimming-for-horses-what-studies-show','stretching-and-dynamic-mobilization-for-horses-studies']),

 dict(slug='swimming-for-horses-what-studies-show', ids=['VET-QA-0787','VET-QA-0788','VET-QA-0789'], urgent=False,
  q='Is swimming gentle exercise for horses, does it take joints through full range of motion, and is it suitable for back or neck problems?',
  title='Swimming for Horses: What Studies Show',
  meta='In five fit horses free swimming was submaximal but mainly aerobic effort. Swimming gave smaller carpus and fetlock motion than passive mobilization.',
  short='A study of five fit Arabian endurance horses found free swimming was submaximal, primarily aerobic exercise, not inactivity. In 11 horses, carpus and fetlock ranges of motion were smaller during swimming than during passive mobilization, while elbow range did not differ. Some horses swim in an inverted posture, so neck, back or hip injuries call for caution.',
  body='''<h2>Workload (5 horses)</h2>
<p>Swimming has long been used empirically for rehabilitation and conditioning, but the effort was unknown. In a 2024 study of five fit Arabian endurance horses swimming untethered in a 100 m indoor pool, oxygen consumption averaged 43.2 ml/(kg.min) and heart rate 178 bpm, with post-exercise lactate about 1.5 mmol/L. The authors concluded free swimming is a submaximal, primarily aerobic exercise, with a distinctive breathing pattern that includes a short apnea on entering the water. Water support is not the same as easy work. The study does not give a safe duration or suit other horses.</p>
<h2>Joint motion (11 horses)</h2>
<p>A forelimb study of 11 elite endurance horses swimming in a 100 m pool compared joint angles with passive mobilization overground. Carpus and fetlock range of motion was significantly smaller during swimming, and elbow range did not differ. The carpus had the greatest range of the joints during swimming. The authors suggested swimming may suit horses where a large elbow range with moderate carpus and fetlock extension is wanted, so swimming is not a substitute for every stretch.</p>
<h2>Neck, back and hip problems</h2>
<p>The Horse reports that swimming can produce extreme ranges of motion in the hind end (hip, stifle, hock) and that many horses adopt an inverted posture, especially when entering the water, so caution should be used for horses with neck, back or hip injuries. Whether swimming suits a horse is a question for a veterinarian or rehabilitation professional.</p>
<h2>What the sources do not cover</h2>
<p>I did not find the swimming guide text on sedation or on water hygiene and skin, so this page makes no claim on those. See <a href="/qa/therapies/water-treadmill-for-horses-what-studies-show/">water treadmill studies</a>.</p>''',
  src=['swleg','swsanto','wthorse'], rel=['water-treadmill-for-horses-what-studies-show']),
])
HELD.update({
 'VET-QA-0782':'stretching: passive vs dynamic definitions not directly sourced',
 'VET-QA-0786':'stretching: no source for routine-by-injury guidance',
 'VET-QA-0806':'water treadmill: working-group user-guide staffing text not seen',
 'VET-QA-0790':'swimming: Equine Hydrotherapy swimming guide text on sedation not seen',
 'VET-QA-0693':'hydrotherapy: swimming guide text on water microbes/skin not seen',
})

S.update({
 'cticeboot': ('Journal record on AJOL — Effects of a commercially available gel ice boot on equine limb surface temperature measured by thermography (six sport horses)', 'https://ajol.info/index.php/ovj/article/view/165483/154942'),
 'ctcont48': ('Prolonged, continuous distal limb cryotherapy in the horse (four Standardbreds, 48 hours; abstract record)', 'https://madbarn.com/research/prolonged-continuous-distal-limb-cryotherapy-in-the-horse'),
 'ctkaneps': ('The Horse — Hot and cold therapy (A. Kaneps, AAEP presentation on tissue temperature changes)', 'https://thehorse.com/?p=5356'),
 'ctcontrast': ('Equine Veterinary Journal 2020 — Contrast therapy: tissue heating and cooling properties within the equine distal limb (Haussler et al.; abstract record)', 'https://madbarn.com/research/contrast-therapy-tissue-heating-and-cooling-properties-within-the-equine-distal-limb'),
 'ctcontrasteq': ('EquiManagement — Contrast therapy for musculoskeletal injuries of the equine distal limb (summary of the Haussler study)', 'https://equimanagement.com/articles/contrast-therapy-for-musculoskeletal-injuries-of-the-equine-distal-limb'),
 'ctncsu': ('NC State University news — EQ Press pneumatic compression pilot study in healthy horses (lymphoscintigraphy)', 'https://news.ncsu.edu/?p=543584'),
 'ctbandage': ('Equine Veterinary Journal 2017;49(3):329-333 — Measurement of distal limb sub-bandage pressure over 96 hours in horses (Canada et al.; abstract record)', 'https://searchworks.jioinstitute.edu.in/articles/cmedm__27289022'),
 'ctbandagemrcvs': ('MRCVSonline — Study recommends changing compression bandages every four days', 'https://mrcvs.co.uk/en/news-story.php?id=14960'),
})
PAGES.extend([
 dict(slug='ice-boots-contrast-and-compression-for-horses-studies', ids=['VET-QA-0665','VET-QA-0666','VET-QA-0673'], urgent=False,
  q='What do studies show for ice boots, contrast hot-cold therapy and pneumatic compression in horses?',
  title='Ice Boots, Contrast and Compression for Horses: Studies',
  meta='An ice boot cooled the skin about 6 C in six horses, but tendon temperature was not measured. Contrast and pneumatic compression studies used healthy horses.',
  short='In a six-horse study an ice boot cooled the leg surface about 6.3 C for roughly 15 minutes, measured by thermography, not in the tendon. A contrast therapy device changed tissue temperatures but was not tested on injuries. A pneumatic compression pilot sped lymph movement in six healthy horses.',
  body='''<h2>Ice boots and surface temperature (6 horses)</h2>
<p>A study of six healthy sport horses (aged 4 to 19) applied a commercial gel ice boot to one foreleg for 20 minutes after a standardized lunge routine, using the other leg as an untreated control. Thermal images of the cannon bone region showed the treated leg was on average 6.3 C cooler than the control right after the boot came off, and the difference returned to zero in about 15 minutes on average, not 20. Infrared imaging measures the surface only, so the study shows skin cooling, not tendon temperature, and it did not assess swelling, inflammation or injury. Do not read a colder-looking leg as a cold tendon.</p>
<p>Other cooling studies report different pictures. Four Standardbreds had an ice and water slurry applied to a forelimb continuously for 48 hours, and the authors concluded it was a safe and effective way to cool the distal limb. A presentation by Andris Kaneps reported ice water immersion produced the greatest tissue temperature changes compared with warm water hosing and commercial packs, which caused smaller changes.</p>
<h2>Contrast (hot and cold) therapy</h2>
<p>Haussler and colleagues (Equine Veterinary Journal, 2020) tested a contrast therapy device that alternates cold and heat through three thermal cycles, recording temperatures in the distal limb. The device cooled and heated tissues at the measured depths, but according to an EquiManagement summary it did not reach target temperatures within the deep digital flexor tendon consistently, and the probes were placed in tissue around the tendons, not in them. The authors described the usefulness of contrast therapy in equine rehabilitation as largely unknown, so this is a temperature study, not proof that alternating heat and cold heals tendon injuries faster.</p>
<h2>Pneumatic compression (6 horses)</h2>
<p>NC State researchers gave six healthy Thoroughbreds a lymphatic tracer injection twice, once with EQ Press pneumatic compression on the front limbs and once without, in randomized order. The tracer reached the upper-limb lymph node within 60 minutes in all treated horses and in only one control. The study was a pilot in healthy horses, and the researchers want to test horses with lymphedema, so it does not show a cure for lymphatic swelling.</p>
<h2>Bandage pressure</h2>
<p>A Kansas State study measured pressure under bandages in healthy horses: a compression bandage kept high pressure for 96 hours and a polo wrap kept it for 24 hours. The researchers recommended changing a compression bandage about every four days if there is no other reason to change it, and wounds or swelling may need more frequent changes.</p>
<h2>What the sources do not cover</h2>
<p>I did not read the results of the 2025 studies comparing cold-compression systems, ice boots and standing bandages, the study of icing and lameness, continuous cooling for laminitis, or heat therapy contraindications, so this page makes no claims about them. See <a href="/qa/therapies/shockwave-safety-contraindications-and-masking-pain/">shockwave safety and masking pain</a>.</p>''',
  src=['cticeboot','ctcont48','ctkaneps','ctcontrast','ctcontrasteq','ctncsu','ctbandage','ctbandagemrcvs'], rel=['water-treadmill-for-horses-what-studies-show']),
])
HELD.update({
 'VET-QA-0662':'cold/compression: 2025 six-horse tendon-cooling results not readable (PubMed fetch failed)',
 'VET-QA-0663':'cold/compression: standing-bandage tendon temperature results not readable',
 'VET-QA-0664':'compression: pneumatic vs ice boot distinction not directly sourced',
 'VET-QA-0670':'cryotherapy: 2025 eight-horse lamellae cooling study not located',
 'VET-QA-0671':'cryotherapy: 2020 evidence summary on digital hypothermia not located',
 'VET-QA-0672':'cryotherapy: ten-horse analgesia results not readable (PMC bot check)',
 'VET-QA-0677':'heat: clinical review on heat contraindications not located',
})

S.update({
 'esucd': ('UC Davis Center for Equine Health Horse Report — Equine Rehabilitation (electrical stimulation overview)', 'https://cehhorsereport.vetmed.ucdavis.edu/node/1186'),
 'essmart': ('SmartPak — Electro-Stimulation Therapy for Horses (A. Kaneps, DVM, PhD, updated March 2024)', 'https://www.smartpakequine.com/learn-products/electro-stimulation-therapy-e-stim-for-horses'),
 'esthehorse': ('The Horse — Electrotherapy Devices for Equine Veterinary Use', 'https://thehorse.com/121224/electrotherapy-devices-for-equine-veterinary-use/'),
 'esaaep': ('AAEP Proceedings 2019 — paper discussing TENS mechanisms and evidence', 'https://pubs.aaep.org/0A4370h/65thAnnCon2019/html/305.html'),
 'essr': ('Systematic review of complementary and alternative veterinary medicine in sport and companion animals: electrotherapy (AI-generated summary on Mad Barn)', 'https://madbarn.com/research/a-systematic-review-of-complementary-and-alternative-veterinary-medicine-in-sport-and-companion-animals-electrotherapy'),
 'esnmes': ('Journal of Equine Veterinary Science 2022;113:103934 — Effectiveness of NMES and dynamic mobilization exercises on equine multifidus cross-sectional area (Gómez Lucas et al.; abstract record)', 'https://repositorio.uax.es/handle/20.500.12080/44872'),
 'esfes': ('Journal of Equine Veterinary Science 2020;95:103255 — Functional Electrical Stimulation (FES) and the effect on equine multifidi asymmetry (abstract record)', 'https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_2467616554'),
 'esfesvpn': ('Veterinary Practice News — Research supports use of FES to ease back pain in horses (2017 AAEP presentation report)', 'https://www.veterinarypracticenews.com/?p=17930'),
 'cskanik': ('Acta Veterinaria Brno 2017;86:75-84 — Adapting craniosacral therapy to treat horses (Kanik, Augustyn, Tombarkiewicz)', 'https://actavet.vfu.cz/media/pdf/actavet_2017086010075.pdf'),
 'csvpn': ('Veterinary Practice News — Craniosacral Controversy', 'https://www.veterinarypracticenews.com/?p=7452'),
 'osomt': ('Acta Veterinaria Brno 2025;94:87-95 — Pilot study on the influence of osteopathic manual therapy on cortisol and testosterone concentrations in horses', 'https://actavet.vfu.cz/media/pdf/actavet_2025094020087.pdf'),
 'osifce': ('IFCE Equipedia — Osteopathic treatment in equestrian sport', 'https://equipedia.ifce.fr/en/equipedia-the-universe-of-the-horse-ifce/riding/the-rider/physical-condition/osteopathic-treatment-in-equestrian-sport'),
 'osreview': ('Animals 2021;11:2787 — review of mobilization and manipulation techniques in dogs and horses', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8532674'),
 'oscranial': ('Acta Veterinaria Brno 2022;91:347 — Effectiveness of cranial osteopathy therapy on nociception in equine back evaluated by pressure algometry', 'https://actavet.vfu.cz/media/pdf/actavet_2022091040347.pdf'),
 'osthesis': ('Universitat Autònoma de Barcelona doctoral thesis abstract (2024) — Osteopathic single manipulation of the sacroiliac joint and lower cervical spine', 'https://portalrecerca.uab.cat/en/studentTheses/osteopathic-single-manipulation-of-the-sacroiliac-joint-and-lower-2/'),
})
PAGES.extend([
 dict(slug='tens-and-nmes-for-horses-what-they-are-and-the-evidence', ids=['VET-QA-0674','VET-QA-0676','VET-QA-0791'], urgent=False,
  q='What is the difference between TENS and NMES for horses, and what does the evidence show?',
  title='TENS vs NMES for Horses: What the Evidence Shows',
  meta='TENS targets pain signals and NMES contracts muscle. A UC Davis overview says horse evidence for TENS is limited, and no single protocol is established.',
  short='TENS is aimed at reducing pain signals; NMES is aimed at making muscles contract. A UC Davis overview says human evidence for TENS is well developed but horse evidence is limited. The sources read do not set one protocol, so settings belong to the treating veterinarian or rehabilitation clinician.',
  body='''<h2>Two different tools</h2>
<p>A SmartPak article by veterinary surgeon Andris Kaneps describes TENS as a low-voltage current meant to partly block pain-signal pathways, and describes NMES as electrical impulses that activate muscle groups. A UC Davis rehabilitation overview likewise describes electrostimulation for pain relief and says NMES, sold as functional electrical stimulation (FES) units, is used to contract large muscles. Because the two aim at different things, results for one do not carry over to the other.</p>
<p>Proposed pain-relief explanations for TENS include blocking pain signals at the spinal cord and triggering release of the body’s own opioid-like chemicals. The sources discussing these ideas describe them as mechanisms proposed largely from human work, and I did not read a horse study that tested them.</p>
<h2>Is TENS proven in horses?</h2>
<p>No. The UC Davis overview says use in humans is well researched but evidence for use in horses is limited. A Mad Barn page summarizing a systematic review of equine electrotherapies counts five TENS papers among 41 included, and the part of its conclusion I could read says current scientific evidence was not sufficient to endorse use. That summary is AI-generated and was cut off, so treat it as a pointer to the original review, not a verdict.</p>
<h2>Settings and session length</h2>
<p>None of the sources I read set a single protocol for all horses or conditions. The two equine studies on <a href="/qa/therapies/nmes-and-fes-for-horses-back-muscle-studies/">NMES and FES</a> used different session schedules from each other, so one study’s schedule is not a standard. Kaneps states that electrostimulation should be given by a trained practitioner such as the supervising veterinarian or a rehabilitation therapist. Ask for the device, electrode placement, settings, session length and the plan for re-checking to be written down.</p>
<h2>What the sources do not cover</h2>
<p>I did not find a source I could read on skin irritation from electrode pads, device-specific safety, or conditions where electrical stimulation should be avoided, so this page makes no claims about them. A small Iranian field study of TENS for chronic tendon-sheath inflammation exists, but I read only part of its abstract and did not use it. See also <a href="/qa/therapies/massage-for-horses-what-studies-show/">massage for horses</a>.</p>''',
  src=['esucd','essmart','esthehorse','esaaep','essr'], rel=['chiropractic-for-horses-what-studies-show']),
 dict(slug='nmes-and-fes-for-horses-back-muscle-studies', ids=['VET-QA-0748','VET-QA-0749'], urgent=False,
  q='Can NMES or FES change back muscles in horses, and can it replace exercise?',
  title='NMES and FES for Horses: Back Muscle Studies',
  meta='A 24-horse controlled study found FES improved multifidus symmetry on ultrasound. A small study compared NMES with exercises. Neither shows a pain cure.',
  short='In a controlled study of 24 horses, 12 horses given FES showed better left-right symmetry of the multifidus muscle on ultrasound than 12 untreated horses. A separate 8-horse study compared NMES with exercises. Neither study shows NMES replaces rehabilitation exercise or cures back pain.',
  body='''<h2>FES and multifidus symmetry (24 horses)</h2>
<p>A controlled study in the Journal of Equine Veterinary Science (2020) gave 12 horses 24 bilateral FES treatments over the thoracolumbar region across 8 weeks, and followed 12 other horses that received none. Ultrasound measured the cross-sectional area of the multifidus muscle at seven levels, and all measurements were blinded for evaluation. Left-right asymmetry improved significantly at all seven levels after FES, the control horses showed no improvement, and the group difference was statistically significant. The change came from a mix of larger, smaller and unchanged muscle areas on each side, so it is a change in symmetry, not simply bigger muscles.</p>
<p>The authors suggest the protocol could improve spinal function and help reduce back pain. The abstract I read reports symmetry measurements, and I did not see back-pain outcomes in it. A report of the 2017 conference presentation says the 12 treated horses were retired, only two of them for back problems, and none of the 24 had been ridden for two months. The presenter, Sheila Schils, is a principal of EquiNew, a company that sells equine therapy devices. This supports the symmetry finding under that protocol, not a cure for back pain in ridden horses.</p>
<h2>NMES compared with exercises (8 horses)</h2>
<p>A study in the same journal (2022) compared NMES with dynamic mobilization exercises in eight adult horses, four per group, over seven weeks. The NMES group had their back muscles stimulated for several minutes per session, four days a week. The exercise group moved the chin to set positions in flexion and bending exercises, and the multifidus was measured by ultrasound at three spinal levels. I could not read the results section, so this page does not report them. A SmartPak article by Andris Kaneps summarizes the study as showing a larger muscle-area increase with NMES than with the exercises.</p>
<h2>Can NMES replace stretches or exercises?</h2>
<p>The study did not test that. It compared separate NMES and exercise groups, measured muscle size, and did not evaluate a full rehabilitation program, so it does not show NMES can stand in for exercises such as chin-to-position stretches or ridden work. See <a href="/qa/therapies/stretching-and-dynamic-mobilization-for-horses-studies/">stretching and dynamic mobilization</a> and <a href="/qa/therapies/tens-and-nmes-for-horses-what-they-are-and-the-evidence/">TENS vs NMES</a>.</p>
<h2>What the sources do not cover</h2>
<p>I did not read results for lameness, pain scores or ridden performance after NMES or FES, and I did not read any study comparing devices. Both studies were small.</p>''',
  src=['esfes','esfesvpn','esnmes','essmart'], rel=['stretching-and-dynamic-mobilization-for-horses-studies']),
 dict(slug='craniosacral-therapy-for-horses-what-the-evidence-shows', ids=['VET-QA-0667','VET-QA-0668','VET-QA-0669'], urgent=False,
  q='What is craniosacral therapy for horses, and is there evidence it works?',
  title='Craniosacral Therapy for Horses: What the Evidence Shows',
  meta='The main equine craniosacral paper is a 62-horse case series with no control group, so it cannot show the therapy works or that images show energy release.',
  short='Craniosacral therapy uses very gentle holds meant to balance cerebrospinal fluid movement. The main equine paper describes 62 horses treated by one practitioner with no control group and no blinding, so it cannot show that craniosacral therapy treats lameness or behavior problems.',
  body='''<h2>What it is</h2>
<p>A 2017 paper in Acta Veterinaria Brno describes craniosacral therapy as a very gentle manual technique derived from osteopathy, aiming to balance fluctuation of cerebrospinal fluid through holds that let the body release tension in tissues. Thirteen holds were described for horses, adapted from human practice. That explanation is the practitioners’ proposal. The sources I read did not show that the therapy changes cerebrospinal fluid flow in horses. Veterinary Practice News reported that studies in people found examiners rarely agree on craniosacral findings and that no scientific evidence demonstrated treatment effectiveness.</p>
<h2>What the equine paper is</h2>
<p>The paper is a descriptive case series of 62 horses with varied disorders, with 241 treatments in total. It had no untreated or sham comparison group, and it does not describe randomization or blinding. The first author performed the treatments and also assessed outcomes. Each condition was scored on a 0 to 3 scale from no improvement to complete healing, using owner history, veterinary opinion and the practitioner’s records. Results are counts per condition. Outcomes for lameness were spread across the scale. With this design, improvement cannot be separated from natural recovery, other veterinary care, owner expectations or practitioner bias, so the paper does not show craniosacral therapy treats lameness or behavior problems.</p>
<h2>Thermal images and “energy cysts”</h2>
<p>The paper presents thermography (infrared surface-temperature images) for two illustrative cases, with no temperature values or statistics reported. It uses the concept of an energetic cyst, described as energy stored in connective tissue after injury, which is said not to show on ultrasound or X-ray, and it interprets one hock image as such a cyst unwinding. That interpretation was not independently validated. A thermal image shows surface temperature only, and temperature changes have other possible explanations, so the images do not prove stored trauma or an energy cyst was released.</p>
<h2>What the sources do not cover</h2>
<p>I did not find a controlled trial of craniosacral therapy in horses. For related manual therapies see <a href="/qa/therapies/osteopathy-for-horses-what-studies-show/">osteopathy</a> and <a href="/qa/therapies/chiropractic-for-horses-what-studies-show/">chiropractic</a>.</p>''',
  src=['cskanik','csvpn'], rel=['massage-for-horses-what-studies-show']),
 dict(slug='osteopathy-for-horses-what-studies-show', ids=['VET-QA-0750','VET-QA-0752'], urgent=False,
  q='What is osteopathy for horses, and do hormone changes show it treats disease?',
  title='Osteopathy for Horses: What Studies Show',
  meta='A 38-stallion randomized pilot found cortisol and testosterone changed after osteopathy, but pain and function were not measured, so disease relief is unproven.',
  short='Osteopathy is a hands-on manual therapy aimed at movement and balance. A randomized pilot in 38 stallions found cortisol and testosterone changed after osteopathic treatment, but it did not measure pain or function, so hormone changes do not show it treats disease.',
  body='''<h2>What it is</h2>
<p>The French equestrian institute IFCE describes osteopathy as a manual therapy aiming to restore natural body balance, treating the patient as a whole and keeping body parts as mobile as possible. A 2021 review of mobilization and manipulation techniques in dogs and horses included 13 equine papers and found the quality of evidence varied widely for treating pain, stiffness and muscle tightness. Techniques and practitioners differ, so evidence for one technique or body region does not establish that every service works.</p>
<h2>Hormone study (38 stallions)</h2>
<p>A 2025 pilot in Acta Veterinaria Brno enrolled 38 Thoroughbred stallions from one stable and split them into a treatment group of 19 and a control group of 19 that received regular handling. Treatment was given on days 0, 14 and 28, with blood drawn before, right after and one hour after. Cortisol dropped after treatment and stayed lower on days 14 and 28, while testosterone fell right after the first treatment and was higher than in controls on days 14 and 28. The record that prompted this page calls the horses healthy. The paper excluded horses with lameness or back pain, but all 38 had restricted joint movement on examination.</p>
<p>The study had no sham group, the therapist could not be blinded, only stallions were studied, and pain and physical function were not measured. The authors themselves say the link between hormone changes and health benefits is unproven, so these results do not show osteopathy treats a disease, heals tissue or improves performance.</p>
<h2>Other work seen</h2>
<p>A 2022 study of cranial osteopathy in 32 Thoroughbreds (16 with back pain, 16 without) reported raised pressure-pain thresholds at many measured points after treatment. A 2024 Barcelona thesis abstract on single manipulations reported reduced back and sacroiliac pain and small gait changes lasting at least 15 days, but it does not state the number of horses or whether allocation was randomized, and notes small control groups. Neither is used as proof here.</p>
<h2>What the sources do not cover</h2>
<p>I could not confirm the details of a 2025 randomized sacroiliac trial, so this page makes no claim about it. See <a href="/qa/therapies/craniosacral-therapy-for-horses-what-the-evidence-shows/">craniosacral therapy</a> and <a href="/qa/therapies/chiropractic-for-horses-safety-and-limits/">chiropractic safety and limits</a>.</p>''',
  src=['osomt','osifce','osreview','oscranial','osthesis'], rel=['chiropractic-for-horses-what-studies-show']),
])
HELD.update({
 'VET-QA-0747':'NMES 8-horse study: results and the one-level exception not readable (repository fetch needed approval)',
 'VET-QA-0751':'osteopathy: 29-horse randomized sacroiliac trial not located; thesis abstract gives no horse count or randomization',
 'VET-QA-0675':'electrical stimulation: skin irritation from electrode pads not sourced',
})

S.update({
 'pdfda': ('FDA — How FDA Regulates Animal Devices', 'https://www.fda.gov/animal-veterinary/animal-health-literacy/how-fda-regulates-animal-devices'),
 'pdfda2': ('FDA — How FDA Regulates Veterinary Devices (pre-market approval not required)', 'https://www.fda.gov/animal-veterinary/animal-health-literacy/how-fda-regulates-veterinary-devices'),
 'pdmwsafe': ('MagnaWave support center — Is PEMF safe for everyone to use?', 'https://magnawavepemf.zendesk.com/hc/en-us/articles/360054660291-Is-PEMF-safe-for-everyone-to-use'),
 'pdmwimpl': ('MagnaWave support center — Can you use PEMF on animals with stents or metal implants?', 'https://magnawavepemf.zendesk.com/hc/en-us/articles/7849512162701-Can-you-use-PEMF-on-animals-with-stents-or-metal-implants'),
 'pdmwsens': ('MagnaWave support center — How does PEMF show which areas are sensitive?', 'https://magnawavepemf.zendesk.com/hc/en-us/articles/7843854043021-How-does-PEMF-show-which-areas-are-sensitive'),
 'pdmwblank': ('MagnaWave support center — Is MagnaWave PEMF the same as other magnetic therapy blankets and boots?', 'https://magnawavepemf.zendesk.com/hc/en-us/articles/7853216117133-Is-MagnaWave-PEMF-the-same-as-other-magnetic-therapy-blankets-and-boots'),
 'pdmwcert': ('MagnaWave support center — How do I get certified?', 'https://magnawavepemf.zendesk.com/hc/en-us/articles/7840758147597-How-do-I-get-certified'),
 'pdmwhands': ('MagnaWave support center — Does MagnaWave offer hands-on training?', 'https://magnawavepemf.zendesk.com/hc/en-us/articles/7841626230925-Does-MagnaWave-offer-hands-on-training'),
 'pdeqpoise': ('Equi-Poise Therapeutic Works blog (a MagnaWave practitioner) — muscle movement during sessions', 'https://equipoisetherapeuticworks.squarespace.com/blog'),
 'pdbemerpr': ('BEMER press release on Phelps Media Group — BEMER Horse-Set (device disclaimer)', 'https://phelpsmediagroup.com/?p=23009'),
 'pdreddot': ('Red Dot Award — BEMER Horse-Set product description', 'https://red-dot.org/project/bemer-horse-set-45960'),
 'pdreddotvet': ('Red Dot Award — BEMER VET Horse Set product description', 'https://red-dot.org/project/bemer-vet-11495-11492'),
 'pdbemerflyer': ('BEMER Equine Research News flyer (company material; PDF)', 'https://files.constantcontact.com/96ebb4ad401/8598cd9e-f7f0-4996-9c0a-621dcd0463a5.pdf?rdr=true'),
 'pdbemerttouch': ('BEMER equine page hosted by TTouch (company marketing)', 'https://ttouch.com/wp-content/uploads/bemer/equine/index.html'),
 'pdhorse98': ('The Horse — BEMER Ambassadors (sponsored feature on the Horse-Set)', 'https://thehorse.com/?p=98117'),
 'pdvca': ('VCA Animal Hospitals — What is Pulsed Electromagnetic Field therapy?', 'https://vcahospitals.com/know-your-pet/pulsed-electromagnetic-field-therapy'),
 'pdsmartpemf': ('SmartPak — Magnetic Therapy and PEMF for Horses (A. Kaneps, DVM, PhD, updated March 2024)', 'https://smartpakequine.com/learn-products/magnetic-therapy-and-pemf-for-horses'),
 'pdequimgmt': ('EquiManagement — Legislation Update: PEMF Use Restricted to Veterinarians in 3 States', 'https://equimanagement.com/news/legislation-update-pemf-use-restricted-to-veterinarians-in-3-states/'),
 'pdaaep': ('AAEP — Position on Roles of Healthcare Providers in Veterinary Medicine', 'https://aaep.org/resource/position-on-roles-of-healthcare-providers-in-veterinary-medicine/'),
 'pdaaepsup': ('AAEP — Position on Levels of Supervision', 'https://aaep.org/resource/position-on-levels-of-supervision/'),
})
PAGES.extend([
 dict(slug='pemf-devices-for-horses-fda-status-claims-and-practitioners', ids=['VET-QA-0728','VET-QA-0634','VET-QA-0826','VET-QA-0820','VET-QA-0821','VET-QA-0822','VET-QA-0823','VET-QA-0825','VET-QA-0827','VET-QA-0828','VET-QA-0829','VET-QA-0833','VET-QA-0834'], urgent=False,
  q='What should horse owners know about PEMF devices such as BEMER and MagnaWave: FDA status, company claims and practitioners?',
  title='PEMF Devices for Horses: FDA Status, Claims, Practitioners',
  meta='FDA does not require premarket approval for animal devices, so clearance claims do not show a PEMF device works. A company certificate is not a vet license.',
  short='FDA does not require 510(k) or premarket approval for animal devices, so a clearance or registration claim does not show a PEMF device works. BEMER and MagnaWave say their devices are not medical treatment. A company certificate is not a veterinary license, and muscle twitching is not a diagnosis.',
  body='''<h2>FDA status does not show effectiveness</h2>
<p>FDA states that it does not require a 510(k), a premarket approval application or any other pre-market approval for devices intended for animals. It also says manufacturers that make or distribute only animal devices are not required to register their establishments or list their devices, and are exempt from post-marketing reporting. FDA adds that because it does not approve animal devices, labeling may be less developed than for approved animal drugs. Because FDA says it does not approve animal devices, an approval or clearance claim for an animal-only PEMF device is not the same as one for a human device, and neither that claim nor an electrical-safety label shows that a model heals an injury or improves performance. A BEMER flyer describes the Horse-Set as an FDA registered animal medical device; that is the company’s statement, and registration would not show the device works.</p>
<h2>What the companies say these devices are</h2>
<p>BEMER’s own press release says its devices are wellness and fitness systems not intended to diagnose, treat, cure or prevent any disease. MagnaWave’s support center says its machines are not medical machines and do not treat, cure or heal diseases or their symptoms, and that you should ask your veterinarian before using any PEMF machine. Product descriptions and advertised benefits are separate from evidence; see the studies on <a href="/qa/therapies/bemer-for-horses-what-the-studies-show/">BEMER</a> and <a href="/qa/therapies/magnawave-and-pemf-for-horses-what-studies-show/">MagnaWave and PEMF</a>.</p>
<p>Red Dot, a design award, describes the BEMER Horse-Set as a blanket and cuffs with integrated signal controllers, and a BEMER-hosted page describes magnetic coils in the blanket, leg wraps and neck applicator. A BEMER flyer describes a proprietary signal configuration, and the company’s marketing says it is meant to improve small-vessel circulation; a sponsored feature in The Horse says the set grew out of the human product and was adapted for horses. Human-product research or authorization therefore does not automatically show a benefit in horses.</p>
<h2>BEMER is not every PEMF device</h2>
<p>VCA Animal Hospitals notes that PEMF output varies by manufacturer, with different signals and intensities, and advises finding out what signal a device produces and what evidence supports the claims. It also says solid clinical evidence of clear benefit is lacking, with some studies positive and others no different from placebo. A SmartPak article by veterinary surgeon Andris Kaneps takes a more favorable view, saying PEMF has considerable research identifying positive benefits while static magnetic therapy is not yet proven in equine medicine. Those two assessments disagree. I did not find a head-to-head equine trial comparing BEMER with MagnaWave, so no source I read shows one is better.</p>
<h2>PEMF, static magnets and TENS</h2>
<p>Static magnet blankets, pads and wraps carry sewn-in magnets, while PEMF devices pulse a field and <a href="/qa/therapies/tens-and-nmes-for-horses-what-they-are-and-the-evidence/">TENS</a> sends current through skin electrodes. MagnaWave’s FAQ claims its machines do in 10 minutes what blankets do in two to three weeks. I read no study supporting that comparison, and that different technology does not show better results.</p>
<h2>Twitching is not a diagnosis</h2>
<p>MagnaWave’s FAQ explains that muscles twitch in sensitive areas because the pulse bounces off inflammation, lactic acid build-up or scar tissue. A MagnaWave practitioner’s blog says muscle movement is common, is not required for benefit, and is not a reason to raise the power; it says to watch the animal’s comfort. I found no study validating twitching as a way to find injuries, so it does not show where a horse is injured or that tissue is damaged or healthy. An undiagnosed lameness needs a veterinary exam.</p>
<h2>Implants</h2>
<p>MagnaWave says its machines should not be used by anyone with a battery-powered implanted device such as a pacemaker, because magnetic fields can interfere with them. For stents and other metal implants it answers that PEMF can be used on animals, because the field goes around the metal to the tissue around it. These are different situations, and I did not read guidance on use soon after surgery.</p>
<h2>What a practitioner certificate means</h2>
<p>MagnaWave certification is an online, self-paced course with quizzes, plus an optional one-day hands-on session. EquiManagement reports that no state sets education or qualification requirements for PEMF practitioners, and that Missouri, Nebraska and Oklahoma classify PEMF as veterinary medicine, so only licensed veterinarians may provide it (the article gives no year); it says most other states define veterinary medicine broadly enough that PEMF could fall within it. The AAEP position is that an attending veterinarian supervises the healthcare team and decides whether a provider is competent before delegating tasks. A company certificate is therefore not a veterinary license.</p>
<h2>What the sources do not cover</h2>
<p>I could not read manufacturer guidance on use during pregnancy or colic, on soreness after sessions, or on session and machine prices, so this page makes no claims on them. Ask your veterinarian about those before a session.</p>''',
  src=['pdfda','pdfda2','pdmwsafe','pdmwimpl','pdmwsens','pdmwblank','pdmwcert','pdmwhands','pdeqpoise','pdbemerpr','pdreddot','pdreddotvet','pdbemerflyer','pdbemerttouch','pdhorse98','pdvca','pdsmartpemf','pdequimgmt','pdaaep','pdaaepsup'], rel=['magnawave-and-pemf-for-horses-what-studies-show']),
])
for k in ['VET-QA-0628','VET-QA-0629','VET-QA-0631','VET-QA-0634','VET-QA-0820','VET-QA-0821','VET-QA-0822','VET-QA-0823','VET-QA-0825','VET-QA-0721','VET-QA-0724','VET-QA-0725','VET-QA-0726','VET-QA-0728','VET-QA-0826','VET-QA-0827','VET-QA-0828','VET-QA-0829','VET-QA-0833','VET-QA-0834']:
    HELD.pop(k,None)
HELD.update({
 'VET-QA-0727':'MagnaWave: yawning/lowered head as proof of effect: no source found',
 'VET-QA-0830':'MagnaWave: soreness/fatigue manufacturer statement not readable',
 'VET-QA-0831':'MagnaWave: pregnancy guidance not found on manufacturer pages (practitioner pages only)',
 'VET-QA-0832':'MagnaWave: colic guidance not found on manufacturer pages; a practitioner page conflicts',
})

S.update({
 'mhauss': ('Equine Veterinary Journal 40(1):14-20 — Effects of chiropractic, massage and phenylbutazone on spinal mechanical nociceptive thresholds in horses without clinical signs (Haussler et al.; PubMed abstract)', 'https://pubmed.ncbi.nlm.nih.gov/18083655/'),
 'mhaussnews': ('The Horse — Reducing Back Sensitivity (report of the Haussler study at the 2007 AAEP convention)', 'https://thehorse.com/126139/reducing-back-sensitivity/'),
 'mpupil': ('Scientific Reports 2023;13:20881 — Pupillometry to show stress release during equine sports massage therapy (Wild et al.)', 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10682011/'),
 'mbergh': ('Animals 2022;12(11):1440 — Systematic review of complementary and alternative veterinary medicine in sport and companion animals: soft tissue mobilization (Bergh et al.)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9179335'),
 'mberghslu': ('SLU research record — Bergh et al. 2022 systematic review of soft tissue mobilization (conclusion)', 'https://research.slu.se/en/publications/a-systematic-review-of-complementary-and-alternative-veterinary-m-2/'),
 'mvca': ('VCA Animal Hospitals — Veterinary Massage Therapy', 'https://vcahospitals.com/know-your-pet/veterinary-massage-therapy'),
 'mmsd': ('MSD Veterinary Manual — Manual Therapy (complementary and alternative veterinary medicine)', 'https://www.msdvetmanual.com/management-and-nutrition/complementary-and-alternative-veterinary-medicine/manual-therapy'),
 'mohio': ('Ohio Veterinary Medical Licensing Board — Board information on massage therapy for animals', 'https://ovmlb.ohio.gov/news.stm'),
 'cmald': ('Animals 2022;12(20):2845 — The effect of chiropractic treatment on limb lameness and concurrent axial skeleton pain and dysfunction in horses (Maldonado et al.)', 'https://www.pubmed.gov/36290230/'),
 'cmaldfull': ('Animals 2022;12(20):2845 — same study, full text (PMC)', 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9597761/'),
 'ckiss': ('MSD Veterinary Manual — Kissing Spines (Impingement of the Dorsal Spinous Processes)', 'https://www.msdvetmanual.com/musculoskeletal-system/lameness-in-horses/spinal-processes-and-associated-ligaments-in-horses'),
 'ckissmerck': ('Merck Veterinary Manual — Kissing Spines (Impingement of the Dorsal Spinous Processes)', 'https://www.merckvetmanual.com/en-pr/musculoskeletal-system/lameness-in-horses/spinal-processes-and-associated-ligaments-in-horses'),
 'cavcasteps': ('Animal Chiropractic Certification Commission / AVCA — Steps to Certification', 'https://www.animalchiropractic.org/steps-to-cert/'),
 'cavcaforms': ('Animal Chiropractic Certification Commission / AVCA — Certification and Recertification', 'https://www.animalchiropractic.org/forms-and-info/'),
 'cavcavmb': ('AVCA/ACCC presentation to the California Veterinary Medical Board (2025)', 'https://www.vmb.ca.gov/meetings/materials/20250115_16_7.pdf'),
 'cokla': ('Oklahoma State Board of Chiropractic Examiners — Animal chiropractors', 'https://oklahoma.gov/chiropractic/license/animal-chiropractors.html'),
 'cark': ('Arkansas State Board of Chiropractic Examiners — animal chiropractic (statute text, 2026 version)', 'https://healthy.arkansas.gov/wp-content/uploads/ASBCE_VET-CHIRO-WEB-PAGE_08.12.2026.pdf'),
 'cmn': ('Minnesota Board of Chiropractic Examiners — Animal Chiropractic Registration Requirements', 'https://mn.gov/boards/chiropractic-examiners/apply/animal-chiropractic-registration-requirements.jsp'),
 'cucd': ('UC Davis Center for Equine Health — Chiropractic Care for Horses', 'https://ceh.vetmed.ucdavis.edu/node/2941'),
 'caaep': ('AAEP Proceedings 2018 — equine chiropractic treatment paper (sedation)', 'https://pubs.aaep.org/0A4370h/64thAnnCon2018/html/332.html'),
 'caaeppalp': ('AAEP Proceedings 2018 — palpation and joint motion assessment paper', 'https://pubs.aaep.org/0A4370h/64thAnnCon2018/html/329.html'),
 'caz': ('University of Arizona Cooperative Extension — the full equine chiropractic visit (az2110, 2025)', 'https://www.extension.arizona.edu/sites/default/files/2025-01/az2110_2025.pdf'),
})
PAGES.extend([
 dict(slug='massage-for-horses-pressure-pupil-and-toxin-claims', ids=['VET-QA-0733','VET-QA-0735','VET-QA-0736','VET-QA-0739','VET-QA-0740','VET-QA-0744','VET-QA-0745','VET-QA-0746'], urgent=False,
  q='What do massage studies show in horses about pressure sensitivity, pupils, toxins and massage guns, and who should oversee it?',
  title='Massage for Horses: Pressure, Pupil and Toxin Claims',
  meta='Massage raised pressure thresholds in 38 horses without back pain, and pupils shrank in a small study. Neither shows healing or toxin flushing.',
  short='Massage raised back pressure thresholds in healthy horses and shrank pupils in a small owner-assigned study, but neither measures tissue healing. No source I read shows massage flushes toxins or that a massage gun equals hands-on work. A veterinary exam should come before massage for lameness.',
  body='''<h2>Pressure sensitivity (38 healthy horses)</h2>
<p>Haussler and colleagues (Equine Veterinary Journal) measured how much pressure 38 healthy mature horses with no clinical signs of lumbar pain tolerated at seven back sites, then compared chiropractic, massage and phenylbutazone with ridden-exercise and paddock-turnout controls. They concluded that chiropractic treatment and massage increased spinal pressure thresholds in horses without back-pain signs. A report of the study says eight horses received one directed massage from a certified therapist. These horses had no back signs, so the study cannot show how much or how long massage relieves pain in a horse with diagnosed back disease. A higher pressure threshold measures how the horse reacts to applied pressure. It does not show that tissue has healed or that the horse is ready for unrestricted work.</p>
<h2>Pupil size (28 horses)</h2>
<p>A 2023 Scientific Reports study had owners place horses in a massage group (18) or a group standing beside a person for the same time (10). Six massage-group horses were dropped because their pupils could not be traced. Pupil area fell on average by a factor of 0.78 after massage (P = 0.042), and the control change was not significant. The massage group started with pupils about 1.88 times larger than the controls, so the groups were not equal at the start. The authors read the change as a shift toward parasympathetic (calming) activity. Smaller pupils may reflect relaxation, but they do not show a tendon, muscle or other tissue has repaired.</p>
<h2>Toxins, massage guns and schedules</h2>
<p>A systematic review (Animals, 2022) found 11 eligible studies, nine on massage and two on stretching, with high risk of bias in eight and moderate in three. It concluded that the documentation is not of sufficient quality to draw clear conclusions about clinical effect in horses, dogs and cats. I read no horse study that measured toxin removal, so massage flushing toxins is not established. The review notes soft tissue work can be done by hand or with a mechanical device such as a massage gun, but I found no equine study testing a massage gun, so equal benefit is not shown. Findings in the review varied widely, and no source I read sets a monthly or other universal schedule. Ask your veterinarian or therapist for the reason behind any recurring plan.</p>
<h2>Veterinary oversight and credentials</h2>
<p>VCA hospitals say massage used for rehabilitation should be preceded by a veterinary examination and complete diagnosis, and that a non-veterinary massage therapist and the veterinarian must communicate to build a treatment plan. VCA lists situations where massage must not be done, including open or infected wounds, torn muscles, joints with inflammatory arthritis, fever and bleeding disorders; see <a href="/qa/therapies/when-not-to-massage-a-horse/">when not to massage a horse</a>. Massage does not identify the cause of a lameness, so new lameness should be examined first.</p>
<p>A massage certificate is not a veterinary license. The AAEP position is that the attending veterinarian decides whether a provider is competent before delegating tasks. The MSD Veterinary Manual says state laws vary, and some allow massage therapists to treat animals only under a defined level of veterinary supervision. The Ohio veterinary board states that using massage to treat an animal’s medical condition is the practice of veterinary medicine and should be monitored by a veterinarian. Check your own state’s rules. See also <a href="/qa/therapies/massage-for-horses-what-studies-show/">massage for horses: what studies show</a>.</p>
<h2>What the sources do not cover</h2>
<p>I could not confirm a 2026 review on myofascial trigger points and lameness, or any study of myofascial release permanently breaking down scar tissue, so this page makes no claim about them. It also gives no session length or price.</p>''',
  src=['mhauss','mhaussnews','mpupil','mbergh','mberghslu','mvca','mmsd','mohio','pdaaep'], rel=['massage-for-horses-what-studies-show']),
 dict(slug='chiropractic-for-horses-lameness-credentials-and-sedation', ids=['VET-QA-0648','VET-QA-0650','VET-QA-0651','VET-QA-0655','VET-QA-0656','VET-QA-0657','VET-QA-0658','VET-QA-0659','VET-QA-0661'], urgent=False,
  q='Can chiropractic cure lameness or kissing spine, who can legally treat a horse, and what do AVCA certification and sedation mean?',
  title='Chiropractic for Horses: Lameness, Credentials, Sedation',
  meta='A blinded trial found chiropractic improved some lameness scores but not objective ones. State laws differ, and sedation is usually avoided.',
  short='A blinded, controlled trial found chiropractic improved subjective lameness and stiffness scores but gave limited or inconsistent objective results, so cure is not shown. Who may treat varies by state, AVCA certification can be held by a chiropractor or a veterinarian, and chiropractic is usually done without sedation.',
  body='''<h2>Lameness</h2>
<p>A Colorado State blinded, controlled clinical trial (Animals, 2022) studied horses with chronic multi-limb lameness (polo horses) or isolated hind-limb lameness (Quarter Horses). Chiropractic treatment was applied on days 0, 7, 14 and 21, and untreated horses served as controls. Significant effects appeared in subjective hind-limb and whole-body lameness scores and in vertebral stiffness, while effects on objective lameness scores and other measures of spinal pain and dysfunction were limited or inconsistent. The authors said the lack of specific diagnoses, multi-limb lameness and lack of validated outcome measures likely hurt the results. That is some score improvement, not proof chiropractic cures a limb lameness.</p>
<h2>Kissing spines and other conditions</h2>
<p>The MSD Veterinary Manual lists medical management of kissing spines as local steroid injections, shockwave therapy and rehabilitation exercise, with surgery if medical management is ineffective; the parts I read do not mention chiropractic. Its manual-therapy page says chiropractic for neck or back pain, stiffness and poor performance has limited or no data from well-designed studies, and that thick muscle, tendon and ligament layers mean thrusts likely cannot reposition the vertebrae. I found no study showing chiropractic reverses bony kissing-spine changes, and comfort or mobility gains do not show an X-ray finding has gone. Merck notes that kissing spines can also be found in horses with no back pain. The same manual says claims of benefit for a wide range of problems, including organ disorders, lack evidence and that many such conditions may be contraindications. It does not name colic, ulcers or fertility, and I found no study showing chiropractic cures them.</p>
<h2>Who may legally treat a horse</h2>
<p>There is no single national answer. The MSD manual says some states bar non-veterinarians from treating animals and others let human chiropractors or massage therapists do so under defined veterinary supervision. Oklahoma lets a chiropractic physician treat an animal if the board has certified them or if a licensed veterinarian has referred the animal. Minnesota has its own registration requirements for animal chiropractic. Arkansas statute text exempts chiropractors certified by the AVCA or an equivalent; an older copy I saw added immediate veterinary supervision and the 2026 version I read does not. Check your state’s veterinary and chiropractic rules.</p>
<h2>AVCA certification</h2>
<p>The AVCA certification steps start with an approved postgraduate animal chiropractic program, followed by examinations; certification lasts three years and must be renewed. The AVCA describes itself as made up of licensed veterinarians and licensed chiropractors, so a certified person may be either, and certification alone does not make someone a veterinarian. Ask which professional license the person holds. A course attendance certificate is different from this professional certification.</p>
<h2>Examination, schedule and sedation</h2>
<p>A University of Arizona extension guide describes a complete visit as a detailed history, evaluation of the horse moving and standing, adjustments to problem spots and a treatment plan, so an adjustment-only visit does not match it. An AAEP paper describes joint-motion palpation of the spine. No source I read sets a universal monthly adjustment schedule, and the MSD manual calls the evidence limited; the four-session schedule above was a study protocol, not a recommendation.</p>
<p>UC Davis says sedation is not required and is often undesirable. An AAEP paper says chiropractic treatments are usually done without sedation, and occasionally with sedation or anesthesia in extreme cases. A second AAEP paper says that if sedation is needed, its effect on the horse’s responses should be carefully considered. Discuss it with the treating veterinarian. See <a href="/qa/therapies/chiropractic-for-horses-safety-and-limits/">chiropractic safety and limits</a> and <a href="/qa/therapies/chiropractic-for-horses-what-studies-show/">what studies show</a>.</p>
<h2>What the sources do not cover</h2>
<p>I found no source for how soon a horse may be ridden after an adjustment, so this page makes no claim about it, and it gives no prices.</p>''',
  src=['cmald','cmaldfull','ckiss','ckissmerck','mmsd','cokla','cark','cmn','cavcasteps','cavcaforms','cavcavmb','caz','caaeppalp','cucd','caaep'], rel=['chiropractic-for-horses-what-studies-show']),
])
for k in ['VET-QA-0733','VET-QA-0735','VET-QA-0736','VET-QA-0739','VET-QA-0740','VET-QA-0744','VET-QA-0745','VET-QA-0746','VET-QA-0648','VET-QA-0650','VET-QA-0651','VET-QA-0655','VET-QA-0656','VET-QA-0657','VET-QA-0658','VET-QA-0659','VET-QA-0661']:
    HELD.pop(k,None)
HELD.update({
 'VET-QA-0737':'massage: narrative review on fascia/scar not located; the 2026 Frontiers item fetched was a dog study',
 'VET-QA-0738':'massage: 2026 trigger-point lameness review abstract not readable',
 'VET-QA-0660':'chiropractic: riding interval after adjustment: no source found',
 'VET-QA-0843':'massage: session length from one provider; not published',
 'VET-QA-0844':'massage prices: not publishing',
 'VET-QA-0840':'chiropractic prices: not publishing',
})

S.update({
 'lhamblin': ('Dose-Response 2011;9(4):602-618 — Biphasic Dose Response in Low Level Light Therapy: An Update (Hamblin)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3315174'),
 'lhamblin09': ('Dose-Response 2009;7(4):358-383 — Biphasic Dose Response in Low Level Light Therapy (Huang, Hamblin et al.)', 'https://pmc.ncbi.nlm.nih.gov/articles/2790317/'),
 'lmsd': ('MSD Veterinary Manual — Photomedicine Parameters (table)', 'https://www.msdvetmanual.com/multimedia/table/photomedicine-parameters'),
 'lmerck': ('Merck Veterinary Manual — Photomedicine Parameters (table)', 'https://www.merckvetmanual.com/multimedia/table/photomedicine-parameters'),
 'lmech': ('IEEE J Sel Top Quantum Electron 2016 — Proposed Mechanisms of Photobiomodulation or Low-Level Light Therapy (Hamblin)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5215870/'),
 'lledvslaser': ('Photobiomodulation: Lasers vs. light emitting diodes? (review abstract, University of Johannesburg record)', 'https://pure.uj.ac.za/en/publications/photobiomodulation-lasers-vs-light-emitting-diodes/'),
 'lledhome': ('Dentistry Journal 2025;13(2):76 — Photobiomodulation LED devices for home use: design, function and potential, a pilot study', 'https://www.mdpi.com/2304-6767/13/2/76/html'),
 'llawrence': ('Photobiomodulation as Medicine: Low-Level Laser Therapy for Acute Tissue Injury or Sport Performance Recovery (Lawrence and Sorra)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11503318/'),
 'ldrexel': ('Drexel University — Laser Safety: Protective Eyewear', 'https://drexel.edu/facilities/healthsafety/clinical-safety/radsafety/non-ionizing%20radiation/laser%20safety/eyeprotection'),
 'liowa': ('University of Iowa Environmental Health and Safety — Laser Safety Glasses, Not just for Looks', 'https://ehs.research.uiowa.edu/safetymatters-laser-safety-glasses-not-just-looks'),
 'luri': ('University of Rhode Island Radiation Safety — Laser classification and eyewear selection', 'https://web.uri.edu/radiation/wp-content/uploads/sites/2263/Laser-classification-and-eyewear-selection.pdf'),
 'aucd': ('UC Davis Center for Equine Health — Acupuncture in Horses', 'https://ceh.vetmed.ucdavis.edu/node/2936'),
 'ausyd': ('University of Sydney Equine Centre Camden — Equine acupuncture', 'https://www.sydney.edu.au/vet-hospital/equine/routine-health/acupuncture.html'),
 'avt': ('Virginia-Maryland College of Veterinary Medicine — Equine acupuncture', 'https://vth.vetmed.vt.edu/large-animal-services/equine-services/equine-acupuncture.html'),
 'avca': ('VCA clinic page (Delmarva) — Acupuncture', 'https://prd101-cm.vcacanada.com/delmarva/services/alternative-medicine/acupuncture'),
 'acivt': ('Essentials of Veterinary Acupuncture (civtedu.org owner guidance page)', 'https://civtedu.org/veterinary-acupuncture'),
 'amerck': ('Merck Veterinary Manual — Acupuncture in Veterinary Patients (N. Robinson; contraindications)', 'https://www.merckvetmanual.com/therapeutics/integrative-complementary-and-alternative-veterinary-medicine/acupuncture-in-veterinary-patients'),
 'alam': ('Iranian Journal of Veterinary Research 2019;20(1):9-12 — Comparison of first and second acupuncture treatments in horses with chronic laminitis', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6509908'),
 'adn': ('PMC12345582 — controlled study of dry needling on trigger points in 98 horses (algometer pressure thresholds, owner scores)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12345582'),
 'sdaaep': ('AAEP — Position Statement on the Use of Extracorporeal Shockwave Therapy (ESWT)', 'https://aaep.org/resource/position-statement-on-the-use-of-extracorporeal-shockwave-therapy-eswt/'),
 'sdfront': ('Frontiers in Veterinary Science 2025 — Extracorporeal shock wave therapy for equine musculoskeletal disorders: from biological mechanisms to clinical applications', 'https://www.frontiersin.org/articles/10.3389/fvets.2025.1719123/full'),
 'sdreview': ('Equine ESWT review (PubMed abstract) — current technology, evidence and clinical applications in horses', 'https://www.pubmed.gov/36210719/'),
 'sdsr': ('Animals 2022;12(22):3124 — Systematic review of extracorporeal shockwave therapy in sport and companion animals (Boström et al.)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9686741'),
 'sdhorse': ('The Horse — Shock Wave Therapy: uses and benefits', 'https://thehorse.com/1112885/shock-wave-uses-and-benefits/'),
})
PAGES.extend([
 dict(slug='laser-and-led-light-therapy-for-horses-dose-and-safety', ids=['VET-QA-0702','VET-QA-0703','VET-QA-0704','VET-QA-0707','VET-QA-0715','VET-QA-0716','VET-QA-0717','VET-QA-0719','VET-QA-0720'], urgent=False,
  q='What is photobiomodulation for horses, how do laser and LED devices differ, and what dose and eye-safety issues apply?',
  title='Laser vs LED Light Therapy for Horses: Dose and Safety',
  meta='Photobiomodulation uses red or near-infrared light. Watts alone do not define dose, more light is not always better, and eyewear must match the wavelength.',
  short='Photobiomodulation uses red or near-infrared light from lasers or LEDs. Watts alone do not define dose, more light is not necessarily better, and a device’s wavelength, irradiance and area matter. Class 3B and 4 lasers need wavelength-matched eye protection, and ordinary sunglasses are not a substitute.',
  body='''<h2>What photobiomodulation is</h2>
<p>Reviews describe low level light therapy, now called photobiomodulation (PBM), as visible (generally red) or near-infrared light from a laser or LED system, typically between 600 and 1000 nm. The MSD Veterinary Manual says “low level” means light far below the levels that destroy tissue, and that newer high-powered therapy devices delivering power similar to surgical lasers no longer count as low level laser therapy. Therapeutic devices typically use red (630 to 680 nm) or near-infrared (700 to 1100 nm) light. “Cold laser” is another common name for the same approach. A product being labeled PBM does not show it works; for what horse studies found, see <a href="/qa/therapies/laser-and-light-therapy-for-horses-what-studies-show/">laser and light therapy: what studies show</a>.</p>
<h2>Red versus near-infrared</h2>
<p>Visible light spans roughly 400 to 700 nm, so red light can be seen and near-infrared light cannot. Tissue absorbs and scatters different wavelengths differently, and a review describes an optical window from about 650 to 1200 nm where light penetrates best. An invisible beam is not harmless: laser safety guidance covers invisible radiation as well as visible, so you cannot tell by looking whether a device is off or safe.</p>
<h2>Laser versus LED</h2>
<p>Sources disagree on how much the light source matters. One review argues non-coherent LEDs have proved as efficient as lasers at promoting PBM, and another lists LED advantages such as no laser safety considerations and the ability to light a large area at once. A pilot study of five consumer LED devices found a wide range of wavelengths, output power and irradiance. So an LED blanket cannot be assumed equal to a veterinary laser, or inferior to one: you need the exact wavelength, irradiance, area covered and energy delivered, and I read no equine study comparing an LED blanket with a laser.</p>
<h2>Watts are not dose</h2>
<p>Photobiomodulation papers define energy in joules as power in watts multiplied by time in seconds, and irradiance as power per area. The MSD manual says a laser’s power combined with spot size determines power density, and that the specific dose needed to heal tissue and treat pain remains unclear. Delivering a large amount of light to a tiny area increases the risk of excessive heating and tissue burn. Two devices with the same advertised wattage can therefore deliver very different exposures.</p>
<h2>More light is not necessarily better</h2>
<p>A frequently cited review describes a biphasic dose response in which low levels of light stimulate tissue repair better than higher levels. That review found it in cell cultures and some animal experiments, and reported no clinical reports of it. Failures in studies have been attributed in part to too little or too much energy or irradiance, so a longer session or a more powerful beam is not automatically better.</p>
<h2>Eye safety</h2>
<p>University laser safety guidance requires eye protection with Class 3B and Class 4 lasers. Eyewear must be rated for the laser’s wavelength and have adequate optical density, and the rating is printed on the frame. Glasses that look the right color may not stop the beam, so ordinary sunglasses are not a substitute. I did not read equine-specific guidance on protecting the horse or others in the room.</p>
<h2>Regulation and providers</h2>
<p>FDA does not require a 510(k) or premarket approval for animal devices (see <a href="/qa/therapies/pemf-devices-for-horses-fda-status-claims-and-practitioners/">PEMF devices: FDA status</a>), and a cited study supports only the intervention and outcomes it studied. Under the AAEP position, the attending veterinarian decides whether a provider is competent before delegating tasks. Ask about training on the exact device, the laser hazards and the eye protection used.</p>
<h2>What the sources do not cover</h2>
<p>I found no source comparing a red heat lamp with photobiomodulation, and no equine laser provider qualification standard, so this page makes no claims on them. It gives no prices.</p>''',
  src=['lhamblin','lhamblin09','lmsd','lmerck','lmech','lledvslaser','lledhome','llawrence','ldrexel','liowa','luri','pdfda','pdaaep'], rel=['laser-light-therapy-safety-heat-and-device-classes']),
 dict(slug='acupuncture-and-dry-needling-for-horses-sessions-and-soreness', ids=['VET-QA-0618','VET-QA-0619','VET-QA-0620','VET-QA-0621','VET-QA-0623','VET-QA-0841','VET-QA-0801','VET-QA-0802'], urgent=False,
  q='Does acupuncture hurt horses, how long and how many sessions are typical, and what do studies say about soreness and twitches in dry needling?',
  title='Acupuncture and Dry Needling for Horses: Sessions, Soreness',
  meta='Most horses tolerate acupuncture, sessions run about 20 to 60 minutes, and no visit count is fixed. In a 98-horse study, dry needling caused temporary soreness.',
  short='Most horses tolerate acupuncture and sessions run about 20 to 60 minutes, but pain relief does not show healing and no number of visits is universal. In a 98-horse dry needling study, pressure tolerance dropped for up to a day or so before improving, and a twitch response was not shown to prove treatment worked.',
  body='''<h2>Pain relief is not healing</h2>
<p>An acupuncture education page says acupuncture diminishes pain and that owners should follow advice about rest and activity, because pain is the body’s way of slowing an animal down so it can heal. Less pain after a session therefore does not show the injury has repaired or that the horse is cleared for work. I could not read the International Veterinary Acupuncture Society wording behind this question, so I rely on that page.</p>
<h2>Does it hurt?</h2>
<p>UC Davis says acupuncture is well tolerated by most horses. The University of Sydney says the needles are extremely fine, most horses tolerate it very well, and many become relaxed or drowsy. A VCA clinic page says gentle restraint may be needed at the first treatment to minimize discomfort. So most horses accept it, but sources do not say it is always painless.</p>
<h2>When needling may not suit a horse</h2>
<p>The Merck Veterinary Manual says acupuncture is generally regarded as safe when done correctly and with appropriate training, but may be contraindicated if the patient cannot stay still enough for needling to be done safely. It says clotting disorders or immune compromise might be contraindications if needling leads to excessive bleeding or local infection, that in animals with cancer caution should be exercised to avoid tumor areas, and that infected regions of the body surface should not be needled. It adds that although pregnancy is often considered a contraindication, evidence of serious adverse effects is lacking, even in late pregnancy. These are the complications the manual names, so yes, bleeding and local infection are possible in at-risk patients. The Merck text covers veterinary patients generally, not horses specifically. See <a href="/qa/therapies/acupuncture-safety-and-qualifications/">acupuncture safety and qualifications</a>.</p>
<h2>Session length and number of treatments</h2>
<p>UC Davis says a session may take 20 to 60 minutes, with 5 to 30 needles left in place for 5 to 30 minutes depending on the condition; Sydney gives the same 20 to 60 minute range. UC Davis says the number of treatments depends on the nature, severity and duration of the problem, that one treatment may be enough for a very acute condition, and that generally three to five are needed for chronic conditions. A small study in horses with chronic laminitis reported more pain relief with continued treatments, while noting the required number is still controversial for lack of objective evidence. A prepaid package of visits does not show its schedule suits your horse.</p>
<h2>Dry needling: soreness and twitch responses</h2>
<p>A controlled study enrolled 98 horses with trigger points: 66 were needled once a week for three weeks and 32 were left untreated. Treated horses’ pressure thresholds rose over the three weeks, and owner-rated pain and function scores improved, while controls stayed stable. Immediately after needling, thresholds fell, which the authors read as increased sensitivity; it peaked at 24 hours and was back to baseline by 72 hours. The authors called this post-needling soreness but could not reliably separate it from existing pain, because horses cannot report symptoms and no equine equivalent of the human tools exists.</p>
<p>The team deliberately triggered local twitch responses in each session. Their number fell over the three weeks, which the authors linked to the pain reduction, and they note it remains debated whether eliciting them is necessary. A twitch therefore does not prove the treatment worked. See also <a href="/qa/therapies/acupressure-and-dry-needling-for-horses-what-studies-show/">acupressure and dry needling studies</a>.</p>
<h2>What the sources do not cover</h2>
<p>I did not find a readable source on nerve, vessel or organ injury from needling, or on how often any complication occurs in horses, so this page makes no claim about complication rates. It gives no prices.</p>''',
  src=['acivt','aucd','ausyd','avca','amerck','alam','adn'], rel=['acupuncture-safety-and-qualifications']),
 dict(slug='shockwave-for-horses-sedation-side-effects-and-pulse-counts', ids=['VET-QA-0761','VET-QA-0770','VET-QA-0771','VET-QA-0773','VET-QA-0775'], urgent=False,
  q='Is shockwave therapy the same as PEMF or ultrasound, can it cause pain or bruising, why are horses sedated, and does a higher pulse count mean better treatment?',
  title='Shockwave for Horses: Sedation, Side Effects, HISA Rules',
  meta='Shockwave uses acoustic waves, not PEMF. Side effects are usually mild, horses are often sedated, more pulses are unproven, and HISA sets racing limits.',
  short='Shockwave uses acoustic waves, unlike PEMF devices that use electromagnetic fields. The AAEP lists pain, reddening and bruising as usually mild side effects. Horses are often lightly sedated to stay still, and no source I read shows that a higher pulse count gives a better treatment.',
  body='''<h2>Not the same as BEMER, MagnaWave or ultrasound</h2>
<p>The AAEP position statement describes shockwave therapy as a non-invasive treatment that uses acoustic waves to deliver mechanical energy to musculoskeletal tissues. BEMER and MagnaWave are pulsed electromagnetic field products, covered under <a href="/qa/therapies/pemf-devices-for-horses-fda-status-claims-and-practitioners/">PEMF devices</a>, and therapeutic ultrasound has its own page: <a href="/qa/therapies/therapeutic-ultrasound-for-horses-what-studies-show/">ultrasound for horses</a>. These are different modalities, so evidence for one does not transfer to another.</p>
<h2>Pain and bruising</h2>
<p>Yes, they can occur. The AAEP says typical side effects are usually mild and short-lived, including pain, reddening or bruising of the skin, and discomfort during treatment. Serious complications are rare but should be monitored, and the statement describes shockwave as generally considered safe when given by licensed veterinarians. See <a href="/qa/therapies/shockwave-safety-contraindications-and-masking-pain/">shockwave safety and masking pain</a>.</p>
<h2>Why horses are sedated</h2>
<p>A Frontiers in Veterinary Science review says horses are typically given mild sedation in clinical practice to prevent excessive movement. An equine ESWT review lists light sedation and restraint, along with hearing protection for people and horses, among measures for safe use. Sedation is a veterinary decision and is not proof that the treatment is painless, since pain is a listed side effect. I read no source setting one sedation plan for every horse.</p>
<h2>Does a higher pulse count mean a better treatment?</h2>
<p>No source I read shows that. The Horse reports there is a lack of science-based evidence supporting exact protocols, so veterinarians adjust schedules to the patient and the response. A 2022 systematic review found 27 equine studies and described typical treatment as one to three sessions at one- to three-week intervals, and it concluded that the scientific evidence for clinical effects in horses, dogs and cats is limited, with some promising results for short-term pain relief, ligament problems and osteoarthritis. Comparing packages by pulse count alone ignores the device type, energy and target location.</p>
<h2>HISA racing and workout restrictions</h2>
<p>The HISA FAQ says a treated Covered Horse may not race for 30 days after treatment and may not work out for 14 days. The horse goes on the Veterinarians’ List, comes off it automatically after 30 days (no Regulatory Veterinarian observation is needed for that), and all shockwave machines must be registered with HISA. This covers HISA racehorses only. The table of contents of the 2022 HISA Trainer Handbook lists a 30-day limit on racing or breezing, so check the current rule text with your veterinarian or HISA before relying on the workout figure. I did not read rules for other disciplines or tracks.</p>
<h2>What the sources do not cover</h2>
<p>I read the HISA FAQ, not the rule text itself. This page gives no prices.</p>''',
  src=['sdaaep','sdfront','sdreview','sdsr','sdhorse','sdhisa','sdhandbook'], rel=['how-shockwave-therapy-works-and-what-evidence-shows']),
])
for k in ['VET-QA-0702','VET-QA-0703','VET-QA-0704','VET-QA-0707','VET-QA-0715','VET-QA-0716','VET-QA-0717','VET-QA-0719','VET-QA-0720','VET-QA-0618','VET-QA-0619','VET-QA-0621','VET-QA-0623','VET-QA-0841','VET-QA-0801','VET-QA-0802','VET-QA-0761','VET-QA-0770','VET-QA-0771','VET-QA-0773']:
    HELD.pop(k,None)
HELD.update({
 'VET-QA-0705':'laser: red heat lamp vs PBM: no source found',
 'VET-QA-0620':'acupuncture: nerve/vessel/organ injury complications: source not readable',
 
})

S.update({
 'sdhisa': ('HISA — Frequently Asked Questions (shockwave therapy)', 'https://hisaus.org/faqs'),
 'sdhandbook': ('HISA Trainer Handbook v1.01 (2022), table of contents', 'https://kyhbpa.org/wp-content/uploads/2022/07/HISA-Trainer-Handbook-062922-final.pdf'),
 'usr': ('Animals 2022;12(22):3144 — Systematic review of complementary and alternative veterinary medicine: therapeutic ultrasound (Boström et al.; abstract and search excerpts, full text blocked)', 'https://www.pubmed.gov/36428372/'),
 'usrslu': ('Therapeutic ultrasound systematic review, Swedish University of Agricultural Sciences record', 'https://pub.epsilon.slu.se/30039/'),
 'usrtab': ('Therapeutic ultrasound systematic review, Table 2 (equine studies)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9686477/table/animals-12-03144-t002'),
 'vmsu': ('Mississippi State University Extension — Does vibration stimulation offer an effective therapeutic advantage to performance horses?', 'https://extension.msstate.edu/publications/does-vibration-stimulation-offer-effective-therapeutic-advantage-performance-horses'),
 'vberger': ('Middle Tennessee State University thesis (Berger, 2018) — Whole body vibration, bone mineral content and bone metabolism in the stalled horse', 'https://jewlscholar.mtsu.edu/handle/mtsu/5706'),
 'vhulak': ('Middle Tennessee State University thesis (Hulak, 2015) — Whole body vibration and bone density in the stalled horse', 'https://jewlscholar.mtsu.edu/handle/mtsu/4489'),
 'cvetsurg': ('Vet Surg 2025;54(3):470-477 — In vivo effects of cold therapy and bandaging on core temperatures of equine SDFT and DDFT (PubMed abstract)', 'https://pubmed.ncbi.nlm.nih.gov/39996479/'),
 'cvetsurgmb': ('Mad Barn research summary of the 2025 Vet Surg tendon cooling study', 'https://madbarn.com/research/in-vivo-effects-of-cold-therapy-and-bandaging-on-core-temperatures-of-equine-superficial-and-deep-digital-flexor-tendons'),
 'cgameready': ('PMC9796254 — commercial cryotherapy system with intermittent compression, cooling of metacarpal tissue and SDFT in horses', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9796254'),
 'cajvr': ('PubMed 12856767 — rate and degree of SDFT cooling during standard cryotherapy in horses', 'https://pubmed.ncbi.nlm.nih.gov/12856767/'),
 'cpractical': ('Practical Horseman — hot or cold therapy (A. Kaneps, DVM)', 'https://practicalhorseman.com/health/should-i-use-hot-or-cold-therapy/'),
 'cpractical2': ('Practical Horseman — cold treatment or heat treatment question (A. Kaneps, DVM)', 'https://practicalhorsemanmag.com/?p=5255'),
 'cvin': ('VIN news item summarizing K. Haussler comments on heat and cold in The Horse', 'https://WWW.vin.com/doc/?id=9330408'),
 'chi': ('Horse Illustrated — Hot or cold? The methodology behind heat and ice therapy explained (SmartPak veterinarian)', 'https://horseillustrated.com/horse-experts-horse-vet-advice-hot-and-cold-therapy/amp'),
 'cequus': ('Equus — When to use hot vs. cold therapy on equine injuries', 'https://equusmagazine.com/horse-care/when-to-use-hot-vs-cold-therapy-on-equine-injuries-8518'),
 'tbiau': ('Equine Vet J 2022;54(5):973-978 — kinesiology taping of equine abdominal muscles in a tension frame (PubMed abstract)', 'https://pubmed.ncbi.nlm.nih.gov/34719053/'),
 'tbiaufarr': ('American Farriers Journal — Equine abdominal taping can improve a horse’s trot', 'https://www.americanfarriers.com/articles/13454-equine-abdominal-taping-can-improve-a-horses-trot'),
 'tpoles': ('Vet Comp Orthop Traumatol 2025;38(05):A1-A12 — poles and kinesiology tape, rectus abdominis and longissimus dorsi activity (conference abstract, publisher page blocked; read through search excerpt)', 'https://www.thieme-connect.de/products/ejournals/html/10.1055/s-0045-1811998?lang=en'),
 'tpolesdata': ('Mendeley Data record — immediate effect of pole work and kinesiotape on rectus abdominis and longissimus dorsi activity (2026)', 'https://data.mendeley.com/datasets/4z7xxh9jhm'),
 'mjavma': ('JAVMA 2000;217:874-877 — Effect of a static magnetic field on blood flow to the metacarpus in horses (Steyn et al.)', 'https://web.gps.caltech.edu/~jkirschvink/pdfs/HorseMagnet.pdf'),
 'msmartpak': ('SmartPak — Magnetic Therapy and PEMF for Horses', 'https://www.smartpakequine.com/learn-products/magnetic-therapy-and-pemf-for-horses'),
 'mequisearch': ('EquiSearch — Hooves Resist Magnetic Therapies', 'https://equisearch.com/?p=28490'),
 'stequimed': ('EquiMed — Passive stretching in the horse', 'https://www.equimed.com/health-centers/fitness-and-conditioning/articles/passive-stretching-in-the-horse'),
 'stdme': ('EquiMed — Dynamic mobilization exercises for horses', 'https://equimed.com/health-centers/fitness-and-conditioning/articles/dynamic-mobilization-exercises-for-horses'),
 'stdmejevs': ('J Equine Vet Sci 2015;35:888-893 — Gymnastic training and dynamic mobilization exercises', 'https://repositorio.unesp.br/bitstreams/2c2fdb51-a4cf-4a00-a036-06e6e12c25c0/download'),
})
PAGES.extend([
 dict(slug='therapeutic-ultrasound-for-horses-modes-tendons-and-bone-healing', ids=['VET-QA-0793','VET-QA-0795','VET-QA-0798'], urgent=False,
  q='Is therapeutic ultrasound proven for bowed tendons, how do continuous and pulsed modes differ, and do dog bone-healing results apply to horses?',
  title='Therapeutic Ultrasound for Horses: Modes and Evidence',
  meta='A 2022 review found insufficient evidence for tendon and ligament effects. Continuous mode heats more than pulsed, and dog bone results do not carry over.',
  short='A 2022 systematic review found insufficient evidence that therapeutic ultrasound has clinical effects on tendons, ligaments, muscles or joints in horses, dogs, donkeys and cats. Continuous mode heats tissue more than pulsed. Moderate evidence for bone healing came from experimental lesions in dogs, not horses.',
  body='''<h2>Is it proven for a bowed tendon?</h2>
<p>No. A 2022 systematic review in Animals searched studies from 1980 to 2020 and found 24 on dogs, nine on horses, two on donkeys and one on cats. Its authors concluded there is insufficient scientific evidence for favourable effects in conditions affecting tendons, ligaments, muscles and joints in these species, noting that studies were few, most involved small numbers of animals, and many had methodological problems. A table of the equine studies includes a randomized trial in 18 horses with collagen-induced injuries of the superficial digital flexor tendon, so tendon work exists, but the review did not find it sufficient. I read the abstract and search excerpts; the full text was blocked by a browser check.</p>
<h2>Continuous versus pulsed</h2>
<p>The review says therapy may be given in continuous or pulsed mode, with frequency from low (around 40 kHz) to high (up to 3.5 MHz). It reports substantial evidence that continuous ultrasound raises muscle and tendon temperature by up to 5 °C in healthy animals. In one dog crossover study listed in its tables, continuous mode at 1.5 W/cm2 raised tendon temperature by a mean of 3.5 °C and pulsed mode by a mean of 1.5 °C. In horses, a ten-horse before-and-after study listed in its tables measured temperature rises at 3.3 MHz in continuous mode, but I did not read its results. So pulsed mode delivers much less heat than continuous in the one dog comparison I read, and I found no equine mode comparison.</p>
<h2>Do dog bone-healing results apply to horses?</h2>
<p>No. The review reports moderate scientific evidence for enhanced healing in experimental bone lesions in dogs, and says the bone-healing effect needs confirmation in high-quality clinical trials. The abstract lists bone healing among the topics identified but attaches the moderate evidence to dogs, and I did not find an equine fracture study among the sources I read. Experimental lesions made in healthy dogs are also not the same as a fracture in a horse, so a dog result does not show ultrasound will heal a horse’s fracture. See also <a href="/qa/therapies/therapeutic-ultrasound-for-horses-what-studies-show/">therapeutic ultrasound: what studies show</a>.</p>
<h2>What the sources do not cover</h2>
<p>I found no source on ultrasound heating under heavy sedation, so this page makes no claim about it. It gives no prices.</p>''',
  src=['usr','usrslu','usrtab'], rel=['therapeutic-ultrasound-for-horses-what-studies-show']),
 dict(slug='vibration-plates-for-horses-bone-density-and-topline-on-stall-rest', ids=['VET-QA-0814','VET-QA-0815'], urgent=False,
  q='Does a vibration plate build bone density or help a horse keep its topline during stall rest?',
  title='Vibration Plates for Horses: Bone and Topline on Stall Rest',
  meta='Two stalled-horse thesis studies found no bone mineral change from vibration. A small four-vs-four study reported back muscle gains, but it is preliminary.',
  short='Two thesis studies of stalled horses (six per group) found no effect of whole body vibration on bone mineral content. A four-versus-four stall-rest study reported thicker back muscles in vibrated horses, but its authors call it preliminary, and it does not show a vibration plate builds bone density.',
  body='''<h2>Bone density</h2>
<p>Two Middle Tennessee State University theses tested whole body vibration in stalled horses, with 12 horses split six and six. The 2015 thesis (Hulak) compared a vibrated group with stalled controls given light exercise and found no difference in bone mineral content in any of four cortices of the third metacarpal over the study. The 2018 thesis (Berger) reported no treatment effect on bone mineral content or on a bone resorption marker, and its summary concludes there was no influence of vibration if no stalling-related decrease in bone mineral content was seen. A Mississippi State University Extension summary of a separate eight-horse study (four per group, 56 days, TheraPlate 15 minutes twice a day, five days a week) found no difference in dorsal cortical thickness, but reported a larger nutrient foramen (a vessel channel in the bone) in vibrated horses, with the control horses losing about 30 percent of foramen area by days 28 to 56. That summary also mentions another study in which vibration had little impact on bone mineral content. So the evidence I read does not show that a vibration plate builds bone density, and it is small and mixed. See also <a href="/qa/therapies/vibration-plates-hoof-growth-and-bone-opening-studies/">vibration plates: hoof growth and bone studies</a>.</p>
<h2>Topline during stall rest</h2>
<p>In the Mississippi State study, vibrated horses had thicker back muscle measures than controls: longissimus thoracis rose about 8.9 percent while control horses fell about 8.4 percent, and longissimus lumborum rose about 7.7 percent versus about 2.9 percent in controls. The authors concluded the plate may be a viable option for limiting, and possibly reversing, muscle loss during stall rest. With four horses per group, the summary itself says the findings are preliminary. The same summary says an earlier study found no effect on gaskin and forearm circumference. Topline in this context means muscle thickness measured by the researchers, not a visual judgment.</p>
<h2>What the sources do not cover</h2>
<p>The Mississippi State study was read as an extension summary, not the full paper, and the theses as abstracts. I found no comparison of a vibration plate with hand-walking or controlled exercise during rehabilitation. This page gives no dosing or protocol advice; ask the veterinarian managing the stall rest.</p>''',
  src=['vmsu','vberger','vhulak'], rel=['vibration-plates-hoof-growth-and-bone-opening-studies']),
 dict(slug='cold-compression-and-heat-for-horse-legs-what-studies-and-vets-say', ids=['VET-QA-0662','VET-QA-0663','VET-QA-0664','VET-QA-0670','VET-QA-0671','VET-QA-0672','VET-QA-0677'], urgent=False,
  q='Do cold-compression systems cool tendons more than ice boots, are pneumatic compression boots the same as ice boots, and is heat always right for a swollen leg?',
  title='Cold, Compression and Heat for Horse Legs: The Evidence',
  meta='In six sedated horses a compression cooling system cooled tendon cores more than ice boots. Heat is generally described for later stages, not fresh swelling.',
  short='In a six-horse study a compression cooling system lowered tendon core temperature more than ice boots. Cold plus compression is not the same as compression alone. Veterinarians quoted in horse magazines describe cold for fresh injuries and heat later, and heat is not always the right choice for a swollen leg.',
  body='''<h2>Cold-compression systems versus ice boots</h2>
<p>A 2025 study in Veterinary Surgery put thermocouples in the core of the superficial and deep digital flexor tendons of both front limbs in six sedated horses. One limb got a compression cooling system and the other an ice boot, each for 60 minutes. According to a Mad Barn summary of the results, the compression system produced a greater drop in tendon core temperature (p = .04), about 10.8 °C in the superficial flexor tendon versus about 7.5 °C with ice boots, and 9.8 °C in the deep tendon for the compression system. With only six horses, sedated, and healthy tendons measured, this shows more cooling, not better healing or better outcomes. Earlier work found an even larger drop with a prototype system, and a study of a commercial system reported that cryotherapy with intermittent compression lowered subcutaneous tissue and tendon temperature further than cryotherapy alone.</p>
<h2>Pneumatic compression boots versus ice boots</h2>
<p>They are not the same device. The studies I read compared systems that combine cold with intermittent compression against cold alone, so compression is one ingredient, not the whole effect. I did not read any study of pneumatic compression without cooling, so I cannot say what such boots do to tendon temperature. A compression boot with no cold source should not be assumed to cool a limb like an ice boot.</p>
<h2>Is heat always right for a swollen leg?</h2>
<p>No source I read says so. A veterinarian writing in Practical Horseman says cold is generally used within roughly two to seven days of an injury, and that heat is more commonly used for chronic issues and, in most cases, should not be applied until acute inflammation has subsided, about seven days after an injury or surgery. Equus advises cold for injuries less than 36 hours old. A VIN item summarizing a Colorado State veterinarian’s comments says heat incorrectly applied can cause inflammation instead of decreasing it, and that some horses do not tolerate cold well. A Horse Illustrated column by a SmartPak veterinarian gives the rule of thumb of using only heat you can comfortably tolerate with your bare hand. These are magazine and news summaries, not controlled trials, and a hot, swollen or painful leg needs a veterinarian’s diagnosis first.</p>
<h2>Do standing bandages keep tendons cool after icing?</h2>
<p>Not in that study. According to the Mad Barn summary, standing bandages applied for 60 minutes after the cold therapy was removed were followed by tendon core temperatures rising by about 4.1 °C in the superficial flexor tendon and 3.7 °C in the deep flexor tendon (p &lt; .0001), and the authors concluded the temperatures stayed within physiological limits. The summary also gives the deep-tendon drop with ice boots as about 6.5 °C. It does not report a comparison between the two limbs during bandaging.</p>
<h2>Do all ice products cool the hoof equally?</h2>
<p>No. A 2025 study in the American Journal of Veterinary Research used eight healthy horses and compared an ice sleeve, an ice pack system, low-volume ice-water immersion and high-volume ice-water immersion, estimating lamellar temperature from hoof wall temperature over eight hours in a stall. According to the Mad Barn summary, high-volume immersion lowered estimated lamellar temperature by about 20.4 °C and low-volume immersion by about 14.9 °C, while the ice pack system (about 2.7 °C) and ice sleeve (about 1.8 °C) did not produce a statistically significant change. The authors concluded immersion in ice and water was most effective. A product that wraps ice around the foot is therefore not shown to cool like immersion.</p>
<h2>Brief icing versus continuous cooling for laminitis</h2>
<p>They are not the same thing. A 2023 practical review in The Veterinary Journal says continuous digital hypothermia is recommended in horses at risk of, or diagnosed with, acute laminitis. It evaluated 19 publications on methods including commercial ice boots, bags of iced water or crushed ice, gel packs and a perfused cuff, and found that some techniques cooled hooves below the optimal 10 °C but that labor, ice supply and price limit practical use. An experiment in the euglycaemic hyperinsulinaemic clamp model found continuous digital hypothermia prevented lamellar failure, with the limitation that cooling began before laminitis was recognized. I did not find a study of brief post-exercise icing for laminitis, so this page makes no claim about it.</p>
<h2>Does less lameness after icing show healing?</h2>
<p>None of the sources I read treat reduced lameness after icing as evidence of healing. SmartPak describes cold as reducing the sensation of pain while constricting blood vessels, so a horse can look more comfortable because of analgesia. I did not read the ten-horse analgesia study named in the original question, so this page rests on that general description. A horse that is lame needs a veterinary exam, not a cold-therapy test.</p>
<h2>What the sources do not cover</h2>
<p>I could not read the 2025 tendon abstract directly (PubMed returned an error), so the figures for that study come from the Mad Barn summary, as do the hoof lamellae figures. The page gives no application times or temperatures to use on a horse.</p>''',
  src=['cvetsurg','cvetsurgmb','cgameready','cajvr','cpractical','cpractical2','cequus','cvin','chi','clam','ccdh','cstokes','csmart'], rel=['ice-boots-contrast-and-compression-for-horses-studies']),
 dict(slug='kinesiology-tape-for-horses-poles-tension-and-core-claims', ids=['VET-QA-0699','VET-QA-0700'], urgent=False,
  q='Does kinesiology tape plus pole work prove the tape strengthens a horse’s core, and does tighter tape give more pain relief?',
  title='Kinesiology Tape for Horses: Poles, Tension, Core Claims',
  meta='Studies of taped horses measured muscle activity and stride in healthy horses, not strength or pain. Tape tension was compared only with untensioned tape.',
  short='Studies of kinesiology tape on horses measured muscle activity or stride in healthy horses, not strength or pain. A French study compared tape applied with tension to the same tape without tension. I did not find a study comparing several tape tensions or measuring pain relief.',
  body='''<h2>Does tape plus poles prove it strengthens the core?</h2>
<p>No. A 2025 conference abstract in Veterinary and Comparative Orthopaedics and Traumatology studied eleven horses trotted in a straight line in four conditions (control, poles, tape, tape and poles) with surface electromyography on the rectus abdominis and longissimus dorsi. Its conclusion says the results indicate poles support abdominal engagement, that pole set-up may restrict hindlimb protraction, and that taping methods need further exploration. Muscle activity measured in one trot session is not strength, and the abstract’s conclusion credits the poles, not the tape, with abdominal engagement. I read this through a search excerpt because the publisher page was blocked, so I did not see the tape-only results.</p>
<h2>Does tighter tape give more pain relief?</h2>
<p>I did not find evidence for that. A 2022 Equine Veterinary Journal crossover study in eleven horses compared tape applied with a facilitation tension on the abdominal muscles to the same tape applied without tension, and measured trunk accelerometry at walk and trot before and after lungeing. A trade report of the study gives the tensions as 25 percent on the rectus abdominis and 100 percent on the obliquus externus. The reported result concerned longitudinal activity at trot, not pain. That is a comparison of tension versus none in sound horses, so it does not show that a tighter stretch is better than a lighter one, and none of the studies I read measured pain relief. See also <a href="/qa/therapies/kinesiology-tape-for-horses-what-studies-show/">kinesiology tape: what studies show</a>.</p>
<h2>What the sources do not cover</h2>
<p>I found no study that compared several tension levels, and no study of taped horses with pain as an outcome. This page gives no taping instructions.</p>''',
  src=['tbiau','tbiaufarr','tpoles','tpolesdata'], rel=['kinesiology-tape-for-horses-what-studies-show']),
 dict(slug='static-magnets-vs-pemf-for-horses-and-gauss-ratings', ids=['VET-QA-0776','VET-QA-0780'], urgent=False,
  q='Are static magnetic blankets and boots the same as PEMF, and does a higher gauss rating mean they work better?',
  title='Static Magnets vs PEMF for Horses and Gauss Ratings',
  meta='Static magnet wraps and PEMF devices differ. In a six-horse study, magnet wraps did not change blood flow, and no source shows more gauss works better.',
  short='Static magnet products and pulsed electromagnetic field (PEMF) devices are different technologies. In a six-horse JAVMA study, commercial static magnet wraps did not change blood flow, and the field fell to about Earth’s level within 7 mm. I found no study showing a higher gauss rating works better.',
  body='''<h2>Static magnets are not PEMF</h2>
<p>An EquiSearch article describes two distinct types of magnetic therapy: pulsed electromagnetic field units, which run off a battery pack or electricity, and static magnets like household magnets. SmartPak describes static products as blankets, pads, wraps and boots with magnets sewn in and worn over the area, whereas PEMF devices produce a pulsed field. A magnetic blanket therefore has to be judged by its own evidence, not by PEMF studies; see <a href="/qa/therapies/magnetic-blankets-and-wraps-for-horses-what-studies-show/">magnetic blankets and wraps</a> and <a href="/qa/therapies/pemf-devices-for-horses-fda-status-claims-and-practitioners/">PEMF devices</a>.</p>
<h2>Does a higher gauss rating work better?</h2>
<p>I found no study showing that. SmartPak says many standard magnetic therapy devices for horses emit 300 to 500 gauss, some professional-grade static products reach up to 2,800 gauss, and Earth’s field is about 0.5 gauss. A 2000 JAVMA study put commercial static magnet wraps on one forelimb of six healthy horses, with a control wrap on the other. The magnet strength was about 270 gauss at the surface, falling to 0.5 gauss or less at 7 mm. Over 48 hours, blood-flow changes under the treated wrap did not differ significantly from the control limb, and the authors suggested any benefit probably does not come from increased local blood flow. The study tested one product, so it does not rank devices by gauss. A rating also describes the magnet at its surface, and the study found the field dropped to roughly Earth’s level within 7 mm.</p>
<h2>What the sources do not cover</h2>
<p>I read the JAVMA study through a text summary of the PDF. Company brochures that claim more gauss or cumulative energy is better were not used, because they are manufacturer claims. This page gives no prices.</p>''',
  src=['mjavma','msmartpak','mequisearch'], rel=['magnetic-blankets-and-wraps-for-horses-what-studies-show']),
 dict(slug='passive-stretches-vs-carrot-stretches-for-horses', ids=['VET-QA-0782'], urgent=False,
  q='Are passive leg stretches and carrot stretches the same exercise for a horse?',
  title='Passive Stretches vs Carrot Stretches for Horses',
  meta='Carrot stretches are active, baited exercises the horse performs itself. Passive stretches are controlled by a person and carry different cautions.',
  short='They are different. A carrot stretch, also called a baited stretch or dynamic mobilization exercise, is something the horse does itself. A passive stretch is one a person controls, and sources describe cautions that do not apply to the active kind.',
  body='''<h2>What each one is</h2>
<p>EquiMed describes dynamic mobilization exercises as also known as baited stretches or carrot stretches, in which the horse moves its neck and back voluntarily. When a horse reaches out for a carrot, EquiMed says, he is doing an active stretch, and the odds of hurting himself that way are very low. In a passive stretch someone else controls the stretch, such as lifting and extending a limb. EquiMed notes that on a normal horse a passive stretch is not likely to cause injury but it is possible, many are not natural for a horse, and he may tighten up against you or resent the unusual posture. It advises good footing and a partner to help control the horse.</p>
<h2>What studies tested</h2>
<p>A 2015 Journal of Equine Veterinary Science paper evaluated gymnastic training and dynamic mobilization exercises on stride length and epaxial muscle size, and describes the dynamic exercises as voluntary movements of the horse’s cervical region and beyond; its text cites baited stretches shown to activate a deep spinal-stabilizing muscle. I read only the abstract and an excerpt. That research is on the active exercises, so it does not support claims about passive limb stretches. See also <a href="/qa/therapies/stretching-and-dynamic-mobilization-for-horses-studies/">stretching and dynamic mobilization studies</a>.</p>
<h2>What the sources do not cover</h2>
<p>The EquiMed items are educational articles, not trials. I did not find a study comparing passive and active stretching in the same horses, and I found no injury-specific guidance, so this page makes no claim about stretching a horse recovering from injury.</p>''',
  src=['stequimed','stdme','stdmejevs'], rel=['stretching-and-dynamic-mobilization-for-horses-studies']),
])
for k in ['VET-QA-0793','VET-QA-0795','VET-QA-0798','VET-QA-0814','VET-QA-0815','VET-QA-0662','VET-QA-0664','VET-QA-0677','VET-QA-0699','VET-QA-0700','VET-QA-0776','VET-QA-0780','VET-QA-0782']:
    HELD.pop(k,None)

S.update({
 'clam': ('Mad Barn summary — Am J Vet Res 2025: distal limb immersion in ice and water is the most effective means of cooling the equine hoof lamellae', 'https://madbarn.com/research/distal-limb-immersion-in-ice-and-water-is-the-most-effective-means-of-cooling-the-equine-hoof-lamellae-under-clinically-relevant-conditions'),
 'ccdh': ('Vet J 2023;300-302:106016 — Continuous digital hypothermia for prevention and treatment of equine acute laminitis: a practical review (PubMed abstract)', 'https://pubmed.ncbi.nlm.nih.gov/37507002/'),
 'cstokes': ('Continuous digital hypothermia prevents lamellar failure in the euglycaemic hyperinsulinaemic clamp model of equine laminitis (Stokes et al.)', 'https://core.ac.uk/download/189934036.pdf'),
 'csmart': ('SmartPak — Hot and cold therapies for horses', 'https://smartpakequine.com/learn-products/hot-and-cold-therapy-for-horses'),
 'hmnt': ('Medical News Today — Hemp seed oil vs CBD oil (human consumer article)', 'https://www.medicalnewstoday.com/articles/hemp-seed-oil-vs-cbd-oil?c=34473371050'),
 'hvt': ('Virginia Tech dissertation (Ely) — Hempseed oil as a novel source of polyunsaturated fatty acids and its effect on inflammation in sedentary horses (abstract)', 'https://vtechworks.lib.vt.edu/server/api/core/bitstreams/8630b8b9-fd61-4b66-8c80-409bb8c58bc8/content'),
 'yrev': ('Some commonly fed herbs and other functional foods in equine nutrition: a review (PubMed 17689992)', 'https://pubmed.ncbi.nlm.nih.gov/17689992/'),
 'yucd': ('UC Davis Center for Equine Health Horse Report — Supplementing for joint health: what the science says', 'https://cehhorsereport.vetmed.ucdavis.edu/node/1076'),
 'yeq1': ('EquiSearch — Mixing herbals, nutraceuticals and drugs', 'https://equisearch.com/?p=23120'),
 'yeq2': ('EquiSearch — Equine herbal treatments', 'https://equisearch.com/all-about-horses/equine-herbal-treatments/'),
 'wtguide': ('Equine Water Treadmill Exercise: A Guide for Users (Equine Hydrotherapy Working Group, 2020, hosted by British Equestrian)', 'https://www.britishequestrian.org.uk/assets/NEWS/HPY_WT_DOC_APRIL2020_RELEASE%20(003).pdf'),
 'wtanimals': ('Animals 2021;11(2):305 — development of the water treadmill guidelines for horses', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7912478/'),
 'ecehr': ('UC Davis Center for Equine Health Horse Report — Equine Rehabilitation (electrotherapy)', 'https://cehhorsereport.vetmed.ucdavis.edu/node/1186'),
 'enmes': ('NMES versus dynamic mobilization exercises on multifidus cross-sectional area in eight horses (Universidad Alfonso X el Sabio repository abstract)', 'https://repositorio.uax.es/handle/20.500.12080/44872'),
 'enmesmb': ('Mad Barn summary (AI-generated) of the NMES and dynamic mobilization multifidus study, J Equine Vet Sci 2022', 'https://madbarn.com/research/effectiveness-of-neuromuscular-electrical-stimulation-and-dynamic-mobilization-exercises-on-equine-multifidus-muscle-cross-sectional-area'),
 'bergh': ('Animals 2022;12(11):1440 — Systematic review of complementary and alternative veterinary medicine: soft tissue mobilization (Bergh et al.)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9179335'),
 'osuab': ('Osteopathic single manipulation of the sacroiliac joint and lower cervical spine improves selected gait parameters (UAB research portal record)', 'https://portalrecerca.uab.cat/en/studentTheses/osteopathic-single-manipulation-of-the-sacroiliac-joint-and-lower-2/'),
 'vwarm': ('Effects of whole body vibration on the horse: actual vibration, muscle activity, and warm-up effect (2017, Vetmeduni record)', 'https://vetdoc.vetmeduni.ac.at/vivo/display/publ_78714'),
 'vwarm2': ('Effects of whole body vibration on the horse: highlights (sport science database record)', 'https://lida.sport-iat.de/ta/Record/4044051?lng=en'),
 'vhalsb': ('Whole body vibration affects the cross-sectional area and symmetry of the m. multifidus of the thoracolumbar spine in the horse (Halsberghe et al., 2017, AAEP-hosted article)', 'https://pubs.aaep.org/0A4370h/EVESeptember2017/html/43.html'),
 'vfront': ('Frontiers in Veterinary Science 2025 — Acute whole-body vibration as a recovery strategy in horses after intense exercise', 'https://www.frontiersin.org/articles/10.3389/fvets.2025.1538195/full'),
 'mmwprac': ('Equine PEMF practitioner page (Google Sites) — what you need to know, contraindications and temporary responses', 'https://sites.google.com/view/eqvitality/what-you-need-to-know'),
 'mmwcontra': ('Equine PEMF practitioner page (Google Sites) — contraindications of PEMF', 'https://sites.google.com/view/equineexpresspemfllc/what-is-pemf/contraindications-of-pemf'),
 'mmwguide': ('MagnaWave-affiliated practitioner site — equine treatment guidelines', 'https://cone-rust.squarespace.com/equine-treatment-guidelines'),
 'caaep18': ('AAEP Proceedings 2018 — chiropractic aftercare, complications and adverse effects', 'https://pubs.aaep.org/0A4370h/64thAnnCon2018/html/332.html'),
 'csmartchiro': ('SmartPak — Chiropractic care for horses', 'https://static.smartpak.com/learn-products/chiropractic-care-for-horses'),
})
PAGES.extend([
 dict(slug='hemp-seed-oil-vs-cbd-oil-for-horses-are-they-the-same', ids=['VET-QA-0635'], urgent=False,
  q='Is hemp seed oil the same as CBD oil for horses?',
  title='Hemp Seed Oil vs CBD Oil for Horses: Are They the Same?',
  meta='Hemp seed oil and CBD oil are different products. In one horse study fed hemp seed oil, no cannabinoids were detected in plasma or joint fluid.',
  short='No. Hemp seed oil comes from the seeds and is sold for its fatty acids, while CBD oil is a cannabinoid product. In a dissertation study of horses fed hempseed oil, cannabinoids were measured in the supplement but none were detected in plasma or synovial fluid.',
  body='''<h2>Different products</h2>
<p>A Medical News Today article (written for people, not horses) says hemp seed oil and CBD oil are different products from the same plant species, that people also call CBD oil “hemp oil,” which causes confusion, and that hemp seed oil comes from the seeds, which do not contain CBD, and has little to no THC or CBD. It describes hemp seed oil as valued for omega-3 and omega-6 fatty acids. Labels that say only “hemp oil” can therefore mean either, so check whether the product lists CBD content.</p>
<h2>What a horse study found</h2>
<p>A Virginia Tech dissertation fed hempseed oil to sedentary horses as a source of polyunsaturated fatty acids and looked at inflammation. Its abstract says cannabinoids were measured in the hempseed oil supplement, but no cannabinoids were detected in plasma or synovial fluid of horses fed it. I read the abstract, not the full dissertation, so I cannot say what cannabinoid levels were in the supplement.</p>
<h2>Where to go next</h2>
<p>For what studies say about CBD itself and competition rules, see <a href="/qa/therapies/what-research-shows-about-cbd-for-horses/">what research shows about CBD for horses</a> and <a href="/qa/therapies/cbd-fda-status-thc-and-competition-rules/">CBD, FDA status, THC and competition rules</a>.</p>
<h2>What the sources do not cover</h2>
<p>I found no source on testing outcomes for hemp seed oil in competition horses, so this page makes no claim about that. It gives no dosing or prices.</p>''',
  src=['hmnt','hvt'], rel=['what-research-shows-about-cbd-for-horses']),
 dict(slug='yucca-and-herbal-joint-supplements-evidence-and-bute-questions', ids=['VET-QA-0690','VET-QA-0691'], urgent=False,
  q='Is yucca proven to treat arthritis in horses, and is it automatically safe to combine a herbal joint supplement with bute?',
  title='Yucca and Herbal Supplements With Bute: What Is Known',
  meta='I found no equine trial proving yucca treats arthritis. Magazine sources warn some herbs may affect clotting with bute, though the actual risk is unknown.',
  short='I found no equine trial showing yucca treats arthritis; a review says few herbs have been tested in horses. It is not automatically safe to combine herbs with bute: EquiSearch says some herbs may affect clotting alongside NSAIDs, though the real risk is unknown, so tell your veterinarian.',
  body='''<h2>Is yucca proven for arthritis?</h2>
<p>I did not find an equine study showing it is. A review of commonly fed herbs in equine nutrition says most herbs and functional foods have not been scientifically tested, especially for the horse, and that for common supplements including yucca few studies have investigated safe, efficacious doses. The same review says yucca contains steroid-like saponins which produce anti-inflammatory, antioxidant and anti-spasmodic effects, which describes the ingredient’s chemistry and reported actions, not proof it treats arthritis in horses. UC Davis’s Center for Equine Health says there is little scientific evidence to back many joint-supplement claims and that supplements do not have to prove safety or efficacy to the FDA. See also <a href="/qa/therapies/herbal-joint-supplements-for-horses-what-studies-show/">herbal joint supplements: what studies show</a>.</p>
<h2>Combining herbs with bute or other medication</h2>
<p>No, safety should not be assumed. An EquiSearch article says some commonly used herbal mixtures contain multiple ingredients that could influence clotting, and that aspirin and NSAIDs such as phenylbutazone have anticlotting activity. It says the actual risk of an interaction, or the doses required, is unknown, and advises telling your veterinarian about any herb that may influence clotting and getting advice before starting herbals if the horse is already on a drug that may. An EquiSearch herb table lists a potential for increased clotting time when devil’s claw is used with NSAIDs such as phenylbutazone. The review above also notes some herbs have drug-like actions and may contain prohibited substances. These are magazine and review sources, not interaction trials.</p>
<h2>What the sources do not cover</h2>
<p>I found no controlled horse study of any specific herb-plus-bute combination, and I did not read a source on yucca specifically with NSAIDs. This page gives no doses.</p>''',
  src=['yrev','yucd','yeq1','yeq2'], rel=['herbal-joint-supplements-for-horses-what-studies-show']),
 dict(slug='water-treadmill-for-horses-staffing-water-quality-and-skin-checks', ids=['VET-QA-0806','VET-QA-0693'], urgent=False,
  q='What staff training and supervision should a horse water-treadmill facility provide, and does clear-looking water remove skin and wound concerns?',
  title='Water Treadmill for Horses: Staffing, Water and Skin Checks',
  meta='Water treadmill guidelines recommend at least two handlers, one in charge of the controls, trained users and skin checks. Clear water can still carry microbes.',
  short='The 2020 water treadmill user guide recommends at least two handlers with one in charge of the controls, protective equipment, manufacturer training plus an experienced user’s advice, and checking skin before sessions. Water that looks clean can still carry microbes that may cause infection.',
  body='''<h2>Staffing and supervision</h2>
<p>The 2020 guide from the Equine Hydrotherapy Working Group, hosted by British Equestrian, recommends a minimum of two handlers for safety, with one person designated in charge who controls the treadmill and keeps the controls within reach throughout the session. All handlers should wear protective equipment appropriate for handling horses. It says manufacturers usually train users in operation and cleaning, and may give initial training on introducing horses, and it recommends getting advice from an experienced user in addition. A related 2021 paper says the guidelines were written because a rapid rise in new, inexperienced users and a lack of formal training programmes in equine hydrotherapy created a need for best-practice guidance. I found no formal certification standard in what I read.</p>
<h2>Clear water and skin concerns</h2>
<p>No. The guide says water that looks clean can still carry microbes that may cause infection. It advises following the manufacturer’s advice on water cleanliness for the model, grooming or washing the horse before exercise to keep the water cleaner, and washing the limbs afterward, often with a veterinarian-approved mild disinfectant. Operators using chlorinated water should consider specific pool water management training. It also says to check the horse for cuts and abrasions before exercise, to examine the limbs for conditions such as mud fever that submersion may worsen, and that daily immersion may weaken the skin and slow wound healing. See also <a href="/qa/therapies/water-treadmill-for-horses-what-studies-show/">water treadmill: what studies show</a>.</p>
<h2>What the sources do not cover</h2>
<p>I read the guide through a text summary, not the original layout, and I found no inspection or licensing rules for equine hydrotherapy facilities. This page gives no prices.</p>''',
  src=['wtguide','wtanimals'], rel=['water-treadmill-for-horses-what-studies-show']),
 dict(slug='electrical-stimulation-for-horses-skin-irritation-and-back-muscle-size', ids=['VET-QA-0675','VET-QA-0747'], urgent=False,
  q='Can electrical-stimulation pads irritate a horse’s skin, and can NMES help build back muscles?',
  title='Electrical Stimulation for Horses: Skin and Back Muscles',
  meta='Electrodes can irritate skin if left on too long; complications are minimal with proper use. An eight-horse study found NMES increased multifidus size.',
  short='UC Davis says electrodes on the skin can cause irritation at the contact points if left on too long, with minimal complications reported when used properly. In an eight-horse study, seven weeks of NMES increased multifidus muscle size at most levels measured, but the groups were four horses each.',
  body='''<h2>Skin irritation from electrodes</h2>
<p>Yes, it can happen. The UC Davis Center for Equine Health Horse Report on equine rehabilitation says that because electrical therapies place electrodes on the skin, irritation can occur at the contact points if they are left on for too long, and that minimal complications have been reported with proper use. It gives no rate of irritation. SmartPak says electro-stimulation must be given by a trained practitioner such as a supervising veterinarian or equine rehabilitation therapist. For definitions of TENS and NMES see <a href="/qa/therapies/tens-and-nmes-for-horses-what-they-are-and-the-evidence/">TENS and NMES: what they are and the evidence</a>.</p>
<h2>Can NMES help build back muscles?</h2>
<p>One small study suggests it can. A 2022 Journal of Equine Veterinary Science study compared neuromuscular electrical stimulation with dynamic mobilization exercises in eight adult horses, four per group, over seven weeks. The NMES horses had their epaxial muscles stimulated for 10 minutes per session, four days a week, 28 sessions in total. Ultrasound measured multifidus cross-sectional area at three vertebral levels. According to a Mad Barn summary (which states it is AI-generated), both groups increased significantly at every level except T16, with average increases of 18.65 percent for NMES and 13.41 percent for the exercises, and the authors suggested combining the two in back rehabilitation. With four horses per group, this is preliminary, and muscle size on ultrasound is not proof of pain relief or better performance. See also <a href="/qa/therapies/nmes-and-fes-for-horses-back-muscle-studies/">NMES and FES back muscle studies</a>.</p>
<h2>What the sources do not cover</h2>
<p>The figures come from a summary of the study, not the full paper, so check the original for exact numbers. I found no source giving electrode time limits, and this page gives no settings or protocols.</p>''',
  src=['ecehr','enmes','enmesmb'], rel=['nmes-and-fes-for-horses-back-muscle-studies']),
 dict(slug='myofascial-release-for-horses-scar-tissue-and-adhesion-claims', ids=['VET-QA-0737'], urgent=False,
  q='Can myofascial release permanently break down scar tissue or adhesions in a horse?',
  title='Myofascial Release for Horses: Scar and Adhesion Claims',
  meta='A systematic review found massage and stretching evidence too weak to define efficacy. I found no horse study showing permanent scar tissue breakdown.',
  short='No source I read shows that. A 2022 systematic review of soft tissue mobilization, which includes myofascial release, concluded the scientific evidence is not strong enough to define clinical efficacy and effectiveness in sport and companion animals. I found no horse study measuring scar or adhesion changes.',
  body='''<h2>What the review concluded</h2>
<p>A 2022 systematic review in Animals assessed evidence for massage and stretching, including trigger point therapy and myofascial release, in cats, dogs and horses. It concluded that the scientific evidence is not strong enough to define the clinical efficacy and effectiveness of massage and stretching in sport and companion animals. Its introduction says soft tissue mobilization is used in the remodeling of scar tissue to support minimal adhesion formation, which describes the aim of the technique, not a measured result in horses.</p>
<h2>Permanent breakdown</h2>
<p>I found no study in horses that measured scar tissue or adhesions before and after myofascial release or that followed them over time, so nothing I read supports the word “permanently.” Practitioner pages describe releasing adhesions, but those are descriptions of intent, not trials, and I did not use them. A lasting change in scar tissue would have to be shown by imaging or tissue study with follow-up; I did not find any. See also <a href="/qa/therapies/massage-for-horses-what-studies-show/">massage for horses: what studies show</a> and <a href="/qa/therapies/when-not-to-massage-a-horse/">when not to massage a horse</a>.</p>
<h2>What the sources do not cover</h2>
<p>I read the review through its abstract and excerpts. I did not read its horse-by-horse tables, so there may be individual studies I could not see.</p>''',
  src=['bergh'], rel=['massage-for-horses-what-studies-show']),
 dict(slug='osteopathy-for-horses-sacroiliac-dysfunction-one-controlled-study', ids=['VET-QA-0751'], urgent=False,
  q='Can osteopathic treatment help a horse with sacroiliac dysfunction?',
  title='Osteopathy for Horses With Sacroiliac Dysfunction: One Study',
  meta='One small clinical study with a control group found a single sacroiliac osteopathic manipulation reduced back tone and pain for at least 15 days.',
  short='One study of horses in training reported that a single osteopathic manipulation of the sacroiliac joint reduced back muscle tone and back and sacroiliac pain for at least 15 days and changed canter hindlimb movement. The sample was small, particularly the control group, so the authors call the evidence limited.',
  body='''<h2>What the study reported</h2>
<p>A university thesis record describes two clinical-setting studies in horses in training: one manipulated the sacroiliac joint and the other the lower neck (C6-C7). The sacroiliac study had a control group, and the page does not say whether allocation was randomized or how many horses took part. Assessments were made before treatment, immediately after, 3 days after and 15 days after. For sacroiliac dysfunction, manipulation reduced back muscle tone and back pain, and reduced sacroiliac pain, with effects lasting at least 15 days. Hindlimb protraction decreased and retraction increased, especially cantering toward the affected side, and results for straight-line passes were inconclusive. The abstract reports visual lameness scoring but I did not see its results.</p>
<h2>How much weight to give it</h2>
<p>The authors describe small but significant gait improvements and pain reductions, and caution that high variability between horses and small samples, especially in control groups, make the results hard to interpret. They recommend larger samples, subgroup analyses and longer follow-up with multiple sessions. This is one single-treatment study with 15 days of follow-up, so it does not show a lasting cure, or that osteopathy works better than other care. A sacroiliac problem should be diagnosed by a veterinarian first. See also <a href="/qa/therapies/osteopathy-for-horses-what-studies-show/">osteopathy: what studies show</a>.</p>
<h2>What the sources do not cover</h2>
<p>I read a research-portal abstract, not the paper, and I could not confirm the number of horses or whether horses were randomly assigned. This page gives no prices.</p>''',
  src=['osuab'], rel=['osteopathy-for-horses-what-studies-show']),
 dict(slug='vibration-plates-for-horses-warm-up-and-back-pain-claims', ids=['VET-QA-0810','VET-QA-0812'], urgent=False,
  q='Is standing on a vibration platform proven to replace a horse’s warm-up, or to relieve back pain?',
  title='Vibration Plates for Horses: Warm-Up and Back Pain Claims',
  meta='In ten sound horses a vibration plate did not raise limb muscle activity or body temperature versus standard warm-up. No source I read proves back pain relief.',
  short='A 2017 study of ten sound horses found a vibration plate did not increase upper arm and thigh muscle activity, and a warm-up effect on temperature or clinical parameters could not be proven. I found no readable study proving back pain relief, and a 2025 paper cites reports of intensified thoracolumbar pain.',
  body='''<h2>Does it replace a warm-up?</h2>
<p>No study I read shows that. A 2017 study recorded ten sound horses (muscle activity in six) standing and during 15 and 25 Hz vibration exercise, and compared a vibration warm-up with standard warm-up exercises. Its highlights say the actual vibration frequency was lower than described, the device did not increase muscular activity of the upper arm and thigh muscle groups, and no increase in body surface temperature or clinical parameters from the vibration warm-up could be proven. A 2025 Frontiers study found a single acute session did not enhance recovery of lactate or acid-base balance after intense treadmill exercise, which is about recovery, not warm-up.</p>
<h2>Is it proven to relieve back pain?</h2>
<p>I found no readable study showing that. One article hosted by the AAEP studied nine horses with lameness, six with back pathology, given vibration five days a week, and measured multifidus cross-sectional area and symmetry; I did not read its results. A 2024 Journal of Equine Rehabilitation study measured pressure pain thresholds and postural stability in horses with thoracolumbar pain, but only its title was available to me. The introduction of the 2025 Frontiers paper cites reports of worsened chronic lameness after extended sessions and intensified thoracolumbar pain with short-term use; I did not read those studies, so treat that as a reason for caution, not a finding. See also <a href="/qa/therapies/whole-body-vibration-for-horses-what-studies-show/">whole body vibration: what studies show</a>.</p>
<h2>What the sources do not cover</h2>
<p>The 2017 study was read through a database record and its highlights. I found no controlled study showing back pain relief from a vibration plate, and this page gives no session times or settings.</p>''',
  src=['vwarm','vwarm2','vhalsb','vfront'], rel=['whole-body-vibration-for-horses-what-studies-show']),
 dict(slug='magnawave-and-pemf-for-horses-soreness-and-colic-questions', ids=['VET-QA-0830','VET-QA-0832'], urgent=False,
  q='Can MagnaWave cause soreness or other unwanted effects, and can it be used on a horse with colic?',
  title='MagnaWave and PEMF for Horses: Soreness and Colic Questions',
  meta='A practitioner lists fatigue and mild soreness as temporary responses to PEMF. One practitioner site markets MagnaWave for colic, but I found no study of it.',
  short='A PEMF practitioner’s client page lists fatigue and mild soreness as possible temporary responses. A MagnaWave-affiliated practitioner site lists colic among conditions it treats, but I found no study or veterinary source supporting PEMF for colic, and colic questions belong with the attending veterinarian.',
  body='''<h2>Soreness and other unwanted effects</h2>
<p>I found no manufacturer statement or controlled study on side effects. A PEMF practitioner’s client information page says responses vary between individuals and animals, and that temporary responses may include fatigue, mild soreness and what it calls “detox-like symptoms,” a term it does not define. That is one practitioner’s disclaimer, not data. Another practitioner’s contraindication page (not MagnaWave-specific) asks owners to wait after vaccination, dewormers and certain injections before PEMF, and to get veterinary approval for some medications; it is a service provider’s policy, not a study. For what research and the FDA say, see <a href="/qa/therapies/pemf-devices-for-horses-fda-status-claims-and-practitioners/">PEMF devices: FDA status and claims</a>.</p>
<h2>Colic</h2>
<p>A practitioner site affiliated with MagnaWave lists colic in its treatment guidelines, describing treatment of the abdomen and large colon at the highest setting the horse tolerates. That is a service provider’s marketing guidance. I found no study of PEMF in horses with colic and no veterinary source recommending it for that purpose. Decisions about a horse with colic belong with the attending veterinarian.</p>
<h2>What the sources do not cover</h2>
<p>I could not find the manufacturer’s own guidance on pregnancy, so the pregnant mare question remains unanswered here. This page gives no prices or settings.</p>''',
  src=['mmwprac','mmwcontra','mmwguide','pdfda'], rel=['pemf-devices-for-horses-fda-status-claims-and-practitioners']),
 dict(slug='chiropractic-for-horses-aftercare-turnout-riding-and-soreness', ids=['VET-QA-0660'], urgent=False,
  q='Can I ride my horse immediately after a chiropractic adjustment?',
  title='Chiropractic for Horses: Aftercare, Turnout and Riding',
  meta='AAEP proceedings describe one day of rest or turnout after chiropractic treatment, normal work the next day, and an extra rest day if soreness lingers.',
  short='AAEP proceedings say the usual plan for horses in training is one day of stall rest or pasture turnout, with normal work typically resuming the next day, and an extra rest day if stiffness or soreness lingers. Ask the practitioner who treated your horse before riding the same day.',
  body='''<h2>What the AAEP proceedings say</h2>
<p>A 2018 AAEP convention paper says post-treatment recommendations for actively training horses usually include stall rest or pasture turnout for one day, so the musculoskeletal system can respond without immediate re-exposure to whatever caused the problem, and that normal work typically resumes the next day unless the horse has other musculoskeletal injuries needing supportive care. If stiffness or soreness is noted, an additional day of rest is suggested. It says properly performed treatment may cause short-term stiffness, temporary worsening of the complaint, regional soreness or occasionally lameness, appearing right away or within 6 to 12 hours and usually resolving within one to two days. If stiffness, dysfunction or lameness increases or persists, the horse should be re-examined. See also <a href="/qa/therapies/chiropractic-for-horses-safety-and-limits/">chiropractic safety and limits</a>.</p>
<h2>Riding the same day</h2>
<p>The AAEP text I read does not address riding on the same day. SmartPak says riding after an adjustment may be possible but to ask your practitioner for guidance, and, if cleared, to avoid strenuous work. It says most horses can return to a 50 percent workload the next day, a figure I could not tie to a study. Who treated the horse matters: the AAEP text says manipulation by untrained people can cause lasting harm. The AAEP paper also says treatment is generally not recommended right before or during competition, partly because it may mask underlying problems.</p>
<h2>What the sources do not cover</h2>
<p>I found no controlled study comparing riding intervals after adjustment. The advice above is from a convention paper and a retailer’s educational page, so your veterinarian’s instructions for your horse take priority. This page gives no prices.</p>''',
  src=['caaep18','csmartchiro'], rel=['chiropractic-for-horses-safety-and-limits']),
])
for k in ['VET-QA-0635','VET-QA-0690','VET-QA-0691','VET-QA-0806','VET-QA-0693','VET-QA-0675','VET-QA-0747','VET-QA-0737','VET-QA-0751','VET-QA-0810','VET-QA-0812','VET-QA-0830','VET-QA-0832','VET-QA-0660','VET-QA-0620','VET-QA-0663','VET-QA-0670','VET-QA-0671','VET-QA-0672']:
    HELD.pop(k,None)

HELD.pop('VET-QA-0775',None)
