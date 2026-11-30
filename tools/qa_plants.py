# -*- coding: utf-8 -*-
"""Toxic plants Q&A (source-first; no package records). Same rules as qa_colic.py. No plant amounts or doses."""
import qa_colic as C
S = dict(C.S)
S.update({
 'usefp1': ('US Equestrian / Hagyard Equine Medical Institute — Poisonous Plants: Five to Know (G. Tranquillo, DVM; May 16, 2017)', 'https://usef.org/media/press-releases/poisonous-plants-five-to-know'),
 'usefp2': ('US Equestrian / Hagyard Equine Medical Institute — Poisonous Plants: Five to Know, Part 2 (G. Tranquillo, DVM; May 22, 2017)', 'https://usef.org/media/press-releases/poisonous-plants-five-to-know-part-2'),
 'uconnplants': ('UConn Extension — Toxic Plants and Horses: Concerns and Prevention (J. Nadeau; EXT124, June 2025)', 'https://extension.uconn.edu/publication/toxic-plants-horses'),
 'ifasplants': ('University of Florida IFAS Extension — Toxic Plants of Florida for Horse Owners, VM247 (A. Schortinghouse, B. Sellers; no date shown)', 'https://ask.ifas.ufl.edu/publication/VM247'),
 'utplants': ('University of Tennessee Institute of Agriculture — Equine Toxicity Series: Poisonous Plants to Horses, W784-A (Kiningham, Ivey, Strickland; Oct 2018)', 'https://utia.tennessee.edu/publications/wp-content/uploads/sites/269/2023/10/W784-A.pdf'),
})
HELD = {}
PAGES = [
 dict(slug='what-to-do-if-a-horse-eats-a-poisonous-plant', ids=['VET-QA-0569'], urgent=True,
  q='What should I do if my horse eats a poisonous plant?',
  title='What to Do If a Horse Eats a Poisonous Plant',
  meta='Call your veterinarian right away, remove the horse from the plant or hay, and save a sample or photos of the plant. Some poisonings cause permanent damage.',
  short='Call your veterinarian right away. Remove the horse from the plant or contaminated hay, save a sample or clear photos of the whole plant, and note how much the horse may have eaten. Treatment is usually supportive care, and some poisonings cause permanent damage even when treated.',
  body='''<h2>Steps from the sources</h2>
<ul>
<li>Call your veterinarian right away (Hagyard/US Equestrian; University of Florida IFAS).</li>
<li>Save a sample of the plant for identification and note how much the horse may have eaten (Hagyard/US Equestrian).</li>
<li>If you can, collect leaves, seeds, stems and flowers, and photograph the whole plant, bush or tree (University of Florida IFAS).</li>
<li>Remove the plant promptly so no more is eaten (Hagyard/US Equestrian).</li>
</ul>
<h2>What your veterinarian may do</h2>
<p>Hagyard says treatment is often supportive care to stabilize the horse, and severe cases may be referred to a hospital for 24-hour care. The University of Florida says the veterinarian can give the most accurate prognosis and may use medication to limit how much toxin enters the bloodstream. Hagyard adds that even after treatment some poisonings leave permanent or irreversible damage.</p>
<h2>Why speed matters</h2>
<p>Hagyard describes signs from some plants within an hour or two, such as nervousness, tremors and incoordination from hemlock, and from others only after months, such as yellow star thistle. Signs from wilted red maple leaves can appear within hours or as late as four to five days. Do not wait for signs if you know the horse ate a toxic plant.</p>
<h2>What the sources do not cover</h2>
<p>The sources give no home treatments, and they do not say what to do if you cannot identify the plant. Do not try to treat the horse yourself. See <a href="/qa/toxic-plants/most-common-poisonous-plants-for-horses/">common poisonous plants</a>, <a href="/qa/toxic-plants/preventing-plant-poisoning-in-horses/">prevention</a> and the <a href="/emergency/colic-emergency/">colic emergency guide</a>.</p>''',
  src=['usefp1','usefp2','ifasplants'], rel=['most-common-poisonous-plants-for-horses','preventing-plant-poisoning-in-horses','red-maple-poisoning-in-horses']),

 dict(slug='most-common-poisonous-plants-for-horses', ids=[], urgent=True,
  q='What are the most common poisonous plants for horses, and what signs do they cause?',
  title='Common Poisonous Plants for Horses and Their Signs',
  meta='Hagyard names 10 toxic pasture plants from an AAEP list, such as bracken fern, hemlock, oleander, red maple and yew, with signs for each. Ask local extension.',
  short='A Hagyard Equine Medical Institute series, based on an AAEP list, names ten toxic pasture plants: bracken fern, hemlock, water hemlock, tansy ragwort, Johnson and Sudan grass, locoweed, oleander, red maple, yellow star thistle and yew. Each causes different signs. Your veterinarian or county extension can name the ones in your area.',
  body='''<p>The list below comes from Dr. Gina Tranquillo of Hagyard Equine Medical Institute (US Equestrian, 2017), who based it on an AAEP list. It is not complete, and plants vary by region. Horses usually avoid these plants, but hunger can drive them to eat them.</p>
<h2>Signs by plant</h2>
<ul>
<li><strong>Bracken fern:</strong> depression, incoordination and blindness; it interferes with vitamin B1 absorption.</li>
<li><strong>Hemlock:</strong> nervousness, tremors and incoordination within an hour or two, then depression, colic and slowed heart and breathing.</li>
<li><strong>Water hemlock:</strong> drooling, dilated pupils, breathing difficulty and seizures; it grows in wet, low-lying areas and can progress quickly.</li>
<li><strong>Tansy ragwort:</strong> sun-sensitive skin, yellowing of the skin or eyes, incoordination, depression and weight loss, appearing only after severe liver damage. Cut plants stay toxic, so it is a risk in hay.</li>
<li><strong>Johnson grass and Sudan grass:</strong> rapid breathing, gasping, frequent urination and defecation, brick-red gums and convulsions. Sorghum hay carries a risk of lasting bladder nerve damage.</li>
<li><strong>Locoweed:</strong> exaggerated high-stepping gait, staggering, aimless wandering and falling; abortion in pregnant mares and birth defects.</li>
<li><strong>Oleander:</strong> colic, lying down and unable to rise, irregular heart rate and labored breathing. See <a href="/qa/toxic-plants/oleander-poisoning-in-horses/">oleander</a>.</li>
<li><strong>Red maple:</strong> fast breathing and heart rate, lethargy, poor appetite and dark red or brown urine. See <a href="/qa/toxic-plants/red-maple-poisoning-in-horses/">red maple</a>.</li>
<li><strong>Yellow star thistle:</strong> a tense face, inability to bite or chew, weight loss and incoordination, developing over months of eating it.</li>
<li><strong>Yew:</strong> sudden death is the typical sign; horses found alive may tremble, have colic, slowed pulse and difficulty breathing.</li>
</ul>
<h2>Outlook and limits</h2>
<p>Hagyard says several of these have no effective treatment once nerve or liver damage is advanced, so preventing access matters most. The articles are from 2017. Signs alone cannot tell you which plant is responsible, so a horse with these signs needs a veterinarian. See <a href="/qa/toxic-plants/what-to-do-if-a-horse-eats-a-poisonous-plant/">what to do</a>.</p>''',
  src=['usefp1','usefp2'], rel=['what-to-do-if-a-horse-eats-a-poisonous-plant','red-maple-poisoning-in-horses','oleander-poisoning-in-horses']),

 dict(slug='red-maple-poisoning-in-horses', ids=[], urgent=True,
  q='Are red maple leaves poisonous to horses?',
  title='Red Maple Leaf Poisoning in Horses',
  meta='Wilted or dried red maple leaves, often after storms or in fall, can be fatal to horses. Dark red urine and fast breathing mean call your vet now.',
  short='Yes. Wilted or dried red maple leaves are toxic to horses and damage red blood cells so they carry less oxygen. Fresh leaves seem to do little harm. Signs include dark red or brown urine and fast breathing. If a horse may have eaten wilted leaves, call your veterinarian immediately.',
  body='''<h2>What makes it dangerous</h2>
<ul>
<li>The University of Tennessee says wilted or dried leaves are the main danger. Fresh and red autumn leaves are less toxic but should still be avoided.</li>
<li>Hagyard says wilted leaves are most often eaten after storms or during autumn leaf fall.</li>
<li>The toxin damages the hemoglobin in red blood cells, which reduces oxygen delivery.</li>
</ul>
<h2>Signs and timing</h2>
<ul>
<li>Weakness, depression, poor appetite, faster breathing and heart rate, yellow or brown gums and dark red or brown urine (University of Tennessee; Hagyard).</li>
<li>Signs usually appear one to two days after eating (University of Tennessee); Hagyard says they can appear within hours or as late as four to five days.</li>
</ul>
<h2>Outlook</h2>
<p>The University of Tennessee says about three-quarters of cases are fatal and describes no specific treatment. Hagyard says recovery depends on how much was eaten and how quickly veterinary care starts, and it notes silver and sugar maples may contain similar but weaker toxins. The sources differ on how much leaf is dangerous, so this page gives no amounts.</p>
<h2>Prevention</h2>
<p>The University of Tennessee advises limiting access to red maple trees, checking pastures after storms or high winds, removing fallen leaves and providing enough forage. UConn Extension adds that dried or wilted maple leaves should be removed from pastures, especially after storms. See <a href="/qa/toxic-plants/what-to-do-if-a-horse-eats-a-poisonous-plant/">what to do</a>.</p>''',
  src=['utplants','usefp2','uconnplants'], rel=['what-to-do-if-a-horse-eats-a-poisonous-plant','most-common-poisonous-plants-for-horses','preventing-plant-poisoning-in-horses']),

 dict(slug='oleander-poisoning-in-horses', ids=['VET-QA-0570'], urgent=True,
  q='Is oleander poisonous to horses, and what are the signs?',
  title='Oleander Poisoning in Horses',
  meta='Oleander is toxic to horses, and dried leaves and clippings stay toxic. Colic, trouble standing or an irregular pulse need a vet at once. Keep it from pasture.',
  short='Yes. Oleander is toxic to horses, and dried leaves stay toxic. Signs include colic, lying down and being unable to rise, an irregular heart rate, labored breathing and tremors, and they can start hours after eating. Call your veterinarian immediately; the outlook is better when poisoning is caught early.',
  body='''<h2>Signs and timing</h2>
<ul>
<li>Hagyard lists colic, lying down and being unable to rise, an irregular heart rate, labored breathing, tremors or death. Symptoms can start several hours after eating and last more than 24 hours.</li>
<li>The University of Tennessee lists colic, diarrhea, labored breathing, weakness, tremors, inability to stand and an irregular or weak pulse, with death often within 24 hours of symptoms.</li>
<li>UConn Extension ranks oleander as the most toxic plant among those it names, and UConn says some ornamentals are toxic in very small amounts.</li>
</ul>
<h2>Outlook and treatment</h2>
<p>Hagyard says supportive veterinary care is essential and the outlook is better when poisoning is caught early. The University of Florida says a veterinarian may use medication to limit how much toxin enters the bloodstream. The sources give no home treatment.</p>
<h2>Where it comes from</h2>
<p>Hagyard says dried leaves stay toxic and that clippings thrown into pastures are a common cause, so pruned material should be removed and disposed of promptly.</p>
<h2>What to do</h2>
<p>Call your veterinarian immediately and save a sample or photos of the plant. Do not plant oleander in or near pastures. See <a href="/qa/toxic-plants/what-to-do-if-a-horse-eats-a-poisonous-plant/">what to do</a> and <a href="/qa/toxic-plants/preventing-plant-poisoning-in-horses/">prevention</a>.</p>''',
  src=['usefp2','utplants','uconnplants','ifasplants'], rel=['what-to-do-if-a-horse-eats-a-poisonous-plant','most-common-poisonous-plants-for-horses','preventing-plant-poisoning-in-horses']),

 dict(slug='preventing-plant-poisoning-in-horses', ids=[], urgent=False,
  q='How can I prevent my horse from eating poisonous plants?',
  title='How to Prevent Plant Poisoning in Horses',
  meta='Keep plenty of forage, scout pastures and fence lines, remove toxic plants, buy hay from reputable sources and never feed yard clippings. Ask local extension.',
  short='Extension sources agree on these steps: keep plenty of grass and hay so hunger does not drive horses to weeds, inspect pastures and fence lines, remove toxic plants, buy hay from a reputable source, avoid yard clippings and toxic ornamentals, and ask your county extension office which plants grow in your area.',
  body='''<h2>Steps listed by the sources</h2>
<ul>
<li><strong>Feed enough:</strong> horses are more likely to eat weeds when forage is scarce (University of Florida IFAS). UConn suggests free-choice hay or slow feeders for easy keepers.</li>
<li><strong>Inspect regularly:</strong> check pastures and fence lines, since wind, birds and wildlife spread seeds (University of Florida IFAS).</li>
<li><strong>Remove toxic plants:</strong> by herbicide or physical removal, or by fencing the area off. Mowing may be ineffective for removing weeds permanently (University of Florida IFAS).</li>
<li><strong>Follow herbicide labels:</strong> waiting periods before grazing are on the label, and herbicides can make toxic plants more appealing, so keeping horses off until plants have fully dried may be safest (University of Florida IFAS).</li>
<li><strong>Control what comes in:</strong> buy hay from a reputable farmer, ask neighbors not to feed clippings, know your bedding source and avoid black walnut shavings (UConn Extension).</li>
<li><strong>Plant carefully:</strong> research new plantings and avoid toxic ornamentals, especially along pasture borders (UConn Extension; University of Florida IFAS).</li>
<li><strong>Remove wilted maple leaves</strong> after storms (UConn Extension).</li>
</ul>
<h2>Know your region</h2>
<p>Hagyard recommends advice from your veterinarian or county extension office, and the plants that matter vary by region. UConn notes most toxic plants must be eaten in large amounts before signs appear, but a few ornamentals are toxic in small amounts. These sources do not list the plants of every state. See <a href="/qa/toxic-plants/most-common-poisonous-plants-for-horses/">common poisonous plants</a>.</p>''',
  src=['ifasplants','uconnplants','usefp1'], rel=['most-common-poisonous-plants-for-horses','what-to-do-if-a-horse-eats-a-poisonous-plant','oleander-poisoning-in-horses']),
]


S.update({
 'umnwalnut': ('University of Minnesota Extension — Black walnut: a toxic horse bedding', 'https://extension.umn.edu/horse-pastures-and-facilities/black-walnut-toxic-horse-bedding'),
})

PAGES.extend([
 dict(slug='black-walnut-bedding-and-horses', ids=['VET-QA-0571'], urgent=True,
  q='Why is black walnut bedding dangerous for horses?',
  title='Why Black Walnut Bedding Is Dangerous for Horses',
  meta='University of Minnesota Extension: black walnut shavings in bedding can cause laminitis. Remove the horse from the bedding and call your veterinarian.',
  short='The University of Minnesota says the innermost wood of black walnut is toxic to horses by eating or skin contact, and bedding with as little as 20% fresh black walnut shavings can cause toxicity. Signs include stocking up, warm hooves and laminitis. Remove the horse from the bedding and call your veterinarian.',
  body='''<h2>Why it is dangerous</h2>
<p>The University of Minnesota says the innermost wood of black walnut is toxic to horses through eating or skin contact. As little as 20% fresh black walnut shavings in bedding can cause toxicity, whether the wood is old or new.</p>
<h2>Signs listed</h2>
<ul>
<li>Early, within a few hours: depression, stocking up, warm hooves, acute laminitis, a stiff gait and reluctance to move.</li>
<li>As it progresses: flared nostrils, colic, swelling in the neck and chest, and fast heart and breathing rates with a high body temperature.</li>
<li>Severe cases: rotation of the coffin bone from laminitis.</li>
</ul>
<h2>If your horse is exposed</h2>
<p>Remove the horse from the contaminated bedding right away and call your veterinarian. The University of Minnesota says signs often ease within hours of removal, and that veterinary treatment may include a mild sedative, mineral oil and anti-inflammatory drugs. Do not give any of these yourself.</p>
<h2>Prevention</h2>
<p>Do not use black walnut shavings for bedding. The source says they are dark, unlike lighter pine shavings, and are commonly supplied by furniture manufacturers, so ask bulk suppliers what is in the shavings.</p>
<h2>What the source does not cover</h2>
<p>The page does not explain why the wood causes laminitis. See <a href="/qa/toxic-plants/what-to-do-if-a-horse-eats-a-poisonous-plant/">what to do if a horse eats a poisonous plant</a> and <a href="/qa/toxic-plants/preventing-plant-poisoning-in-horses/">prevention</a>.</p>''',
  src=['umnwalnut'], rel=['what-to-do-if-a-horse-eats-a-poisonous-plant','preventing-plant-poisoning-in-horses']),
])


S.update({
 'uconnbot': ('UConn Extension — Equine Botulism: Causes, Signs, and Prevention (J. Nadeau; EXT138, Aug 2025)', 'https://extension.uconn.edu/?p=17293'),
})

PAGES.extend([
 dict(slug='botulism-in-horses-hay-and-feed-handling', ids=['VET-QA-0574'], urgent=True,
  q='What is botulism and how does feed handling affect a horse\'s risk?',
  title='Botulism in Horses: Hay and Feed Handling',
  meta='UConn Extension: botulism in horses can follow feed or hay holding toxin, such as a dead animal in a bale. Signs include weakness and tremors. Call your vet.',
  short='UConn Extension says botulism toxin blocks muscle contraction, including the diaphragm. Signs include tremors, weakness, drooling, trouble swallowing and inability to stand, and death can occur in one to two days. Inspect hay for dead animals, control rodents, and avoid wet or poor-quality round bales.',
  body='''<h2>What it is</h2>
<p>UConn Extension says botulism toxins from <em>Clostridium botulinum</em> block acetylcholine, so muscles cannot contract, including the diaphragm. Type B is the most common type in horses, and type C is linked to feed containing decomposed carcasses or animal bones. Horses can take in the bacteria from soil, which is most common in foals, or eat feed that already contains toxin. Puncture wounds that close over are a rare route.</p>
<h2>Signs and timing</h2>
<ul>
<li>Tremors, weakness, inability to stand and a stiff gait.</li>
<li>Drooling, trouble swallowing and a hanging tongue.</li>
<li>Loss of tail tone, dilated pupils, drooping eyelids and green or milky nasal discharge.</li>
<li>Respiratory failure. Signs can appear within hours or up to 7 to 10 days after eating contaminated feed, and some horses are found dead.</li>
</ul>
<p>Call your veterinarian right away if you see these signs. UConn says antitoxin is the main treatment and works best at the first sign of illness; horses exposed to a large amount of toxin will most likely die despite treatment.</p>
<h2>Feed handling that lowers risk (UConn)</h2>
<ul>
<li>Inspect hay and feed for small dead animals, control rodents, and remove and bury dead animals promptly.</li>
<li>Avoid poor-quality round bales, especially those baled too wet. Keep round bales covered, check them regularly, and feed only what horses can eat in about a week.</li>
<li>UConn says hay should be baled below 22% moisture, or treated with acid preservatives.</li>
<li>Vaccinate horses fed silage or haylage, because insufficient acidity can allow toxin production.</li>
</ul>
<h2>Vaccination</h2>
<p>UConn says a USDA-approved vaccine protects only against type B. Unvaccinated horses, or those with unknown history, need a three-dose initial series and then annual revaccination. Ask your veterinarian for the right schedule.</p>
<h2>What the source does not cover</h2>
<p>It gives no way to confirm a bale is safe by sight alone. See <a href="/qa/toxic-plants/preventing-plant-poisoning-in-horses/">preventing plant poisoning</a> and <a href="/qa/feeding/how-to-tell-if-hay-is-unsafe-to-feed/">how to tell if hay is unsafe to feed</a>.</p>''',
  src=['uconnbot'], rel=['preventing-plant-poisoning-in-horses','what-to-do-if-a-horse-eats-a-poisonous-plant']),
])
