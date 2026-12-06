/* Behaviour: language switching and contact form validation.
   Text is always inserted with textContent, never innerHTML. */
(function () {
  'use strict';

  var LANGS = ['kk', 'ru', 'en'];
  var STORAGE_KEY = 'lang';
  var CONTACT_EMAIL = 'khodjabergen@gmail.com';
  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  var MAX_MAILTO = 1800; // longer mailto: URLs are cut by some mail clients (review R-01)

  var current = 'en';
  var fieldErrors = { name: '', email: '', message: '' }; // field -> content key or ''
  var statusKey = '';

  if (typeof CONTENT !== 'object' || !CONTENT.en) { return; }

  function isLang(value) { return LANGS.indexOf(value) !== -1; }

  function t(key) {
    var dict = CONTENT[current] || CONTENT.en;
    if (typeof dict[key] === 'string') { return dict[key]; }
    return typeof CONTENT.en[key] === 'string' ? CONTENT.en[key] : '';
  }

  /* Order: ?lang= -> localStorage -> navigator.language (kk/ru) -> en */
  function detectLang() {
    try {
      var fromUrl = new URLSearchParams(window.location.search).get('lang');
      if (isLang(fromUrl)) { return fromUrl; }
    } catch (e) { /* ignore */ }
    try {
      var saved = window.localStorage.getItem(STORAGE_KEY);
      if (isLang(saved)) { return saved; }
    } catch (e) { /* storage blocked */ }
    var nav = String(navigator.language || '').toLowerCase().slice(0, 2);
    if (nav === 'kk' || nav === 'ru') { return nav; }
    return 'en';
  }

  function each(selector, fn) {
    var list = document.querySelectorAll(selector);
    for (var i = 0; i < list.length; i++) { fn(list[i]); }
  }

  function applyLang(lang) {
    current = isLang(lang) ? lang : 'en';
    document.documentElement.lang = current;

    // Keep the HTML default text if a key is missing (e.g. a stale cached content.js).
    each('[data-i18n]', function (el) {
      var text = t(el.getAttribute('data-i18n'));
      if (text) { el.textContent = text; }
    });
    each('[data-i18n-placeholder]', function (el) { el.setAttribute('placeholder', t(el.getAttribute('data-i18n-placeholder'))); });
    each('[data-i18n-aria]', function (el) { el.setAttribute('aria-label', t(el.getAttribute('data-i18n-aria'))); });
    each('[data-i18n-alt]', function (el) { el.setAttribute('alt', t(el.getAttribute('data-i18n-alt'))); });

    document.title = t('meta.title');
    var desc = document.querySelector('meta[name="description"]');
    if (desc) { desc.setAttribute('content', t('meta.description')); }

    each('[data-lang]', function (btn) {
      btn.setAttribute('aria-pressed', btn.getAttribute('data-lang') === current ? 'true' : 'false');
    });

    renderErrors();
    renderStatus();
  }

  function saveLang(lang, store) {
    if (store) {
      try { window.localStorage.setItem(STORAGE_KEY, lang); } catch (e) { /* storage blocked */ }
    }
    try {
      var url = new URL(window.location.href);
      url.searchParams.set('lang', lang);
      window.history.replaceState(null, '', url.toString());
    } catch (e) { /* e.g. file:// restrictions */ }
  }

  function setLang(lang) {
    if (!isLang(lang)) { return; }
    applyLang(lang);
    saveLang(lang, true);
  }

  /* ---------- Contact form ---------- */
  var form = document.getElementById('contact-form');
  var fields = form ? {
    name: form.elements.namedItem('name'),
    email: form.elements.namedItem('email'),
    message: form.elements.namedItem('message')
  } : null;
  var submitting = false;

  function validateField(name) {
    var value = fields[name].value.trim();
    var ok;
    if (name === 'name') { ok = value.length >= 2 && value.length <= 60; }
    else if (name === 'email') { ok = value.length <= 254 && EMAIL_RE.test(value); }
    else { ok = value.length >= 10 && value.length <= 1000; }
    fieldErrors[name] = ok ? '' : 'contact.err.' + name;
    return ok;
  }

  function renderErrors() {
    if (!fields) { return; }
    Object.keys(fields).forEach(function (name) {
      var input = fields[name];
      var box = document.getElementById(input.id + '-error');
      var key = fieldErrors[name];
      if (box) { box.textContent = key ? t(key) : ''; }
      if (key) { input.setAttribute('aria-invalid', 'true'); }
      else { input.removeAttribute('aria-invalid'); }
    });
  }

  function renderStatus() {
    var box = document.getElementById('cf-status');
    if (box) { box.textContent = statusKey ? t(statusKey) : ''; }
  }

  function onSubmit(event) {
    event.preventDefault();
    if (submitting) { return; }

    var order = ['name', 'email', 'message'];
    var firstBad = null;
    order.forEach(function (name) {
      if (!validateField(name) && !firstBad) { firstBad = name; }
    });
    renderErrors();

    if (firstBad) {
      statusKey = 'contact.status.invalid';
      renderStatus();
      fields[firstBad].focus();
      return;
    }

    submitting = true;
    var button = form.querySelector('button[type="submit"]');
    if (button) { button.disabled = true; }

    var body = fields.name.value.trim() + ' <' + fields.email.value.trim() + '>\n\n' + fields.message.value.trim();
    // The address is not %-encoded: some clients do not decode %40 (review R-02).
    var href = 'mailto:' + CONTACT_EMAIL +
      '?subject=' + encodeURIComponent(t('contact.mail.subject')) +
      '&body=' + encodeURIComponent(body);
    if (href.length > MAX_MAILTO) {
      submitting = false;
      if (button) { button.disabled = false; }
      statusKey = 'contact.status.toolong';
      renderStatus();
      return;
    }
    form.setAttribute('data-mailto', href);

    statusKey = 'contact.status.ok';
    renderStatus();
    window.location.href = href;

    window.setTimeout(function () {
      submitting = false;
      if (button) { button.disabled = false; }
    }, 2000);
  }

  function onInput(event) {
    var name = event.target && event.target.name;
    if (fields && fields[name] && fieldErrors[name]) {
      validateField(name);
      renderErrors();
    }
  }

  /* ---------- Init ---------- */
  each('[data-lang]', function (btn) {
    btn.addEventListener('click', function () { setLang(btn.getAttribute('data-lang')); });
  });

  if (form) {
    form.addEventListener('submit', onSubmit);
    form.addEventListener('input', onInput);
  }

  var initial = detectLang();
  applyLang(initial);
  // Rewrite the URL only if it already carries ?lang= (review R-12); store on click.
  if (window.location.search.indexOf('lang=') !== -1) { saveLang(initial, false); }
})();
