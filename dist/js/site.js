// Dentocare site behaviour
(function(){
  "use strict";

  // Mobile nav toggle
  var toggle = document.getElementById('navToggle');
  var nav = document.getElementById('mainNav');
  if (toggle && nav) {
    toggle.addEventListener('click', function(){
      var isOpen = nav.classList.toggle('open');
      toggle.classList.toggle('active', isOpen);
      toggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
    });
    nav.querySelectorAll('a').forEach(function(a){
      a.addEventListener('click', function(){
        nav.classList.remove('open');
        toggle.classList.remove('active');
        toggle.setAttribute('aria-expanded', 'false');
      });
    });
  }

  // Prevent same-day bookings: date fields must be at least 1 day ahead
  document.querySelectorAll('input[type="date"]').forEach(function(d){
    var min = new Date();
    min.setDate(min.getDate() + 1);
    d.min = min.toISOString().slice(0,10);
  });

  // FAQ accordion
  document.querySelectorAll('.faq-item').forEach(function(item){
    var q = item.querySelector('.faq-q');
    if (!q) return;
    q.addEventListener('click', function(){
      var wasOpen = item.classList.contains('open');
      item.parentElement.querySelectorAll('.faq-item').forEach(function(i){ i.classList.remove('open'); });
      if (!wasOpen) item.classList.add('open');
    });
  });

  // Google Tag Manager (analytics), loaded only once the user accepts the cookie banner.
  function loadAnalytics(){
    if (window.__dentocareGtmLoaded) return;
    window.__dentocareGtmLoaded = true;
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({ 'gtm.start': new Date().getTime(), event: 'gtm.js' });
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtm.js?id=GTM-PRX3W2KP';
    document.head.appendChild(s);
  }

  // Cookie banner
  try {
    var banner = document.getElementById('cookieBanner');
    var choice = localStorage.getItem('dentocare_cookie_choice');
    if (choice === 'accepted') { loadAnalytics(); }
    if (banner) {
      if (!choice) { banner.hidden = false; }
      var accept = document.getElementById('cookieAccept');
      var reject = document.getElementById('cookieReject');
      if (accept) accept.addEventListener('click', function(){
        localStorage.setItem('dentocare_cookie_choice', 'accepted');
        banner.hidden = true;
        loadAnalytics();
      });
      if (reject) reject.addEventListener('click', function(){
        localStorage.setItem('dentocare_cookie_choice', 'rejected');
        banner.hidden = true;
      });
    }
  } catch (e) { /* localStorage unavailable; banner stays hidden by default is fine */ }

  // Site-wide offer/announcement banner, set from the admin panel.
  (function(){
    var box = document.getElementById('offerBanner');
    if (!box) return;
    var textEl = document.getElementById('offerBannerText');
    var linkEl = document.getElementById('offerBannerLink');
    var imageEl = document.getElementById('offerBannerImage');
    var closeBtn = document.getElementById('offerBannerClose');

    function show(data){
      if (!data || !data.active || !data.text) return;
      var dismissKey = 'dc_offer_dismissed_' + (data.updatedAt || data.text);
      try { if (localStorage.getItem(dismissKey)) return; } catch (e) {}
      if (data.image && imageEl) {
        imageEl.src = data.image;
        imageEl.alt = data.text;
        imageEl.style.display = '';
        box.classList.add('has-full-image');
        textEl.style.display = 'none';
        linkEl.style.display = 'none';
        if (data.link) {
          imageEl.style.cursor = 'pointer';
          imageEl.addEventListener('click', function(){ window.location.href = data.link; });
        }
      } else {
        textEl.textContent = data.text;
        if (data.link) { linkEl.href = data.link; linkEl.style.display = ''; }
      }
      box.style.display = '';
      if (closeBtn) closeBtn.addEventListener('click', function(){
        box.style.display = 'none';
        try { localStorage.setItem(dismissKey, '1'); } catch (e) {}
      });
    }

    (async function(){
      try {
        if (window.claude && window.claude.use) {
          var db = await window.claude.use('db');
          if (db) {
            var doc = await db.doc('settings/announcement').get();
            var exists = doc && (typeof doc.exists === 'function' ? doc.exists() : doc.exists);
            if (exists) { show(doc.data()); return; }
          }
        }
      } catch (e) { /* fall through to the self-hosted API below */ }

      try {
        var r = await fetch('/api/announcement');
        if (!r.ok) return;
        var data = await r.json();
        show(data);
      } catch (e) { /* API unavailable for this viewer */ }
    })();
  })();

  // Header shadow on scroll
  var header = document.getElementById('siteHeader');
  if (header) {
    window.addEventListener('scroll', function(){
      header.style.boxShadow = window.scrollY > 10 ? '0 6px 20px rgba(13,59,68,.12)' : '0 2px 10px rgba(13,59,68,.06)';
    });
  }

  // Show the "Clinic Admin Panel" footer link only to the signed-in owner.
  (function(){
    var link = document.getElementById('adminLink');
    if (!link || !window.claude || !window.claude.use) return;
    window.claude.use('user').then(function(user){
      if (!user) return false;
      return user.isOwner();
    }).then(function(isOwner){
      if (isOwner) link.style.display = '';
    }).catch(function(){ /* not signed in, or capability unavailable here */ });
  })();

  // Best-effort: also log a submitted form into the admin dashboard, so the
  // clinic has a record beyond the WhatsApp message. Two storage backends are
  // tried, whichever is available on this deployment -- neither failing stops
  // the WhatsApp message above, which is what actually notifies the clinic.
  function logBookingToDb(fields, formName){
    // Claude artifact link: Claude's own built-in database (owner/editor only).
    try {
      if (window.claude && window.claude.use) {
        window.claude.use('db').then(function(db){
          if (!db) return;
          var id = 'b' + Date.now().toString(36) + Math.random().toString(36).slice(2, 7);
          return db.doc('bookings/' + id).set({
            fields: fields,
            form: formName || 'unknown',
            page: location.pathname,
            status: 'new',
            submittedAt: new Date().toISOString()
          });
        }).catch(function(){});
      }
    } catch (e) { /* capability unavailable in this view */ }

    // Self-hosted (Vercel) copy: our own /api/bookings serverless endpoint.
    try {
      fetch('/api/bookings', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ fields: fields, form: formName || 'unknown', page: location.pathname })
      }).catch(function(){});
    } catch (e) { /* fetch unavailable or endpoint not deployed here */ }
  }

  // Generic appointment/contact form -> builds a prefilled WhatsApp message
  // (this is what every visitor actually uses to reach the clinic) and,
  // best-effort, logs a copy to the admin dashboard for the clinic team.
  document.querySelectorAll('form[data-wa-form]').forEach(function(form){
    form.addEventListener('submit', function(e){
      e.preventDefault();
      var consent = form.querySelector('[data-consent]');
      if (consent && !consent.checked) {
        consent.closest('.consent-row').style.outline = '2px solid #d63d85';
        consent.focus();
        return;
      }
      var parts = [];
      var fields = {};
      form.querySelectorAll('[data-wa-field]').forEach(function(field){
        var label = field.getAttribute('data-wa-field');
        var val = field.value && field.value.trim();
        if (val) { parts.push(label + ': ' + val); fields[label] = val; }
      });
      var phone = form.getAttribute('data-wa-phone') || '917000875600';
      var intro = form.getAttribute('data-wa-intro') || 'Hello Dentocare, I would like to book an appointment.';
      var message = intro + '\n' + parts.join('\n');
      var url = 'https://wa.me/' + phone + '?text=' + encodeURIComponent(message);

      logBookingToDb(fields, form.getAttribute('data-wa-form-name') || document.title);

      var successBox = form.parentElement.querySelector('.form-success');
      if (successBox) {
        successBox.classList.add('show');
        var link = successBox.querySelector('[data-wa-link]');
        if (link) link.setAttribute('href', url);
      }
      window.open(url, '_blank', 'noopener');
    });
  });

  // Homepage hero banner slider (dc-slider): 5 slides, autoplay + dots + arrows
  var dcSlider = document.getElementById('heroCarousel');
  if (dcSlider) {
    var dcSlides = Array.prototype.slice.call(dcSlider.querySelectorAll('.dc-slide'));
    var dcDots = dcSlider.querySelector('.dc-dots');
    var dcI = 0, dcTimer;
    dcSlides.forEach(function (_, k) {
      var b = document.createElement('button');
      b.setAttribute('aria-label', 'Slide ' + (k + 1));
      b.onclick = function () { dcGo(k, true); };
      dcDots.appendChild(b);
    });
    function dcGo(k, user) {
      dcSlides[dcI].classList.remove('active');
      dcDots.children[dcI].classList.remove('active');
      dcI = (k + dcSlides.length) % dcSlides.length;
      dcSlides[dcI].classList.add('active');
      dcDots.children[dcI].classList.add('active');
      if (user) dcRestart();
    }
    function dcRestart() {
      clearInterval(dcTimer);
      if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
        dcTimer = setInterval(function () { dcGo(dcI + 1); }, 5000);
      }
    }
    var dcPrev = dcSlider.querySelector('.dc-prev');
    var dcNext = dcSlider.querySelector('.dc-next');
    if (dcPrev) dcPrev.onclick = function () { dcGo(dcI - 1, true); };
    if (dcNext) dcNext.onclick = function () { dcGo(dcI + 1, true); };
    dcGo(0);
    dcRestart();
  }
})();
