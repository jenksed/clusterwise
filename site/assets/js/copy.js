(() => {
  const status = document.getElementById('global-status');
  document.addEventListener('click', async (event) => {
    const button = event.target.closest('[data-copy-target]');
    if (!button) return;
    const target = document.getElementById(button.dataset.copyTarget);
    if (!target) return;
    const original = button.textContent;
    try {
      await navigator.clipboard.writeText(target.textContent);
      button.textContent = 'Copied';
      if (status) status.textContent = 'Command copied to clipboard.';
    } catch (_error) {
      button.textContent = 'Select command';
      target.closest('pre')?.focus();
      if (status) status.textContent = 'Clipboard access is unavailable. Select the command text manually.';
    }
    window.setTimeout(() => { button.textContent = original; }, 1800);
  });
})();
