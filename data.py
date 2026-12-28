# -*- coding: utf-8 -*-
"""Content data for the Dentocare site. Kept separate from templating logic."""

DOCTORS = [
    {
        "slug": "dr-shashank-katiyar",
        "name": "Dr. Shashank Katiyar",
        "qualification": "BDS, MDS (Orthodontics &amp; Dentofacial Orthopaedics)",
        "role": "Orthodontist &amp; Co-founder",
        "experience": "15+ years",
        "college": "Rungta College of Dental Sciences and Research",
        "reg_no": "CGDC/17/PG/265",
        "icon": "fa-tooth",
        "photo": "dr-shashank-portrait.webp",
        "bio": (
            "Dr. Shashank Katiyar is a BDS, MDS-qualified Orthodontist with 15+ years of experience, and "
            "the co-founder of Dentocare Dental Clinic in Junwani, Bhilai. A graduate of Rungta College of "
            "Dental Sciences and Research, his practice focuses on braces, clear (invisible) aligners and "
            "correcting bite and jaw alignment issues in children and adults. He also runs orthodontic OPD "
            "consultations across several towns in Chhattisgarh so that patients outside Bhilai&ndash;Durg do "
            "not have to travel for every visit."
        ),
        "focus": [
            "Braces (metal &amp; ceramic) and clear aligners",
            "Jaw, bite &amp; crowding correction",
            "Orthodontic OPD across Chhattisgarh",
        ],
    },
    {
        "slug": "dr-lovepreet-katiyar",
        "name": "Dr. Lovepreet Katiyar",
        "qualification": "BDS",
        "role": "Cosmetic Dental Surgeon &amp; Co-founder",
        "experience": "9+ years",
        "college": "Rungta College of Dental Sciences and Research",
        "reg_no": "CGDC/G/17/2556",
        "icon": "fa-tooth",
        "photo": "dr-lovepreet-portrait.webp",
        "bio": (
            "Dr. Lovepreet Katiyar is a BDS-qualified Cosmetic Dental Surgeon with 9+ years of experience, "
            "a graduate of Rungta College of Dental Sciences and Research, and co-founder of Dentocare Dental "
            "Clinic. She handles general and cosmetic dentistry for the whole family &mdash; from fillings, "
            "root canal, crowns and tooth whitening to smile design and kids' dental care &mdash; with an "
            "emphasis on gentle, anxiety-free treatment."
        ),
        "focus": [
            "Smile design, whitening &amp; cosmetic dentistry",
            "Root canal, crowns &amp; restorative care",
            "Kids &amp; family dentistry",
        ],
    },
]

# ---------------------------------------------------------------------------
# Braces & Aligners (speciality hub + 3 sub-pages)
# ---------------------------------------------------------------------------
BRACES_HUB = {
    "slug": "braces-aligners-bhilai",
    "title": "Braces & Clear Aligners in Bhilai | MDS Orthodontist",
    "h1": "Braces &amp; Clear Aligners in Bhilai by an MDS Orthodontist",
    "meta": "Braces and clear aligners in Junwani, Bhilai under MDS Orthodontist Dr. Shashank Katiyar. Metal, ceramic and invisible aligner options. Call +91 70008 75600.",
    "intro": (
        "Dentocare Dental Clinic is Bhilai&rsquo;s braces and clear aligners speciality practice, led by "
        "Dr. Shashank Katiyar, MDS in Orthodontics. Whether you need traditional metal braces, discreet "
        "ceramic braces, or fully invisible clear aligners, every treatment plan starts with a full bite "
        "and jaw assessment before we recommend an option."
    ),
}

BRACES_SUBPAGES = [
    {
        "slug": "clear-aligners-bhilai",
        "name": "Clear Aligners",
        "title": "Invisible Clear Aligners in Bhilai | Dentocare",
        "h1": "Invisible Clear Aligners in Bhilai &amp; Durg",
        "meta": "Clear (invisible) aligners in Bhilai from Dentocare Dental Clinic. Removable, near-invisible teeth straightening planned by an MDS Orthodontist. Call 70008 75600.",
        "answer": (
            "Clear aligners are a series of custom-made, removable, transparent trays that gradually move "
            "your teeth into position &mdash; an alternative to metal braces that is far less noticeable "
            "and can be taken out to eat and brush."
        ),
        "who": [
            "Adults and working professionals who want a discreet option for work or photos",
            "Mild to moderate crowding, spacing or bite issues",
            "Patients who prefer removable trays over fixed wires",
            "Anyone who has completed braces treatment and wants a retention option",
        ],
        "steps": [
            ("Scan &amp; assessment", "Digital photographs, X-rays and a bite assessment to confirm whether aligners suit your case."),
            ("Treatment plan", "A custom sequence of trays is planned to move your teeth step by step."),
            ("Wearing the trays", "Each tray is worn for the prescribed hours per day and changed on schedule, typically every 1&ndash;2 weeks."),
            ("Review visits", "Periodic check-ups to track progress and issue the next set of trays."),
            ("Retention", "A retainer is fitted at the end of treatment to hold the new position."),
        ],
        "duration": "Typically a few months to around 1&ndash;1.5 years, depending on how much movement is needed &mdash; confirmed after your assessment.",
        "cost_factors": [
            "How many teeth need to move, and by how much",
            "Number of aligner trays required in the full sequence",
            "Whether any teeth need attachments (small tooth-coloured bumps) for better grip",
            "Retainer and follow-up visits after treatment",
        ],
    },
    {
        "slug": "metal-braces-bhilai",
        "name": "Metal Braces",
        "title": "Metal Braces Treatment in Bhilai | Dentocare",
        "h1": "Metal Braces in Bhilai",
        "meta": "Metal braces treatment in Bhilai by MDS Orthodontist Dr. Shashank Katiyar at Dentocare Dental Clinic, Junwani. Call 70008 75600.",
        "answer": (
            "Metal braces use stainless-steel brackets bonded to each tooth and connected by a wire, which is "
            "adjusted at follow-up visits to move teeth into alignment. They remain the most proven and "
            "cost-effective way to correct a wide range of crowding and bite problems."
        ),
        "who": [
            "Children and teenagers during active jaw growth",
            "Moderate to severe crowding, spacing or bite problems",
            "Cases needing precise control that fixed brackets give over removable trays",
        ],
        "steps": [
            ("Assessment &amp; records", "Photographs, X-rays and models to plan tooth movement."),
            ("Bonding", "Brackets are bonded to the teeth and the first wire is placed."),
            ("Monthly adjustments", "Wires are changed or tightened roughly every 4&ndash;6 weeks to guide movement."),
            ("Debonding", "Once alignment is achieved, brackets are removed and teeth are polished."),
            ("Retention", "A fixed or removable retainer keeps teeth in their new position."),
        ],
        "duration": "Commonly around 1&ndash;2.5 years depending on the complexity of the case.",
        "cost_factors": [
            "Complexity of the bite correction and number of teeth involved",
            "Whether extractions or other preparatory work are needed",
            "Number of adjustment visits over the full treatment",
            "Retainers after braces are removed",
        ],
    },
    {
        "slug": "ceramic-braces-bhilai",
        "name": "Ceramic Braces",
        "title": "Ceramic (Tooth-Coloured) Braces in Bhilai",
        "h1": "Ceramic Braces in Bhilai",
        "meta": "Tooth-coloured ceramic braces in Bhilai at Dentocare Dental Clinic. A less visible alternative to metal braces. Call 70008 75600.",
        "answer": (
            "Ceramic braces work exactly like metal braces but use tooth-coloured or clear brackets, making "
            "them considerably less noticeable &mdash; a good middle ground between visible metal braces and "
            "removable clear aligners."
        ),
        "who": [
            "Teens and adults who want effective correction with a more discreet look",
            "Moderate to severe alignment cases where fixed brackets give better control than aligners",
            "Patients who want a wire-based option but are conscious of visible metal",
        ],
        "steps": [
            ("Assessment &amp; records", "Full photographic, X-ray and bite assessment."),
            ("Bonding", "Tooth-coloured ceramic brackets are bonded and the first wire placed."),
            ("Adjustment visits", "Regular visits to tighten or change wires as teeth move."),
            ("Debonding", "Brackets are removed once the desired alignment is reached."),
            ("Retention", "A retainer maintains the corrected position."),
        ],
        "duration": "Similar to metal braces &mdash; typically 1&ndash;2.5 years depending on the case.",
        "cost_factors": [
            "Ceramic brackets generally cost more than metal for the same case",
            "Complexity and length of treatment",
            "Number of adjustment visits",
            "Retention after braces are removed",
        ],
    },
]

# ---------------------------------------------------------------------------
# Services (11 service pages)
# ---------------------------------------------------------------------------
SERVICES = [
    {
        "slug": "root-canal-treatment-bhilai", "icon": "fa-tooth", "name": "Root Canal Treatment",
        "title": "Root Canal Treatment in Bhilai | Dentocare",
        "h1": "Root Canal Treatment in Bhilai",
        "meta": "Painless root canal treatment (RCT) in Bhilai at Dentocare Dental Clinic, Junwani. Save a badly decayed or infected tooth. Call 70008 75600.",
        "short": "Save an infected or badly decayed tooth instead of extracting it.",
        "answer": "Root canal treatment removes infected or inflamed pulp from inside a tooth, cleans and seals the canal, so the natural tooth can be saved instead of extracted.",
        "who": [
            "Lingering pain from hot, cold or sweet foods",
            "Deep decay reaching close to the nerve",
            "A cracked or badly broken tooth",
            "Swelling or a recurring pimple-like bump on the gum",
        ],
        "steps": [
            ("Diagnosis", "An X-ray and examination confirm whether the tooth needs root canal treatment."),
            ("Cleaning the canal", "Under local anaesthesia, infected pulp is removed and the canal is cleaned and shaped."),
            ("Sealing", "The cleaned canal is filled and sealed to prevent re-infection."),
            ("Crown placement", "A crown is usually recommended afterwards to protect and strengthen the tooth."),
        ],
        "duration": "Usually completed in 1&ndash;2 visits of about 45&ndash;60 minutes each, confirmed by the treating doctor.",
        "cost_factors": ["Number of canals in the tooth (front teeth vs. molars)", "Whether re-treatment of an old root canal is needed", "Crown placed after the procedure"],
        "faqs": [
            ("Is root canal treatment painful?", "Modern RCT is done under local anaesthesia and is generally no more uncomfortable than getting a filling. Mild soreness for a day or two afterwards is normal."),
            ("Can I eat normally after root canal treatment?", "Avoid chewing on the treated side until any temporary filling or crown is placed; your dentist will guide you on timing."),
        ],
    },
    {
        "slug": "dental-implants-bhilai", "icon": "fa-screwdriver-wrench", "name": "Dental Implants",
        "title": "Dental Implants in Bhilai | Dentocare",
        "h1": "Dental Implants in Bhilai",
        "meta": "Dental implants in Bhilai to replace missing teeth permanently, at Dentocare Dental Clinic, Junwani. Call 70008 75600 for a consultation.",
        "short": "A fixed, permanent replacement for one or more missing teeth.",
        "answer": "A dental implant is a titanium post placed in the jawbone that acts as an artificial tooth root, onto which a crown is fixed &mdash; a long-term, fixed replacement for a missing tooth.",
        "who": [
            "One or more missing teeth",
            "Patients who dislike removable dentures",
            "Adequate jawbone to support an implant (assessed by X-ray/scan)",
            "Good general and gum health",
        ],
        "steps": [
            ("Assessment", "X-ray/scan to check bone quality and plan implant placement."),
            ("Implant placement", "The implant post is placed in the jawbone under local anaesthesia."),
            ("Healing period", "The implant integrates with the bone over a period of weeks to a few months."),
            ("Crown placement", "Once healed, a custom crown is fixed onto the implant."),
        ],
        "duration": "The full process typically spans a few months including the healing period; timelines are confirmed after assessment.",
        "cost_factors": ["Number of implants needed", "Bone quality (whether bone grafting is needed first)", "Type of crown placed on the implant"],
        "faqs": [
            ("Is dental implant surgery painful?", "It is done under local anaesthesia; most patients report mild discomfort for a few days, managed with prescribed medication."),
            ("How long do dental implants last?", "With good oral hygiene and regular check-ups, implants can last many years to a lifetime."),
        ],
    },
    {
        "slug": "teeth-cleaning-scaling-bhilai", "icon": "fa-wind", "name": "Teeth Cleaning &amp; Scaling",
        "title": "Teeth Cleaning (Scaling &amp; Polishing) in Bhilai",
        "h1": "Painless Teeth Cleaning in Bhilai",
        "meta": "Professional teeth cleaning, scaling and polishing in Bhilai at Dentocare Dental Clinic. Removes plaque, tartar and stains. Call 70008 75600.",
        "short": "Removes plaque, tartar and surface stains for healthier gums.",
        "answer": "Scaling and polishing is a professional cleaning that removes hardened plaque (tartar) and surface stains from teeth and below the gumline, which a toothbrush alone cannot remove.",
        "who": [
            "Bleeding or swollen gums while brushing",
            "Visible tartar build-up or yellowish staining",
            "Bad breath that does not improve with brushing",
            "Anyone due for a routine 6-monthly check-up and clean",
        ],
        "steps": [
            ("Examination", "A quick check of gums and teeth before cleaning."),
            ("Scaling", "An ultrasonic scaler removes tartar from the tooth surface and gumline."),
            ("Polishing", "Teeth are polished to remove surface stains and smooth the enamel."),
            ("Advice", "Guidance on brushing technique and interval for the next clean."),
        ],
        "duration": "About 20&ndash;40 minutes in a single visit for most patients.",
        "cost_factors": ["Amount of tartar build-up", "Whether gum disease treatment is also needed", "Frequency of previous cleanings"],
        "faqs": [
            ("Does scaling damage tooth enamel?", "No &mdash; professional scaling is safe for enamel. It removes only the plaque/tartar sitting on the tooth surface."),
            ("How often should I get my teeth cleaned?", "Most patients are advised a professional clean every 6 months, though your dentist may suggest a different interval."),
        ],
    },
    {
        "slug": "kids-dentist-bhilai", "icon": "fa-child-reaching", "name": "Kids Dentistry",
        "title": "Kids Dentist (Pedodontist) in Bhilai | Dentocare",
        "h1": "Kids Dental Care in Bhilai",
        "meta": "Gentle, kid-friendly dental care in Bhilai at Dentocare Dental Clinic &mdash; check-ups, cavity treatment and fluoride care for children. Call 70008 75600.",
        "short": "Gentle, friendly dental check-ups and treatment for children.",
        "answer": "Kids&rsquo; dentistry covers check-ups, cavity treatment, fluoride application and guidance for milk and permanent teeth, delivered in a calm, child-friendly way to build positive habits early.",
        "who": [
            "First dental visit for a toddler or young child",
            "Cavities in milk teeth",
            "Thumb-sucking, teeth-grinding or early bite concerns",
            "Routine 6-monthly check-ups for school-age children",
        ],
        "steps": [
            ("Gentle introduction", "A friendly first visit to familiarise the child with the clinic."),
            ("Examination", "Checking milk/permanent teeth, cavities and bite development."),
            ("Treatment", "Cavity fillings, fluoride application or other care as needed."),
            ("Home-care guidance", "Simple brushing and diet tips for parents."),
        ],
        "duration": "Usually 15&ndash;30 minutes per visit, kept short and comfortable for the child.",
        "cost_factors": ["Number of teeth needing treatment", "Type of filling material used", "Whether sealants or fluoride treatment are added"],
        "faqs": [
            ("At what age should a child&rsquo;s first dental check-up be?", "Most dentists recommend a first check-up around the time the first tooth erupts, or by the first birthday, and then every 6 months."),
            ("Do milk teeth cavities need treatment if the tooth will fall out anyway?", "Yes &mdash; untreated cavities can cause pain, infection and affect the permanent tooth developing underneath."),
        ],
    },
    {
        "slug": "crowns-bridges-bhilai", "icon": "fa-crown", "name": "Crowns &amp; Bridges",
        "title": "Dental Crowns &amp; Bridges in Bhilai",
        "h1": "Crowns &amp; Bridges in Bhilai",
        "meta": "Dental crowns and bridges in Bhilai at Dentocare Dental Clinic &mdash; restore damaged teeth or replace missing teeth. Call 70008 75600.",
        "short": "Restore a damaged tooth or replace a missing one with a fixed bridge.",
        "answer": "A crown is a cap that covers and strengthens a damaged tooth; a bridge replaces one or more missing teeth by anchoring an artificial tooth to the neighbouring teeth or implants.",
        "who": [
            "A tooth weakened after root canal treatment or a large filling",
            "A cracked or heavily worn tooth",
            "One or more missing teeth where a fixed (non-removable) option is preferred",
        ],
        "steps": [
            ("Preparation", "The tooth (or teeth) is shaped to receive a crown, and an impression/scan is taken."),
            ("Temporary crown", "A temporary crown protects the tooth while the permanent one is made."),
            ("Fitting", "The permanent crown or bridge is checked for fit, bite and colour match, then cemented."),
        ],
        "duration": "Typically 2 visits over 1&ndash;2 weeks, depending on the lab turnaround for the crown/bridge.",
        "cost_factors": ["Material used (metal, ceramic or zirconia)", "Number of teeth covered by a bridge", "Whether a root canal is needed first"],
        "faqs": [
            ("How long do dental crowns last?", "With good care, crowns commonly last 10 years or more before they may need replacement."),
            ("Can a bridge be removed by the patient?", "No, a bridge is fixed in place and only a dentist can remove it; a removable option would be a partial denture instead."),
        ],
    },
    {
        "slug": "tooth-coloured-fillings-bhilai", "icon": "fa-fill-drip", "name": "Tooth-Coloured Fillings",
        "title": "Tooth-Coloured Fillings in Bhilai",
        "h1": "Tooth-Coloured Fillings in Bhilai",
        "meta": "Tooth-coloured composite fillings in Bhilai at Dentocare Dental Clinic for cavities and chipped teeth. Call 70008 75600.",
        "short": "Natural-looking composite fillings for cavities and minor chips.",
        "answer": "Tooth-coloured (composite) fillings restore a cavity or a minor chip using a resin material shade-matched to your tooth, so the repair blends in rather than showing as a dark or silver filling.",
        "who": [
            "A new cavity detected on check-up",
            "A small chip or crack in a visible tooth",
            "Patients who want to replace old silver (amalgam) fillings",
        ],
        "steps": [
            ("Numbing the area", "Local anaesthesia if needed, depending on cavity depth."),
            ("Removing decay", "Decayed tooth structure is cleaned out."),
            ("Placing the filling", "Composite material is layered, shaped and hardened with a curing light."),
            ("Finishing", "The filling is polished and the bite checked."),
        ],
        "duration": "Usually 20&ndash;40 minutes per tooth in a single visit.",
        "cost_factors": ["Size and number of cavities", "Whether the cavity is close to the nerve (may need root canal instead)"],
        "faqs": [
            ("How long do composite fillings last?", "Typically several years, depending on location in the mouth and oral hygiene; back teeth see more chewing force so may need earlier replacement."),
        ],
    },
    {
        "slug": "dentures-bhilai", "icon": "fa-tooth", "name": "Dentures",
        "title": "Dentures in Bhilai | Dentocare Dental Clinic",
        "h1": "Complete &amp; Partial Dentures in Bhilai",
        "meta": "Complete and partial dentures in Bhilai at Dentocare Dental Clinic &mdash; a removable option to replace missing teeth. Call 70008 75600.",
        "short": "Removable replacement for some or all missing teeth.",
        "answer": "Dentures are removable appliances that replace some (partial denture) or all (complete denture) missing teeth, restoring the ability to chew and speak comfortably and supporting facial structure.",
        "who": [
            "Multiple or all teeth missing in an arch",
            "Patients not suitable for, or not wanting, dental implants",
            "Need for an affordable, removable tooth-replacement option",
        ],
        "steps": [
            ("Assessment &amp; impressions", "Impressions and bite measurements of the gums and remaining teeth."),
            ("Trial fitting", "A trial denture is checked for fit, bite and appearance."),
            ("Final fitting", "The finished denture is fitted and adjusted for comfort."),
            ("Follow-up", "Minor adjustments as the mouth adapts to the new denture."),
        ],
        "duration": "Typically 3&ndash;5 visits over a few weeks.",
        "cost_factors": ["Complete vs. partial denture", "Material used for the base and teeth", "Number of adjustment visits needed"],
        "faqs": [
            ("How long does it take to get used to new dentures?", "Most patients adapt within a few weeks; your dentist will see you for adjustment visits during this period."),
        ],
    },
    {
        "slug": "wisdom-tooth-removal-bhilai", "icon": "fa-tooth", "name": "Wisdom Tooth Removal",
        "title": "Wisdom Tooth Removal in Bhilai | Dentocare",
        "h1": "Wisdom Tooth Removal in Bhilai",
        "meta": "Safe wisdom tooth extraction in Bhilai at Dentocare Dental Clinic for pain, impaction or crowding caused by wisdom teeth. Call 70008 75600.",
        "short": "Safe removal of painful, impacted or problematic wisdom teeth.",
        "answer": "Wisdom tooth removal is the extraction of a third molar that is causing pain, infection, impaction or crowding of nearby teeth, usually confirmed with an X-ray beforehand.",
        "who": [
            "Pain or swelling at the back of the jaw",
            "An impacted (stuck) wisdom tooth seen on X-ray",
            "Repeated infection around a partially erupted wisdom tooth",
            "Wisdom teeth causing crowding of other teeth",
        ],
        "steps": [
            ("X-ray assessment", "Confirms the tooth position and whether it is impacted."),
            ("Local anaesthesia", "The area is numbed before the procedure."),
            ("Extraction", "The tooth is removed; impacted teeth may need a small surgical approach."),
            ("Aftercare", "Guidance on rest, diet and medication for healing."),
        ],
        "duration": "Usually a single visit of 20&ndash;45 minutes, depending on complexity.",
        "cost_factors": ["Simple extraction vs. surgical removal of an impacted tooth", "Number of wisdom teeth removed"],
        "faqs": [
            ("Is wisdom tooth removal painful?", "It is performed under local anaesthesia; some swelling and soreness for a few days afterwards is normal and manageable with medication."),
        ],
    },
    {
        "slug": "tooth-whitening-bhilai", "icon": "fa-wand-magic-sparkles", "name": "Tooth Whitening",
        "title": "Teeth Whitening in Bhilai | Dentocare Dental Clinic",
        "h1": "Professional Teeth Whitening in Bhilai",
        "meta": "Professional tooth whitening in Bhilai at Dentocare Dental Clinic, Junwani. Brighten stained or discoloured teeth safely. Call 70008 75600.",
        "short": "Brighten stained or discoloured teeth, safely, in-clinic.",
        "answer": "Professional teeth whitening uses a controlled bleaching gel, applied and monitored by a dentist, to lighten stains and discolouration more effectively and safely than over-the-counter kits.",
        "who": [
            "Teeth stained by tea, coffee, tobacco or simply age",
            "Anyone wanting a brighter smile before an event",
            "Patients who have tried home-whitening kits without clear results",
        ],
        "steps": [
            ("Examination", "Checking for cavities or gum issues that should be treated before whitening."),
            ("Shade recording", "Current tooth shade is noted so the result can be measured."),
            ("Whitening application", "A bleaching gel is applied and activated under controlled, in-clinic conditions."),
            ("Aftercare advice", "Guidance on foods and drinks to avoid for a day or two to help the result last."),
        ],
        "duration": "Usually completed in a single visit of about 45&ndash;60 minutes.",
        "cost_factors": ["Degree of staining", "Number of sessions needed for the desired shade", "Whether a take-home touch-up kit is also provided"],
        "faqs": [
            ("Does teeth whitening damage enamel?", "When done under professional supervision with a controlled gel concentration, whitening is safe for enamel. Repeated, unsupervised use of strong whitening products carries more risk."),
            ("Will whitening work on crowns, veneers or fillings?", "No &mdash; whitening only lightens natural tooth enamel. Existing crowns, veneers or tooth-coloured fillings will not change shade, so they may need matching or replacing afterwards."),
        ],
    },
    {
        "slug": "gum-disease-treatment-bhilai", "icon": "fa-stethoscope", "name": "Periodontics (Gum Care)",
        "title": "Gum Disease Treatment (Periodontics) in Bhilai",
        "h1": "Gum Disease Treatment in Bhilai",
        "meta": "Periodontics / gum disease treatment in Bhilai at Dentocare Dental Clinic. Deep cleaning and gum care for bleeding, receding or swollen gums. Call 70008 75600.",
        "short": "Treatment for bleeding, swollen or receding gums.",
        "answer": "Periodontics is the branch of dentistry that treats gum disease (gingivitis and periodontitis) through deep cleaning and gum care, aiming to stop further gum and bone loss around the teeth.",
        "who": [
            "Bleeding gums while brushing",
            "Receding gums or teeth that look longer than before",
            "Persistent bad breath despite regular brushing",
            "Loose teeth not explained by an injury",
        ],
        "steps": [
            ("Assessment", "Gum pocket depths and bone support are checked, usually with an X-ray."),
            ("Deep cleaning (scaling &amp; root planing)", "Plaque and tartar are removed from below the gumline."),
            ("Review", "Gums are reassessed after healing, and further treatment is planned if needed."),
        ],
        "duration": "Deep cleaning is typically done over 1&ndash;2 visits; more advanced cases may need more.",
        "cost_factors": ["Severity and extent of gum disease", "Number of visits needed for deep cleaning", "Whether surgical gum treatment is required in advanced cases"],
        "faqs": [
            ("Can gum disease be fully cured?", "Early gum disease (gingivitis) is usually reversible with proper cleaning and home care. More advanced gum disease (periodontitis) can be controlled and stabilised, though some bone loss may not fully reverse."),
        ],
    },
    {
        "slug": "cosmetic-dentistry-bhilai", "icon": "fa-face-smile-beam", "name": "Cosmetic Dentistry",
        "title": "Cosmetic Dentistry &amp; Smile Makeover in Bhilai",
        "h1": "Cosmetic Dentistry in Bhilai",
        "meta": "Cosmetic dentistry and smile makeovers in Bhilai at Dentocare Dental Clinic &mdash; whitening, shaping, crowns and more. Call 70008 75600.",
        "short": "Smile makeovers combining whitening, shaping and restorative work.",
        "answer": "Cosmetic dentistry covers treatments aimed at improving the appearance of your smile &mdash; from whitening and reshaping to crowns &mdash; planned together as part of a smile makeover.",
        "who": [
            "Chipped, worn or uneven front teeth",
            "Discoloured teeth not improved by whitening alone",
            "Gaps or minor unevenness where braces are not wanted",
            "Anyone planning a smile makeover for an event or confidence",
        ],
        "steps": [
            ("Smile assessment", "Photographs and a discussion of what you&rsquo;d like to change."),
            ("Treatment plan", "A combination of whitening, bonding or crowns is proposed depending on your case."),
            ("Treatment", "Each planned procedure is carried out in sequence."),
            ("Review", "The final result is checked and refined if needed."),
        ],
        "duration": "Varies widely by case &mdash; from a single visit for minor bonding to several weeks for a full smile makeover.",
        "cost_factors": ["Which treatments are combined (whitening, bonding, crowns)", "Number of teeth involved", "Material chosen for crowns"],
        "faqs": [
            ("What is included in a smile makeover?", "It can include any combination of whitening, reshaping (bonding), crowns or minor corrective work, chosen after discussing what you want to improve."),
        ],
    },
    {
        "slug": "maxillofacial-prosthesis-bhilai", "icon": "fa-kit-medical", "name": "Maxillofacial Prosthesis",
        "title": "Maxillofacial Prosthesis in Bhilai | Dentocare",
        "h1": "Maxillofacial Prosthesis in Bhilai",
        "meta": "Maxillofacial prosthesis (oral & facial rehabilitation) in Bhilai at Dentocare Dental Clinic. Call 70008 75600 for a consultation.",
        "short": "Custom prostheses that rehabilitate oral or facial structures.",
        "answer": "A maxillofacial prosthesis is a custom-made appliance that replaces or supports jaw, oral or facial structures lost to injury, surgery or a congenital condition, helping restore function and appearance.",
        "who": [
            "Patients recovering from jaw or facial surgery",
            "Those needing an obturator for a cleft palate or similar gap",
            "Trauma cases needing oral or facial structure replacement",
        ],
        "steps": [
            ("Assessment", "Review of medical history, surgical records and the area needing rehabilitation."),
            ("Impressions / scans", "Detailed impressions or scans of the affected area are taken."),
            ("Fabrication", "The custom prosthesis is made to fit precisely."),
            ("Fitting &amp; review", "The prosthesis is fitted and adjusted over follow-up visits."),
        ],
        "duration": "Highly case-specific &mdash; discussed in detail during your consultation.",
        "cost_factors": ["Complexity and size of the prosthesis", "Material used", "Number of fitting and adjustment visits"],
        "faqs": [
            ("Who typically needs a maxillofacial prosthesis?", "Patients recovering from oral or facial surgery, major trauma, or congenital conditions such as a cleft palate, where a custom appliance helps restore speech, chewing or appearance."),
        ],
    },
    {
        "slug": "dental-checkup-bhilai", "icon": "fa-magnifying-glass", "name": "Dental Check-up &amp; Digital X-Ray",
        "title": "Dental Check-up &amp; Digital X-Ray in Bhilai",
        "h1": "Dental Check-up &amp; Digital X-Ray in Bhilai",
        "meta": "Routine dental check-up and digital X-ray in Bhilai at Dentocare Dental Clinic, Junwani. Call 70008 75600 to book.",
        "short": "A routine examination with digital X-ray to catch problems early.",
        "answer": "A dental check-up is a routine examination of teeth, gums and bite, supported by digital X-rays where needed, to catch cavities, gum problems or other issues early &mdash; before they need bigger treatment.",
        "who": [
            "Anyone due for a 6-monthly routine check",
            "New patients visiting Dentocare for the first time",
            "Patients with tooth pain or sensitivity wanting a diagnosis",
        ],
        "steps": [
            ("Examination", "Visual check of teeth, gums and bite."),
            ("Digital X-ray", "Taken where needed to check for cavities, bone levels or other hidden issues."),
            ("Discussion", "Findings and a treatment plan, if required, are explained clearly."),
        ],
        "duration": "About 15&ndash;20 minutes for a routine check-up.",
        "cost_factors": ["Whether X-rays are required", "Whether same-day treatment is also carried out"],
        "faqs": [
            ("How often should I get a dental check-up?", "Most people benefit from a check-up every 6 months, though your dentist may suggest more frequent visits for certain conditions."),
        ],
    },
]

# ---------------------------------------------------------------------------
# Blog posts
# ---------------------------------------------------------------------------
BLOG_POSTS = [
    {
        "slug": "braces-lagwane-ki-sahi-umar-kya-hai",
        "title": "Braces Lagwane ki Sahi Umar Kya Hai?",
        "meta": "Durg-Bhilai mein bachchon aur adults dono ke liye braces lagwane ki sahi umar kya hai, Dentocare Dental Clinic ke MDS Orthodontist se jaaniye.",
        "date": "20 Dec 2026",
        "excerpt": "Bachche ka pehla orthodontic check-up kab karana chahiye, aur kya adults bhi braces lagwa sakte hain &mdash; dono sawalon ka seedha jawab.",
        "body": """
<p><strong>Seedha jawab:</strong> Durg-Bhilai mein bahut se parents aur adults yahi sawal poochte hain. Bachchon ke liye pehla orthodontic check-up 7 saal ki umar tak karwana sahi mana jaata hai, chahe us waqt braces ki zaroorat na bhi ho. Adults ke liye koi upper age limit nahi hai &mdash; agar gums aur jaw healthy hain, to braces ya clear aligners kisi bhi umar mein lagwaye ja sakte hain.</p>

<h2>Bachchon ke liye: 7 saal tak pehla check-up</h2>
<p>Is umar tak bachche ke kuch permanent teeth aa chuke hote hain aur jaw ka growth pattern dikhna shuru ho jaata hai. Agar crowding, crossbite ya jabde ke badhne mein koi dikkat ho, to early check-up se doctor ko plan karne ka time mil jaata hai &mdash; chahe actual treatment baad mein start ho.</p>

<h2>Teenagers: sabse common umar</h2>
<p>Zyadatar braces treatment 11 se 16 saal ki umar ke beech hoti hai, kyunki is waqt jaw abhi bhi badh raha hota hai aur teeth movement aasani se hota hai.</p>

<h2>Adults ke liye bhi option hai</h2>
<p>Agar bachpan mein braces nahi lagwaye, to ghabrane ki baat nahi &mdash; metal braces, ceramic braces ya clear aligners teeno options adults ke liye bhi available hain. Treatment thoda zyada samay le sakta hai agar gums ya bone ki condition alag ho, isliye ek proper assessment zaroori hai.</p>

%(reviewed)s

<h2>Agla kadam</h2>
<p>Agar aap Durg ya Bhilai mein kahin bhi ho, aur apne ya apne bachche ke liye braces ya clear aligners ke baare mein salah chahiye, Dentocare Dental Clinic, Junwani, Bhilai mein Dr. Shashank Katiyar (MDS Orthodontics) se appointment book karein.</p>
""",
    },
    {
        "slug": "clear-aligners-vs-braces-kya-chunein",
        "title": "Clear Aligners vs Braces: Kya Farq Hai, Kya Chunein?",
        "meta": "Durg-Bhilai mein clear aligners aur traditional braces mein kya farq hai? Dentocare Dental Clinic se jaaniye kaunsa option aapke liye sahi hai.",
        "date": "10 Dec 2026",
        "excerpt": "Dono treatments teeth straighten karte hain, lekin tareeka, look aur daily routine alag hota hai. Yahan seedha comparison hai.",
        "body": """
<p><strong>Seedha jawab:</strong> Durg-Bhilai ke patients aksar yeh sawal poochte hain. Clear aligners removable, near-invisible trays hote hain jo mild-to-moderate cases ke liye behtar hain; braces fixed wires hote hain jo har tarah ke &mdash; halke se lekar severe &mdash; crowding aur bite problems ke liye use hote hain.</p>

<h2>Dikhta kitna hai?</h2>
<p>Clear aligners transparent hote hain aur door se aasaani se dikhte nahi; metal braces clearly visible hote hain, jabki ceramic braces inke beech ka option hain.</p>

<h2>Khana-peena aur safai</h2>
<p>Aligners nikaal kar khaya ja sakta hai aur brush karna aasan hota hai. Braces ke saath kuch khaane ki cheezein avoid karni padti hain aur safai ke liye extra dhyan dena padta hai.</p>

<h2>Kis case mein kya sahi hai?</h2>
<ul>
<li><strong>Clear aligners:</strong> mild-to-moderate spacing ya crowding, discipline ke saath trays pehen'ne wale patients ke liye.</li>
<li><strong>Braces:</strong> moderate-to-severe cases, jahan doctor ko zyada precise control chahiye hota hai.</li>
</ul>
<p>Final decision aapke bite aur jaw ke assessment ke baad hi li jaati hai &mdash; ismein X-ray aur photographs dekhe jaate hain.</p>

%(reviewed)s

<h2>Agla kadam</h2>
<p>Apne case ke liye sahi option jaanne ke liye Dentocare Dental Clinic, Junwani, Bhilai mein assessment ke liye appointment book karein.</p>
""",
    },
    {
        "slug": "durg-bhilai-mein-braces-ki-cost-kitni-hoti-hai",
        "title": "Durg-Bhilai Mein Braces ki Cost Kitni Hoti Hai?",
        "meta": "Durg aur Bhilai mein braces ya clear aligners ki cost kis cheez par depend karti hai? Dentocare Dental Clinic se jaaniye.",
        "date": "5 Dec 2026",
        "excerpt": "Braces ki cost fixed nahi hoti &mdash; case ki complexity, material aur treatment ki length par depend karti hai. Yahan poora breakdown hai.",
        "body": """
<p><strong>Seedha jawab:</strong> Durg-Bhilai mein braces ya clear aligners ki cost kisi fixed rate card se nahi, balki aapke case ki complexity, treatment ke type (metal, ceramic ya clear aligners) aur kitne mahine chalega, in sab par depend karti hai. Isiliye koi bhi clinic bina check-up ke sahi number nahi bata sakta.</p>

<h2>Cost kin cheezon par depend karti hai?</h2>
<ul>
<li>Crowding ya bite problem kitni zyada hai</li>
<li>Material: metal braces, ceramic braces ya clear aligners</li>
<li>Treatment kitne mahine (ya saal) chalega</li>
<li>Kitni adjustment/follow-up visits lagengi</li>
<li>Treatment ke baad retainer ki zaroorat</li>
</ul>

<h2>Sasta vs mehenga option &mdash; kya farq hai?</h2>
<p>Metal braces generally sabse affordable hote hain, ceramic thoda mehenga, aur clear aligners sabse zyada premium &mdash; lekin har case ke liye har option sahi nahi hota. Yeh decision aapke bite assessment ke baad hi lena chahiye, sirf price dekh kar nahi.</p>

<h2>Durg ya Bhilai se ho, assessment ek hi jagah</h2>
<p>Durg ya Bhilai, dono shehron ke patients Dentocare Dental Clinic, Junwani mein assessment ke liye aa sakte hain &mdash; clinic Durg station aur Supela se bhi aasaani se pahuncha ja sakta hai.</p>

%(reviewed)s

<h2>Agla kadam</h2>
<p>Apne case ke liye sahi cost estimate jaanne ka sabse accurate tareeka hai ek assessment book karna. Dentocare Dental Clinic, Junwani, Bhilai mein Dr. Shashank Katiyar (MDS Orthodontics) se milein.</p>
""",
    },
    {
        "slug": "root-canal-treatment-ka-kharcha-durg-bhilai",
        "title": "Root Canal Treatment Ka Kharcha Durg-Bhilai Mein Kitna Hota Hai?",
        "meta": "Root canal treatment (RCT) ka kharcha Durg-Bhilai mein kin factors par depend karta hai? Dentocare Dental Clinic se jaaniye.",
        "date": "28 Nov 2026",
        "excerpt": "Root canal ka cost tooth ke canals, re-treatment aur crown jaisi cheezon par depend karta hai. Poori jaankari yahan hai.",
        "body": """
<p><strong>Seedha jawab:</strong> Root canal treatment (RCT) ka kharcha Durg-Bhilai mein tooth ke canals ki sankhya, purane root canal ka re-treatment zaroori hai ya nahi, aur baad mein crown lagwana hai ya nahi &mdash; in factors par depend karta hai.</p>

<h2>RCT ki cost kis par depend karti hai?</h2>
<ul>
<li>Tooth mein kitne canals hain (front teeth mein kam, back teeth/molars mein zyada)</li>
<li>Kya ye first-time treatment hai ya purane RCT ka re-treatment</li>
<li>RCT ke baad crown lagana hai ya nahi</li>
</ul>

<h2>Kya RCT zaroori hai ya tooth nikalwana behtar hai?</h2>
<p>Jab tak tooth ko bachaya ja sakta hai, dentists generally RCT ki salah dete hain &mdash; natural tooth rakhna hamesha behtar hota hai extraction ke comparison mein, jab tak infection bahut zyada na phail gaya ho.</p>

<h2>Durg-Bhilai ke patients ke liye</h2>
<p>Dentocare Dental Clinic, Junwani, Bhilai mein Dr. Lovepreet Katiyar RCT aur uske baad crown dono ek hi jagah handle karti hain &mdash; Durg se aane wale patients ke liye bhi ye clinic aasaan reach mein hai.</p>

%(reviewed)s

<h2>Agla kadam</h2>
<p>Dant mein dard ho raha hai? X-ray aur assessment ke liye Dentocare Dental Clinic mein appointment book karein.</p>
""",
    },
    {
        "slug": "dental-implants-durg-bhilai-guide",
        "title": "Dental Implants Durg-Bhilai Mein: Ek Missing Tooth Ka Permanent Solution",
        "meta": "Durg-Bhilai mein dental implants kaise kaam karte hain aur kaun sa patient iske liye sahi candidate hai? Jaaniye Dentocare se.",
        "date": "20 Nov 2026",
        "excerpt": "Ek missing tooth replace karne ka sabse permanent tareeka hai dental implant. Jaaniye process aur kisko iski zaroorat hoti hai.",
        "body": """
<p><strong>Seedha jawab:</strong> Dental implant ek titanium post hota hai jo jaw bone mein fix kiya jaata hai, aur uske upar crown lagayi jaati hai &mdash; yeh missing tooth ka sabse permanent, fixed solution hai, dentures ke comparison mein.</p>

<h2>Implant kisko lagwana chahiye?</h2>
<ul>
<li>Ek ya zyada missing teeth</li>
<li>Jo patients removable denture nahi chahte</li>
<li>Jin ki jawbone implant support karne layak ho (X-ray/scan se confirm hota hai)</li>
</ul>

<h2>Process mein kitna time lagta hai?</h2>
<p>Implant placement ke baad bone ke saath integrate hone mein kuch hafte se lekar mahine lag sakte hain, uske baad hi final crown lagayi jaati hai. Poora timeline assessment ke baad confirm hota hai.</p>

<h2>Durg-Bhilai mein kahan karayein</h2>
<p>Dentocare Dental Clinic, Junwani, Bhilai mein implant assessment X-ray ke saath hoti hai &mdash; Durg se aane wale patients bhi easily pahunch sakte hain.</p>

%(reviewed)s

<h2>Agla kadam</h2>
<p>Missing tooth ki jagah implant sahi option hai ya nahi, yeh jaanne ke liye assessment book karein.</p>
""",
    },
    {
        "slug": "teeth-whitening-ghar-ya-clinic-durg-bhilai",
        "title": "Teeth Whitening Ghar Par Karein Ya Clinic Mein? Durg-Bhilai Guide",
        "meta": "Home whitening kits aur professional teeth whitening mein kya farq hai? Durg-Bhilai ke Dentocare Dental Clinic se jaaniye.",
        "date": "12 Nov 2026",
        "excerpt": "Over-the-counter whitening kits aur clinic mein hone wali professional whitening mein safety aur result dono alag hote hain.",
        "body": """
<p><strong>Seedha jawab:</strong> Clinic mein hone wali professional teeth whitening, dentist ki supervision mein controlled bleaching gel se hoti hai &mdash; ghar ke kits ke muqable zyada safe aur effective hoti hai, especially jab staining zyada ho.</p>

<h2>Ghar ke kits ki limitation</h2>
<ul>
<li>Concentration controlled nahi hoti, gums irritate ho sakte hain</li>
<li>Result uneven ho sakta hai</li>
<li>Pehle se cavity ya gum problem ho to pata hi nahi chalta</li>
</ul>

<h2>Clinic whitening ka process</h2>
<p>Pehle ek examination hoti hai taaki cavity ya gum issue na ho, phir current shade note ki jaati hai, uske baad controlled gel apply hoti hai. Ek hi visit mein, 45&ndash;60 minute mein ho jaata hai.</p>

<h2>Kya whitening crowns ya veneers par bhi kaam karti hai?</h2>
<p>Nahi &mdash; whitening sirf natural enamel ko lighten karti hai. Agar crown ya filling pehle se lagi hai, wo shade change nahi hoga.</p>

<h2>Durg-Bhilai ke patients ke liye</h2>
<p>Dentocare Dental Clinic, Junwani, Bhilai mein ek hi visit mein professional whitening available hai, Durg se aane wale patients ke liye bhi convenient.</p>

%(reviewed)s

<h2>Agla kadam</h2>
<p>Brighter smile chahiye? Teeth whitening consultation ke liye Dentocare Dental Clinic mein appointment book karein.</p>
""",
    },
    {
        "slug": "bachchon-ka-pehla-dental-checkup-durg-bhilai",
        "title": "Bachchon Ka Pehla Dental Check-up: Durg-Bhilai Parents Ke Liye Guide",
        "meta": "Bachche ka pehla dental check-up kab aur kyun zaroori hai? Durg-Bhilai ke parents ke liye Dentocare Dental Clinic ki guide.",
        "date": "5 Nov 2026",
        "excerpt": "Pehla tooth aane ke baad hi dental visit shuru karna chahiye &mdash; yahan hai Durg-Bhilai parents ke liye ek simple guide.",
        "body": """
<p><strong>Seedha jawab:</strong> Bachche ka pehla dental check-up pehla tooth aane ke baad ya 1 saal ki umar tak karwana chahiye, phir har 6 mahine mein routine check-up karte rahein.</p>

<h2>Itni jaldi check-up kyun?</h2>
<ul>
<li>Cavity jaldi pakad mein aati hai, bada treatment avoid hota hai</li>
<li>Bachcha dentist aur clinic se dhire-dhire comfortable ho jaata hai</li>
<li>Thumb-sucking ya teeth-grinding jaisi habits time par note ho jaati hain</li>
</ul>

<h2>Milk teeth ki cavity ignore kyun nahi karni chahiye</h2>
<p>Kayi parents sochte hain ki milk teeth to waise bhi gir jaayenge, to cavity ignore kar dete hain. Lekin untreated cavity dard, infection aur neeche aa rahe permanent tooth ko bhi affect kar sakti hai.</p>

<h2>Durg-Bhilai ke bachchon ke liye kid-friendly clinic</h2>
<p>Dentocare Dental Clinic, Junwani, Bhilai ek calm, kid-friendly environment mein kaam karta hai, taaki bachcha dentist visit se dare nahi &mdash; Durg ke parents ke liye bhi yahan aana aasaan hai.</p>

%(reviewed)s

<h2>Agla kadam</h2>
<p>Apne bachche ka pehla ya routine dental check-up book karne ke liye Dentocare Dental Clinic se sampark karein.</p>
""",
    },
    {
        "slug": "masudo-se-khoon-aana-gum-disease-durg-bhilai",
        "title": "Masudo Se Khoon Aana? Gum Disease Ke Lakshan Aur Ilaj (Durg-Bhilai)",
        "meta": "Brush karte waqt masudo se khoon aana gum disease ka lakshan ho sakta hai. Durg-Bhilai ke Dentocare Dental Clinic se ilaj jaaniye.",
        "date": "28 Oct 2026",
        "excerpt": "Bleeding gums ko normal mat samjhiye &mdash; ye gingivitis ya periodontitis ka early sign ho sakta hai.",
        "body": """
<p><strong>Seedha jawab:</strong> Brush karte waqt masudo se khoon aana aksar gingivitis (gum disease ka early stage) ka sign hota hai, jo professional deep cleaning se theek kiya ja sakta hai, agar time par treat ho jaaye.</p>

<h2>Gum disease ke common lakshan</h2>
<ul>
<li>Brush karte waqt khoon aana</li>
<li>Masude sooje hue ya lal dikhna</li>
<li>Masude peeche hatna, teeth lambe dikhna</li>
<li>Baar-baar bad breath</li>
</ul>

<h2>Ilaj kya hota hai?</h2>
<p>Pehle gum pockets aur bone support check kiya jaata hai (X-ray ke saath), phir deep cleaning (scaling &amp; root planing) hoti hai jisse gumline ke neeche ka plaque aur tartar nikala jaata hai. Zyada advanced cases mein extra visits lag sakti hain.</p>

<h2>Kya ye pura theek ho sakta hai?</h2>
<p>Early stage (gingivitis) generally pura reverse ho jaata hai proper cleaning aur home care se. Advanced gum disease (periodontitis) ko control kiya ja sakta hai, lekin kuch bone loss permanent ho sakta hai.</p>

<h2>Durg-Bhilai ke patients ke liye</h2>
<p>Dentocare Dental Clinic, Junwani, Bhilai mein gum assessment aur deep cleaning dono available hain.</p>

%(reviewed)s

<h2>Agla kadam</h2>
<p>Masudo se khoon aana ignore mat kijiye &mdash; assessment ke liye Dentocare Dental Clinic mein appointment book karein.</p>
""",
    },
    {
        "slug": "dentures-vs-dental-implants-durg-bhilai",
        "title": "Dentures vs Dental Implants: Durg-Bhilai Patients Ke Liye Kaunsa Behtar?",
        "meta": "Missing teeth replace karne ke liye dentures aur dental implants mein se kya chunein? Durg-Bhilai ke Dentocare Dental Clinic se jaaniye.",
        "date": "20 Oct 2026",
        "excerpt": "Dono options missing teeth replace karte hain, lekin fixed vs removable, cost aur maintenance mein farq hota hai.",
        "body": """
<p><strong>Seedha jawab:</strong> Dental implant ek fixed, permanent solution hai jo jawbone mein lagaya jaata hai; denture ek removable appliance hai jo kam invasive aur generally zyada affordable hota hai. Sahi choice aapki jawbone condition aur budget par depend karti hai.</p>

<h2>Dentures kab sahi option hain?</h2>
<ul>
<li>Multiple ya sabhi teeth missing hon ek arch mein</li>
<li>Implant surgery suitable na ho</li>
<li>Affordable, removable option chahiye</li>
</ul>

<h2>Implants kab sahi option hain?</h2>
<ul>
<li>Ek ya thode teeth missing hon</li>
<li>Jawbone implant support karne layak ho</li>
<li>Fixed, non-removable solution chahiye</li>
</ul>

<h2>Durg-Bhilai mein assessment</h2>
<p>Dentocare Dental Clinic, Junwani, Bhilai mein dono options available hain &mdash; X-ray assessment ke baad hi sahi recommendation di jaati hai.</p>

%(reviewed)s

<h2>Agla kadam</h2>
<p>Apne liye sahi option jaanne ke liye Dentocare Dental Clinic mein consultation book karein.</p>
""",
    },
    {
        "slug": "wisdom-tooth-dard-durg-bhilai-kab-nikalwayein",
        "title": "Wisdom Tooth Dard De Raha Hai? Durg-Bhilai Mein Kab Nikalwana Chahiye",
        "meta": "Wisdom tooth pain, impaction aur infection ke signs kya hote hain? Durg-Bhilai ke Dentocare Dental Clinic se jaaniye kab extraction zaroori hai.",
        "date": "12 Oct 2026",
        "excerpt": "Har wisdom tooth nikalwane ki zaroorat nahi hoti, lekin kuch signs ko ignore nahi karna chahiye.",
        "body": """
<p><strong>Seedha jawab:</strong> Agar wisdom tooth ki wajah se dard, sujan ya baar-baar infection ho raha hai, ya X-ray mein wo impacted (stuck) dikh raha hai, to extraction ki salah di jaati hai.</p>

<h2>Kab extraction zaroori ho jaata hai?</h2>
<ul>
<li>Jaw ke peeche dard ya sujan</li>
<li>X-ray mein impacted wisdom tooth dikhna</li>
<li>Baar-baar infection partially erupted tooth ke around</li>
<li>Wisdom teeth ki wajah se doosre teeth mein crowding</li>
</ul>

<h2>Procedure kaisa hota hai?</h2>
<p>Pehle X-ray se tooth ki position confirm hoti hai, phir local anaesthesia ke under extraction hoti hai &mdash; impacted tooth ke liye thoda surgical approach lag sakta hai. Zyadatar cases single visit mein 20&ndash;45 minute mein complete ho jaate hain.</p>

<h2>Durg-Bhilai ke patients ke liye</h2>
<p>Dentocare Dental Clinic, Junwani, Bhilai mein wisdom tooth assessment aur extraction dono available hain.</p>

%(reviewed)s

<h2>Agla kadam</h2>
<p>Jaw ke peeche dard ho raha hai? X-ray assessment ke liye Dentocare Dental Clinic mein appointment book karein.</p>
""",
    },
    {
        "slug": "smile-makeover-cosmetic-dentistry-durg-bhilai",
        "title": "Smile Makeover Kya Hota Hai? Durg-Bhilai Cosmetic Dentistry Guide",
        "meta": "Smile makeover mein whitening, shaping aur crowns combine kiye jaate hain. Durg-Bhilai ke Dentocare Dental Clinic se poori guide jaaniye.",
        "date": "5 Oct 2026",
        "excerpt": "Chipped, discoloured ya uneven teeth ke liye smile makeover ek combined solution hota hai &mdash; yahan hai step-by-step guide.",
        "body": """
<p><strong>Seedha jawab:</strong> Smile makeover ka matlab hai whitening, reshaping (bonding) aur crowns jaise treatments ko combine karke aapki smile ki overall appearance improve karna &mdash; ek single treatment nahi, balki plan hota hai.</p>

<h2>Kisko smile makeover ki zaroorat ho sakti hai?</h2>
<ul>
<li>Chipped, worn ya uneven front teeth</li>
<li>Discoloured teeth jo whitening se bhi improve nahi hue</li>
<li>Minor gaps ya unevenness jahan braces nahi chahiye</li>
<li>Koi event ya confidence ke liye pura smile refresh chahiye</li>
</ul>

<h2>Process kaisa hota hai?</h2>
<p>Pehle photos aur discussion hoti hai ki kya improve karna hai, phir whitening, bonding ya crowns ka combination propose kiya jaata hai. Treatment sequence mein hota hai, aur result final review ke baad confirm hota hai.</p>

<h2>Durg-Bhilai mein smile makeover kahan karayein</h2>
<p>Dentocare Dental Clinic, Junwani, Bhilai mein Dr. Lovepreet Katiyar cosmetic dentistry aur smile design dono handle karti hain.</p>

%(reviewed)s

<h2>Agla kadam</h2>
<p>Apni smile ke liye kya improve ho sakta hai, jaanne ke liye Dentocare Dental Clinic mein consultation book karein.</p>
""",
    },
    {
        "slug": "dental-emergency-durg-bhilai-kya-karein",
        "title": "Dental Emergency Durg-Bhilai Mein Ho Jaaye To Turant Kya Karein?",
        "meta": "Tooth bahar aa jaaye, bahut zyada dard ho ya chot lage &mdash; Durg-Bhilai mein dental emergency ke time kya karein, Dentocare Dental Clinic se jaaniye.",
        "date": "28 Sep 2026",
        "excerpt": "Dental emergency mein kuch minute ka sahi action tooth bachane mein madad kar sakta hai.",
        "body": """
<p><strong>Seedha jawab:</strong> Dental emergency jaise tooth bahar aana, bahut zyada dard ya chot lagna &mdash; in sabme sabse pehla kadam hai clinic ko turant call ya WhatsApp karna, taaki jaldi se jaldi dekha ja sake.</p>

<h2>Common dental emergencies</h2>
<ul>
<li>Tooth accident mein bahar aa jaana</li>
<li>Bahut zyada ya achanak dard</li>
<li>Tooth tootna ya crack hona</li>
<li>Masudo se zyada bleeding ya swelling jo kam nahi ho raha</li>
</ul>

<h2>Clinic pahunchne se pehle kya karein</h2>
<ul>
<li>Agar tooth bahar aa gaya hai, use doodh ya saline mein rakhein, sookhne na dein</li>
<li>Swelling par bahar se thanda cold compress lagayein</li>
<li>Bina doctor se poochhe koi painkiller khud se decide na karein</li>
</ul>

<h2>Durg-Bhilai mein turant sampark</h2>
<p>Dentocare Dental Clinic, Junwani, Bhilai ko emergency ke time seedha call ya WhatsApp karein &mdash; jitni jaldi dekha jaaye, tooth bachne ke chances utne hi zyada hote hain.</p>

%(reviewed)s

<h2>Agla kadam</h2>
<p>Dental emergency ho to turant Dentocare Dental Clinic ko call ya WhatsApp karein.</p>
""",
    },
]

FAQS_GENERAL = [
    ("Clear aligners aur braces mein kya farq hai?",
     "Clear aligners removable, transparent trays hote hain jo mild-to-moderate cases ke liye suitable hain. Braces fixed wires hote hain jo halke se lekar severe crowding aur bite problems tak treat kar sakte hain. Sahi option aapke bite assessment ke baad decide hota hai."),
    ("Braces ka treatment kitne mahine chalta hai?",
     "Zyadatar cases mein 1 se 2.5 saal, case ki complexity par depend karta hai. Clear aligners kabhi-kabhi kam samay mein bhi complete ho sakte hain, agar movement halka ho."),
    ("Bachchon ka pehla dental check-up kab karana chahiye?",
     "Pehla tooth aane ke baad ya 1 saal ki umar tak, aur uske baad har 6 mahine mein routine check-up karwana sahi mana jaata hai."),
    ("Kya Dentocare mein bina appointment ke dikha sakte hain?",
     "Hum appointment lene ki salaah dete hain taaki aapko wait na karna pade, lekin emergency ke liye call ya WhatsApp par sampark karke hum aapko jald se jald slot dene ki koshish karte hain."),
    ("Kya OPD wale shehron mein follow-up ho sakta hai?",
     "Haan, orthodontic follow-up (jaise aligner scan ya braces adjustment) aksar OPD visit ke dauran ho sakta hai; kuch cases mein Bhilai clinic aana zaroori hota hai. Apni OPD city ke anusaar schedule clinic se confirm karein."),
    ("Root canal treatment mein dard hota hai kya?",
     "RCT local anaesthesia ke under ki jaati hai, isliye procedure ke dauran dard nahi hota. Baad mein 1-2 din halka discomfort ho sakta hai jo normal hai."),
]
