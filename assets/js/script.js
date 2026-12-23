// mobile menu
const menuBtn = document.getElementById('menuBtn');
const navLinks = document.getElementById('navLinks');
if (menuBtn && navLinks) {
  const setOpen = (open) => {
    navLinks.classList.toggle('open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
  };
  menuBtn.addEventListener('click', () => setOpen(!navLinks.classList.contains('open')));
  navLinks.querySelectorAll('a').forEach(a => a.addEventListener('click', () => setOpen(false)));
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && navLinks.classList.contains('open')) {
      setOpen(false);
      menuBtn.focus();
    }
  });
  const mobileQuery = window.matchMedia('(max-width:640px)');
  const onViewportChange = (e) => { if (!e.matches) setOpen(false); };
  if (mobileQuery.addEventListener) mobileQuery.addEventListener('change', onViewportChange);
  else if (mobileQuery.addListener) mobileQuery.addListener(onViewportChange);
  document.addEventListener('click', (e) => {
    if (navLinks.classList.contains('open') && !navLinks.contains(e.target) && !menuBtn.contains(e.target)) setOpen(false);
  });
}

// footer year
const yearEl = document.getElementById('year');
if (yearEl) yearEl.textContent = new Date().getFullYear();

// scroll reveal
const reducedMotionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
const revealEls = document.querySelectorAll('.reveal');
if (reducedMotionQuery.matches) {
  revealEls.forEach(el => el.classList.add('is-visible'));
} else if ('IntersectionObserver' in window) {
  const io = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('is-visible');
        io.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12 });
  revealEls.forEach(el => io.observe(el));
} else {
  revealEls.forEach(el => el.classList.add('is-visible'));
}
// If reduced motion turns on after load, reveal everything now: the CSS
// forces .reveal visible only while the media query matches, so without
// this toggling it back off would hide unrevealed sections again.
const onReducedMotionChange = (e) => {
  if (e.matches) revealEls.forEach(el => el.classList.add('is-visible'));
};
if (reducedMotionQuery.addEventListener) reducedMotionQuery.addEventListener('change', onReducedMotionChange);
else if (reducedMotionQuery.addListener) reducedMotionQuery.addListener(onReducedMotionChange);

// keep the hero project count in sync with the cards on the page
const projectCount = document.getElementById('projectCount');
if (projectCount) {
  projectCount.textContent = document.querySelectorAll('.proj-card, .app-card').length;
}

// keep the hero awards count in sync with the award items on the page
// (fallback: the hardcoded value already in the HTML)
const awardItems = document.querySelectorAll('.award-item');
let awardCount = document.getElementById('awardCount');
if (!awardCount) {
  const awardStat = Array.from(document.querySelectorAll('.hero-meta .stat'))
    .find(stat => /awards/i.test(stat.textContent));
  awardCount = awardStat ? awardStat.querySelector('b') : null;
}
if (awardCount && awardItems.length) awardCount.textContent = awardItems.length;
