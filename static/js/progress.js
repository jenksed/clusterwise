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
})();
