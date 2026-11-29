# -*- coding: utf-8 -*-
"""Hay, forage, water and weight Q&A (source-first; package records 0501-0514 used only as question prompts). Same rules as qa_colic.py. No grain or supplement doses."""
import qa_colic as C
S = dict(C.S)
S.update({
 'umnhay': ('University of Minnesota Extension — Hay in Horse Diets', 'https://extension.umn.edu/agriculture/animals-and-livestock/horse/hay-in-horse-diets'),
 'umnanalysis': ('University of Minnesota Extension — Understanding Your Hay Analysis', 'https://extension.umn.edu/horse-nutrition/understanding-your-hay-analysis'),
 'umnbalancer': ('University of Minnesota Extension — Feeding Your Horse a Ration Balancer', 'https://extension.umn.edu/horse-nutrition/feeding-your-horse-ration-balancer'),
 'okwater': ('Oklahoma State University Extension — Water: The Most Important Nutrient', 'https://extension.okstate.edu/fact-sheets/water-the-most-important-nutrient.html'),
 'osubcs': ('Ohio State University Extension — Evaluating Body Composition of Horses (H. Zynda, AS-1024; 2022)', 'https://ohioline.osu.edu/factsheet/as-1024'),
 'ugamold': ('University of Georgia Extension Forage Team — Look Out for Moldy Hay (L. Ray; 2017)', 'https://site.extension.uga.edu/forageteam/2017/03/look-out-for-moldy-hay'),
 'ugamold2': ('University of Georgia Extension Forage Team — Watch Out for Moldy Hay (2022)', 'https://site.extension.uga.edu/forageteam/2022/01/watch-out-for-moldy-hay'),
 'usuforage': ('Utah State University Extension — Equine Nutrition: Forages (reviewed March 2010)', 'https://extension.usu.edu/equine/research/equine-nutrition-forages.php'),
 'ukhay': ('University of Kentucky Cooperative Extension — Choosing Hay for Horses (L. Lawrence, R. Coleman, J. Henning; ID-146)', 'https://afs.afs.prod-web.ca.uky.edu/sites/afs.ca.uky.edu/files/id146.pdf'),
 'aceshay': ('Alabama Cooperative Extension System — Estimating and Supplying Equine Forage Requirements (ANR-3153; 2025)', 'https://www.aces.edu/wp-content/uploads/2025/05/ANR-3153_EstimatingandSupplyingEquineForageRequirments_081525aL-G.pdf'),
 'ugahydr': ('University of Georgia Elevated Equine — Keeping Horses Hydrated (July 2025)', 'https://elevatedequine.uga.edu/2025/07/keeping-horses-hydrated'),
})
HELD = {}
PAGES = [
 dict(slug='how-much-hay-should-a-horse-eat-each-day', ids=['VET-QA-0501'], urgent=False,
  q='How much hay should my horse eat each day?',
  title='How Much Hay Should a Horse Eat Each Day?',
  meta='Extension sources say most horses need about 2 percent of body weight in hay daily and at least 1 percent in forage. Needs vary; ask your vet.',
  short='The University of Minnesota says horses need at least 1 percent of body weight in roughage daily, and most should get about 2 percent in hay. Needs change with age, work, growth, pregnancy and lactation, so ask your veterinarian or extension office about your horse.',
  body='''<h2>What the sources say</h2>
<ul>
<li>Horses need at least 1 percent of body weight in roughage each day; given free access they will eat 2 to 2.5 percent, and most horses should get about 2 percent (University of Minnesota).</li>
<li>Forage should make up at least half the daily ration for any class of horse (University of Minnesota).</li>
<li>Alabama Extension gives 1 percent as the absolute minimum, usually reserved for heavily worked horses on high-grain diets, and about 2 percent as a starting target.</li>
<li>For an idle adult, good-quality grass hay alone can meet nutrient needs (University of Minnesota). Heavier work usually calls for a grain-based concentrate.</li>
</ul>
<h2>What changes the amount</h2>
<p>Minnesota says needs depend on age, weight, activity, growth, and pregnancy or lactation. To use a percentage you need an estimate of body weight; see <a href="/qa/feeding/how-to-estimate-your-horses-weight-and-body-condition/">estimating weight and body condition</a>. Cold weather also raises energy needs; see <a href="/qa/winter-care/feeding-horses-in-cold-weather/">feeding in cold weather</a>.</p>
<h2>When to ask your veterinarian</h2>
<p>Call your veterinarian if a horse stops eating or shows colic signs; see the <a href="/emergency/not-eating/">not eating guide</a>. A horse that needs to gain or lose weight, or has a metabolic problem, needs a plan from your veterinarian; see <a href="/qa/metabolic/safe-weight-management-for-horses/">safe weight management</a>.</p>
<h2>What the sources do not cover</h2>
<p>This page gives no grain amounts. The sources point to the National Research Council <em>Nutrient Requirements of Horses</em> for detailed calculations.</p>''',
  src=['umnhay','aceshay'], rel=['grass-hay-or-alfalfa-for-horses','how-to-estimate-your-horses-weight-and-body-condition','how-to-tell-if-hay-is-unsafe-to-feed']),

 dict(slug='grass-hay-or-alfalfa-for-horses', ids=['VET-QA-0502'], urgent=False,
  q='Should I feed grass hay or alfalfa?',
  title='Grass Hay or Alfalfa for Horses?',
  meta='Alfalfa is higher in energy, protein and calcium than grass hay. Extension sources favor grass or grass-alfalfa mixes for idle or lightly worked horses.',
  short='Extension sources say alfalfa is higher than grass hay in energy, protein and calcium. Grass hay or a grass-alfalfa mix is generally preferred for idle or lightly worked horses, while growing horses, lactating mares and performance horses may need more nutrient-dense hay. Ask your veterinarian.',
  body='''<h2>How they differ</h2>
<ul>
<li>Alfalfa is higher than grass hay in digestible energy, amino acids and calcium (University of Minnesota). Legumes such as alfalfa and clover are typically much higher in protein and calcium than grass hays (University of Kentucky).</li>
<li>The nutrient content within any hay type depends heavily on how mature the plants were when cut; less mature forage is more nutrient-dense (University of Minnesota; University of Kentucky).</li>
</ul>
<h2>Which horses suit which hay</h2>
<ul>
<li>Utah State says the preferred feed for idle or lightly worked horses is grass hay or a grass-alfalfa mix rather than straight alfalfa, and notes a possible calcium-phosphorus imbalance when feeding straight alfalfa without an appropriate mineral mix.</li>
<li>Minnesota says alfalfa may meet the needs of light or moderate work, and grass hay or grass-alfalfa mixes suit growing horses. If feeding a lot of alfalfa, keep the calcium-to-phosphorus ratio near 3 to 1 and never inverted.</li>
<li>Kentucky says higher-nutrient hay suits growing horses, lactating mares and performance horses, while mid- or late-maturity grass hay or alfalfa often suits horses with low nutrient needs.</li>
</ul>
<h2>Whichever you choose</h2>
<p>Utah State says hay should be bright, clean and fresh, and free of dust, mold and contaminants. See <a href="/qa/feeding/how-to-tell-if-hay-is-unsafe-to-feed/">how to tell if hay is unsafe</a>. Horses with insulin resistance, Cushing disease or a history of laminitis need hay chosen with your veterinarian; see <a href="/qa/feeding/how-to-read-a-hay-analysis/">how to read a hay analysis</a>.</p>
<h2>What the sources do not cover</h2>
<p>They do not name a best hay for every horse. Local availability matters, and your county extension office can help you find and compare hay.</p>''',
  src=['umnhay','usuforage','ukhay'], rel=['how-to-read-a-hay-analysis','how-to-tell-if-hay-is-unsafe-to-feed','how-much-hay-should-a-horse-eat-each-day']),

 dict(slug='how-to-read-a-hay-analysis', ids=['VET-QA-0504'], urgent=False,
  q='What should I look for in a hay analysis?',
  title='How to Read a Hay Analysis for Horses',
  meta='A hay analysis shows moisture, protein, fiber, energy, minerals and sugars. Learn what each value means and when to ask a nutritionist for help.',
  short='The University of Minnesota says a hay analysis reports moisture, protein, fiber, energy, minerals, and sugars and starch. Ask for a horse analysis, test each field and cutting separately, compare on a dry matter basis, and work with a horse nutritionist to balance the ration.',
  body='''<h2>Getting it done</h2>
<ul>
<li>Request a horse analysis and test each field and each cutting separately (University of Minnesota).</li>
<li>Check with your lab or county extension office for sampling instructions.</li>
</ul>
<h2>Main values, per University of Minnesota</h2>
<ul>
<li><strong>As-fed versus dry matter:</strong> as-fed includes the water in the hay; dry matter removes it. Use one column consistently; Minnesota recommends dry matter.</li>
<li><strong>Moisture:</strong> about 10 to 15 percent is ideal. Above about 16 percent hay can mold without a preservative, and at very high moisture there is a risk of severe heating and fire.</li>
<li><strong>Crude protein:</strong> most adult horses at maintenance need about 10 percent, and Minnesota gives typical ranges for grass, mixed and legume hays.</li>
<li><strong>ADF and NDF:</strong> fiber values. ADF indicates digestibility, and NDF relates to how much a horse will eat. Lower is better for ADF.</li>
<li><strong>Digestible energy:</strong> used to balance the energy in a ration.</li>
<li><strong>Calcium and phosphorus:</strong> the ratio matters as well as the amounts.</li>
<li><strong>NSC (starch plus water-soluble sugars):</strong> helps identify hay for sugar- or starch-sensitive horses, such as those with insulin resistance or laminitis. Minnesota advises that these horses avoid hay above about 10 to 12 percent NSC or have it soaked first; ask your veterinarian before changing the diet of such a horse.</li>
</ul>
<h2>Next step</h2>
<p>Minnesota says to consult a horse nutritionist after you receive the results to balance the ration, especially if hay quality is a concern or the horse has nutrition problems. See <a href="/qa/feeding/ration-balancers-and-supplements-for-horses/">ration balancers and supplements</a>.</p>
<h2>What the source does not cover</h2>
<p>It does not describe how to take the sample itself.</p>''',
  src=['umnanalysis','umnhay'], rel=['ration-balancers-and-supplements-for-horses','grass-hay-or-alfalfa-for-horses','how-to-tell-if-hay-is-unsafe-to-feed']),

 dict(slug='how-to-tell-if-hay-is-unsafe-to-feed', ids=['VET-QA-0505'], urgent=True,
  q='How can I tell whether hay is unsafe to feed?',
  title='How to Tell if Hay Is Unsafe to Feed a Horse',
  meta='Moldy, dusty or contaminated hay can harm horses. Extension sources say hay should be bright, clean and fresh. Call your vet for colic or breathing signs.',
  short='Extension sources say hay should be bright, clean and fresh and free of dust, mold and contaminants, and that horses are particularly susceptible to moldy forage. Do not feed hay you suspect is moldy, and call your veterinarian if a horse shows colic signs, breathing trouble or stops eating.',
  body='''<h2>What the sources say</h2>
<ul>
<li>Hay should be bright, clean and fresh, and free of dust, mold and other contaminants (Utah State).</li>
<li>Horses are noted as being particularly susceptible to moldy forages, more so if the feed is very dusty or fed in a poorly ventilated area (University of Georgia).</li>
<li>Georgia says mold can cause digestive upset and colic in horses.</li>
<li>Mold can grow on hay with moisture above about 14 to 15 percent (University of Georgia), and Minnesota notes that very wet hay can heat and carry a fire risk.</li>
<li>Dry hay can draw moisture from humid air, particularly on the outer part of the exposed surface (University of Georgia).</li>
</ul>
<h2>What to do</h2>
<ul>
<li>Do not feed hay you suspect is moldy. The sources used here give no safe level of mold for horses.</li>
<li>If you cannot judge a bale, a laboratory test can check moisture and nutrients; see <a href="/qa/feeding/how-to-read-a-hay-analysis/">how to read a hay analysis</a>. Minnesota describes laboratory analysis as the best way to judge hay quality.</li>
</ul>
<h2>Call your veterinarian</h2>
<p>Call your veterinarian for colic signs, coughing or labored breathing, or a horse that stops eating after a feed change. See the <a href="/emergency/colic-emergency/">colic emergency guide</a>, the <a href="/emergency/not-eating/">not eating guide</a>, and <a href="/qa/respiratory/">respiratory questions</a>.</p>
<h2>What the sources do not cover</h2>
<p>This page does not list other hay hazards such as blister beetles or botulism; ask your veterinarian or extension office about risks in your area.</p>''',
  src=['usuforage','ugamold','ugamold2','umnanalysis'], rel=['how-to-read-a-hay-analysis','grass-hay-or-alfalfa-for-horses','how-much-hay-should-a-horse-eat-each-day']),

 dict(slug='ration-balancers-and-supplements-for-horses', ids=['VET-QA-0506', 'VET-QA-0514'], urgent=False,
  q='Does my horse need a ration balancer or a supplement?',
  title='Ration Balancers and Supplements for Horses',
  meta='A ration balancer supplies vitamins and trace minerals without adding energy. Extension sources say a hay analysis is the best way to find real gaps.',
  short='The University of Minnesota says a ration balancer is a concentrated feed that supplies the vitamins and trace minerals forage may lack, without adding energy. A hay analysis is the best way to find nutrient gaps; ask your veterinarian or a horse nutritionist before adding supplements.',
  body='''<h2>What a ration balancer is</h2>
<p>A commercial feed that supplies trace minerals and vitamins, fed in small amounts and adding no energy (University of Minnesota).</p>
<h2>Who may need one, per Minnesota</h2>
<ul>
<li>Horses that get enough energy from forage but whose hay or pasture lacks vitamins and trace minerals.</li>
<li>Horses fed hay plus cereal grains such as oats or corn, because grains are poor sources of trace minerals and vitamins.</li>
</ul>
<h2>When a commercial feed can replace it</h2>
<p>Only if the feed is designed to supply all essential vitamins and minerals, is fed as the manufacturer directs, and matches the horse type, such as a performance feed for performance horses. Cutting the amount fed to save money or manage weight also cuts the vitamins and minerals.</p>
<h2>Finding real gaps</h2>
<p>Minnesota says laboratory analysis is the best way to judge hay and find nutrient gaps. See <a href="/qa/feeding/how-to-read-a-hay-analysis/">how to read a hay analysis</a>. Ask your veterinarian or a horse nutritionist before adding other supplements. Needs differ for breeding mares; see <a href="/qa/mare-foaling/feeding-a-mare-in-late-pregnancy-and-lactation/">feeding a mare in late pregnancy and lactation</a>.</p>
<h2>What the sources do not cover</h2>
<p>This page names no brands and gives no feeding amounts. It does not cover supplements for specific conditions.</p>''',
  src=['umnbalancer','umnhay'], rel=['how-to-read-a-hay-analysis','how-much-hay-should-a-horse-eat-each-day']),

 dict(slug='how-much-water-and-salt-does-a-horse-need', ids=['VET-QA-0512', 'VET-QA-0513'], urgent=False,
  q='How much water does my horse need each day, and does it need extra salt?',
  title='How Much Water and Salt Does a Horse Need?',
  meta='A 1,000-pound horse drinks about 10 gallons a day, more in heat or work. Extension sources advise free access to water and salt. Call your vet if it stops.',
  short='Oklahoma State says a 1,000-pound horse drinks about 10 gallons a day, with more needed in heat, with work and during lactation. Georgia says free-choice salt helps meet sodium needs and encourages drinking. A horse that stops drinking or eating needs a call to your veterinarian.',
  body='''<h2>Water</h2>
<ul>
<li>A horse must replace what it loses through manure, urine, sweat, breathing and, for mares, milk; a 1,000-pound horse drinks about 10 gallons a day (Oklahoma State).</li>
<li>Forage-heavy diets raise water needs, while lush pasture holds water so horses drink less (Oklahoma State).</li>
<li>Heat, sweating and exercise raise needs sharply; horses may need up to three weeks to acclimate to heat, and lactation can raise a mare needs by roughly 50 to 75 percent (Oklahoma State).</li>
<li>Overly dry manure raises impaction colic risk (Oklahoma State).</li>
</ul>
<h2>Salt and electrolytes</h2>
<ul>
<li>Georgia says free-choice plain salt blocks or loose salt help meet daily sodium needs and encourage drinking, and gives about 1 to 2 ounces of salt a day for a 1,000-pound horse, more if sweating.</li>
<li>Georgia advises against giving electrolytes daily without need, and says they are not a substitute for free-choice salt and can irritate a dehydrated horse. Always offer clean water alongside electrolytes.</li>
<li>Oklahoma State says horses that eat a lot of salt urinate more, so heavy salt eaters may need intake limited to the daily requirement.</li>
</ul>
<h2>Call your veterinarian</h2>
<p>Call your veterinarian if a horse stops drinking or eating, or shows colic signs. See <a href="/qa/exercise/signs-of-dehydration-in-horses/">signs of dehydration</a>, <a href="/qa/hot-weather/water-and-electrolytes-for-horses-in-hot-weather/">water and electrolytes in hot weather</a> and <a href="/qa/winter-care/water-in-winter-and-impaction-colic-risk/">water in winter</a>.</p>
<h2>What the sources do not cover</h2>
<p>Oklahoma State lists no specific signs of too little water. This page gives no electrolyte products or amounts.</p>''',
  src=['okwater','ugahydr'], rel=['how-much-hay-should-a-horse-eat-each-day','ration-balancers-and-supplements-for-horses']),

 dict(slug='how-to-estimate-your-horses-weight-and-body-condition', ids=['VET-QA-0510'], urgent=False,
  q='How can I estimate my horse weight without a scale?',
  title='How to Estimate Your Horse Weight and Body Condition',
  meta='A livestock scale is most accurate; a weight tape or girth formula gives an estimate. Pair it with body condition scoring and track trends over time.',
  short='Ohio State Extension says a livestock scale is most accurate, a weight tape reads lighter than a scale for many horses, and a formula using heart girth and body length can estimate weight. Body condition scoring on the 1 to 9 Henneke scale shows fat cover. Track trends over time.',
  body='''<h2>Estimating weight</h2>
<ul>
<li>A livestock scale is the most accurate. You can also weigh a truck and trailer with and without the horse and subtract (Ohio State).</li>
<li>Weight tapes usually read lighter than the scale, and the difference varies by horse. Use the same tape and the same spot on the withers each time to track trends (Ohio State).</li>
<li>Without a tape, Ohio State describes a formula: measure heart girth and body length in inches, square the girth, multiply by length and divide by 330 to get pounds.</li>
</ul>
<h2>Body condition and crest</h2>
<ul>
<li>Body condition scoring rates fat cover from 1 to 9 by sight and touch over six body areas; 5 is the general ideal, but the best target depends on workload and age (Ohio State).</li>
<li>Many horses are overweight and owners often underestimate fat. Over-conditioning raises metabolic, heat-stress and joint risks; under-conditioning can point to disease, injury or parasites (Ohio State).</li>
<li>A cresty neck score of 3 or higher signals higher risk of metabolic problems including laminitis (Ohio State). Muscle can look like a crest.</li>
</ul>
<h2>Tracking</h2>
<p>Ohio State recommends regular evaluations with written and photo records, because body composition changes slowly. It gives no set schedule. Rapid weight loss or a horse eating normally but losing weight needs your veterinarian; see <a href="/qa/senior-care/why-is-my-older-horse-losing-weight/">why a horse loses weight</a> and <a href="/qa/metabolic/safe-weight-management-for-horses/">safe weight management</a>.</p>
<h2>What the sources do not cover</h2>
<p>This page does not set a target weight for your horse. Make diet changes with your veterinarian or a nutritionist.</p>''',
  src=['osubcs'], rel=['how-much-hay-should-a-horse-eat-each-day','ration-balancers-and-supplements-for-horses']),
]


S.update({
 'azblister': ('University of Arizona Cooperative Extension — Blister Beetles (AZ1796, 2019)', 'https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1796-2019.pdf'),
})

PAGES.extend([
 dict(slug='blister-beetles-in-alfalfa-hay', ids=['VET-QA-0572'], urgent=True,
  q='What should I know about blister beetles in alfalfa hay?',
  title='Blister Beetles in Alfalfa Hay and Horses',
  meta='University of Arizona: blister beetles in alfalfa hay carry cantharidin, which stays toxic when dead. If suspected, stop feeding the hay and call your vet.',
  short='The University of Arizona says blister beetles in alfalfa hay, cubes or pellets carry cantharidin, a toxin that stays toxic in dead beetles and to which horses are especially susceptible. If poisoning is suspected, stop feeding the hay immediately and call your veterinarian.',
  body='''<h2>What they are</h2>
<p>The University of Arizona describes blister beetles as a beetle family with about 300 U.S. species, 0.5 to 1.5 inches long, usually black, brown or gray and sometimes with bright spots or stripes. They produce cantharidin, which is harmful to all livestock and especially to horses. It is released when a beetle is crushed or handled roughly, and it stays toxic in dead beetles in hay.</p>
<h2>Which hay is at risk</h2>
<ul>
<li>Alfalfa in baled hay, cubes or pellets can carry blister beetles.</li>
<li>Beetles are drawn to blooming alfalfa and flowering weeds, so hay cut late or near field edges is more likely to contain them.</li>
<li>Hay cut with a mechanical conditioner is more likely to contain crushed beetles.</li>
</ul>
<h2>Signs listed</h2>
<ul>
<li>Blisters or sores on the lips, tongue and gums; heavy salivation; refusing food or water.</li>
<li>Colic, diarrhea and possibly bloody feces; frequent urination, sometimes blood-tinged.</li>
<li>Lethargy, stiff gait and "thumps," a rhythmic twitching of the diaphragm and abdominal muscles.</li>
<li>In severe cases, rapid shock or sudden death.</li>
</ul>
<h2>If you suspect it</h2>
<p>Stop feeding the hay immediately, watch other horses closely and call your veterinarian. The University of Arizona says there is no specific antidote, so treatment is supportive, and the outlook is poor for severe cases.</p>
<h2>Prevention</h2>
<ul>
<li>Buy alfalfa from growers who scout fields and follow an integrated pest management plan.</li>
<li>If you buy through a dealer, ask about the grower's practices.</li>
<li>Inspect all hay and feed as you use it for beetles or beetle parts, which can be hard to spot.</li>
<li>Be cautious with hay cut after bloom or harvested with conditioning or "all-in-one" methods.</li>
</ul>
<h2>What the source does not cover</h2>
<p>The publication does not give a way to confirm a whole hay supply is free of beetles, or advice on sampling or disposing of suspect bales. See <a href="/qa/feeding/how-to-tell-if-hay-is-unsafe-to-feed/">how to tell if hay is unsafe</a> and <a href="/qa/feeding/grass-hay-or-alfalfa-for-horses/">grass hay or alfalfa</a>.</p>''',
  src=['azblister'], rel=['how-to-tell-if-hay-is-unsafe-to-feed','grass-hay-or-alfalfa-for-horses']),
])


S.update({
 'aaeplam': ('AAEP — Laminitis: Prevention and Treatment (old.aaep.org)', 'https://old.aaep.org/horsehealth/laminitis-prevention-treatment'),
})

PAGES.extend([
 dict(slug='what-to-do-if-a-horse-breaks-into-the-feed-room', ids=['VET-QA-0576'], urgent=True,
  q='What should I do if my horse breaks into the feed room and eats a large amount of grain?',
  title='Horse Broke Into the Feed Room: What to Do',
  meta='AAEP: if a horse breaks into the feed room and binges on grain, call your veterinarian immediately, before symptoms appear. Laminitis can follow.',
  short='The AAEP says to call your veterinarian immediately after a grain binge, before symptoms appear, so corrective action can start early. Do not wait for signs of laminitis. For a horse being treated for laminitis, the AAEP says to stop all grain-based feeds and pasture and feed only grass hay until your veterinarian advises otherwise.',
  body='''<h2>What the AAEP says to do</h2>
<ul>
<li>Call your veterinarian immediately, before symptoms appear, so corrective action can start early.</li>
<li>Treat suspected laminitis as a medical emergency and contact your veterinarian right away.</li>
<li>For a horse being treated for laminitis, the AAEP says to stop all grain-based feeds and pasture and feed only grass hay until your veterinarian advises otherwise; ask your veterinarian what to feed after a binge.</li>
<li>Store all grain securely out of the horse's reach.</li>
</ul>
<h2>Early signs of acute laminitis (AAEP)</h2>
<ul>
<li>Lameness, especially when turning in circles, or shifting lameness while standing.</li>
<li>Heat in the feet and an increased digital pulse.</li>
<li>Pain in the toe region when hoof testers are applied, and a reluctant gait.</li>
<li>A "sawhorse stance," with the front feet stretched forward and the hind feet under the body.</li>
</ul>
<h2>What not to do</h2>
<p>Do not wait for symptoms to develop before calling after a grain binge.</p>
<h2>What the source does not cover</h2>
<p>The AAEP page does not say how much grain is dangerous, how to treat colic from overeating, or what to do about feed intended for other species. Your veterinarian will ask what and how much was eaten and when. See <a href="/qa/lameness/signs-of-laminitis-and-founder/">signs of laminitis</a> and <a href="/qa/lameness/preventing-laminitis-and-founder/">preventing laminitis</a>.</p>''',
  src=['aaeplam'], rel=[]),
])


S.update({
 'umnsoak': ('University of Minnesota Extension — Soaking your horse\'s hay', 'https://extension.umn.edu/horse-nutrition/soaking-your-horses-hay'),
 'psuhayfeed': ('Penn State Extension — Hay Feeders and the Potential to Reduce Hay Waste (updated June 16, 2025)', 'https://extension.psu.edu/hay-feeders-and-the-potential-to-reduce-hay-waste'),
 'petmdweightloss': ('PetMD — Weight Loss in Horses (A. King, DVM; reviewed by C. Morton, DVM; updated Nov 1, 2024)', 'https://petmd.com/horse/conditions/digestive/weight-loss-horses'),
})

PAGES.extend([

 dict(slug='should-you-soak-your-horses-hay', ids=['VET-QA-0509'], urgent=False,
  q="What should I consider before soaking hay for my horse?",
  title='Should You Soak Your Horse\'s Hay?',
  meta='University of Minnesota Extension: soaking hay 15 to 60 minutes lowers sugar, potassium and dust but also removes nutrients. Feed it right away.',
  short='The University of Minnesota says soaking lowers water-soluble carbohydrates, potassium and dust, and is used for horses with laminitis, PSSM, HYPP or COPD. The authors suggest 15 to 60 minutes, only when preferred hay is unavailable, feeding it right away, and adding extra hay to make up for lost dry matter.',
  body='''<h2>What soaking does (University of Minnesota Extension)</h2>
<ul>
<li>Grass hays that started above 12% NSC (sugar and starch) dropped to about 10 to 12% after 15 to 30 minutes. Longer soaks cut NSC further, with orchardgrass falling to about 4 to 5% after 12 hours.</li>
<li>Alfalfa was already under 10% NSC before soaking, so it generally does not need soaking for PSSM or laminitis.</li>
<li>One study found 30 minutes of soaking reduced respiratory problems in horses with COPD.</li>
</ul>
<h2>What it costs the diet</h2>
<ul>
<li>Dry matter loss was similar at 15, 30 and 60 minutes but greater at 12 hours. Add extra hay to make up the difference, or horses may lose weight or chew wood.</li>
<li>Magnesium and phosphorus decreased, more with longer soaking, and calcium loss depended on hay maturity. Crude protein did not change.</li>
<li>Potassium fell enough for horses with HYPP only after about 60 minutes, and alfalfa and orchardgrass remain high in potassium overall.</li>
</ul>
<h2>What the authors recommend</h2>
<ul>
<li>Soak 15 to 60 minutes, only when the preferred hay is not available.</li>
<li>Test the forage before and after soaking, with attention to NSC, potassium and mold.</li>
<li>Feed soaked hay immediately, because it limits mold growth, and pour the soaking water out in grassy areas horses cannot reach.</li>
<li>They do not recommend soaking longer than about an hour, because extended soaking lowers palatability and removes nutrients.</li>
</ul>
<h2>What the source does not cover</h2>
<p>It does not say whether your horse needs soaked hay. Ask your veterinarian or nutritionist, especially for a horse with laminitis or insulin resistance. See <a href="/qa/feeding/how-to-read-a-hay-analysis/">how to read a hay analysis</a> and <a href="/qa/feeding/how-much-hay-should-a-horse-eat-each-day/">how much hay a horse should eat</a>.</p>''',
  src=['umnsoak'], rel=['how-to-read-a-hay-analysis','how-much-hay-should-a-horse-eat-each-day']),

 dict(slug='how-to-reduce-hay-waste', ids=['VET-QA-0508'], urgent=False,
  q='How can I reduce hay waste without restricting my horse too much?',
  title='How to Reduce Hay Waste Without Restricting Forage',
  meta='Penn State Extension: hay feeders cut waste from about 57% for round bales on the ground to 5 to 33%. Keep forage available and check feeder safety.',
  short='Penn State Extension says feeders reduce hay waste: round bales on the ground wasted about 57% in one study, against 5 to 33% in feeders, and small square bales 13% on the ground against 1 to 5% in feeders. It advises that horses generally have forage available 24/7, so slow feeders should still provide enough hay.',
  body='''<h2>What the page reports (Penn State Extension, updated June 16, 2025)</h2>
<ul>
<li>Round bales on the ground: about 57% wasted (University of Minnesota). In feeders: 5 to 33%, depending on feeder type. A ring feeder cut waste to 5.5% against about 35% without (Sam Houston State University).</li>
<li>Small square bales: 1 to 5% wasted in feeders, against 13% on the ground.</li>
<li>Feeders paid for themselves in 1 to 20 months for round bales and 9 to 12 months for small bales.</li>
<li>Combining a hay net with a free-choice feeder slows eating and reduces waste.</li>
</ul>
<h2>Cautions for the horse</h2>
<ul>
<li><strong>Safety:</strong> nets or feeders at ground level can catch legs or shoes. Maintain feeders to remove sharp edges.</li>
<li><strong>Posture:</strong> nets tied above head height change back posture. Lower or ground-level feeders better mimic natural feeding.</li>
<li><strong>Teeth:</strong> avoid feeders where teeth contact metal grating, and choose soft mesh for slow feeders.</li>
<li><strong>Hay quality:</strong> covered feeders limit rain exposure and mold, and feeders should be cleaned regularly.</li>
<li><strong>Forage access:</strong> horses are generally suggested to have forage available 24/7, so slow feeders should still provide enough hay.</li>
</ul>
<h2>What the source does not cover</h2>
<p>The article does not address horse temperament or how to choose a feeder for a horse on a weight-loss plan. See <a href="/qa/feeding/how-much-hay-should-a-horse-eat-each-day/">how much hay a horse should eat</a>.</p>''',
  src=['psuhayfeed'], rel=['how-much-hay-should-a-horse-eat-each-day','how-to-tell-if-hay-is-unsafe-to-feed']),

 dict(slug='why-is-my-horse-losing-weight-despite-eating', ids=['VET-QA-0511'], urgent=False,
  q='Why is my horse losing weight despite eating normally?',
  title='Why a Horse Loses Weight Despite Eating Normally',
  meta='PetMD, written and reviewed by veterinarians: causes include dental problems, parasites, poor absorption, sand, metabolic disease and infection. See your vet.',
  short='PetMD lists poor absorption (common in seniors), parasites, sand colic, dental problems, kidney or liver disease, metabolic disease such as Cushing\'s, infections and cancer. It suggests checking body condition, teeth, herd behavior at feeding time and parasite history, and it says weight loss often needs a veterinary workup.',
  body='''<h2>Causes listed (PetMD)</h2>
<ul>
<li>Poor absorption of nutrients in the digestive tract, common in senior horses.</li>
<li>Parasites, sand colic, and dental problems that prevent proper chewing.</li>
<li>Kidney or liver disease, and metabolic disease such as Cushing's disease.</li>
<li>Infections, including bacterial digestive infections, internal abscesses, equine infectious anemia, Lyme disease or EPM, and cancer.</li>
</ul>
<h2>What to check first</h2>
<ul>
<li>Body condition score and weight trends.</li>
<li>Dental condition, since pain or poor chewing can cause dropped feed.</li>
<li>Herd behavior at feeding time, in case other horses are taking its food.</li>
<li>Parasite control history and fecal egg counts.</li>
</ul>
<h2>When to call the vet</h2>
<p>PetMD sets no specific thresholds. It says weight loss is often a subtle sign of an underlying disease that may need a thorough workup, and that accompanying signs such as colic, diarrhea, lameness, poor appetite or low energy warrant a vet visit. A workup may include an exam with rectal palpation, fecal analysis, bloodwork and urinalysis, endocrine tests, ultrasound or endoscopy.</p>
<h2>What the source does not cover</h2>
<p>It does not give a target weight or a feeding plan. See <a href="/qa/gi/signs-of-malnutrition-in-horses/">signs of malnutrition</a> and <a href="/qa/senior-care/why-is-my-older-horse-losing-weight/">why an older horse loses weight</a>.</p>''',
  src=['petmdweightloss'], rel=['how-to-estimate-your-horses-weight-and-body-condition','how-much-hay-should-a-horse-eat-each-day']),
])


S.update({
 'msumini': ('Michigan State University Extension — Feeding the Miniature Horse, Bulletin E3068 (K. Waite; Oct 19, 2015)', 'https://www.canr.msu.edu/resources/feeding_the_miniature_horse_e3068'),
 'horsemini': ('The Horse — Caring for Minis, Donkeys, and Mules (D. Powell, PhD; Sept 3, 2026)', 'https://thehorse.com/1139079/caring-for-minis-donkeys-and-mules/'),
 'horseforage': ('The Horse — Do Horses Need Forage in Their Diet? (K. Davison, PhD; July 31, 2023)', 'https://thehorse.com/1122405/do-horses-need-forage-in-their-diet/'),
})

PAGES.extend([

 dict(slug='feeding-and-weight-checks-for-a-miniature-horse', ids=['VET-QA-0604'], urgent=False,
  q='How should I plan feeding and weight checks for a miniature horse?',
  title='Feeding and Weight Checks for a Miniature Horse',
  meta='Minis are prone to obesity. Michigan State and The Horse advise weighed forage, a target body condition score, regular weight checks and a grazing muzzle.',
  short='Michigan State University Extension says forage should be the base of a mini\'s diet at no less than 1% of body weight, with a target body condition score of 5 to 6. The Horse notes minis are prone to obesity, which raises the risk of hyperlipemia. Weigh the hay, check weight regularly and use a grazing muzzle if overweight.',
  body='''<h2>Planning the ration</h2>
<ul>
<li><strong>Forage:</strong> at least 1% of body weight (Michigan State, Waite, 2015); an average 200-pound mini should receive at least 2 to 4 pounds of forage daily. The Horse (Sept 2026) cites 1.5% to 2.0% of body weight, about 3 pounds for a 200-pound mini, and says to weigh the hay.</li>
<li>Choose fine, soft, leafy hay, and do not feed on the ground, because sand or dirt can cause colic.</li>
<li>Use grain only if forage does not meet needs, weigh rather than scoop it, and split it into small feedings. A ration balancer adds nutrients with few calories.</li>
<li>Overweight minis on pasture should wear a grazing muzzle, and access to early spring pasture should be limited to reduce laminitis risk.</li>
</ul>
<h2>Weight checks</h2>
<ul>
<li>Target a body condition score of 5 to 6 (Michigan State) or 5 (The Horse). Feel for the ribs weekly, especially under a heavy winter coat.</li>
<li>The Horse says weight tapes can be unreliable and cites a formula from Kentucky Equine Research using girth and body length.</li>
<li>Keep minis lean from the start, because losing weight is harder than preventing gain.</li>
</ul>
<h2>Call your veterinarian</h2>
<p>if appetite drops or the mini seems stressed or ill, because obesity raises the risk of hyperlipemia, which can be fatal without prompt treatment.</p>
<p>See <a href="/qa/feeding/how-to-estimate-your-horses-weight-and-body-condition/">weight and body condition</a>.</p>''',
  src=['msumini','horsemini'], rel=['how-to-estimate-your-horses-weight-and-body-condition','ration-balancers-and-supplements-for-horses','how-much-hay-should-a-horse-eat-each-day']),

 dict(slug='can-a-horse-be-fed-without-grain', ids=['VET-QA-0503'], urgent=False,
  q='Can my horse meet its nutritional needs without grain?',
  title='Can a Horse Do Well Without Grain?',
  meta='The Horse: forage should supply at least 1 lb of dry matter per 100 lb of body weight daily. Ask your vet or nutritionist whether your horse needs grain.',
  short='The Horse (Karen Davison, PhD, 2023) says forage should supply at least 1 pound of dry matter per 100 pounds of body weight daily, typically 1.5 to 2.5 pounds. The article does not say whether grain is needed. Ask your veterinarian or an equine nutritionist whether forage alone covers your horse.',
  body='''<h2>What the article says (The Horse, July 2023)</h2>
<ul>
<li>Minimum forage: at least 1 lb of dry matter per 100 lb of body weight daily, or 10 lb for a 1,000-lb horse.</li>
<li>Typical intake: 1.5 to 2.5 lb per 100 lb, or 15 to 25 lb for a 1,000-lb horse.</li>
<li>Pasture, long-stemmed hay, chopped hay, cubes, pellets and complete pelleted feed all count as forage, and horses can do fine on pelleted hay or a complete pelleted ration that supplies appropriate fiber.</li>
</ul>
<h2>What the article does not cover</h2>
<p>It does not say whether grain or concentrates are needed and does not discuss ration balancers. The author works for a feed manufacturer. Whether forage alone meets a particular horse's needs depends on its hay analysis, workload and condition. See <a href="/qa/feeding/how-to-read-a-hay-analysis/">how to read a hay analysis</a> and <a href="/qa/feeding/ration-balancers-and-supplements-for-horses/">ration balancers</a>.</p>''',
  src=['horseforage'], rel=['how-to-read-a-hay-analysis','ration-balancers-and-supplements-for-horses','how-much-hay-should-a-horse-eat-each-day']),
])
