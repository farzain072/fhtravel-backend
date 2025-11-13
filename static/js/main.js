/**
 * FH Travels – main.js
 * --------------------------------------------------------------
 * Place in: static/js/main.js
 * Load **after** Bootstrap JS (or any other lib you need)
 *
 * Features (all optional, auto‑detected):
 *   • Flash auto‑dismiss
 *   • Active nav highlighting
 *   • Smooth anchor scrolling
 *   • Back‑to‑top button
 *   • Form double‑submit protection + loading spinner
 *   • Simple phone mask
 *   • AJAX contact form (JSON + CSRF)
 *   • WhatsApp floating button
 *   • Bootstrap tooltips (fallback to title)
 *   • Dark‑mode toggle with localStorage & smooth transition
 *
 * @author Farzain Haider
 * @version 2.0 – Professional Edition
 */

'use strict';

/* ==============================================================
   Utility helpers (tiny, no external deps)
   ============================================================== */
const $ = (sel, ctx = document) => ctx.querySelector(sel);
const $$ = (sel, ctx = document) => Array.from(ctx.querySelectorAll(sel));

const on = (el, ev, fn, opts = false) => el.addEventListener(ev, fn, opts);
const delegate = (parent, ev, selector, fn) => {
  parent.addEventListener(ev, e => {
    const target = e.target.closest(selector);
    if (target) fn.call(target, e);
  });
};

const requestIdle = (fn, timeout = 2000) =>
  ('requestIdleCallback' in window
    ? requestIdleCallback(fn, { timeout })
    : setTimeout(fn, 100));

/* ==============================================================
   Core App – initialise everything on DOMContentLoaded
   ============================================================== */
class FHTravels {
  constructor() {
    this.csrfToken = this._getCSRFToken();
    this.init();
  }

  init() {
    document.addEventListener('DOMContentLoaded', () => {
      this._initFlash();
      this._initNav();
      this._initSmoothScroll();
      this._initBackToTop();
      this._initForms();
      this._initPhoneMask();
      this._initContactForm();
      this._initWhatsApp();
      this._initTooltips();

      // Non‑critical UI (run when browser is idle)
      requestIdle(() => this._initDarkMode());
    });
  }

  /* ---------------------------------------------------------
     CSRF helper
     --------------------------------------------------------- */
  _getCSRFToken() {
    const meta = document.querySelector('meta[name="csrf-token"]');
    return meta ? meta.content : null;
  }

  /* ---------------------------------------------------------
     Flash auto‑dismiss
     --------------------------------------------------------- */
  _initFlash() {
    $$('.alert').forEach(alert => {
      const type = alert.className.match(/alert-([a-zA-Z0-9_-]+)/)?.[1] ?? '';
      const timeout = ['danger', 'warning'].includes(type) ? 6000 : 3500;

      setTimeout(() => {
        alert.style.transition = 'opacity .4s ease';
        alert.style.opacity = '0';
        setTimeout(() => alert.remove(), 450);
      }, timeout);
    });
  }

  /* ---------------------------------------------------------
     Active nav link
     --------------------------------------------------------- */
  _initNav() {
    const setActive = () => {
      const path = location.pathname.replace(/\/+$/, '') || '/';
      $$('.navbar-nav .nav-link').forEach(link => {
        try {
          const href = new URL(link.href).pathname.replace(/\/+$/, '') || '/';
          const isActive = href === path;
          link.classList.toggle('active', isActive);
          const li = link.closest('.nav-item');
          if (li) li.classList.toggle('active', isActive);
        } catch (_) {}
      });
    };
    setActive();
    window.addEventListener('popstate', setActive);
  }

  /* ---------------------------------------------------------
     Smooth scroll for #hash links
     --------------------------------------------------------- */
  _initSmoothScroll() {
    delegate(document, 'click', 'a[href^="#"]', e => {
      const hash = e.currentTarget.getAttribute('href').slice(1);
      const target = document.getElementById(hash);
      if (!target) return;

      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      history.pushState(null, '', `#${hash}`);
    });
  }

  /* ---------------------------------------------------------
     Back‑to‑top button
     --------------------------------------------------------- */
  _initBackToTop() {
    const btn = document.createElement('button');
    btn.id = 'backToTop';
    btn.title = 'Back to top';
    btn.innerHTML = 'Up Arrow';
    Object.assign(btn.style, {
      position: 'fixed',
      right: '20px',
      bottom: '20px',
      width: '44px',
      height: '44px',
      borderRadius: '50%',
      border: 'none',
      background: 'var(--bs-primary)', // uses your CSS variable
      color: '#fff',
      fontSize: '1.2rem',
      display: 'none',
      alignItems: 'center',
      justifyContent: 'center',
      zIndex: '1050',
      cursor: 'pointer',
      boxShadow: '0 6px 18px rgba(0,0,0,.15)',
      transition: 'transform .2s ease, opacity .2s ease'
    });
    document.body.appendChild(btn);

    const toggle = () => {
      btn.style.display = window.scrollY > 400 ? 'flex' : 'none';
    };
    window.addEventListener('scroll', toggle);
    btn.addEventListener('click', () =>
      window.scrollTo({ top: 0, behavior: 'smooth' })
    );
    toggle();
  }

  /* ---------------------------------------------------------
     Form double‑submit + loading spinner
     --------------------------------------------------------- */
  _initForms() {
    delegate(document, 'submit', 'form', function (e) {
      if (this.dataset.submitted === 'true') {
        e.preventDefault();
        return;
      }
      this.dataset.submitted = 'true';

      const submitBtn = $(`button[type="submit"], input[type="submit"]`, this);
      if (!submitBtn) return;

      // store original
      submitBtn.dataset.original = submitBtn.innerHTML || submitBtn.value;

      // spinner
      if (submitBtn.tagName === 'BUTTON') {
        submitBtn.innerHTML = `
          <span class="spinner-border spinner-border-sm me-2" role="status" aria-hidden="true"></span>
          Processing...
        `;
      } else {
        submitBtn.value = 'Processing...';
      }
      submitBtn.disabled = true;
    });
  }

  /* ---------------------------------------------------------
     Simple phone mask (+92 XXX XXX XXXX)
     --------------------------------------------------------- */
  _initPhoneMask() {
    delegate(document, 'input', 'input[data-phone]', function () {
      let v = this.value.replace(/[^\d+]/g, '');
      if (v.startsWith('92') && !v.startsWith('+')) v = '+' + v;
      if (v.length > 3 && v[0] === '+') v = v.slice(0, 3) + ' ' + v.slice(3);
      this.value = v;
    });
  }

  /* ---------------------------------------------------------
     AJAX contact form (expects JSON {success:true, message:"..."})
     --------------------------------------------------------- */
  _initContactForm() {
    const form = $('#contactForm');
    if (!form) return;

    on(form, 'submit', async e => {
      e.preventDefault();
      if (form.dataset.submitted === 'true') return;
      form.dataset.submitted = 'true';

      const btn = $('button[type="submit"]', form);
      if (btn) {
        btn.disabled = true;
        btn.innerHTML = 'Sending...';
      }

      const payload = Object.fromEntries(new FormData(form).entries());
      const headers = {
        'Content-Type': 'application/json',
        Accept: 'application/json'
      };
      if (this.csrfToken) headers['X-CSRFToken'] = this.csrfToken;

      try {
        const res = await fetch(form.action || '/contact', {
          method: 'POST',
          headers,
          body: JSON.stringify(payload)
        });
        const json = await res.json();

        this._showAlert(form, json.success ? 'success' : 'danger', json.message);
        if (json.success) form.reset();
      } catch (err) {
        this._showAlert(form, 'danger', 'Network error. Try again later.');
        console.error(err);
      } finally {
        form.dataset.submitted = 'false';
        if (btn) {
          btn.disabled = false;
          btn.innerHTML = btn.dataset.original || 'Send Message';
        }
      }
    });
  }

  /** Helper – insert temporary alert */
  _showAlert(container, type, text) {
    const alert = document.createElement('div');
    alert.className = `alert alert-${type} alert-dismissible fade show mt-3`;
    alert.innerHTML = `${text}<button type="button" class="btn-close" data-bs-dismiss="alert"></button>`;
    container.prepend(alert);
    // auto‑dismiss after initFlash runs
    requestIdle(() => this._initFlash());
  }

  /* ---------------------------------------------------------
     WhatsApp floating button
     --------------------------------------------------------- */
  _initWhatsApp() {
    if ($('#whatsappFloat')) return;
    const phone = '+923001234567';
    const msg = encodeURIComponent('Hello FH Travels! I want to inquire about a package.');

    const a = document.createElement('a');
    a.id = 'whatsappFloat';
    a.href = `https://wa.me/${phone.replace(/\D/g, '')}?text=${msg}`;
    a.target = '_blank';
    a.rel = 'noopener';
    a.className = 'position-fixed bottom-0 end-0 m-4 btn btn-success rounded-circle shadow-lg';
    a.style.width = '56px';
    a.style.height = '56px';
    a.style.fontSize = '1.5rem';
    a.style.zIndex = '1050';
    a.innerHTML = '<i class="fab fa-whatsapp"></i>';
    document.body.appendChild(a);
  }

  /* ---------------------------------------------------------
     Bootstrap tooltips (graceful fallback)
     --------------------------------------------------------- */
  _initTooltips() {
    if (typeof bootstrap === 'undefined') return;

    $$('[data-bs-toggle="tooltip"]').forEach(el => {
      new bootstrap.Tooltip(el, {
        delay: { show: 100, hide: 100 },
        trigger: 'hover focus'
      });
    });
  }

  /* ---------------------------------------------------------
     Dark‑mode toggle – professional & smooth
     --------------------------------------------------------- */
  _initDarkMode() {
    // Create toggle button (bottom‑left, matches your design)
    const toggle = document.createElement('button');
    toggle.id = 'darkModeToggle';
    toggle.className = 'btn btn-outline-primary position-fixed bottom-0 start-0 m-4 rounded-circle shadow';
    toggle.style.width = toggle.style.height = '48px';
    toggle.style.zIndex = '1050';
    toggle.innerHTML = '<i class="fa-solid fa-moon"></i>';
    document.body.appendChild(toggle);

    const applyTheme = theme => {
      const isDark = theme === 'dark';
      document.body.classList.toggle('dark-mode', isDark);
      toggle.innerHTML = isDark
        ? '<i class="fa-solid fa-sun"></i>'
        : '<i class="fa-solid fa-moon"></i>';
    };

    // Restore saved preference
    const saved = localStorage.getItem('theme');
    if (saved) applyTheme(saved);
    else if (window.matchMedia('(prefers-color-scheme: dark)').matches) {
      applyTheme('dark');
    }

    // Click handler
    on(toggle, 'click', () => {
      const newTheme = document.body.classList.contains('dark-mode') ? 'light' : 'dark';
      localStorage.setItem('theme', newTheme);
      applyTheme(newTheme);
    });

    // Optional: react to OS theme changes
    window
      .matchMedia('(prefers-color-scheme: dark)')
      .addEventListener('change', e => {
        if (!localStorage.getItem('theme')) applyTheme(e.matches ? 'dark' : 'light');
      });
  }
}

/* ==============================================================
   Boot the app
   ============================================================== */
new FHTravels();