/* ============================================================
   GUIA SUSTENTÁVEL — JavaScript Principal
   ============================================================ */

document.addEventListener('DOMContentLoaded', function () {

  // ── NAVBAR: Scroll shadow ──
  const navbar = document.getElementById('navbar');
  if (navbar) {
    window.addEventListener('scroll', function () {
      if (window.scrollY > 10) {
        navbar.classList.add('scrolled');
      } else {
        navbar.classList.remove('scrolled');
      }
    });
  }

  // ── NAVBAR: Mobile toggle ──
  const navToggle = document.getElementById('navToggle');
  const navMenu = document.getElementById('navMenu');
  if (navToggle && navMenu) {
    navToggle.addEventListener('click', function () {
      navMenu.classList.toggle('open');
    });
    // Close on outside click
    document.addEventListener('click', function (e) {
      if (!navToggle.contains(e.target) && !navMenu.contains(e.target)) {
        navMenu.classList.remove('open');
      }
    });
  }

  // ── NAVBAR: Mobile dropdown toggle ──
  const dropdowns = document.querySelectorAll('.nav-dropdown');
  dropdowns.forEach(function (dropdown) {
    const toggle = dropdown.querySelector('.dropdown-toggle');
    if (toggle) {
      toggle.addEventListener('click', function (e) {
        if (window.innerWidth <= 768) {
          e.preventDefault();
          dropdown.classList.toggle('open');
        }
      });
    }
  });

  // ── GLOSSARY: Letter filter ──
  const filterBtns = document.querySelectorAll('.filter-btn');
  const glossaryItems = document.querySelectorAll('.glossary-item');

  filterBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      const letter = this.getAttribute('data-letter');

      // Update active button
      filterBtns.forEach(function (b) { b.classList.remove('active'); });
      this.classList.add('active');

      // Filter items
      glossaryItems.forEach(function (item) {
        if (letter === 'all') {
          item.classList.remove('hidden');
        } else {
          const itemLetter = item.getAttribute('data-letter');
          if (itemLetter === letter) {
            item.classList.remove('hidden');
          } else {
            item.classList.add('hidden');
          }
        }
      });
    });
  });

  // ── SMOOTH SCROLL for anchor links ──
  document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
    anchor.addEventListener('click', function (e) {
      const target = document.querySelector(this.getAttribute('href'));
      if (target) {
        e.preventDefault();
        const offset = 80;
        const top = target.getBoundingClientRect().top + window.pageYOffset - offset;
        window.scrollTo({ top: top, behavior: 'smooth' });
      }
    });
  });

  // ── INTERSECTION OBSERVER: Fade-in animations ──
  const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
  };

  const observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) {
        entry.target.style.opacity = '1';
        entry.target.style.transform = 'translateY(0)';
        observer.unobserve(entry.target);
      }
    });
  }, observerOptions);

  // Apply to cards and sections
  const animatables = document.querySelectorAll(
    '.module-card, .intro-card, .step-overview-card, .glossary-item, .timeline-item, .about-feature'
  );
  animatables.forEach(function (el, index) {
    el.style.opacity = '0';
    el.style.transform = 'translateY(20px)';
    el.style.transition = 'opacity 0.5s ease ' + (index * 0.05) + 's, transform 0.5s ease ' + (index * 0.05) + 's';
    observer.observe(el);
  });

  // ── PROGRESS BAR: Animate on load ──
  const progressFill = document.querySelector('.step-progress-fill');
  if (progressFill) {
    const targetWidth = progressFill.style.width;
    progressFill.style.width = '0%';
    setTimeout(function () {
      progressFill.style.width = targetWidth;
    }, 300);
  }

  // ── STEP DETAIL ITEMS: Hover effect ──
  const detailItems = document.querySelectorAll('.step-detail-item');
  detailItems.forEach(function (item) {
    item.addEventListener('mouseenter', function () {
      this.style.paddingLeft = '1.5rem';
    });
    item.addEventListener('mouseleave', function () {
      this.style.paddingLeft = '1.25rem';
    });
  });

  // ── ACTIVE NAV LINK highlight ──
  const currentPath = window.location.pathname;
  document.querySelectorAll('.nav-link').forEach(function (link) {
    if (link.getAttribute('href') === currentPath) {
      link.classList.add('active');
    }
  });

  console.log('🌿 GuiaSustentável carregado com sucesso!');
});
