(() => {
  const root = document.documentElement;
  root.classList.remove('no-js');
  root.classList.add('js');
  const button = document.querySelector('.nav-toggle');
  const nav = document.getElementById('primary-navigation');
  if (!button || !nav) return;
  button.addEventListener('click', () => {
    const open = button.getAttribute('aria-expanded') === 'true';
    button.setAttribute('aria-expanded', String(!open));
    nav.classList.toggle('is-open', !open);
  });
  nav.addEventListener('click', (event) => {
    if (event.target.closest('a') && window.matchMedia('(max-width: 64rem)').matches) {
      button.setAttribute('aria-expanded', 'false');
      nav.classList.remove('is-open');
    }
  });
})();
