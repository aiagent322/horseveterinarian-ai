# -*- coding: utf-8 -*-
"""Wounds and trauma Q&A (wounds, proud flesh, shock). Same rules as qa_colic.py."""
import qa_colic as C
S = dict(C.S)
S.update({
 'acvswound': ('American College of Veterinary Surgeons — General Wound Management in Horses', 'https://www.acvs.org/large-animal/general-wound-management'),
 'equusinfect': ('EQUUS — 6 signs that your horse\'s wound is infected', 'https://equusmagazine.com/injuries-and-first-aid/six-signs-of-infection'),
 'equusfirstaid': ('EQUUS — First Aid for Horse Wounds', 'https://equusmagazine.com/horse-care/first_aid_wounds_021110-8370'),
 'tamuwound': ('Texas A&M Veterinary Medicine — Topical Wound Care for Horses', 'https://vetmed.tamu.edu/news/pet-talk/topical-wound-care-for-horses/'),
 'equimedwound': ('EquiMed — Horse wound treatment', 'https://equimed.com/health-centers/first-aid/articles/horse-wound-treatment'),
 'aaepproud': ('AAEP — Understanding Proud Flesh', 'https://old.aaep.org/horsehealth/understanding-proud-flesh'),
 'smegt': ('Stable Management (University of Minnesota veterinary student author) — Prevention of Exuberant Granulation Tissue', 'https://stablemanagement.com/articles/prevention-exuberant-granulation-tissue-proud-flesh-30490/'),
 'equimedshock': ('EquiMed — Horse First Aid for Shock', 'https://equimed.com/health-centers/first-aid/articles/horse-first-aid-for-shock'),
 'hcshock': ('Horse Canada — Shock: when the body shuts down (October 2014)', 'https://horse-canada.com/magazine/health/shock-when-the-body-shuts-down/'),
})
HELD = {}
PAGES = [
 dict(slug='when-to-call-the-vet-for-a-horse-wound', ids=['VET-QA-0492'], urgent=True,
  q='When should I call a vet for a horse wound?',
  title='When to Call the Vet for a Horse Wound',
  meta='Call right away for heavy or spurting bleeding, wounds near a joint or tendon, punctures, lameness, a lodged object or signs of shock. Have any wound checked.',
  short='Call your veterinarian right away for heavy or spurting bleeding, a puncture, a wound over a joint or tendon, lameness, an object still lodged, or leaking yellowish fluid. ACVS says to have any wound checked, since a small puncture can be more dangerous than a large shallow cut.',
  body='''<h2>Call right away</h2>
<ul>
<li>Heavy bleeding; bright red blood that spurts with the heartbeat may mean a cut artery and pressure alone may not stop it (EquiMed; EQUUS).</li>
<li>Clear or yellowish fluid leaking from a deep cut or puncture near a joint or tendon (EQUUS). Wounds over a joint, tendon sheath or bursa need prompt veterinary care (EquiMed; Texas A&amp;M).</li>
<li>Puncture wounds, which are considered the most serious, especially in the foot (EquiMed).</li>
<li>Severe lameness, visible distortion of the area, or an object still lodged in the wound (EQUUS).</li>
<li>A full-thickness wound or one reaching bone, joints, tendons, vessels or nerves; significant dirt or debris; or reluctance to bear weight (ACVS).</li>
<li>Signs of shock even with a minor wound: irregular breathing, weak pulse, vacant look, cold ears and feet (EQUUS).</li>
<li>Wounds that pull apart when the horse moves, or leg wounds below the knee (Texas A&amp;M).</li>
</ul>
<h2>Have it checked</h2>
<p>ACVS advises having any wound checked, since a small puncture can be more dangerous than a large shallow cut. While waiting, apply a pressure bandage or press directly on the wound and keep pressure on until the vet arrives (EQUUS). Check tetanus status; Texas A&amp;M says tetanus is always a risk. See the <a href="/emergency/wound-care/">wound care emergency guide</a> and <a href="/emergency/lacerations/">lacerations guide</a>.</p>''',
  src=['acvswound','equusfirstaid','equimedwound','tamuwound'], rel=['wound-care-and-infection-prevention','signs-of-wound-infection','shock-causes-signs-and-first-aid']),

 dict(slug='wound-care-and-infection-prevention', ids=['VET-QA-0486','VET-QA-0484'], urgent=True,
  q='What are the best practices for wound care and for preventing infection in horse wounds?',
  title='Horse Wound Care and Preventing Infection',
  meta='Control bleeding with pressure, rinse with saline, watch daily for infection and keep tetanus current. Call your vet for deep, puncture or joint-area wounds.',
  short='Control bleeding with firm pressure, then rinse the wound gently with water or saline and check it daily for infection. Deep, dirty, puncture or joint-area wounds need a veterinarian. Keep tetanus vaccination current. Healing cells need some moisture, so drying a wound out is not the goal.',
  body='''<h2>First aid and cleaning</h2>
<ul>
<li>Control bleeding with a pressure bandage or direct pressure, using clean material, and keep pressure until the vet arrives (EQUUS). ACVS describes pressing an absorbent pad over the area and covering it with an elastic wrap.</li>
<li>Rinse with tap water or saline; saline can be made by dissolving two tablespoons of table salt in a gallon of distilled water (EQUUS; Texas A&amp;M). Use gentle pressure; this removes about 80 percent of contaminants (EQUUS).</li>
<li>Remove embedded debris and keep anything you pull out for the vet; do not remove objects from the eye or torso (EQUUS).</li>
<li>Very dirty wounds may need an iodine-based antimicrobial wash (Texas A&amp;M).</li>
</ul>
<h2>Preventing infection</h2>
<ul>
<li>Healing cells need some moisture, so drying out oozing is not the goal; an antibiotic topical ointment can add moisture if needed (Texas A&amp;M). EQUUS describes applying an over-the-counter antibiotic ointment to shallow wounds until a scab forms. Ask your vet which product suits the wound.</li>
<li>Deep or dirty wounds may need a systemic antibiotic from the vet (EQUUS).</li>
<li>Check the wound daily for the first few days for gray or greenish tissue, a foul smell or heavy drainage (EQUUS). See <a href="/qa/wounds/signs-of-wound-infection/">signs of wound infection</a>.</li>
<li>Leg wounds may need a bandage to limit dirt contamination and skin movement; some cuts and abrasions do not (Texas A&amp;M).</li>
<li>Keep tetanus vaccinations current (Texas A&amp;M); the vet can give a booster if needed (EQUUS).</li>
</ul>
<p>The sources reviewed give no bandage-change schedule or doses. See <a href="/qa/wounds/when-to-call-the-vet-for-a-horse-wound/">when to call the vet</a>.</p>''',
  src=['equusfirstaid','acvswound','tamuwound'], rel=['when-to-call-the-vet-for-a-horse-wound','signs-of-wound-infection','proud-flesh-causes-and-prevention']),

 dict(slug='signs-of-wound-infection', ids=['VET-QA-0485'], urgent=True,
  q='What are the signs of wound infection in horses?',
  title='Signs of Wound Infection in Horses',
  meta='Warning signs are heat, swelling that worsens or returns, foul odor, spreading redness, green or yellow discharge and rising tenderness. Call your vet.',
  short='EQUUS lists six signs of an infected wound: heat, swelling that worsens or returns, a foul or sweet odor, redness or red streaks, bright green or yellow discharge, and tenderness that grows or spreads. Call your veterinarian if you see any of them.',
  body='''<h2>Six signs (EQUUS)</h2>
<ul>
<li><strong>Heat:</strong> the wound and surrounding skin feel unusually warm; compare with the same spot on the other side.</li>
<li><strong>Swelling:</strong> swelling that worsens or returns after going down. Swelling in the first hours is normal.</li>
<li><strong>Odor:</strong> a foul or sharp smell, especially a sickly-sweet one.</li>
<li><strong>Color:</strong> redness around the wound, particularly red streaks spreading outward; it is harder to see on dark skin.</li>
<li><strong>Discharge:</strong> clear or creamy is typical; bright green or yellow suggests infection.</li>
<li><strong>Tenderness:</strong> more sensitive to touch than before, or soreness spreading to nearby tissue.</li>
</ul>
<p><strong>Call your veterinarian</strong> if you notice any of these. Also check daily for gray or greenish tissue and heavy drainage in the first few days (EQUUS first aid article). ACVS lists swelling and heat as warning signs and notes fever and discharge are not covered; wounds involving a joint or tendon carry risks of hard-to-treat infection, arthritis and lasting lameness. See <a href="/qa/wounds/wound-care-and-infection-prevention/">wound care and infection prevention</a>.</p>''',
  src=['equusinfect','equusfirstaid','acvswound'], rel=['wound-care-and-infection-prevention','when-to-call-the-vet-for-a-horse-wound','proud-flesh-causes-and-prevention']),

 dict(slug='proud-flesh-causes-and-prevention', ids=['VET-QA-0481','VET-QA-0482'], urgent=False,
  q='What causes proud flesh in horses and how can it be prevented?',
  title='Proud Flesh in Horses: Causes and Prevention',
  meta='Proud flesh is excess granulation tissue, common on lower-leg wounds. Prevention centers on early veterinary care, saline flushing, rest and bandage management.',
  short='Proud flesh (exuberant granulation tissue) is overgrown healing tissue, most common on wounds below the knee or hock where skin moves a lot. Prevention centers on prompt vet examination, thorough cleaning, flushing with saline, resting the limb and careful bandage management.',
  body='''<h2>What it is and why it forms</h2>
<ul>
<li>It is an overgrowth of granulation tissue: pink, bumpy, blood-vessel rich and without nerve endings (AAEP).</li>
<li>More common on wounds below the knee or hock or over joints where skin moves a lot (ACVS); distal limbs have high tissue tension and constant motion (AAEP).</li>
<li>Chronic inflammation, low oxygen in the wound, bone fragments, foreign material and ongoing movement can keep it going (Stable Management).</li>
<li>Too much moisture encourages it (Texas A&amp;M).</li>
</ul>
<h2>Prevention</h2>
<ul>
<li>Have a vet examine the wound and remove foreign material, bone fragments and dead tissue; flush promptly, preferably with a balanced saline solution (AAEP).</li>
<li>Let the vet choose the dressing and bandage; rest the limb (AAEP).</li>
<li>Bandage management is the main focus: bandages can create a low-oxygen, moist environment that favors granulation tissue, so the article advises avoiding bandages on wounds healing by second intention when possible and removing one once a good granulation bed forms (Stable Management).</li>
<li>Avoid most topical agents, since many increase inflammation or damage new skin cells (Stable Management). "Preventing EGT is easier than treating it."</li>
</ul>
<p>Sources conflict somewhat on bandaging (Texas A&amp;M says light pressure can limit excess tissue). Follow your vet's plan for the specific wound. Call your vet for deep wounds, wounds over joints or tendons, or any sign of proud flesh (AAEP). See <a href="/qa/wounds/proud-flesh-treatment-and-products/">treatment and products</a>.</p>''',
  src=['aaepproud','acvswound','smegt','tamuwound'], rel=['proud-flesh-treatment-and-products','wound-care-and-infection-prevention','when-to-call-the-vet-for-a-horse-wound']),

 dict(slug='proud-flesh-treatment-and-products', ids=['VET-QA-0487','VET-QA-0479'], urgent=False,
  q='What are the treatment options and product types for proud flesh?',
  title='Proud Flesh Treatment Options and Product Types',
  meta='A vet may trim proud flesh level with the wound edge, use topical steroids or silicone dressings, or graft large wounds. Ask your vet before using any product.',
  short='Excess granulation tissue calls for veterinary care. Options include trimming it level with the wound edge (painless, but it bleeds), topical steroids to reduce inflammation, silicone-containing dressings, and skin grafts for very large wounds. Ask your vet before using any proud flesh product.',
  body='''<h2>Treatment options (veterinary)</h2>
<ul>
<li>Check for lingering infection or inflammation (AAEP).</li>
<li>Topical steroids can reduce inflammation and limit excess granulation tissue; one or two applications may be enough, and prolonged use can interfere with healing (AAEP; Stable Management).</li>
<li>Trimming (surgical debridement) is needed when proud flesh rises above the surrounding skin, because skin cannot grow over it; trimming bleeds but is painless, and a temporary bandage may be needed for the first few hours (AAEP; Stable Management).</li>
<li>Very large wounds may need skin grafts, usually with a surgeon (AAEP).</li>
</ul>
<h2>Product types</h2>
<ul>
<li>Over-the-counter products are marketed as proud flesh preventives; ask your vet which suits your situation (AAEP).</li>
<li>Medical-grade honey dressings are described as antibacterial and moisture-keeping and appear effective, but no clinical data is given (AAEP).</li>
<li>Silicone-containing dressings reduce the likelihood of excess granulation tissue and can be used long term with fewer side effects than corticosteroids (Stable Management).</li>
</ul>
<p>The sources give no brand names or doses, and none are listed here. Excessive granulation tissue calls for veterinary care (Texas A&amp;M). See <a href="/qa/wounds/proud-flesh-causes-and-prevention/">causes and prevention</a>.</p>''',
  src=['aaepproud','smegt','tamuwound'], rel=['proud-flesh-causes-and-prevention','wound-care-and-infection-prevention','when-to-call-the-vet-for-a-horse-wound']),

 dict(slug='shock-causes-signs-and-first-aid', ids=['VET-QA-0488','VET-QA-0489','VET-QA-0483'], urgent=True,
  q='What causes shock in horses, what are the immediate steps and how can it be prevented?',
  title='Shock in Horses: Causes, Signs and First Aid',
  meta='Shock follows major blood or fluid loss, severe infection, colic or trauma. Call your vet immediately, keep the horse calm and loosely covered.',
  short='Shock follows major blood or fluid loss, severe infection, colic, heat stroke, poisoning or major trauma. Signs include a weak, fast pulse, shallow breathing, pale gums and cold limbs. Call your veterinarian immediately, keep the horse calm and loosely covered, and control any bleeding.',
  body='''<h2>Causes (EquiMed; Horse Canada)</h2>
<ul>
<li>Hypovolemic: heavy bleeding or fluid loss such as severe diarrhea or dehydration.</li>
<li>Septic (toxic): severe infection releasing bacteria and endotoxins into the bloodstream.</li>
<li>Also heart problems, nervous system damage from severe trauma, and severe allergic reaction.</li>
<li>Common triggers named: injury, colic, extreme fear, blood loss, dehydration, heavy sweating, heat stroke, snakebite and poisoning.</li>
</ul>
<h2>Signs</h2>
<p>A quiet or depressed horse with pale or slightly purple gums, shivering, cold limbs, profuse sweating, a rapid weak pulse, shallow rapid breathing, and anxiety or confusion; most stay standing, severe cases may collapse (Horse Canada). EQUUS adds a vacant look and cold ears and feet, and says to look for shock even with a seemingly minor wound.</p>
<h2>Immediate steps: call your veterinarian right away</h2>
<ul>
<li>Call the vet immediately and ask what to do while waiting (Horse Canada; EquiMed).</li>
<li>Cover the horse loosely with a blanket, watching for overheating; keep the horse calm and let it settle in a comfortable position (Horse Canada; EquiMed).</li>
<li>Control any bleeding; support broken bones before moving the horse (EquiMed). Do not move or treat the wounds of a horse who seems to be in shock (EQUUS).</li>
<li>If the horse can walk, move it to a safe enclosed shelter and put on a halter; encourage drinking (Horse Canada).</li>
<li>Do not dismiss nosebleeds; they can cause serious blood loss (Horse Canada).</li>
</ul>
<h2>Prevention</h2>
<p>Horse Canada says early veterinary care is the best defence: call a vet whenever symptoms appear, even if unsure. The sources reviewed give no other prevention steps. See <a href="/qa/wounds/shock-complications-and-recovery/">complications and recovery</a>.</p>''',
  src=['equimedshock','hcshock','equusfirstaid'], rel=['shock-complications-and-recovery','when-to-call-the-vet-for-a-horse-wound','wound-care-and-infection-prevention']),

 dict(slug='shock-complications-and-recovery', ids=['VET-QA-0490','VET-QA-0491','VET-QA-0480'], urgent=True,
  q='What are the complications of shock in horses, and how do I monitor recovery?',
  title='Shock in Horses: Complications and Recovery Signs',
  meta='Untreated shock can lead to organ failure and death. Rare complications include gut damage, tying-up and kidney problems. Recovery is directed by your vet.',
  short='Without prompt treatment shock leads to organ failure and death. Horse Canada describes rare later complications including gut damage, tying-up and long-term kidney effects. Healthy gums are moist and bright pink. Recovery monitoring should be directed by your veterinarian.',
  body='''<h2>Complications</h2>
<ul>
<li>Without immediate treatment, lack of oxygen shuts down vital organs and the horse may lose consciousness and die (EquiMed; Horse Canada).</li>
<li>Possible complications, described as rare: sections of the gut may die, muscles may become more prone to tying-up, and kidney function may be compromised long-term (Horse Canada).</li>
<li>EquiMed gives no separate complications section.</li>
</ul>
<h2>Signs of recovery and monitoring</h2>
<ul>
<li>Healthy gums are moist and bright pink; press the gums and the white mark should return to pink within one or two seconds, and a slower return may indicate shock (Horse Canada).</li>
<li>A heart rate above 80 beats per minute may signal a serious problem (Horse Canada).</li>
<li>The vet checks gum color, heart rate and respiratory rate, and aims to stabilize the horse and restore blood pressure and circulation; treatment of the underlying cause is essential (Horse Canada).</li>
</ul>
<p>The sources reviewed give no recovery timeline, recheck schedule or full list of recovery signs; EquiMed does not describe improvement signs at all. Keep your vet informed and follow their monitoring instructions; call right away if gums turn pale again, the horse becomes depressed, cold or sweaty, or breathing or pulse worsen. See <a href="/qa/wounds/shock-causes-signs-and-first-aid/">causes, signs and first aid</a>.</p>''',
  src=['equimedshock','hcshock'], rel=['shock-causes-signs-and-first-aid','when-to-call-the-vet-for-a-horse-wound','signs-of-wound-infection']),
]


S.update({
 'equussnake': ('EQUUS — Snake bite article (equusmagazine.com, "snake_bite_081710")', 'https://equusmagazine.com/injuries-and-first-aid/snake_bite_081710'),
})

PAGES.extend([
 dict(slug='what-to-do-if-a-snake-bites-your-horse', ids=['VET-QA-0573'], urgent=True,
  q='What should I do after a suspected rattlesnake bite to my horse?',
  title='What to Do If a Snake Bites Your Horse',
  meta='EQUUS says to call your veterinarian right away after a snake bite, and not to trap the snake, suck out venom or apply a tourniquet.',
  short='Call your veterinarian right away. EQUUS says not to try to trap the snake, not to suck out the venom, and not to apply a tourniquet. You do not need to identify the species before treatment starts.',
  body='''<h2>Do (EQUUS)</h2>
<ul>
<li>Call your veterinarian right away for guidance.</li>
<li>Keep dogs and cats away from the snake, since a bite could be fatal to them.</li>
<li>If the snake is trapped in a structure, call a professional to remove it.</li>
<li>Identifying the snake's species is not needed before treatment starts.</li>
</ul>
<h2>Do not (EQUUS)</h2>
<ul>
<li>Do not try to trap the snake. EQUUS calls this a dangerous waste of time.</li>
<li>Do not try to suck out the venom. It does not help the horse, and venom entering a cut in your mouth could harm you.</li>
<li>Do not apply a tourniquet. It can cause other problems and does not effectively stop toxins from spreading.</li>
</ul>
<h2>What the source does not cover</h2>
<p>The article is about snake bites in general and does not single out rattlesnakes. It does not discuss breathing or bites to the face, or antivenom and other treatment. Your veterinarian decides treatment. See the <a href="/qa/wounds/when-to-call-the-vet-for-a-horse-wound/">wound guide</a> and <a href="/qa/wounds/shock-causes-signs-and-first-aid/">shock first aid</a>.</p>''',
  src=['equussnake'], rel=['when-to-call-the-vet-for-a-horse-wound','shock-causes-signs-and-first-aid']),
])


S.update({
 'aaepprep': ('AAEP — Be Prepared for an Equine Health Emergency (old.aaep.org)', 'https://old.aaep.org/sites/default/files/Documents/Be_Prepared_for_an_Equine_Health_Emergency.pdf'),
})

PAGES.extend([
 dict(slug='what-to-put-in-a-horse-first-aid-kit', ids=['VET-QA-0497'], urgent=False,
  q='What should be included in a horse first-aid kit?',
  title='What to Put in a Horse First-Aid Kit',
  meta='AAEP list for a horse first-aid kit: cotton roll, gauze, scissors, thermometer, saline, stethoscope and more, plus vet contact numbers to have ready.',
  short='The AAEP lists cotton roll, cling wrap, assorted gauze pads, sharp scissors, a cup or container, a rectal thermometer with string and clip, surgical scrub and antiseptic solution, latex gloves, saline solution, a stethoscope and clippers. Keep the kit clean, dry and easy to reach.',
  body='''<h2>Kit items listed by the AAEP</h2>
<ul>
<li>Cotton roll, cling wrap and gauze pads in assorted sizes</li>
<li>Sharp scissors and clippers</li>
<li>A cup or container</li>
<li>A rectal thermometer with string and clip</li>
<li>Surgical scrub and antiseptic solution</li>
<li>Latex gloves and saline solution</li>
<li>A stethoscope</li>
</ul>
<h2>Where to keep it and what else to prepare</h2>
<ul>
<li>Keep the kit in a clean, dry, easy-to-reach spot, and make sure others at the barn know where it is.</li>
<li>Keep a kit in your trailer or towing vehicle, plus a smaller version for trail rides.</li>
<li>Save your veterinarian's number in your phone, including after-hours contact information, and get a back-up or referring veterinarian's number.</li>
<li>Learn the most direct route to an equine surgery center, and keep contacts for nearby friends and neighbors who can help.</li>
</ul>
<h2>What the source does not cover</h2>
<p>The AAEP list names no medications or doses; ask your veterinarian what to add. See <a href="/qa/wounds/when-to-call-the-vet-for-a-horse-wound/">when to call the vet for a wound</a> and <a href="/qa/infectious/how-to-take-a-horses-temperature/">how to take a temperature</a>.</p>''',
  src=['aaepprep'], rel=['when-to-call-the-vet-for-a-horse-wound','shock-causes-signs-and-first-aid']),
])


S.update({
 'ufevac': ('University of Florida IFAS Extension — Disaster preparedness for horses (VM252)', 'https://ask.ifas.ufl.edu/publication/VM252'),
})

PAGES.extend([
 dict(slug='preparing-to-evacuate-horses-for-fire-or-flood', ids=['VET-QA-0553','VET-QA-0554'], urgent=False,
  q='How should I prepare my horses for evacuation during a fire or flood?',
  title='Preparing to Evacuate Horses for Fire or Flood',
  meta='University of Florida IFAS: plan to evacuate for fire or flood. Prepare identification, records, a trailer, water and feed, and backup destinations ahead.',
  short='The University of Florida IFAS says fire and flood call for an evacuation plan, not sheltering in place. Prepare permanent and temporary identification, copies of Coggins and vaccination records, a ready trailer with horses trained to load, 3 to 7 days of feed, water and medications, and one or two backup destinations.',
  body='''<h2>Identification</h2>
<ul>
<li>Use permanent methods such as microchips, brands or lip tattoos, and keep microchip contact details current.</li>
<li>Add temporary markings such as ID tags braided into the mane or tail, reflective collars or leg bands, or owner details written on the coat with livestock chalk. Attach anything to the head or neck with a breakaway halter, collar or Velcro closure.</li>
</ul>
<h2>Documents to have ready</h2>
<ul>
<li>Vaccination records, including Coggins and rabies, permanent ID and registration records, key medication prescriptions and health history, and a current health certificate.</li>
<li>Identification photos, including some showing you with your horses.</li>
<li>Paper copies in waterproof sleeves or laminated, plus digital backups.</li>
</ul>
<h2>Trailer and transport</h2>
<ul>
<li>Inspect the truck and trailer fully, including tires, wiring, floors and bearings, and keep the tow vehicle fueled.</li>
<li>Train horses to load and unload before an emergency.</li>
<li>Expect to stop at agricultural inspection stations and keep documents organized and easy to read.</li>
</ul>
<h2>Water, feed and supplies</h2>
<ul>
<li>Prepare a 3- to 7-day supply of feed, water and medications for each horse, and plan for 10 to 12 gallons of clean water per horse per day.</li>
<li>Pack buckets, bedding, hay nets, halters and lead ropes, a first-aid kit with a thermometer, stethoscope, duct tape and wound and wrap materials, a flashlight, rain gear and basic tools.</li>
</ul>
<h2>Destination and afterward</h2>
<ul>
<li>Plan one or two backup destinations and contact shelters ahead to confirm policies and capacity. Arrange lodging for yourself, since many equine shelters do not house people.</li>
<li>Assume feed, water and supplies will not be provided. Keep horses in individual stalls or with their home herd, and avoid sharing water, feed or equipment.</li>
<li>Check each horse's temperature twice daily while sheltering and keep monitoring for 14 days after returning home.</li>
</ul>
<h2>What the source does not cover</h2>
<p>The publication is not a veterinary emergency guide and does not say which records a vet needs for an emergency visit. See <a href="/qa/wounds/what-to-put-in-a-horse-first-aid-kit/">what to put in a first-aid kit</a>.</p>''',
  src=['ufevac'], rel=['what-to-put-in-a-horse-first-aid-kit']),
])


S.update({
 'horseherd': ('The Horse — Introducing a New Horse to the Herd (experts P. Hitzler, K. Fenner, L. Torres Borda; May 11, 2025)', 'https://thehorse.com/147074/introducing-a-new-horse-to-the-herd/'),
 'msucastr': ('Michigan State University Veterinary Medical Center — Castration: After Surgery', 'https://cvm.msu.edu/hospital/services/equine-services/for-owners/castration/after-surgery'),
 'aaepbandage': ('AAEP / 3M Animal Care — Applying Pressure Bandages', 'https://aaep.org/issue/applying-pressure-bandages'),
 'extbandage': ('eXtension Horses — Proper Bandaging Technique and Types of Bandages (C. Wood, University of Kentucky; Jan 22, 2020)', 'https://horses.extension.org/proper-bandaging-technique-and-types-of-bandages-in-horse/'),
})

PAGES.extend([

 dict(slug='introducing-a-new-horse-to-turnout-companions', ids=['VET-QA-0547'], urgent=False,
  q='How can I introduce a new horse to turnout companions safely?',
  title='Introducing a New Horse to the Herd Safely',
  meta='The Horse, citing three experts: separate the horses by a safe fence first, add one calm companion at a time, supervise, and check daily for injuries.',
  short='The Horse (May 2025) cites three experts who advise quarantining the newcomer, then letting horses meet across a safe, spaced fence, adding one calm companion at a time, keeping horses barefoot, giving escape routes, supervising closely at first and checking daily for cuts and weight changes.',
  body='''<h2>Steps from the experts (The Horse, May 11, 2025)</h2>
<ul>
<li><strong>Quarantine first</strong> for about 15 days to screen for disease.</li>
<li><strong>Meet across a fence:</strong> keep horses on opposite sides with space or spacer devices so they can touch noses but not legs, with a temporary electric line about a meter inside the main fence. Use tall fences without sharp edges or barbed wire.</li>
<li><strong>Add companions gradually:</strong> start with the most congenial horse, not the lowest-ranked, and bring the herd to the newcomer rather than the reverse.</li>
<li><strong>Safety:</strong> keep horses barefoot during integration, and provide escape routes such as rounded corners and shelters with at least two exits.</li>
<li><strong>Resources:</strong> place feed and water across the fence first, then reintroduce them spaced apart.</li>
<li><strong>Supervise</strong> closely for the first 30 minutes and check again within a few hours.</li>
</ul>
<h2>Afterward</h2>
<p>Check daily for cuts, scrapes, hair loss and weight changes. If aggression or injury persists, separate the aggressor and target into adjacent paddocks. Unfriendly behavior often fades within weeks, and stable integration may take about two months.</p>
<h2>What the source does not cover</h2>
<p>It does not give veterinary wound care. See <a href="/qa/wounds/when-to-call-the-vet-for-a-horse-wound/">when to call the vet for a wound</a>.</p>''',
  src=['horseherd'], rel=['when-to-call-the-vet-for-a-horse-wound','wound-care-and-infection-prevention']),

 dict(slug='caring-for-a-horse-after-gelding', ids=['VET-QA-0598'], urgent=False,
  q='What should I monitor after my horse is gelded?',
  title='Caring for a Horse After Gelding Surgery',
  meta='Michigan State: limit activity for up to 24 hours, trot 15 to 20 minutes twice daily from the next day, and call your vet for poor healing or excess swelling.',
  short='Michigan State University says to hold a newly gelded horse in a stall or small paddock for up to 24 hours, then begin 15 to 20 minutes of trotting twice a day to limit swelling. Keep him from mares for 14 to 30 days, and call your veterinarian right away for poor healing, excessive swelling or abnormal behavior.',
  body='''<h2>Aftercare (Michigan State University Veterinary Medical Center)</h2>
<ul>
<li><strong>First day:</strong> hold the horse in a stall or small paddock for up to 24 hours to allow clotting.</li>
<li><strong>Exercise:</strong> starting the day after surgery, trot 15 to 20 minutes twice a day, which limits swelling and helps fluid drain. Continue for two weeks or until the site has healed.</li>
<li><strong>Medication:</strong> your veterinarian may prescribe antibiotics and anti-inflammatories.</li>
<li><strong>Mares:</strong> keep him apart for 14 to 30 days because viable semen remains in the reproductive tract.</li>
</ul>
<h2>Call your veterinarian immediately if</h2>
<p>the site does not heal, there is excessive swelling, or the horse is not acting normally.</p>
<h2>What the source does not cover</h2>
<p>The page gives no figure for acceptable bleeding and does not cover fly control. Ask your veterinarian what to expect for your horse. See <a href="/qa/wounds/signs-of-wound-infection/">signs of wound infection</a>.</p>''',
  src=['msucastr'], rel=['signs-of-wound-infection','when-to-call-the-vet-for-a-horse-wound']),

 dict(slug='checking-a-leg-bandage-for-tightness-and-problems', ids=['VET-QA-0601'], urgent=False,
  q='What should I ask my vet about fitting and checking a leg bandage?',
  title='Fitting and Checking a Horse Leg Bandage',
  meta='AAEP and University of Kentucky guidance: use flat padding, even tension and 50% overlap, and watch for swelling above the wrap. Ask your vet before wrapping.',
  short='AAEP guidance says to use soft padding, apply even tension without lumps, and watch for swelling above the bandage or increasing lameness, which can signal restricted circulation. The University of Kentucky says a wrap that slips or is too tight can damage the tendon, and it is often better to leave a leg bare than wrap it incorrectly.',
  body='''<h2>Fitting (AAEP / 3M; University of Kentucky)</h2>
<ul>
<li>Start with clean, dry legs and bandages, and follow your veterinarian's instructions for any wound dressing.</li>
<li>Use soft, absorbent padding that lies flat and wrinkle-free. The AAEP pressure-bandage page says at least two inches for control of bleeding and swelling, and the Kentucky article cites at least one inch for routine wraps.</li>
<li>Apply even tension with no lumps or ridges, overlapping each layer by 50%. Never start or end a wrap over a joint.</li>
<li>A common error is a bandage that is too loose. A properly applied wrap sounds like a ripe melon when flicked.</li>
</ul>
<h2>Checking</h2>
<ul>
<li>Watch for swelling above the bandage or increasing lameness.</li>
<li>If it seems too tight, cut the outer layers, leave the padding and rewrap more loosely. If blood soaks through, add a second bandage over the first.</li>
<li>A slipped or too-tight wrap can create "bandage bow," a pressure point behind the tendon that can damage it.</li>
</ul>
<h2>Call your veterinarian</h2>
<p>immediately for any leg injury serious enough to need a pressure bandage, bleeding that does not stop in 15 to 20 minutes, wounds into a joint or tendon, a horse that will not walk, or a fever.</p>
<h2>What the sources do not cover</h2>
<p>The Kentucky article does not say how often to check or change a wrap, and the AAEP page lists no author or date. See <a href="/qa/wounds/what-to-put-in-a-horse-first-aid-kit/">first aid kit contents</a>.</p>''',
  src=['aaepbandage','extbandage'], rel=['what-to-put-in-a-horse-first-aid-kit','when-to-call-the-vet-for-a-horse-wound','wound-care-and-infection-prevention']),
])
