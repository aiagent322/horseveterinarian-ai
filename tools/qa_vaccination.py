# -*- coding: utf-8 -*-
"""Vaccination Q&A (source-first; no package records). Same rules as qa_colic.py."""
import qa_colic as C
S = dict(C.S)
S.update({
 'psuvacc': ('Penn State Extension — Vaccines for Your Horse (D. Smarsh; updated May 4, 2026)', 'https://extension.psu.edu/spring-vaccines-for-your-horse'),
 'aaepadv': ('AAEP — Vaccination Guidelines: Adverse Reactions (reviewed by AAEP Infectious Disease Committee, 2021)', 'https://aaep.org/guidelines-resources/vaccination-guidelines/adverse-reactions/'),
 'merckvacc': ('Merck Veterinary Manual — Vaccination Program for Horses (A. J. Stewart; full review Oct 2022)', 'https://www.merckvetmanual.com/management-and-nutrition/preventative-health-care-and-husbandry-of-horses/vaccination-program-for-horses'),
 'tvpvacc': ("Today's Veterinary Practice — Vaccination and Internal Parasite Control for Horses", 'https://todaysveterinarypractice.com/equine-medicine/vaccination-and-internal-parasite-control-for-horses/'),
 'hsvginj': ('Horse-Side Vet Guide — Heat, swelling or pain at injection site (D. Thal, DVM)', 'https://horsesidevetguide.com/drv/Observation/264'),
})
HELD = {}
PAGES = [
 dict(slug='which-vaccines-do-horses-need', ids=['VET-QA-0493'], urgent=False,
  q='Which vaccines does my horse need, and are they needed if it never leaves the farm?',
  title='Which Vaccines Do Horses Need? Core vs Risk-Based',
  meta='The AAEP lists four core vaccines for every horse: tetanus, rabies, West Nile and EEE/WEE. Risk-based vaccines depend on travel and exposure. Ask your vet.',
  short='The AAEP calls tetanus, rabies, West Nile virus and EEE/WEE core vaccines that every horse should get each year. Risk-based vaccines such as influenza, strangles and Potomac horse fever depend on location, travel and exposure. Your veterinarian builds the plan for your horse.',
  body='''<h2>Core vaccines</h2>
<p>Penn State Extension (updated May 2026) says the American Association of Equine Practitioners (AAEP) sorts vaccines into core and risk-based groups. Core vaccines are recommended for all horses every year: rabies, tetanus, West Nile virus and EEE/WEE (eastern and western equine encephalomyelitis). Today's Veterinary Practice reports that the AAEP recommends the core vaccines regardless of age, use or geographic location, so a horse that never leaves the farm is still covered by that advice.</p>
<h2>Risk-based vaccines</h2>
<p>Penn State lists equine influenza, strangles, equine herpesvirus (rhinopneumonitis), Potomac horse fever, botulism, equine viral arteritis, anthrax, rotavirus, snake bite and leptospirosis as vaccines given depending on the horse's circumstances. Today's Veterinary Practice says they are chosen by a horse's likelihood of catching a disease and weighed against the risks and cost of vaccinating.</p>
<h2>What to do</h2>
<ul>
<li>Ask your veterinarian which vaccines and risk level apply to each disease for your horse, and whether age, breeding status or vaccination history changes the plan.</li>
<li>Penn State advises against giving every available vaccine without a risk assessment, because that can be costly and unnecessary.</li>
</ul>
<h2>What the sources do not cover</h2>
<p>These sources give no product names or costs. They do not say which risk-based vaccines are needed in a given region. Rabies is also a public-health concern, and the AAEP notes that veterinary supervision is required in most states. See <a href="/qa/vaccination/how-often-do-horses-need-vaccines/">how often horses need vaccines</a> and <a href="/conditions/strangles/">strangles</a>.</p>''',
  src=['psuvacc','tvpvacc','aaepadv'], rel=['how-often-do-horses-need-vaccines','vaccines-for-show-and-traveling-horses','vaccinating-foals-and-broodmares']),

 dict(slug='how-often-do-horses-need-vaccines', ids=[], urgent=False,
  q='How often do horses need vaccines, and when in the year should they get them?',
  title='How Often Do Horses Need Vaccines?',
  meta='Previously vaccinated adults get most vaccines yearly, some twice a year. Mosquito-borne vaccines go in before mosquito season. Your vet sets the schedule.',
  short='Penn State Extension says most vaccines for previously vaccinated adult horses are given annually or twice a year, with West Nile and EEE/WEE given before mosquito season starts. The Merck Veterinary Manual lists tetanus and rabies yearly and gives shorter intervals for some risk-based vaccines.',
  body='''<h2>General timing (Penn State Extension, 2026)</h2>
<ul>
<li>For previously vaccinated adults, most vaccines are given annually or twice a year.</li>
<li>West Nile and EEE/WEE protect against mosquito-borne disease, so they should be given before mosquito season begins in spring.</li>
<li>A yearly vaccine such as rabies may not need repeating in spring if it was given the previous fall.</li>
<li>Protection can take several weeks to develop, so plan ahead.</li>
</ul>
<h2>Booster frequency by vaccine (Merck Veterinary Manual)</h2>
<ul>
<li>Tetanus and rabies: annually.</li>
<li>Influenza: every 6 months for horses exposed to other horses at equine events; the intranasal vaccine can be given every 6 months to young, susceptible performance horses 2 to 4 years old.</li>
<li>Equine herpesvirus (EHV-1/4): every 3 to 6 months for pleasure and performance horses, depending on exposure risk.</li>
<li>Potomac horse fever: annual spring boosters in endemic areas.</li>
<li>Strangles: annually for horses in potential disease situations.</li>
<li>Botulism: where risk exists, a starting series followed by annual boosters.</li>
</ul>
<h2>Limits of these sources</h2>
<p>Penn State gives no detailed schedule. The Merck page is a professional reference that points readers to the AAEP for current US recommendations, and its exposure criteria for EHV are not concrete. A horse that is new to you, has no vaccine records or has had a past reaction needs a plan from your veterinarian. See <a href="/qa/vaccination/vaccine-reactions-in-horses/">vaccine reactions</a>.</p>''',
  src=['psuvacc','merckvacc'], rel=['which-vaccines-do-horses-need','vaccines-for-show-and-traveling-horses','vaccine-reactions-in-horses']),

 dict(slug='vaccines-for-show-and-traveling-horses', ids=['VET-QA-0494'], urgent=False,
  q='Do show horses and horses that travel need extra vaccines?',
  title='Vaccines for Show and Traveling Horses',
  meta='Horses that show, travel or live at busy barns face more exposure. Sources point to influenza, strangles and EHV boosters, chosen with your vet by risk.',
  short='Horses that go to showgrounds or live at barns where horses come and go are more likely to meet contagious disease. Penn State Extension names these as risk factors for risk-based vaccines, and Merck lists influenza boosters for horses exposed at events. Your veterinarian decides which apply.',
  body='''<h2>Risk factors named (Penn State Extension)</h2>
<ul>
<li>Showing or taking the horse to public places, especially showgrounds with many horses.</li>
<li>Barns where horses regularly come and go, since a horse can pick up disease elsewhere and bring it home.</li>
<li>Travel, geographic location, breeding status and other individual factors.</li>
</ul>
<h2>Vaccines the Merck Veterinary Manual ties to these risks</h2>
<ul>
<li>Influenza: recommended for horses at risk from showing, racing or shipping, with boosters every 6 months for horses exposed at equine events.</li>
<li>Strangles: for farms with past problems or horses at risk from shared water or nose-to-nose contact.</li>
<li>EHV-1/4: boosters every 3 to 6 months for pleasure and performance horses, depending on exposure.</li>
</ul>
<h2>Timing and limits</h2>
<p>Penn State notes protection can take weeks to develop, so plan well before an event. The sources do not give event-specific rules, and the AAEP says safety data on giving several vaccines at once are not available. Ask your veterinarian to match the plan to your travel schedule. See <a href="/conditions/strangles/">strangles</a> and <a href="/qa/vaccination/which-vaccines-do-horses-need/">core vs risk-based vaccines</a>.</p>''',
  src=['psuvacc','merckvacc','aaepadv'], rel=['which-vaccines-do-horses-need','how-often-do-horses-need-vaccines','vaccine-reactions-in-horses']),

 dict(slug='vaccinating-foals-and-broodmares', ids=['VET-QA-0567'], urgent=False,
  q='When should foals be vaccinated, and what do broodmares need before foaling?',
  title='Vaccinating Foals and Broodmares',
  meta='Mares are vaccinated before foaling so colostrum protects the foal. Foal timing depends on vaccine status and colostrum; your vet sets the schedule.',
  short='The Merck Veterinary Manual says broodmare vaccines pass antibodies to the foal through colostrum, and those antibodies can blunt the foal\'s response to its own vaccines, so foals of vaccinated mares start later. Foals of unvaccinated mares or with poor antibody transfer start earlier. Your veterinarian sets the dates.',
  body='''<h2>Broodmares (Merck Veterinary Manual)</h2>
<ul>
<li>Rabies, and strangles on endemic farms: about 4 to 6 weeks before foaling.</li>
<li>EHV-4: about 2 to 4 weeks before foaling, to support colostral immunity.</li>
<li>EHV-1 (abortion prevention): given at set points during pregnancy.</li>
<li>Rotavirus: during later pregnancy to raise colostral antibodies.</li>
<li>The page notes the Potomac horse fever booster before foaling likely does not prevent abortion.</li>
</ul>
<h2>Foals</h2>
<ul>
<li>Antibodies from colostrum can blunt a foal's response to vaccines, so schedules are delayed for foals from vaccinated mares that absorbed enough colostrum.</li>
<li>Foals with failed antibody transfer, or from unvaccinated mares, start earlier, around 3 to 4 months for several vaccines.</li>
<li>Examples from the page: tetanus at 6, 7 and 9 months for foals of vaccinated mares versus 3, 4 and 6 months for foals of unvaccinated mares; influenza starting at 9 to 12 months for foals of vaccinated mares.</li>
</ul>
<h2>Where the source is unclear</h2>
<p>The Merck page is a professional reference. It does not give a single age for some vaccines, such as influenza for foals of unvaccinated mares, and its EHV-1/4 foal timing is ambiguous. Penn State notes only that foal and broodmare schedules differ. A foal that did not nurse well or whose mare's vaccine history is unknown should be checked by a veterinarian. See <a href="/qa/vaccination/which-vaccines-do-horses-need/">core vs risk-based vaccines</a>.</p>''',
  src=['merckvacc','psuvacc'], rel=['which-vaccines-do-horses-need','how-often-do-horses-need-vaccines','vaccine-reactions-in-horses']),

 dict(slug='vaccine-reactions-in-horses', ids=['VET-QA-0600'], urgent=True,
  q='What reactions can horses have to vaccines, and when should I call the vet?',
  title='Horse Vaccine Reactions: What to Watch For',
  meta='Mild swelling, soreness, fever or dullness can follow a vaccine. Hives, colic, bleeding under the skin or anaphylaxis need a vet. Keep lot numbers.',
  short='The AAEP says some horses have temporary muscle swelling, soreness, fever, reduced appetite or lethargy after a vaccine, usually a normal immune response. Hives, bleeding under the skin, colic or anaphylaxis need veterinary care. Record the vaccine lot number and report reactions to the manufacturer.',
  body='''<h2>Expected vs serious (AAEP)</h2>
<ul>
<li>Temporary swelling or soreness at the injection site, or brief fever, reduced appetite or lethargy, are generally part of a normal immune response.</li>
<li>Severe local reactions can take a long time to treat and recover from.</li>
<li>Rarer whole-body reactions, such as hives, bleeding under the skin, colic or anaphylaxis, need veterinary care.</li>
<li>Reactions are not always predictable and are an inherent risk of vaccination. Horses with weakened immunity, pregnancy or immunosuppressive medication need a benefit-versus-risk assessment.</li>
</ul>
<h2>Swelling, heat or pain at the injection site</h2>
<p>Horse-Side Vet Guide (Dr. Doug Thal) says injection-site swelling and pain most commonly follow a vaccine reaction or improper injection technique. Tell your veterinarian, who will record the reaction and discuss alternatives.</p>
<h2>What to do</h2>
<ul>
<li>Call your veterinarian right away for hives, colic, signs of anaphylaxis, or a large, painful swelling that grows quickly.</li>
<li>Note the vaccine lot and serial numbers in your horse's records; the AAEP says they help if a reaction is investigated.</li>
<li>Report reactions to the manufacturer. They can also go to the USDA Center for Veterinary Biologics.</li>
</ul>
<h2>What the sources do not cover</h2>
<p>The AAEP page does not describe how to treat reactions or what to do before revaccinating a horse that has reacted. It refers readers to a separate AAEP guideline on testing horses with severe past reactions. See <a href="/emergency/fever/">fever emergency guide</a> and <a href="/qa/vaccination/how-often-do-horses-need-vaccines/">how often horses need vaccines</a>.</p>''',
  src=['aaepadv','hsvginj'], rel=['how-often-do-horses-need-vaccines','which-vaccines-do-horses-need','vaccines-for-show-and-traveling-horses']),
]


S.update({
 'aaepadultchart': ('AAEP — Adult Horse Vaccination Chart (May 2020)', 'https://old.aaep.org/sites/default/files/Documents/AdultVaccinationChartFINAL05.11.20.pdf'),
 'aaepfoalchart': ('AAEP — Foal Vaccination Chart (2020)', 'https://old.aaep.org/sites/default/files/Documents/Foal_Vaccination_Chart_FINAL_0520.pdf'),
 'psucvi': ('Penn State Extension — Understanding Certificates of Veterinarian Inspection (B. Kirkland; updated April 2, 2024)', 'https://extension.psu.edu/understanding-certificates-of-veterinarian-inspection-health-certificates'),
})

PAGES.extend([

 dict(slug='vaccinating-a-horse-with-no-vaccination-records', ids=['VET-QA-0495'], urgent=False,
  q='How should I plan vaccinations for a horse with no vaccination records?',
  title='Vaccinating a Horse With No Vaccination Records',
  meta='AAEP charts treat unknown history like unvaccinated: adults get a two-dose primary series for several vaccines. Your vet sets the plan.',
  short='The AAEP charts treat a horse with unknown vaccination history like an unvaccinated one, which for adults means a primary series rather than a single booster, and for foals a series that depends on the dam. Tell your veterinarian the history is unknown and try to find old records.',
  body='''<h2>What the AAEP adult chart says (May 2020)</h2>
<p>For adult horses previously unvaccinated or with unknown history:</p>
<ul>
<li><strong>Tetanus:</strong> 2-dose series, second dose 4 to 6 weeks after the first, then annual revaccination.</li>
<li><strong>EEE/WEE:</strong> 2-dose series 4 to 6 weeks apart, then revaccinate before the next vector season.</li>
<li><strong>Rabies:</strong> a single dose, then annual revaccination.</li>
<li><strong>West Nile virus:</strong> the chart's layout made the exact interval hard to read in the copy we used, so confirm details with your veterinarian or at aaep.org.</li>
<li><strong>Risk-based vaccines:</strong> influenza and equine herpesvirus are given as 2- or 3-dose series 3 to 4 weeks apart depending on the manufacturer, and strangles as a 2- or 3-dose series, with revaccination intervals set by risk.</li>
</ul>
<h2>Foals</h2>
<p>The AAEP foal chart uses a different schedule when the dam's history is unknown. For tetanus, foals of unvaccinated or unknown-history mares start at 3 to 4 months, against 4 to 6 months for foals of vaccinated mares. For rabies, foals of mares vaccinated in the prior year get a 2-dose series because of possible maternal antibody interference, while foals of unvaccinated or unknown-history mares get 1 dose at 4 to 6 months.</p>
<h2>What to do</h2>
<ul>
<li>Tell your veterinarian that the history is unknown, and ask previous owners, barns, trainers and clinics for records.</li>
<li>Let your veterinarian choose the vaccines and intervals for your horse's age, region, travel and use. The AAEP says programs should be developed with a licensed veterinarian.</li>
</ul>
<h2>What the sources do not cover</h2>
<p>The charts give no advice on blood testing to check immunity, and they are guidelines, not product labels. See <a href="/qa/vaccination/which-vaccines-do-horses-need/">core and risk-based vaccines</a>.</p>''',
  src=['aaepadultchart','aaepfoalchart'], rel=['which-vaccines-do-horses-need','how-often-do-horses-need-vaccines','vaccinating-foals-and-broodmares']),

 dict(slug='health-papers-for-horse-travel-cvi-and-coggins', ids=['VET-QA-0548'], urgent=False,
  q='What health paperwork might my horse need for travel?',
  title='Health Papers for Horse Travel: CVI and Coggins',
  meta='Penn State Extension: crossing a state line needs a veterinary inspection certificate and a negative EIA test. Rules vary by state and event.',
  short='Penn State Extension says a horse crossing a state line needs a Certificate of Veterinary Inspection (health certificate) and a negative EIA (Coggins) test. A CVI usually expires after 30 days, and each state sets its own rules, so ask your veterinarian early and check the destination and the event.',
  body='''<h2>Common paperwork (Penn State Extension, updated April 2, 2024)</h2>
<ul>
<li><strong>Certificate of Veterinary Inspection (CVI):</strong> shows a veterinarian recently inspected the horse and found no obvious signs of illness. It is required for travel between states, for some travel within a state, and by many shows and sale barns.</li>
<li><strong>Negative EIA (Coggins) test:</strong> required with the CVI when crossing a state line.</li>
<li><strong>Identification:</strong> a CVI lists the horse's breed, sex, color, age and permanent ID such as a microchip or tattoo.</li>
</ul>
<h2>What a CVI contains</h2>
<p>Origin and destination contacts, the veterinarian's name, clinic and accreditation number, the horse's description, the EIA test result, date and lab, the CVI number and issue date, and the transport date and purpose.</p>
<h2>Validity and rules</h2>
<ul>
<li>A CVI usually expires after thirty days, though some states allow extensions up to six months. In some outbreak areas it may be valid for only 72 hours.</li>
<li>Each state sets its own requirements, and some events and facilities ask for more, such as proof of a negative EIA test.</li>
</ul>
<h2>What to do</h2>
<ul>
<li>Contact your veterinarian early to confirm origin and destination requirements, and check with the facility or event.</li>
<li>Check current state requirements. The article points to Global Vet Link (animalregs.com) but notes it may not be up to date.</li>
</ul>
<h2>What the source does not cover</h2>
<p>It does not cover international travel, and it does not list every state's rules. See <a href="/qa/infectious/what-is-a-coggins-test/">what a Coggins test is</a> and <a href="/qa/vaccination/vaccines-for-show-and-traveling-horses/">vaccines for show and traveling horses</a>.</p>''',
  src=['psucvi'], rel=['vaccines-for-show-and-traveling-horses','which-vaccines-do-horses-need']),
])


S.update({
 'tuftswell': ('Tufts Veterinary Field Service — Routine & Wellness Care for Horses', 'https://vet.tufts.edu/tufts-veterinary-field-service/services-species/horses/routine-wellness-care-horses'),
})

PAGES.extend([

 dict(slug='how-often-should-a-horse-have-a-wellness-exam', ids=['VET-QA-0496'], urgent=False,
  q='How often should my horse have a routine veterinary examination?',
  title='How Often Should a Horse Have a Wellness Exam?',
  meta='Tufts Veterinary Field Service suggests a yearly wellness exam for young and adult horses and twice a year for horses over 20. Ask your vet to tailor it.',
  short='Tufts Veterinary Field Service suggests a wellness physical exam once a year for young and adult horses and twice a year for geriatric horses over 20. Routine care it lists includes annual core vaccines, dental exams, fecal egg counts and an annual Coggins test. Your veterinarian can tailor the schedule to your horse.',
  body='''<h2>Frequency (Tufts Veterinary Field Service)</h2>
<ul>
<li>Young and adult horses: a wellness physical exam once a year.</li>
<li>Geriatric horses over 20: twice a year.</li>
</ul>
<h2>Routine care the page lists</h2>
<ul>
<li><strong>Vaccines:</strong> annual core vaccines for rabies, eastern and western equine encephalomyelitis, tetanus and West Nile virus. Show horses may also need flu-rhino and strangles vaccines.</li>
<li><strong>Dental:</strong> a comprehensive teeth exam at least once or twice a year, and at least two oral exams a year for geriatric horses.</li>
<li><strong>Parasite control:</strong> a fecal egg count each spring and fall to guide an individualized deworming plan.</li>
<li><strong>Bloodwork:</strong> an annual Coggins test for equine infectious anemia, and PPID monitoring for geriatric horses.</li>
</ul>
<h2>What the source does not cover</h2>
<p>The page shows no publication date and does not say how risk-based exposure should change the schedule. Ask your veterinarian. See <a href="/qa/vaccination/how-often-do-horses-need-vaccines/">how often horses need vaccines</a> and <a href="/qa/parasites/fecal-egg-counts-and-signs-of-worms/">fecal egg counts</a>.</p>''',
  src=['tuftswell'], rel=['how-often-do-horses-need-vaccines','which-vaccines-do-horses-need']),
])

# Batch 1 (AAEP 2026 chart): sources and pages added 2026-11-29
S.update({
 'aaepadult2026': ('AAEP — Vaccinations for Adult Horses chart (2026 revision)', 'https://aaep.org/wp-content/uploads/2020/05/Revised-Adult-Horse-Vaccine-Chart-FINAL-2026.pdf'),
 'aaepguide': ('AAEP — Vaccination Guidelines (core and risk-based vaccines)', 'https://aaep.org/guidelines-resources/vaccination-guidelines/'),
 'aaeppassive': ('AAEP — Vaccination and Passive Transfer (reviewed by AAEP Infectious Disease Committee, 2021)', 'https://aaep.org/guidelines-resources/vaccination-guidelines/vaccination-and-passive-transfer/'),
 'merckbreed': ('Merck Veterinary Manual — Vaccination in Breeding Horses (P. L. Sertich; full review Feb 2021)', 'https://www.merckvetmanual.com/veterinary/management-and-nutrition/management-of-reproduction-horses/vaccination-in-breeding-horses'),
})
PAGES.extend([
 dict(slug='tetanus-booster-after-horse-wound-or-surgery', ids=[], urgent=False,
  q='Does my horse need a tetanus booster after a wound or before surgery?',
  title='Horse Tetanus Booster After a Wound',
  meta='The AAEP says a horse needs a tetanus booster at a penetrating injury or before surgery if its last dose was over 6 months ago. Ask your vet.',
  short="The AAEP adult vaccine chart says to give a tetanus booster at the time of a penetrating injury, or before surgery, if the horse's last tetanus dose was given more than 6 months earlier. Tell your veterinarian the date of the last dose.",
  body='''<h2>What the AAEP chart says (2026)</h2>
<ul>
<li>Tetanus is one of the four AAEP core vaccines, along with EEE/WEE, West Nile virus and rabies.</li>
<li>Previously vaccinated adult horses are revaccinated every year.</li>
<li>Adults that are unvaccinated or have no vaccination history get a 2-dose series, with the second dose 4 to 6 weeks after the first, then yearly revaccination.</li>
<li>A booster is given at the time of a penetrating injury, or before surgery, if the last dose was given more than 6 months earlier.</li>
</ul>
<h2>What to do</h2>
<ul>
<li>Call your veterinarian about the wound itself. A vaccine schedule does not replace an exam. See <a href="/emergency/wound-care/">wound care and first aid</a>.</li>
<li>Find the date of your horse's last tetanus vaccine in your records and tell your veterinarian, because the 6-month point decides whether a booster is listed.</li>
<li>If you have no records, tell your veterinarian the history is unknown. See <a href="/qa/vaccination/vaccinating-a-horse-with-no-vaccination-records/">vaccinating a horse with no records</a>.</li>
</ul>
<h2>What the sources do not cover</h2>
<p>The chart entry is a vaccination schedule. It does not describe wound care or other treatment, and it does not define which injuries count as penetrating. Your veterinarian decides what your horse needs.</p>''',
  src=['aaepadult2026', 'aaepguide'], rel=['which-vaccines-do-horses-need', 'aaep-core-vaccine-boosters-for-adult-horses', 'vaccinating-a-horse-with-no-vaccination-records']),
 dict(slug='aaep-core-vaccine-boosters-for-adult-horses', ids=[], urgent=False,
  q='How often do adult horses need core vaccine boosters, and when is every 6 months considered?',
  title='AAEP Core Vaccine Boosters for Adults',
  meta='AAEP chart: adult horses get yearly core boosters, EEE/WEE and West Nile before mosquito season. A 6-month interval may apply. Ask your vet.',
  short='For previously vaccinated adults, the AAEP chart lists yearly boosters for tetanus and rabies, and yearly boosters before vector (mosquito) season for EEE/WEE and West Nile virus. It says to consider a 6-month interval for EEE/WEE in horses under 5 and in endemic regions with long vector seasons, and for West Nile virus in endemic regions with long vector seasons.',
  body='''<h2>Previously vaccinated adults (AAEP 2026)</h2>
<ul>
<li>EEE/WEE: yearly revaccination, before the start of vector season.</li>
<li>West Nile virus: yearly revaccination, before the start of vector season.</li>
<li>Tetanus: yearly revaccination.</li>
<li>Rabies: yearly revaccination.</li>
</ul>
<h2>Unvaccinated adults or unknown history</h2>
<ul>
<li>EEE/WEE, tetanus and West Nile virus: a 2-dose series, with the second dose 4 to 6 weeks after the first, then yearly revaccination. For EEE/WEE and West Nile, the yearly booster goes in before vector season.</li>
<li>Rabies: a single dose, then yearly revaccination.</li>
</ul>
<h2>When a 6-month interval is considered</h2>
<ul>
<li>EEE/WEE: horses under 5 years old, and horses living in endemic regions with extended vector seasons.</li>
<li>West Nile virus: endemic regions with extended vector seasons.</li>
</ul>
<h2>What to do</h2>
<ul>
<li>Ask your veterinarian when vector season starts where your horse lives and whether your area counts as an extended season.</li>
<li>Keep dated vaccine records so the next due date is clear.</li>
</ul>
<h2>What the sources do not cover</h2>
<p>The chart does not say which regions count as endemic or when mosquito season starts in a given place. Risk-based vaccines such as influenza, EHV and strangles have their own schedules. The AAEP says vaccination programs should be developed with a licensed veterinarian. See <a href="/qa/vaccination/how-often-do-horses-need-vaccines/">how often horses need vaccines</a>.</p>''',
  src=['aaepadult2026', 'aaepguide'], rel=['how-often-do-horses-need-vaccines', 'which-vaccines-do-horses-need', 'tetanus-booster-after-horse-wound-or-surgery']),
 dict(slug='pregnant-mare-vaccine-timing-aaep', ids=[], urgent=False,
  q='When should a pregnant mare be vaccinated, and which vaccines are avoided during pregnancy?',
  title='Pregnant Mare Vaccine Timing (AAEP)',
  meta='The AAEP says vaccinate broodmares 4 to 6 weeks before foaling. Anthrax is not advised in pregnancy; EVA only if high risk. Ask your vet.',
  short='The AAEP recommends vaccinating broodmares 4 to 6 weeks before foaling, both to protect the mare and to raise antibody levels in her colostrum. It notes that most vaccines used in late gestation do not carry a safe-for-pregnant-mares claim, so your veterinarian chooses the products. The AAEP chart does not recommend anthrax vaccine during gestation, or EVA vaccine unless the risk is high.',
  body='''<h2>Why the 4 to 6 week window</h2>
<p>The AAEP says broodmare vaccination 4 to 6 weeks before foaling protects the mare and increases the antibodies passed to the foal in colostrum. It also notes that most vaccines used in late gestation are not labeled as safe for use in pregnant mares, so product choice belongs with your veterinarian.</p>
<h2>Core vaccines for broodmares (AAEP 2026)</h2>
<ul>
<li>EEE/WEE, tetanus and West Nile virus, previously vaccinated mares: yearly, 4 to 6 weeks before foaling.</li>
<li>EEE/WEE and tetanus, unvaccinated mares or unknown history: a 2-dose series, then revaccination 4 to 6 weeks before foaling. Your veterinarian sets the spacing.</li>
<li>West Nile virus, unvaccinated mares: the chart prefers vaccinating when the mare is open (not pregnant). In high-risk areas the primary series used for unvaccinated adults is started.</li>
<li>Rabies: yearly, 4 to 6 weeks before foaling, or before breeding. Because immunity lasts a long time, it can be given after foaling but before breeding, which reduces the number of vaccines given before foaling.</li>
</ul>
<h2>Risk-based vaccines in pregnancy</h2>
<ul>
<li>EHV (rhinopneumonitis): the AAEP chart lists a 3-dose series at 5, 7 and 9 months of gestation, using a product labeled to prevent EHV abortion. The Merck Veterinary Manual also gives 5, 7 and 9 months.</li>
<li>Anthrax: not recommended during gestation.</li>
<li>Equine viral arteritis (EVA): not recommended unless the mare is high risk. A mare in foal should be vaccinated only after foaling and at least 3 weeks before breeding. The manufacturer does not recommend use in pregnant mares, especially in the last 2 months of pregnancy.</li>
</ul>
<h2>What the sources do not cover</h2>
<p>Other risk-based vaccines, such as influenza, strangles, Potomac horse fever, botulism and rotavirus, have their own timing for mares. Ask your veterinarian or check the AAEP chart. This page does not cover foal vaccines. See <a href="/qa/vaccination/vaccinating-foals-and-broodmares/">vaccinating foals and broodmares</a> and <a href="/qa/mare-foaling/">mare and foaling questions</a>.</p>''',
  src=['aaepadult2026', 'aaeppassive', 'merckbreed'], rel=['vaccinating-foals-and-broodmares', 'which-vaccines-do-horses-need', 'aaep-core-vaccine-boosters-for-adult-horses']),
])
