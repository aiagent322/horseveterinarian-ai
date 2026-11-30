# -*- coding: utf-8 -*-
"""Hoof care, farrier and hoof-balance Q&A. Same rules as qa_colic.py."""
import qa_colic as C
S = dict(C.S)
S.update({
 'purdue': ('Purdue University Veterinary Hospital — Equine Hoof Abscesses', 'https://www.vet.purdue.edu/hospital/equine/tips/equine-hoof-abscesses.php'),
 'whw': ('World Horse Welfare — Hoof abscesses in horses', 'https://worldhorsewelfare.org/advice/hoof-abscesses-in-horses'),
 'equimedint': ('EquiMed — Importance of Proper Trimming and Shoeing Intervals for Horses', 'https://equimed.com/news/health/importance-of-proper-trimming-and-shoeing-intervals'),
 'kerhoof': ('Kentucky Equine Research — Look to Excellent Nutrition for Better Hoof Quality (industry source; page promotes a branded supplement)', 'https://ker.com/?p=13726'),
 'horsebal': ('The Horse — Hoof balance and trimming schedules', 'https://thehorse.com/?p=16080'),
 'hhbalance': ('Horse & Hound — Understanding hoof balance', 'https://www.horseandhound.co.uk/horse-care/horse-care-tips/understanding-hoof-balance-47715'),
 'acvslam': ('American College of Veterinary Surgeons — Laminitis in Horses', 'https://acvs.org/?p=6108'),
 'equuslife': ('EQUUS — Life after Equine Laminitis', 'https://equusmagazine.com/horse-care/life-after-equine-laminitis-8484'),
 'usuhoof': ('Utah State University Extension — Proper Basic Hoof Care', 'https://extension.usu.edu/equine/research/proper-basic-hoof-care.php'),
 'usufoal': ('Utah State University Extension — Foal Hoof Care: When and How Often to Trim?', 'https://extension.usu.edu/equine/research/foal-hoof-care.php'),
})
HELD = {
 'VET-QA-0159':'"specific hoof care products" question; no source reviewed recommends products',
 'VET-QA-0173':'"specific treatment plan" with no condition named in the record',
 'VET-QA-0163':'cracked heels = scratches/pastern dermatitis; covered at /qa/skin/ scratches pages (avoids near-duplicate)',
 'VET-QA-0179':'cracked heels = scratches; see /qa/skin/preventing-scratches/',
 'VET-QA-0191':'cracked heels = scratches; see /qa/skin/scratches-treatment-and-recovery-time/',
}
PAGES = [
 dict(slug='how-often-to-trim-or-shoe-a-horse', ids=['VET-QA-0167','VET-QA-0168','VET-QA-0169','VET-QA-0170','VET-QA-0171'], urgent=False,
  q='How often should a horse\'s hooves be trimmed, shod or checked by a farrier?',
  title='How Often Should Hooves Be Trimmed or Shod?',
  meta='Farrier visits typically run every 5 to 8 weeks. Utah State says unshod light-use horses may go 10 to 12. Growth, footing and workload shift it.',
  short='EquiMed says farriers typically visit every 5 to 8 weeks, and shoes may be reset every 4 to 14 weeks, averaging 6 to 10. Utah State University Extension gives 10 to 12 weeks for unshod horses in light or no use, and says unshod horses worked with trimming only are often ready again at 5 to 7 weeks. Your farrier sets the schedule for your horse.',
  body='''<h2>Typical intervals</h2>
<ul>
<li>Farrier visits are typically every 5 to 8 weeks, depending on the horse's needs, growth rate and whether it is shod or just trimmed (EquiMed).</li>
<li>Shoes may be reset or replaced every 4 to 14 weeks, with 6 to 10 weeks as the average (EquiMed).</li>
<li>Unshod horses in non-use or light use: a general guideline is every 10 to 12 weeks; unshod horses adapted to work with trimming only are often ready again at 5 to 7 weeks (Utah State University Extension).</li>
<li>Fast-growing, unbalanced feet can develop overly long toes within 3 to 4 weeks, while balanced feet with good conformation may go two months or longer (EquiMed).</li>
</ul>
<h2>What changes the interval</h2>
<p>Hoof growth rate (about ¼ to ⅜ inch a month, varying by horse), balance, workload, footing (soft or wet ground wears little; gravel wears more), hoof toughness, season and shoe wear (EquiMed). Young horses grow faster, and hooves grow slower in cold months (The Horse).</p>
<p>Check and clean the feet between visits. The sources reviewed do not cover thin-walled hooves specifically; ask your farrier how often your horse needs a visit. See <a href="/qa/hoof/signs-of-hoof-problems-and-when-to-call/">signs to call the farrier sooner</a>.</p>''',
  src=['equimedint','horsebal','usuhoof'], rel=['signs-of-hoof-problems-and-when-to-call','improving-hoof-health-and-strength','hoof-imbalance-signs-and-effects']),

 dict(slug='signs-of-hoof-problems-and-when-to-call', ids=['VET-QA-0177','VET-QA-0178'], urgent=True,
  q='What are common signs of hoof problems in horses?',
  title='Signs of Hoof Problems in Horses',
  meta='Call the farrier sooner for long toes, cracks, loose shoes, thrush or white line disease. A tender or lame horse needs a veterinarian, not just a trim.',
  short='Signs include toes growing too long, feet out of balance, chipped or cracked walls, loose or missing shoes, thrush and white line disease. A horse that becomes tender or lame needs prompt attention, and sudden severe lameness or heat in the hoof means call your veterinarian.',
  body='''<h2>Signs to call the farrier sooner (EquiMed)</h2>
<ul>
<li>Toes growing too long, or feet that look out of balance.</li>
<li>Hoof walls growing down around the shoe at the heels.</li>
<li>Loose, worn or missing shoes, or protruding nails.</li>
<li>Chipped or cracked walls, or cracks extending up the wall.</li>
<li>Thrush (dark, grimy, foul-smelling secretions in the frog clefts) or white line disease.</li>
<li>A horse that becomes tender or lame, especially on rocky ground.</li>
</ul>
<h2>Other problems to watch for (The Horse)</h2>
<p>Hoof cracks, sole bruises, abscesses, thrush, white line disease or gravel, hot or close nails and corns.</p>
<h2>When it is a vet problem</h2>
<p><strong>Call your veterinarian</strong> for sudden lameness, a horse that will not bear weight, heat in the hoof or a bounding digital pulse; these can mean an abscess, laminitis or a fracture (World Horse Welfare). See <a href="/qa/lameness/when-to-call-the-vet-for-hoof-problems/">when to call the vet for hoof problems</a>.</p>''',
  src=['equimedint','horsebal','whw'], rel=['how-often-to-trim-or-shoe-a-horse','hoof-abscess-causes-and-prevention','hoof-imbalance-signs-and-effects']),

 dict(slug='hoof-abscess-causes-and-prevention', ids=['VET-QA-0176','VET-QA-0164','VET-QA-0165'], urgent=False,
  q='What causes hoof abscesses, and how can I prevent them?',
  title='Hoof Abscess Causes and Prevention',
  meta='Bacteria enter through a sole puncture, diseased white line or bruise. Routine farrier care and avoiding wet-dry swings help prevent abscesses.',
  short='Bacteria usually enter through a sole puncture or a diseased white line, and a sole bruise can lead to one. Risk rises with thin soles, Cushing\'s disease, laminitis and swings between very wet and dry ground. Routine farrier care and clean, dry footing help prevent them.',
  body='''<h2>Causes and risk factors</h2>
<ul>
<li>Bacteria enter the hoof, usually through a sole puncture or a diseased white line; a sole bruise can also lead to an abscess (Purdue).</li>
<li>Fluid builds inside the hoof capsule, raising pressure and causing severe pain (Purdue).</li>
<li>Weakened structures: a stretched white line, seedy toe, puncture wounds (such as badly placed shoe nails), small cracks and bruising from stones (World Horse Welfare).</li>
<li>Other risk factors: thin soles, Cushing's disease (PPID), laminitis, swings between very wet and very dry conditions, overgrown flaring hooves and poor nutrition (World Horse Welfare).</li>
</ul>
<p>Often there is no obvious reason. Abscesses are more common in front feet than hind feet.</p>
<h2>Prevention</h2>
<ul>
<li>Routine farrier care to keep feet well trimmed, lowering the risk of white line separation and thrush (Purdue).</li>
<li>Pick out hooves regularly to remove stones, and consider shoes for thin-soled horses (Purdue).</li>
<li>Avoid repeated exposure to very wet, muddy ground alternating with dry stables; brush off mud rather than rinsing it, and provide hardstanding and shelter (World Horse Welfare).</li>
<li>Work with a nutritionist or vet on diet, and monitor horses with thin soles, Cushing's disease or laminitis.</li>
</ul>
<p>The sources note there is no sure way to prevent all abscesses. Repeated abscesses should be investigated by your vet. See <a href="/qa/lameness/hoof-abscess-signs-and-treatment/">signs and treatment</a>.</p>''',
  src=['purdue','whw'], rel=['hoof-abscess-complications-and-monitoring','signs-of-hoof-problems-and-when-to-call','improving-hoof-health-and-strength']),

 dict(slug='hoof-abscess-complications-and-monitoring', ids=['VET-QA-0160','VET-QA-0182','VET-QA-0172','VET-QA-0185'], urgent=True,
  q='Can a hoof abscess cause complications, and how do I tell if it is improving or getting worse?',
  title='Hoof Abscess Complications and Worsening Signs',
  meta='Untreated abscesses can infect the coffin bone or damage the hoof wall. Relief after a burst is a good sign; fever or poor appetite means call your vet.',
  short='Complications include a burst at the coronary band, infection of the coffin bone (pedal osteitis) and damage to the bone or hoof wall if untreated. Lameness usually eases once an abscess bursts. Fever, loss of appetite or spreading swelling are reasons to call your veterinarian.',
  body='''<h2>Complications</h2>
<ul>
<li>The fluid may burst out at the coronary band, leaving a temporary defect, or through the sole (Purdue).</li>
<li>In severe cases the coffin bone becomes infected (pedal osteitis); without treatment, the coffin bone or hoof wall can be damaged (Purdue).</li>
<li>Swelling can run from the coronary band up to the knee or hock (Purdue).</li>
<li>Cushing's disease can cause recurrent abscesses and other infections (World Horse Welfare).</li>
</ul>
<h2>Improving</h2>
<p>Once the abscess bursts the horse usually gets immediate relief and lameness improves; the area must be kept clean until fully healed (World Horse Welfare). Purdue gives no monitoring checklist.</p>
<h2>Worsening: call your veterinarian</h2>
<p>The sources reviewed list no formal worsening signs. World Horse Welfare names a raised temperature and loss of appetite as signs of severe pain, and similar signs can come from tendon injuries, laminitis or fractures. Call your vet for a horse that is not improving, has swelling above the hoof, a fever, or is unable to bear weight, and for any recurrent abscess. Purdue calls abscesses "rarely life-threatening" but advises prompt evaluation. See <a href="/qa/hoof/hoof-abscess-causes-and-prevention/">causes and prevention</a>.</p>''',
  src=['purdue','whw'], rel=['hoof-abscess-causes-and-prevention','signs-of-hoof-problems-and-when-to-call','rotated-coffin-bone-treatment-and-outlook']),

 dict(slug='improving-hoof-health-and-strength', ids=['VET-QA-0156','VET-QA-0157','VET-QA-0161','VET-QA-0174','VET-QA-0188'], urgent=False,
  q='How can I strengthen my horse\'s hooves and improve hoof health, including diet and living conditions?',
  title='Strengthening Hooves: Diet, Care and Living Conditions',
  meta='Good hooves come from balanced feed with enough energy and protein, regular farrier care, clean dry footing and exercise. Results take at least 6 to 12 months.',
  short='Hoof quality starts with a balanced diet: enough energy first, then good-quality protein and minerals. Add regular farrier care, regular exercise, clean footing and avoiding swings between wet and dry. KER says building strong hooves takes at least six to twelve months.',
  body='''<h2>Diet (Kentucky Equine Research; The Horse)</h2>
<ul>
<li>Check total energy intake first: horses in negative energy balance break down protein, which can cause a secondary shortfall.</li>
<li>The hoof wall is about 93% protein; protein-deficient diets reduce growth and cause splitting and cracking.</li>
<li>Use feeds balanced for minerals; zinc, calcium and vitamin A are named as important, with no amounts given.</li>
<li>Extra fat had little effect on hoof growth rate or strength.</li>
<li>Hoof growth is slow: months pass before current diet shows in the feet, and building strong hooves takes at least six to twelve months.</li>
</ul>
<p>The KER page is an industry source that promotes a branded supplement, so treat that recommendation as promotional. See <a href="/qa/hoof/hoof-supplements-and-biotin/">supplements and biotin</a>.</p>
<h2>Care and living conditions</h2>
<ul>
<li>Regular trimming or shoeing and cleaning the feet (EquiMed).</li>
<li>Regular exercise tends to mean healthier hooves; soft, grassy pasture wears hooves less than hard, rocky ground (The Horse).</li>
<li>Avoid repeated swings between very wet, muddy ground and dry stabling; brush off mud and provide hardstanding and shelter (World Horse Welfare).</li>
<li>Hot, dry climates can make horn brittle, and harsh dressings can dry out the outer horn (KER).</li>
</ul>
<p>The sources reviewed give no specific diet plan or product recommendations; ask your vet or an equine nutritionist.</p>''',
  src=['kerhoof','horsebal','equimedint','whw'], rel=['hoof-supplements-and-biotin','how-often-to-trim-or-shoe-a-horse','hoof-abscess-causes-and-prevention']),

 dict(slug='hoof-supplements-and-biotin', ids=['VET-QA-0175','VET-QA-0190'], urgent=False,
  q='Should I consider supplements for hoof health, and which help?',
  title='Hoof Supplements and Biotin: What the Evidence Says',
  meta='Biotin helped some horses in studies but not all, and it only affects new hoof growth. Fix the diet and farrier care first, then ask your vet about supplements.',
  short='Biotin has helped some horses in studies but not all, and it only affects newly grown horn, so changes take months. KER suggests trying biotin, methionine and zinc if hooves stay poor despite good feed and farrier care. Check the diet first and ask your vet.',
  body='''<h2>What the sources say (Kentucky Equine Research)</h2>
<ul>
<li>Biotin is the most studied hoof nutrient. Supplemental biotin helped some horses but not all; a failure in one horse does not predict failure in another.</li>
<li>Biotin only affects new horn, so improvement takes months. KER says building strong hooves takes at least six to twelve months, and a German study saw improvement after eight to 15 months.</li>
<li>In that study, hoof condition worsened in seven of 10 horses when supplementation was reduced or stopped, and horn growth rate was the same in treated and control horses.</li>
<li>Most commercial hoof supplements contain methionine; zinc, calcium and vitamin A are also named.</li>
<li>If hooves remain poor despite good feed and farrier care, the page suggests trying biotin, methionine and zinc.</li>
</ul>
<p>The KER page is an industry source that also promotes a branded product, and it gives no doses for the other nutrients. Check that the basic diet is balanced first, and ask your veterinarian or nutritionist before adding a supplement. See <a href="/qa/hoof/improving-hoof-health-and-strength/">improving hoof health</a>.</p>''',
  src=['kerhoof'], rel=['improving-hoof-health-and-strength','how-often-to-trim-or-shoe-a-horse']),

 dict(slug='rotated-coffin-bone-treatment-and-outlook', ids=['VET-QA-0180','VET-QA-0186','VET-QA-0184','VET-QA-0162'], urgent=False,
  q='What are the treatment options, long-term effects, signs of improvement and diet for a rotated coffin bone?',
  title='Rotated Coffin Bone: Treatment, Outlook and Diet',
  meta='A rotated coffin bone (founder) is permanent. Care combines treating the cause, pain control, farrier work and a low-starch diet. Many become pasture sound.',
  short='Founder is considered permanent because laminae do not regrow. Care combines treating the cause, pain control, therapeutic trimming or shoeing guided by radiographs, and a low-starch diet. Many horses reach pasture soundness; some need lifelong care. Your vet and farrier plan it together.',
  body='''<h2>Treatment (ACVS; EQUUS)</h2>
<ul>
<li>Treat the underlying cause immediately, with intensive anti-inflammatory and pain control, cold therapy and careful nursing (ACVS).</li>
<li>Once stable, focused hoof care such as trimming, deep or sand bedding, sole pads, boots and special shoeing to restore alignment (ACVS).</li>
<li>Radiographs give a baseline for tracking progress and guide shoeing decisions such as breakover and heel support (EQUUS).</li>
</ul>
<h2>Long-term outlook</h2>
<ul>
<li>Dead laminae do not regrow, and a displaced bone permanently changes the hoof's structure; some horses need lifelong therapy (EQUUS).</li>
<li>Mild cases may return to work; a more common best case is a pasture-sound horse (ACVS). Severe, uncontrolled cases may lead to euthanasia being considered.</li>
<li>Possible complications include laminitis in the opposite limb, repeated flare-ups and hoof abscesses (ACVS).</li>
</ul>
<h2>Signs of improvement (EQUUS)</h2>
<p>Growth rings become more even from heel to toe, the wall grows out evenly and existing cracks grow out; in low-grade cases the sole thickens. The best-case X-ray shows no movement of the coffin bone. ACVS gives no specific improvement signs.</p>
<h2>Diet (ACVS)</h2>
<p>A low carbohydrate and starch diet, limited grass intake especially in spring, and soaked or steamed hay for laminitis-prone horses. The sources give no specific plan. See <a href="/qa/lameness/laminitis-treatment-options/">laminitis treatment options</a> and <a href="/qa/metabolic/diet-for-ems-and-insulin-resistance/">diet for EMS</a>.</p>''',
  src=['acvslam','equuslife'], rel=['hoof-abscess-complications-and-monitoring','hoof-imbalance-correction-and-prevention','improving-hoof-health-and-strength']),

 dict(slug='hoof-imbalance-signs-and-effects', ids=['VET-QA-0183','VET-QA-0181'], urgent=False,
  q='What are the signs and long-term effects of chronic hoof imbalance?',
  title='Chronic Hoof Imbalance: Signs and Long-Term Effects',
  meta='Imbalance shows as a long toe with low heel, a broken-back pastern angle or uneven feet. Left alone it worsens, with heel bruising, cracks and tendon risks.',
  short='Common signs are a long toe with a low heel and a "broken-back" hoof-pastern angle, or a high heel with a dished toe. Over time this shifts weight to the heel and raises the risk of heel bruising, navicular problems, deep digital tendonitis and hoof cracks. Deviations worsen with neglect.',
  body='''<h2>Signs (The Horse; Horse &amp; Hound)</h2>
<ul>
<li><strong>Long toe, low heel:</strong> common in all types of horses; the pastern-to-hoof angle becomes "broken-back".</li>
<li><strong>High heels with a dished toe:</strong> often seen in young horses.</li>
<li><strong>Side-to-side imbalance:</strong> the outside toe strikes the ground before the heel, loading the lower limb unevenly (Horse &amp; Hound).</li>
<li>Good balance means matching sides, an even front-to-back division, a straight pastern-to-wall line and an easy breakover; a farrier assesses this on flat, level ground.</li>
</ul>
<h2>Long-term effects</h2>
<ul>
<li>Long toe, low heel shifts weight onto the heel, raising the risk of heel bruising, navicular problems and deep digital tendonitis (The Horse).</li>
<li>Imbalances can cause hoof cracks (The Horse).</li>
<li>Horse &amp; Hound calls imbalance one of the most common problems associated with lameness in the foot.</li>
</ul>
<p>The Horse gives no formal list of signs. Ask your farrier to assess balance. See <a href="/qa/hoof/hoof-imbalance-correction-and-prevention/">correction and prevention</a>.</p>''',
  src=['horsebal','hhbalance'], rel=['hoof-imbalance-correction-and-prevention','how-often-to-trim-or-shoe-a-horse','signs-of-hoof-problems-and-when-to-call']),

 dict(slug='hoof-imbalance-correction-and-prevention', ids=['VET-QA-0187','VET-QA-0166','VET-QA-0158','VET-QA-0189'], urgent=False,
  q='How is chronic hoof imbalance corrected, prevented and monitored?',
  title='Correcting and Preventing Hoof Imbalance',
  meta='Correction is differential trimming, sometimes with shoe changes, and can take three to five shoeing sessions. Regular farrier visits help prevent imbalance.',
  short='Correction usually needs differential trimming of the hoof walls, with or without shoe adjustments, and commonly takes three to five shoeing sessions; some conformation may prevent full correction. Regular farrier care prevents drift. The sources give no exercises or therapies.',
  body='''<h2>Correction (Horse &amp; Hound; The Horse)</h2>
<ul>
<li>Correction generally requires differential trimming of the hoof walls, with or without adjusting the thickness of the branch of the shoe.</li>
<li>It commonly takes three to five shoeing sessions, though a horse with poor conformation may never be fully corrected (Horse &amp; Hound).</li>
<li>Careful trimming can improve high-heel, dished-toe feet but may not fully fix them (The Horse).</li>
<li>In young horses, Utah State University Extension says corrective trimming within the first year of life can help correct or minimize leg and hoof deviations, and that corrective trimming after a horse is one year old usually causes more damage and leg stress than it corrects because the growth plates are closing.</li>
</ul>
<h2>Prevention and monitoring</h2>
<ul>
<li>Regular farrier visits: fast-growing, unbalanced feet can develop overly long toes within 3 to 4 weeks (EquiMed).</li>
<li>Watch for cracks, sole bruises, abscesses, thrush, white line disease, hot or close nails and corns (The Horse).</li>
<li>Check that toes are not growing long, walls are not growing around the shoe and the horse stays sound (EquiMed).</li>
</ul>
<p>The sources reviewed give no exercises or therapies for chronic imbalance and no expected duration or improvement checklist beyond the above. A farrier and vet should plan it together. See <a href="/qa/hoof/hoof-imbalance-signs-and-effects/">signs and effects</a>.</p>''',
  src=['hhbalance','horsebal','equimedint','usufoal'], rel=['hoof-imbalance-signs-and-effects','how-often-to-trim-or-shoe-a-horse','rotated-coffin-bone-treatment-and-outlook']),
]


S.update({
 'equusnails': ('EQUUS — When to Let Nails Be (equisearch.com)', 'https://equisearch.com/articles/when-to-let-nails-be-12265/'),
})

PAGES.extend([
 dict(slug='object-stuck-in-a-horses-hoof', ids=['VET-QA-0523'], urgent=True,
  q="What should I do if a nail or other object is stuck in my horse's hoof?",
  title='Nail or Object Stuck in a Horse\'s Hoof',
  meta='EQUUS: call your veterinarian immediately if an object is lodged in the sole, hold the foot up, and do not pull it out right away. Watch for delayed lameness.',
  short='Call your veterinarian immediately. EQUUS says to hold the foot up if you can so the object is not driven deeper, and not to pull it out right away. Your vet may leave it in place until radiographs show how deep it went.',
  body='''<h2>What EQUUS says to do</h2>
<ul>
<li>Call your veterinarian immediately if an object is lodged in the sole.</li>
<li>If you can, hold the foot up so the horse does not drive the object deeper into the tissues.</li>
<li>Do not pull it out right away. Removing a nail can let the puncture close and trap bacteria that may reach critical structures such as the coffin joint and bursa.</li>
<li>Your veterinarian may advise leaving the object in until radiographs show the depth and direction of penetration. Removal may also be advised; note the entry point for your vet.</li>
</ul>
<h2>Why not treat it yourself</h2>
<p>EQUUS says you cannot reliably judge the depth of the wound by looking at it. It warns that a horse may seem fine at first and then become severely lame days later, with damage that cannot be reversed, so every hoof puncture needs a veterinary exam.</p>
<h2>What the source does not cover</h2>
<p>The article does not mention tetanus or how to stabilize the foot for transport. See <a href="/qa/hoof/signs-of-hoof-problems-and-when-to-call/">signs of hoof problems</a> and <a href="/qa/hoof/hoof-abscess-causes-and-prevention/">hoof abscess causes</a>.</p>''',
  src=['equusnails'], rel=['signs-of-hoof-problems-and-when-to-call','hoof-abscess-causes-and-prevention']),
])


S.update({
 'equusshoe': ('EQUUS — What To Do When You Find a Lost Shoe (equusmagazine.com)', 'https://equusmagazine.com/horse-care/what-to-do-when-you-find-a-lost-shoe-8630'),
})

PAGES.extend([
 dict(slug='what-to-do-if-a-horse-loses-a-shoe', ids=['VET-QA-0522'], urgent=False,
  q='What should I do if my horse loses a shoe?',
  title='What to Do If Your Horse Loses a Shoe',
  meta='EQUUS: check a horse that lost a shoe for lameness, hoof damage, bleeding and wounds. Call a vet for lasting lameness, a sole wound or a shifting hoof wall.',
  short='EQUUS says to check the horse for lameness, cracks or missing hoof wall around the nail holes, bleeding, and any wound on the sole or frog. Call the farrier or veterinarian if the hoof is bleeding, and call your veterinarian for significant lameness, a wound, or a hoof wall that shifts under weight.',
  body='''<h2>What to check (EQUUS)</h2>
<ul>
<li><strong>Lameness:</strong> look for lameness in the leg. It may come from trauma higher up the leg or inside the foot, not just the hoof. Minor strains may improve with rest, but significant or lasting lameness needs a veterinarian.</li>
<li><strong>Hoof damage:</strong> check around the nail holes for cracks or missing hoof wall.</li>
<li><strong>Bleeding:</strong> look for blood at nail holes or other defects, which raises the risk of infection in deeper tissue.</li>
<li><strong>Hoof wall stability:</strong> walk the horse on a smooth, hard surface. If any part of the wall shifts or spreads under weight, the crack is deeper than it looks.</li>
<li><strong>Puncture wounds:</strong> check the sole and frog for any wound, however small, especially if the horse may have stepped on the shoe.</li>
</ul>
<h2>When to call</h2>
<ul>
<li>Call the farrier or your veterinarian if the hoof is bleeding.</li>
<li>Call your veterinarian for significant or lasting lameness, any wound on the sole or frog, or a hoof wall that shifts.</li>
</ul>
<h2>Until help arrives</h2>
<p>EQUUS advises restricting the horse's movement until the vet arrives, especially if the hoof wall is unstable. If a nail sticks out of the sole, leave it in place; see <a href="/qa/hoof/object-stuck-in-a-horses-hoof/">object stuck in a horse's hoof</a>. The article does not give turnout advice.</p>
<h2>What the source does not cover</h2>
<p>It does not describe how to protect or wrap the hoof, or how soon a farrier should reset the shoe. See <a href="/qa/hoof/signs-of-hoof-problems-and-when-to-call/">signs of hoof problems</a> and <a href="/qa/hoof/how-often-to-trim-or-shoe-a-horse/">how often to trim or shoe</a>.</p>''',
  src=['equusshoe'], rel=['object-stuck-in-a-horses-hoof','signs-of-hoof-problems-and-when-to-call']),
])


S.update({
 'umnhoof': ('University of Minnesota Extension — Caring for your horse\'s hooves', 'https://extension.umn.edu/horse-care-and-management/caring-your-horses-hooves'),
 'umnfarrier': ('University of Minnesota Extension — Selecting a farrier for your horse', 'https://extension.umn.edu/horse-care-and-management/selecting-farrier-your-horse'),
 'petmdshoes': ('PetMD — Why Do Horses Need Shoes? (reviewed by K. Schraer, DVM; published May 28, 2026)', 'https://www.petmd.com/horse/shoes-horses-everything-you-need-know'),
 'bhsthrush': ('British Horse Society — Thrush', 'https://www.bhs.org.uk/horse-care-and-welfare/health-care-management/hoof-care/thrush/'),
 'bhswld': ('British Horse Society — White line disease in horses (seedy toe)', 'https://www.bhs.org.uk/horse-care-and-welfare/health-care-management/hoof-care/white-line-disease-in-horses/'),
 'bhscracks': ('British Horse Society — Hoof cracks in horses', 'https://www.bhs.org.uk/horse-care-and-welfare/health-care-management/hoof-care/hoof-cracks-in-horses/'),
})

PAGES.extend([

 dict(slug='best-practices-for-horse-hoof-care', ids=['VET-QA-0326'], urgent=False,
  q='What are the best practices for hoof care?',
  title='Best Practices for Horse Hoof Care',
  meta='University of Minnesota Extension: pick out each hoof daily, trim or shoe every 6 to 8 weeks in summer, and call the vet for a street nail or sudden lameness.',
  short='The University of Minnesota says to pick out each hoof every day, trim or shoe about every 6 to 8 weeks in summer and every 6 to 12 weeks in winter, keep stalls clean and dry, and work with both your farrier and veterinarian. Call the vet immediately for a street nail or sudden, severe lameness.',
  body='''<h2>Routine care (University of Minnesota Extension)</h2>
<ul>
<li>Pick out each hoof every day, and train the horse to tie and lift its feet.</li>
<li>Trim or shoe about every 6 to 8 weeks in summer. In winter the interval is 6 to 12 weeks depending on hoof growth, and the routine trim schedule continues through winter. Show horses may need more frequent trims.</li>
<li>Keep stalls and barns clean and dry, because thrush occurs in wet, soiled conditions.</li>
</ul>
<h2>Problems it names</h2>
<ul>
<li>Long toes and collapsed heels strain the tendons and navicular bone; short toes and long heels can traumatize the coffin bone and joint.</li>
<li>Black, oozy, foul-smelling discharge around the frog suggests thrush.</li>
<li>Hoof cracks can follow dry weather, frequent wet-to-dry changes, long trim intervals and poor hoof quality. Care includes moisturizing the hoof in dry weather, good nutrition and regular trimming, and full regrowth takes about 9 to 12 months.</li>
</ul>
<h2>When to call your veterinarian</h2>
<p>Call immediately if your horse steps on a street nail. The page says sudden or severe lameness can indicate a solar abscess, and that lameness from a hot nail, thrush or laminitis also warrants veterinary care. It advises working closely with both your farrier and your veterinarian but does not give a complete list of call triggers.</p>
<h2>What the source does not cover</h2>
<p>The page does not compare shod and barefoot hooves directly or describe a first farrier visit. See <a href="/qa/hoof/how-often-to-trim-or-shoe-a-horse/">how often to trim or shoe</a> and <a href="/qa/hoof/signs-of-hoof-problems-and-when-to-call/">signs of hoof problems</a>.</p>''',
  src=['umnhoof'], rel=['how-often-to-trim-or-shoe-a-horse','signs-of-hoof-problems-and-when-to-call']),

 dict(slug='how-to-choose-a-farrier-and-prepare-for-a-visit', ids=['VET-QA-0519','VET-QA-0520'], urgent=False,
  q='What should I look for when choosing a farrier?',
  title='How to Choose a Farrier and Prepare for a Visit',
  meta='University of Minnesota Extension: look for training, anatomy knowledge, calm horse handling, clear communication and reliability. Have your horse ready.',
  short='The University of Minnesota says to look for formal training or an apprenticeship, knowledge of horse anatomy and biomechanics, calm handling, clear communication about your goals and budget, reliability, and recommendations from veterinarians and other owners. Have the horse caught, brushed and ready, and a flat, clean, well-lit work area.',
  body='''<h2>What to look for (University of Minnesota Extension)</h2>
<ul>
<li><strong>Training:</strong> formal education, an apprenticeship, or both. No license is required in the U.S., so ask.</li>
<li><strong>Knowledge:</strong> horse anatomy, physiology and biomechanics, and the ability to read a foot radiograph.</li>
<li><strong>Experience and continuing education:</strong> years in practice, a track record with horses like yours, and clinics, seminars or professional organization membership.</li>
<li><strong>Handling:</strong> works calmly, watches how horses move, and does not rush.</li>
<li><strong>Communication:</strong> discusses your goals, the horse's needs and your budget, and explains the trimming or shoeing process.</li>
<li><strong>Reliability:</strong> arrives on time, will work with your veterinarian, and can be reached quickly in an urgent situation.</li>
<li><strong>References and fees:</strong> ask veterinarians and other owners, understand the fee structure, and do not choose on price alone.</li>
</ul>
<h2>Preparing for the visit</h2>
<ul>
<li>Have your horse caught, brushed and ready, especially when several horses are scheduled.</li>
<li>Provide a flat, clean, well-lit area, ideally with a rubber mat for traction.</li>
<li>Pay promptly and cancel appointments in advance.</li>
<li>Train the horse to tie and to lift its feet for handling, as the hoof-care page advises.</li>
</ul>
<h2>What the source does not cover</h2>
<p>The sources do not describe a specific first visit or how to teach a horse to stand for hoof care step by step. See <a href="/qa/hoof/best-practices-for-horse-hoof-care/">best practices for hoof care</a> and <a href="/qa/hoof/how-often-to-trim-or-shoe-a-horse/">how often to trim or shoe</a>.</p>''',
  src=['umnfarrier','umnhoof'], rel=['best-practices-for-horse-hoof-care','how-often-to-trim-or-shoe-a-horse']),

 dict(slug='shoes-or-barefoot-for-a-horse', ids=['VET-QA-0518'], urgent=False,
  q='How do I know whether my horse needs shoes or can stay barefoot?',
  title='Does My Horse Need Shoes or Can It Stay Barefoot?',
  meta='PetMD, reviewed by a veterinarian: shoes or barefoot depends on footing, workload, hoof quality and lameness history. Decide with your farrier and vet.',
  short='PetMD says the choice depends on the surfaces and workload, the horse\'s history of lameness, bruising, abscesses or thrush, whether hoof wear outpaces growth, and what the farrier sees in hoof angles, quality and soles. Work through it with your farrier and veterinarian, and remember it is not permanent.',
  body='''<h2>Why horses wear shoes (PetMD)</h2>
<ul>
<li><strong>Traction,</strong> such as studded shoes on snow and ice.</li>
<li><strong>Protection</strong> from excess wear and bruising on hard or abrasive ground or in heavy work.</li>
<li><strong>Support or correction</strong> for conditions such as navicular syndrome, laminitis or past hoof damage.</li>
</ul>
<h2>Factors in the decision</h2>
<ul>
<li>Surfaces and workload, and performance goals.</li>
<li>History of lameness, bruising, abscesses, thrush, laminitis, navicular disease or hoof wall problems.</li>
<li>Whether hoof wear outpaces hoof growth, and the farrier's observations of hoof angles, quality, thin soles or uneven wear.</li>
<li>Conformation, such as long toes, and breed: PetMD says some breeds, such as Thoroughbreds, often have softer hooves and may do poorly barefoot.</li>
</ul>
<h2>When each may fit</h2>
<p>PetMD says barefoot may work well for healthy horses with strong hooves, light to moderate work and mostly soft footing, though barefoot performance horses usually need more hands-on care such as rasping between trims or hoof boots. Shoes may be better with heavy work on hard ground, soft or delicate hooves, a tendency toward stone bruises or abscesses, or veterinarian-directed rehabilitation for laminitis or white line disease.</p>
<h2>Cautions</h2>
<ul>
<li>Consult your farrier for trimming and hoof observations and your veterinarian for lameness, hoof disease or therapeutic shoeing, and have them coordinate any corrective plan.</li>
<li>Poorly fitted shoes, or shoes left on too long without a reset, can cause pain. Barefoot horses still need regular trims.</li>
<li>Call both for severe or fast-onset lameness, heat or a strong digital pulse in the hoof, lower-limb swelling, new cracks, crumbling wall or a foul odor.</li>
</ul>
<h2>What the source does not cover</h2>
<p>PetMD gives no protocol for moving between shod and barefoot. See <a href="/qa/hoof/how-often-to-trim-or-shoe-a-horse/">how often to trim or shoe</a>.</p>''',
  src=['petmdshoes'], rel=['how-often-to-trim-or-shoe-a-horse','improving-hoof-health-and-strength']),

 dict(slug='thrush-in-horse-hooves', ids=['VET-QA-0577'], urgent=False,
  q='What should I ask my farrier and vet about persistent thrush?',
  title='Thrush in Horse Hooves: Farrier and Vet Questions',
  meta='British Horse Society: thrush is a hoof infection with black, foul-smelling frog discharge. Call your vet if it does not improve, is lame or bleeds.',
  short='The British Horse Society says thrush shows as a foul smell and black, oily discharge in the frog grooves. Treatment is a clean, dry area, daily cleaning, and a farrier trimming away diseased frog. Call your veterinarian if it does not improve, the horse is lame, the frog bleeds or the lower leg swells.',
  body='''<h2>Causes and signs (BHS)</h2>
<ul>
<li>Bacteria grow when the hoof lacks oxygen: wet, muddy or dirty conditions, infrequent hoof picking, deep narrow frog clefts or contracted heels, and an unbalanced frog.</li>
<li>Signs: a strong foul smell when picking out the hoof, black or tar-like discharge, a soft spongy frog or dead tissue, flinching when the frog is pressed, and in severe cases swelling and lameness.</li>
</ul>
<h2>Treatment steps listed</h2>
<ul>
<li>Move the horse to a clean, dry area with absorbent bedding.</li>
<li>Clean the hoof once or twice daily with a stiff brush and a correctly diluted antibacterial solution, and avoid highly acidic solutions that can damage healthy tissue.</li>
<li>Have the farrier trim loose or diseased frog tissue. Shoeing may help with heel instability or imbalance.</li>
<li>For deep crevices the vet may suggest medicated gauze packing, and in severe cases a tetanus injection. Expect roughly two to three weeks, longer for serious cases.</li>
</ul>
<h2>Questions to bring to your farrier and vet</h2>
<p>If thrush keeps coming back, the BHS causes point to what to ask about: whether heel contraction or deep clefts are trapping debris, whether the frog and hoof are balanced, whether shoeing would help, and how wet or soiled the horse's standing area is.</p>
<h2>When to call your veterinarian</h2>
<p>Call if thrush does not improve with treatment, the horse is lame, the frog tissue bleeds, or swelling appears in the lower limb.</p>
<h2>What the source does not cover</h2>
<p>It does not name a specific product. See <a href="/qa/hoof/signs-of-hoof-problems-and-when-to-call/">signs of hoof problems</a>.</p>''',
  src=['bhsthrush'], rel=['signs-of-hoof-problems-and-when-to-call','best-practices-for-horse-hoof-care']),

 dict(slug='white-line-disease-in-horses', ids=['VET-QA-0578'], urgent=False,
  q='What is white line disease and what does a coordinated care plan involve?',
  title='White Line Disease in Horses: Signs and Care',
  meta='British Horse Society: white line disease (seedy toe) is a hoof wall separation infection. Call your farrier or vet promptly if you suspect it.',
  short='The British Horse Society says white line disease, or seedy toe, is a hoof disease in which the inner layers of the hoof wall separate and let bacteria and fungi in. Signs include a crumbly white line and a hollow sound when the wall is tapped. Call your farrier or veterinarian promptly if you suspect it.',
  body='''<h2>What it is and what causes it (BHS)</h2>
<p>The inner layers of the hoof wall separate, leaving space for bacteria and fungi, which can weaken the hoof and cause lameness. The exact cause is not fully understood. Contributors named include mechanical stress from long toes, dropped heels or poor balance, very wet conditions, extreme dryness, and nutrition problems such as low biotin, zinc or copper, or excess iron.</p>
<h2>Signs</h2>
<ul>
<li>A widening white line that looks crumbly, powdery or waxy, and a hollow sound when the wall is tapped.</li>
<li>Grey or white crumbly material in cavities, usually at the toe.</li>
<li>Later: a flared or dished wall or recurring abscesses. Most horses stay sound early, and lameness can develop as damage progresses.</li>
</ul>
<h2>Care plan elements listed</h2>
<ul>
<li>Removing the damaged section of hoof wall to expose the infection to air.</li>
<li>Daily topical agents such as iodine, chlorine dioxide or antifungal gels until healthy tissue returns.</li>
<li>Special shoes, such as heart-bar or bar shoes, to redistribute weight and stabilize the hoof.</li>
<li>Clean, dry bedding and avoiding wet or muddy turnout. Recovery can be slow, especially if the coronary band is affected.</li>
</ul>
<h2>Prevention</h2>
<p>Keep a regular farrier schedule, pick out hooves daily, feed a balanced diet and provide a dry standing area.</p>
<h2>What the source does not cover</h2>
<p>The page names both farrier and veterinarian as first contacts but does not divide their roles or say who diagnoses it. Ask both to coordinate. See <a href="/qa/hoof/hoof-abscess-causes-and-prevention/">hoof abscess causes</a> and <a href="/qa/hoof/hoof-imbalance-signs-and-effects/">hoof imbalance</a>.</p>''',
  src=['bhswld'], rel=['hoof-abscess-causes-and-prevention','hoof-imbalance-signs-and-effects']),

 dict(slug='hoof-wall-cracks-when-to-call', ids=['VET-QA-0580'], urgent=False,
  q='When does a hoof-wall crack need veterinary attention as well as farrier care?',
  title='Hoof Wall Cracks: When to Call the Vet',
  meta='British Horse Society: call your vet or farrier straight away if a hoof crack reaches the coronary band, widens under weight or causes lameness.',
  short='The British Horse Society says to call straight away if a crack reaches the coronary band or causes lameness. A crack that widens under weight is unstable, and heat, swelling near the coronary band, or pus or blood suggest infection. Shallow cracks are often cosmetic.',
  body='''<h2>Types (BHS)</h2>
<ul>
<li>Vertical cracks are the most common. Grass cracks start at the bottom and are often linked to long hooves.</li>
<li>Sand or quarter cracks start at the top and may be linked to poor balance or trauma.</li>
<li>Horizontal cracks are less common and are often linked to abscesses or nutritional issues.</li>
</ul>
<h2>Signs of instability or seriousness</h2>
<ul>
<li>The crack widens when the horse puts weight on the hoof.</li>
<li>Lameness, usually only with deep or infected cracks.</li>
<li>Heat in the hoof, swelling near the coronary band, or pus or blood.</li>
</ul>
<h2>Who to call</h2>
<p>The BHS says to call your vet or farrier straight away if a crack reaches the coronary band or causes lameness, and that it is better to be cautious when in doubt. It does not say which to call in each case, but infected cracks need cleaning and antimicrobials, which involves a veterinarian. The University of Minnesota says sand cracks may cause lameness and that treatment can include removing the cause, floating the wall or patching.</p>
<h2>Causes and prevention</h2>
<p>Causes include poor trimming or shoeing balance, trauma to the coronary band, poor hoof quality, infrequent farrier visits and conformation issues. Keep a regular farrier schedule, feed a balanced diet, avoid extreme wet-to-dry changes and pick out hooves daily.</p>
<h2>What the source does not cover</h2>
<p>Neither source gives a repair method you can do yourself. See <a href="/qa/hoof/hoof-imbalance-signs-and-effects/">hoof imbalance signs</a> and <a href="/qa/hoof/signs-of-hoof-problems-and-when-to-call/">signs of hoof problems</a>.</p>''',
  src=['bhscracks','umnhoof'], rel=['hoof-imbalance-signs-and-effects','signs-of-hoof-problems-and-when-to-call']),
])
