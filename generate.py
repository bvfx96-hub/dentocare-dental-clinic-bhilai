# -*- coding: utf-8 -*-
import os
from build import *
from data import DOCTORS, BRACES_HUB, BRACES_SUBPAGES, SERVICES, BLOG_POSTS, FAQS_GENERAL

SERVICE_GRAPHICS = {
    "root-canal-treatment-bhilai": "service-root-canal-treatment.webp",
    "dental-implants-bhilai": "service-dental-implants.webp",
    "teeth-cleaning-scaling-bhilai": "service-teeth-cleaning-scaling.webp",
    "kids-dentist-bhilai": "service-kids-dentistry.webp",
    "crowns-bridges-bhilai": "service-crowns-bridges.webp",
    "tooth-coloured-fillings-bhilai": "service-tooth-coloured-fillings.webp",
    "dentures-bhilai": "service-dentures.webp",
    "wisdom-tooth-removal-bhilai": "service-wisdom-tooth-removal.webp",
    "tooth-whitening-bhilai": "service-tooth-whitening.webp",
    "gum-disease-treatment-bhilai": "service-gum-disease-treatment.webp",
    "cosmetic-dentistry-bhilai": "service-cosmetic-dentistry.webp",
    "maxillofacial-prosthesis-bhilai": "service-maxillofacial-prosthesis.webp",
    "dental-checkup-bhilai": "service-dental-checkup.webp",
}

# ============================================================ HOMEPAGE =====
def gen_home():
    rp = ""  # root prefix depth 0

    hero = """
<section class="dc-slider" aria-label="Dentocare highlights" id="heroCarousel">
  <div class="dc-slide s1 active">
    <img class="bg" src="images/banner-clinic-blur.webp" alt="">
    <div class="shade"></div><div class="glow"></div>
    <img class="doctors" src="images/banner-doctors.webp" alt="Dr. Shashank Katiyar and Dr. Lovepreet Katiyar, Dentocare Dental Clinic, Junwani, Bhilai">
    <div class="content">
      <span class="tag">WELCOME TO DENTOCARE</span>
      <h1 class="title">Healthy Smiles,<br><span>Gentle Care</span></h1>
      <p class="sub hi">भिलाई में पूरे परिवार के लिए भरोसेमंद डेंटल क्लिनिक</p>
      <p class="small">Dr. Shashank Katiyar (MDS, Orthodontist)<br>Dr. Lovepreet Katiyar (BDS, Cosmetic Dental Surgeon)</p>
      <div class="btns"><a class="btn btn-pink" href="%(rp)sbook-appointment/">Book Appointment &rarr;</a><a class="btn btn-outline" href="tel:%(tel)s"><i class="fa-solid fa-phone"></i> %(phone)s</a></div>
    </div>
  </div>

  <div class="dc-slide s2">
    <img class="bg" src="images/banner-braces.webp" alt="Clear aligners for straight teeth" loading="lazy">
    <div class="shade"></div>
    <div class="content">
      <span class="tag">OUR SPECIALITY</span>
      <h2 class="title">Braces &amp;<br><span>Clear Aligners</span></h2>
      <p class="sub hi">टेढ़े दाँत अब सीधे &ndash; MDS Orthodontist के साथ</p>
      <div class="chips"><span class="chip">Metal Braces</span><span class="chip">Ceramic Braces</span><span class="chip">Invisible Aligners</span></div>
      <div class="btns"><a class="btn btn-pink" href="%(rp)sbraces-aligners-bhilai/">Book Appointment &rarr;</a><a class="btn btn-outline" href="tel:%(tel)s"><i class="fa-solid fa-phone"></i> %(phone)s</a></div>
    </div>
  </div>

  <div class="dc-slide s3">
    <img class="bg" src="images/banner-family.webp" alt="Dental care for all ages" loading="lazy">
    <div class="shade"></div>
    <div class="content right">
      <span class="tag">FOR EVERY AGE</span>
      <h2 class="title">Complete Care<br>for <span>Every Smile</span></h2>
      <p class="sub hi">बच्चे, जवान या बुज़ुर्ग &ndash; सबके लिए एक ही जगह</p>
      <div class="chips"><span class="chip">Check-up &amp; Cleaning</span><span class="chip">Root Canal</span><span class="chip">Implants</span><span class="chip">Kids Care</span></div>
      <div class="btns"><a class="btn btn-pink" href="%(rp)sbook-appointment/">Book Appointment &rarr;</a><a class="btn btn-outline" href="tel:%(tel)s"><i class="fa-solid fa-phone"></i> %(phone)s</a></div>
    </div>
  </div>

  <div class="dc-slide s4">
    <img class="bg" src="images/clinic-room-wide.webp" alt="Dentocare clinic treatment room, Junwani Bhilai" loading="lazy">
    <div class="shade"></div>
    <div class="content">
      <span class="tag">OUR CLINIC</span>
      <h2 class="title">Modern Clinic in<br>Junwani, Bhilai</h2>
      <p class="sub hi">साफ़-सुथरा माहौल &middot; डिजिटल X-ray &middot; आधुनिक उपकरण</p>
    </div>
    <div class="timing">
      <p class="lbl">CLINIC TIMINGS</p><p>10 AM &ndash; 1 PM</p><p>5 PM &ndash; 8:30 PM</p>
      <a class="btn" href="tel:%(tel)s"><i class="fa-solid fa-phone"></i> %(phone)s</a>
    </div>
  </div>

  <div class="dc-slide s5">
    <img class="bg" src="images/banner-implant.webp" alt="Dental implant next to natural tooth" loading="lazy">
    <div class="content">
      <span class="tag">IMPLANTS &middot; ROOT CANAL</span>
      <h2 class="title">Save Your Tooth,<br><span>Restore Your Smile</span></h2>
      <p class="sub hi">आरामदायक रूट कैनाल और मज़बूत डेंटल इम्प्लांट</p>
      <div class="chips"><span class="chip">Local Anaesthesia</span><span class="chip">Digital X-ray</span><span class="chip">Crowns &amp; Bridges</span></div>
      <div class="btns"><a class="btn btn-pink" href="%(rp)sbook-appointment/">Book Appointment &rarr;</a><a class="btn btn-outline" href="tel:%(tel)s"><i class="fa-solid fa-phone"></i> %(phone)s</a></div>
    </div>
  </div>

  <button class="dc-arrow dc-prev" aria-label="Previous slide">&lsaquo;</button>
  <button class="dc-arrow dc-next" aria-label="Next slide">&rsaquo;</button>
  <div class="dc-dots"></div>
</section>

<section class="trust-strip">
  <div class="wrap trust-grid">
    <div class="trust-item"><i class="fa-solid fa-user-doctor"></i> MDS Orthodontist</div>
    <div class="trust-item"><i class="fa-solid fa-x-ray"></i> Digital X-Ray</div>
    <div class="trust-item"><i class="fa-solid fa-shield-heart"></i> Sterilised Instruments</div>
    <div class="trust-item"><i class="fa-solid fa-child-reaching"></i> Kids-friendly</div>
    <div class="trust-item"><i class="fa-solid fa-location-dot"></i> Junwani, Bhilai</div>
  </div>
</section>""" % {"tel": PHONE_TEL, "phone": PHONE_DISPLAY, "wa": PHONE_WA, "rp": rp}

    braces_graphics_home = {
        "clear-aligners-bhilai": "braces-clear-aligners.webp",
        "metal-braces-bhilai": "braces-metal-braces.webp",
        "ceramic-braces-bhilai": "braces-ceramic-braces.webp",
    }
    braces_cards = ""
    for sp in BRACES_SUBPAGES:
        braces_cards += """<div class="card card-with-photo">
  <img src="images/%s" alt="%s at Dentocare Dental Clinic, Junwani, Bhilai" width="700" height="525" loading="lazy">
  <h3>%s</h3>
  <p>%s</p>
  <a class="card-link" href="braces-aligners-bhilai/%s/">Learn more <i class="fa-solid fa-arrow-right"></i></a>
</div>""" % (braces_graphics_home[sp["slug"]], sp["name"], sp["name"], sp["answer"][:110] + "&hellip;", sp["slug"])

    speciality = """
<section class="bg-alt">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow"><i class="fa-solid fa-award"></i> Our Speciality</span>
      <h2>Braces &amp; Clear Aligners by an MDS Orthodontist</h2>
      <p>Invisible aligners, metal braces and ceramic braces &mdash; planned and monitored by Dr. Shashank Katiyar, MDS in Orthodontics.</p>
    </div>
    <div class="grid grid-3">%s</div>
    <div class="text-center" style="margin-top:28px;">
      <a class="btn btn-primary" href="braces-aligners-bhilai/">See All Braces &amp; Aligner Options</a>
    </div>
  </div>
</section>""" % braces_cards

    service_cards = ""
    for s in SERVICES:
        graphic = SERVICE_GRAPHICS.get(s["slug"])
        thumb = ('<img src="images/%s" alt="%s at Dentocare Dental Clinic, Junwani, Bhilai" loading="lazy">' % (graphic, s["name"])) if graphic else '<div class="icon"><i class="fa-solid %s"></i></div>' % s["icon"]
        service_cards += """<div class="card service-card card-with-photo">
  %s
  <h3>%s</h3>
  <p>%s</p>
  <a class="card-link" href="services/%s/">View details <i class="fa-solid fa-arrow-right"></i></a>
</div>""" % (thumb, s["name"], s["short"], s["slug"])

    services_sec = """
<section>
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow"><i class="fa-solid fa-tooth"></i> Services</span>
      <h2>Dental Treatments at Dentocare, Bhilai</h2>
      <p>Complete family dentistry under one roof, from routine check-ups to implants and kids&rsquo; care.</p>
    </div>
    <div class="grid grid-4">%s</div>
  </div>
</section>""" % service_cards

    doctor_cards = ""
    for d in DOCTORS:
        focus_html = "".join("<li><i class=\"fa-solid fa-check\"></i> %s</li>" % f for f in d["focus"])
        doctor_cards += """<div class="doctor-card">
  <div class="doctor-photo"><img src="images/%s" alt="%s, %s, Dentocare Dental Clinic, Junwani, Bhilai" loading="lazy"></div>
  <div class="doctor-body">
    <h3>%s</h3>
    <div class="doctor-role">%s &middot; %s</div>
    <ul class="doctor-facts">%s</ul>
    <a class="card-link" href="about/%s/">Full profile <i class="fa-solid fa-arrow-right"></i></a>
  </div>
</div>""" % (d["photo"], d["name"], d["qualification"], d["name"], d["qualification"], d["role"], focus_html, d["slug"])

    about_teaser_sec = """
<section>
  <div class="wrap two-col">
    <div>
      <span class="eyebrow"><i class="fa-solid fa-book-open"></i> About Us</span>
      <h2>A Family Dental Practice for Bhilai, Durg &amp; Chhattisgarh</h2>
      <p>Dentocare Dental Clinic was founded in Junwani, Bhilai by Dr. Shashank Katiyar (BDS, MDS Orthodontics &amp; Dentofacial Orthopaedics, 12+ yrs, reg. no. CGDC/17/PG/265) and Dr. Lovepreet Katiyar (BDS, Cosmetic Dental Surgeon, 9+ yrs, reg. no. CGDC/G/17/2556) &mdash; both registered with the Chhattisgarh Dental Council.</p>
      <p>Beyond Bhilai and Durg, Dr. Shashank also runs orthodontic OPD consultations across several Chhattisgarh towns, so specialist braces and aligner care is never too far away.</p>
      <a class="btn btn-outline" href="about/"><i class="fa-solid fa-arrow-right"></i> Read Our Full Story</a>
    </div>
    <div class="hero-media">
      <img src="images/clinic-exterior.webp" alt="Dentocare Dental Clinic, Junwani, Bhilai" width="700" height="480" loading="lazy">
    </div>
  </div>
</section>"""

    doctors_sec = """
<section class="bg-alt">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow"><i class="fa-regular fa-hospital"></i> Our Team</span>
      <h2>Meet Your Dentists</h2>
    </div>
    <div class="grid grid-2">%s</div>
  </div>
</section>""" % doctor_cards

    clinic_sec = """
<section>
  <div class="wrap two-col">
    <div>
      <span class="eyebrow"><i class="fa-regular fa-building"></i> Our Clinic</span>
      <h2>Our Clinic in Junwani, Bhilai</h2>
      <p>Dentocare Dental Clinic is equipped with digital X-ray and sterilised instruments, in a calm, kid-friendly setting at A16, Chouhan Town, Junwani.</p>
      <ul>
        <li>Digital X-ray for faster, lower-radiation diagnosis</li>
        <li>Sterilised instruments and a hygienic treatment area</li>
        <li>A calm, kid-friendly environment for young patients</li>
        <li>Easy to reach in Junwani, with parking nearby</li>
      </ul>
      <a class="btn btn-outline" href="contact/"><i class="fa-solid fa-location-dot"></i> Get Directions</a>
    </div>
    <div class="hero-media">
      <img src="images/clinic-operatory.webp" alt="Dentocare Dental Clinic treatment room, Junwani, Bhilai" width="700" height="480" loading="lazy">
    </div>
  </div>
</section>"""

    gallery_sec = """
<section class="bg-alt">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow"><i class="fa-regular fa-images"></i> A Look Inside</span>
      <h2>Our Clinic &amp; Team</h2>
    </div>
    <div class="grid grid-4">
      <img src="images/clinic-team-candid.webp" alt="Dr. Shashank Katiyar and Dr. Lovepreet Katiyar, Dentocare Dental Clinic, Junwani, Bhilai" style="border-radius:var(--radius-lg);box-shadow:var(--shadow-md);width:100%;height:100%;object-fit:cover;aspect-ratio:4/3;" loading="lazy">
      <img src="images/clinic-room-wide.webp" alt="Treatment room at Dentocare Dental Clinic, Junwani, Bhilai" style="border-radius:var(--radius-lg);box-shadow:var(--shadow-md);width:100%;height:100%;object-fit:cover;aspect-ratio:4/3;" loading="lazy">
      <img src="images/clinic-prep-room.webp" alt="Clinical workspace and equipment at Dentocare Dental Clinic, Junwani, Bhilai" style="border-radius:var(--radius-lg);box-shadow:var(--shadow-md);width:100%;height:100%;object-fit:cover;aspect-ratio:4/3;" loading="lazy">
      <img src="images/clinic-doctors-desk.webp" alt="Dr. Shashank Katiyar at his consultation desk, Dentocare Dental Clinic, Junwani, Bhilai" style="border-radius:var(--radius-lg);box-shadow:var(--shadow-md);width:100%;height:100%;object-fit:cover;aspect-ratio:4/3;" loading="lazy">
    </div>
  </div>
</section>"""

    smile_sec = """
<section class="bg-alt">
  <div class="wrap two-col">
    <div class="text-center">
      <img src="images/smile-gallery-coming-soon.webp" alt="Smile gallery coming soon, Dentocare Dental Clinic" style="max-width:320px;width:100%;height:auto;border-radius:var(--radius-lg);box-shadow:var(--shadow-md);" loading="lazy">
    </div>
    <div>
      <span class="eyebrow"><i class="fa-regular fa-face-smile"></i> Smile Results</span>
      <h2>Patient Smile Journeys</h2>
      <p>Before/after photos are published only with the patient&rsquo;s written consent. Our gallery is being built up as consent forms are collected.</p>
      <div class="hero-cta-row">
        <a class="btn btn-primary" href="smile-gallery/">View Smile Gallery</a>
        <a class="btn btn-outline" href="https://www.instagram.com/p/DhXNs-4Bw5Q/" target="_blank" rel="noopener"><i class="fa-brands fa-instagram"></i> Watch on Instagram</a>
      </div>
    </div>
  </div>
</section>"""

    opd_rows = ""
    for name, slug in OPD_CITIES:
        opd_rows += '<a href="opd/%s/" class="btn btn-outline btn-sm">%s</a>\n' % (slug, name)
    opd_sec = """
<section>
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow"><i class="fa-solid fa-route"></i> Orthodontic OPD</span>
      <h2>Orthodontic OPD Across Chhattisgarh</h2>
      <p>Dr. Shashank Katiyar holds orthodontic OPD consultations in several towns, so braces and aligner patients outside Bhilai&ndash;Durg can get follow-up closer to home.</p>
    </div>
    <div style="display:flex;gap:10px;flex-wrap:wrap;justify-content:center;">%s</div>
    <div class="text-center" style="margin-top:20px;">
      <a class="btn btn-primary" href="opd/">See OPD Schedule</a>
    </div>
  </div>
</section>""" % opd_rows

    reviews_sec = """
<section class="bg-alt">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow"><i class="fa-solid fa-star"></i> Reviews</span>
      <h2>What Our Patients Say</h2>
      <p>Read verified patient reviews on our Google Business Profile.</p>
    </div>
    <div class="text-center">
      <a class="btn btn-primary" href="reviews/">Read Google Reviews</a>
    </div>
  </div>
</section>"""

    faq_html_block, faq_schema = faq_block(FAQS_GENERAL[:5])

    contact_sec = """
<section>
  <div class="wrap contact-grid">
    <div>
      <span class="eyebrow"><i class="fa-solid fa-location-dot"></i> Visit Us</span>
      <h2>Visit Dentocare Dental Clinic</h2>
      <ul class="info-list">
        <li><span class="icon"><i class="fa-solid fa-location-dot"></i></span><div><strong>Address</strong><br>%(addr)s</div></li>
        <li><span class="icon"><i class="fa-regular fa-clock"></i></span><div><strong>Timings</strong><br>Mon&ndash;Sat: 10:00 AM&ndash;1:00 PM &amp; 5:00 PM&ndash;8:30 PM<br><span class="footer-note">Sunday hours: please call to confirm</span></div></li>
        <li><span class="icon"><i class="fa-solid fa-phone"></i></span><div><strong>Call or WhatsApp</strong><br><a href="tel:%(tel)s">%(phone)s</a></div></li>
      </ul>
      <a class="btn btn-outline" href="%(maps)s" target="_blank" rel="noopener"><i class="fa-solid fa-map"></i> Open in Google Maps</a>
    </div>
    <div class="form-card">
      <h3>Quick Appointment Request</h3>
      <p style="font-size:.88rem;">Fill this in and we&rsquo;ll open WhatsApp with your details pre-filled to send us directly.</p>
      <form data-wa-form data-wa-phone="%(wa)s" data-wa-intro="Hello Dentocare, I would like to book an appointment.">
        <div class="field"><label for="hname">Name</label><input id="hname" type="text" data-wa-field="Name" required></div>
        <div class="field"><label for="hphone">Phone Number</label><input id="hphone" type="tel" data-wa-field="Phone" required></div>
        <div class="field"><label for="hservice">Treatment Needed</label>
          <select id="hservice" data-wa-field="Treatment">
            <option>Braces / Clear Aligners</option>
            <option>General Check-up</option>
            <option>Root Canal</option>
            <option>Dental Implants</option>
            <option>Kids Dentistry</option>
            <option>Other</option>
          </select>
        </div>
        <div class="field"><label for="hdate">Preferred Date</label><input id="hdate" type="date" data-wa-field="Preferred date"></div>
        <div class="consent-row">
          <input type="checkbox" id="hconsent" data-consent required>
          <label for="hconsent">I agree that Dentocare can use my name, phone number and the details above to contact me about this appointment. Read our <a href="privacy-policy/">Privacy Notice</a>.</label>
        </div>
        <button type="submit" class="btn btn-primary btn-block"><i class="fa-brands fa-whatsapp"></i> Send via WhatsApp</button>
      </form>
      <div class="form-success">
        <p><i class="fa-solid fa-circle-check" style="color:var(--teal-600);"></i> Almost done &mdash; tap below to send your details on WhatsApp.</p>
        <a class="btn btn-whatsapp" data-wa-link href="#" target="_blank" rel="noopener">Open WhatsApp</a>
      </div>
    </div>
  </div>
</section>""" % {"addr": ADDRESS_LINE, "tel": PHONE_TEL, "phone": PHONE_DISPLAY, "wa": PHONE_WA, "maps": maps_link(CLINIC_NAME + " Junwani Bhilai")}

    body = hero + speciality + services_sec + about_teaser_sec + doctors_sec + clinic_sec + gallery_sec + smile_sec + opd_sec + reviews_sec + faq_html_block + contact_sec

    schema_objs = [
        {
            "@context": "https://schema.org",
            "@type": ["Dentist", "MedicalClinic"],
            "name": CLINIC_NAME,
            "url": "https://%s/" % SITE,
            "logo": "https://%s/images/logo.webp" % SITE,
            "image": "https://%s/images/hero-team.webp" % SITE,
            "telephone": PHONE_TEL,
            "email": EMAIL,
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "A16, Chouhan Town, Junwani",
                "addressLocality": "Bhilai",
                "addressRegion": "Chhattisgarh",
                "postalCode": "490020",
                "addressCountry": "IN",
            },
            "openingHoursSpecification": [
                {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"], "opens": "10:00", "closes": "13:00"},
                {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"], "opens": "17:00", "closes": "20:30"},
            ],
            "medicalSpecialty": ["Orthodontics", "Dentistry"],
            "areaServed": ["Bhilai", "Durg", "Rajnandgaon", "Balod", "Bemetara", "Khairagarh", "Chhuikhadan", "Dhamdha", "Janjgir-Champa", "Jagdalpur"],
            "sameAs": [SOCIAL["instagram"], SOCIAL["facebook"], SOCIAL["youtube"]],
            "employee": [{
                "@type": "Physician", "name": d["name"], "medicalSpecialty": d["role"],
                "hasCredential": {
                    "@type": "EducationalOccupationalCredential",
                    "credentialCategory": d["qualification"],
                    "recognizedBy": {"@type": "Organization", "name": "Chhattisgarh Dental Council"},
                    "identifier": d["reg_no"],
                },
            } for d in DOCTORS],
        },
        faq_schema,
    ]

    html = base_page(
        0,
        "Dentocare Dental Clinic Bhilai | Braces & Aligners Specialist",
        "Dentist in Junwani, Bhilai. Braces, clear aligners, root canal, implants & kids dental care by Dr. Shashank Katiyar (MDS) and Dr. Lovepreet Katiyar. Call 70008 75600.",
        None,
        body,
        schema_objs=schema_objs,
        search_meta="Homepage of Dentocare Dental Clinic in Junwani, Bhilai: a family dental clinic site with a hero banner, trust badges, a braces & clear aligners speciality section, 11 service cards, two doctor profiles, an orthodontic OPD city list, a reviews link, an FAQ accordion, and a WhatsApp-prefilled appointment form.",
    )
    write_page("", html)

gen_home()
print("Homepage generated")

# ===================================================== BRACES HUB & SUBS ===
def service_like_body(rp, h1, answer, who, steps_list, duration, cost_factors, faqs, extra_before_faq="", crumb=None, graphic=None, caption=None):
    who_html = "".join("<li>%s</li>" % w for w in who)
    cost_html = "".join("<li>%s</li>" % c for c in cost_factors)
    crumb_html = breadcrumb_html(crumb, rp) if crumb else ""
    faq_html_block, faq_schema = faq_block(faqs, heading="FAQs")
    if graphic:
        hero_section = """
<section class="service-hero">
  <div class="wrap service-hero-grid">
    <div class="service-hero-text">
      %(crumb)s
      <h1>%(h1)s</h1>
      <p class="service-hero-caption">%(caption)s</p>
    </div>
    <div class="service-hero-media">
      <img src="%(rp)simages/%(graphic)s" alt="%(h1)s &mdash; Dentocare Dental Clinic, Junwani, Bhilai" width="900" height="675" loading="eager">
    </div>
  </div>
</section>""" % {"crumb": crumb_html, "h1": h1, "caption": caption or "", "rp": rp, "graphic": graphic}
    else:
        hero_section = """
<section class="page-hero">
  <div class="wrap">
    %(crumb)s
    <h1>%(h1)s</h1>
  </div>
</section>""" % {"crumb": crumb_html, "h1": h1}
    body = """
%(hero_section)s
<section class="bg-alt">
  <div class="wrap">
    <div class="two-col">
      <div>
        <h2>What is this treatment?</h2>
        <p>%(answer)s</p>
        <h2>Who needs it?</h2>
        <ul>%(who)s</ul>
      </div>
      <div class="facts-box">
        <dl>
          <dt>Typical duration</dt><dd>%(duration)s</dd>
          <dt>Where</dt><dd>Dentocare Dental Clinic, Junwani, Bhilai</dd>
          <dt>Led by</dt><dd>Dr. Shashank Katiyar, MDS (Orthodontics) &amp; team</dd>
        </dl>
      </div>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <h2>Procedure at Dentocare</h2>
    %(steps)s
  </div>
</section>
<section class="bg-alt">
  <div class="wrap">
    <h2>Cost factors</h2>
    <p>We do not quote a fixed price online, since every case is different. These are the main factors that affect cost &mdash; your exact estimate is given after an in-person assessment.</p>
    <ul>%(cost)s</ul>
  </div>
</section>
%(extra)s
%(faq)s
<section>
  <div class="wrap cta-band">
    <h2>Ready to get started?</h2>
    <p>Book an assessment at Dentocare Dental Clinic, Junwani, Bhilai.</p>
    <div class="btn-row">
      <a class="btn btn-primary btn-lg" href="%(rp)sbook-appointment/"><i class="fa-regular fa-calendar-check"></i> Book Appointment</a>
      <a class="btn btn-whatsapp btn-lg" href="https://wa.me/%(wa)s" target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp"></i> WhatsApp Us</a>
    </div>
  </div>
</section>""" % {
        "hero_section": hero_section,
        "crumb": crumb_html, "h1": h1, "answer": answer, "who": who_html, "duration": duration,
        "steps": steps_html(steps_list), "cost": cost_html, "extra": extra_before_faq, "faq": faq_html_block,
        "rp": rp, "wa": PHONE_WA,
    }
    return body, faq_schema

def extra_service_faqs(name):
    return [
        ("Kya %s ka ek fixed price milta hai?" % name,
         "Nahi &mdash; cost case ke hisaab se alag hota hai. Hum online fixed price quote nahi karte; upar diye gaye cost factors dekhne ke baad, in-person assessment mein hi exact estimate milta hai."),
        ("%s ke liye kitni visits lagti hain?" % name,
         "Yeh case ki complexity par depend karta hai &mdash; sahi number assessment ke baad confirm kiya jaata hai; typical duration upar di gayi hai."),
        ("Treatment ke baad kya care karni padti hai?",
         "Doctor treatment ke turant baad aapko specific instructions denge &mdash; khana-peena, dawaiyan aur follow-up visit ka samay &mdash; taaki recovery smooth rahe."),
    ]

def gen_braces():
    rp = "../"
    sub_cards = ""
    for sp in BRACES_SUBPAGES:
        sub_cards += """<div class="card">
  <div class="icon"><i class="fa-solid fa-tooth"></i></div>
  <h3>%s</h3>
  <p>%s</p>
  <a class="card-link" href="%s/">Learn more <i class="fa-solid fa-arrow-right"></i></a>
</div>""" % (sp["name"], sp["answer"][:120] + "&hellip;", sp["slug"])

    faq_html_block, faq_schema = faq_block([
        ("Clear aligners aur braces mein kya farq hai?", FAQS_GENERAL[0][1]),
        ("Braces ka treatment kitne mahine chalta hai?", FAQS_GENERAL[1][1]),
    ])

    body = """
<section class="page-hero">
  <div class="wrap">
    %(crumb)s
    <h1>%(h1)s</h1>
    <p>%(intro)s</p>
  </div>
</section>
<section class="bg-alt">
  <div class="wrap">
    <div class="section-head">
      <h2>Choose Your Option</h2>
    </div>
    <div class="grid grid-3">%(cards)s</div>
  </div>
</section>
<section>
  <div class="wrap">
    <h2>Why choose Dentocare for braces &amp; aligners?</h2>
    <ul>
      <li>Treatment planned and monitored by an MDS Orthodontist, not a general dentist</li>
      <li>Digital X-rays and photographs used to plan every case properly</li>
      <li>Orthodontic OPD in several Chhattisgarh towns for easier follow-up</li>
      <li>Clear, upfront discussion of duration and cost factors before you commit</li>
    </ul>
  </div>
</section>
%(faq)s
<section>
  <div class="wrap cta-band">
    <h2>Not sure which option suits you?</h2>
    <p>Book an assessment and we will recommend the right option for your bite.</p>
    <div class="btn-row">
      <a class="btn btn-primary btn-lg" href="%(rp)sbook-appointment/"><i class="fa-regular fa-calendar-check"></i> Book Appointment</a>
      <a class="btn btn-whatsapp btn-lg" href="https://wa.me/%(wa)s" target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp"></i> WhatsApp Us</a>
    </div>
  </div>
</section>""" % {
        "crumb": breadcrumb_html([("Home", ""), ("Braces & Aligners", "")], rp),
        "h1": BRACES_HUB["h1"], "intro": BRACES_HUB["intro"], "cards": sub_cards, "faq": faq_html_block,
        "rp": rp, "wa": PHONE_WA,
    }
    html = base_page(1, BRACES_HUB["title"], BRACES_HUB["meta"], None, body, schema_objs=[faq_schema],
                      search_meta="Speciality hub page for braces and clear aligners at a Bhilai dental clinic, with three treatment option cards (clear aligners, metal braces, ceramic braces), a why-choose-us list and an FAQ accordion.")
    write_page("braces-aligners-bhilai", html)

    braces_graphics = {
        "clear-aligners-bhilai": "braces-clear-aligners.webp",
        "metal-braces-bhilai": "braces-metal-braces.webp",
        "ceramic-braces-bhilai": "braces-ceramic-braces.webp",
    }
    braces_captions = {
        "clear-aligners-bhilai": "Removable, nearly invisible trays that gradually straighten your teeth.",
        "metal-braces-bhilai": "The most proven, cost-effective way to correct a wide range of bite problems.",
        "ceramic-braces-bhilai": "Tooth-coloured brackets that work like metal braces but are far less noticeable.",
    }
    for sp in BRACES_SUBPAGES:
        rp2 = "../../"
        body2, faq_schema2 = service_like_body(
            rp2, sp["h1"], sp["answer"], sp["who"], sp["steps"], sp["duration"], sp["cost_factors"],
            [("What is %s?" % sp["name"], sp["answer"]), ("How long does %s treatment take?" % sp["name"], sp["duration"])] + extra_service_faqs(sp["name"]),
            crumb=[("Home", ""), ("Braces & Aligners", "braces-aligners-bhilai/"), (sp["name"], "")],
            graphic=braces_graphics.get(sp["slug"]), caption=braces_captions.get(sp["slug"]),
        )
        html2 = base_page(2, sp["title"], sp["meta"], None, body2,
                           schema_objs=[service_schema(sp["name"], sp["answer"], "https://%s/braces-aligners-bhilai/%s/" % (SITE, sp["slug"])), faq_schema2],
                           search_meta="Treatment page for %s at a Bhilai dental clinic: what it is, who needs it, the procedure steps, typical duration, cost factors and FAQs." % sp["name"])
        write_page("braces-aligners-bhilai/%s" % sp["slug"], html2)

gen_braces()
print("Braces hub + subpages generated")

# ========================================================== SERVICES HUB ===
def gen_services():
    rp = "../"
    cards = ""
    for s in SERVICES:
        graphic = SERVICE_GRAPHICS.get(s["slug"])
        thumb = ('<img src="%simages/%s" alt="%s at Dentocare Dental Clinic, Junwani, Bhilai" loading="lazy">' % (rp, graphic, s["name"])) if graphic else '<div class="icon"><i class="fa-solid %s"></i></div>' % s["icon"]
        cards += """<div class="card service-card card-with-photo">
  %s
  <h3>%s</h3>
  <p>%s</p>
  <a class="card-link" href="%s/">View details <i class="fa-solid fa-arrow-right"></i></a>
</div>""" % (thumb, s["name"], s["short"], s["slug"])

    body = """
<section class="page-hero">
  <div class="wrap">
    %s
    <h1>Dental Treatments at Dentocare, Bhilai</h1>
    <p>Complete family dentistry in Junwani, Bhilai &mdash; from routine check-ups to root canal, implants, crowns and kids&rsquo; care.</p>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="grid grid-2">
      <img src="%simages/service-digital-xray.webp" alt="Digital X-ray at Dentocare Dental Clinic, Junwani, Bhilai" style="border-radius:var(--radius-lg);box-shadow:var(--shadow-md);width:100%%;height:auto;" loading="lazy">
      <img src="%simages/service-dental-instruments.webp" alt="Sterilised dental instruments at Dentocare Dental Clinic, Junwani, Bhilai" style="border-radius:var(--radius-lg);box-shadow:var(--shadow-md);width:100%%;height:auto;" loading="lazy">
    </div>
  </div>
</section>
<section class="bg-alt">
  <div class="wrap">
    <div class="grid grid-4">%s</div>
  </div>
</section>
<section>
  <div class="wrap cta-band">
    <h2>Not sure which treatment you need?</h2>
    <p>Call us and describe your symptoms &mdash; we will guide you to the right check-up.</p>
    <div class="btn-row">
      <a class="btn btn-primary btn-lg" href="tel:%s"><i class="fa-solid fa-phone"></i> Call %s</a>
      <a class="btn btn-whatsapp btn-lg" href="https://wa.me/%s" target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp"></i> WhatsApp Us</a>
    </div>
  </div>
</section>""" % (breadcrumb_html([("Home", ""), ("Services", "")], rp), rp, rp, cards, PHONE_TEL, PHONE_DISPLAY, PHONE_WA)

    html = base_page(1, "Dental Services in Bhilai | Dentocare Dental Clinic", "Complete list of dental treatments at Dentocare Dental Clinic, Junwani, Bhilai: root canal, implants, crowns, fillings, dentures, kids dentistry & more.", None, body,
                      search_meta="Index page listing all dental services offered by a Bhilai clinic, as a grid of cards (root canal, implants, teeth cleaning, kids dentistry, crowns & bridges, fillings, dentures, wisdom tooth removal, check-ups) each linking to its own treatment page.")
    write_page("services", html)

    for s in SERVICES:
        rp2 = "../../"
        body2, faq_schema2 = service_like_body(
            rp2, s["h1"], s["answer"], s["who"], s["steps"], s["duration"], s["cost_factors"],
            s["faqs"] + extra_service_faqs(s["name"]),
            crumb=[("Home", ""), ("Services", "services/"), (s["name"], "")],
            graphic=SERVICE_GRAPHICS.get(s["slug"]), caption=s["short"],
        )
        html2 = base_page(2, s["title"], s["meta"], None, body2,
                           schema_objs=[service_schema(s["name"], s["answer"], "https://%s/services/%s/" % (SITE, s["slug"])), faq_schema2],
                           search_meta="Treatment page for %s at a Bhilai dental clinic: what it is, who needs it, the procedure steps, typical duration, cost factors and FAQs." % s["name"])
        write_page("services/%s" % s["slug"], html2)

gen_services()
print("Services hub + subpages generated")

# ===================================================== BHILAI / DURG =======
def gen_location(city, title, meta, intro, landmarks, search_meta):
    rp = "../"
    service_links = "".join('<a class="btn btn-outline btn-sm" href="%sservices/%s/">%s</a>\n' % (rp, s["slug"], s["name"]) for s in SERVICES)
    body = """
<section class="page-hero">
  <div class="wrap">
    %(crumb)s
    <h1>Dentist in %(city)s &mdash; Braces &amp; Clear Aligners Specialist</h1>
    <p>%(intro)s</p>
  </div>
</section>
<section>
  <div class="wrap">
    <img src="%(rp)simages/clinic-exterior.webp" alt="Dentocare Dental Clinic, Junwani, Bhilai" style="border-radius:var(--radius-lg);box-shadow:var(--shadow-md);width:100%%;max-height:420px;object-fit:cover;" loading="lazy">
  </div>
</section>
<section class="bg-alt">
  <div class="wrap two-col">
    <div>
      <h2>Getting to Dentocare from %(city)s</h2>
      <ul>%(landmarks)s</ul>
      <a class="btn btn-outline" href="%(maps)s" target="_blank" rel="noopener"><i class="fa-solid fa-map"></i> Open in Google Maps</a>
    </div>
    <div class="facts-box">
      <dl>
        <dt>Clinic</dt><dd>Dentocare Dental Clinic</dd>
        <dt>Address</dt><dd>%(addr)s</dd>
        <dt>Phone</dt><dd><a href="tel:%(tel)s">%(phone)s</a></dd>
        <dt>Timings</dt><dd>Mon&ndash;Sat, 10:00 AM&ndash;1:00 PM &amp; 5:00 PM&ndash;8:30 PM</dd>
      </dl>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <h2>All Services Available</h2>
    <div style="display:flex;flex-wrap:wrap;gap:10px;">%(services)s</div>
  </div>
</section>
<section class="bg-alt">
  <div class="wrap cta-band">
    <h2>Book your visit from %(city)s</h2>
    <div class="btn-row">
      <a class="btn btn-primary btn-lg" href="%(rp)sbook-appointment/"><i class="fa-regular fa-calendar-check"></i> Book Appointment</a>
      <a class="btn btn-whatsapp btn-lg" href="https://wa.me/%(wa)s" target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp"></i> WhatsApp Us</a>
    </div>
  </div>
</section>""" % {
        "crumb": breadcrumb_html([("Home", ""), ("Dentist in %s" % city, "")], rp),
        "city": city, "intro": intro, "landmarks": "".join("<li>%s</li>" % l for l in landmarks),
        "maps": maps_link(CLINIC_NAME + " Junwani Bhilai"), "addr": ADDRESS_LINE, "tel": PHONE_TEL, "phone": PHONE_DISPLAY,
        "services": service_links, "rp": rp, "wa": PHONE_WA,
    }
    html = base_page(1, title, meta, None, body, search_meta=search_meta)
    write_page(city.lower().replace(" ", "-"), html)

gen_location(
    "Bhilai", "Dentist in Bhilai | Dentocare Dental Clinic, Junwani",
    "Dentist in Bhilai (Junwani, Kohka, Smriti Nagar, Supela, Nehru Nagar) at Dentocare Dental Clinic. Braces, clear aligners & family dentistry. Call 70008 75600.",
    "Dentocare Dental Clinic sits in Junwani, Bhilai, serving patients across Kohka, Smriti Nagar, Supela, Nehru Nagar and nearby sectors for braces, clear aligners and complete family dentistry.",
    ["Easy to reach from Junwani, Kohka, Smriti Nagar, Supela and Nehru Nagar", "Parking available near the clinic", "A calm, kid-friendly clinic environment"],
    "Local landing page for a dental clinic in Junwani, Bhilai, with directions guidance, a clinic facts box, a row of links to every service, and call-to-action buttons.",
)
gen_location(
    "Durg", "Dentist in Durg | Dentocare Dental Clinic",
    "Dentist in Durg at Dentocare Dental Clinic, Junwani, Bhilai &mdash; a short drive from Durg station, Power House and Supela. Braces, clear aligners & family dentistry. Call 70008 75600.",
    "Patients from Durg &mdash; including areas near Durg station, Power House and Supela &mdash; visit Dentocare Dental Clinic in nearby Junwani, Bhilai for braces, clear aligners and family dental care.",
    ["Short drive from Durg station and Power House", "Via Supela towards Junwani, Bhilai", "Parking available near the clinic"],
    "Local landing page for patients in Durg visiting a nearby dental clinic in Junwani, Bhilai, with directions guidance, a clinic facts box, service links and call-to-action buttons.",
)
print("Bhilai + Durg pages generated")

# =================================================================== OPD ====
def gen_opd():
    rp = "../"
    rows = ""
    for name, slug in OPD_CITIES:
        rows += """<tr>
  <td><strong>%s</strong></td>
  <td><span class="pending-pill">Schedule to be confirmed</span></td>
  <td><a href="%s/">View page &rarr;</a></td>
</tr>""" % (name, slug)

    body = """
<section class="page-hero">
  <div class="wrap">
    %(crumb)s
    <h1>Orthodontic OPD Across Chhattisgarh</h1>
    <p>Dr. Shashank Katiyar, MDS (Orthodontics), holds orthodontic OPD consultations in towns across Chhattisgarh for braces and clear aligner follow-up, consultation and aligner scans, so patients outside Bhilai&ndash;Durg can be seen closer to home.</p>
  </div>
</section>
<section class="bg-alt">
  <div class="wrap">
    <table class="opd-table">
      <thead><tr><th>City</th><th>Day &amp; Timing</th><th>Details</th></tr></thead>
      <tbody>%(rows)s</tbody>
    </table>
    <p style="margin-top:16px;font-size:.88rem;" class="footer-note">OPD day, timing and the exact clinic/hospital address for each city are being finalised. Call or WhatsApp us on %(phone)s to confirm the current OPD schedule for your city.</p>
  </div>
</section>
<section>
  <div class="wrap">
    <h2>What happens at an OPD visit?</h2>
    <ul>
      <li>Initial consultation and bite assessment for braces or clear aligners</li>
      <li>Aligner scans and fitting checks for patients already on treatment</li>
      <li>Braces adjustment where possible; some steps may still need a Bhilai clinic visit</li>
      <li>Guidance on whether your next step needs an OPD visit or a trip to the main Bhilai clinic</li>
    </ul>
  </div>
</section>
<section class="bg-alt">
  <div class="wrap cta-band">
    <h2>Confirm your city&rsquo;s OPD schedule</h2>
    <div class="btn-row">
      <a class="btn btn-primary btn-lg" href="tel:%(tel)s"><i class="fa-solid fa-phone"></i> Call %(phone)s</a>
      <a class="btn btn-whatsapp btn-lg" href="https://wa.me/%(wa)s" target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp"></i> WhatsApp Us</a>
    </div>
  </div>
</section>""" % {
        "crumb": breadcrumb_html([("Home", ""), ("OPD Cities", "")], rp),
        "rows": rows, "phone": PHONE_DISPLAY, "tel": PHONE_TEL, "wa": PHONE_WA,
    }
    html = base_page(1, "Orthodontic OPD Cities | Dentocare Dental Clinic", "Orthodontic OPD cities across Chhattisgarh for braces & clear aligner patients of Dentocare Dental Clinic: Rajnandgaon, Balod, Bemetara, Khairagarh, Chhuikhadan, Dhamdha, Janjgir-Champa, Jagdalpur.", None, body,
                      search_meta="Hub page listing eight Chhattisgarh towns where an orthodontist holds OPD consultations, each linking to its own city page; schedules are marked as pending confirmation rather than invented.")
    write_page("opd", html)

    for name, slug in OPD_CITIES:
        rp2 = "../../"
        body2 = """
<section class="page-hero">
  <div class="wrap">
    %(crumb)s
    <h1>Orthodontist in %(name)s &mdash; Braces &amp; Aligners OPD by Dr. Shashank Katiyar</h1>
    <p>Dr. Shashank Katiyar, MDS (Orthodontics) from Dentocare Dental Clinic, Junwani, Bhilai, holds an orthodontic OPD in %(name)s for braces and clear aligner patients.</p>
  </div>
</section>
<section class="bg-alt">
  <div class="wrap">
    <div class="facts-box">
      <dl>
        <dt>OPD location</dt><dd><span class="pending-pill">To be confirmed</span> &mdash; clinic/hospital name &amp; address pending</dd>
        <dt>Day &amp; timing</dt><dd><span class="pending-pill">To be confirmed</span></dd>
        <dt>Treatments available here</dt><dd>Consultation, aligner scan, braces follow-up (some steps may need a Bhilai visit)</dd>
        <dt>Main clinic</dt><dd>Dentocare Dental Clinic, Junwani, Bhilai</dd>
      </dl>
    </div>
    <p style="margin-top:16px;" class="footer-note">We are finalising the exact OPD address, day and timing for %(name)s. Please call or WhatsApp %(phone)s to confirm before travelling.</p>
  </div>
</section>
<section>
  <div class="wrap faq-item" style="max-width:800px;margin:0 auto;">
    <div class="faq-item open">
      <div class="faq-q" style="cursor:default;">Kya %(name)s mein braces ka follow-up ho sakta hai?</div>
      <div class="faq-a" style="max-height:600px;padding:0 20px 18px;"><p>Haan, consultation aur aligner scan jaise kaam OPD visit mein ho sakte hain. Kuch steps (jaise naye braces lagana) ke liye Bhilai clinic aana zaroori ho sakta hai &mdash; apni appointment ke time par confirm kar lein.</p></div>
    </div>
  </div>
</section>
<section class="bg-alt">
  <div class="wrap cta-band">
    <h2>Confirm your %(name)s OPD appointment</h2>
    <div class="btn-row">
      <a class="btn btn-primary btn-lg" href="tel:%(tel)s"><i class="fa-solid fa-phone"></i> Call %(phone)s</a>
      <a class="btn btn-whatsapp btn-lg" href="https://wa.me/%(wa)s" target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp"></i> WhatsApp Us</a>
    </div>
    <p style="margin-top:14px;"><a href="%(rp)sopd/" style="color:#fff;text-decoration:underline;">&larr; See all OPD cities</a></p>
  </div>
</section>""" % {
            "crumb": breadcrumb_html([("Home", ""), ("OPD Cities", "opd/"), (name, "")], rp2),
            "name": name, "phone": PHONE_DISPLAY, "tel": PHONE_TEL, "wa": PHONE_WA, "rp": rp2,
        }
        html2 = base_page(2, "Orthodontist in %s | Braces OPD | Dentocare" % name,
                           "Orthodontic OPD in %s by Dr. Shashank Katiyar (MDS) of Dentocare Dental Clinic, Bhilai. Call 70008 75600 to confirm the current schedule." % name,
                           None, body2,
                           schema_objs=[{
                               "@context": "https://schema.org", "@type": "MedicalClinic",
                               "name": "Dentocare Dental Clinic &mdash; Orthodontic OPD, %s" % name,
                               "parentOrganization": {"@type": "MedicalClinic", "name": CLINIC_NAME, "url": "https://%s/" % SITE},
                               "medicalSpecialty": "Orthodontics",
                               "areaServed": name,
                           }],
                           search_meta="City-specific page for an orthodontic OPD (outpatient clinic day) in %s, run by a Bhilai-based orthodontist; the exact address and schedule are marked as pending clinic confirmation." % name)
        write_page("opd/%s" % slug, html2)

gen_opd()
print("OPD hub + city pages generated")

# ================================================================ ABOUT =====
def gen_about():
    rp = "../"
    doctor_cards = ""
    for d in DOCTORS:
        focus_html = "".join("<li><i class=\"fa-solid fa-check\"></i> %s</li>" % f for f in d["focus"])
        doctor_cards += """<div class="doctor-card">
  <div class="doctor-photo"><img src="../images/%s" alt="%s, %s, Dentocare Dental Clinic, Junwani, Bhilai" loading="lazy"></div>
  <div class="doctor-body">
    <h3>%s</h3>
    <div class="doctor-role">%s &middot; %s</div>
    <ul class="doctor-facts">%s</ul>
    <a class="card-link" href="%s/">Full profile <i class="fa-solid fa-arrow-right"></i></a>
  </div>
</div>""" % (d["photo"], d["name"], d["qualification"], d["name"], d["qualification"], d["role"], focus_html, d["slug"])

    opd_links = "".join('<li><i class="fa-solid fa-check"></i> <a href="%sopd/%s/">%s</a></li>' % (rp, slug, name) for name, slug in OPD_CITIES)

    about_faqs = [
        ("Is Dentocare Dental Clinic a registered dental clinic in Chhattisgarh?",
         "Yes. Both treating dentists are registered with the Chhattisgarh Dental Council &mdash; Dr. Shashank Katiyar (reg. no. CGDC/17/PG/265) and Dr. Lovepreet Katiyar (reg. no. CGDC/G/17/2556)."),
        ("Where exactly is Dentocare Dental Clinic located?",
         "The clinic is in Junwani, Bhilai, Chhattisgarh, a few minutes from Durg and easily reachable from across the Bhilai&ndash;Durg twin-city area. The exact address, map link and directions are on our <a href=\"%scontact/\">Contact page</a>." % rp),
        ("Do you only treat patients from Bhilai, or from all over Chhattisgarh?",
         "We treat patients from Bhilai and Durg every day, and Dr. Shashank Katiyar also holds orthodontic OPD consultations in several other Chhattisgarh towns &mdash; including Rajnandgaon, Balod, Bemetara, Khairagarh, Chhuikhadan, Dhamdha, Janjgir&ndash;Champa and Jagdalpur &mdash; so patients from across the state do not need to travel to Bhilai for every visit."),
        ("What qualifications do the doctors at Dentocare have?",
         "Dr. Shashank Katiyar holds a BDS and an MDS in Orthodontics &amp; Dentofacial Orthopaedics with 12+ years of experience. Dr. Lovepreet Katiyar holds a BDS with 9+ years of experience in cosmetic and general dentistry. Both are registered with the Chhattisgarh Dental Council."),
        ("What are the clinic&rsquo;s timings and how do I book an appointment?",
         "Dentocare is open Monday to Saturday, 10:00 AM&ndash;1:00 PM and 5:00 PM&ndash;8:30 PM (Sunday hours and holidays: please call to confirm). You can book instantly via our <a href=\"%sbook-appointment/\">online appointment form</a> or by calling/WhatsApping us directly." % rp),
        ("What dental treatments does Dentocare Dental Clinic offer?",
         "We offer braces &amp; clear aligners, root canal treatment, dental implants, crowns &amp; bridges, tooth-coloured fillings, dentures, wisdom tooth removal, kids&rsquo; dentistry, teeth cleaning &amp; scaling, teeth whitening, gum disease treatment and digital X-ray check-ups &mdash; see our full <a href=\"%sservices/\">Services page</a> for details." % rp),
    ]
    faq_html, faq_schema = faq_block(about_faqs, heading="Frequently Asked Questions About Dentocare", eyebrow="About &amp; Trust")

    body = """
<section class="page-hero">
  <div class="wrap">
    %(crumb)s
    <h1>About Dentocare Dental Clinic &mdash; Bhilai &amp; Durg&rsquo;s Trusted Family Dental Practice</h1>
    <p>Healthy Smiles, Gentle Care &mdash; a family-run dental practice in Junwani, Bhilai, serving patients across Bhilai, Durg and the wider Chhattisgarh region. Led by Dr. Shashank Katiyar (BDS, MDS Orthodontics &amp; Dentofacial Orthopaedics, 12+ yrs) and Dr. Lovepreet Katiyar (BDS, Cosmetic Dental Surgeon, 9+ yrs).</p>
  </div>
</section>

<section>
  <div class="wrap two-col">
    <img src="%(rp)simages/banner-chair.webp" alt="Dentocare Dental Clinic, Junwani, Bhilai" style="border-radius:var(--radius-lg);box-shadow:var(--shadow-md);width:100%%;height:100%%;object-fit:cover;aspect-ratio:4/3;" loading="lazy">
    <div>
      <div class="eyebrow"><i class="fa-solid fa-book-open"></i> Our Story</div>
      <h2>Dentistry for the whole Bhilai&ndash;Durg family, grounded in Chhattisgarh</h2>
      <p>Dentocare Dental Clinic was founded in Junwani, Bhilai by Dr. Shashank Katiyar and Dr. Lovepreet Katiyar with a simple goal: bring specialist-level orthodontic and cosmetic dental care, close to home, to families across Bhilai, Durg and the smaller towns of Chhattisgarh that often have to travel long distances for quality dental treatment.</p>
      <p>Today the clinic combines an MDS-qualified Orthodontist and a Cosmetic Dental Surgeon under one roof, backed by digital X-ray, sterilised instruments and a calm, kid-friendly environment &mdash; so a whole family, from a child&rsquo;s first check-up to a grandparent&rsquo;s dentures, can be treated at one trusted clinic in Bhilai.</p>
    </div>
  </div>
</section>

<section class="bg-alt">
  <div class="wrap">
    <div class="section-head"><h2>Clinic Facts</h2></div>
    <div class="facts-box" style="max-width:820px;margin:0 auto;">
      <dl>
        <dt>Clinic name</dt><dd>Dentocare Dental Clinic</dd>
        <dt>Doctors</dt><dd>Dr. Shashank Katiyar (BDS, MDS Orthodontics &amp; Dentofacial Orthopaedics &mdash; 12+ yrs) &amp; Dr. Lovepreet Katiyar (BDS, Cosmetic Dental Surgeon &mdash; 9+ yrs)</dd>
        <dt>Registration no.</dt><dd>Dr. Shashank Katiyar: CGDC/17/PG/265 &middot; Dr. Lovepreet Katiyar: CGDC/G/17/2556 (Chhattisgarh Dental Council)</dd>
        <dt>Address</dt><dd>%(addr)s</dd>
        <dt>Phone</dt><dd><a href="tel:%(tel)s">%(phone)s</a></dd>
        <dt>Timings</dt><dd>Mon&ndash;Sat: 10:00 AM&ndash;1:00 PM &amp; 5:00 PM&ndash;8:30 PM (Sunday: please call to confirm)</dd>
        <dt>Services</dt><dd>Braces &amp; clear aligners, root canal, implants, crowns &amp; bridges, fillings, dentures, wisdom tooth removal, kids dentistry, digital check-ups</dd>
        <dt>Service area</dt><dd>Bhilai, Durg &amp; Chhattisgarh-wide (via orthodontic OPD)</dd>
      </dl>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow"><i class="fa-solid fa-shield-heart"></i> Why Choose Us</span>
      <h2>Why Bhilai &amp; Durg families choose Dentocare</h2>
    </div>
    <div class="grid grid-2">
      <ul class="doctor-facts" style="font-size:.95rem;">
        <li><i class="fa-solid fa-check"></i> MDS-qualified Orthodontist on-site &mdash; not just a general dentist doing braces</li>
        <li><i class="fa-solid fa-check"></i> Both doctors registered with the Chhattisgarh Dental Council</li>
        <li><i class="fa-solid fa-check"></i> Digital X-ray &amp; fully sterilised instruments for every patient</li>
      </ul>
      <ul class="doctor-facts" style="font-size:.95rem;">
        <li><i class="fa-solid fa-check"></i> Kids-friendly, anxiety-free treatment approach for the whole family</li>
        <li><i class="fa-solid fa-check"></i> Orthodontic OPD across Rajnandgaon, Balod, Bemetara, Jagdalpur &amp; more</li>
        <li><i class="fa-solid fa-check"></i> Transparent, in-person cost assessment &mdash; no hidden charges</li>
      </ul>
    </div>
  </div>
</section>

<section class="bg-alt">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow"><i class="fa-solid fa-map-location-dot"></i> Who We Serve</span>
      <h2>Serving Bhilai, Durg &amp; patients from across Chhattisgarh</h2>
      <p>Most of our patients come from Junwani, Bhilai and neighbouring Durg, but Dr. Shashank Katiyar also runs orthodontic OPD consultations in these Chhattisgarh towns, so braces and orthodontic care are accessible without a trip all the way to Bhilai:</p>
    </div>
    <ul class="doctor-facts" style="max-width:720px;margin:0 auto;columns:2;font-size:.95rem;">%(opd)s</ul>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="section-head"><h2>Meet Your Dentists</h2></div>
    <div class="grid grid-2">%(cards)s</div>
  </div>
</section>

%(faq)s

<section class="bg-alt">
  <div class="wrap cta-band">
    <h2>Book a consultation</h2>
    <div class="btn-row">
      <a class="btn btn-primary btn-lg" href="%(rp)sbook-appointment/"><i class="fa-regular fa-calendar-check"></i> Book Appointment</a>
      <a class="btn btn-whatsapp btn-lg" href="https://wa.me/%(wa)s" target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp"></i> WhatsApp Us</a>
    </div>
  </div>
</section>""" % {
        "crumb": breadcrumb_html([("Home", ""), ("About / Doctors", "")], rp),
        "addr": ADDRESS_LINE, "tel": PHONE_TEL, "phone": PHONE_DISPLAY, "cards": doctor_cards, "rp": rp, "wa": PHONE_WA,
        "opd": opd_links, "faq": faq_html,
    }
    html = base_page(1, "About Dentocare Dental Clinic | Bhilai & Durg's Trusted Dentists",
                      "About Dentocare Dental Clinic, Junwani, Bhilai: our story, doctor credentials & Chhattisgarh Dental Council registration numbers, why patients from Bhilai, Durg and across Chhattisgarh choose us, service area, and profiles of Dr. Shashank Katiyar (MDS Orthodontics) and Dr. Lovepreet Katiyar (BDS).",
                      None, body,
                      schema_objs=[{
                          "@context": "https://schema.org", "@type": "Dentist",
                          "name": CLINIC_NAME, "url": "https://%s/about/" % SITE,
                          "areaServed": ["Bhilai", "Durg", "Chhattisgarh"] + [name for name, slug in OPD_CITIES],
                          "employee": [{
                              "@type": "Physician", "name": d["name"], "medicalSpecialty": d["role"],
                              "hasCredential": {
                                  "@type": "EducationalOccupationalCredential",
                                  "credentialCategory": d["qualification"],
                                  "recognizedBy": {"@type": "Organization", "name": "Chhattisgarh Dental Council"},
                                  "identifier": d["reg_no"],
                              },
                          } for d in DOCTORS],
                      }, faq_schema],
                      search_meta="Detailed about-us page for a Bhilai dental clinic: founding story, clinic facts with real Chhattisgarh Dental Council registration numbers for both doctors, why-choose-us points, service area across Bhilai/Durg/Chhattisgarh (OPD towns), doctor profile cards, and an about/trust FAQ block.")
    write_page("about", html)

    for d in DOCTORS:
        rp2 = "../../"
        body2 = """
<section class="page-hero">
  <div class="wrap">
    %(crumb)s
    <h1>%(name)s &mdash; %(qual)s</h1>
    <p>%(role)s, Dentocare Dental Clinic, Junwani, Bhilai</p>
  </div>
</section>
<section class="bg-alt">
  <div class="wrap two-col">
    <div class="doctor-photo" style="border-radius:var(--radius-lg);"><img src="%(rp)simages/%(photo)s" alt="%(name)s, %(qual)s, Dentocare Dental Clinic, Junwani, Bhilai" loading="lazy"></div>
    <div>
      <h2>About %(name)s</h2>
      <p>%(bio)s</p>
      <h3>Focus areas</h3>
      <ul>%(focus)s</ul>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="facts-box" style="max-width:700px;margin:0 auto;">
      <dl>
        <dt>Qualification</dt><dd>%(qual)s</dd>
        <dt>Role</dt><dd>%(role)s</dd>
        <dt>Registration no.</dt><dd>%(reg_no)s (Chhattisgarh Dental Council)</dd>
        <dt>Experience</dt><dd>%(experience)s</dd>
        <dt>Clinic</dt><dd>Dentocare Dental Clinic, Junwani, Bhilai</dd>
      </dl>
    </div>
  </div>
</section>
<section class="bg-alt">
  <div class="wrap cta-band">
    <h2>Book an appointment with %(name)s</h2>
    <div class="btn-row">
      <a class="btn btn-primary btn-lg" href="%(rp)sbook-appointment/"><i class="fa-regular fa-calendar-check"></i> Book Appointment</a>
      <a class="btn btn-whatsapp btn-lg" href="https://wa.me/%(wa)s" target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp"></i> WhatsApp Us</a>
    </div>
  </div>
</section>""" % {
            "crumb": breadcrumb_html([("Home", ""), ("About / Doctors", "about/"), (d["name"], "")], rp2),
            "name": d["name"], "qual": d["qualification"], "role": d["role"], "icon": d["icon"], "bio": d["bio"],
            "focus": "".join("<li>%s</li>" % f for f in d["focus"]), "rp": rp2, "wa": PHONE_WA,
            "experience": d["experience"], "photo": d["photo"], "reg_no": d["reg_no"],
        }
        html2 = base_page(2, "%s (%s) | Dentocare Dental Clinic" % (d["name"], d["qualification"]),
                           "%s, %s at Dentocare Dental Clinic, Junwani, Bhilai. %s" % (d["name"], d["qualification"], d["role"]),
                           None, body2,
                           schema_objs=[{
                               "@context": "https://schema.org", "@type": "Physician",
                               "name": d["name"], "medicalSpecialty": d["role"],
                               "image": "https://%s/images/%s" % (SITE, d["photo"]),
                               "hasCredential": {
                                   "@type": "EducationalOccupationalCredential",
                                   "credentialCategory": d["qualification"],
                                   "recognizedBy": {"@type": "Organization", "name": "Chhattisgarh Dental Council"},
                                   "identifier": d["reg_no"],
                               },
                               "worksFor": {"@type": "MedicalClinic", "name": CLINIC_NAME, "url": "https://%s/" % SITE},
                           }],
                           search_meta="Individual profile page for %s, a %s (reg. no. %s, Chhattisgarh Dental Council) at a Bhilai dental clinic, with a short bio, focus areas and a facts box." % (d["name"], d["qualification"], d["reg_no"]))
        write_page("about/%s" % d["slug"], html2)

gen_about()
print("About + doctor pages generated")

# ========================================================= SMILE GALLERY ===
def gen_smile_gallery():
    rp = "../"
    body = """
<section class="page-hero">
  <div class="wrap">
    %(crumb)s
    <h1>Patient Smile Journeys</h1>
    <p>Real before/after photos are published only with the patient&rsquo;s written, signed consent, and removed immediately if consent is withdrawn.</p>
  </div>
</section>
<section class="bg-alt">
  <div class="wrap">
    <div class="text-center">
      <img src="%(rp)simages/smile-gallery-coming-soon.webp" alt="Smile gallery coming soon, Dentocare Dental Clinic" style="max-width:420px;width:100%%;height:auto;border-radius:var(--radius-lg);box-shadow:var(--shadow-md);" loading="lazy">
    </div>
    <p class="consent-note text-center">This gallery is being populated as patients complete their treatment and sign a consent form. Ask us at your next visit if you&rsquo;d like your results featured here.</p>
    <div class="text-center">
      <a class="btn btn-outline" href="https://www.instagram.com/p/DhXNs-4Bw5Q/" target="_blank" rel="noopener"><i class="fa-brands fa-instagram"></i> Watch on Instagram</a>
    </div>
  </div>
</section>
<section>
  <div class="wrap cta-band">
    <h2>Start your own smile journey</h2>
    <div class="btn-row">
      <a class="btn btn-primary btn-lg" href="%(rp)sbook-appointment/"><i class="fa-regular fa-calendar-check"></i> Book Appointment</a>
    </div>
  </div>
</section>""" % {
        "crumb": breadcrumb_html([("Home", ""), ("Smile Gallery", "")], rp), "rp": rp,
    }
    html = base_page(1, "Smile Gallery | Dentocare Dental Clinic", "Before/after smile gallery from Dentocare Dental Clinic, Junwani, Bhilai. Photos are published only with patient consent.", None, body,
                      search_meta="Before/after smile gallery page for a dental clinic, shown as placeholder tiles since photos are only published once each patient signs a consent form.")
    write_page("smile-gallery", html)

gen_smile_gallery()
print("Smile gallery generated")

# ============================================================== REVIEWS ====
def gen_reviews():
    rp = "../"
    body = """
<section class="page-hero">
  <div class="wrap">
    %(crumb)s
    <h1>What Our Patients Say</h1>
    <p>Dentocare&rsquo;s genuine, verified patient reviews live on our Google Business Profile &mdash; the most reliable place to read them.</p>
  </div>
</section>
<section class="bg-alt">
  <div class="wrap text-center">
    <div class="card" style="max-width:560px;margin:0 auto;">
      <div class="icon" style="margin:0 auto 14px;"><i class="fa-brands fa-google"></i></div>
      <h3>Read Verified Reviews on Google</h3>
      <p>See what patients across Bhilai &amp; Durg say about their visit to Dentocare Dental Clinic.</p>
      <a class="btn btn-primary" href="%(search)s" target="_blank" rel="noopener">Open Google Reviews</a>
    </div>
  </div>
</section>
<section>
  <div class="wrap text-center">
    <h2>Had a good experience with us?</h2>
    <p>A quick review helps other patients find the right dentist &mdash; and helps us keep improving.</p>
    <a class="btn btn-whatsapp btn-lg" href="https://wa.me/%(wa)s?text=%(wa_text)s" target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp"></i> Ask us for the review link</a>
  </div>
</section>""" % {
        "crumb": breadcrumb_html([("Home", ""), ("Reviews", "")], rp),
        "search": "https://www.google.com/search?q=" + "Dentocare+Dental+Clinic+Junwani+Bhilai+reviews",
        "wa": PHONE_WA, "wa_text": "Hi, could you send me the Google review link for Dentocare?",
    }
    html = base_page(1, "Patient Reviews | Dentocare Dental Clinic", "Read genuine patient reviews of Dentocare Dental Clinic, Junwani, Bhilai on Google, and share your own experience.", None, body,
                      search_meta="Reviews page for a dental clinic that links out to its real Google Business Profile reviews rather than displaying invented testimonials, plus a way to request the review link on WhatsApp.")
    write_page("reviews", html)

gen_reviews()
print("Reviews page generated")

# ================================================================== FAQ ====
def gen_faq():
    rp = "../"
    faq_html_block, faq_schema = faq_block(FAQS_GENERAL, heading="Frequently Asked Questions")
    body = """
<section class="page-hero">
  <div class="wrap">
    %s
    <h1>Frequently Asked Questions</h1>
    <p>Common questions from Dentocare patients, in Hindi and English.</p>
  </div>
</section>
%s
<section class="bg-alt">
  <div class="wrap cta-band">
    <h2>Still have a question?</h2>
    <div class="btn-row">
      <a class="btn btn-primary btn-lg" href="tel:%s"><i class="fa-solid fa-phone"></i> Call %s</a>
      <a class="btn btn-whatsapp btn-lg" href="https://wa.me/%s" target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp"></i> WhatsApp Us</a>
    </div>
  </div>
</section>""" % (breadcrumb_html([("Home", ""), ("FAQ", "")], rp), faq_html_block, PHONE_TEL, PHONE_DISPLAY, PHONE_WA)
    html = base_page(1, "FAQ | Dentocare Dental Clinic", "Frequently asked questions about braces, clear aligners, kids dentistry and appointments at Dentocare Dental Clinic, Junwani, Bhilai.", None, body,
                      schema_objs=[faq_schema],
                      search_meta="FAQ page for a Bhilai dental clinic, an accordion of bilingual Hindi/English questions and answers about braces, aligners, kids check-ups and OPD follow-up.")
    write_page("faq", html)

gen_faq()
print("FAQ page generated")

# ======================================================= BOOK APPOINTMENT ==
def appointment_form_html(rp, intro_text):
    service_options = "".join("<option>%s</option>" % s["name"] for s in SERVICES)
    return """<div class="form-card">
  <h3>Book Your Appointment</h3>
  <p style="font-size:.88rem;">%(intro)s This opens WhatsApp with your details pre-filled &mdash; nothing is sent until you tap Send in WhatsApp.</p>
  <form data-wa-form data-wa-phone="%(wa)s" data-wa-intro="Hello Dentocare, I would like to book an appointment.">
    <div class="field"><label for="aname">Full Name</label><input id="aname" type="text" data-wa-field="Name" minlength="2" maxlength="60" pattern="^(?=.*[A-Za-z\u0900-\u097F]).{2,60}$" title="Please enter your name (at least 2 letters)" required></div>
    <div class="field"><label for="aphone">Phone Number</label><input id="aphone" type="tel" inputmode="numeric" data-wa-field="Phone" pattern="^(\+?91[\-\s]?)?[6-9][0-9]{9}$" title="Please enter a valid 10-digit Indian mobile number" required></div>
    <div class="field"><label for="aage">Patient Age (optional, for kids&rsquo; appointments)</label><input id="aage" type="text" data-wa-field="Age" placeholder="e.g. 7 years"></div>
    <div class="field"><label for="aservice">Treatment Needed</label>
      <select id="aservice" data-wa-field="Treatment">
        <option>Braces / Clear Aligners (consultation)</option>
        %(services)s
      </select>
    </div>
    <div class="field"><label for="adate">Preferred Date</label><input id="adate" type="date" data-wa-field="Preferred date"></div>
    <div class="field"><label for="aslot">Preferred Time</label>
      <select id="aslot" data-wa-field="Preferred time">
        <option>Morning (10:00 AM &ndash; 1:00 PM)</option>
        <option>Evening (5:00 PM &ndash; 8:30 PM)</option>
      </select>
    </div>
    <div class="field"><label for="anote">Anything else we should know?</label><textarea id="anote" rows="3" data-wa-field="Notes"></textarea></div>
    <div class="consent-row">
      <input type="checkbox" id="aconsent" data-consent required>
      <label for="aconsent">I agree that Dentocare can use my name, phone number and the details above to contact me about this appointment. Read our <a href="%(rp)sprivacy-policy/">Privacy Notice</a>.</label>
    </div>
    <button type="submit" class="btn btn-primary btn-block"><i class="fa-brands fa-whatsapp"></i> Send via WhatsApp</button>
  </form>
  <div class="form-success">
    <p><i class="fa-solid fa-circle-check" style="color:var(--teal-600);"></i> Almost done &mdash; tap below to send your details on WhatsApp.</p>
    <a class="btn btn-whatsapp" data-wa-link href="#" target="_blank" rel="noopener">Open WhatsApp</a>
  </div>
</div>""" % {"intro": intro_text, "wa": PHONE_WA, "services": service_options, "rp": rp}

def gen_book_appointment():
    rp = "../"
    body = """
<section class="page-hero book-bg">
  <div class="wrap">
    %(crumb)s
    <h1>Book an Appointment</h1>
    <p>Fill in the form below, or simply call / WhatsApp us directly.</p>
  </div>
</section>
<section class="bg-alt">
  <div class="wrap" style="max-width:640px;">
    %(form)s
    <div class="text-center" style="margin-top:24px;">
      <a class="btn btn-outline" href="tel:%(tel)s"><i class="fa-solid fa-phone"></i> Or call %(phone)s directly</a>
    </div>
  </div>
</section>""" % {
        "crumb": breadcrumb_html([("Home", ""), ("Book Appointment", "")], rp),
        "form": appointment_form_html(rp, "Prefer to book online?"), "tel": PHONE_TEL, "phone": PHONE_DISPLAY,
    }
    html = base_page(1, "Book Appointment | Dentocare Dental Clinic", "Book your appointment at Dentocare Dental Clinic, Junwani, Bhilai. Call, WhatsApp or use our quick booking form.", None, body, use_hot=True,
                      search_meta="Appointment booking page for a dental clinic with a form (name, phone, treatment, preferred date/time, consent checkbox) that builds a pre-filled WhatsApp message on submit.")
    write_page("book-appointment", html)

gen_book_appointment()
print("Book appointment page generated")

# ================================================================ CONTACT ===
def gen_contact():
    rp = "../"
    body = """
<section class="page-hero">
  <div class="wrap">
    %(crumb)s
    <h1>Visit Dentocare Dental Clinic</h1>
  </div>
</section>
<section class="bg-alt">
  <div class="wrap contact-grid">
    <div>
      <ul class="info-list">
        <li><span class="icon"><i class="fa-solid fa-location-dot"></i></span><div><strong>Address</strong><br>%(addr)s</div></li>
        <li><span class="icon"><i class="fa-regular fa-clock"></i></span><div><strong>Timings</strong><br>Mon&ndash;Sat: 10:00 AM&ndash;1:00 PM &amp; 5:00 PM&ndash;8:30 PM<br><span class="footer-note">Sunday hours: please call to confirm</span></div></li>
        <li><span class="icon"><i class="fa-solid fa-phone"></i></span><div><strong>Phone</strong><br><a href="tel:%(tel)s">%(phone)s</a> / <a href="tel:%(alt_tel)s">%(alt_phone)s</a></div></li>
        <li><span class="icon"><i class="fa-brands fa-whatsapp"></i></span><div><strong>WhatsApp</strong><br><a href="https://wa.me/%(wa)s" target="_blank" rel="noopener">%(phone)s</a></div></li>
        <li><span class="icon"><i class="fa-solid fa-envelope"></i></span><div><strong>Email</strong><br><a href="mailto:%(email)s">%(email)s</a></div></li>
      </ul>
      <a class="btn btn-outline" href="%(maps)s" target="_blank" rel="noopener"><i class="fa-solid fa-map"></i> Open in Google Maps</a>
      <div class="social-row" style="margin-top:18px;">
        <a href="%(ig)s" target="_blank" rel="noopener" style="background:var(--teal-100);color:var(--teal-700);" aria-label="Instagram"><i class="fa-brands fa-instagram"></i></a>
        <a href="%(fb)s" target="_blank" rel="noopener" style="background:var(--teal-100);color:var(--teal-700);" aria-label="Facebook"><i class="fa-brands fa-facebook"></i></a>
        <a href="%(yt)s" target="_blank" rel="noopener" style="background:var(--teal-100);color:var(--teal-700);" aria-label="YouTube"><i class="fa-brands fa-youtube"></i></a>
      </div>
    </div>
    %(form)s
  </div>
</section>""" % {
        "crumb": breadcrumb_html([("Home", ""), ("Contact", "")], rp),
        "addr": ADDRESS_LINE, "tel": PHONE_TEL, "phone": PHONE_DISPLAY, "wa": PHONE_WA, "email": EMAIL,
        "alt_tel": ALT_PHONE_TEL, "alt_phone": ALT_PHONE_DISPLAY,
        "maps": maps_link(CLINIC_NAME + " Junwani Bhilai"), "ig": SOCIAL["instagram"], "fb": SOCIAL["facebook"], "yt": SOCIAL["youtube"],
        "form": appointment_form_html(rp, "Send us a message and we&rsquo;ll get back to you."),
    }
    html = base_page(1, "Contact Dentocare Dental Clinic | Junwani, Bhilai", "Contact Dentocare Dental Clinic, Junwani, Bhilai: address, phone, WhatsApp, email, map and a quick appointment form.", None, body, use_hot=True,
                      schema_objs=[{
                          "@context": "https://schema.org", "@type": "MedicalClinic", "name": CLINIC_NAME,
                          "telephone": PHONE_TEL, "email": EMAIL,
                          "address": {"@type": "PostalAddress", "streetAddress": "A16, Chouhan Town, Junwani", "addressLocality": "Bhilai", "addressRegion": "Chhattisgarh", "postalCode": "490020", "addressCountry": "IN"},
                      }],
                      search_meta="Contact page for a Bhilai dental clinic with address, phone, WhatsApp, email, social links, a Google Maps button and an appointment request form.")
    write_page("contact", html)

gen_contact()
print("Contact page generated")

# =================================================================== BLOG ===
BLOG_COVERS = {
    "braces-lagwane-ki-sahi-umar-kya-hai": "blog-braces-lagwane-ki-sahi-umar.webp",
    "clear-aligners-vs-braces-kya-chunein": "blog-clear-aligners-vs-braces.webp",
    "durg-bhilai-mein-braces-ki-cost-kitni-hoti-hai": "blog-braces-cost-durg-bhilai.webp",
    "root-canal-treatment-ka-kharcha-durg-bhilai": "blog-root-canal-cost-durg-bhilai.webp",
    "dental-implants-durg-bhilai-guide": "blog-dental-implants-durg-bhilai.webp",
    "teeth-whitening-ghar-ya-clinic-durg-bhilai": "blog-teeth-whitening-home-vs-clinic.webp",
    "bachchon-ka-pehla-dental-checkup-durg-bhilai": "blog-bachchon-pehla-checkup.webp",
    "masudo-se-khoon-aana-gum-disease-durg-bhilai": "blog-bleeding-gums-gum-disease.webp",
    "dentures-vs-dental-implants-durg-bhilai": "blog-dentures-vs-implants.webp",
    "wisdom-tooth-dard-durg-bhilai-kab-nikalwayein": "blog-wisdom-tooth-pain.webp",
    "smile-makeover-cosmetic-dentistry-durg-bhilai": "blog-smile-makeover-cosmetic.webp",
    "dental-emergency-durg-bhilai-kya-karein": "blog-dental-emergency.webp",
}

def gen_blog():
    rp = "../"
    cards = ""
    for p in BLOG_POSTS:
        cover = BLOG_COVERS.get(p["slug"])
        thumb = ('<img src="%simages/%s" alt="%s" loading="lazy">' % (rp, cover, p["title"])) if cover else '<i class="fa-regular fa-newspaper"></i>'
        cards += """<div class="blog-card">
  <div class="blog-thumb">%s</div>
  <div class="blog-card-body">
    <div class="blog-date">%s</div>
    <h3>%s</h3>
    <p>%s</p>
    <a class="card-link" href="%s/">Read more <i class="fa-solid fa-arrow-right"></i></a>
  </div>
</div>""" % (thumb, p["date"], p["title"], p["excerpt"], p["slug"])

    body = """
<section class="page-hero" id="blogHero">
  <div class="wrap">
    %s
    <h1>Dentocare Blog</h1>
    <p>Dental health articles in Hindi &amp; English, written around the questions patients actually ask us.</p>
  </div>
</section>
<section class="bg-alt" id="blogStaticSection">
  <div class="wrap">
    <div class="grid grid-3">%s</div>
  </div>
</section>
<section id="moreUpdatesSection" style="display:none;">
  <div class="wrap">
    <div class="section-head"><h2>More Updates from the Clinic</h2></div>
    <div class="grid grid-3" id="dynamicBlogGrid"></div>
  </div>
</section>
<section class="bg-alt" id="singlePostSection" style="display:none;">
  <div class="wrap blog-article">
    <button id="backToBlogBtn" class="btn btn-outline btn-sm" type="button">&larr; Back to all posts</button>
    <div class="blog-date text-center" id="singlePostDate" style="margin-top:18px;"></div>
    <h1 class="text-center" id="singlePostTitle"></h1>
    <div id="singlePostBody"></div>
  </div>
</section>
<script type="module">
(function(){
  var grid = document.getElementById('dynamicBlogGrid');
  var moreSec = document.getElementById('moreUpdatesSection');
  var postsCache = {};

  function escapeHtml(s){
    return String(s).replace(/[&<>"']/g, function(c){
      return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];
    });
  }

  function renderCard(id, post){
    var card = document.createElement('div');
    card.className = 'blog-card';
    var thumb = document.createElement('div');
    thumb.className = 'blog-thumb';
    thumb.innerHTML = '<i class="fa-regular fa-newspaper"></i>';
    var bodyEl = document.createElement('div');
    bodyEl.className = 'blog-card-body';
    var dateEl = document.createElement('div');
    dateEl.className = 'blog-date';
    dateEl.textContent = post.date || '';
    var h3 = document.createElement('h3');
    h3.textContent = post.title || '';
    var p = document.createElement('p');
    p.textContent = post.excerpt || '';
    var a = document.createElement('a');
    a.className = 'card-link';
    a.href = '#' + id;
    a.textContent = 'Read more ';
    var icon = document.createElement('i');
    icon.className = 'fa-solid fa-arrow-right';
    a.appendChild(icon);
    bodyEl.appendChild(dateEl); bodyEl.appendChild(h3); bodyEl.appendChild(p); bodyEl.appendChild(a);
    card.appendChild(thumb); card.appendChild(bodyEl);
    return card;
  }

  function showSinglePost(id){
    var post = postsCache[id];
    if (!post) return false;
    document.getElementById('blogHero').style.display = 'none';
    document.getElementById('blogStaticSection').style.display = 'none';
    moreSec.style.display = 'none';
    document.getElementById('singlePostDate').textContent = post.date || '';
    document.getElementById('singlePostTitle').textContent = post.title || '';
    var bodyWrap = document.getElementById('singlePostBody');
    bodyWrap.innerHTML = '';
    (post.body || '').split(/\\n\\s*\\n/).forEach(function(para){
      if (!para.trim()) return;
      var p = document.createElement('p');
      p.textContent = para.trim();
      bodyWrap.appendChild(p);
    });
    document.getElementById('singlePostSection').style.display = '';
    window.scrollTo(0, 0);
    return true;
  }

  function showList(){
    document.getElementById('blogHero').style.display = '';
    document.getElementById('blogStaticSection').style.display = '';
    document.getElementById('singlePostSection').style.display = 'none';
    if (Object.keys(postsCache).length) moreSec.style.display = '';
  }

  document.getElementById('backToBlogBtn').addEventListener('click', function(){
    history.replaceState(null, '', location.pathname);
    showList();
  });

  window.addEventListener('hashchange', function(){
    var id = location.hash.replace('#', '');
    if (id && postsCache[id]) showSinglePost(id); else showList();
  });

  function afterPostsLoaded(count){
    if (count) moreSec.style.display = '';
    var id = location.hash.replace('#', '');
    if (id) showSinglePost(id);
  }

  (async function(){
    // Claude artifact link: posts written via the owner's admin panel there.
    try {
      if (window.claude && window.claude.use) {
        var db = await window.claude.use('db');
        if (db) {
          var snap = await db.collection('blogPosts').where('status', '==', 'published').orderBy('date', 'desc').get();
          snap.docs.forEach(function(doc){
            var post = doc.data();
            postsCache[doc.id] = post;
            grid.appendChild(renderCard(doc.id, post));
          });
          afterPostsLoaded(snap.docs.length);
          return;
        }
      }
    } catch (e) { /* fall through to the self-hosted API below */ }

    // Self-hosted (Vercel) copy: posts written via the password-gated admin panel.
    try {
      var r = await fetch('/api/posts');
      if (!r.ok) return;
      var data = await r.json();
      (data.posts || []).forEach(function(post){
        postsCache[post.slug] = post;
        grid.appendChild(renderCard(post.slug, post));
      });
      afterPostsLoaded((data.posts || []).length);
    } catch (e) { /* API unavailable for this viewer -- static posts above still show */ }
  })();
})();
</script>""" % (breadcrumb_html([("Home", ""), ("Blog", "")], rp), cards)
    html = base_page(1, "Blog | Dentocare Dental Clinic", "Dental health articles from Dentocare Dental Clinic, Junwani, Bhilai, in Hindi and English.", None, body,
                      search_meta="Blog index page for a dental clinic listing bilingual Hindi/English articles as cards, each linking to a full post; signed-in team members' posts published from the admin dashboard also appear here.")
    write_page("blog", html)

    for p in BLOG_POSTS:
        rp2 = "../../"
        article_body = p["body"] % {"reviewed": reviewed_box(rp2)}
        cover = BLOG_COVERS.get(p["slug"])
        cover_html = ('<img class="blog-cover" src="%simages/%s" alt="%s" width="1100" height="478" loading="eager">' % (rp2, cover, p["title"])) if cover else ""
        body2 = """
<section class="page-hero">
  <div class="wrap">
    %(crumb)s
  </div>
</section>
<section class="bg-alt">
  <div class="wrap blog-article">
    %(cover)s
    <div class="blog-date text-center">%(date)s</div>
    <h1 class="text-center">%(title)s</h1>
    %(article)s
  </div>
</section>
<section>
  <div class="wrap cta-band">
    <h2>Book an assessment</h2>
    <div class="btn-row">
      <a class="btn btn-primary btn-lg" href="%(rp)sbook-appointment/"><i class="fa-regular fa-calendar-check"></i> Book Appointment</a>
      <a class="btn btn-whatsapp btn-lg" href="https://wa.me/%(wa)s" target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp"></i> WhatsApp Us</a>
    </div>
  </div>
</section>""" % {
            "crumb": breadcrumb_html([("Home", ""), ("Blog", "blog/"), (p["title"], "")], rp2),
            "date": p["date"], "title": p["title"], "article": article_body, "rp": rp2, "wa": PHONE_WA, "cover": cover_html,
        }
        html2 = base_page(2, p["title"] + " | Dentocare Blog", p["meta"], None, body2,
                           schema_objs=[{
                               "@context": "https://schema.org", "@type": "Article",
                               "headline": p["title"], "datePublished": p["date"],
                               "author": {"@type": "Person", "name": "Dr. Shashank Katiyar"},
                               "publisher": {"@type": "MedicalClinic", "name": CLINIC_NAME},
                           }],
                           search_meta="Bilingual Hindi/English blog article from a dental clinic answering a specific patient question, with a medically-reviewed note and a booking call-to-action.")
        write_page("blog/%s" % p["slug"], html2)

gen_blog()
print("Blog generated")

# ========================================================= LEGAL PAGES =====
def gen_legal():
    rp = "../"

    privacy_body = """
<section class="page-hero">
  <div class="wrap">
    %(crumb)s
    <h1>Privacy Notice</h1>
    <p class="footer-note">Last updated: %(today)s</p>
  </div>
</section>
<section class="bg-alt">
  <div class="wrap" style="max-width:780px;">
    <p><strong>This is a draft privacy notice for review by the clinic and a lawyer before publishing it live.</strong> Dentocare Dental Clinic (&ldquo;we&rdquo;, &ldquo;us&rdquo;) is the Data Fiduciary for personal data collected through this website, under India&rsquo;s Digital Personal Data Protection Act, 2023.</p>

    <h2>What we collect</h2>
    <ul>
      <li>Name and phone number, when you use an appointment or contact form</li>
      <li>Messages you send us on WhatsApp or by phone</li>
      <li>Basic website usage data (pages visited), if analytics cookies are accepted</li>
    </ul>
    <p>We ask only for what a form needs. We do not ask for your Aadhaar number, full medical history or home address through this website.</p>

    <h2>Why we collect it</h2>
    <ul>
      <li>To respond to your appointment request or query</li>
      <li>To contact you about your visit (reminders, follow-up)</li>
      <li>To improve this website, where you have accepted analytics cookies</li>
    </ul>

    <h2>Who we share it with</h2>
    <p>We may share limited data with our website hosting provider, our WhatsApp/communication tool, and Google (for analytics, if accepted). We do not sell your data.</p>

    <h2>How long we keep it</h2>
    <p>Website enquiry details (name, phone, message) are kept for a limited period &mdash; around 12 months &mdash; and then deleted, unless you go on to become a patient, in which case your clinical records are kept according to the clinic&rsquo;s medical record-keeping policy, separately from website form data.</p>

    <h2>Your rights</h2>
    <p>You can ask us to tell you what data we hold about you, correct it, or delete it. To do this, email our Grievance Officer below or message us on WhatsApp &mdash; it is as easy to withdraw consent as it was to give it.</p>

    <h2>Children&rsquo;s data</h2>
    <p>For appointments for a child under 18, we collect the parent/guardian&rsquo;s name and consent, not the child&rsquo;s own contact details. We do not run targeted advertising or tracking aimed at children.</p>

    <h2>Before/after photos &amp; testimonials</h2>
    <p>We publish a patient&rsquo;s photo, face or name only with their written consent, and we remove it promptly if that consent is withdrawn.</p>

    <h2>Security</h2>
    <p>This website is served over HTTPS. Form submissions are not stored on a public database; appointment requests generated through this prototype are sent directly to our WhatsApp number.</p>

    <h2>Grievance Officer</h2>
    <p><span class="pending-pill">Name &amp; direct email to be added</span> &mdash; until then, contact us at <a href="mailto:%(email)s">%(email)s</a>. We aim to respond to any complaint within 90 days.</p>

    <h2>Data breach</h2>
    <p>If a data breach affecting your personal data occurs, we will inform the Data Protection Board of India and affected patients as required by law.</p>

    <p class="footer-note">This notice reflects the Digital Personal Data Protection Act, 2023 and its Rules notified in November 2025. Please have this reviewed by a lawyer before the website goes live, and update it once the clinic confirms the Grievance Officer&rsquo;s details.</p>
  </div>
</section>""" % {"crumb": breadcrumb_html([("Home", ""), ("Privacy Policy", "")], rp), "today": TODAY, "email": EMAIL}
    html = base_page(1, "Privacy Policy | Dentocare Dental Clinic", "Privacy notice for Dentocare Dental Clinic's website, covering what data we collect, why, and your rights under the DPDP Act, 2023.", None, privacy_body,
                      search_meta="Draft privacy notice for a dental clinic website, explaining data collection, retention, children's data and patient rights under India's DPDP Act, marked for legal review before going live.")
    write_page("privacy-policy", html)

    terms_body = """
<section class="page-hero">
  <div class="wrap">
    %(crumb)s
    <h1>Terms of Use</h1>
    <p class="footer-note">Last updated: %(today)s</p>
  </div>
</section>
<section class="bg-alt">
  <div class="wrap" style="max-width:780px;">
    <p><strong>Draft terms &mdash; for review before launch.</strong></p>
    <h2>About this website</h2>
    <p>This website provides general information about Dentocare Dental Clinic and its services. It is not a substitute for an in-person dental examination or professional medical advice.</p>
    <h2>Appointments</h2>
    <p>Submitting a form on this site sends an enquiry to our WhatsApp number; it does not guarantee a confirmed appointment slot until we reply to confirm.</p>
    <h2>Accuracy of information</h2>
    <p>We try to keep treatment information, timings and OPD schedules accurate and up to date, but please confirm by phone or WhatsApp before travelling, especially for OPD city visits.</p>
    <h2>Intellectual property</h2>
    <p>Logos, photos and content on this site belong to Dentocare Dental Clinic unless stated otherwise, and may not be copied without permission.</p>
    <h2>Contact</h2>
    <p>Questions about these terms can be sent to <a href="mailto:%(email)s">%(email)s</a>.</p>
  </div>
</section>""" % {"crumb": breadcrumb_html([("Home", ""), ("Terms of Use", "")], rp), "today": TODAY, "email": EMAIL}
    html = base_page(1, "Terms of Use | Dentocare Dental Clinic", "Terms of use for the Dentocare Dental Clinic website.", None, terms_body,
                      search_meta="Draft terms-of-use page for a dental clinic website.")
    write_page("terms", html)

    cookie_body = """
<section class="page-hero">
  <div class="wrap">
    %(crumb)s
    <h1>Cookie Policy</h1>
    <p class="footer-note">Last updated: %(today)s</p>
  </div>
</section>
<section class="bg-alt">
  <div class="wrap" style="max-width:780px;">
    <h2>Essential cookies</h2>
    <p>Used to remember your cookie choice itself, and basic site functionality. These cannot be switched off and do not identify you personally.</p>
    <h2>Analytics cookies (optional)</h2>
    <p>If you accept, we use analytics cookies to understand which pages are useful, so we can improve the site. These only run after you accept the cookie banner, and you can withdraw acceptance any time by clearing your browser&rsquo;s site data.</p>
    <h2>No advertising cookies for children</h2>
    <p>We do not use advertising or tracking cookies aimed at children.</p>
    <h2>Managing cookies</h2>
    <p>Use the cookie banner shown on your first visit, or your browser settings, to accept or reject non-essential cookies.</p>
  </div>
</section>""" % {"crumb": breadcrumb_html([("Home", ""), ("Cookie Policy", "")], rp), "today": TODAY}
    html = base_page(1, "Cookie Policy | Dentocare Dental Clinic", "Cookie policy for the Dentocare Dental Clinic website: essential and optional analytics cookies.", None, cookie_body,
                      search_meta="Cookie policy page for a dental clinic website explaining essential vs optional analytics cookies.")
    write_page("cookie-policy", html)

gen_legal()
print("Legal pages generated")

# ============================================= SEO / GEO: SITEMAP & ROBOTS ===
def gen_seo_files():
    import datetime
    page_paths = []
    for dirpath, dirnames, filenames in os.walk(DIST):
        if "index.html" not in filenames:
            continue
        rel = os.path.relpath(dirpath, DIST)
        if rel.startswith("admin"):
            continue  # private tool, not for public search/LLM indexing
        page_paths.append("" if rel == "." else rel.replace(os.sep, "/") + "/")
    page_paths.sort()

    today = datetime.date.today().isoformat()
    url_entries = "".join(
        "  <url>\n    <loc>https://%s/%s</loc>\n    <lastmod>%s</lastmod>\n  </url>\n" % (SITE, p, today)
        for p in page_paths
    )
    sitemap = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
%s</urlset>
""" % url_entries
    with open(os.path.join(DIST, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap)

    robots = """User-agent: *
Allow: /
Disallow: /admin/

# AI / LLM answer-engine crawlers (allowed for GEO: ChatGPT, Claude, Perplexity, Google AI)
User-agent: GPTBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: anthropic-ai
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: CCBot
Allow: /

Sitemap: https://%s/sitemap.xml
""" % SITE
    with open(os.path.join(DIST, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots)

    llms_txt = """# Dentocare Dental Clinic

> Family dental clinic in Junwani, Bhilai, Chhattisgarh, India. Specialises in braces & clear aligners (orthodontics) and general/cosmetic dentistry for the whole family. Serves patients from Bhilai, Durg and across Chhattisgarh (via orthodontic OPD in several towns).

## Doctors
- Dr. Shashank Katiyar — BDS, MDS (Orthodontics & Dentofacial Orthopaedics), 12+ years experience, registered with the Chhattisgarh Dental Council (reg. no. CGDC/17/PG/265).
- Dr. Lovepreet Katiyar — BDS, Cosmetic Dental Surgeon, 9+ years experience, registered with the Chhattisgarh Dental Council (reg. no. CGDC/G/17/2556).

## Key pages
- [Home](https://%(site)s/): overview, speciality, services, doctors, clinic photos, OPD cities, reviews, FAQ, appointment form.
- [About Us](https://%(site)s/about/): clinic story, credentials, registration numbers, why-choose-us, service area, doctor profiles, FAQ.
- [Services](https://%(site)s/services/): all dental treatments offered.
- [Braces & Aligners](https://%(site)s/braces-aligners-bhilai/): orthodontic speciality hub (clear aligners, metal braces, ceramic braces).
- [Blog](https://%(site)s/blog/): patient-education articles in Hinglish about dental topics relevant to Durg-Bhilai.
- [Orthodontic OPD](https://%(site)s/opd/): towns across Chhattisgarh where Dr. Shashank Katiyar holds OPD consultations.
- [Book Appointment](https://%(site)s/book-appointment/): online appointment request form.
- [Contact](https://%(site)s/contact/): address, map, phone, timings.

## Location
A16, Chouhan Town, Junwani, Bhilai, Chhattisgarh 490020, India.
""" % {"site": SITE}
    with open(os.path.join(DIST, "llms.txt"), "w", encoding="utf-8") as f:
        f.write(llms_txt)

    print("Generated sitemap.xml, robots.txt, llms.txt (%d URLs)" % len(page_paths))

gen_seo_files()
print("\\nALL PAGES GENERATED")
