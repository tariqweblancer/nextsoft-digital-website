/* NextSoft Digital — production scripts. No global leaks, no innerHTML duplication. */
(function () {
  'use strict';
  var WA_NUMBER = '923453302216';

  /* ---------- Mobile menu ---------- */
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.getElementById('primary-nav');
  function closeMenu(returnFocus) {
    if (!nav || !toggle) { return; }
    nav.classList.remove('open');
    toggle.setAttribute('aria-expanded', 'false');
    if (returnFocus) { toggle.focus(); }
  }
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    /* Close when ANY part of a nav link is tapped (link text, icon or SVG). */
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a')) { closeMenu(false); }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { closeMenu(false); closeModal(); }
    });
    window.addEventListener('resize', function () {
      if (window.innerWidth > 900) { closeMenu(false); }
    });
  }

  /* ---------- Scroll reveal ---------- */
  var revealEls = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && revealEls.length) {
    var revealObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          revealObs.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    revealEls.forEach(function (el) { revealObs.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add('visible'); });
  }

  /* ---------- Animated counters (run when the stats section is visible) ---------- */
  var counters = document.querySelectorAll('[data-count]');
  if ('IntersectionObserver' in window && counters.length) {
    var countObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) { return; }
        var el = entry.target;
        countObs.unobserve(el);
        var target = parseInt(el.getAttribute('data-count'), 10);
        var suffix = el.getAttribute('data-suffix') || '';
        var start = null;
        var duration = 1200;
        function tick(ts) {
          if (!start) { start = ts; }
          var p = Math.min((ts - start) / duration, 1);
          var eased = 1 - Math.pow(1 - p, 3);
          el.textContent = Math.round(target * eased) + suffix;
          if (p < 1) { requestAnimationFrame(tick); }
        }
        requestAnimationFrame(tick);
      });
    }, { threshold: 0.4 });
    counters.forEach(function (el) { countObs.observe(el); });
  } else {
    counters.forEach(function (el) {
      el.textContent = el.getAttribute('data-count') + (el.getAttribute('data-suffix') || '');
    });
  }

  /* ---------- Portfolio filter ---------- */
  var filterBtns = document.querySelectorAll('.filter-btn');
  var workCards = document.querySelectorAll('.work-card');
  if (filterBtns.length && workCards.length) {
    filterBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        filterBtns.forEach(function (b) { b.setAttribute('aria-pressed', 'false'); });
        btn.setAttribute('aria-pressed', 'true');
        var cat = btn.getAttribute('data-filter');
        workCards.forEach(function (card) {
          var show = cat === 'all' || card.getAttribute('data-category') === cat;
          card.hidden = !show;
        });
      });
    });
  }

  /* ---------- Video / image modal ---------- */
  var modal = document.getElementById('media-modal');
  var modalVideo = modal ? modal.querySelector('video') : null;
  var modalImg = modal ? modal.querySelector('img') : null;
  var modalTitle = modal ? modal.querySelector('.modal-title') : null;
  var modalClose = modal ? modal.querySelector('.modal-close') : null;
  var lastOpener = null;

  function openModal(kind, src, poster, title, opener) {
    if (!modal) { return; }
    lastOpener = opener || null;
    if (kind === 'video') {
      if (modalImg) { modalImg.hidden = true; modalImg.removeAttribute('src'); }
      if (modalVideo) {
        modalVideo.hidden = false;
        modalVideo.setAttribute('src', src);
        if (poster) { modalVideo.setAttribute('poster', poster); }
        modalVideo.load();
        var playPromise = modalVideo.play();
        if (playPromise && playPromise.catch) { playPromise.catch(function () {}); }
      }
    } else {
      if (modalVideo) {
        modalVideo.pause();
        modalVideo.removeAttribute('src');
        modalVideo.load();
        modalVideo.hidden = true;
      }
      if (modalImg) { modalImg.hidden = false; modalImg.setAttribute('src', src); }
    }
    if (modalTitle) { modalTitle.textContent = title || ''; }
    modal.classList.add('open');
    document.body.style.overflow = 'hidden';
    if (modalClose) { modalClose.focus(); }
  }
  function closeModal() {
    if (!modal || !modal.classList.contains('open')) { return; }
    modal.classList.remove('open');
    document.body.style.overflow = '';
    if (modalVideo) {
      modalVideo.pause();
      modalVideo.removeAttribute('src');
      modalVideo.load();
    }
    if (modalImg) { modalImg.removeAttribute('src'); }
    if (window.location.hash && window.location.hash.indexOf('#reel-') === 0) {
      history.replaceState(null, '', window.location.pathname + window.location.search);
    }
    if (lastOpener) { lastOpener.focus(); lastOpener = null; }
  }
  if (modal) {
    modal.addEventListener('click', function (e) {
      if (e.target === modal) { closeModal(); }
    });
    if (modalClose) { modalClose.addEventListener('click', closeModal); }
  }
  document.querySelectorAll('.work-card').forEach(function (card) {
    card.addEventListener('click', function () {
      var kind = card.getAttribute('data-kind') || 'video';
      openModal(
        kind,
        card.getAttribute('data-src'),
        card.getAttribute('data-poster'),
        card.getAttribute('data-title'),
        card
      );
    });
  });
  /* Deep link: portfolio.html#reel-012 opens that reel in the player. */
  if (window.location.hash && window.location.hash.indexOf('#reel-') === 0) {
    var target = document.querySelector('.work-card[data-reel="' + window.location.hash.slice(1) + '"]');
    if (target) {
      setTimeout(function () {
        openModal('video', target.getAttribute('data-src'), target.getAttribute('data-poster'), target.getAttribute('data-title'), target);
      }, 300);
    }
  }

  /* ---------- FAQ accordion ---------- */
  document.querySelectorAll('.faq-item').forEach(function (item) {
    var btn = item.querySelector('.faq-q');
    var answer = item.querySelector('.faq-a');
    if (!btn || !answer) { return; }
    btn.addEventListener('click', function () {
      var open = item.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      answer.hidden = !open;
    });
  });

  /* ---------- Contact form: Formspree when configured, WhatsApp fallback ---------- */
  var form = document.getElementById('quote-form');
  if (form) {
    var status = document.getElementById('form-status');
    var statusLink = document.getElementById('form-status-link');
    function showStatus(type, msg, waUrl) {
      if (!status) { return; }
      status.className = 'form-status show ' + type;
      status.textContent = msg;
      if (waUrl && statusLink) {
        statusLink.setAttribute('href', waUrl);
        statusLink.hidden = false;
        status.appendChild(document.createTextNode(' '));
        status.appendChild(statusLink);
      } else if (statusLink) {
        statusLink.hidden = true;
      }
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = form.elements['name'].value.trim();
      var phone = form.elements['phone'].value.trim();
      var business = form.elements['business'].value.trim();
      var service = form.elements['service'].value;
      var message = form.elements['message'].value.trim();
      if (!name || !phone || !message) {
        showStatus('error', 'Please fill in your name, WhatsApp number and message before sending.');
        return;
      }
      var lines = [
        'Hello NextSoft Digital!',
        'Name: ' + name,
        'WhatsApp: ' + phone,
        'Business: ' + (business || '-'),
        'Service needed: ' + service,
        'Message: ' + message
      ];
      var waUrl = 'https://wa.me/' + WA_NUMBER + '?text=' + encodeURIComponent(lines.join('\n'));
      var action = form.getAttribute('action') || '';
      if (action.indexOf('PLACEHOLDER') !== -1 || action === '') {
        /* No Formspree form connected yet: send the enquiry through WhatsApp. */
        showStatus('success', 'Thank you, ' + name + '! Opening WhatsApp with your message — press send there and we will reply.', waUrl);
        var a = document.createElement('a');
        a.href = waUrl;
        a.target = '_blank';
        a.rel = 'noopener';
        document.body.appendChild(a);
        a.click();
        a.remove();
        return;
      }
      /* Formspree is configured: submit in the background, keep the user on the page. */
      var data = new FormData(form);
      fetch(action, { method: 'POST', body: data, headers: { 'Accept': 'application/json' } })
        .then(function (res) {
          if (res.ok) {
            showStatus('success', 'Thank you, ' + name + '! Your message has been sent. We will reply on WhatsApp shortly.');
            form.reset();
          } else {
            showStatus('error', 'Sorry — the message could not be sent. Please try again or message us directly on WhatsApp.', waUrl);
          }
        })
        .catch(function () {
          showStatus('error', 'Sorry — the message could not be sent. Please try again or message us directly on WhatsApp.', waUrl);
        });
    });
  }

  /* ---------- Prefill service on the contact page ---------- */
  var serviceSelect = document.getElementById('service');
  if (serviceSelect) {
    var params = new URLSearchParams(window.location.search);
    var svc = params.get('service');
    if (svc) {
      var opt = serviceSelect.querySelector('option[value="' + svc + '"]');
      if (opt) { serviceSelect.value = svc; }
    }
  }

  /* ---------- Footer year ---------- */
  var yearEl = document.getElementById('year');
  if (yearEl) { yearEl.textContent = new Date().getFullYear(); }
})();
