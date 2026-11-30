# -*- coding: utf-8 -*-
"""Parasite Q&A. Same rules as qa_colic.py."""
import qa_colic as C
S = dict(C.S)
S.update({
 'aaeppar': ('AAEP — Internal Parasite Control Guidelines (revised May 2024)', 'https://aaep.org/resource/internal-parasite-control-guidelines/'),
 'umnpar': ('University of Minnesota Extension — Controlling and treating parasites in your horse', 'https://extension.umn.edu/horse-health/controlling-and-treating-parasites-your-horse'),
 'extpar': ('eXtension Horses — Management and Control of Internal Parasites in Horses', 'https://horses.extension.org/management-and-control-of-internal-parasites-in-horses/'),
})
HELD = {}
PAGES = [
 dict(slug='fecal-egg-counts-and-signs-of-worms', ids=['VET-QA-0397','VET-QA-0401', 'VET-QA-0819'], urgent=False,
  q='How can I tell if a horse has worms, and what are the signs?',
  title='Signs of Worms in Horses and Fecal Egg Counts',
  meta='Many horses with heavy worm burdens look normal. A fecal egg count through your vet finds most parasites; weight loss, dull coat or colic need a vet visit.',
  short='Heavily parasitized horses can look healthy, so testing matters. A fecal egg count through your veterinarian finds most internal parasites but not tapeworms or bots. Possible signs include a dull coat, weight loss, low energy, diarrhea and colic, and young horses show problems more often. Call your vet for colic.',
  body='''<h2>Signs</h2>
<ul>
<li>Heavily parasitized horses can look healthy, with good weight and a glossy coat, while internal damage builds; younger horses more often show a dull coat, low energy, weight loss, coughing or nasal discharge, tail rubbing, colic, poor appetite or diarrhea (eXtension).</li>
<li>Large strongyles can cause fever, diarrhea, appetite loss, weight loss and colic, with recurring colic in chronic infections; small strongyles can cause poor appetite, weight loss, diarrhea, colic and severe thinness (University of Minnesota Extension).</li>
<li>Roundworms mostly affect foals, with poor appetite, slow growth, a dull dry coat and a potbelly. Pinworms cause anal itching and restlessness. Tapeworms and stomach bots often show no signs (UMN).</li>
</ul>
<h2>Testing</h2>
<ul>
<li>Fecal tests such as egg counts and flotation detect most internal parasites, but cannot reliably detect tapeworms or bots (UMN). Worms are rarely visible in manure (eXtension).</li>
<li>AAEP says egg counts do not reliably indicate disease, because they do not correlate with the parasite stages that cause it, and recommends using them once or twice a year to sort horses into low, medium or high shedders.</li>
<li>To check whether a dewormer worked, eXtension suggests recounting eggs about two weeks after treatment.</li>
</ul>
<p><strong>Call your veterinarian</strong> for colic, weight loss, diarrhea or other signs; these have many causes besides worms. See <a href="/qa/parasites/deworming-frequency-and-schedule/">deworming frequency</a>.</p>''',
  src=['extpar','umnpar','aaeppar'], rel=['deworming-frequency-and-schedule','dewormer-types-and-choosing-one','preventing-worm-infestations']),

 dict(slug='deworming-frequency-and-schedule', ids=['VET-QA-0398','VET-QA-0402'], urgent=False,
  q='How often should I deworm a horse, and what schedule is best?',
  title='How Often to Deworm a Horse',
  meta='AAEP advises a baseline of once or twice a year, extra treatment for high egg shedders based on fecal counts, and no fixed year-round schedule.',
  short='AAEP guidelines advise treating all horses at a baseline of once or twice a year, treating high strongyle shedders more often based on fecal egg counts, and stopping fixed year-round intervals such as every two months. Your veterinarian designs the program for your horse and farm.',
  body='''<h2>Current AAEP guidance (revised May 2024)</h2>
<ul>
<li>Treat all horses at a baseline frequency of once or twice a year, and treat high strongyle shedders more often based on their fecal egg count results.</li>
<li>Use fecal egg counts once or twice a year to sort horses into low, medium or high shedders.</li>
<li>Stop deworming on a fixed year-round schedule, such as every two months, and stop rotating drug classes without a reason.</li>
<li>Run fecal egg count reduction tests yearly in each herd or barn to confirm dewormers still work.</li>
</ul>
<h2>Where sources differ</h2>
<p>One extension page still describes deworming about four to six times a year starting at 4 to 8 weeks of age, and rotating classes (eXtension). That conflicts with the AAEP point about fixed schedules and blind rotation, so follow your veterinarian's current program. Climate, season, stocking density and horse age all influence the plan (eXtension). The sources reviewed give no schedule for foals beyond this, and no doses; always read the product label, since some products are toxic to foals (eXtension). See <a href="/qa/parasites/over-deworming-and-resistance/">over-deworming and resistance</a>.</p>''',
  src=['aaeppar','extpar'], rel=['over-deworming-and-resistance','fecal-egg-counts-and-signs-of-worms','dewormer-types-and-choosing-one']),

 dict(slug='dewormer-types-and-choosing-one', ids=['VET-QA-0399','VET-QA-0395'], urgent=False,
  q='What types of dewormers exist, and is there a specific dewormer you recommend?',
  title='Dewormer Types and Choosing One for a Horse',
  meta='Dewormer classes target different parasites and none covers everything. Choose with your vet using fecal egg counts. No product or dose is recommended here.',
  short='Dewormer classes target different parasites, and no single dewormer removes every parasite stage. Macrocyclic lactones are broad but do not cover tapeworms; benzimidazoles and pyrantel cover fewer parasites. This page recommends no product or dose: choose with your veterinarian based on fecal egg counts.',
  body='''<h2>Classes and what they target (UMN Extension)</h2>
<ul>
<li><strong>Benzimidazoles:</strong> roundworms and sometimes adult strongyles; not effective against larval strongyles, tapeworms or bots.</li>
<li><strong>Pyrantel:</strong> roundworms and adult strongyles; not effective against larval strongyles or bots.</li>
<li><strong>Macrocyclic lactones (ivermectin, moxidectin):</strong> roundworms, adult and larval strongyles and bots; not effective against tapeworms. Some veterinarians have stopped using moxidectin because of rare adverse reactions.</li>
<li><strong>Praziquantel combined with ivermectin:</strong> covers all the parasite groups listed.</li>
</ul>
<p>The key to selecting a dewormer is knowing which parasites each ingredient targets (UMN). No dewormer removes every parasite stage (AAEP), and some are unsafe for certain ages or types of horses (eXtension).</p>
<h2>Which one for my horse?</h2>
<p>The sources reviewed do not recommend a single best product, and none is named or dosed here. eXtension says a veterinarian should guide the program, and AAEP ties treatment to fecal egg counts. Ask your vet. See <a href="/qa/parasites/deworming-frequency-and-schedule/">how often to deworm</a>.</p>''',
  src=['umnpar','aaeppar','extpar'], rel=['deworming-frequency-and-schedule','over-deworming-and-resistance','fecal-egg-counts-and-signs-of-worms']),

 dict(slug='over-deworming-and-resistance', ids=['VET-QA-0400'], urgent=False,
  q='What are the risks of over-worming a horse?',
  title='Risks of Over-Deworming a Horse',
  meta='Over-deworming can promote drug-resistant parasites. Use fecal egg counts and your vet\'s plan to treat only as often as needed.',
  short='Over-deworming can promote the growth of resistant parasites, so the goal is to control parasites without treating unnecessarily. Daily dewormers may lead to resistance over time. Yearly fecal egg counts and reduction tests show whether a dewormer is still working.',
  body='''<ul>
<li>Over-deworming can promote the growth of resistant parasites, so the goal is to control parasites without treating unnecessarily (UMN Extension).</li>
<li>Continuous low-level exposure from daily dewormers may lead to resistance over time (UMN).</li>
<li>Yearly fecal egg counts help monitor parasite loads, show whether a dewormer is working and reveal resistance (UMN). AAEP recommends yearly fecal egg count reduction tests in each herd or barn.</li>
<li>No dewormer removes every parasite stage, and AAEP advises stopping fixed year-round intervals and blind class rotation.</li>
</ul>
<p>The sources reviewed do not list other health risks of over-deworming, so none are stated here. Work with your veterinarian on a targeted plan. See <a href="/qa/parasites/deworming-frequency-and-schedule/">how often to deworm</a>.</p>''',
  src=['umnpar','aaeppar'], rel=['deworming-frequency-and-schedule','dewormer-types-and-choosing-one','preventing-worm-infestations']),

 dict(slug='preventing-worm-infestations', ids=['VET-QA-0396'], urgent=False,
  q='How can I prevent worm infestations in a horse?',
  title='Preventing Worm Infestations in Horses',
  meta='Remove or compost manure, avoid overcrowding and feeding off the ground, rotate pastures, isolate new horses and use fecal egg counts with your vet.',
  short='Break the parasite life cycle: keep stalls clean, pick up or compost manure, avoid overcrowding and overgrazing, feed hay off the ground, rotate pastures, and isolate and treat new horses. Use fecal egg counts with your veterinarian to decide who needs deworming.',
  body='''<h2>Management (UMN Extension; eXtension)</h2>
<ul>
<li>Keep stalls clean; compost manure hot enough to kill larvae or spread it on ground horses will not graze.</li>
<li>Pick up or drag manure in pastures and mow to expose eggs and larvae to drying, sunlight and freezing; picking up manure is costly but effective.</li>
<li>Avoid overcrowding and overgrazing; rotational grazing spreads out manure and reduces overgrazing.</li>
<li>Feed from raised feeders or hay racks rather than the ground, and clean buckets and troughs regularly.</li>
<li>Isolate and treat new horses before they join the herd; keep young horses away from adults and heavily contaminated ground.</li>
<li>Grazing cattle or sheep in rotation with horses helps because most internal parasites are host specific (eXtension).</li>
</ul>
<h2>Targeted testing</h2>
<p>AAEP recommends fecal egg counts once or twice a year to identify high shedders so treatment can be targeted. Management and deworming work together; neither replaces the other (UMN). UMN gives a rule of thumb of two acres of pasture per 1,000-pound horse when grazing is the main forage; ask your veterinarian or local extension office what suits your land. See <a href="/qa/parasites/fecal-egg-counts-and-signs-of-worms/">fecal egg counts</a>.</p>''',
  src=['umnpar','extpar','aaeppar'], rel=['fecal-egg-counts-and-signs-of-worms','deworming-frequency-and-schedule','over-deworming-and-resistance']),
]


S.update({
 'usufec': ('Utah State University Extension — Fecal Egg Count Tests Improve Deworming Programs (P. Evans, K. Rood; April 2009)', 'https://extension.usu.edu/equine/research/fecal-egg-count-tests-improve-deworming-programs'),
 'ufdeworm': ('University of Florida IFAS Extension — Developing a Deworming Program for Florida Horses, VM251 (Bearden, Justesen, DeNotta; Feb 15, 2023)', 'https://ask.ifas.ufl.edu/publication/VM251'),
})

PAGES.extend([

 dict(slug='how-to-collect-a-manure-sample-for-a-fecal-egg-count', ids=['VET-QA-0499'], urgent=False,
  q='How do I collect a manure sample for a fecal egg count?',
  title='How to Collect a Manure Sample for a Fecal Egg Count',
  meta='Utah State University Extension: use fresh manure, one or two fecal balls per horse, in a plastic bag. Test before deworming and 10 to 14 days after.',
  short='Utah State University Extension says to use fresh manure, collect one or two fecal balls per horse in a plastic bag, and for group-housed horses sample two or three horses. Test before deworming to help choose a product, and 10 to 14 days afterward to check how well it worked.',
  body='''<h2>Collecting the sample (Utah State University Extension)</h2>
<ul>
<li>Use fresh manure and give fresh samples to your veterinarian.</li>
<li>Collect one or two fecal balls per horse and gather them in a plastic bag.</li>
<li>For horses housed together in a pen or pasture, sample two or three of them to indicate the group's parasite level.</li>
</ul>
<h2>When to test</h2>
<ul>
<li>Before deworming, to help choose a product.</li>
<li>10 to 14 days after deworming, to check how well it worked.</li>
</ul>
<h2>What the test shows and does not show</h2>
<p>The test counts parasite eggs per gram of manure. The page says an individual horse at 200 to 500 eggs per gram has traditionally been a candidate for treatment, and that a significant burden soon after deworming may signal resistance. It is not a complete assessment of parasite load, because some stages, such as bots, do not appear in feces. The fact sheet dates from April 2009.</p>
<h2>What the source does not cover</h2>
<p>It does not say how to store or label the sample. Ask your veterinarian or lab for their handling instructions. See <a href="/qa/parasites/fecal-egg-counts-and-signs-of-worms/">fecal egg counts and signs of worms</a> and <a href="/qa/parasites/deworming-frequency-and-schedule/">deworming frequency</a>.</p>''',
  src=['usufec'], rel=['fecal-egg-counts-and-signs-of-worms','deworming-frequency-and-schedule']),

 dict(slug='parasite-control-for-foals-and-young-horses', ids=['VET-QA-0500'], urgent=False,
  q='How does parasite control differ for foals and young horses?',
  title='Parasite Control for Foals and Young Horses',
  meta='University of Florida IFAS: ascarids are the main foal parasite and young horses are not dewormed by fecal count alone. Plan the schedule with your vet.',
  short='The University of Florida IFAS says ascarids (roundworms) are the most important parasite of foals in their first year, and that targeted, fecal-count-based deworming is not used for horses under 12 months. A fecal egg count at about 6 months shows whether ascarids or small strongyles dominate. Plan the program with your veterinarian.',
  body='''<h2>How foals differ from adults (University of Florida IFAS)</h2>
<ul>
<li>Ascarids are the most important parasite of foals in the first year, and heavy burdens can be fatal if untreated.</li>
<li>Adults can be dewormed based on fecal egg count results, but foals and horses under 12 months should not. Adults over 3 years need routine treatment only at fecal counts of 200 to 500 eggs per gram or higher, plus at least one annual treatment for tapeworms and large strongyles.</li>
<li>Foals and adults cannot be effectively dewormed with the same products.</li>
</ul>
<h2>Timing and drug classes</h2>
<ul>
<li>The key points describe at least four treatments in the first year: at 2 to 3 months, before weaning at 4 to 6 months, at about 9 months and at about 12 months. The body text instead says every 60 days until 6 months of age, so ask your veterinarian which schedule fits.</li>
<li>The page recommends benzimidazole (fenbendazole) or pyrantel for ascarids, and says widespread resistance to ivermectin and moxidectin has been documented for ascarids. It advises ivermectin or moxidectin mainly for strongyles at about 9 and 12 months.</li>
<li>At about 6 months, run a fecal egg count to see whether ascarids or small strongyles dominate, then match the drug class.</li>
</ul>
<h2>Management</h2>
<ul>
<li>Keep horse density low, and group horses by age so each group can have its own program.</li>
<li>Test new arrivals with a fecal egg count before they join the herd.</li>
<li>Remove manure from pasture at least twice a week, do not spread fresh manure on pastures, and rotate pastures with other livestock.</li>
</ul>
<h2>What the source does not cover</h2>
<p>The page gives no doses; it points to the AAEP internal parasite guidelines for current recommendations. See <a href="/qa/parasites/dewormer-types-and-choosing-one/">dewormer types</a> and <a href="/qa/parasites/over-deworming-and-resistance/">over-deworming and resistance</a>.</p>''',
  src=['ufdeworm'], rel=['dewormer-types-and-choosing-one','over-deworming-and-resistance']),
])
