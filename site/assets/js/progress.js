(() => {
  const storageKey = 'clusterwise-progress-v1';
  const status = document.getElementById('global-status');
  let stored = {};
  let available = true;
  try {
    stored = JSON.parse(localStorage.getItem(storageKey) || '{}');
  } catch (_error) {
    available = false;
  }
  const route = document.querySelector('meta[name="clusterwise-route"]')?.content;
  const context = document.querySelector('[data-path-step]');
  if (available && route && context) {
    stored.lastVisited = {
      id: context.dataset.pathStep,
      route,
      title: document.querySelector('h1')?.textContent || 'Current learning step',
      sequence: context.dataset.sequenceTitle,
      position: context.dataset.stepPosition,
      total: context.dataset.stepTotal
    };
    try { localStorage.setItem(storageKey, JSON.stringify(stored)); } catch (_error) { available = false; }
  }
  document.querySelectorAll('[data-progress-id]').forEach((input) => {
    input.checked = Boolean(stored[input.dataset.progressId]);
    input.addEventListener('change', () => {
      if (!available) {
        if (status) status.textContent = 'Local progress storage is unavailable. The checkbox remains usable for this page view only.';
        return;
      }
      stored[input.dataset.progressId] = input.checked;
      try {
        localStorage.setItem(storageKey, JSON.stringify(stored));
        if (status) status.textContent = input.checked ? 'Completion marked in this browser.' : 'Local completion mark removed.';
      } catch (_error) {
        available = false;
        if (status) status.textContent = 'Local progress could not be saved.';
      }
    });
  });
  document.querySelectorAll('[data-path-map-id]').forEach((item) => {
    const contentId = item.dataset.pathMapId;
    if (stored[`${contentId}:completion`]) item.classList.add('path-step--complete');
  });
  const resume = document.querySelector('[data-resume-panel]');
  if (resume && stored.lastVisited) {
    const title = resume.querySelector('[data-resume-title]');
    const detail = resume.querySelector('[data-resume-context]');
    const link = resume.querySelector('[data-resume-link]');
    if (title) title.textContent = stored.lastVisited.title;
    if (detail) detail.textContent = `${stored.lastVisited.sequence} · step ${stored.lastVisited.position} of ${stored.lastVisited.total}`;
    if (link) link.setAttribute('href', stored.lastVisited.route);
    resume.hidden = false;
  }
})();
