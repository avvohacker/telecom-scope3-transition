'use strict';

(() => {
  const CORPUS_URL = 'dist/v0.6/corpus.jsonl';
  const MANIFEST_URL = 'dist/v0.6/manifest.json';
  const REPO_BLOB = 'https://github.com/avvohacker/telecom-scope3-transition/blob/main/';
  const PAGE_SIZE = 24;

  const COMPANIES = [
    { name: 'Deutsche Telekom', aliases: [/Deutsche Telekom/i] },
    { name: 'Vodafone', aliases: [/Vodafone/i] },
    { name: 'Telefónica', aliases: [/Telef[oó]nica/i] },
    { name: 'Orange', aliases: [/Orange/] },
    { name: 'BT Group', aliases: [/BT Group/, /\bBT\b/, /British Telecom/] },
    { name: 'TIM', aliases: [/\bTIM\b/, /Telecom Italia/] },
    { name: 'AT&T', aliases: [/AT&T/] },
    { name: 'Verizon', aliases: [/Verizon/i] },
    { name: 'T-Mobile US', aliases: [/T-Mobile US/, /T-Mobile/] },
    { name: 'Cellnex', aliases: [/Cellnex/i] },
    { name: 'Equinix', aliases: [/Equinix/i] },
  ];

  const SEGMENTS = [
    {
      value: 'mobile network operator',
      short: 'Mobile',
      label: 'Mobile network operator',
    },
    {
      value: 'fixed network operator',
      short: 'Fixed',
      label: 'Fixed network operator',
    },
    {
      value: 'converged operator',
      short: 'Converged',
      label: 'Converged operator',
    },
    {
      value: 'tower company',
      short: 'Tower',
      label: 'Tower company',
    },
    {
      value: 'data centre operator',
      short: 'Data centre',
      label: 'Data centre operator',
    },
    {
      value: 'equipment vendor',
      short: 'Equipment',
      label: 'Equipment vendor',
    },
    {
      value: 'device OEM',
      short: 'Device OEM',
      label: 'Device OEM',
    },
    { value: 'MVNO', short: 'MVNO', label: 'Mobile virtual network operator (MVNO)' },
    { value: 'investor', short: 'Investor', label: 'Investor' },
  ];

  const SEGMENT_LABELS = new Map(
    [{ value: 'all', label: 'All segments' }]
      .concat(SEGMENTS)
      .map((segment) => [segment.value, segment.label])
  );

  const CATEGORY_ROWS = [];
  for (let category = 1; category <= 15; category += 1) {
    CATEGORY_ROWS.push(category);
  }
  CATEGORY_ROWS.push('none');

  const CATEGORY_PARAM_VALUES = new Set(CATEGORY_ROWS.map(String));
  const SEGMENT_PARAM_VALUES = new Set([
    'all',
    ...SEGMENTS.map((segment) => segment.value),
  ]);
  const COMPANY_PARAM_VALUES = new Set([
    'none',
    ...COMPANIES.map((company) => company.name),
  ]);

  const state = {
    chunks: [],
    documents: new Map(),
    filtered: [],
    shown: PAGE_SIZE,
    terms: [],
    rawTerms: [],
  };

  const elements = {};
  let initialised = false;

  function byId(id) {
    return document.getElementById(id);
  }

  function escapeHtml(value) {
    return String(value).replace(/[&<>"']/g, (character) => {
      const entities = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#39;',
      };
      return entities[character];
    });
  }

  function escapeRegExp(value) {
    return value.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  }

  function fold(value) {
    return String(value)
      .normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '')
      .toLowerCase();
  }

  function plainText(markdown) {
    return String(markdown)
      .replace(/```[\s\S]*?```/g, ' ')
      .replace(/^#{1,6}\s+.*$/gm, ' ')
      .replace(/\[([^\]]+)\]\([^)]+\)/g, '$1')
      .replace(/^\s*\|?[\s:|-]{3,}\|?\s*$/gm, ' ')
      .replace(/\|/g, ' · ')
      .replace(/[*_`>#]/g, '')
      .replace(/\s+/g, ' ')
      .trim();
  }

  function categoryLabel(category) {
    return category === 'none' ? 'Not specified' : `Category ${category}`;
  }

  function segmentLabel(segment) {
    return SEGMENT_LABELS.get(segment) || segment;
  }

  function anchorFor(heading) {
    return String(heading)
      .toLowerCase()
      .replace(/[^\p{L}\p{N}\s-]/gu, '')
      .trim()
      .replace(/\s+/g, '-');
  }

  function sourceUrl(chunk, heading) {
    if (!chunk._path) {
      return REPO_BLOB;
    }
    const anchor =
      chunk.has_source_heading === false ? '' : anchorFor(heading);
    return (
      REPO_BLOB +
      chunk._path +
      (anchor ? '#' + encodeURIComponent(anchor) : '')
    );
  }

  function detectCompanies(chunk) {
    const found = new Set();
    const headingPath = chunk.heading_path || [];

    if (
      chunk.doc_id === 'S3-TEL-REF-04' &&
      headingPath.length > 1 &&
      headingPath[1]
    ) {
      const exact = COMPANIES.find((company) => company.name === headingPath[1]);
      if (exact) {
        found.add(exact.name);
      }
    }

    const body = String(chunk.text || '')
      .split('\n')
      .filter((line) => !line.trimStart().startsWith('#'))
      .join('\n');

    for (const company of COMPANIES) {
      if (company.aliases.some((alias) => alias.test(body))) {
        found.add(company.name);
      }
    }

    return COMPANIES.filter((company) => found.has(company.name)).map(
      (company) => company.name
    );
  }

  function enrichChunk(chunk) {
    const document = state.documents.get(chunk.doc_id);
    chunk._path = document ? document.path : '';
    chunk._companies = detectCompanies(chunk);
    chunk._plain = plainText(chunk.text);
    chunk._fold = fold(
      [
        chunk.doc_title,
        (chunk.heading_path || []).join(' '),
        chunk._plain,
        chunk._companies.join(' '),
      ].join(' ')
    );
    return chunk;
  }

  function getTerms(query) {
    return query
      .trim()
      .split(/\s+/)
      .filter(Boolean)
      .slice(0, 8);
  }

  function categoryMatches(chunk, category) {
    if (category === 'any') {
      return true;
    }
    if (category === 'none') {
      return chunk.scope3_categories.length === 0;
    }
    return chunk.scope3_categories.includes(Number(category));
  }

  function segmentMatches(chunk, segment) {
    if (segment === 'any') {
      return true;
    }
    if (segment === 'all') {
      return chunk.telecom_segments.includes('all');
    }
    return (
      chunk.telecom_segments.includes(segment) ||
      chunk.telecom_segments.includes('all')
    );
  }

  function companyMatches(chunk, company) {
    if (company === 'any') {
      return true;
    }
    if (company === 'none') {
      return chunk._companies.length === 0;
    }
    return chunk._companies.includes(company);
  }

  function matchesFilters(chunk) {
    if (!categoryMatches(chunk, elements.category.value)) {
      return false;
    }
    if (!segmentMatches(chunk, elements.segment.value)) {
      return false;
    }
    if (!companyMatches(chunk, elements.company.value)) {
      return false;
    }
    if (state.terms.length) {
      for (const term of state.terms) {
        if (!chunk._fold.includes(term)) {
          return false;
        }
      }
    }
    return true;
  }

  function buildSelectOptions() {
    for (const segment of SEGMENTS) {
      const option = document.createElement('option');
      option.value = segment.value;
      option.textContent = segment.label;
      elements.segment.appendChild(option);
    }

    for (const company of COMPANIES) {
      const option = document.createElement('option');
      option.value = company.name;
      option.textContent = company.name;
      elements.company.appendChild(option);
    }
  }

  function matrixCount(category, segment) {
    return state.chunks.filter((chunk) => {
      if (!categoryMatches(chunk, category)) {
        return false;
      }
      if (segment === 'all') {
        return chunk.telecom_segments.includes('all');
      }
      return (
        chunk.telecom_segments.includes(segment) ||
        chunk.telecom_segments.includes('all')
      );
    }).length;
  }

  function renderCoverageMatrix() {
    const tbody = elements.matrix.querySelector('tbody');
    const fragment = document.createDocumentFragment();

    for (const category of CATEGORY_ROWS) {
      const row = document.createElement('tr');
      const heading = document.createElement('th');
      heading.scope = 'row';
      heading.textContent = category === 'none' ? 'None' : String(category);
      heading.title = categoryLabel(category);
      row.appendChild(heading);

      for (const segment of [{ value: 'all', short: 'All' }].concat(SEGMENTS)) {
        const cell = document.createElement('td');
        const count = matrixCount(category, segment.value);

        if (count > 0) {
          const button = document.createElement('button');
          button.type = 'button';
          button.className = 'matrix-cell';
          button.dataset.category = String(category);
          button.dataset.segment = segment.value;
          button.textContent = String(count);
          button.title = `${categoryLabel(category)} and ${segmentLabel(
            segment.value
          )}: ${count} chunks`;
          button.setAttribute(
            'aria-label',
            `${categoryLabel(category)} and ${segmentLabel(
              segment.value
            )}: ${count} chunks`
          );
          cell.appendChild(button);
        } else {
          const zero = document.createElement('span');
          zero.className = 'matrix-zero';
          zero.textContent = '0';
          cell.appendChild(zero);
        }

        row.appendChild(cell);
      }

      fragment.appendChild(row);
    }

    tbody.replaceChildren(fragment);
  }

  function renderCompanyCoverage() {
    const tbody = elements.companyTable.querySelector('tbody');
    const fragment = document.createDocumentFragment();

    for (const company of COMPANIES) {
      const matching = state.chunks.filter((chunk) =>
        chunk._companies.includes(company.name)
      );
      const documents = new Set(matching.map((chunk) => chunk.doc_id)).size;

      const row = document.createElement('tr');
      const nameCell = document.createElement('td');
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'text-button';
      button.dataset.company = company.name;
      button.textContent = company.name;
      nameCell.appendChild(button);

      const chunkCell = document.createElement('td');
      chunkCell.textContent = String(matching.length);
      const documentCell = document.createElement('td');
      documentCell.textContent = String(documents);

      row.append(nameCell, chunkCell, documentCell);
      fragment.appendChild(row);
    }

    tbody.replaceChildren(fragment);
  }

  function chip(label, extraClass) {
    return `<span class="chip${extraClass ? ' ' + extraClass : ''}">${escapeHtml(
      label
    )}</span>`;
  }

  function renderChipSet(values, labeler, selected, limit, extraClass) {
    if (!values.length) {
      return '';
    }

    const ordered =
      selected !== null && values.includes(selected)
        ? [selected].concat(values.filter((value) => value !== selected))
        : values;
    const visible = ordered.slice(0, limit);
    const hidden = ordered.slice(limit);

    let html = visible
      .map((value) => chip(labeler(value), extraClass))
      .join('');

    if (hidden.length) {
      html += `<span class="chip chip-more${extraClass ? ' ' + extraClass : ''}" title="${escapeHtml(
        hidden.map((value) => labeler(value)).join(', ')
      )}">+${hidden.length}</span>`;
    }

    return html;
  }

  function renderChips(chunk) {
    const selectedCategory =
      elements.category.value !== 'any' && elements.category.value !== 'none'
        ? Number(elements.category.value)
        : null;
    const selectedSegment =
      elements.segment.value !== 'any' ? elements.segment.value : null;
    const selectedCompany =
      elements.company.value !== 'any' && elements.company.value !== 'none'
        ? elements.company.value
        : null;

    const categories = chunk.scope3_categories.length
      ? renderChipSet(
          chunk.scope3_categories,
          (category) => `Cat. ${category}`,
          selectedCategory,
          6
        )
      : chip('No category');

    const segments = renderChipSet(
      chunk.telecom_segments,
      (segment) => segmentLabel(segment),
      selectedSegment,
      4
    );

    const companies = renderChipSet(
      chunk._companies,
      (company) => company,
      selectedCompany,
      3,
      'chip-company'
    );

    return categories + segments + companies;
  }

  function highlight(text) {
    const terms = state.rawTerms.filter((term) => term.length > 1);
    if (!terms.length) {
      return escapeHtml(text);
    }

    const pattern = new RegExp(
      '(' + terms.map((term) => escapeRegExp(term)).join('|') + ')',
      'gi'
    );

    return text
      .split(pattern)
      .map((part, index) =>
        index % 2 === 1 ? `<mark>${escapeHtml(part)}</mark>` : escapeHtml(part)
      )
      .join('');
  }

  function makeSnippet(chunk) {
    const text = chunk._plain || plainText(chunk.text);
    if (!text) {
      return 'Document opening; no body text.';
    }

    const folded = fold(text);
    let firstMatch = -1;

    for (const term of state.terms) {
      const index = folded.indexOf(term);
      if (index !== -1 && (firstMatch === -1 || index < firstMatch)) {
        firstMatch = index;
      }
    }

    const start = firstMatch > 70 ? firstMatch - 70 : 0;
    const end = Math.min(text.length, start + 320);
    let snippet = text.slice(start, end);
    if (start > 0) {
      snippet = '…' + snippet;
    }
    if (end < text.length) {
      snippet += '…';
    }

    return highlight(snippet);
  }

  function renderResult(chunk) {
    const heading =
      (chunk.heading_path && chunk.heading_path[chunk.heading_path.length - 1]) ||
      chunk.doc_title;
    const href = sourceUrl(chunk, heading);
    const source =
      `<a href="${escapeHtml(href)}" target="_blank" rel="noopener">Open in repository</a>`;

    return `<article class="result">
      <p class="result-meta">${escapeHtml(
        chunk.doc_title
      )} <span aria-hidden="true">·</span> <code>${escapeHtml(
      chunk.chunk_id
    )}</code></p>
      <h3><a href="${escapeHtml(href)}" target="_blank" rel="noopener">${escapeHtml(
      heading
    )}</a></h3>
      <div class="chips">${renderChips(chunk)}</div>
      <p class="result-snippet">${makeSnippet(chunk)}</p>
      <p class="result-foot"><span>${chunk.word_count} words · ~${
      chunk.tokens_est
    } tokens</span>${source}</p>
    </article>`;
  }

  function render() {
    state.rawTerms = getTerms(elements.query.value);
    state.terms = state.rawTerms.map((term) => fold(term));
    state.filtered = state.chunks.filter(matchesFilters);

    const visible = state.filtered.slice(0, state.shown);
    elements.results.innerHTML = visible.map((chunk) => renderResult(chunk)).join('');

    const noun = state.filtered.length === 1 ? 'chunk' : 'chunks';
    if (state.filtered.length === 0) {
      elements.count.textContent = 'No chunks match the current filters.';
      elements.results.innerHTML =
        '<div class="empty"><p>No chunks match the current filters.</p>' +
        '<button type="button" class="button secondary" data-reset>Clear filters</button></div>';
    } else {
      elements.count.textContent = `${state.filtered.length} matching ${noun}. Showing ${visible.length}.`;
    }

    elements.loadMore.hidden = state.filtered.length <= state.shown;
  }

  function syncUrl() {
    const url = new URL(window.location.href);
    const params = url.searchParams;
    const query = elements.query.value.trim();

    if (query) {
      params.set('q', query);
    } else {
      params.delete('q');
    }

    if (elements.category.value !== 'any') {
      params.set('category', elements.category.value);
    } else {
      params.delete('category');
    }

    if (elements.segment.value !== 'any') {
      params.set('segment', elements.segment.value);
    } else {
      params.delete('segment');
    }

    if (elements.company.value !== 'any') {
      params.set('company', elements.company.value);
    } else {
      params.delete('company');
    }

    url.search = params.toString();
    try {
      window.history.replaceState(null, '', url.toString());
    } catch (error) {
      // The page still works when the hosting environment disallows history.
    }
  }

  function restoreFromUrl() {
    const params = new URLSearchParams(window.location.search);
    const query = params.get('q');
    const category = params.get('category');
    const segment = params.get('segment');
    const company = params.get('company');

    elements.query.value = query || '';
    elements.category.value =
      category && CATEGORY_PARAM_VALUES.has(category) ? category : 'any';
    elements.segment.value =
      segment && SEGMENT_PARAM_VALUES.has(segment) ? segment : 'any';
    elements.company.value =
      company && COMPANY_PARAM_VALUES.has(company) ? company : 'any';

    syncUrl();
  }

  function resetFilters(focusQuery) {
    elements.form.reset();
    state.shown = PAGE_SIZE;
    render();
    syncUrl();
    if (focusQuery) {
      elements.query.focus();
    }
  }

  function scrollToResults() {
    elements.resultsHeading.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  function bindEvents() {
    elements.form.addEventListener('submit', (event) => {
      event.preventDefault();
      state.shown = PAGE_SIZE;
      render();
      syncUrl();
      elements.query.blur();
    });

    elements.form.addEventListener('input', () => {
      state.shown = PAGE_SIZE;
      render();
      syncUrl();
    });

    elements.reset.addEventListener('click', () => resetFilters(true));

    elements.loadMore.addEventListener('click', () => {
      state.shown += PAGE_SIZE;
      render();
    });

    elements.results.addEventListener('click', (event) => {
      if (event.target.closest('[data-reset]')) {
        resetFilters(true);
      }
    });

    elements.matrix.addEventListener('click', (event) => {
      const button = event.target.closest('button[data-category][data-segment]');
      if (!button) {
        return;
      }
      elements.query.value = '';
      elements.company.value = 'any';
      elements.category.value = button.dataset.category;
      elements.segment.value = button.dataset.segment;
      state.shown = PAGE_SIZE;
      render();
      syncUrl();
      scrollToResults();
    });

    elements.companyTable.addEventListener('click', (event) => {
      const button = event.target.closest('button[data-company]');
      if (!button) {
        return;
      }
      elements.query.value = '';
      elements.category.value = 'any';
      elements.segment.value = 'any';
      elements.company.value = button.dataset.company;
      state.shown = PAGE_SIZE;
      render();
      syncUrl();
      scrollToResults();
    });
  }

  async function load() {
    try {
      const [corpusResponse, manifestResponse] = await Promise.all([
        fetch(CORPUS_URL),
        fetch(MANIFEST_URL),
      ]);

      if (!corpusResponse.ok) {
        throw new Error(`corpus HTTP ${corpusResponse.status}`);
      }
      if (!manifestResponse.ok) {
        throw new Error(`manifest HTTP ${manifestResponse.status}`);
      }

      const [corpusText, manifest] = await Promise.all([
        corpusResponse.text(),
        manifestResponse.json(),
      ]);

      state.documents = new Map(
        (manifest.documents || []).map((document) => [document.id, document])
      );

      state.chunks = corpusText
        .split(/\r?\n/)
        .filter(Boolean)
        .map((line) => enrichChunk(JSON.parse(line)));

      state.chunks.sort(
        (left, right) =>
          left.doc_id.localeCompare(right.doc_id) ||
          left.chunk_id.localeCompare(right.chunk_id)
      );

      elements.status.textContent = `${state.chunks.length} chunks loaded from the v0.6 snapshot.`;
      renderCoverageMatrix();
      renderCompanyCoverage();
      render();
    } catch (error) {
      console.error(error);
      elements.status.textContent = 'The search data could not be loaded.';
      elements.count.textContent = '';
      elements.results.innerHTML =
        '<div class="empty"><p>The v0.6 retrieval corpus could not be loaded. ' +
        'The <a href="corpus.html#retrieval">export links</a> remain available.</p></div>';
    }
  }

  function init() {
    if (initialised) {
      return;
    }
    initialised = true;

    elements.form = byId('search-form');
    elements.query = byId('query');
    elements.category = byId('category-filter');
    elements.segment = byId('segment-filter');
    elements.company = byId('company-filter');
    elements.reset = byId('reset-search');
    elements.status = byId('search-status');
    elements.count = byId('result-count');
    elements.results = byId('results');
    elements.loadMore = byId('load-more');
    elements.matrix = byId('coverage-matrix');
    elements.companyTable = byId('company-coverage');
    elements.resultsHeading = byId('results-heading');

    buildSelectOptions();
    restoreFromUrl();
    bindEvents();
    load();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
