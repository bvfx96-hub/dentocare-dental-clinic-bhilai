#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, json, re

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")

SITE = "dentocarebhilai.in"
CLINIC_NAME = "Dentocare Dental Clinic"
PHONE_DISPLAY = "+91 70008 75600"
PHONE_TEL = "+917000875600"
PHONE_WA = "917000875600"
ALT_PHONE_DISPLAY = "+91 70002 10648"
ALT_PHONE_TEL = "+917000210648"
EMAIL = "bhilaidentocare@gmail.com"
ADDRESS_LINE = "A16, Chouhan Town, Junwani, Bhilai, Durg, Chhattisgarh 490020"
TODAY = "25 Dec 2026"

SOCIAL = {
    "instagram": "https://www.instagram.com/bhilaidentocare/",
    "facebook": "https://www.facebook.com/profile.php?id=61597657366582",
    "youtube": "https://www.youtube.com/@bhilaidentocare",
}

NAV = [
    ("Home", "/"),
    ("Braces & Aligners", "/braces-aligners-bhilai/"),
    ("Services", "/services/"),
    ("OPD Cities", "/opd/"),
    ("Doctors", "/about/"),
    ("Smile Gallery", "/smile-gallery/"),
    ("Blog", "/blog/"),
    ("Contact", "/contact/"),
]

OPD_CITIES = [
    ("Rajnandgaon", "rajnandgaon"),
    ("Balod", "balod"),
    ("Bemetara", "bemetara"),
    ("Khairagarh", "khairagarh"),
    ("Chhuikhadan", "chhuikhadan"),
    ("Dhamdha", "dhamdha"),
    ("Janjgir-Champa", "janjgir-champa"),
    ("Jagdalpur", "jagdalpur"),
]

def esc(s):
    return s

def maps_link(query):
    import urllib.parse
    return "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(query)

def wa_link(prefill):
    import urllib.parse
    return "https://wa.me/%s?text=%s" % (PHONE_WA, urllib.parse.quote(prefill))

HOT_RELOAD_SNIPPET = """<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script>"""

def base_page(path_depth, title, meta_desc, h_nocache, body_html, schema_objs=None, extra_head="", use_hot=False, search_meta=None):
    """path_depth: number of '../' needed to reach site root from this page's folder."""
    root_prefix = "../" * path_depth if path_depth else "./"
    schema_html = ""
    if schema_objs:
        for obj in schema_objs:
            schema_html += '<script type="application/ld+json">%s</script>\n' % json.dumps(obj, ensure_ascii=False, indent=2)
    nav_html = ""
    for label, href in NAV:
        nav_html += '<a href="%s%s">%s</a>\n' % (root_prefix, href.lstrip("/"), label)

    footer_opd = "".join('<a href="%sopd/%s/">%s</a>' % (root_prefix, slug, name) for name, slug in OPD_CITIES)

    search = search_meta or meta_desc
    return """<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>%(title)s</title>
<link rel="artifact-thumbnail" href="%(root)sthumb.jpg">
<meta name="claude:search" content="%(search)s">
<meta name="description" content="%(meta_desc)s">
<meta name="robots" content="index,follow">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(meta_desc)s">
<meta property="og:image" content="%(root)sthumb.jpg">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="%(root)simages/logo.webp">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@500;600;700;800&family=Inter:wght@400;500;600;700&family=Montserrat:wght@500;600;700;800;900&family=Mukta:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
<link rel="stylesheet" href="%(root)scss/style.css">
%(extra_head)s
%(schema)s
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>

<div class="top-strip-bar"></div>

<div class="offer-banner" id="offerBanner" style="display:none;">
  <div class="wrap offer-banner-inner">
    <span id="offerBannerText"></span>
    <a href="#" id="offerBannerLink" class="offer-banner-link" style="display:none;">Know more <i class="fa-solid fa-arrow-right"></i></a>
  </div>
  <button type="button" id="offerBannerClose" class="offer-banner-close" aria-label="Dismiss announcement">&times;</button>
</div>

<header class="site-header" id="siteHeader">
  <div class="wrap header-inner">
    <a href="%(root)s" class="brand">
      <img src="%(root)simages/logo.webp" alt="Dentocare Dental Clinic logo" width="46" height="46">
      <span class="brand-text">
        <strong>Dentocare</strong>
        <small>Healthy Smiles, Gentle Care</small>
      </span>
    </a>
    <nav class="main-nav" id="mainNav">
      %(nav)s
    </nav>
    <div class="header-cta">
      <a class="btn btn-ghost" href="tel:%(phone_tel)s"><i class="fa-solid fa-phone"></i> Call</a>
      <a class="btn btn-primary" href="%(root)sbook-appointment/">Book Appointment</a>
    </div>
    <button class="nav-toggle" id="navToggle" aria-label="Open menu" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>

<main id="main">
%(body)s
</main>

<a href="https://wa.me/%(phone_wa)s" class="wa-float" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">
  <i class="fa-brands fa-whatsapp"></i>
</a>

<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <a href="%(root)s" class="brand brand-footer">
        <img src="%(root)simages/logo.webp" alt="Dentocare Dental Clinic logo" width="40" height="40">
        <span class="brand-text">
          <strong>Dentocare</strong>
          <small>Healthy Smiles, Gentle Care</small>
        </span>
      </a>
      <p>Braces &amp; clear aligners specialist in Junwani, Bhilai &mdash; dentistry for the whole family, by an MDS Orthodontist and a Cosmetic Dental Surgeon.</p>
      <div class="social-row">
        <a href="%(ig)s" target="_blank" rel="noopener" aria-label="Instagram"><i class="fa-brands fa-instagram"></i></a>
        <a href="%(fb)s" target="_blank" rel="noopener" aria-label="Facebook"><i class="fa-brands fa-facebook"></i></a>
        <a href="%(yt)s" target="_blank" rel="noopener" aria-label="YouTube"><i class="fa-brands fa-youtube"></i></a>
      </div>
    </div>
    <div>
      <h3>Visit Us</h3>
      <p><i class="fa-solid fa-location-dot"></i> %(address)s</p>
      <p><i class="fa-regular fa-clock"></i> Mon&ndash;Sat: 10:00 AM&ndash;1:00 PM &amp; 5:00 PM&ndash;8:30 PM<br>
      <span class="footer-note">(Sunday hours &amp; holidays: please call to confirm)</span></p>
      <p><i class="fa-solid fa-phone"></i> <a href="tel:%(phone_tel)s">%(phone_display)s</a> / <a href="tel:%(alt_phone_tel)s">%(alt_phone_display)s</a></p>
      <p><i class="fa-solid fa-envelope"></i> <a href="mailto:%(email)s">%(email)s</a></p>
      <a class="btn btn-outline-light btn-sm" href="%(maps)s" target="_blank" rel="noopener"><i class="fa-solid fa-map"></i> View on Google Maps</a>
    </div>
    <div>
      <h3>Explore</h3>
      <a href="%(root)sbraces-aligners-bhilai/">Braces &amp; Aligners</a>
      <a href="%(root)sservices/">All Services</a>
      <a href="%(root)sblog/">Blog</a>
    </div>
    <div>
      <h3>Orthodontic OPD</h3>
      <a href="%(root)sopd/">All OPD Cities</a>
      <a href="%(root)sopd/rajnandgaon/">Rajnandgaon</a>
      <a href="%(root)sopd/jagdalpur/">Jagdalpur</a>
      <h3 class="mt">Legal</h3>
      <a href="%(root)sprivacy-policy/">Privacy Policy</a>
      <a href="%(root)sterms/">Terms of Use</a>
      <a href="%(root)scookie-policy/">Cookie Policy</a>
      <a href="%(root)sadmin/" id="adminLink" style="display:none;">Clinic Admin Panel</a>
    </div>
  </div>
  <div class="wrap footer-bottom">
    <p>&copy; 2026 Dentocare Dental Clinic, Junwani, Bhilai. All rights reserved.</p>
    <p class="footer-note">Promoted &amp; Managed by <a href="https://bdigify.com" target="_blank" rel="noopener" style="color:#eaf8fa;text-decoration:underline;">BVFX Digify</a></p>
  </div>
</footer>

<div class="cookie-banner" id="cookieBanner" hidden>
  <div class="wrap cookie-inner">
    <p>We use essential cookies to run this site, and optional analytics cookies to understand how it is used. Read our <a href="%(root)scookie-policy/">Cookie Policy</a>.</p>
    <div class="cookie-actions">
      <button class="btn btn-outline btn-sm" id="cookieReject">Reject</button>
      <button class="btn btn-primary btn-sm" id="cookieAccept">Accept</button>
    </div>
  </div>
</div>

<script src="%(root)sjs/site.js"></script>
%(hot)s
</body>
</html>""" % {
        "title": title,
        "search": search,
        "meta_desc": meta_desc,
        "root": root_prefix,
        "extra_head": extra_head,
        "schema": schema_html,
        "nav": nav_html,
        "phone_tel": PHONE_TEL,
        "phone_display": PHONE_DISPLAY,
        "phone_wa": PHONE_WA,
        "alt_phone_tel": ALT_PHONE_TEL,
        "alt_phone_display": ALT_PHONE_DISPLAY,
        "body": body_html,
        "ig": SOCIAL["instagram"],
        "fb": SOCIAL["facebook"],
        "yt": SOCIAL["youtube"],
        "address": ADDRESS_LINE,
        "email": EMAIL,
        "maps": maps_link(CLINIC_NAME + " Junwani Bhilai"),
        "footer_opd": footer_opd,
        "hot": HOT_RELOAD_SNIPPET if use_hot else "",
    }

def write_page(rel_path, html):
    full = os.path.join(DIST, rel_path, "index.html") if not rel_path.endswith(".html") else os.path.join(DIST, rel_path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)

def depth_of(rel_path):
    rel_path = rel_path.strip("/")
    if rel_path == "":
        return 0
    return len([p for p in rel_path.split("/") if p])

def breadcrumb_html(items, root_prefix):
    """items: list of (label, href) where href is site-root-relative like '' or 'services/'. Last item has no link."""
    parts = []
    for i, (label, href) in enumerate(items):
        if i == len(items) - 1:
            parts.append(label)
        else:
            parts.append('<a href="%s%s">%s</a>' % (root_prefix, href, label))
    return '<p class="breadcrumb">' + ' &rsaquo; '.join(parts) + '</p>'

def faq_block(faqs, heading="Frequently Asked Questions", eyebrow="FAQ"):
    items_html = ""
    schema_entities = []
    for q, a in faqs:
        items_html += """<div class="faq-item">
  <button class="faq-q" type="button">%s <i class="fa-solid fa-chevron-down"></i></button>
  <div class="faq-a"><p>%s</p></div>
</div>\n""" % (q, a)
        schema_entities.append({
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^<]+?>', '', a)}
        })
    html = """<section class="bg-alt">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow"><i class="fa-regular fa-circle-question"></i> %s</span>
      <h2>%s</h2>
    </div>
    <div style="max-width:800px;margin:0 auto;">
      %s
    </div>
  </div>
</section>""" % (eyebrow, heading, items_html)
    schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": schema_entities}
    return html, schema

def steps_html(steps):
    out = '<ul class="steps">'
    for title, desc in steps:
        out += '<li><h4>%s</h4><p>%s</p></li>' % (title, desc)
    out += '</ul>'
    return out

def service_schema(name, description, url, duration=None):
    obj = {
        "@context": "https://schema.org",
        "@type": "MedicalProcedure",
        "name": name,
        "description": description,
        "url": url,
        "provider": {"@type": "Dentist", "name": CLINIC_NAME, "url": "https://%s/" % SITE}
    }
    return obj

def reviewed_box(root_prefix):
    return """<div class="reviewed-box">
  <i class="fa-solid fa-user-doctor"></i>
  <div><strong>Medically reviewed by Dr. Shashank Katiyar, MDS (Orthodontics)</strong><br>
  Last updated: %s. Co-founder, Dentocare Dental Clinic, Junwani, Bhilai.</div>
</div>""" % TODAY

print("build.py loaded OK")
