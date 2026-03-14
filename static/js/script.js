/**
 * ST. JOHN HIGH SCHOOL — script.js
 * Features: Hero Slider | Sticky Header | Mobile Nav | Scroll-to-Top | Dropdown
 */

document.addEventListener('DOMContentLoaded', () => {

  /* ── 1. HERO SLIDER ─────────────────────────────── */
  const slides     = document.querySelectorAll('.hero-slider .slide');
  const sliderEl   = document.querySelector('.hero-slider');
  let current      = 0;
  let autoplay;
  const INTERVAL   = 5000;

  if (slides.length > 0 && sliderEl) {

    /* Build dots */
    const dotsWrap = document.createElement('div');
    dotsWrap.className = 'slider-dots';
    slides.forEach((_, i) => {
      const d = document.createElement('button');
      d.className = 'slider-dot' + (i === 0 ? ' active' : '');
      d.setAttribute('aria-label', `Go to slide ${i + 1}`);
      d.addEventListener('click', () => goTo(i));
      dotsWrap.appendChild(d);
    });
    sliderEl.appendChild(dotsWrap);

    /* Build arrows */
    ['prev', 'next'].forEach(dir => {
      const btn = document.createElement('button');
      btn.className = `slider-arrow ${dir}`;
      btn.setAttribute('aria-label', dir === 'prev' ? 'Previous slide' : 'Next slide');
      btn.innerHTML = dir === 'prev' ? '&#8249;' : '&#8250;';
      btn.addEventListener('click', () => {
        goTo(dir === 'prev' ? (current - 1 + slides.length) % slides.length : (current + 1) % slides.length);
        resetAutoplay();
      });
      sliderEl.appendChild(btn);
    });

    function goTo(index) {
      slides[current].classList.remove('active');
      dotsWrap.children[current].classList.remove('active');
      current = (index + slides.length) % slides.length;
      slides[current].classList.add('active');
      dotsWrap.children[current].classList.add('active');
    }

    function startAutoplay() {
      autoplay = setInterval(() => goTo((current + 1) % slides.length), INTERVAL);
    }

    function resetAutoplay() {
      clearInterval(autoplay);
      startAutoplay();
    }

    startAutoplay();

    /* Pause on hover */
    sliderEl.addEventListener('mouseenter', () => clearInterval(autoplay));
    sliderEl.addEventListener('mouseleave', startAutoplay);

    /* Touch / swipe support */
    let touchStartX = 0;
    sliderEl.addEventListener('touchstart', e => { touchStartX = e.touches[0].clientX; }, { passive: true });
    sliderEl.addEventListener('touchend', e => {
      const delta = e.changedTouches[0].clientX - touchStartX;
      if (Math.abs(delta) > 50) {
        goTo(delta < 0 ? (current + 1) % slides.length : (current - 1 + slides.length) % slides.length);
        resetAutoplay();
      }
    });

    /* Keyboard navigation */
    document.addEventListener('keydown', e => {
      if (e.key === 'ArrowLeft')  { goTo((current - 1 + slides.length) % slides.length); resetAutoplay(); }
      if (e.key === 'ArrowRight') { goTo((current + 1) % slides.length); resetAutoplay(); }
    });
  }


  /* ── 2. STICKY / SCROLLED HEADER ───────────────── */
  const header = document.querySelector('.header');

  if (header) {
    const onScroll = () => {
      header.classList.toggle('scrolled', window.scrollY > 60);
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll(); // run once on load
  }


  /* ── 3. MOBILE NAV TOGGLE ───────────────────────── */
  const toggle  = document.getElementById('menu-toggle');
  const navbar  = document.getElementById('navbar');

  if (toggle && navbar) {

    toggle.addEventListener('click', () => {
      const isOpen = navbar.classList.toggle('open');
      toggle.setAttribute('aria-expanded', isOpen);
      toggle.textContent = isOpen ? '✕' : '☰';
      document.body.style.overflow = isOpen ? 'hidden' : '';
    });

    /* Close on outside click */
    document.addEventListener('click', e => {
      if (navbar.classList.contains('open') &&
          !navbar.contains(e.target) &&
          !toggle.contains(e.target)) {
        closeNav();
      }
    });

    /* Close on ESC */
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape' && navbar.classList.contains('open')) closeNav();
    });

    function closeNav() {
      navbar.classList.remove('open');
      toggle.textContent = '☰';
      toggle.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
    }

    /* Mobile dropdown toggles */
    const dropdowns = navbar.querySelectorAll('.dropdown > a');
    dropdowns.forEach(link => {
      link.addEventListener('click', e => {
        if (window.innerWidth <= 992) {
          e.preventDefault();
          const parent = link.parentElement;
          parent.classList.toggle('open');
        }
      });
    });

    /* Close nav when a real link is clicked */
    navbar.querySelectorAll('a[href]:not([href="#"])').forEach(a => {
      a.addEventListener('click', closeNav);
    });
  }


  /* ── 4. SCROLL-TO-TOP BUTTON ────────────────────── */
  const scrollBtn = document.createElement('button');
  scrollBtn.className = 'scroll-top';
  scrollBtn.innerHTML = '&#8679;';
  scrollBtn.setAttribute('aria-label', 'Scroll to top');
  document.body.appendChild(scrollBtn);

  window.addEventListener('scroll', () => {
    scrollBtn.classList.toggle('visible', window.scrollY > 400);
  }, { passive: true });

  scrollBtn.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });


  /* ── 5. ACTIVE NAV LINK (SPA / hash) ────────────── */
  const navLinks = document.querySelectorAll('.navbar a');
  navLinks.forEach(link => {
    if (link.href === window.location.href) {
      navLinks.forEach(l => l.classList.remove('active'));
      link.classList.add('active');
    }
  });


  /* ── 6. INTERSECTION OBSERVER — fade-in features ── */
  const featureCards = document.querySelectorAll('.features article');
  if (featureCards.length && 'IntersectionObserver' in window) {
    featureCards.forEach((card, i) => {
      card.style.opacity   = '0';
      card.style.transform = 'translateY(24px)';
      card.style.transition = `opacity 0.6s ease ${i * 0.12}s, transform 0.6s ease ${i * 0.12}s`;
    });

    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.style.opacity   = '1';
          entry.target.style.transform = 'translateY(0)';
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.15 });

    featureCards.forEach(card => observer.observe(card));
  }


  /* ── 7. ANNOUNCEMENT BAR — pause on hover ───────── */
  const annText = document.querySelector('.announcement-text');
  if (annText) {
    annText.addEventListener('mouseenter', () => annText.style.animationPlayState = 'paused');
    annText.addEventListener('mouseleave', () => annText.style.animationPlayState = 'running');
  }

});