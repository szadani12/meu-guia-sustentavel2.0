// ============================================================
// GUIA SUSTENTÁVEL — JavaScript Principal
// ============================================================

// ── NAVBAR STICKY & TOGGLE ──
document.addEventListener('DOMContentLoaded', function() {
  const navbar = document.getElementById('navbar');
  const navToggle = document.getElementById('navToggle');
  const navMenu = document.getElementById('navMenu');

  // Sticky navbar ao scroll
  window.addEventListener('scroll', function() {
    if (window.scrollY > 50) {
      navbar.classList.add('scrolled');
    } else {
      navbar.classList.remove('scrolled');
    }
  });

  // Toggle menu mobile
  if (navToggle) {
    navToggle.addEventListener('click', function() {
      navMenu.classList.toggle('open');
    });
  }

  // Fechar menu ao clicar em um link
  const navLinks = navMenu.querySelectorAll('a');
  navLinks.forEach(link => {
    link.addEventListener('click', function() {
      navMenu.classList.remove('open');
    });
  });

  // Dropdown no mobile
  const dropdowns = document.querySelectorAll('.nav-dropdown');
  dropdowns.forEach(dropdown => {
    const toggle = dropdown.querySelector('.dropdown-toggle');
    if (toggle) {
      toggle.addEventListener('click', function(e) {
        e.preventDefault();
        dropdown.classList.toggle('open');
      });
    }
  });
});

// ── GLOSSARY FILTER ──
document.addEventListener('DOMContentLoaded', function() {
  const filterButtons = document.querySelectorAll('.filter-btn');
  const glossaryItems = document.querySelectorAll('.glossary-item');

  filterButtons.forEach(button => {
    button.addEventListener('click', function() {
      const letter = this.getAttribute('data-letter');

      // Atualizar botão ativo
      filterButtons.forEach(btn => btn.classList.remove('active'));
      this.classList.add('active');

      // Filtrar itens
      glossaryItems.forEach(item => {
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
});

// ── ANIMATIONS ON SCROLL ──
const observerOptions = {
  threshold: 0.1,
  rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver(function(entries) {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.style.opacity = '1';
      entry.target.style.transform = 'translateY(0)';
      observer.unobserve(entry.target);
    }
  });
}, observerOptions);

// Aplicar animação aos elementos
document.addEventListener('DOMContentLoaded', function() {
  const animatedElements = document.querySelectorAll(
    '.module-card, .step-overview-card, .intro-card, .glossary-item, .timeline-item'
  );

  animatedElements.forEach(el => {
    el.style.opacity = '0';
    el.style.transform = 'translateY(20px)';
    el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    observer.observe(el);
  });
});

// ── SMOOTH SCROLL ──
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
  anchor.addEventListener('click', function(e) {
    const href = this.getAttribute('href');
    if (href !== '#' && document.querySelector(href)) {
      e.preventDefault();
      document.querySelector(href).scrollIntoView({
        behavior: 'smooth',
        block: 'start'
      });
    }
  });
});

// ── CLOSE ALERTS ──
document.addEventListener('DOMContentLoaded', function() {
  const alerts = document.querySelectorAll('.alert');
  alerts.forEach(alert => {
    setTimeout(() => {
      alert.style.opacity = '0';
      alert.style.transform = 'translateX(400px)';
      alert.style.transition = 'all 0.3s ease';
      setTimeout(() => alert.remove(), 300);
    }, 5000);
  });
});

// ── PROGRESS BAR ANIMATION ──
document.addEventListener('DOMContentLoaded', function() {
  const progressFill = document.querySelector('.step-progress-fill');
  if (progressFill) {
    const width = progressFill.style.width;
    progressFill.style.width = '0';
    setTimeout(() => {
      progressFill.style.transition = 'width 0.8s cubic-bezier(0.4,0,0.2,1)';
      progressFill.style.width = width;
    }, 100);
  }
});

console.log('✓ GuiaSustentável — Scripts carregados com sucesso');
