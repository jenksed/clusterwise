(() => {
  const form = document.getElementById('search-form');
  const input = document.getElementById('search-query');
  const status = document.getElementById('search-status');
  const results = document.getElementById('search-results');
  if (!form || !input || !status || !results) return;
  let indexPromise;
  const loadIndex = () => {
    if (!indexPromise) {
      indexPromise = fetch('../assets/search/index.json', { cache: 'no-store' }).then((response) => {
        if (!response.ok) throw new Error(`Search index returned ${response.status}`);
        return response.json();
      });
    }
    return indexPromise;
  };
  const tokens = (value) => value.toLocaleLowerCase().trim().split(/\s+/).filter(Boolean);
  const score = (record, queryTokens, exactQuery) => {
    const title = record.title.toLocaleLowerCase();
    const summary = record.summary.toLocaleLowerCase();
    const terms = record.terms.join(' ').toLocaleLowerCase();
    const headings = record.headings.join(' ').toLocaleLowerCase();
    const text = record.text.toLocaleLowerCase();
    let value = title.includes(exactQuery) ? 80 : 0;
    if (terms.includes(exactQuery)) value += 65;
    for (const token of queryTokens) {
      if (!text.includes(token) && !title.includes(token) && !terms.includes(token) && !headings.includes(token)) return 0;
      if (title.includes(token)) value += 24;
      if (terms.includes(token)) value += 18;
      if (headings.includes(token)) value += 10;
      if (summary.includes(token)) value += 7;
      if (text.includes(token)) value += 1;
    }
    return value;
  };
  const render = (records, query) => {
    const queryTokens = tokens(query);
    results.replaceChildren();
    if (!queryTokens.length) {
      status.textContent = 'Enter a term such as scheduler, assignment, or Waiting.';
      return;
    }
    const exact = query.toLocaleLowerCase().trim();
    const matches = records.map((record) => ({ record, score: score(record, queryTokens, exact) })).filter((item) => item.score > 0).sort((a, b) => b.score - a.score || a.record.title.localeCompare(b.record.title)).slice(0, 30);
    status.textContent = matches.length ? `${matches.length} result${matches.length === 1 ? '' : 's'} for “${query}”.` : `No results for “${query}”. Try a component, state, or professional term.`;
    for (const match of matches) {
      const item = document.createElement('li');
      const kind = document.createElement('p');
      kind.className = 'result-kind';
      kind.textContent = `${match.record.kind} · ${match.record.sequence} · ${match.record.position}`;
      const heading = document.createElement('h2');
      const link = document.createElement('a');
      link.href = match.record.url;
      link.textContent = match.record.title;
      heading.append(link);
      const summary = document.createElement('p');
      summary.textContent = match.record.summary;
      const assumes = document.createElement('p');
      assumes.className = 'result-assumes';
      assumes.textContent = match.record.assumes.length ? `Assumes: ${match.record.assumes.join('; ')}` : 'Can begin without a prior technical capability.';
      item.append(kind, heading, summary, assumes);
      results.append(item);
    }
  };
  const run = async (query) => {
    status.textContent = 'Searching the local index…';
    try {
      const records = await loadIndex();
      render(records, query);
    } catch (_error) {
      status.textContent = 'The local search index could not be loaded. Use the curriculum and resource indexes instead.';
    }
  };
  form.addEventListener('submit', (event) => {
    event.preventDefault();
    const query = input.value;
    const url = new URL(window.location.href);
    if (query.trim()) url.searchParams.set('q', query.trim()); else url.searchParams.delete('q');
    history.replaceState({}, '', url);
    run(query);
  });
  const initial = new URL(window.location.href).searchParams.get('q');
  if (initial) { input.value = initial; run(initial); }
})();
