# -*- coding: utf-8 -*-
"""Senior horse care Q&A (source-first; no package records). Same rules as qa_colic.py. No doses, no feed amounts."""
import qa_colic as C
S = dict(C.S)
S.update({
 'umnsenior': ('University of Minnesota Extension — Caring for Your Senior Horse (J. Wilson, DVM, and L. Bullock; reviewed 2024; original date not stated)', 'https://extension.umn.edu/horse-health/caring-your-senior-horse'),
 'okolder': ('Oklahoma State University Extension — Caring for the Older Horse (K. Hiney, PhD, and D. McFarlane, DVM, PhD; no date shown)', 'https://extension.okstate.edu/fact-sheets/caring-for-the-older-horse.html'),
 'ugaolder': ('University of Georgia Extension Bulletin 1368 — Caring for the Older Horse: Common Problems and Solutions (K. Duberstein; updated Aug 26, 2024)', 'https://fieldreport.caes.uga.edu/?p=27809'),
})
HELD = {}
PAGES = [
 dict(slug='caring-for-a-senior-horse', ids=[], urgent=False,
  q='How do I care for a senior horse, and how often should it see the vet?',
  title='Caring for a Senior Horse: Checkups and Care',
  meta='Extension sources advise annual or twice-yearly vet exams with a dental check and body condition score, plus continued vaccines and deworming.',
  short='University of Georgia Extension says there is no fixed age at which a horse becomes old. They advise annual or twice-yearly veterinary exams with a dental check, weight estimate and body condition score, and continued vaccines and deworming after retirement. Call your veterinarian about changes in weight, movement or behavior.',
  body='''<h2>When is a horse a senior?</h2>
<p>The University of Georgia (K. Duberstein) says there is no fixed age at which a horse becomes old and that horses age at different rates; many live into their late 20s or early 30s. Oklahoma State notes that chronological age can differ from physiological age.</p>
<h2>Checkups</h2>
<ul>
<li>The University of Minnesota advises a physical exam annually or twice a year, including a dental check, body weight estimate and body condition score, a soundness check and vaccine planning.</li>
<li>Routine blood and urine screening can reveal subtler age-related organ problems (University of Minnesota).</li>
<li>Vets use the findings to plan care and nutrition for the next 6 to 12 months (University of Minnesota).</li>
<li>Vaccines and deworming continue after retirement, and a horse that is still active may need more frequent vaccines (University of Minnesota). The University of Georgia calls lifelong parasite control critical to a horse's health and longevity.</li>
</ul>
<h2>Keep records between visits</h2>
<p>Oklahoma State advises recording body condition score, body weight and photos, and comparing them over time, with more frequent recording in aged horses. Daily observation makes gradual changes easy to miss.</p>
<h2>What the sources do not cover</h2>
<p>This page gives no full vaccination schedule and no doses. See <a href="/qa/senior-care/feeding-a-senior-horse/">feeding</a>, <a href="/qa/senior-care/why-is-my-older-horse-losing-weight/">weight loss</a> and <a href="/qa/senior-care/common-health-problems-in-older-horses/">common health problems</a>.</p>''',
  src=['umnsenior','ugaolder','okolder'], rel=['feeding-a-senior-horse','why-is-my-older-horse-losing-weight','common-health-problems-in-older-horses']),

 dict(slug='feeding-a-senior-horse', ids=[], urgent=False,
  q='What should I feed a senior horse?',
  title='Feeding a Senior Horse: Teeth, Feed and Forage',
  meta='Worn teeth make chewing harder. Extension sources suggest easier-to-chew feeds, an undisturbed feeding spot and vet-guided weight plans.',
  short='Extension sources say older horses need a high-quality diet that is easier to chew, because worn or loose teeth limit how well they eat. Senior feeds are often pelleted and more energy-dense. Needs vary by horse, and overweight or insulin-resistant horses need a monitored plan from a veterinarian.',
  body='''<h2>Why feeding changes</h2>
<p>Oklahoma State says loose or missing teeth can make chewing difficult or uncomfortable and often contribute to weight loss. The University of Georgia says nutritional needs vary widely between individual older horses; some need little change and others need a special diet.</p>
<h2>What the sources suggest</h2>
<ul>
<li>Oklahoma State says no confirmed evidence of reduced digestibility in older horses has been reported, while the University of Georgia says some horses absorb nutrients and digest fiber less well with age.</li>
<li>The University of Minnesota says senior-formulated feeds are often pelleted, easier to chew and more energy-dense, and that palatability varies by brand. Pellets can be the main feed if teeth are too worn for hay.</li>
<li>The University of Georgia says softer feeds and easily digested fiber sources can help horses that struggle to keep weight, and feeds should be free of mold and dust. The University of Georgia advises a blood analysis to check liver and kidney function before adding supplemental fat, vitamins or minerals.</li>
<li>Oklahoma State advises avoiding high-starch feeds because of insulin sensitivity concerns, and says older horses may need an undisturbed feeding spot and extra eating time.</li>
<li>Oklahoma State says soaking feed can reduce choke risk, and that older horses with poor chewing may be more prone to choke or impaction colic.</li>
</ul>
<h2>Overweight horses</h2>
<p>Oklahoma State says obese or insulin-resistant horses need a monitored weight-loss plan. The University of Georgia says excess weight stresses bones and joints. Ask your veterinarian to design the plan; see <a href="/qa/metabolic/safe-weight-management-for-horses/">safe weight management</a>.</p>
<h2>What the sources do not cover</h2>
<p>This page gives no feed amounts or product names. Your veterinarian can set amounts for your horse. See <a href="/qa/dental/missing-teeth-causes-and-diet-changes/">missing teeth and diet changes</a> and <a href="/qa/senior-care/why-is-my-older-horse-losing-weight/">weight loss</a>.</p>''',
  src=['okolder','umnsenior','ugaolder'], rel=['why-is-my-older-horse-losing-weight','caring-for-a-senior-horse']),

 dict(slug='why-is-my-older-horse-losing-weight', ids=[], urgent=True,
  q='Why is my older horse losing weight?',
  title='Why Is My Older Horse Losing Weight?',
  meta='Worn or loose teeth are a common cause of weight loss in older horses, but illness is possible. Have your vet examine any horse losing weight.',
  short='Extension sources link weight loss in older horses to worn or loose teeth, reduced nutrient absorption, and other illness such as Cushing syndrome. Weight loss is a warning sign, so have your veterinarian examine the horse. Call promptly if there is choking, colic signs or a sudden change.',
  body='''<h2>Causes named by the sources</h2>
<ul>
<li><strong>Teeth:</strong> Oklahoma State and the University of Minnesota say worn, loose or lost teeth make chewing harder and can lead to weight loss. The University of Georgia says horses left without extra care can become emaciated.</li>
<li><strong>Absorption:</strong> the University of Minnesota says the gut absorbs nutrients less efficiently with age, which can cause weight loss or loose manure.</li>
<li><strong>Competition:</strong> Oklahoma State says competition for resources with more robust horses can severely limit an older horse's ability to eat.</li>
<li><strong>Hormone disease:</strong> the University of Georgia lists weight changes and muscle loss among signs of PPID (Cushing disease); see <a href="/qa/metabolic/signs-of-ppid-cushings/">signs of PPID</a>.</li>
</ul>
<h2>What to do</h2>
<p>The University of Minnesota lists weight loss or loose manure as a warning sign and advises regular exams with a body condition score. Oklahoma State advises tracking body condition, weight, topline muscle, fat distribution and coat so changes are caught early. Call your veterinarian to examine a horse that is losing weight rather than only changing the feed.</p>
<h2>Call promptly if</h2>
<p>The horse is choking or shows colic signs. Oklahoma State says older horses with poor chewing may be more prone to choke or impaction colic, and the University of Minnesota says older horses are more prone to certain colic that needs prompt care. See the <a href="/emergency/choke/">choke emergency guide</a> and the <a href="/emergency/colic-emergency/">colic emergency guide</a>.</p>
<h2>What the sources do not cover</h2>
<p>The sources give no weight-loss threshold that means an emergency, and this page gives none. See <a href="/qa/senior-care/feeding-a-senior-horse/">feeding a senior horse</a> and <a href="/qa/dental/missing-teeth-causes-and-diet-changes/">missing teeth</a>.</p>''',
  src=['okolder','umnsenior','ugaolder'], rel=['feeding-a-senior-horse','caring-for-a-senior-horse','common-health-problems-in-older-horses']),

 dict(slug='common-health-problems-in-older-horses', ids=[], urgent=False,
  q='What health problems are common in older horses?',
  title='Common Health Problems in Older Horses',
  meta='Extension sources list dental wear, arthritis, Cushing syndrome, colic from fatty tumors, heaves and lumps as common in older horses.',
  short='Extension sources list dental wear, arthritis, Cushing syndrome (PPID), colic from fatty tumors, heaves, skin lumps and declining immunity as more common in older horses. Muscle loss and gradual coordination changes also occur. Report changes to your veterinarian rather than assuming they are only age.',
  body='''<h2>By body system (University of Minnesota)</h2>
<ul>
<li><strong>Digestive:</strong> worn or lost teeth, less efficient absorption, and a higher likelihood of colic from small intestine blockage by fat tumors, which needs prompt care.</li>
<li><strong>Muscles and joints:</strong> arthritis, with stiffness and reduced range of motion, and muscle loss often along the topline.</li>
<li><strong>Endocrine and immune:</strong> Cushing syndrome can lead to laminitis and raises infection risk because elevated cortisol weakens the immune response.</li>
<li><strong>Respiratory:</strong> heaves (recurrent airway obstruction) tends to worsen with age.</li>
<li><strong>Nervous:</strong> coordination may decline slightly; neck arthritis or spinal changes can cause progressive loss of coordination.</li>
<li><strong>Skin:</strong> lumps, often melanomas in gray horses, and red or raised spots on lightly haired skin around the eyes and muzzle. The University of Minnesota says early detection often allows successful local treatment.</li>
</ul>
<h2>Other points from the sources</h2>
<ul>
<li>Oklahoma State says about half of horses over 15 have osteoarthritis and that owners often miss lameness and hoof problems that veterinarians later diagnose.</li>
<li>The University of Georgia says arthritis is one of the most common soundness problems in older horses and can often be managed with considerable success. It says PPID most commonly occurs in horses in their 20s.</li>
</ul>
<h2>When to call</h2>
<p>The University of Georgia says to contact a veterinarian as soon as possible if PPID signs appear. The University of Minnesota lists arthritis signs, colic, weight loss or loose manure, lumps, laminitis and progressive loss of coordination as warning signs. See <a href="/qa/lameness/arthritis-causes-treatment-and-outlook/">arthritis</a>, <a href="/qa/metabolic/signs-of-ppid-cushings/">signs of PPID</a> and <a href="/qa/senior-care/why-is-my-older-horse-losing-weight/">weight loss</a>.</p>
<h2>What the sources do not cover</h2>
<p>They give little on treatment of heart, respiratory or reproductive conditions, and no diagnoses can be made from this page.</p>''',
  src=['umnsenior','okolder','ugaolder'], rel=['why-is-my-older-horse-losing-weight','caring-for-a-senior-horse','feeding-a-senior-horse']),

 dict(slug='exercise-and-saddle-fit-for-older-horses', ids=[], urgent=False,
  q='How much should I exercise an older horse, and does saddle fit change?',
  title='Exercise and Saddle Fit for Older Horses',
  meta='Daily light exercise or turnout, longer warm-ups and cool-downs, regular hoof trims and saddle fit checks help older horses. Ask your vet about workload.',
  short='Extension sources recommend daily light exercise or turnout, longer warm-ups and cool-downs, regular hoof trimming and regular saddle fit checks, since older horses often lose back muscle. Both overwork and inactivity can harm arthritic joints, so ask your veterinarian to guide the workload.',
  body='''<h2>Exercise</h2>
<ul>
<li>Daily light exercise or turnout helps maintain usefulness, and older horses need longer warm-ups and cool-downs (University of Minnesota; Oklahoma State).</li>
<li>For arthritis, adjust workload; both overwork and inactivity can harm joints (University of Minnesota).</li>
<li>Consistent exercise helps maintain mobility (Oklahoma State). The University of Georgia adds that turnout and exercise matter for older horses that gain too much weight.</li>
</ul>
<h2>Hooves and comfort</h2>
<p>The University of Minnesota says regular hoof trimming supports balanced weight bearing and reduces joint stress. The University of Georgia says hoof neglect and poor hoof growth can worsen arthritis. Oklahoma State advises a comfortable place to lie down that is easy to rise from, and says reluctance to lift a hoof or stand for the farrier may indicate foot pain.</p>
<h2>Saddle fit</h2>
<p>If the horse is still ridden, check saddle fit regularly. The University of Minnesota says senior horses often have less back muscle, which makes them more prone to saddle sores.</p>
<h2>When to ask your veterinarian</h2>
<p>Stiffness, swelling, lameness or limited range of motion are arthritis signs listed by the University of Minnesota. The sources give no exercise schedules or limits, so ask your veterinarian what suits your horse. See <a href="/qa/lameness/arthritis-causes-treatment-and-outlook/">arthritis</a> and <a href="/qa/senior-care/caring-for-a-senior-horse/">caring for a senior horse</a>.</p>''',
  src=['umnsenior','okolder','ugaolder'], rel=['caring-for-a-senior-horse','common-health-problems-in-older-horses']),
]


S.update({
 'umnsenior': ('University of Minnesota Extension — Caring for your senior horse (J. Wilson, DVM; L. Bullock; reviewed 2024)', 'https://extension.umn.edu/horse-health/caring-your-senior-horse'),
 'ucdlife': ('UC Davis Center for Equine Health — Caring for Horses Through Life and Death (Horse Report, Oct 2013)', 'https://ceh.vetmed.ucdavis.edu/node/2841'),
 'msuqol': ('Michigan State University Veterinary Medical Center — Determining Quality of Life', 'https://cvm.msu.edu/hospital/services/equine-services/for-owners/making-difficult-decisions/determining-quality-of-life'),
})

PAGES.extend([

 dict(slug='what-a-senior-horse-health-review-should-include', ids=['VET-QA-0538'], urgent=False,
  q="What should a senior horse's routine health review include?",
  title='What a Senior Horse Health Review Should Include',
  meta='University of Minnesota Extension: senior horses benefit from annual or twice-yearly exams covering teeth, weight, soundness, vaccines and sometimes bloodwork.',
  short='University of Minnesota Extension says a senior horse should have an annual or semiannual exam that includes a dental check, a weight estimate and body condition score, a soundness check, vaccine planning, and optional routine blood and urine tests. The findings are used to plan health care and nutrition for the next 6 to 12 months.',
  body='''<h2>The exam (University of Minnesota Extension, reviewed 2024)</h2>
<ul>
<li>Dental check, and at least yearly dental care.</li>
<li>Bodyweight estimate and body condition score.</li>
<li>Soundness check.</li>
<li>Vaccine planning, since vaccines and deworming continue after retirement.</li>
<li>Optional routine blood and urine tests to catch subtle age-related organ problems.</li>
</ul>
<h2>Changes the page says to watch for</h2>
<ul>
<li><strong>Digestive:</strong> tooth wear or loss, weight loss or loose manure, and higher colic risk.</li>
<li><strong>Muscles and joints:</strong> arthritis, laminitis linked to Cushing's syndrome, and muscle loss along the topline.</li>
<li><strong>Immune and endocrine:</strong> greater infection risk, worsened by Cushing's syndrome.</li>
<li><strong>Respiratory:</strong> recurrent airway obstruction (heaves) tends to progress.</li>
</ul>
<h2>Between exams</h2>
<ul>
<li>Watch gray horses for melanomas, and check white skin areas for reddened or raised spots.</li>
<li>Check saddle fit, since older horses often have less back muscle.</li>
<li>Keep up regular hoof trimming, and manage arthritis with weight control, light daily activity and vet-guided supplements or medications.</li>
</ul>
<h2>What the source does not cover</h2>
<p>It does not set a fixed age at which a horse becomes a senior or list specific blood tests. See <a href="/qa/senior-care/caring-for-a-senior-horse/">caring for a senior horse</a> and <a href="/qa/senior-care/common-health-problems-in-older-horses/">common health problems in older horses</a>.</p>''',
  src=['umnsenior'], rel=['caring-for-a-senior-horse','common-health-problems-in-older-horses','feeding-a-senior-horse']),

 dict(slug='how-to-monitor-an-older-horses-quality-of-life', ids=['VET-QA-0537'], urgent=False,
  q="How can I monitor an older horse's quality of life?",
  title="How to Monitor an Older Horse's Quality of Life",
  meta='UC Davis Center for Equine Health suggests recording movement, eating, drinking and body weight daily and reviewing the trend.',
  short='UC Davis Center for Equine Health suggests recording movement, eating, drinking and body weight over time and reviewing the trend. Watch for a horse that cannot rise, poor appetite or dental problems, low water intake, and loss of 20% or more of body weight, and assess quality of life at regular intervals.',
  body='''<h2>Daily observations (UC Davis Center for Equine Health)</h2>
<ul>
<li>Record Movement, Eating, Drinking and body Weight over time, then review the trend.</li>
<li>Check whether the horse can rise from lying down.</li>
<li>Watch for constant struggling during simple movement, poor appetite or dental problems, inadequate water intake, and a loss of 20% or more of body weight.</li>
</ul>
<h2>Quality of life assessment</h2>
<ul>
<li>Assess the horse at regular intervals, considering environment, nutrition, behavior, medical measures and the owner's observations.</li>
<li>Include emotional distress such as fear, anxiety, boredom, frustration, loneliness, separation distress and depression.</li>
</ul>
<h2>What to do with the records</h2>
<p>Michigan State University's veterinary hospital lists questions to discuss with your veterinarian, including whether the horse is in pain, still engaged with life or seems depressed, and what care it will need. See <a href="/qa/senior-care/talking-with-your-vet-about-euthanasia-and-end-of-life-planning/">talking with your vet about end-of-life planning</a>.</p>
<h2>What the sources do not cover</h2>
<p>This page gives no scoring scale. The UC Davis piece originally appeared in the October 2013 Horse Report.</p>''',
  src=['ucdlife','msuqol'], rel=['caring-for-a-senior-horse','common-health-problems-in-older-horses','why-is-my-older-horse-losing-weight']),

 dict(slug='talking-with-your-vet-about-euthanasia-and-end-of-life-planning', ids=['VET-QA-0602'], urgent=False,
  q='How can I discuss humane euthanasia and an end-of-life plan with my vet?',
  title='Talking With Your Vet About Euthanasia and End-of-Life Plans',
  meta='Michigan State and UC Davis: discuss pain, prognosis and quality of life early, and write down timing, who is present, aftercare and who can authorize.',
  short='Michigan State University lists questions to discuss with your veterinarian, including pain, likely duration, prognosis, care needs and cost. UC Davis suggests discussing timing, who is present, location and aftercare early, and writing an advance directive. Your veterinarian can help you weigh the decision but cannot make it for you.',
  body='''<h2>Questions to discuss (Michigan State University)</h2>
<ul>
<li>Is the horse in pain or distress, and how long is the suffering likely to last?</li>
<li>Could the horse recover, even partly, or regain some usefulness?</li>
<li>What special care will it need, and can you provide it and keep covering its costs?</li>
<li>Is the horse still engaged with life, or does it seem depressed? What alternatives are available?</li>
</ul>
<p>The page lists signs where euthanasia may be considered, including chronic or incurable pain that cannot be managed, continuous pain medication with poor quality of life, continuous confinement to a box stall, no chance of survival, or a medical condition that makes the horse a danger to itself or its handlers. Your veterinarian can help you weigh the decision but cannot make it for you, and a second opinion is a sensible step if you are unsure.</p>
<h2>Planning ahead (UC Davis Center for Equine Health)</h2>
<ul>
<li>Work with your veterinarian early to discuss timing, who should be present, location and aftercare.</li>
<li>Prepare a written advance directive covering the horse's identity, insurance details, emergency contacts, veterinarians, treatment wishes, financial limits and aftercare preferences.</li>
<li>Name who may authorize euthanasia if you cannot be reached, give a copy to the barn manager if the horse is boarded, and update the document yearly.</li>
<li>UC Davis lists endpoints such as untreatable severe pain, a 20% loss of normal body weight, and inability to reach food and water.</li>
</ul>
<h2>What the sources do not cover</h2>
<p>This page does not describe the procedure or give legal rules, which vary by location; ask your veterinarian. See <a href="/qa/senior-care/how-to-monitor-an-older-horses-quality-of-life/">how to monitor quality of life</a>.</p>''',
  src=['msuqol','ucdlife'], rel=['how-to-monitor-an-older-horses-quality-of-life','caring-for-a-senior-horse']),
])
